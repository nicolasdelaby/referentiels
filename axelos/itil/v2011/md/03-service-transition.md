# 3.0 Service Transition `ITIL2011-ST`

Build, test and move new and changed services into live use while controlling the risk to the services already running.



## 3.1 Transition Planning and Support `ITIL2011-ST-TPS`

Plan and coordinate the resources for each transition, and across transitions running in parallel, so that new or changed services go live on schedule, at the agreed cost and with acceptable risk.

- **Type**: process
- **Triggers**: Service design package received; transition request; release schedule
- **Inputs**: Service design packages; requests for change; available resources; transition policies
- **Key activities**: Set transition policies; plan each transition; share resources across transitions; track progress and issues; report
- **Outputs**: Transition plans; transition schedule; progress reports
- **Interfaces**: Design Coordination; Change Management; Release and Deployment Management; Service Validation and Testing; Change Evaluation; Knowledge Management
- **Owner role**: Transition manager

<details><summary>Metrics (1)</summary>

- Transitions delivered on time — *Transitions completed by the planned date / transitions completed × 100* (%) · Effectiveness · `ITIL2011-ST-TPS-M1`

</details>


## 3.2 Change Management `ITIL2011-ST-CHG`

Control the life of every change, so that useful changes are made with as little disruption to IT services as possible.

- **Type**: process
- **Triggers**: Request for change; change proposal; corrective change raised by Problem Management
- **Inputs**: Requests for change; change schedule; configuration data; impact and risk assessments
- **Key activities**: Record and filter the request; assess impact, risk and resources; have it authorised or rejected by the right authority; coordinate build and deployment; review and close
- **Outputs**: Authorised or rejected changes; change schedule; change records; post-implementation reviews
- **Interfaces**: Service Asset and Configuration Management; Release and Deployment Management; Change Evaluation; Problem Management; Incident Management; Request Fulfilment
- **Owner role**: Change manager (advised by the change advisory board)

<details><summary>Metrics (3)</summary>

- Change success rate — *Changes implemented without rollback or incident / changes implemented × 100* (%) · Effectiveness · `ITIL2011-ST-CHG-M1`
- Incidents caused by changes — *Count of incidents caused by a change, per period* (incidents) · Effectiveness · `ITIL2011-ST-CHG-M2`
- Emergency changes — *Emergency changes / changes implemented × 100* (%) · Efficiency · `ITIL2011-ST-CHG-M3`

</details>


## 3.3 Service Asset and Configuration Management `ITIL2011-ST-SACM`

Identify and record the configuration items that make up the services, and the relationships between them, and keep that record accurate.

- **Type**: process
- **Triggers**: Authorised change; new asset bought; audit cycle; asset retired
- **Inputs**: Change records; purchase and asset data; discovery tool data; service design packages
- **Key activities**: Plan configuration management; identify and label configuration items; update records only through change; record status; verify and audit
- **Outputs**: Configuration management system (CMDB); asset register; configuration baselines; audit reports
- **Interfaces**: Change Management; Release and Deployment Management; Incident Management; Problem Management; Financial Management for IT Services; IT Service Continuity Management
- **Owner role**: Configuration manager

<details><summary>Metrics (1)</summary>

- Configuration record accuracy — *Configuration items found correct in audit / configuration items audited × 100* (%) · Effectiveness · `ITIL2011-ST-SACM-M1`

</details>


## 3.4 Release and Deployment Management `ITIL2011-ST-RDM`

Plan, build, test and deploy releases into live use, and make sure users and support teams can work with them.

- **Type**: process
- **Triggers**: Authorised change; release schedule; urgent fix
- **Inputs**: Authorised changes; release policy; service design packages; built components
- **Key activities**: Plan the release; build and test the package; deploy it; check the result; support its early life; close
- **Outputs**: Deployed release; release notes; updated configuration records; early-life support records
- **Interfaces**: Change Management; Service Asset and Configuration Management; Service Validation and Testing; Transition Planning and Support; Knowledge Management; Service Desk
- **Owner role**: Release manager

