# Toolshop Sprint 5 Test Plan

## Objective and scope

Evaluate customer-facing functional behavior on the standard Sprint 5 and the Sprint 5 build with seeded defects. Use the standard build as a reference for the same assertions, plus the published Sprint 5 feature documentation. The expected English labels act as explicit usability oracles.

| Requirement | Expected outcome |
| --- | --- |
| CAT-01 | Catalogue search returns matching products for a known query and shows the empty-results state for a query with no matches. |
| CAT-02 | Price ascending sort displays products in nondecreasing price order on the current page. |
| CAT-03 | The English navigation labels and search action are consistent with their purpose. |
| AUTH-01 | Valid demo credentials open the customer account. Invalid or missing credentials keep the login form available and show validation feedback. |
| CART-01 | Items can move from a product detail page into the cart and be removed. Changing quantity recalculates the cart line total. |
| CART-02 | A quantity entered in the cart respects the supported numeric range. |
| CHK-01 | The checkout path advances through cart and sign-in to the billing form. A required blank billing field keeps the user on the form. |

The suite stops before payment or order submission. Admin features, registration, external authentication, backend security, and load testing are outside the scope.

## Environment and test data

- Baseline and comparison are the two hosted [Toolshop sprint builds](https://github.com/testsmith-io/practice-software-testing/blob/main/docs/README.md).
- Chrome in headless mode on Windows with Selenium WebDriver and pytest. Each case gets a clean browser profile.
- Combination Pliers is the common catalogue fixture. A deliberately unmatched search token exercises the empty-results state. Use the published demo customer for sign-in and synthetic or prefilled address fields.
- Cases run sequentially within each target environment. No payment or order is submitted.

## Execution and reporting rules

Start when each demo can display product cards and the Chrome driver can launch. Mark an asserted functional mismatch as a failure. An unavailable target, broken fixture, or unconfirmed state is blocked and requires a rerun. Archive run logs and attach a screenshot to each reproducible defect where available. Finish when both builds have recorded outcomes and each reported defect has a case ID, expected and observed results, and reproduction steps.

## Catalogue verification

Open the English catalogue on each build and confirm Combination Pliers is available. Run every check in a fresh browser session. Wait for the search or sort to complete before reading the result count or product cards.

| Cases | Compare across both builds |
| --- | --- |
| CAT-01, CAT-02 | For a known query, record whether the exact product appears. Other related results can differ between builds. For the unmatched query, record the zero-result message and the absence of product cards. |
| CAT-03 | Select **Price (Low - High)** and record the visible prices in display order. Check each adjacent pair for nondecreasing order so the result remains useful if catalogue prices change. |
| CAT-04, CAT-05 | Record the exact Contact and Search labels, then inspect the Categories menu for readable names. Capture the menu while it is open. |

The recorded run matched Combination Pliers on both builds, even though the standard build returned one card and the seeded build returned four. The sorting and label comparisons account for TS-001 through TS-003. [Case catalogue](../02_Test_Case_Design/Toolshop-Test-Cases.md) · [Recorded execution](../03_Test_Execution/Toolshop-Execution.md)

## Risks

Hosted builds and seed data can change. Record the title and date, require the catalogue fixture before dependent actions, and compare the same case on both builds. Scope statements about a feature to the tested data and environment.

[Upstream Sprint 5 feature documentation](https://github.com/testsmith-io/practice-software-testing/blob/main/docs/sprints/sprint5.md)
