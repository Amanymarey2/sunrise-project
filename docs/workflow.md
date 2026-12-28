# Streamlined workflow (fictional case)

```mermaid
flowchart LR
  A([Referral]) --> B[[Intake Agent]]:::ai --> C[[Coordination Agent]]:::ai --> D[Initial visit and OASIS] --> E[[Documentation Agent]]:::ai --> F[Clinician signs in the same screen] --> G[[Escalation Agent]]:::ai --> H[(KPI dashboard)]
  B -. missing records: chased in parallel .-> C
  B -. urgent flag .-> D
  classDef ai fill:#dbeafe,stroke:#1d4ed8,color:#111
```

One line, no decision gates. Exceptions run alongside and do not hold the main flow.
Eligibility checks, orders and signatures are still required; they appear as tasks in the work queue.
