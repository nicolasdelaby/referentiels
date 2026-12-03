# CLAUDE.md — maintaining and evolving the `referentiels` repository

This file says **how to maintain and evolve** this repository. To **use** the frameworks (from any
project), see `SKILL.md`. For the why, see `README.md`. Everything in this repository is written in
**English** (code, commands, columns, documentation); the conversation with the maintainer may be in another language.

## What this repository is — and is not

**Self-contained** (decision of 3 Dec 2026): the skill and the tool depend on nothing but this
repository and Python 3 — no company knowledge base, no other skill, no file outside the repository —
so that anyone, inside or outside the organisation that maintains it, can use it. Before adding a link,
a path or a name, check that it does not break this.

- **Is**: public process reference frameworks, **raw**, readable and tooled. APQC's PCF Cross-Industry
  8.0 (2 Dec 2026); ITIL 2011 (3 Dec 2026), whose names are ITIL's and whose texts are written by the
  contributors, because ITIL's own text may not be copied.
- **Is not**: a place for interpretations. **No client mappings, no organisation's own processes, no ISO
  correspondence** here (decision of 2 Dec 2026). What is specific to an organisation lives with it and
  links to the frameworks through the ID. Examples in `examples/` are **fictional businesses only**, never a real client. Only exception: each framework's `GUIDE.md` (our usage notes: when to
  use it, weights, pitfalls), kept apart from the data.

## Maintenance rules

1. **Layout**: `<publisher>/<framework>/v<version>/` — e.g. `apqc/pcf-cross-industry/v8.0/`. Lowercase,
   hyphens.
2. **The original is never touched**: the official file stays in `v<version>/source/`, as downloaded,
   with its original name. A framework written in our own words (no publisher file we may copy) has its
   **hand-written source** there instead — `source.json` + CSV files: the only data files edited by hand.
3. **Generated files are never edited by hand**: `elements.csv`, `metrics.csv`, `details.csv`, `version.json`, `v<version>/NOTICE.md`, `md/`,
   `FRAMEWORKS.md`, `framework.json` (only through `ref.py`). Found an error? Fix `ref.py` and regenerate.
4. **Old versions are kept**: a new version is added next to the old one (`v8.0/`, `v8.1/`);
   `framework.json` points to the version in use. This is what makes `ref.py compare` work.
5. **One format for every framework**: `elements.csv` with columns
   `id, hierarchy_id, level, name, change_details, description`; `metrics.csv` with
   `id, hierarchy_id, category, metric_id, metric, formula, unit`. All tools depend on it. Extra fields
   a source has (ITIL: type, triggers, inputs…) go to `details.csv` (`id` + those columns), shown by
   `show` and in the Markdown. Columns were called `pcf_id` until v2.0; `check` still reads that name.
6. **Licence**: each publisher's notice is kept in `version.json` and reproduced in the footer of the
   generated files and of every deliverable. Never add anything whose licence forbids copying.
7. **Version check**: `ref.py list` warns after 90 days without a check. Check on the web, then
   `ref.py mark-checked --ref <framework>` (or import the new version). A framework whose publisher no
   longer revises it is marked `"frozen": true` in its `source.json` (ITIL 2011): no check.
8. **Our own words stay our own**: in a framework written by the contributors, no text is copied or
   translated from the publisher or anyone else; `ref.py overlap <folder>` compares it with third-party
   pages kept **outside** the repository (rules for contributors: `CONTRIBUTING.md`).

## Routine operations

**New version of an APQC PCF, or a new industry PCF** (the Excel file comes from apqc.org/pcf, downloaded
by a person with an APQC account):

```bash
uv run --no-project --with openpyxl python ref.py import "~/Downloads/<APQC file>.xlsx"
python3 ref.py list                       # the new version is in use
python3 ref.py compare <old> <new>        # what changed
```

The import detects the framework and version from the file ("RETAIL PROCESS CLASSIFICATION FRAMEWORK"
→ `apqc/pcf-retail`), stores the original, generates CSV and Markdown, updates `FRAMEWORKS.md`. Then:
write or update the framework's `GUIDE.md`, and the "Which framework" table in `SKILL.md`.

**Changing a framework written in our own words** (ITIL 2011): edit `v<version>/source/` (the CSV files
named by `source.json`), then `python3 ref.py import <publisher>/<framework>/v<version>/source/source.json`
— it checks the source (IDs unique, parents present, metrics attached to an element) and writes nothing if
anything is wrong — then `ref.py overlap` against the pages you know, then the tests.

