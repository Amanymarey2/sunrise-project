"""ASSUMED intake and compliance fields for the fictional case (fixed seed). Standard library only."""
import csv, random
from datetime import datetime
from pathlib import Path
random.seed(7); D = Path(__file__).parent
AS_OF = datetime(2026,12,27)
rd = lambda n: list(csv.DictReader(open(D/n)))
def wr(n, rows):
    with open(D/n,"w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
p = lambda s: min(1, (datetime.strptime(s[:10],"%Y-%m-%d")-datetime(2025,1,1)).days/725)
wr("intake.csv", [dict(referral_id=r["referral_id"], intake_minutes=round(max(12, random.gauss(
    34+10*p(r["received_at"]) + (15 if r["missing_document"] else 0), 7)))) for r in rd("referrals.csv")])
rows = []
for e in rd("episodes.csv"):
    x, age = p(e["admitted_at"]), (AS_OF-datetime.strptime(e["admitted_at"][:10],"%Y-%m-%d")).days
    def met(window, rate):   # 1/0 once the window has closed, else blank
        v = int(random.random() < rate); return v if age > window else ""
    rows.append(dict(episode_id=e["episode_id"], assessment_within_5d=met(5,.95-.07*x),
        oasis_submitted_within_30d=met(35,.97-.05*x), poc_signed_within_30d=met(30,.91-.11*x)))
wr("compliance.csv", rows)
