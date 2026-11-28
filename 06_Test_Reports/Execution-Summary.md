# Toolshop Execution Summary

On 28 November 2026, the Selenium suite executed the same 19 cases per build in headless Chrome 158.0.8127.38. Across 38 case executions, 30 passed, 8 failed, and 0 were blocked.

| Build | Passed | Failed | Blocked | Pass rate |
| --- | ---: | ---: | ---: | ---: |
| Standard | 19 | 0 | 0 | 100.0% |
| Seeded | 11 | 8 | 0 | 57.9% |

On the standard build, BVA-03 and BVA-04 were initially blocked while waiting for Add to cart. Both passed in fresh Chrome sessions on retry. The summary counts the final result for each case.

The failed comparisons support 6 distinct defects. The boundary-value observations for 0, 98, and 99 describe the same cart quantity constraint and share one report. The tests exercised the customer flow through the billing form. Results apply to the tested builds, data, and browser.

[Case-by-case execution](../03_Test_Execution/Toolshop-Execution.md) · [Defect reports](../04_Defect_Reports/Toolshop-Defects.md) · [Screenshots](../07_Screenshots/)
