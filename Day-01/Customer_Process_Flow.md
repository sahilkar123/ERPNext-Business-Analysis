# Customer registration

This draft workflow includes a proposed search before creation. The mobile validation proposal is separate.

```mermaid
flowchart TD
 A[Search customer name] --> B{Existing buyer?}
 B -->|Yes| C[Review customer details]
 C --> D[Use existing record]
 B -->|No| E[Select Add Customer]
 E --> F[Enter details and save]
 F --> G{Validation passes?}
 G -->|No| H[Review validation message]
 H -->|Correct input| F
 H -->|Duplicate| A
 G -->|Yes| I[Verify saved record in list]
```
