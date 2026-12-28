"""Runs the four agents straight through. No API key or network needed.
Usage: python run_pipeline.py"""
import json
from pathlib import Path
import intake_agent, coordination_agent, documentation_agent, escalation_agent
from safeguards import AuditLog, minimum_necessary

HERE = Path(__file__).parent
AGENTS = [("intake", intake_agent), ("coordination", coordination_agent),
          ("documentation", documentation_agent), ("escalation", escalation_agent)]

def process(case, log):
    state = dict(case)
    for name, agent in AGENTS:
        state.update(agent.run(minimum_necessary(name, state, log)))
    return {k: v for k, v in state.items() if k not in ("referral_text", "documents")}

def main():
    log, out = AuditLog(), HERE / "output"
    out.mkdir(exist_ok=True)
    cases = json.loads((HERE / "samples" / "referrals.json").read_text(encoding="utf-8"))
    results = [process(c, log) for c in cases]
    (out / "work_queue.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    log.save(out / "audit_log.jsonl")
    for r in results:
        print(f"{r['case_id']}: {len(r['tasks'])} tasks, {len(r['missing'])} missing documents, "
              f"{len(r['urgent_flags'])} urgent flags, {len(r['alerts'])} visit alerts")

if __name__ == "__main__":
    main()
