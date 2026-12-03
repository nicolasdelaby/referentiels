# Reference frameworks — a public map of business processes

> APQC's **PCF Cross-Industry 8.0** (2,017 processes, 3,284 metrics) and **ITIL 2011** (26 processes and
> 4 functions, described in our own words), searchable from the command line or from Claude Code. Python 3
> and this repository are all it needs. Independent project, not affiliated with APQC or PeopleCert.

```bash
git clone <URL of this repository> referentiels && cd referentiels
python3 ref.py search "invoice"        # → 9.2.2  10743  Invoice customer …
```

This repository holds **public reference frameworks to describe a business's activities**, starting
with APQC's *Process Classification Framework* (PCF), raw, readable and tooled. Whenever you look for,
propose or size an automation for a business, you place it on this map.

## Why this framework

**The problem.** Without a reference, each piece of work gets its own breakdown: "Marketing / Sales /
Delivery / Finance" in one booklet, other headings in a diagnostic, others again in an offer. A home-made
breakdown can be argued with, cannot be compared from one client to the next, and leaves blind spots.

**The answer.** Use a public reference instead of inventing one:

- **APQC** (*American Productivity & Quality Center*, non-profit, Houston, 1977) publishes the **PCF**:
  a classification of all the activities of an organisation, in 13 categories and 5 levels, from strategy
  down to the task. **2,017 elements** in version 8.0.
- **Free and open**: a perpetual licence to use, copy, publish and modify it, provided APQC's copyright
  notice is reproduced (at the bottom of this page).
- **Valid for every size and industry**: there is no "small business" edition; APQC says to take the
  cross-industry version and keep what applies.
- **Stable over time**: every element has an ID (*PCF ID*) that does not change between versions, even
  when the numbering moves.
- **Measurable**: APQC attaches **3,284 metrics** to the processes, with their formula. For instance,
  under *9.2.2 Invoice customer*: "Percentage of invoices automatically generated and distributed without
  manual intervention". Enough to size a gain before and after an automation.

