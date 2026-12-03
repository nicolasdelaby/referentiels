# CLAUDE.md — maintaining and evolving the `referentiels` repository

This file says **how to maintain and evolve** this repository. To **use** the frameworks (from any
project), see `SKILL.md`. For the why, see `README.md`. Everything in this repository is written in
**English** (code, commands, columns, documentation); the conversation with the maintainer may be in another language.

## What this repository is — and is not

**Self-contained** (decision of 3 Dec 2026): the skill and the tool depend on nothing but this
repository and Python 3 — no company knowledge base, no other skill, no file outside the repository —
so that anyone, inside or outside the organisation that maintains it, can use it. Before adding a link,
a path or a name, check that it does not break this.

- **Is**: public process reference frameworks, **raw**, readable and tooled. First framework: APQC's
  PCF Cross-Industry 8.0 (2 Dec 2026).
- **Is not**: a place for interpretations. **No client mappings, no organisation's own processes, no ISO
  correspondence** here (decision of 2 Dec 2026). What is specific to an organisation lives with it and
  links to the frameworks through the PCF ID. Examples in `examples/` are **fictional businesses only**, never a real client. Only exception: each framework's `GUIDE.md` (our usage notes: when to
  use it, weights, pitfalls), kept apart from the data.

## Maintenance rules

1. **Layout**: `<publisher>/<framework>/v<version>/` — e.g. `apqc/pcf-cross-industry/v8.0/`. Lowercase,
   hyphens.
2. **The original is never touched**: the official file stays in `v<version>/source/`, as downloaded,
   with its original name.
3. **Generated files are never edited by hand**: `elements.csv`, `metrics.csv`, `version.json`, `v<version>/NOTICE.md`, `md/`,
   `FRAMEWORKS.md`, `framework.json` (only through `ref.py`). Found an error? Fix `ref.py` and regenerate.
4. **Old versions are kept**: a new version is added next to the old one (`v8.0/`, `v8.1/`);
   `framework.json` points to the version in use. This is what makes `ref.py compare` work.
5. **One format for every framework**: `elements.csv` with columns
   `pcf_id, hierarchy_id, level, name, change_details, description`; `metrics.csv` with
   `pcf_id, hierarchy_id, category, metric_id, metric, formula, unit`. All tools depend on it.
6. **Licence**: each publisher's notice is kept in `version.json` and reproduced in the footer of the
   generated files and of every deliverable. Never add anything whose licence forbids copying.
7. **Version check**: `ref.py list` warns after 90 days without a check. Check on the web, then
   `ref.py mark-checked --ref <framework>` (or import the new version).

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

**New framework from another publisher** (e.g. ITIL): `ref.py import` only reads the APQC format.
1. Check the licence **first** (ITIL belongs to PeopleCert and has no open licence: only names and our
   own descriptions go in, never their text).
2. Build `elements.csv` in the common format, with stable IDs (our own if the publisher has none, e.g.
   `ITIL4-INC`), in `<publisher>/<framework>/v<version>/`, with a `version.json` and a `framework.json`
   modelled on the APQC ones.
3. Add a dedicated importer to `ref.py` rather than typing by hand when the source allows it;
   `ref.py md` regenerates the Markdown.
4. `GUIDE.md`, a row in `SKILL.md`, an entry in the log below.

**Changing `ref.py`**: reading must stay standard Python (only the import may need a library, through
`uv`). After a change: `python3 -m unittest discover tests` (it covers the list below — add a test for
any new behaviour), and by hand at least: `list`, `show 9.5`, `search invoice`, `metrics 9.2.2`, `check` on test CSVs
(a wrong ID and a wrong case must come out as ✗; so must a file saved by Excel with a BOM, one with `;`
separators, one without a `pcf_id` column and an empty one — `check` must never say « all good » about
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
  suppliers, preparing payroll…), built on APQC's level 4-5 steps — **outside this repository**, linked through the PCF ID.
- Industry PCFs from APQC when a client justifies it.
- ITIL 4 (`itil/itil4`), and its correspondence with PCF category 8.0.
- Generalise the `pcf_id` column name the day a non-APQC framework arrives.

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