<details><summary>Metrics (1)</summary>

- Releases deployed without incident — *Releases with no incident in their early-life period / releases deployed × 100* (%) · Effectiveness · `ITIL2011-ST-RDM-M1`

</details>


## 3.5 Service Validation and Testing `ITIL2011-ST-SVT`

Before go-live, check that a new or changed service is fit for purpose (it does what the business needs) and fit for use (it is available, secure and performs well enough).

- **Type**: process
- **Triggers**: Release ready for testing; test schedule; change that needs validation
- **Inputs**: Service design package; acceptance criteria; test environments; release packages
- **Key activities**: Plan and design tests; check the test environment; run the tests; assess the exit criteria; report and sign off
- **Outputs**: Test reports; acceptance decision; list of defects
- **Interfaces**: Release and Deployment Management; Change Evaluation; Transition Planning and Support; Change Management
- **Owner role**: Test manager

<details><summary>Metrics (1)</summary>

- Defects found before go-live — *Defects found in testing / (defects found in testing + defects found after go-live) × 100* (%) · Effectiveness · `ITIL2011-ST-SVT-M1`

</details>


## 3.6 Change Evaluation `ITIL2011-ST-CHE`

Formally assess significant changes, comparing expected and actual effects, and advise the change authority whether to go ahead. The decision stays with the change authority.

- **Type**: process
- **Triggers**: Change flagged for formal evaluation, at each authorisation point (before design, build, deployment) and after implementation
- **Inputs**: Change proposal; service design package; test results; acceptance criteria
- **Key activities**: Plan the evaluation; assess the expected effects; assess the actual effects; write the evaluation report; recommend go or no-go
- **Outputs**: Interim and final evaluation reports; recommendation to the change authority
- **Interfaces**: Change Management; Service Validation and Testing; Release and Deployment Management; Transition Planning and Support
- **Owner role**: Change evaluation lead

<details><summary>Metrics (1)</summary>

- Evaluations done before the decision — *Changes evaluated before authorisation / changes requiring evaluation × 100* (%) · Effectiveness · `ITIL2011-ST-CHE-M1`

</details>


## 3.7 Knowledge Management `ITIL2011-ST-KM`

Collect, store and share knowledge so that people decide better and do not have to rediscover what is already known.

- **Type**: process
- **Triggers**: Knowledge produced by a resolved incident or problem; new release; staff change; knowledge review
- **Inputs**: Incident and problem records; known errors; release documentation; staff expertise
- **Key activities**: Set the knowledge strategy; capture and structure knowledge; maintain the knowledge system; make knowledge easy to find; retire outdated items
- **Outputs**: Service knowledge management system; knowledge articles; known error database
- **Interfaces**: Incident Management; Problem Management; Release and Deployment Management; Service Desk
- **Owner role**: Knowledge manager

<details><summary>Metrics (2)</summary>

- Incidents resolved with a knowledge article — *Incidents resolved using a knowledge article / incidents resolved × 100* (%) · Effectiveness · `ITIL2011-ST-KM-M1`
- Articles past their review date — *Knowledge articles past their review date / knowledge articles × 100* (%) · Effectiveness · `ITIL2011-ST-KM-M2`

</details>

---

Source: *ITIL 2011*. Lifecycle stage, process and function names are those of ITIL 2011. Every description, detail and metric was written by this repository's contributors; none is taken from ITIL publications or any other third-party material. Generated by `ref.py`: do not edit by hand.

ITIL® is a registered trade mark of the PeopleCert group. The ITIL 2011 publications are copyrighted by their publisher (Crown copyright 2011, now managed by AXELOS Limited, a PeopleCert company); nothing from them is reproduced here beyond the names of the lifecycle stages, processes and functions. The descriptions, details and metrics in this folder are the contributors' own work, covered by this repository's MIT licence. This repository is not produced, endorsed or reviewed by PeopleCert or AXELOS.
