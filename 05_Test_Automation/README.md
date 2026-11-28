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

## Sign-in and billing verification

From the configured Windows environment, run the five sign-in and billing cases on each build.

```powershell
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build standard -k 'test_auth_ or test_chk_' -q
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build seeded -k 'test_auth_ or test_chk_' -q
```

| Cases | Evidence to inspect |
| --- | --- |
| AUTH-01, AUTH-02 | A valid demo sign-in reaches the customer account. An incorrect password leaves sign-in displayed with rejection feedback. |
| AUTH-03 | Submit with both fields empty. Inspect feedback beside the email and password fields. In the recorded seeded run, the form stayed open and displayed only the generic credential error. |
| CHK-01, CHK-02 | Start in a guest cart, continue through sign-in, and verify that City appears on the billing form. In a fresh case, clear City and check that continuation is blocked. Finish the verification at billing. |

The recorded standard run passed all five cases. The seeded run passed both checkout cases and reproduced the missing field-specific feedback in AUTH-03. [Sign-in decision table](../02_Test_Case_Design/Toolshop-Test-Cases.md#sign-in-decision-table) · [TS-004 screenshots](../04_Defect_Reports/Toolshop-Defects.md#ts-004)
