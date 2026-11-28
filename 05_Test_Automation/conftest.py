import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

TARGETS = {
    "standard": "https://practicesoftwaretesting.com/",
    "seeded": "https://with-bugs.practicesoftwaretesting.com/",
}
ROOT = Path(__file__).resolve().parents[1]
INDIA_TIME = timezone(timedelta(hours=5, minutes=30))


def pytest_addoption(parser):
    parser.addoption("--build", choices=TARGETS, required=True)
    parser.addoption("--save-evidence", action="store_true", help="Save selected evidence and the case record.")


def pytest_configure(config):
    config.toolshop_results = {}
    config.toolshop_started = datetime.now(INDIA_TIME).isoformat(timespec="seconds")


@pytest.fixture
def browser(request):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--lang=en-US")
    with webdriver.Chrome(options=options) as driver:
        driver.set_page_load_timeout(25)
        request.node.browser = driver
        request.node.case_record = {"observed": "", "evidence": None}
        yield driver


@pytest.fixture
def target(request):
    return TARGETS[request.config.getoption("--build")]


@pytest.fixture
def record(request, browser):
    def save(observed, capture=False):
        request.node.case_record["observed"] = observed
        if capture and request.config.getoption("--save-evidence"):
            build = request.config.getoption("--build")
            case = case_id(request.node)
            path = ROOT / "07_Screenshots" / build / f"{case}.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            if not browser.save_screenshot(str(path)):
                raise RuntimeError(f"Could not save screenshot {path}")
            request.node.case_record["evidence"] = path.relative_to(ROOT).as_posix()

    return save


def case_id(item):
    match = re.match(r"test_([a-z]+)_(\d+)", item.name)
    return f"{match[1].upper()}-{match[2]}"


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if not report.passed or report.when == "call":
        if report.when == "call" and report.passed:
            status = "PASS"
        elif report.when == "call" and isinstance(call.excinfo.value, AssertionError):
            status = "FAIL"
        else:
            status = "BLOCKED"
        case = case_id(item)
        recorded = getattr(item, "case_record", {})
        browser = getattr(item, "browser", None)
        evidence = recorded.get("evidence")
        observed = recorded.get("observed")
        if status == "BLOCKED":
            observed = " ".join(str(call.excinfo.value).split())[:300] or type(call.excinfo.value).__name__
        elif status == "FAIL" and not observed:
            observed = str(call.excinfo.value)
        item.config.toolshop_results[case] = {
            "case": case,
            "status": status,
            "observed": observed,
            "evidence": evidence,
            "browser": browser.capabilities.get("browserVersion") if browser else None,
        }
    return report


def pytest_sessionfinish(session, exitstatus):
    config = session.config
    if config.getoption("--save-evidence"):
        build = config.getoption("--build")
        output = ROOT / "03_Test_Execution" / "evidence" / f"{build}.json"
        output.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "environment": build,
            "base_url": TARGETS[build],
            "started_at": config.toolshop_started,
            "finished_at": datetime.now(INDIA_TIME).isoformat(timespec="seconds"),
            "pytest_exit_code": int(exitstatus),
            "cases": list(config.toolshop_results.values()),
        }
        output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
