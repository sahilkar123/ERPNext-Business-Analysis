# Customer UAT log

Frappe Cloud trial · 26 December 2026 · Results based on tester feedback and the customer list screenshot.

| ID | Steps | Expected | Observed | Status |
|---|---|---|---|---|
| TC-001 · BR-01 | Save without Customer Name | Block save and identify missing name | Exact response unclear | Recheck |
| TC-002 · BR-01 | Save abc enterprise as Company | New row appears | Enabled company listed | Pass |
| TC-003 · BR-02 | Save the same name again | Block duplicate in trial | Duplicate message and no new entry | Pass |
| TC-004 · BR-03 | Enter amitgmail.com and save | Reject invalid format | Input rejected | Pass |
| TC-005 · BR-06 | Save 12345 and reopen | Proposed country rule would reject it for India | Value persisted | Needs decision |
| TC-006 · BR-04 | Change email and mobile separately | Untouched field stays the same | Tester confirmed independent edits | Pass for independence |
| TC-007 · BR-05 | Search abc enterprise, then an absent name and clear | Match, no match, full list | No result recorded | Pending |
| TC-008 · Exploratory | Disable a disposable test customer, check status, then restore | Status reflects each saved change | No result recorded | Pending |

For each retest, record the date, installed version and exact message. Remove personal details from screenshots before sharing.
