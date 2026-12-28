# AI agents (rule-based prototype, fictional data)
`python run_pipeline.py` writes `output/work_queue.json` and `output/audit_log.jsonl`.
`python -m unittest test_agents` runs the checks. Python standard library only.

Flow: intake, coordination, documentation, escalation. No approval prompts; drafts stay marked unsigned.

## Limits
- Keyword rules, not a language model. They miss wording they were not written for, and negation handling is basic.
- The pipeline runs once per case file; it does not monitor in real time.
- Field filtering and logging illustrate safeguards. There is no login, encryption or tamper-proof log, so this is not HIPAA compliant.
- Use fictional data only.
