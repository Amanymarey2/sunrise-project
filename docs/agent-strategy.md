# AI agent strategy (fictional case)

| Agent | Clinical focus | CMSA practice area | HIPAA safeguard | KPI |
|---|---|---|---|---|
| Intake | Comorbidities (HF, COPD, diabetes), high-alert medicines, home equipment | Client selection, assessment | Minimum necessary: referral packet only | Intake minutes, time to visit |
| Coordination | RN and therapy scheduling, follow-up visits, deadlines | Planning; facilitation, coordination and collaboration | Role-based access; no clinical text in reminders | Time to visit, spreadsheets |
| Documentation | Plan of care and transition summaries | Care needs identification, planning | Drafts stay inside the secure environment; audit log | Turnaround, signature timeliness |
| Escalation | Weight, breathing, medicine and wound warning signs | Monitoring, outcomes | Alerts visible to the assigned care team only; audit log | 30-day hospitalization |

## Rules for all agents
- Agents prepare, route and alert. Licensed staff sign clinical documents as part of their normal task.
- Encryption in transit and at rest, unique user IDs, multi-factor login, audit logs.
- A business associate agreement is required before any vendor receives patient information.
- Consent, confidentiality and patient advocacy apply throughout.

## Safety measures to track in a pilot (no baseline yet)
- Share of AI drafts needing major correction
- Urgent findings missed by the Escalation Agent
- Inappropriate access events

CMSA standards are professional practice standards, not law. Check the mapping against the 2022 text.
This is a design around HIPAA safeguards, not a claim of compliance.
