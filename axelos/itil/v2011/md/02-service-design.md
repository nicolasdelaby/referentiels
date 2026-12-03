# 2.0 Service Design `ITIL2011-SD`

Turn approved service ideas and changes into complete designs (solution, processes, measures and agreements) ready to be built and run.



## 2.1 Design Coordination `ITIL2011-SD-DC`

Coordinate the other Service Design processes so that each new or changed service gets one consistent design package, on time and to common standards. It does not design services itself.

- **Type**: process
- **Triggers**: Approved service charter; significant change (as defined by policy) that needs design work; update of design standards
- **Inputs**: Service charters; requirements; architecture and design standards; resource plans
- **Key activities**: Plan design resources; set and maintain design policies; coordinate design work across processes; check that each service design package is complete; hand over to Service Transition
- **Outputs**: Service design packages; design schedule; design standards
- **Interfaces**: Service Portfolio Management; Business Relationship Management; Change Management; Transition Planning and Support; all Service Design processes
- **Owner role**: Design coordination manager

<details><summary>Metrics (1)</summary>

- Complete design packages at handover — *Service design packages accepted by transition without rework / packages handed over × 100* (%) · Effectiveness · `ITIL2011-SD-DC-M1`

</details>


## 2.2 Service Catalogue Management `ITIL2011-SD-SCM`

Maintain one accurate source of information on every live service and on those about to go live, for customers and for IT staff.

- **Type**: process
- **Triggers**: Service entering or leaving operation; change to an existing service; catalogue review
- **Inputs**: Service portfolio; service design packages; change records
- **Key activities**: Define each service and its attributes; publish a customer view and a technical view; update the catalogue after changes; check its accuracy
- **Outputs**: Service catalogue (business and technical views); catalogue reports
- **Interfaces**: Service Portfolio Management; Service Level Management; Service Asset and Configuration Management; Change Management; Request Fulfilment; Service Desk
- **Owner role**: Service catalogue manager

<details><summary>Metrics (1)</summary>

- Live services in the catalogue — *Live services recorded in the catalogue / live services × 100* (%) · Effectiveness · `ITIL2011-SD-SCM-M1`

</details>


## 2.3 Service Level Management `ITIL2011-SD-SLM`

Agree service targets with customers, monitor and report against them, and lead improvement when targets are missed.

- **Type**: process
- **Triggers**: New or changed service; customer request to review targets; target missed; scheduled service review
- **Inputs**: Customer requirements; service catalogue; operational data; supplier contracts
- **Key activities**: Define and negotiate service level agreements; agree internal operational level agreements; monitor results; report and review them with customers; start service improvement plans
- **Outputs**: Service level agreements (SLA); operational level agreements (OLA); service reports; service improvement plans
- **Interfaces**: Business Relationship Management; Service Catalogue Management; Supplier Management; Availability Management; Capacity Management; Incident Management; Seven-Step Improvement Process
- **Owner role**: Service level manager

<details><summary>Metrics (2)</summary>

- Service level targets met — *Targets met in the period / targets measured × 100* (%) · Effectiveness · `ITIL2011-SD-SLM-M1`
- Services covered by an agreement — *Live services with an agreed SLA / live services × 100* (%) · Effectiveness · `ITIL2011-SD-SLM-M2`

</details>


## 2.4 Availability Management `ITIL2011-SD-AVM`

Make sure each service is available to its users at the agreed level, at a cost that can be justified.

- **Type**: process
- **Triggers**: New or changed availability requirement; availability target missed; major incident; planning cycle
- **Inputs**: Service level agreements and requirements; incident and event data; component data; risk analysis
- **Key activities**: Design for availability; measure and report availability; analyse failures and weak points; plan preventive measures; test resilience
- **Outputs**: Availability plan; availability reports; recommended changes
- **Interfaces**: Service Level Management; Capacity Management; IT Service Continuity Management; Incident Management; Problem Management; Event Management; Change Management
- **Owner role**: Availability manager

<details><summary>Metrics (2)</summary>

- Service availability — *(Agreed service time − downtime) / agreed service time × 100* (%) · Effectiveness · `ITIL2011-SD-AVM-M1`
- Mean time between failures (MTBF) — *Total uptime / number of failures* (hours) · Effectiveness · `ITIL2011-SD-AVM-M2`

</details>


## 2.5 Capacity Management `ITIL2011-SD-CAP`

Make sure IT capacity matches current and future business needs at an acceptable cost, and that performance stays within targets.

