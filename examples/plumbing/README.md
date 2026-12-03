# Example — a six-person plumbing business

> **Fictional business, illustrative figures.** The method is real; the company, its tasks and the hours
> are made up to show how a mapping reads. Mapping sheet: [`mapping.csv`](mapping.csv), checked by
> `python3 ref.py check examples/plumbing/mapping.csv`.

The owner says: *"We spend our evenings on paperwork."* We note each task **in their words**, find the
APQC element with `ref.py search` / `tree`, and record its PCF ID and its title **exactly as APQC writes
it**. All seven tasks find an element; none is invented.

| PCF ID | APQC element (hierarchy ID · official title) | What the owner described | What we would automate | h / year |
|---|---|---|---|---|
| 11779 | 3.5.3 · Develop and manage sales proposals, bids, and quotes | Quotes typed at the office after each visit; chased by phone, when someone remembers | Quote built on site from a price list, sent before leaving; reminders on day 3 and day 10 | 120 |
| 10394 | 6.2.2.1 · Receive customer problems, requests, and inquiries | Calls missed while on a job; voicemails listened to in the evening | Missed call answered by an SMS with a request form; one shared list of requests | 80 |
| 20065 | 5.4.1.6 · Identify, select, and assign resources | Jobs assigned by text message every evening | Shared schedule; jobs suggested by skill and location | 90 |
| 10743 | 9.2.2 · Invoice customer | Invoice written from a paper job sheet, often a week later | Job sheet closed on the phone sends the invoice the same day | 150 |
| 10745 | 9.2.4 · Manage and process collections | Unpaid invoices checked once a month in a spreadsheet | Automatic reminders at 15, 30, 45 days; owner alerted beyond | 60 |
| 10756 | 9.6.1 · Process accounts payable (AP) | Supplier invoices photographed and retyped | Invoices read and pre-entered; the owner only approves | 70 |
| 10753 | 9.5.1 · Report time | Paper timesheets added up on Friday | Hours taken from the closed job sheets | 40 |
| | | | **Total** | **610** |

## What the framework adds

- **The hand-offs show up.** Quote (3.5.3) → assignment (5.4.1.6) → invoice (9.2.2) → collections (9.2.4):
  one job sheet closed on the phone feeds three processes. That is where the hours are — not in any single
  task.
- **Measuring the gain with APQC's own metrics** (`ref.py metrics <ID>`), before and after:
  - 9.2.2 — *Percentage of invoices automatically generated and distributed without manual intervention*
    (from about 0 % to most of them);
  - 9.2.4 — *Percentage of active customers that are delinquent at any time during the year*;
  - 3.5.3 — *Percentage of new proposals resulting in a new contract*.
- **What was not looked at is visible.** The map has 13 categories; this diagnosis touched 3.0, 5.0, 6.0
  and 9.0. Nothing was said about 7.0 (hiring, onboarding) or 8.0 (accounts, backups): the next
  questions to ask.

The PCF content quoted on this page is © APQC — see [`NOTICE.md`](../../NOTICE.md).
