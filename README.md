# ERP Support Simulation | INC-104

A warehouse support case study using fictional data. Built as an AI-assisted portfolio exercise with Python and SQLite. No employer systems, records, or credentials were used.

- [Download the 39-second walkthrough (MP4)](./INC-104_ERP_Test_Demo.mp4)
- [Read the execution log](./INC-104_Execution.txt)

The simulated investigation shows why a warehouse-wide stock total can hide a discrepancy across individual bins, and why reconciling the records does not by itself unblock an order.

Open index.html offline. To reproduce with Python 3, run `python demo.py` from this directory. No packages or credentials required. The script loads case.sql into SQLite in memory, runs investigate.sql, checks the recovery and regenerates index.html from template.html.

## INC-104 | Picking blocked at A01
09:00 — A picker needs 24 cartons of RICE-05. The screen shows 32 but only 20 are present. Hold that line and pause movement in both bins. Check SKU, carton units, count time and open transfers before proposing a write-off.

09:08 — Both bins together contain 40 cartons. The absolute variance of 24 counts each displaced carton twice. A pending scan matches the 12-carton difference in both directions. A match alone cannot establish physical delivery or explain why posting stalled.

09:15 — In this scenario the supervisor confirms delivery to B04, a second count and no later posting. Simulate posting the existing transfer once. In production use the authorised ERP workflow and escalate any ambiguous match. Never use this lab to update a live database.

09:20 — A01 and B04 now show 20 each. The stock record is reconciled. Picking still requires a split allocation or replenishment. Ask dispatch to confirm the pick before closing the service ticket.

## Handover
“Stock records now match both bins. Please allocate 20 cartons from A01 and four from B04 if the second bin is eligible. Confirm the pick or report any allocation error.”

## Limits and practice
One frozen snapshot, one pending match, no reservations or concurrent writes. Alert support on ageing pending transfers. Try changing T104 to 11 cartons in a copy. The recovery test should fail because the quantities no longer match.

[SQLite SELECT reference](https://sqlite.org/lang_select.html) · [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)
