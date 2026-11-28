# Toolshop Defect Reports

6 issues were observed in the Sprint 5 build with seeded defects. The paired standard-build cases passed.
Medium severity denotes a functional workflow impact. Low severity denotes misleading UI copy or validation feedback.

<a id="ts-001"></a>
## TS-001 Ascending price sorting displays descending prices

**Severity** — Medium. **Status** — Reproduced. **Cases** — CAT-03.

**Reproduce** — Open the home page, select Price (Low - High), and read the visible prices from the first result to the last.

**Expected** — Visible prices are nondecreasing.

**Observed on the seeded build**

- CAT-03 — 9 visible prices: $125.23, $119.24, $100.79, $80.19, $73.59, $66.54, $58.48, $48.41, $46.50.

**Impact** — Customers selecting lower-priced items see the most expensive items on the page first.

**Paired evidence**

- Standard — [CAT-03 screenshot](../07_Screenshots/standard/CAT-03.png)
- Seeded — [CAT-03 screenshot](../07_Screenshots/seeded/CAT-03.png)

<a id="ts-002"></a>
## TS-002 Contact and Search labels contain typos

**Severity** — Low. **Status** — Reproduced. **Cases** — CAT-04.

**Reproduce** — Open the English home page. Read the Contact navigation link and the action beside the search field.

**Expected** — The labels read Contact and Search.

**Observed on the seeded build**

- CAT-04 — Contact navigation: 'Contakt'. Search button: 'Serch'.

**Impact** — The misspellings make the navigation and search controls less clear.

**Paired evidence**

- Standard — [CAT-04 screenshot](../07_Screenshots/standard/CAT-04.png)
- Seeded — [CAT-04 screenshot](../07_Screenshots/seeded/CAT-04.png)

<a id="ts-003"></a>
## TS-003 Category menu exposes an undefined label

**Severity** — Low. **Status** — Reproduced. **Cases** — CAT-05.

**Reproduce** — Open the home page and click Categories in the navigation menu.

**Expected** — Every visible category has a readable name.

**Observed on the seeded build**

- CAT-05 — Visible category links: Hand Tools, Power Tools, UNDEFINED, Chainsaws, Rentals.

**Impact** — The label gives customers no indication of the category it opens.

**Paired evidence**

- Standard — [CAT-05 screenshot](../07_Screenshots/standard/CAT-05.png)
- Seeded — [CAT-05 screenshot](../07_Screenshots/seeded/CAT-05.png)

<a id="ts-004"></a>
## TS-004 Blank sign-in form omits field-specific messages

**Severity** — Low. **Status** — Reproduced. **Cases** — AUTH-03.

**Reproduce** — Open Sign in, leave email and password empty, and submit the form.

**Expected** — The form remains visible and identifies both required fields.

**Observed on the seeded build**

- AUTH-03 — Login remained open: True. Feedback: Invalid email or password.

**Impact** — Users cannot tell from the generic message which fields they must fill.

**Paired evidence**

- Standard — [AUTH-03 screenshot](../07_Screenshots/standard/AUTH-03.png)
- Seeded — [AUTH-03 screenshot](../07_Screenshots/seeded/AUTH-03.png)

<a id="ts-005"></a>
## TS-005 Removing the only cart item leaves it in the cart

**Severity** — Medium. **Status** — Reproduced. **Cases** — CART-03.

**Reproduce** — Open Combination Pliers, add one unit, open the cart, and click the red remove action in the item row.

**Expected** — The product row disappears and checkout becomes unavailable for the empty cart.

**Observed on the seeded build**

- CART-03 — Product row visible after removal: True. Checkout action visible: True.

**Impact** — The cart still lists the item and can present checkout after the user tried to empty it.

**Paired evidence**

- Standard — [CART-03 screenshot](../07_Screenshots/standard/CART-03.png)
- Seeded — [CART-03 screenshot](../07_Screenshots/seeded/CART-03.png)

<a id="ts-006"></a>
## TS-006 Cart input uses different minimum and maximum quantities

**Severity** — Medium. **Status** — Reproduced. **Cases** — BVA-01, BVA-04, BVA-05.

**Reproduce** — Add Combination Pliers and open the cart. In a fresh cart for each input, enter 0, 98, or 99. Inspect the quantity field's minimum, maximum, and native validity after typing.

**Expected** — The cart input has bounds of 1 to 99. Zero is invalid and 98 and 99 are valid.

**Observed on the seeded build**

- BVA-01 — Entered 0; field value 0; range 0 to 10; valid=True.
- BVA-04 — Entered 98; field value 98; range 0 to 10; valid=False.
- BVA-05 — Entered 99; field value 99; range 0 to 10; valid=False.

**Impact** — The interface marks zero valid and rejects high quantities allowed by the comparison build.

**Paired evidence**

- Standard — [BVA-01 screenshot](../07_Screenshots/standard/BVA-01.png), [BVA-05 screenshot](../07_Screenshots/standard/BVA-05.png)
- Seeded — [BVA-01 screenshot](../07_Screenshots/seeded/BVA-01.png), [BVA-05 screenshot](../07_Screenshots/seeded/BVA-05.png)