**New framework from another publisher**:
1. Check the licence **first**. If its file may be copied, write an importer for its format in `ref.py`,
   as for APQC. If not (ITIL: PeopleCert, no open licence), only the names go in, with our own texts.
2. Own texts: write `v<version>/source/source.json` (framework, title, version, notice, provenance,
   elements and metrics files, `frozen` if no longer revised) and the CSV files — elements with
   `id, hierarchy_id, name, description` + any detail columns, metrics with
   `id, category, metric_id, metric, formula, unit`. Stable IDs of our own if the publisher has none
   (`ITIL2011-SO-INC`). Then `ref.py import …/source.json`.
3. `GUIDE.md`, the root `NOTICE.md`, a row in `SKILL.md` (and its trigger words), the README, an entry in
   the log below, tests for anything new.

**Changing `ref.py`**: reading must stay standard Python (only the import may need a library, through
`uv`). After a change: `python3 -m unittest discover tests` (it covers the list below — add a test for
any new behaviour), and by hand at least: `list`, `show 9.5`, `search invoice`, `metrics 9.2.2`, `show ITIL2011-SO-INC --ref axelos/itil`, `check` on test CSVs
(a wrong ID and a wrong case must come out as ✗; so must a file saved by Excel with a BOM, one with `;`
separators, one without an `id` column and an empty one — `check` must never say « all good » about
lines it did not read), a missing argument (a usage line, not a traceback), and a re-import of the file in place (it must
land in the same place, with no `git diff` beyond dates).

## Publishing

- **Public repository**: anything committed is published. No client, person, company
  knowledge base or private path; `LICENSE` (MIT) covers the code and documentation, `NOTICE.md` and each
  `v<version>/NOTICE.md` the frameworks.
- Branch `main`, tagged releases (`v1.0`, `v2.0`…): a new tag whenever a framework or a framework
  version changes, or the tool's interface changes. Signed commits.
- Accounts, hosting and access are the maintainer's own setup, kept outside this repository.

## Next (ideas, nothing decided)

- Generic procedure sheets for a small business's most common processes (invoicing, chasing, paying
  suppliers, preparing payroll…), built on APQC's level 4-5 steps — **outside this repository**, linked through the ID.
- Industry PCFs from APQC when a client justifies it.
- A correspondence ITIL 2011 ↔ PCF category 8.0 — an interpretation: decide first whether it belongs here
  (decision of 2 Dec 2026: no correspondences).
- ITIL 2011 sub-processes: only with written permission from whoever published a breakdown, or written
  from scratch.

## Log

- **2–3 Dec 2026** — before publication, developed in a private repository (history not carried over):
  APQC PCF Cross-Industry 8.0 chosen as the first framework; the tool, the skill, one guide per
  framework; everything in English; an audit made `ref.py check` fail closed (it said « ✓ all good » on
  an Excel export with a BOM, on `;` separators and without a `pcf_id` column); the repository made
  self-contained (no reference to any organisation, person, client or file outside it).
- **3 Dec 2026** — **v1.0, first public version**: `LICENSE` (MIT, Nicolas Delaby) for the code and
  documentation; `NOTICE.md` for the frameworks, with a no-affiliation statement; `ref.py` writes APQC's
  notice next to the CSV files (`v<version>/NOTICE.md`); `tests/` (standard `unittest`); README for
  readers outside the organisation.
- **3 Dec 2026** — v1.1: `examples/plumbing/`, a fictional mapping that shows the method end to end
  (checked by the tests); an excerpt in the README.
- **3 Dec 2026** — **v2.0**: ITIL 2011 (`axelos/itil`), the 5 stages, 26 processes and 4 functions,
  every text written by the contributors (purpose, triggers, inputs, key activities, outputs, interfaces,
  owner role, 44 metrics) and checked against third-party pages; ITIL 2011 rather than ITIL 4 or
  Version 5 on purpose (processes, frozen — see its guide). The `pcf_id` column becomes `id` (breaking:
  `check` still reads `pcf_id`); `ref.py import` reads a hand-written `source.json`; `details.csv`;
  `ref.py overlap`; frozen frameworks skip the version check; `CONTRIBUTING.md` (DCO sign-off, own
  words). Fixed: each category was repeated as a bullet under itself in the Markdown, and counted twice
  in the index.
