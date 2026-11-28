# Demonstration Walkthrough

1. Open the portfolio and explain why the two hosted Toolshop builds are relevant to the same functional scope.
2. Show the requirement-to-case mapping. Walk through catalogue and sign-in equivalence classes, the sign-in decision table, cart boundary values, and the checkout state diagram.
3. Compare the standard and seeded screenshots and pick one cart defect to reproduce in a fresh browser.
4. Run one short Selenium case on each build and explain the assertion and test evidence.

```powershell
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build standard -k test_cat_04 -q
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build seeded -k test_cat_04 -q
```

## Suggested team verification

| Team member | Verification work |
| --- | --- |
| Mayur P Shenoy | Check the plan scope and run the [catalogue verification](../01_Test_Plan/Toolshop-Test-Plan.md#catalogue-verification). |
| Manjunath Patil | Rerun the [cart and quantity verification](../02_Test_Case_Design/Toolshop-Test-Cases.md#cart-operations-and-quantity-verification). |
| Nishant Pai | Rerun [sign-in and checkout through billing](../05_Test_Automation/README.md#sign-in-and-billing-verification). |
| Devesh Jha | Use the [defect evidence map](../07_Screenshots/README.md#defect-evidence-map) to review screenshots and reconcile execution totals. |

After a member runs their checks, they can commit their verified notes, revised cases, or new evidence from their own GitHub account.
