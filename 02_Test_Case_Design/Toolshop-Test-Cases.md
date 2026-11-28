# Toolshop Functional Test Cases

Run each case with a clean Chrome profile on each build. Unless specified, begin on the home page. The catalogue and cart cases use the seeded Combination Pliers fixture.

| Case | Requirement | Technique | Test action and data | Expected result |
| --- | --- | --- | --- | --- |
| CAT-01 | CAT-01 | Equivalence partitioning | Search for Combination Pliers. | The exact product appears among the visible results. |
| CAT-02 | CAT-01 | Equivalence partitioning | Search for `stportfolio-no-match-7231`. | Zero product cards and an empty-results message. |
| CAT-03 | CAT-02 | Functional | Select Price (Low - High). | The visible prices are in nondecreasing order. |
| CAT-04 | CAT-03 | Functional | Read the Contact link and Search button in English. | Labels display Contact and Search. |
| CAT-05 | CAT-03 | Functional | Open the Categories menu. | Each displayed category has a readable label. |
| AUTH-01 | AUTH-01 | Equivalence partitioning and decision table | Sign in with the published customer account and valid password. | The account page opens. |
| AUTH-02 | AUTH-01 | Equivalence partitioning and decision table | Sign in with the same email and an incorrect password. | Sign-in is rejected and the login form remains available. |
| AUTH-03 | AUTH-01 | Equivalence partitioning and decision table | Submit with email and password empty. | Each missing field has required-field feedback and the login form remains available. |
| CART-01 | CART-01 | State transition | Open Combination Pliers, add one, and open the cart. | One line for Combination Pliers appears with quantity 1. |
| CART-02 | CART-01 | Functional | Set the cart quantity to 2 and leave the field. | The total is twice the initial one-item price. |
| CART-03 | CART-01 | State transition | Remove the only item from the cart. | Its row disappears and checkout cannot proceed. |
| BVA-01 | CART-02 | Boundary value analysis | Enter 0 in the cart quantity field. | Field marks the value invalid. |
| BVA-02 | CART-02 | Boundary value analysis | Enter 1 in the cart quantity field. | Field marks the value valid. |
| BVA-03 | CART-02 | Boundary value analysis | Enter 2 in the cart quantity field. | Field marks the value valid. |
| BVA-04 | CART-02 | Boundary value analysis | Enter 98 in the cart quantity field. | Field marks the value valid. |
| BVA-05 | CART-02 | Boundary value analysis | Enter 99 in the cart quantity field. | Field marks the value valid. |
| BVA-06 | CART-02 | Boundary value analysis | Enter 100 in the cart quantity field. | Field marks the value invalid. |
| CHK-01 | CHK-01 | State transition | Continue from a guest cart, sign in with the demo account, and proceed. | Checkout displays the billing form. |
| CHK-02 | CHK-01 | Negative validation | Clear City on the billing form and attempt to continue. | Checkout stays on the billing form. |

The boundary cases read the browser's validity state for the cart quantity input. The comparison uses the standard build's displayed 1 to 99 range and the [upstream update-cart validation](https://github.com/testsmith-io/practice-software-testing/blob/main/sprint5/API/app/Http/Controllers/CartController.php). The cases exercise the UI field constraint.

## Cart operations and quantity verification

1. Start with a fresh browser profile. Open Combination Pliers, add one, and open the cart. Confirm that the product row shows quantity 1 for CART-01.
2. For CART-02, record the one-item total, enter 2, and leave the field. Check that the new total is double the starting total. Both builds recorded $14.15 and $28.30.
3. For CART-03, use a fresh one-item cart and click its remove control. Check both the product row and the **Proceed to checkout** action. The standard run removed both, while the seeded run retained both. [TS-005](../04_Defect_Reports/Toolshop-Defects.md#ts-005)
4. For BVA-01 through BVA-06, start with a fresh one-item cart for each value. Record the entered value, the field's minimum and maximum, and native validity before leaving the field. The recorded limits were 1–99 on the standard build and 0–10 on the seeded build. The decisions for 0, 98, and 99 differed and are grouped under [TS-006](../04_Defect_Reports/Toolshop-Defects.md#ts-006).

A timeout while adding the item blocks the setup for a boundary case. The standard run's BVA-03 and BVA-04 outcomes come from fresh-session retries after those setup timeouts. [Cart screenshots](../07_Screenshots/README.md) · [Standard retry record](../03_Test_Execution/evidence/standard-retry.json)

## Sign-in decision table

| Condition or action | AUTH-01 | AUTH-02 | AUTH-03 |
| --- | --- | --- | --- |
| Both inputs present | Yes | Yes | No |
| Credentials match | Yes | No | Not applicable |
| Open customer account | Yes | No | No |
| Display rejection or required-field feedback | No | Rejection | Required fields |

The decisions cover three representative rules. Single-field omissions are outside this case set.

## Checkout state transitions

```mermaid
stateDiagram-v2
    [*] --> Product
    Product --> Cart: add item
    Cart --> EmptyCart: remove only item
    Cart --> SignIn: continue as guest
    SignIn --> Billing: sign in and continue
    Billing --> Billing: blank city blocks continuation
```
