# Day 3 | ERPNext sales workflow and dependencies

**Business analyst practice · CRM and Selling · 29 December 2026**

## Observed AS-IS flow

CRM → Lead → Add Lead → Save → Lead list

I created a test lead for Mr Rahul Sharma. The list showed ID `CRM-LEAD-2026-00001` and status **Lead**. Organization Name and Territory appeared blank. This single record does not establish whether those fields are optional for every lead type.

**Business question:** If a person represents a company, how can the sales team avoid creating a duplicate customer when the organization name is missing?

## Sales workflow draft

Only the Lead step has been verified in the trial. The diagram follows a customer-first example. The remaining steps are planned checks.

```mermaid
flowchart TD
    L["Lead saved • verified"] --> C["Create or select Customer"]
    C --> Q["Prepare Quotation"]
    I["Item, quantity and rate"] --> Q
    Q --> D{"Customer response"}
    D -->|Revise| Q
    D -->|Decline| E["Stop follow-up on this offer"]
    D -->|Accept| S["Create Sales Order"]
    S --> V["Verify details before submission"]
```

## Dependency matrix

| Record | Inputs and dependencies | What to verify |
|---|---|---|
| Lead | Enquiry and prospect details | Saved record and visible status verified |
| Customer | Existing customer or new customer details. A Lead is optional. | Compare the name, contact details and lead reference after conversion |
| Quotation | Lead or Customer, item, quantity and rate | Check the recipient, validity date and subtotal |
| Sales Order | Company, Customer, item and delivery details. A Quotation is optional. | Compare the order against the accepted quote and distinguish Draft from Submitted |

## Planned walkthrough

Use fictional buyer ABC Technologies and a laptop item. Assume no discounts.

- [ ] Check for an existing customer before creating one from the Lead. Record which fields transfer and whether the Lead status changes.
- [ ] Quote 10 laptops at ₹50,000 each. Expected subtotal before tax is ₹5,00,000.
- [ ] Change the quantity to 9 and check for ₹4,50,000. Restore 10 before proceeding.
- [ ] Simulate acceptance in the trial. Create a draft Sales Order from the submitted quote and compare buyer, item, quantity, rate and delivery date.
- [ ] Record actual outcomes and update the AS-IS diagram with the verified path.

## Learning outcomes

I learned to trace an enquiry by its Lead ID, distinguish a price proposal from a confirmed order, and identify which steps in a sales workflow are optional. A quotation can be addressed to a Lead, while a Sales Order requires a Customer.

[Lead guide](https://docs.frappe.io/erpnext/lead) · [Quotation guide](https://docs.frappe.io/erpnext/quotation) · [Sales Order guide](https://docs.frappe.io/erpnext/sales-order)
