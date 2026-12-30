# Day 4 | ERPNext sales rules and test scenarios

**30 December 2026 · Business analysis portfolio · Test design**

**Objective:** Trace one accepted offer through a confirmed order and a customer invoice. Distinguish what was quoted, ordered, delivered, billed and paid.

**Evidence:** The item list confirms Dell Laptop (Lap-101). The trial rejected an incomplete quotation. The tester confirmed the amount calculation. See [execution log](Day-04-Test-Results.md) for pending checks.

## Practice setup

Use a sandbox company, a test Customer named ABC Technologies and a stock item Lap-101 (laptop, unit Nos). Create or select the Customer and Item first. Use INR, 10 units at ₹50,000 each, no discount, no tax, no advance and no payment. Expected total is ₹5,00,000. Use a future delivery date and a future payment due date.

This exercise assumes direct invoicing is allowed and Update Stock is off. No goods have been delivered. If the site requires a Delivery Note, record the difference and follow the configured flow. Avoid changing global settings.

## Workflow

```mermaid
flowchart TD
    A[Save Quotation draft] --> B[Submit offer]
    B --> C{Customer accepts?}
    C -->|No| D[Record loss or revise offer]
    C -->|Yes| E[Create Sales Order]
    E --> F[Review and submit order]
    F --> G[Create Sales Invoice]
    G --> H[Check due date and amount]
    H --> I[Submit invoice]
    I --> J[Review outstanding balance and order status]
```

## Required fields and defaults

These are the inputs needed for this exercise. Some are defaulted or calculated. Confirm the exact mandatory fields from the red asterisks and validation messages in the trial.

| Document | Required for this walkthrough | Defaults and conditional checks |
|---|---|---|
| Quotation | Company, Quotation To = Customer, party, date, item and quantity | Verify currency, unit and rate. Set Valid Till 15 days after the quotation date. A Lead can also receive a quote. |
| Sales Order | Company, Customer, order date, delivery date, item and quantity | Check Order Type = Sales, item-level delivery date, rate, currency and linked quotation. Check warehouse if required. |
| Sales Invoice | Company, Customer, posting date, item and billable quantity | Verify due date or payment terms, rate, receivable and income accounts, cost center and order reference. Warehouse is relevant if updating stock. |

## Expected status transitions

| Record | Trigger | Expected status |
|---|---|---|
| Quotation | Save → Submit → Confirm full linked order | Draft → Open → Ordered |
| Sales Order | Save → Submit → Bill in full without delivery | Draft → To Deliver and Bill → To Deliver |
| Sales Order, alternate path | Deliver in full first → Bill in full | To Bill → Completed |
| Sales Invoice | Save → Submit with future due date and no payment | Draft → Unpaid |
| Sales Invoice, later events | Partial payment → Full settlement | Partly Paid → Paid |

A quotation may expire after its validity date. An unpaid balance past its due date can become Overdue. Payment and delivery are separate events.

## Five business rules

| ID | Rule |
|---|---|
| BR-01 | A customer quotation must identify the recipient. Without a party, the offer must not be submitted. |
| BR-02 | For this conversion path, create the linked Sales Order from a submitted quotation after buyer acceptance. A draft quote is not a confirmed offer. |
| BR-03 | A confirmed order must identify a Customer and carry the agreed item, quantity, rate and delivery commitment. Check transferred values before submission. |
| BR-04 | Only submitted linked invoices contribute to billed progress. Billing part of an order leaves the remainder available for invoicing. |
| BR-05 | Full billing does not establish delivery or payment. With no stock movement or payment, the fully billed order still awaits delivery and the invoice remains unpaid. |

## Five test scenarios

Run in sequence in a trial with create and submit permissions. Refresh linked records before checking status.

| ID / Rule | Action | Expected result | Actual result |
|---|---|---|---|
| TC-01 / BR-01 | Select Customer as the recipient type. Leave the party and item blank and try to save. Repeat with a valid item to isolate the customer check. | The missing party prevents submission. Record the exact message or disabled action. | See [log](Day-04-Test-Results.md) |
| TC-02 / BR-02 | Select ABC Technologies, add 10 laptops and save. Check the draft actions. Submit the quotation and inspect Create again. | Draft becomes Open. The submitted offer provides Create → Sales Order. | See [log](Day-04-Test-Results.md) |
| TC-03 / BR-03 | Simulate acceptance. Create the linked order, check mapped values, enter a future delivery date, save and submit. | ABC Technologies, Lap-101, 10 × ₹50,000 and ₹5,00,000 match. The order awaits delivery and billing. Recheck the quotation for Ordered. | See [log](Day-04-Test-Results.md) |
| TC-04 / BR-04 | From the submitted order select Create → Sales Invoice. Set quantity to 6, verify Update Stock is off and save. Check billing before and after submission. | Draft leaves billing at 0%. After submission ₹3,00,000 is billed (60%). Four units worth ₹2,00,000 remain to bill. | See [log](Day-04-Test-Results.md) |
| TC-05 / BR-05 | From the same order invoice the remaining 4 units, keeping Update Stock off. Submit without payment. Check both invoices and the order. | Billing reaches 100% and delivery remains 0%. Order shows To Deliver. Both invoices show Unpaid, with ₹5,00,000 outstanding in total. | See [log](Day-04-Test-Results.md) |

## Evidence to collect

For each test, record the document reference, actual status, amounts, validation message if any and Pass or Fail. Remove identifying information before publishing screenshots. If a site setting blocks a step, record Blocked and describe the setting.

## Learning outcome

I mapped the difference between a saved draft and a submitted transaction and designed checks for partial billing, delivery and payment. The key reconciliation is ₹3,00,000 + ₹2,00,000 = ₹5,00,000 billed, with zero delivered and zero paid in the example.

[Quotation guide](https://docs.frappe.io/erpnext/quotation) · [Sales Order guide](https://docs.frappe.io/erpnext/sales-order) · [Sales Invoice guide](https://docs.frappe.io/erpnext/sales-invoice)