**And for IT departments, ITIL 2011.** The 5 lifecycle stages, 26 processes and 4 functions of ITIL
2011 — the last edition built on processes — each with a purpose, triggers, inputs, key activities,
outputs, interfaces, owner role and metrics, **written by the contributors** (only the names are ITIL's).
Why 2011 and not ITIL 4: [`axelos/itil/GUIDE.md`](axelos/itil/GUIDE.md).

## What it is for

| Situation | What the framework brings |
|---|---|
| **Diagnosing a business** | Observed tasks are filed under their APQC process; the map also shows what we did not look at |
| **Offer, booklet, deck** | Proposed automations sit on a map anyone can check: "where does your breakdown come from?" has an answer |
| **Catalogue of automations** | Every automation delivered is filed under an ID: what was built for one client is found again for the next |
| **Sizing a gain** | APQC metrics give the measure (cost, cycle time, share automated) |
| **Working together** | Team, consultants, clients and Claude name the same things with the same words |
| **Describing your own organisation** | Your own processes on the same map as your clients' |

**The rule**: every automation proposed is mapped to a PCF process, quoted with its hierarchy ID, its
PCF ID and its exact English title. No invented process; what does not fit is written "out of scope".

## What stays out of this repository

The repository stays **raw**: it holds the frameworks and the tools to read them, not anyone's
interpretations. Client mappings, procedure sheets and an organisation's own processes live elsewhere
(with whoever uses them), linked through the PCF ID.

## An example

A six-person plumbing business (fictional) says *"we spend our evenings on paperwork"*. Seven tasks, each
filed under its APQC process with its ID and official title — 610 hours a year that the hand-offs between
quote, schedule, invoice and collections give back:

| PCF ID | APQC element | What the owner described | h / year |
|---|---|---|---|
| 11779 | 3.5.3 · Develop and manage sales proposals, bids, and quotes | Quotes typed at the office, chased by phone | 120 |
| 10743 | 9.2.2 · Invoice customer | Invoice written from a paper job sheet a week later | 150 |
| 10745 | 9.2.4 · Manage and process collections | Unpaid invoices checked once a month | 60 |
| … | | | |

Full mapping, gains measured with APQC's own metrics, and what the diagnosis did not look at:
[`examples/plumbing/`](examples/plumbing/README.md).

## What the repository contains

```
referentiels/
├── README.md                     this file
├── LICENSE                       MIT, for the code and the documentation
├── NOTICE.md                     the frameworks' own licences (APQC, ITIL)
├── CONTRIBUTING.md               what every contribution must respect (sign-off, own words)
├── FRAMEWORKS.md                 the frameworks present (generated)
├── SKILL.md                      the Claude Code skill "referentiels": how to use them
├── CLAUDE.md                     how to maintain and evolve this repository
├── ref.py                        the tool: search, read, check, update
├── tests/                        python3 -m unittest discover tests
├── examples/                     fictional mappings that show the method (checked by the tests)
├── apqc/                         one folder per publisher
│   └── pcf-cross-industry/       one folder per framework — here the cross-industry PCF
│       ├── GUIDE.md              our guide: when to use it, map, pitfalls
│       ├── framework.json        version in use, date of the last check
│       └── v8.0/                 one folder per version (old ones are kept, to compare)
│           ├── source/K016808_….xlsx   APQC's official file, as downloaded
│           ├── elements.csv            the 2,017 elements (generated)
│           ├── metrics.csv             the 3,284 metrics with their formula (generated)
│           ├── version.json            dates, counts, copyright notice
│           ├── NOTICE.md                APQC's licence for everything in this folder (generated)
│           └── md/                     the readable PCF: one file per category + index (generated)
├── axelos/itil/                  ITIL 2011 — GUIDE.md, framework.json, and v2011/:
│       └── v2011/source/         our own source: source.json + two CSV files, written by hand
```

**Ready for more frameworks**, always laid out as `<publisher>/<framework>/v<version>/`: an industry
PCF from APQC (`apqc/pcf-retail`…) is added with the same import command, without changing anything
else; another publisher gets its own folder (`axelos/itil`). A framework with no file we may copy is
written in our own words in `v<version>/source/` and imported the same way (`ref.py import …/source.json`). Each framework keeps its versions and
its update check, and all share the same CSV format, hence the same tools.

**The CSV is the working reference** (the tools read it); the Markdown is how it is displayed; the Excel
file is the original. Generated files are never edited by hand.

## How to use it

**Read**: open [`FRAMEWORKS.md`](FRAMEWORKS.md), then the framework's index — for the cross-industry PCF,
[`apqc/pcf-cross-industry/v8.0/md/README.md`](apqc/pcf-cross-industry/v8.0/md/README.md) (13 categories).
Each file gives, level by level, the hierarchy ID, the official title, the PCF ID, the definition and the
metrics (collapsed under each element).

**Search** (Python 3, nothing to install):

```bash
python3 ref.py search "invoice"       # find a process
python3 ref.py show 9.5               # one element, its parent, its children, its definition
python3 ref.py tree 3.0 --level 3     # browse a category
python3 ref.py metrics 9.2.2          # a process's APQC metrics
python3 ref.py check mapping.csv      # check a mapping sheet (column id)
python3 ref.py list                   # frameworks present, version in use, last check
python3 ref.py compare 7.4 8.0        # what changed between two versions (when both are present)
```

By default, commands work on the cross-industry PCF; `--ref axelos/itil` (for instance) picks another
one: `python3 ref.py show ITIL2011-SO-INC --ref axelos/itil`.

**With Claude Code**: install the skill once; it triggers whenever automations or processes come up.

```bash
git clone <URL of this repository> referentiels
ln -s "$PWD/referentiels" ~/.claude/skills/referentiels
```

## Keeping the latest version

APQC publishes a major version every 4 to 10 years and a minor one every 1 to 2 years
(7.4: August 2024; 8.0: February 2026). **Every 90 days**, `ref.py` warns that a check is due; the skill
then asks Claude to look for a newer version.

New version, or new industry framework: download it from [apqc.org/pcf](https://www.apqc.org/pcf)
(free APQC account), then:

```bash
uv run --no-project --with openpyxl python ref.py import "~/Downloads/<APQC file>.xlsx"
```

The tool detects the framework and version from the file, stores it in `apqc/pcf-<variant>/v<version>/`,
generates CSV and Markdown, and switches to the newest version. The old version stays alongside:
`ref.py compare` shows what moved; mappings rely on the PCF ID.

## Contributing

Issues and pull requests are welcome: a bug in `ref.py`, a pitfall for a guide, a better ITIL description
or metric, a new framework whose licence allows it. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) first:
signed-off commits, and texts in your own words (`ref.py overlap` checks them). `CLAUDE.md` holds the
maintenance rules.

## Source and licence

- **Code and documentation** (`ref.py`, `tests/`, the `.md` files written by hand, `GUIDE.md`): MIT —
  see [`LICENSE`](LICENSE).
- **The frameworks** (`<publisher>/<framework>/v<version>/`): APQC's under APQC's licence; ITIL 2011's
  texts are ours (MIT), only the names are ITIL's — see [`NOTICE.md`](NOTICE.md). ITIL® is a registered
  trade mark of the PeopleCert group. For APQC: free use, copy and modification, **provided the notice below is
  reproduced** on every copy or derivative work (a client mapping or a booklet included).

APQC, *Process Classification Framework — Cross-Industry*, version 8.0 (file dated 25 Feb 2026),
[apqc.org/pcf](https://www.apqc.org/pcf). This project is not produced, endorsed or reviewed by APQC;
the guides, tools and comments are its maintainers' work.

©2026 APQC. ALL RIGHTS RESERVED. This Process Classification Framework® (“PCF”) is the copyrighted
intellectual property of APQC. APQC encourages the wide distribution, discussion, and use of the PCF
for classifying and defining organizational processes. Accordingly, APQC hereby grants you a perpetual,
worldwide, royalty-free license to use, copy, publish, modify, and create derivative works of the PCF,
provided that all copies of the PCF and any derivative works contain a copy of this notice.
