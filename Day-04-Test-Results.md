# Day 4 | Trial execution log

**Environment** — ERPNext practice site. Use the same test customer throughout. Avoid publishing personal data or tenant URLs.

| Case | Result | Evidence or next check |
|---|---|---|
| TC-01 · Required fields | Partial | Save was blocked. Missing Fields listed Customer, Item Name, UOM and UOM Conversion Factor. Repeat with only Customer blank to isolate the rule. |
| TC-02 · Valid quotation | Partial | Tester confirmed correct calculation. Check the saved ID, Draft, then Open after submission. |
| TC-03 · Order conversion | Pending | Compare the customer, Lap-101, quantity, rate, delivery date and linked quote before submission. |
| TC-04 · Partial invoice | Pending | Verify 60% billed after submission of 6 units. |
| TC-05 · Remaining invoice | Pending | Verify 100% billed after 4 more units. Check delivery and payment separately. |

## Trial evidence to record

| Document | Reference | Before submit | After submit | Observed amount or % |
|---|---|---|---|---|
| Quotation | | | | |
| Sales Order | | | | |
| First invoice | | | | |
| Second invoice | | | | |

## Independent calculation check

On Windows, open this folder in a terminal and run `py sales_calculator.py`. For automated checks run `py -m unittest -v`. These calculations use a single item at a fixed rate without discounts or taxes. They do not connect to ERPNext or verify its statuses.
