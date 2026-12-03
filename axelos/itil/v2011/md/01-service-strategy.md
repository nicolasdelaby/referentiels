# 1.0 Service Strategy `ITIL2011-SS`

Decide which services the IT organisation offers, to whom, and how they are funded and positioned so that they create value for the business.



## 1.1 Strategy Management for IT Services `ITIL2011-SS-STR`

Set and maintain the direction of IT as a service provider: assess its environment, choose its objectives and plan how to reach them.

- **Type**: process
- **Triggers**: Annual planning cycle; major change in business strategy, market or regulation; review showing a gap against objectives
- **Inputs**: Business strategy and plans; market and competitor analysis; current service portfolio; financial constraints
- **Key activities**: Analyse the environment; define the provider's perspective and position; set objectives; plan and fund initiatives; review progress
- **Outputs**: IT strategy plan; strategic objectives; list of initiatives
- **Interfaces**: Service Portfolio Management; Financial Management for IT Services; Business Relationship Management; Demand Management
- **Owner role**: Strategy manager

<details><summary>Metrics (1)</summary>

- Strategic objectives achieved — *Objectives achieved in the period / objectives set for the period × 100* (%) · Effectiveness · `ITIL2011-SS-STR-M1`

</details>


## 1.2 Service Portfolio Management `ITIL2011-SS-SPM`

Keep a single, managed view of every service (planned, live and retired) and decide which ones to invest in, change or stop.

- **Type**: process
- **Triggers**: New service idea or business request; strategy change; periodic portfolio review; service no longer worth its cost
- **Inputs**: IT strategy; business cases; service catalogue; cost and usage data; customer feedback
- **Key activities**: Collect and define service proposals; assess value, risk and cost; approve or reject; charter approved services; review the portfolio regularly
- **Outputs**: Updated service portfolio; approved service charters; retirement decisions
- **Interfaces**: Strategy Management for IT Services; Financial Management for IT Services; Business Relationship Management; Design Coordination; Service Catalogue Management; Change Management
- **Owner role**: Service portfolio manager

<details><summary>Metrics (1)</summary>

- Services with an up-to-date business case — *Services whose business case was reviewed in the last 12 months / services in the portfolio × 100* (%) · Effectiveness · `ITIL2011-SS-SPM-M1`

</details>


## 1.3 Financial Management for IT Services `ITIL2011-SS-FIN`

Budget, account for and, where chosen, charge for IT services, so that the cost of each service is known and justified.

- **Type**: process
- **Triggers**: Budget cycle; period close; new service business case; cost overrun
- **Inputs**: IT strategy; service portfolio; supplier invoices and contracts; usage data; financial policies
- **Key activities**: Build the budget; record costs and allocate them to services; set charging rules; produce cost reports; compare spend with budget
- **Outputs**: IT budget; cost per service; charging or showback reports; figures for business cases
- **Interfaces**: Strategy Management for IT Services; Service Portfolio Management; Demand Management; Service Level Management; Supplier Management; Capacity Management
- **Owner role**: Financial manager for IT services

<details><summary>Metrics (2)</summary>

- IT budget variance — *(Actual IT spend − budgeted IT spend) / budgeted IT spend × 100* (%) · Efficiency · `ITIL2011-SS-FIN-M1`
- IT costs allocated to a service — *IT costs allocated to a service / total IT costs × 100* (%) · Effectiveness · `ITIL2011-SS-FIN-M2`

</details>


## 1.4 Demand Management `ITIL2011-SS-DEM`

Anticipate and influence how much the business will use each service, so that capacity is neither short nor wasted.

- **Type**: process
- **Triggers**: New or changed business activity; usage trend outside forecast; capacity planning cycle
- **Inputs**: Business plans and activity patterns; usage history; service portfolio; capacity plan
- **Key activities**: Identify patterns of business activity; forecast demand; propose ways to shape demand (pricing, scheduling, limits); share forecasts with capacity planning
- **Outputs**: Demand forecasts; documented patterns of business activity; demand-shaping measures
- **Interfaces**: Service Portfolio Management; Financial Management for IT Services; Capacity Management; Service Level Management; Business Relationship Management
- **Owner role**: Demand manager

<details><summary>Metrics (1)</summary>

- Demand forecast error — *|Actual usage − forecast usage| / actual usage × 100* (%) · Effectiveness · `ITIL2011-SS-DEM-M1`

</details>


## 1.5 Business Relationship Management `ITIL2011-SS-BRM`

Keep a working relationship with each customer of IT, understand what their business needs and make sure the services answer those needs.

- **Type**: process
- **Triggers**: New customer or business unit; customer request or complaint; periodic customer review; satisfaction survey
- **Inputs**: Customer business plans; customer feedback and complaints; service reports; service portfolio
- **Key activities**: Identify customer needs; represent customers when services are defined; hold regular customer reviews; handle complaints and compliments; measure satisfaction
- **Outputs**: Documented customer requirements; satisfaction results; complaint records; service proposals passed to the portfolio
- **Interfaces**: Service Portfolio Management; Service Level Management; Demand Management; Strategy Management for IT Services; Service Desk
- **Owner role**: Business relationship manager

<details><summary>Metrics (2)</summary>

- Customer satisfaction — *Average score of customer satisfaction surveys* (score) · Effectiveness · `ITIL2011-SS-BRM-M1`
- Complaints closed on time — *Complaints closed within the agreed time / complaints received × 100* (%) · Efficiency · `ITIL2011-SS-BRM-M2`

</details>

---

Source: *ITIL 2011*. Lifecycle stage, process and function names are those of ITIL 2011. Every description, detail and metric was written by this repository's contributors; none is taken from ITIL publications or any other third-party material. Generated by `ref.py`: do not edit by hand.

ITIL® is a registered trade mark of the PeopleCert group. The ITIL 2011 publications are copyrighted by their publisher (Crown copyright 2011, now managed by AXELOS Limited, a PeopleCert company); nothing from them is reproduced here beyond the names of the lifecycle stages, processes and functions. The descriptions, details and metrics in this folder are the contributors' own work, covered by this repository's MIT licence. This repository is not produced, endorsed or reviewed by PeopleCert or AXELOS.
