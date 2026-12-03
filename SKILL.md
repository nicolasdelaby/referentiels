---
name: referentiels
description: Use whenever someone looks for, lists, sizes or presents automations for a business (especially small / owner-led businesses — a diagnostic, an offer, a booklet « What we can automate »), or structures a company's activities, processes or back office — e.g. "quelles automatisations pour…", "mappe ça sur l'APQC", "cadre APQC", "PCF", "référentiel de processus", "process framework", "où ranger cette tâche", "carte des activités", "process map", "diagnostic des processus", "livret des automatisations", "ITIL", "processus ITIL", "ITSM", "service desk", "gestion des incidents / changements", "processus de la DSI". Anchors every process and automation to public reference frameworks (default: APQC PCF Cross-Industry; ITIL 2011 for an IT department) with its ID and verbatim title, using the ref.py tool — never from memory.
---

# Reference frameworks — anchor every process to an official map

> Purpose: one reference frame whenever we look for automations for a business — we map them to a
> public framework. This file is the common core; each framework has its own **guide**. The skill
> depends on nothing but this repository and Python 3.

## The rule, in one line

**Every automation or process is mapped to an element of a framework in this repository, quoted with
its hierarchy ID, its ID and its exact official title.** No home-made breakdown, no invented process;
what does not fit is written "out of scope".

Why: a home-made breakdown can be argued with; a public reference can be cited, compared from one
client to the next, and shows what was not looked at.

## Which framework

| Situation | Framework (`--ref`) | Guide to read |
|---|---|---|
| **Default**: any business, any activity | `apqc/pcf-cross-industry` | `~/.claude/skills/referentiels/apqc/pcf-cross-industry/GUIDE.md` |
| Client in an industry whose APQC PCF has been imported | `apqc/pcf-<industry>` | `~/.claude/skills/referentiels/apqc/pcf-<industry>/GUIDE.md` |
| The work of an **IT department** (service desk, incidents, changes, service levels), or people who speak ITIL | `axelos/itil` (ITIL 2011) | `~/.claude/skills/referentiels/axelos/itil/GUIDE.md` |

All paths in this file are relative to the skill's folder, `~/.claude/skills/referentiels/` (you are
usually working from another project). `ref.py list` (or `FRAMEWORKS.md`) shows the frameworks present. **Read the framework's guide before
mapping**: it gives its map, its weight for a small business and its pitfalls.

## The `ref.py` tool — no ID without it

From any project, the tool sits in this skill's folder:

```bash
R=~/.claude/skills/referentiels/ref.py
python3 $R list                       # frameworks present + check warning (run this first)
python3 $R search "invoice" [--def]   # find a process (--def: search definitions too)
python3 $R show 9.5                   # one element (hierarchy ID or ID), parent, children, definition, details
python3 $R tree 3.0 --level 3         # browse a category
python3 $R metrics 9.2.2              # metrics with their formula (to size a gain)
python3 $R check mapping.csv          # check a mapping sheet
python3 $R compare 7.4 8.0            # what changed between two versions kept in the repository
```

Every command accepts `--ref <publisher/framework>` (default: `apqc/pcf-cross-industry`), e.g.
`python3 $R show ITIL2011-SO-INC --ref axelos/itil`. Standard Python
is enough. **Never quote an ID or a title from memory**: read it with `ref.py`.

## First: up to date, then the version (mandatory check)

On **first use in a session**:

1. **Update the skill** (it is a git clone): `git -C ~/.claude/skills/referentiels pull --ff-only`.
   If it fails (local changes, no network), say so and go on with the local copy.
2. Run `ref.py list`. If it shows ⚠️ (last check > 90 days) for the framework in use: search the web
   for a newer version (the guide says where).
   - Same version → **tell the user**; recording it (`ref.py mark-checked --ref <framework>`) changes
     files in the repository, so it is done **only by the repository's maintainer**, followed by a commit
     and a push. Anyone else leaves the warning: it does not block the work.
   - Newer version → **tell the user**: a person downloads it, then it is imported following the
     repository's `CLAUDE.md`. Mappings remain valid (they rely on the ID); run `ref.py check` on each.
   A framework marked **frozen** (ITIL 2011) is never revised: no check.

## The mapping method

1. **Start from the real task**, in the client's words ("I chase my quotes by hand").
2. **Find the element** with `search` / `tree`, at the level the guide recommends.
3. **Record**: ID, hierarchy ID, title **as is** (case included), then our plain wording. A
   translation may follow in brackets; it never replaces the original.
4. **Nothing fits?** Write "out of scope" rather than forcing it: that is the sign we are inventing.
5. An automation that **crosses** two processes (accepted quote → job → invoice) is mapped to the process
   where it starts and names the next one: the hand-offs are where time is saved.

**Mapping sheet** (CSV, one per client), checked by `ref.py check`:

`id, name, observed_task, automation, tools, hours_per_year, status, source`

`id` = the element's ID — a PCF ID such as `10743`, or `ITIL2011-SO-INC` (or "out of scope"; never empty);
`name` = the title copied letter for letter (optional: the checker verifies it). One sheet, one framework:
check it with the matching `--ref`. The hierarchy ID is found from the ID, and it can change between
versions. Sheets made before v2.0 call the column `pcf_id`: still accepted.
The checker accepts Excel's exports (comma or semicolon, with or without BOM) and **fails closed**: no
`id` column, an empty file or an empty `id` is an error, never « all good ». Read its count line
(« N line(s) read: … »): it must match the number of rows in the sheet.

## Licence

Each framework has its own, in its guide and in `v<version>/version.json` (`notice`). For APQC: free use
**provided the copyright notice is reproduced** on every copy or derivative work — every deliverable that
reuses the PCF (booklet, one-pager, deck) carries it in its footer. For ITIL 2011: the names are ITIL's, the
texts are ours (MIT) — never present them as quotations of ITIL; deliverables carry the trade-mark notice.

## Where things are

This repository (`referentiels`), laid out as `<publisher>/<framework>/v<version>/`:

| | Where |
|---|---|
| Frameworks present | `FRAMEWORKS.md` (or `ref.py list`) |
| What is specific to a framework | `<publisher>/<framework>/GUIDE.md` |
| Read a framework | `<publisher>/<framework>/v<version>/md/` (one file per category + index) |
| Data | `v<version>/elements.csv`, `metrics.csv`, `details.csv` (when present), `version.json`; the original in `source/` |
| Licences | `NOTICE.md` (frameworks), `LICENSE` (MIT: code and documentation) |
| The tool | `ref.py` |
| Evolving the repository | `CLAUDE.md`, `CONTRIBUTING.md` |

## Installation (once per machine)

```bash
git clone <URL of this repository> referentiels
ln -s "$PWD/referentiels" ~/.claude/skills/referentiels
```
