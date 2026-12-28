"""Creates the task list and the 48-hour visit deadline. Missing records never hold other tasks."""
from datetime import datetime, timedelta

def run(view):
    received = datetime.fromisoformat(view["received_at"])
    due = (received + timedelta(hours=48)).isoformat(timespec="minutes")
    tasks = [{"owner": "Admin", "task": "Verify eligibility and book initial visit", "due": due},
             {"owner": "Nurse", "task": "Confirm orders and complete initial visit", "due": due}]
    if view["missing"]:
        tasks.append({"owner": "Intake coordinator", "task": "Send drafted records request", "due": due})
    if view["urgent_flags"]:
        tasks.insert(0, {"owner": "Nurse", "task": "URGENT: assess flagged signs now",
                         "due": view["received_at"]})
    return {"tasks": tasks}
