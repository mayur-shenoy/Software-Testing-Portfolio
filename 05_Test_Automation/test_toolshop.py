import re
from decimal import Decimal

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as condition
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

PRODUCT = "Combination Pliers"
DEMO_EMAIL = "customer@practicesoftwaretesting.com"
DEMO_PASSWORD = "welcome01"


def locator(name):
    return By.CSS_SELECTOR, f'[data-test="{name}"]'


def visible(browser, name):
    return WebDriverWait(browser, 12).until(condition.visibility_of_element_located(locator(name)), name)


def displayed(browser, name):
    return any(element.is_displayed() for element in browser.find_elements(*locator(name)))


def click(browser, name):
    WebDriverWait(browser, 12).until(condition.element_to_be_clickable(locator(name)), name).click()


def home(browser, target):
    browser.get(target)
    visible(browser, "product-name")


def text_values(browser, name):
    return [element.text for element in browser.find_elements(*locator(name)) if element.is_displayed()]


def fill(element, value):
    element.send_keys(Keys.CONTROL, "a", Keys.BACKSPACE)
    if value:
        element.send_keys(value)


def money(value):
    return Decimal(re.sub(r"[^0-9.]", "", value))


def search(browser, query):
    fill(visible(browser, "search-query"), query)
    click(browser, "search-submit")


def open_login(browser, target):
    home(browser, target)
    click(browser, "nav-sign-in")
    visible(browser, "email")


def submit_login(browser, email, password):
    fill(visible(browser, "email"), email)
    fill(visible(browser, "password"), password)
    click(browser, "login-submit")


def open_cart(browser, target):
    home(browser, target)
    product = next(element for element in browser.find_elements(*locator("product-name")) if element.text == PRODUCT)
    product.click()
    click(browser, "add-to-cart")
    click(browser, "nav-cart")
    visible(browser, "product-quantity")


def form_feedback(browser):
    selector = '[role="alert"], .invalid-feedback, [data-test$="-error"], .alert-danger'
    return list(dict.fromkeys(
        element.text.strip()
        for element in browser.find_elements(By.CSS_SELECTOR, selector)
        if element.is_displayed() and element.text.strip()
    ))


def cart_quantity(browser, quantity, record, capture=False):
    element = visible(browser, "product-quantity")
    fill(element, str(quantity))
    value, lower, upper, valid = browser.execute_script(
        "const el = arguments[0]; return [el.value, el.min, el.max, el.validity.valid];", element
    )
    record(f"Entered {quantity}; field value {value}; range {lower} to {upper}; valid={valid}.", capture)
    assert value == str(quantity)
    assert valid == (1 <= quantity <= 99)


def test_cat_01_matching_query(browser, target, record):
    home(browser, target)
    search(browser, PRODUCT)
    WebDriverWait(browser, 12).until(condition.presence_of_element_located(locator("search_completed")))
    names = text_values(browser, "product-name")
    record(f"Search returned {len(names)} visible result(s): {', '.join(names)}.", capture=True)
    assert PRODUCT in names


def test_cat_02_unmatched_query(browser, target, record):
    home(browser, target)
    search(browser, "stportfolio-no-match-7231")
    WebDriverWait(browser, 12).until(condition.presence_of_element_located(locator("search_completed")))
    message = visible(browser, "search-result-count").text
    names = text_values(browser, "product-name")
    record(f"{len(names)} product cards. Message: {message}", capture=True)
    assert not names and message.startswith("0 products found")


def test_cat_03_sort_low_to_high(browser, target, record):
    home(browser, target)
    select = Select(visible(browser, "sort"))
    select.select_by_visible_text("Price (Low - High)")
    WebDriverWait(browser, 12).until(
        condition.presence_of_element_located(locator("sorting_completed")), "sort completion"
    )
    prices = text_values(browser, "product-price")
    values = [money(price) for price in prices]
    record(f"{len(values)} visible prices: {', '.join(prices)}.", capture=True)
    assert len(values) > 1 and values == sorted(values)


def test_cat_04_english_action_labels(browser, target, record):
    home(browser, target)
    contact = visible(browser, "nav-contact").text
    search_label = visible(browser, "search-submit").text
    record(f"Contact navigation: {contact!r}. Search button: {search_label!r}.", capture=True)
    assert (contact, search_label) == ("Contact", "Search")


def test_cat_05_category_has_readable_label(browser, target, record):
    home(browser, target)
    click(browser, "nav-categories")
    entries = [element.text.strip() for element in browser.find_elements(
        By.CSS_SELECTOR, '.dropdown-menu.show [data-test^="nav-"]'
    ) if element.is_displayed()]
    record(f"Visible category links: {', '.join(entries)}.", capture=True)
    assert entries and all(entry and entry.casefold() != "undefined" for entry in entries)


