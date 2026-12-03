# Guide — APQC PCF Cross-Industry (`apqc/pcf-cross-industry`)

> What is specific to this framework. The common core (the rule, `ref.py`, the version check, which
> framework to use) is in `SKILL.md` at the root of the repository.

**When to use it**: by default, for any business and any activity. An
industry-specific APQC PCF (once imported) replaces it for a client in that industry.

**Updates**: look for the latest version on the web ("APQC Process Classification Framework
Cross-Industry latest version"); the file is downloaded from [apqc.org/pcf](https://www.apqc.org/pcf)
with a free APQC account (apqc.org refuses automated fetches → a person downloads it). APQC advises
upgrading only when a process that matters to us has changed: the `change_details` column says so.

## What the PCF is

- **APQC Process Classification Framework**, **cross-industry** version, free of charge. APQC
  (American Productivity & Quality Center) is a non-profit based in Houston, founded in 1977.
- **Version in use: 8.0** (file generated on 25 Feb 2026, compared to 7.4; 2,017 elements:
  13 categories, 74 process groups, then processes, activities, tasks). APQC's pace: a major release
  every 4 to 10 years (renumbers), a minor one every 1 to 2 years. **No "small business" edition**:
  APQC says to take the cross-industry version and keep what applies (industry versions only).
- 5 levels: **1 Category** → 2 Process group → **3 Process** → 4 Activity → 5 Task. Each element has a
  **hierarchy ID** (e.g. 9.2.2) **and** a stable **PCF ID** (e.g. 10743) that does not change between
  versions.
- APQC warns that the framework does not list every process of a given organisation, and that not every
  process in it exists in every organisation. → We **select**; we never **add**.

## The 13 categories (level 1) and their weight for a small business

Titles: PCF 8.0 (`ref.py tree 1.0 --level 1` …). ⚠️ In 8.0: **4.0** is now *Manage Supply Chain for
Physical Products* and **7.0** *Develop and Manage Human Resources* (formerly *Human Capital*). The
"weight" column is **our practitioners' reading, not APQC data** — to be revised with experience.

| # | APQC category | Weight for a small business |
|---|---|---|
| 1.0 | Develop Vision and Strategy | ⚪ The owner's job, rarely automated (at most: a dashboard) |
| 2.0 | Develop and Manage Products and Services | ⚪ Rarely |
| 3.0 | Market and Sell Products and Services | 🟢 A lot (leads, quotes, follow-ups, CRM, reviews) |
| 4.0 | Manage Supply Chain for Physical Products | 🟡 If the business sells goods (stock, orders, shipping) |
| 5.0 | Deliver Services | 🟢 A lot (scheduling, case follow-up, documents) |
| 6.0 | Manage Customer Service | 🟢 A lot (requests, tickets, returns, satisfaction) |
| 7.0 | Develop and Manage Human Resources | 🟡 Hiring, onboarding, time, payroll administration |
| 8.0 | Manage Information Technology (IT) | 🟢 Accounts, backups, subscriptions, security |
| 9.0 | Manage Financial Resources | 🟢 The core: invoicing, collections, suppliers, payroll, closing |
| 10.0 | Acquire, Construct, and Manage Assets | ⚪ Little (maintenance, insurance) |
| 11.0 | Manage Enterprise Risk, Compliance, Remediation, and Resiliency | 🟡 Tax deadlines, compliance, renewals |
| 12.0 | Manage External Relationships | 🟡 Bank, accountant, authorities, partners |
| 13.0 | Develop and Manage Business Capabilities | ⚪ Projects, knowledge, quality — rarely sold on its own |

**Map at the right level**: level 3 (process) when possible, level 4 (activity) when useful. When two
processes fit, pick the one whose title describes the **outcome** (chasing an unpaid invoice =
*collections*, not *invoicing*).

## Known pitfalls

- **Numbering depends on the version.** Documents built on an older PCF still circulate — in
  **PCF 6.0.0**, finance is **8.0** (payroll = 8.5). In 8.0, finance is **9.0** — but the **PCF IDs did not move**
  (10743 *Invoice customer* = 8.2.2 in 6.0, 9.2.2 in 8.0). Always state the version.
- **Payroll is split in two**: **9.5** *Process payroll* (10732: *Report time*, *Manage pay*, *Manage and
  process payroll taxes*) ≠ **7.5.4** *Administer Payroll* (10497, human resources). When a client says
  "payroll", cover both.
- **Case matters**: APQC writes *Administer Payroll*, *Manage Content* — copy exactly.
- **APQC licence**: free to use, copy, publish and modify **provided the copyright notice is reproduced**
  on every copy or derivative work — exact text in `v8.0/version.json` (`notice`). Every deliverable that
  reuses the PCF (booklet, one-pager, deck) carries it in its footer.
