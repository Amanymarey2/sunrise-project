"""Drafts the admission summary. The draft is signed by a clinician as part of charting."""
def run(view):
    listed = lambda items: ", ".join(items) if items else "none identified in the text"
    draft = "\n".join(["DRAFT - unsigned",
                       f"Conditions: {listed(view['conditions'])}",
                       f"High-alert medicines: {listed(view['high_alert_meds'])}",
                       f"Outstanding documents: {listed([m.replace('_', ' ') for m in view['missing']])}",
                       f"Visit note: {view['visit_note'] or 'not yet recorded'}"])
    return {"draft_summary": draft}
