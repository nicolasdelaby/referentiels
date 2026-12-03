# 4.0 Service Operation `ITIL2011-SO`

Deliver and support live services day to day at the agreed levels, and deal with what goes wrong.



## 4.1 Event Management `ITIL2011-SO-EVT`

Detect, filter and act on events (meaningful changes of state) in the IT infrastructure, so that faults are caught early.

- **Type**: process
- **Triggers**: Notification from a monitored component; threshold crossed
- **Inputs**: Monitoring rules and thresholds; configuration data; operational data
- **Key activities**: Detect the event; filter and correlate; classify it (information, warning, exception); trigger the response (automatic action, incident, change); close
- **Outputs**: Event records; incidents or changes raised; alerts
- **Interfaces**: Incident Management; Problem Management; Capacity Management; Availability Management; Change Management; IT Operations Management
- **Owner role**: IT operations manager

<details><summary>Metrics (2)</summary>

- Incidents detected by monitoring — *Incidents raised from events / incidents recorded × 100* (%) · Effectiveness · `ITIL2011-SO-EVT-M1`
- False alerts — *Alerts closed with no action needed / alerts raised × 100* (%) · Efficiency · `ITIL2011-SO-EVT-M2`

</details>


## 4.2 Incident Management `ITIL2011-SO-INC`

Restore normal service to users quickly after an unplanned interruption or loss of quality, and keep the impact on the business low.

- **Type**: process
- **Triggers**: User call or ticket; monitoring alert; fault noticed by IT staff
- **Inputs**: Incident report; configuration data; known errors; service level targets
- **Key activities**: Record; categorise and prioritise; diagnose; escalate; resolve; close; handle major incidents through a separate, faster procedure
- **Outputs**: Resolved and documented incident; candidate problems; incident reports
- **Interfaces**: Problem Management; Change Management; Service Level Management; Event Management; Service Desk
- **Owner role**: Incident manager

<details><summary>Metrics (2)</summary>

- Mean time to restore service (MTTR) — *Sum of time from detection to restoration / incidents resolved* (hours) · Efficiency · `ITIL2011-SO-INC-M1`
- Incidents resolved within target — *Incidents resolved within the agreed time / incidents resolved × 100* (%) · Effectiveness · `ITIL2011-SO-INC-M2`

</details>


## 4.3 Request Fulfilment `ITIL2011-SO-REQ`

Handle users' standard requests (information, access, small pre-approved changes) through a predefined, efficient route.

- **Type**: process
- **Triggers**: User request through a portal, phone or email
- **Inputs**: Request; service catalogue; request models; approvals
- **Key activities**: Receive and record; check entitlement and approval; fulfil according to the request model; close and confirm with the user
- **Outputs**: Fulfilled request; request records; standard changes triggered
- **Interfaces**: Service Desk; Service Catalogue Management; Access Management; Change Management; Financial Management for IT Services
- **Owner role**: Request fulfilment manager

<details><summary>Metrics (1)</summary>

- Requests fulfilled within target — *Requests fulfilled within the agreed time / requests fulfilled × 100* (%) · Effectiveness · `ITIL2011-SO-REQ-M1`

</details>


## 4.4 Problem Management `ITIL2011-SO-PRB`

Find and remove the root causes of incidents, and stop incidents from happening again.

- **Type**: process
- **Triggers**: Major or recurring incidents; trend analysis; defect reported by a supplier
- **Inputs**: Incident records; event data; configuration data; known errors
- **Key activities**: Detect and record problems; prioritise; investigate and find the root cause; record known errors and workarounds; raise changes to fix; close
- **Outputs**: Problem records; known errors and workarounds; requests for change
- **Interfaces**: Incident Management; Change Management; Service Asset and Configuration Management; Knowledge Management; Availability Management
- **Owner role**: Problem manager

<details><summary>Metrics (2)</summary>

- Recurring incidents — *Incidents linked to an already known problem / incidents recorded × 100* (%) · Effectiveness · `ITIL2011-SO-PRB-M1`
- Problems with a root cause found — *Problems closed with a root cause identified / problems closed × 100* (%) · Effectiveness · `ITIL2011-SO-PRB-M2`

</details>


## 4.5 Access Management `ITIL2011-SO-ACC`

Let people use the services they are entitled to, and only those. Information Security Management sets the rules; Access Management applies them day to day.

- **Type**: process
- **Triggers**: Access request; staff joining, moving or leaving; security incident
- **Inputs**: Access requests; security policy; HR data; identity records
- **Key activities**: Check identity and approval; grant rights; follow identity status; remove or restrict rights; log and track access
- **Outputs**: Access granted, changed or removed; access records
- **Interfaces**: Information Security Management; Request Fulfilment; Incident Management; Service Desk
- **Owner role**: Service desk and technical teams (applying rules set by the information security manager)

