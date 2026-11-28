# Recorded Toolshop Test Execution

Executed on 28 November 2026 (IST) with Chrome 158.0.8127.38, Selenium WebDriver 4.54.0, and pytest 9.2.0. Each case used a fresh headless Chrome profile.

| Build | Started (IST) | Finished (IST) | Pass | Fail | Blocked | Raw record |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Standard | 2026-11-28T20:28:30+05:30 | 2026-11-28T20:31:49+05:30 | 19 | 0 | 0 | [JSON](evidence/standard.json) |
| Seeded | 2026-11-28T20:28:30+05:30 | 2026-11-28T20:30:47+05:30 | 11 | 8 | 0 | [JSON](evidence/seeded.json) |

On the standard build, BVA-03 and BVA-04 were initially blocked while waiting for Add to cart. Both passed in fresh Chrome sessions on retry. The summary counts the final result for each case.
[Initial standard run](evidence/standard-initial.json) · [Standard retry](evidence/standard-retry.json)

Expected outcomes are in the [test case catalogue](../02_Test_Case_Design/Toolshop-Test-Cases.md).
The automation README contains the [reproduction commands](../05_Test_Automation/README.md).

| Case | Standard outcome and observation | Seeded outcome and observation | Defect |
| --- | --- | --- | --- |
| CAT-01 | **PASS**. Search returned 1 visible result(s): Combination Pliers. | **PASS**. Search returned 4 visible result(s): Combination Pliers, Long Nose Pliers, Pliers, Slip Joint Pliers. |  |
| CAT-02 | **PASS**. 0 product cards. Message: 0 products found for 'stportfolio-no-match-7231' | **PASS**. 0 product cards. Message: 0 products found for 'stportfolio-no-match-7231' |  |
| CAT-03 | **PASS**. 9 visible prices: $3.55, $3.95, $4.65, $4.92, $5.55, $6.25, $7.23, $7.99, $9.17. | **FAIL**. 9 visible prices: $125.23, $119.24, $100.79, $80.19, $73.59, $66.54, $58.48, $48.41, $46.50. | [TS-001](../04_Defect_Reports/Toolshop-Defects.md#ts-001) |
| CAT-04 | **PASS**. Contact navigation: 'Contact'. Search button: 'Search'. | **FAIL**. Contact navigation: 'Contakt'. Search button: 'Serch'. | [TS-002](../04_Defect_Reports/Toolshop-Defects.md#ts-002) |
| CAT-05 | **PASS**. Visible category links: Hand Tools, Power Tools, Other, Special Tools, Rentals. | **FAIL**. Visible category links: Hand Tools, Power Tools, UNDEFINED, Chainsaws, Rentals. | [TS-003](../04_Defect_Reports/Toolshop-Defects.md#ts-003) |
| AUTH-01 | **PASS**. The demo customer reached the account route at https://practicesoftwaretesting.com/account. | **PASS**. The demo customer reached the account route at https://with-bugs.practicesoftwaretesting.com/#/account. |  |
| AUTH-02 | **PASS**. Login form visible: True. Feedback: Invalid email or password. | **PASS**. Login form visible: True. Feedback: Invalid email or password. |  |
| AUTH-03 | **PASS**. Login remained open: True. Feedback: Email is required \| Password is required. | **FAIL**. Login remained open: True. Feedback: Invalid email or password. | [TS-004](../04_Defect_Reports/Toolshop-Defects.md#ts-004) |
| CART-01 | **PASS**. Cart contains 'Combination Pliers' at quantity 1. | **PASS**. Cart contains 'Combination Pliers' at quantity 1. |  |
| CART-02 | **PASS**. Initial cart total $14.15; quantity set to 2; displayed cart total $28.30. | **PASS**. Initial cart total $14.15; quantity set to 2; displayed cart total $28.30. |  |
| CART-03 | **PASS**. Product row visible after removal: False. Checkout action visible: False. | **FAIL**. Product row visible after removal: True. Checkout action visible: True. | [TS-005](../04_Defect_Reports/Toolshop-Defects.md#ts-005) |
| BVA-01 | **PASS**. Entered 0; field value 0; range 1 to 99; valid=False. | **FAIL**. Entered 0; field value 0; range 0 to 10; valid=True. | [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006) |
| BVA-02 | **PASS**. Entered 1; field value 1; range 1 to 99; valid=True. | **PASS**. Entered 1; field value 1; range 0 to 10; valid=True. |  |
| BVA-03 | **PASS**. Entered 2; field value 2; range 1 to 99; valid=True. | **PASS**. Entered 2; field value 2; range 0 to 10; valid=True. |  |
| BVA-04 | **PASS**. Entered 98; field value 98; range 1 to 99; valid=True. | **FAIL**. Entered 98; field value 98; range 0 to 10; valid=False. | [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006) |
| BVA-05 | **PASS**. Entered 99; field value 99; range 1 to 99; valid=True. | **FAIL**. Entered 99; field value 99; range 0 to 10; valid=False. | [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006) |
| BVA-06 | **PASS**. Entered 100; field value 100; range 1 to 99; valid=False. | **PASS**. Entered 100; field value 100; range 0 to 10; valid=False. |  |
| CHK-01 | **PASS**. Cart > sign-in form > authenticated continue action > billing form with city field. | **PASS**. Cart > sign-in form > authenticated continue action > billing form with city field. |  |
| CHK-02 | **PASS**. Billing form visible after attempting to continue with blank city: True. Continue enabled with blank city: False. | **PASS**. Billing form visible after attempting to continue with blank city: True. Continue enabled with blank city: False. |  |
