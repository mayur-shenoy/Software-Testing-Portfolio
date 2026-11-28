# Toolshop Execution Summary

On 28 November 2026, the Selenium suite executed the same 19 cases per build in headless Chrome 158.0.8127.38. Across 38 case executions, 30 passed, 8 failed, and 0 were blocked.

| Build | Passed | Failed | Blocked | Pass rate |
| --- | ---: | ---: | ---: | ---: |
| Standard | 19 | 0 | 0 | 100.0% |
| Seeded | 11 | 8 | 0 | 57.9% |

On the standard build, BVA-03 and BVA-04 were initially blocked while waiting for Add to cart. Both passed in fresh Chrome sessions on retry. The summary counts the final result for each case.

The failed comparisons support 6 distinct defects. The boundary-value observations for 0, 98, and 99 describe the same cart quantity constraint and share one report. The tests exercised the customer flow through the billing form. Results apply to the tested builds, data, and browser.

## Results by module

| Module | Case IDs | Standard pass | Seeded pass | Seeded fail | Defects |
| --- | --- | ---: | ---: | ---: | --- |
| Catalogue | CAT-01 to CAT-05 | 5/5 | 2/5 | 3 | TS-001 to TS-003 |
| Sign-in | AUTH-01 to AUTH-03 | 3/3 | 2/3 | 1 | TS-004 |
| Cart operations | CART-01 to CART-03 | 3/3 | 2/3 | 1 | TS-005 |
| Cart quantity | BVA-01 to BVA-06 | 6/6 | 3/6 | 3 | TS-006 |
| Checkout | CHK-01 to CHK-02 | 2/2 | 2/2 | 0 | — |

The catalogue and cart quantity checks account for six of the eight failures. Guest checkout reached billing on both builds, and a blank City kept the Continue action disabled. The checkout block covers the billing form and its validation.

[Requirements traceability matrix](../01_Test_Plan/Traceability-Matrix.md) · [Faculty-format Word report](Toolshop%20Software%20Testing%20Report.docx)


[Case-by-case execution](../03_Test_Execution/Toolshop-Execution.md) · [Defect reports](../04_Defect_Reports/Toolshop-Defects.md) · [Screenshots](../07_Screenshots/)
