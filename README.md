# AI-enabled home health case management

> Portfolio case study. Sunrise Home Health Services is **fictional** and all data is **synthetic**.

## Project goal
Show how AI agents could streamline home health case management, from referral to ongoing care,
while keeping clinical quality, patient privacy and case management standards in view.

In the case, referral volume has grown, referral-to-admission time has roughly doubled, and staff
track work by hand in the EHR, spreadsheets and email. The goals are to:

- see the patient within 48 hours of referral or return home, or on the ordered start date
- cut repeated data entry, chasing and drafting
- track compliance and quality in one dashboard

## AI agent strategy

| Agent | What it does | Clinical focus | KPI |
|---|---|---|---|
| Intake | Summarizes the referral, lists missing documents, drafts the records request, flags urgent signs | Comorbidities, high-alert medicines | Intake minutes, time to visit |
| Coordination | Creates tasks and tracks the 48-hour deadline | Timely first visit | Time to visit, spreadsheets |
| Documentation | Drafts the summary and plan of care | Conditions, medicines, visit findings | Turnaround, signature timeliness |
| Escalation | Flags warning signs and quotes the source note | Breathing, clot, swallowing and chest symptoms | 30-day hospitalization |

**Principles**
- Agents prepare, route and alert. Licensed staff decide and sign as part of their normal tasks.
- One straight flow. Missing records are chased in parallel.
- A flag never replaces clinical judgment or the agency's emergency protocol.

## Alignment with CMSA Standards of Practice

| CMSA practice area | How the design supports it |
|---|---|
| Client selection | Intake Agent surfaces conditions and risk signs early |
| Assessment and care needs identification | Organizes referral and visit information for the clinician |
| Planning | Documentation Agent drafts the plan for clinician completion |
| Facilitation, coordination and collaboration | Coordination Agent assigns tasks in one shared queue |
| Monitoring | Escalation Agent flags changes in visit notes |
| Outcomes | Dashboard tracks timeliness, compliance and hospitalization |
| Legal and confidentiality | Field-level access limits and an audit log |

Consent, advocacy, ethics and case closure remain staff responsibilities; the prototype does not automate them.
This mapping is the author's interpretation, to be checked against the CMSA 2022 Standards.
CMSA standards are professional practice standards, not regulations.

## Workflow

![Swimlane workflow](docs/swimlane.png)

## KPI dashboard

![KPI dashboard](dashboard/dashboard.png)

Figures are synthetic 2026 baselines and targets, not achieved results. Intake minutes and the three
compliance measures are assumed values. The interactive version is `dashboard/dashboard.html`
(download it and open it in a browser).

## HIPAA and security
The prototype illustrates minimum-necessary access and audit logging. A real deployment would also need
encryption, multi-factor login, role-based access, a risk analysis and business associate agreements.
**This project does not claim HIPAA compliance.**

## Run it
```bash
cd agents
python run_pipeline.py
python -m unittest test_agents
```
The agents use only the Python standard library. To rebuild the dashboard (needs pandas and plotly):
```bash
python data/make_kpi_supplement.py
python dashboard/build_dashboard.py
```

## Folders
- `agents/`: rule-based agent prototype
- `dashboard/`: Plotly dashboard
- `data/`: synthetic data
- `docs/`: swimlane (editable `.drawio`), workflow and strategy notes

## AI use
I built this project with Claude (Anthropic). Claude generated the synthetic data and drafted the code, diagrams, dashboard and documentation. I set the project direction and KPIs and reviewed the work.

## Limitations
- Keyword rules, not a language model. Wording they were not written for is missed.
- Negation is basic: a sign after "no ... but" in the same sentence can be missed.
- No real-time monitoring, EHR connection or validated clinical thresholds.
