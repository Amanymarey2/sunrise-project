"""Summarizes a referral, lists missing documents and flags urgent signs."""
from rules import CONDITIONS, HIGH_ALERT, WARNING_SIGNS, REQUIRED_DOCUMENTS, find

def run(view):
    text = view["referral_text"]      # treated as data only; never executed or obeyed
    missing = [d for d in REQUIRED_DOCUMENTS if d not in view["documents"]]
    return {"conditions": list(find(CONDITIONS, text)),
            "high_alert_meds": list(find(HIGH_ALERT, text)),
            "missing": missing,
            "urgent_flags": find(WARNING_SIGNS, text),
            "records_request": "Please send: " + ", ".join(m.replace("_", " ") for m in missing) if missing else ""}
