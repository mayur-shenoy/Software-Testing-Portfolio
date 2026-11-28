# Toolshop Sprint 5 Software Testing Portfolio

**Software Testing (ISE734)** · Department of Information Science and Engineering · Ramaiah Institute of Technology · 2026–2027

Can a shopper find the right product, sign in, and trust what the cart shows at checkout? This portfolio tests those workflows on two hosted versions of Toolshop Sprint 5. The same **19 Selenium cases** passed on the standard build. Eight failed on the build with seeded defects, leading to **six distinct defect reports**, each with reproduction steps and observed evidence.

[Word report](06_Test_Reports/Toolshop%20Software%20Testing%20Report.docx) · [Execution log](03_Test_Execution/Toolshop-Execution.md) · [Defect reports](04_Defect_Reports/Toolshop-Defects.md) · [Run the suite](#run-the-suite)

## Problem statement

An online storefront needs to give shoppers accurate product results and keep the cart consistent with their actions. Reversed price sorting can hide lower-priced tools. Unclear sign-in feedback makes it harder to correct a form, and a failed removal can leave an unwanted item in the cart.

This project tests whether the same customer actions produce the expected results across Toolshop's two Sprint 5 deployments. Each case records the action, the expected response, and the observed response, making it possible to reproduce a discrepancy from the portfolio.

## Application under test

Toolshop Sprint 5 is the demo storefront hosted by Testsmith on **Practice Software Testing**. The public homepage opens directly to the tool catalogue, where visitors can browse product cards, search by name, select categories, and sort by price. A shopper can open a product, add it to the cart, and continue through sign-in, billing, and payment. Our Selenium cases use **Combination Pliers** as the common cart fixture and follow the guest checkout through billing.

The hosted application uses Angular 20 with Bootstrap 5, a Laravel 12 API on PHP 8.3, and MariaDB 10.6. Selenium drives Chrome through the customer interface and checks visible feedback and browser input validity. [Toolshop source](https://github.com/testsmith-io/practice-software-testing) · [Architecture and hosted versions](https://github.com/testsmith-io/practice-software-testing/blob/main/docs/README.md)

| Deployment | How the portfolio uses it |
| --- | --- |
| [Toolshop Sprint 5 Standard](https://practicesoftwaretesting.com/) | Establishes the reference behavior for the customer workflows and provides a comparison for each observed result. |
| [Toolshop Sprint 5 with seeded defects](https://with-bugs.practicesoftwaretesting.com/) | Runs the same cases to show how changes in behavior surface as specific assertion failures. |

```mermaid
flowchart LR
    A["Pytest cases"] --> B["Selenium and Chrome"]
    B --> C["Standard Toolshop"]
    B --> D["Toolshop with seeded defects"]
    C --> E["Case results and screenshots"]
    D --> E
    E --> F["Comparison and defect reports"]
```

## Test scope and design

The suite covers four customer modules, from the catalogue through billing-address validation. Payment, order submission, administration, and cross-browser compatibility are outside this run. [Test plan](01_Test_Plan/Toolshop-Test-Plan.md)

| Module | What the tests verify | Case IDs |
| --- | --- | --- |
| Catalogue | A matching search includes the requested product. An unmatched search returns zero results. Low-to-high sort orders the displayed prices, and English control labels are readable. | CAT-01 to CAT-05 |
| Sign-in | Valid demo credentials open the account. A wrong password is rejected. Submitting both fields blank should identify each missing field. | AUTH-01 to AUTH-03 |
| Cart | Adding an item creates a cart row. Changing the quantity recalculates the total. Removing the only item empties the cart and removes the checkout action. | CART-01 to CART-03 |
| Cart quantity | The quantity input accepts values inside the inclusive range 1–99 and marks the tested out-of-range values invalid. | BVA-01 to BVA-06 |
| Checkout | A guest can advance through sign-in to billing. Clearing City prevents continuation. | CHK-01 to CHK-02 |

- **Equivalence partitioning** covers matching and unmatched searches, valid credentials, a wrong password, and blank credentials.
- **Boundary value analysis** checks `0`, `1`, `2`, `98`, `99`, and `100` around the standard cart range.
- **Decision-table testing** maps credential presence and validity to the expected sign-in result and feedback.
- **State-transition testing** follows the product into the cart, checks the empty-cart state after removal, and verifies the guest checkout path through billing.

Each of the seven scoped requirements maps to executed cases and any associated defect. [Requirements traceability matrix](01_Test_Plan/Traceability-Matrix.md) · [Case catalogue and test designs](02_Test_Case_Design/Toolshop-Test-Cases.md)

## Execution results

Recorded on **28 November 2026** with headless Chrome 158.0.8127.38 on Windows. Each case used a fresh browser profile.

| Build | Passed | Failed | Blocked at closure | Pass rate |
| --- | ---: | ---: | ---: | ---: |
| Standard | 19 | 0 | 0 | 100.0% |
| Seeded defects | 11 | 8 | 0 | 57.9% |

Two standard-build boundary cases initially timed out during cart setup. Both passed in fresh sessions on retry. The execution log preserves the initial attempts and the final outcomes. [Case-by-case results and raw records](03_Test_Execution/Toolshop-Execution.md) · [Module-level results](06_Test_Reports/Execution-Summary.md)

| Defect | Seeded-build observation |
| --- | --- |
| [TS-001](04_Defect_Reports/Toolshop-Defects.md#ts-001) | Selecting **Price (Low - High)** displays the nine visible prices in descending order. |
| [TS-002](04_Defect_Reports/Toolshop-Defects.md#ts-002) | The **Contact** link and **Search** button read **Contakt** and **Serch**. |
| [TS-003](04_Defect_Reports/Toolshop-Defects.md#ts-003) | The **Categories** menu displays an `UNDEFINED` label. |
| [TS-004](04_Defect_Reports/Toolshop-Defects.md#ts-004) | Blank sign-in fields produce a generic credential error in place of separate required-field messages. |
| [TS-005](04_Defect_Reports/Toolshop-Defects.md#ts-005) | The only item stays in the cart after removal, and **Proceed to checkout** remains visible. |
| [TS-006](04_Defect_Reports/Toolshop-Defects.md#ts-006) | The cart input uses a range of 0–10. It marks 0 valid and 98 and 99 invalid. |

### Evidence for removing the only cart item

In **CART-03**, the suite adds one unit of Combination Pliers and clicks the remove action. It checks whether the item row and checkout action disappear. The paired screenshots capture what happened after the same action on each build.

| Standard build | Build with seeded defects |
| --- | --- |
| ![Standard build shows the empty-cart message after item removal](07_Screenshots/standard/CART-03.png) | ![Seeded build still shows Combination Pliers and Proceed to checkout after item removal](07_Screenshots/seeded/CART-03.png) |

[TS-005 reproduction steps](04_Defect_Reports/Toolshop-Defects.md#ts-005) · [All 20 indexed screenshots](07_Screenshots/README.md)

## Run the suite

Install Python 3.11 or newer and Google Chrome. Run the following commands from the portfolio root in Windows PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r 05_Test_Automation/requirements.txt
$env:SE_SKIP_DRIVER_IN_PATH = 'true'
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build standard -q
.\.venv\Scripts\python.exe -m pytest 05_Test_Automation --build seeded -q
```

The suite uses Selenium Manager to resolve the Chrome driver. Pytest returns a nonzero exit code when the seeded run reproduces failed assertions. For a short demonstration, add `-k test_cat_04` to each run to compare the labels. Add `--save-evidence` when you intend to refresh the recorded JSON and selected screenshots. [Automation guide](05_Test_Automation/README.md) · [Viva walkthrough](06_Test_Reports/Demonstration.md)

## Repository guide

| Folder | Where to start |
| --- | --- |
| [01 Test Plan](01_Test_Plan/) | [Scope and acceptance criteria](01_Test_Plan/Toolshop-Test-Plan.md) and [traceability matrix](01_Test_Plan/Traceability-Matrix.md). |
| [02 Test Case Design](02_Test_Case_Design/) | [Case catalogue](02_Test_Case_Design/Toolshop-Test-Cases.md), including the sign-in decision table and checkout state diagram. |
| [03 Test Execution](03_Test_Execution/) | [Execution log](03_Test_Execution/Toolshop-Execution.md) with actual observations, final statuses, and retry records. |
| [04 Defect Reports](04_Defect_Reports/) | [Reproduction steps, impact, and paired evidence](04_Defect_Reports/Toolshop-Defects.md). |
| [05 Test Automation](05_Test_Automation/) | [Selenium test code](05_Test_Automation/test_toolshop.py) and [browser setup and recording fixtures](05_Test_Automation/conftest.py). |
| [06 Test Reports](06_Test_Reports/) | [Word report](06_Test_Reports/Toolshop%20Software%20Testing%20Report.docx), [module summary](06_Test_Reports/Execution-Summary.md), and [demonstration](06_Test_Reports/Demonstration.md). |
| [07 Screenshots](07_Screenshots/) | [Capture index](07_Screenshots/README.md) organised by case and build. |

The [conclusion](Conclusion.md) summarises what the paired runs demonstrate and where the evidence ends.

## Team contributions and responsibilities

**Faculty guide** · Mrs. Kavya K S, Assistant Professor

Mayur set up the GitHub portfolio and selected Toolshop. Each member has an area to verify and present during the viva.

The linked commits document the verification work for each assigned area. All four commits were authored by `mayur-shenoy`.

| Student | GitHub | Assigned responsibility | Verification commit |
| --- | --- | --- | --- |
| Mayur P Shenoy | [mayur-shenoy](https://github.com/mayur-shenoy) | Test plan, scope, and catalogue checks, including search, sorting, and navigation labels. | [Catalogue verification](https://github.com/mayur-shenoy/Software-Testing-Portfolio/commit/39e0b892da231c66e7860aef3d6b372a7585da93) |
| Manjunath Patil | [Manjunath3155](https://github.com/Manjunath3155) | Cart operations and quantity boundaries, including the evidence for item removal and quantity validation. | [Cart and quantity checks](https://github.com/mayur-shenoy/Software-Testing-Portfolio/commit/27c2bd79da87fc5876bc18b752e3e573ded441dd) |
| Nishant Pai | [Nishpai](https://github.com/Nishpai) | Customer sign-in and checkout through billing, including the decision table and state-transition checks. | [Sign-in and billing checks](https://github.com/mayur-shenoy/Software-Testing-Portfolio/commit/eb16fa902a1814908a225970572a402352934961) |
| Devesh Jha | [DeveshJha-00](https://github.com/DeveshJha-00) | Defect reproduction steps, paired screenshots, and the reported execution totals. | [Defect evidence and results](https://github.com/mayur-shenoy/Software-Testing-Portfolio/commit/55af5fac6b8965c10376d3bc7b1c42da3d403f0e) |
