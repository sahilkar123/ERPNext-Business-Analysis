# ERPNext Selling • Customer management

**Mini business requirements document**  
Sahil Kar · 26 December 2026 · Draft 0.1 · Frappe Cloud trial

## 1. Business objective

A sales executive needs a reliable customer record before preparing a quotation. The executive should be able to find an existing customer, create a new one when needed and correct contact details without changing unrelated information.

## 2. Problem and impact

During a trial, a tester saved `12345` as a customer’s mobile number and confirmed that it remained on the record. An incomplete number could prevent a sales representative from reaching a customer. No failed calls or messages were measured.

## 3. Scope and stakeholders

This review covers customer creation, contact editing, duplicate handling and customer search. Quotations, delivery and invoicing are separate workflows.

| Proposed stakeholder | Responsibility |
|---|---|
| Sales executive | Enter, find and update customer details |
| Sales manager | Decide which contact details are necessary for follow-up |
| ERP administrator | Confirm naming rules and applicable phone formats |

## 4. Requirements and evidence

These draft requirements reflect a training exercise. They have not been approved by ERPNext maintainers.

| ID | Business rule or requested behaviour | Evidence |
|---|---|---|
| BR-01 | Require a customer name. Show the saved customer in the list. | Name marked mandatory. Blank-name message needs confirmation. Creation passed. |
| BR-02 | Prevent an exact duplicate under the trial’s naming rules. | A second attempt with the same name was blocked. |
| BR-03 | Reject malformed email addresses when supplied. | The form rejected amitgmail.com. |
| BR-04 | Let staff edit an email or mobile number independently. | Tester confirmed that editing one left the other unchanged. |
| BR-05 | Let staff find a customer by name. | Search field visible. Results not tested. |
| BR-06 | Proposed change: validate a supplied mobile number against the applicable country’s rules. | Five digits were accepted. Country selection and exceptions remain open. |

## 5. Decision needed

Which country should determine the validation rule when a number has no international prefix? Confirm whether short codes are allowed before marking the observed behaviour as a defect.

## 6. Proposed success check

For a customer explicitly set to India, reject an incomplete personal mobile number with a clear correction message, retain other fields and allow the user to correct the value. Confirm that an optional blank number still works.

## 7. Evidence source

The author reviewed the New Customer form and customer list and reported trial results. The installed versions were not recorded. See [ERPNext issue #53448](https://github.com/frappe/erpnext/issues/53448) for a related feature request.