<details><summary>Metrics (1)</summary>

- Time to remove access for leavers — *Sum of time from leaving date to removal of access / leavers* (hours) · Efficiency · `ITIL2011-SO-ACC-M1`

</details>


## 4.6 Service Desk `ITIL2011-SO-SD`

Single point of contact between users and IT: records every contact, resolves what it can at first line and keeps users informed until closure.

- **Type**: function
- **Triggers**: User contact by phone, email, chat or portal
- **Inputs**: User contacts; knowledge articles; service catalogue
- **Key activities**: Record and categorise contacts; resolve at first line where possible; escalate; keep users informed; check satisfaction
- **Outputs**: Incident and request records; contacts resolved; user communications
- **Interfaces**: Incident Management; Request Fulfilment; Access Management; Knowledge Management; Business Relationship Management
- **Owner role**: Service desk manager

<details><summary>Metrics (2)</summary>

- First-contact resolution — *Contacts resolved at the first contact / contacts received × 100* (%) · Effectiveness · `ITIL2011-SO-SD-M1`
- Abandoned calls — *Calls abandoned before answer / calls received × 100* (%) · Efficiency · `ITIL2011-SO-SD-M2`

</details>


## 4.7 Technical Management `ITIL2011-SO-TM`

Holds the technical expertise needed to design, build and run the IT infrastructure, and provides the people for that work.

- **Type**: function
- **Triggers**: Technical design need; escalated incident or problem; new technology
- **Inputs**: Service design packages; escalated incidents and problems; technology plans
- **Key activities**: Provide technical knowledge; take part in design, testing and release; give second- and third-line support; maintain the infrastructure
- **Outputs**: Technical designs and documentation; escalations resolved; trained staff
- **Interfaces**: Incident Management; Problem Management; Capacity Management; Availability Management; Release and Deployment Management
- **Owner role**: Technical manager

<details><summary>Metrics (1)</summary>

- Escalations resolved within target — *Incidents escalated to technical teams and resolved within target / incidents escalated × 100* (%) · Efficiency · `ITIL2011-SO-TM-M1`

</details>


## 4.8 IT Operations Management `ITIL2011-SO-ITOM`

Runs the day-to-day operation of IT, in two parts: Operations Control (consoles, job scheduling, backup and restore, printing) and Facilities Management (data centre buildings, power, cooling, physical access).

- **Type**: function
- **Triggers**: Operations schedule; event or alert; operational request; facilities alarm
- **Inputs**: Operating procedures; schedules; events
- **Key activities**: Watch consoles and monitoring; schedule jobs; back up and restore; manage the data centre facilities (power, cooling, physical access)
- **Outputs**: Operations logs; jobs and backups completed; facilities reports
- **Interfaces**: Event Management; Incident Management; Technical Management; Application Management; IT Service Continuity Management
- **Owner role**: IT operations manager

<details><summary>Metrics (2)</summary>

- Scheduled jobs completed — *Scheduled jobs completed without error / scheduled jobs × 100* (%) · Effectiveness · `ITIL2011-SO-ITOM-M1`
- Successful restore tests — *Restore tests successful / restore tests run × 100* (%) · Effectiveness · `ITIL2011-SO-ITOM-M2`

</details>


## 4.9 Application Management `ITIL2011-SO-AM`

Manages applications throughout their life: holds the application know-how, supports them in operation and takes part in their design and change.

- **Type**: function
- **Triggers**: Escalated application incident; new application need; change
- **Inputs**: Application designs; escalated incidents; requests for change
- **Key activities**: Provide application expertise; decide with the business whether to build or buy; give second- and third-line support; maintain and improve applications
- **Outputs**: Application documentation; escalations resolved; recommendations
- **Interfaces**: Incident Management; Problem Management; Change Management; Release and Deployment Management; Technical Management
- **Owner role**: Application manager

<details><summary>Metrics (1)</summary>

- Incidents per application — *Count of incidents attributed to the application, per period* (incidents) · Effectiveness · `ITIL2011-SO-AM-M1`

</details>

---

Source: *ITIL 2011*. Lifecycle stage, process and function names are those of ITIL 2011. Every description, detail and metric was written by this repository's contributors; none is taken from ITIL publications or any other third-party material. Generated by `ref.py`: do not edit by hand.

ITIL® is a registered trade mark of the PeopleCert group. The ITIL 2011 publications are copyrighted by their publisher (Crown copyright 2011, now managed by AXELOS Limited, a PeopleCert company); nothing from them is reproduced here beyond the names of the lifecycle stages, processes and functions. The descriptions, details and metrics in this folder are the contributors' own work, covered by this repository's MIT licence. This repository is not produced, endorsed or reviewed by PeopleCert or AXELOS.
