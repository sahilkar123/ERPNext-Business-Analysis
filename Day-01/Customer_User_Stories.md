# Customer user stories and acceptance criteria

## US-01 · Register a customer · BR-01, BR-02

As a sales executive, I want to register a buyer once so I can reuse that record for future orders.

- Given an empty Customer Name, when I save, the form identifies the missing name and creates no record.
- Given valid details and a unique name, when I save, the new customer appears in the list.
- Given the trial naming rules, when I repeat the same customer name, the form warns me and creates no duplicate.

## US-02 · Correct contact details · BR-03, BR-04

As a sales executive, I want to correct one contact field without losing the other.

- When I enter amitgmail.com, the form rejects the malformed address.
- When I change only the email and reopen the customer, the new email and original mobile number appear.
- When I change only the mobile number and reopen the customer, the original email and new number appear.

## US-03 · Find a customer · BR-05

As a sales executive, I want to find a customer by name so I can use the right record.

- An exact search for abc enterprise returns the existing customer.
- A search for a nonexistent name returns no matches. Clearing the filter restores the list.

## US-04 · Check mobile numbers · BR-06 · Proposed

As a sales executive, I want an explanation when a mobile number is incomplete so I can correct it before saving.

- Given India as the confirmed country and a standard mobile number field, entering 12345 blocks saving and displays a correction message.
- Correcting the number lets the user continue without retyping unrelated fields.
- Leaving an optional mobile field empty does not block saving.
