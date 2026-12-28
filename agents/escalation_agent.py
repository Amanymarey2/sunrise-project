"""Scans visit notes for warning signs and quotes the source sentence."""
from rules import WARNING_SIGNS, find

def run(view):
    return {"alerts": [{"sign": s, "evidence": q} for s, q in find(WARNING_SIGNS, view["visit_note"]).items()]}