def test_auth_01_valid_credentials(browser, target, record):
    open_login(browser, target)
    submit_login(browser, DEMO_EMAIL, DEMO_PASSWORD)
    try:
        WebDriverWait(browser, 12).until(lambda d: "/account" in d.current_url, "account route")
    except TimeoutException:
        record(f"Current URL: {browser.current_url}. Feedback: {form_feedback(browser)}.", capture=True)
        raise AssertionError("Valid credentials did not open the account route.") from None
    record(f"The demo customer reached the account route at {browser.current_url}.")


def test_auth_02_wrong_password(browser, target, record):
    open_login(browser, target)
    submit_login(browser, DEMO_EMAIL, "portfolio-invalid")
    feedback = WebDriverWait(browser, 12).until(form_feedback, "login rejection")
    record(f"Login form visible: {displayed(browser, 'email')}. Feedback: {' | '.join(feedback)}.")
    assert displayed(browser, "email") and "/account" not in browser.current_url


def test_auth_03_required_fields(browser, target, record):
    open_login(browser, target)
    submit_login(browser, "", "")
    feedback = WebDriverWait(browser, 12).until(form_feedback, "validation for empty credentials")
    email_error = displayed(browser, "email-error")
    password_error = displayed(browser, "password-error")
    stayed = displayed(browser, "email") and "/account" not in browser.current_url
    record(f"Login remained open: {stayed}. Feedback: {' | '.join(feedback)}.", capture=True)
    assert stayed and email_error and password_error


def test_cart_01_add_item(browser, target, record):
    open_cart(browser, target)
    name = visible(browser, "product-title").text.strip()
    quantity = visible(browser, "product-quantity").get_property("value")
    record(f"Cart contains {name!r} at quantity {quantity}.")
    assert (name, quantity) == (PRODUCT, "1")


def test_cart_02_recalculate_total(browser, target, record):
    open_cart(browser, target)
    unit = money(visible(browser, "cart-total").text)
    item = visible(browser, "product-quantity")
    fill(item, "2")
    item.send_keys(Keys.TAB)
    try:
        WebDriverWait(browser, 8).until(
            lambda d: money(visible(d, "cart-total").text) == unit * 2, "cart total to double"
        )
    except TimeoutException:
        pass
    actual = money(visible(browser, "cart-total").text)
    record(f"Initial cart total ${unit}; quantity set to 2; displayed cart total ${actual}.", capture=True)
    assert actual == unit * 2


def test_cart_03_remove_item(browser, target, record):
    open_cart(browser, target)
    row = visible(browser, "product-title").find_element(By.XPATH, "./ancestor::tr")
    remove = row.find_element(By.CSS_SELECTOR, '[data-test^="remove"], a.btn-danger, button.btn-danger, a[role="button"]')
    remove.click()
    try:
        WebDriverWait(browser, 8).until(lambda d: not displayed(d, "product-title"), "item removal")
    except TimeoutException:
        pass
    row_visible = displayed(browser, "product-title")
    can_proceed = displayed(browser, "proceed-1")
    record(f"Product row visible after removal: {row_visible}. Checkout action visible: {can_proceed}.", capture=True)
    assert not row_visible and not can_proceed


def test_bva_01_just_below_minimum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 0, record, capture=True)


def test_bva_02_at_minimum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 1, record)


def test_bva_03_just_above_minimum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 2, record)


def test_bva_04_just_below_maximum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 98, record)


def test_bva_05_at_maximum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 99, record, capture=True)


def test_bva_06_just_above_maximum(browser, target, record):
    open_cart(browser, target)
    cart_quantity(browser, 100, record)


def test_chk_01_guest_to_billing(browser, target, record):
    open_cart(browser, target)
    click(browser, "proceed-1")
    visible(browser, "email")
    submit_login(browser, DEMO_EMAIL, DEMO_PASSWORD)
    click(browser, "proceed-2")
    visible(browser, "city")
    record("Cart > sign-in form > authenticated continue action > billing form with city field.")


def test_chk_02_blank_required_billing(browser, target, record):
    open_cart(browser, target)
    click(browser, "proceed-1")
    submit_login(browser, DEMO_EMAIL, DEMO_PASSWORD)
    click(browser, "proceed-2")
    city = visible(browser, "city")
    fill(city, "")
    proceed = visible(browser, "proceed-3")
    enabled = proceed.is_enabled()
    if enabled:
        proceed.click()
        WebDriverWait(browser, 8).until(
            lambda d: not displayed(d, "city") or form_feedback(d) or city.get_property("validationMessage"),
            "billing validation or advancement",
        )
    stayed = displayed(browser, "city")
    record(f"Billing form visible after attempting to continue with blank city: {stayed}. Continue enabled with blank city: {enabled}.")
    assert stayed

