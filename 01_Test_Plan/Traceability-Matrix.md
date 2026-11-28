# Toolshop Requirements Traceability Matrix

The seven requirements come from the [test plan](Toolshop-Test-Plan.md). Each row follows the requirement through the executed checks to any reproduced defect. Final statuses include the two standard-build retries described in the [execution record](../03_Test_Execution/Toolshop-Execution.md).

| Requirement | Expected behavior | Executed cases | Standard pass | Seeded pass | Reproduced defects |
| --- | --- | --- | ---: | ---: | --- |
| CAT-01 | Find the exact product for a known query and show zero results for an unmatched query. | CAT-01, CAT-02 | 2/2 | 2/2 | — |
| CAT-02 | Show catalogue prices in ascending order when requested. | CAT-03 | 1/1 | 0/1 | [TS-001](../04_Defect_Reports/Toolshop-Defects.md#ts-001) |
| CAT-03 | Display readable English action and category labels. | CAT-04, CAT-05 | 2/2 | 0/2 | [TS-002](../04_Defect_Reports/Toolshop-Defects.md#ts-002), [TS-003](../04_Defect_Reports/Toolshop-Defects.md#ts-003) |
| AUTH-01 | Open the account for valid credentials, reject an incorrect password, and identify each missing field. | AUTH-01 to AUTH-03 | 3/3 | 2/3 | [TS-004](../04_Defect_Reports/Toolshop-Defects.md#ts-004) |
| CART-01 | Add an item, recalculate the total after a quantity change, and remove the only item. | CART-01 to CART-03 | 3/3 | 2/3 | [TS-005](../04_Defect_Reports/Toolshop-Defects.md#ts-005) |
| CART-02 | Accept quantities from 1 to 99 inclusive in the cart field. | BVA-01 to BVA-06 | 6/6 | 3/6 | [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006) |
| CHK-01 | Reach billing after sign-in and prevent checkout from advancing when City is blank. | CHK-01, CHK-02 | 2/2 | 2/2 | — |
| **Total** | **7 project requirements** | **19 cases** | **19/19** | **11/19** | **6 defects** |

All seven project requirements have a case with a final result on both builds. Three boundary failures share TS-006 because they concern the same quantity control. The numbers describe the scoped customer workflows and recorded Chrome runs.

[Case design](../02_Test_Case_Design/Toolshop-Test-Cases.md) · [Selenium implementation](../05_Test_Automation/test_toolshop.py) · [Run summary](../06_Test_Reports/Execution-Summary.md)