- **Type**: process
- **Triggers**: Demand forecast; performance threshold crossed; new service; planning cycle
- **Inputs**: Demand forecasts; service level agreements; performance and usage data; financial constraints
- **Key activities**: Monitor usage and performance; tune; model and forecast; plan capacity for the business, the services and the components; advise on changes
- **Outputs**: Capacity plan; performance reports; monitoring thresholds; recommended changes
- **Interfaces**: Demand Management; Availability Management; Service Level Management; Financial Management for IT Services; Event Management; Change Management
- **Owner role**: Capacity manager

<details><summary>Metrics (1)</summary>

- Incidents caused by lack of capacity — *Count of incidents whose cause is insufficient capacity, per period* (incidents) · Effectiveness · `ITIL2011-SD-CAP-M1`

</details>


## 2.6 IT Service Continuity Management `ITIL2011-SD-ITSCM`

Make sure IT services can be restored within agreed times after a disaster or major disruption, in support of business continuity.

- **Type**: process
- **Triggers**: New or changed business continuity requirement; business impact analysis; test schedule; actual disaster
- **Inputs**: Business continuity plan; business impact analysis; risk assessment; configuration data
- **Key activities**: Assess business impact and risk; choose a recovery strategy; write and maintain recovery plans; test them regularly; invoke recovery when needed
- **Outputs**: IT service continuity plans; test reports; recovery arrangements
- **Interfaces**: Availability Management; Information Security Management; Service Asset and Configuration Management; Change Management; Service Level Management; Supplier Management
- **Owner role**: IT service continuity manager

<details><summary>Metrics (2)</summary>

- Critical services with a tested recovery plan — *Critical services whose recovery plan was tested in the last 12 months / critical services × 100* (%) · Effectiveness · `ITIL2011-SD-ITSCM-M1`
- Recovery time achieved in tests — *Recovery time measured in test / recovery time objective × 100* (%) · Effectiveness · `ITIL2011-SD-ITSCM-M2`

</details>


## 2.7 Information Security Management `ITIL2011-SD-ISM`

Keep information and IT services secure (confidentiality, integrity, availability) at the level the business needs.

- **Type**: process
- **Triggers**: New or changed security requirement; security incident; audit finding; risk review
- **Inputs**: Business security requirements; laws and regulations; risk assessments; security incidents
- **Key activities**: Set the security policy; assess and treat risks; put controls in place and run them; manage security incidents; review and audit the controls
- **Outputs**: Information security policy; security controls; risk register; security reports
- **Interfaces**: Access Management; Incident Management; IT Service Continuity Management; Supplier Management; Change Management; Availability Management
- **Owner role**: Information security manager

<details><summary>Metrics (2)</summary>

- Security incidents with business impact — *Count of security incidents with business impact, per period* (incidents) · Effectiveness · `ITIL2011-SD-ISM-M1`
- Security controls tested on schedule — *Controls tested as planned / controls due for testing × 100* (%) · Efficiency · `ITIL2011-SD-ISM-M2`

</details>


## 2.8 Supplier Management `ITIL2011-SD-SUP`

Manage suppliers and their contracts so that they deliver the value paid for and support the agreed service targets.

- **Type**: process
- **Triggers**: New supplier need; contract renewal or end; supplier performance issue; review cycle
- **Inputs**: Business and service requirements; contracts; supplier performance data; financial data
- **Key activities**: Evaluate and select suppliers; negotiate and agree contracts; manage performance and the relationship; renew or end contracts; keep supplier and contract records
- **Outputs**: Contracts; supplier performance reports; supplier and contract records
- **Interfaces**: Service Level Management; Financial Management for IT Services; IT Service Continuity Management; Information Security Management; Change Management
- **Owner role**: Supplier manager

<details><summary>Metrics (1)</summary>

- Supplier targets met — *Contractual targets met by suppliers / contractual targets measured × 100* (%) · Effectiveness · `ITIL2011-SD-SUP-M1`

</details>

---

Source: *ITIL 2011*. Lifecycle stage, process and function names are those of ITIL 2011. Every description, detail and metric was written by this repository's contributors; none is taken from ITIL publications or any other third-party material. Generated by `ref.py`: do not edit by hand.

ITIL® is a registered trade mark of the PeopleCert group. The ITIL 2011 publications are copyrighted by their publisher (Crown copyright 2011, now managed by AXELOS Limited, a PeopleCert company); nothing from them is reproduced here beyond the names of the lifecycle stages, processes and functions. The descriptions, details and metrics in this folder are the contributors' own work, covered by this repository's MIT licence. This repository is not produced, endorsed or reviewed by PeopleCert or AXELOS.
