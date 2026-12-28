"""HIPAA-oriented controls: minimum-necessary views and an audit log without patient content."""
import json
from datetime import datetime, timezone

# Fields each agent may read. Anything else is never passed to it.
ACCESS = {
    "intake":        {"case_id", "received_at", "referral_text", "documents"},
    "coordination":  {"case_id", "received_at", "missing", "urgent_flags"},
    "documentation": {"case_id", "conditions", "high_alert_meds", "missing", "visit_note"},
    "escalation":    {"case_id", "visit_note"},
}

class AuditLog:
    def __init__(self):
        self.entries = []

    def record(self, agent, case_id, fields):
        self.entries.append({"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                             "agent": agent, "case_id": case_id, "fields_read": sorted(fields)})

    def save(self, path):
        path.write_text("".join(json.dumps(e) + "\n" for e in self.entries), encoding="utf-8")

def minimum_necessary(agent, case, log):
    view = {k: v for k, v in case.items() if k in ACCESS[agent]}
    log.record(agent, case["case_id"], view)
    return view
