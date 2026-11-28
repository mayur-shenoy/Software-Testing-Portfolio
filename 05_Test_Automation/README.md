# Selenium Automation

Install Python 3.11 or newer and Google Chrome. Selenium Manager resolves a driver for the installed Chrome. The suite uses the fixture's headless browser and the app's `data-test` selectors.

From the portfolio root on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r 05_Test_Automation/requirements.txt
$env:SE_SKIP_DRIVER_IN_PATH = 'true'
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build standard -q
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build seeded -q
```

A failed assertion represents an observed behavior mismatch. The seeded demo is expected to return a nonzero pytest exit code when a defect is reproduced. A driver, selector, or fixture exception is recorded as blocked. To update the JSON execution record and selected screenshots, add `--save-evidence` to the command. Review changed evidence before committing it.

