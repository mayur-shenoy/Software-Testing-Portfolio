# Toolshop Execution Screenshots

The captures are from the Selenium runs listed in the [execution record](../03_Test_Execution/Toolshop-Execution.md).

| Case | Standard | Seeded |
| --- | --- | --- |
| CAT-01 | [CAT-01 screenshot](../07_Screenshots/standard/CAT-01.png) | [CAT-01 screenshot](../07_Screenshots/seeded/CAT-01.png) |
| CAT-02 | [CAT-02 screenshot](../07_Screenshots/standard/CAT-02.png) | [CAT-02 screenshot](../07_Screenshots/seeded/CAT-02.png) |
| CAT-03 | [CAT-03 screenshot](../07_Screenshots/standard/CAT-03.png) | [CAT-03 screenshot](../07_Screenshots/seeded/CAT-03.png) |
| CAT-04 | [CAT-04 screenshot](../07_Screenshots/standard/CAT-04.png) | [CAT-04 screenshot](../07_Screenshots/seeded/CAT-04.png) |
| CAT-05 | [CAT-05 screenshot](../07_Screenshots/standard/CAT-05.png) | [CAT-05 screenshot](../07_Screenshots/seeded/CAT-05.png) |
| AUTH-03 | [AUTH-03 screenshot](../07_Screenshots/standard/AUTH-03.png) | [AUTH-03 screenshot](../07_Screenshots/seeded/AUTH-03.png) |
| CART-02 | [CART-02 screenshot](../07_Screenshots/standard/CART-02.png) | [CART-02 screenshot](../07_Screenshots/seeded/CART-02.png) |
| CART-03 | [CART-03 screenshot](../07_Screenshots/standard/CART-03.png) | [CART-03 screenshot](../07_Screenshots/seeded/CART-03.png) |
| BVA-01 | [BVA-01 screenshot](../07_Screenshots/standard/BVA-01.png) | [BVA-01 screenshot](../07_Screenshots/seeded/BVA-01.png) |
| BVA-05 | [BVA-05 screenshot](../07_Screenshots/standard/BVA-05.png) | [BVA-05 screenshot](../07_Screenshots/seeded/BVA-05.png) |

## Defect evidence map

Use the same case ID in the capture table and the execution log. The defect report explains the expected result and how to recreate the observed state.

| Defect | Case evidence | Detail to check |
| --- | --- | --- |
| [TS-001](../04_Defect_Reports/Toolshop-Defects.md#ts-001) | CAT-03 | The screenshot shows the sort selection. Use the recorded price sequence to verify the ordering. |
| [TS-002](../04_Defect_Reports/Toolshop-Defects.md#ts-002) | CAT-04 | Compare the spelling of Contact and Search across the two builds. |
| [TS-003](../04_Defect_Reports/Toolshop-Defects.md#ts-003) | CAT-05 | The seeded capture shows the open menu and its undefined label. |
| [TS-004](../04_Defect_Reports/Toolshop-Defects.md#ts-004) | AUTH-03 | Compare the two required-field messages with the generic rejection. |
| [TS-005](../04_Defect_Reports/Toolshop-Defects.md#ts-005) | CART-03 | Compare the empty standard cart with the product row and checkout action still visible on the seeded build. |
| [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006) | BVA-01, BVA-04, BVA-05 | The captures show the input values for BVA-01 and BVA-05. The JSON records field limits and validity for all three cases, including BVA-04. |

The seeded record contains eight failed assertions. BVA-01, BVA-04, and BVA-05 describe the same quantity-control defect, leaving six distinct findings. The initial standard run recorded 17 passes and two blocked setup attempts. Its retry passed both blocked cases, giving 19 final standard passes. [Standard initial run](../03_Test_Execution/evidence/standard-initial.json) · [Standard retry](../03_Test_Execution/evidence/standard-retry.json) · [Seeded raw results](../03_Test_Execution/evidence/seeded.json)
