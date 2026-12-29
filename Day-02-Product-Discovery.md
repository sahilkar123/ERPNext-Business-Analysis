# Day 2 | ERPNext product discovery

### Trial observations

I navigated from **Setup → Company → New Company → Details**. I inspected the unsaved form without creating a company.

| Area | What I observed | Question to verify |
|---|---|---|
| Company identity | Company, Abbr, Default Currency and Country had required markers. | Must the abbreviation be unique? |
| Tax details | GST Category was marked required. The form showed India, Unregistered and a default GST rate of 18%. | Does the selected category change the required fields? |
| Company structure | The form included Is Group and Parent Company. | Who manages the company hierarchy? |
| Cross-module settings | Tabs included Accounts, Accounts Closing, Buying and Selling, Stock and Manufacturing, and Print Options. | Which settings carry over to new transactions? |

The displayed defaults describe this trial only. Save-time validation and user permissions remain untested.

### Module map

The dashboard listed eight areas. The examples below describe their business purpose.

| Module | Business task | Example record or output |
|---|---|---|
| Selling | Confirm customer demand | Sales Order |
| Stock | Track goods dispatched | Delivery Note |
| Buying | Replenish shortfalls | Purchase Order |
| Accounts | Bill customers and record receipts | Sales Invoice, Payment Entry |
| Manufacturing | Plan production | Work Order |
| Projects | Coordinate tasks | Project, Task |
| Assets | Track company equipment | Asset |
| Quality | Inspect incoming or outgoing goods | Quality Inspection |

### Stakeholders and proposed roles

These are candidate roles for a distributor. Actual access depends on the trial configuration.

| Stakeholder | Candidate role | Discovery question |
|---|---|---|
| Customer | External stakeholder | Can the order arrive in two shipments? |
| Sales executive | Sales User | Where can I check availability before promising delivery? |
| Sales manager | Sales Manager | Who approves a split delivery? |
| Warehouse operator | Stock User | How do I identify the quantity still due? |
| Buyer | Purchase User | What triggers a replenishment order? |
| Supplier | External stakeholder | When can you supply the missing units? |
| Accountant | Accounts User | Should we bill the ordered or dispatched quantity? |
| Administrator | System Manager | Who can create, submit or cancel each document? |

### Next walkthrough | Partial delivery

A customer orders 10 keyboards at ₹800 each. Six are in stock. If the customer accepts a split shipment and billing follows dispatch, the first invoice should total ₹4,800 before tax. Four units worth ₹3,200 remain outstanding for delivery.

**Proposed flow** — Sales Order → Delivery Note → Sales Invoice → Payment Entry

Check whether the sales order shows four pending units after the first shipment. Verify the replenishment path with Buying. This scenario has not yet been run.

## References

- [ERPNext modules](https://frappe.io/erpnext/modules)
- [Roles and role profiles](https://docs.frappe.io/erpnext/role-and-role-profile)
- [Sales Order](https://docs.frappe.io/erpnext/sales-order)
- [Delivery Note](https://docs.frappe.io/erpnext/delivery-note)
