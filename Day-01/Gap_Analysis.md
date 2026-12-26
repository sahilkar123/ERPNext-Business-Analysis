# Mobile number validation

| Question | Finding |
|---|---|
| What happened? | The New Customer form accepted 12345. The saved record retained the value. |
| What could go wrong? | A sales representative could be unable to reach the buyer. |
| What is proposed? | Validate supplied numbers using a confirmed country and explain how to correct invalid entries. |
| What remains undecided? | Country fallback, permitted short numbers and treatment of existing records. |
| How to verify? | Test an incomplete number, a valid test number, a blank optional field and a number with an international prefix. |

[Related feature request #53448](https://github.com/frappe/erpnext/issues/53448) covers incomplete customer numbers. Record the installed version before adding evidence. No public comment is claimed.

Customer Group and Territory appeared blank in one list row. Ask the sales manager whether reporting requires them before recommending any change.
