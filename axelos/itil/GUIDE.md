# Guide — ITIL 2011 (`axelos/itil`)

> What is specific to this framework. The common core (the rule, `ref.py`, the version check, which
> framework to use) is in `SKILL.md` at the root of the repository.

**When to use it**: to describe or diagnose the work of an **IT department** — service desk, incidents,
changes, releases, service levels, suppliers — especially when the people you work with already speak
ITIL. For the IT of a small business with no IT team, APQC category **8.0** *Manage Information Technology
(IT)* is usually enough (`ref.py tree 8.0 --level 3`).

**Updates**: none. ITIL 2011 is **frozen** — its publisher no longer revises it — so `ref.py` never asks
for a version check.

## A deliberate choice: ITIL 2011, not ITIL 4 or ITIL (Version 5)

| Edition | Year | Shape |
|---|---|---|
| ITIL v2 | 2000–2001 | Service Support + Service Delivery |
| ITIL v3 / **ITIL 2011** | 2007 / 2011 | **5 lifecycle stages, 26 processes, 4 functions** |
| ITIL 4 | 2019 | 34 "management practices", service value system |
| ITIL (Version 5) | Feb 2026 | the same 34 practices, applied to digital products and services |

We keep **ITIL 2011** on purpose:

- **It describes processes**, like the other frameworks in this repository: each has a purpose,
  triggers, inputs, activities and outputs. ITIL 4 and Version 5 replaced processes with broader
  "practices" and a value system that many practitioners find abstract.
- **It does not move**: an ID given today stays valid.
- **It is still what many IT departments run**, even when they say "ITIL 4".

What it costs: it says little about agile, DevOps or product teams, and its certifications are no longer
sold. For a client who speaks ITIL 4, use the name table below.

## What is in this folder

- **5 lifecycle stages** (level 1) → **26 processes + 4 functions** (level 2). The functions (*Service
  Desk*, *Technical Management*, *IT Operations Management*, *Application Management*) are teams, not
  processes; ITIL 2011 describes them in Service Operation, so they sit there, marked `function` in the
  `type` detail.
- **IDs are ours**: ITIL numbers nothing. `ITIL2011-<stage>-<code>` — SS, SD, ST, SO, CSI — e.g.
  `ITIL2011-SO-INC`. They are stable: never renamed, never reused.
- **Names** are ITIL 2011's, in British English as in the books (*Request Fulfilment*, *Service Catalogue*).
- **Everything else is ours**: description (the purpose), triggers, inputs, key activities, outputs,
  interfaces, owner role (`details.csv`), and 1 to 3 metrics per process (`metrics.csv`). Written by the
  contributors, not taken from the books or any website — so **never quote them as "ITIL says"**.

## ITIL 2011 → ITIL 4 names

For clients who speak ITIL 4. A name match, not an equivalence: an ITIL 4 practice is usually broader.

| ITIL 2011 | ITIL 4 practice |
|---|---|
| Strategy Management for IT Services | Strategy management |
| Service Portfolio Management | Portfolio management |
| Financial Management for IT Services | Service financial management |
| Business Relationship Management | Relationship management |
| Service Catalogue Management | Service catalogue management |
| Service Level Management | Service level management |
| Availability Management | Availability management |
| Capacity Management | Capacity and performance management |
| IT Service Continuity Management | Service continuity management |
| Information Security Management | Information security management |
| Supplier Management | Supplier management |
| Design Coordination | Service design |
| Change Management, Change Evaluation | Change enablement |
| Service Asset and Configuration Management | Service configuration management + IT asset management |
| Release and Deployment Management | Release management + Deployment management |
| Service Validation and Testing | Service validation and testing |
| Knowledge Management | Knowledge management |
| Event Management | Monitoring and event management |
| Incident Management | Incident management |
| Request Fulfilment | Service request management |
| Problem Management | Problem management |
| Access Management | part of Information security management |
| Service Desk *(function)* | Service desk |
| Technical Management, IT Operations Management *(functions)* | Infrastructure and platform management |
| Application Management *(function)* | Software development and management |
| Seven-Step Improvement Process | Continual improvement |
| Demand Management, Transition Planning and Support | no direct practice |

## Known pitfalls

- **Extended lists are not ITIL 2011.** Some websites and training material list more processes under
  ITIL 2011 (risk, compliance, architecture management, application development, several CSI
  processes…). They are their authors' own models. The official set is the 26 processes and 4 functions
  here; what does not fit is written "out of scope", never added.
- **Change Management is technical change** (to services and infrastructure), not organisational change
  management — that one is APQC **13.4** *Manage change* (`11074`).
- **Stages are not processes.** Map to a process or a function (level 2), never to a stage alone.
- **One process per task.** A service desk agent resetting a password does Request Fulfilment (and Access
  Management), not Incident Management: pick the process whose purpose describes the outcome.
- **Licence**: the names belong to ITIL; our texts are MIT. Deliverables quote the notice in
  `v2011/NOTICE.md` (trade mark, no affiliation).
