"""Plotly KPI dashboard for the fictional Sunrise case. Run: python build_dashboard.py"""
from pathlib import Path
import pandas as pd, plotly.graph_objects as go
here = Path(__file__).parent; D = here.parent/"data"
r = pd.read_csv(D/"referrals.csv", parse_dates=["received_at","admitted_at"])
e = pd.read_csv(D/"episodes.csv", parse_dates=["admitted_at"])
d = pd.read_csv(D/"documentation.csv", parse_dates=["created_at","completed_at"])
r = r.merge(pd.read_csv(D/"intake.csv"), on="referral_id")
e = e.merge(pd.read_csv(D/"compliance.csv"), on="episode_id").merge(r[["referral_id","received_at"]], on="referral_id")
a = r[r.status=="Admitted"].assign(ok=lambda t:(t.hours_to_admission<=48)*100)
s = d[d.document_type=="Admission summary"].assign(h=lambda t:(t.completed_at-t.created_at).dt.total_seconds()/3600)
for c in ["assessment_within_5d","oasis_submitted_within_30d","poc_signed_within_30d","readmitted_30d"]: e[c]*=100

# title, frame, date column, value column, statistic, unit, target(baseline) -> (line, label)
K = [("Referral to initial visit within 48 h *",a,"received_at","ok","mean","%",lambda b:(95,"≥ 95%")),
 ("Intake minutes per referral †",r,"received_at","intake_minutes","mean"," min",lambda b:(b*.4,f"≤ {b*.4:.0f} min (60% less)")),
 ("Admission summary turnaround, median",s,"created_at","h","median"," h",lambda b:(b*.5,f"≤ {b*.5:.0f} h (50% less)")),
 ("Assessment completed within 5 days †",e,"admitted_at","assessment_within_5d","mean","%",lambda b:(98,"> 98%")),
 ("OASIS submitted within 30 days †",e,"admitted_at","oasis_submitted_within_30d","mean","%",lambda b:(98,"> 98%")),
 ("Plan of care signed within 30 days †",e,"admitted_at","poc_signed_within_30d","mean","%",lambda b:(98,"> 98%")),
 ("30-day hospitalization ‡",e,"received_at","readmitted_30d","mean","%",lambda b:(b*.85,f"{b*.8:.1f}–{b*.9:.1f}% (10–20% less)"))]
tiles, charts, table = [], [], {}
for i,(title,f,date,col,stat,unit,target) in enumerate(K):
    base = f.loc[f[date].dt.year==2026, col].agg(stat); line, label = target(base)
    q = f.groupby(f[date].dt.to_period("Q"))[col].agg(stat).dropna()
    x = [f"Q{p.quarter} {p.year}" for p in q.index]; table[title] = pd.Series(q.values.round(1), index=x)
    tiles.append((title, f"{base:.1f}{unit}", label))
    fig = go.Figure(go.Scatter(x=x, y=q.values, mode="lines+markers", line=dict(color="#2a78d6",width=2),
                    marker=dict(size=8), hovertemplate="%{x}: %{y:.1f}"+unit+"<extra></extra>"))
    fig.add_hline(y=line, line=dict(color="#52514e",width=1.5,dash="dash"), annotation_text="Target", annotation_position="top left")
    fig.update_layout(title=dict(text=["Visit within 48 h","Intake minutes","Summary turnaround (h)","Assessment within 5 days","OASIS within 30 days","Care plan signed, 30 days","30-day hospitalization"][i],font=dict(size=13),x=0.04), height=260, margin=dict(l=45,r=15,t=45,b=40),
        paper_bgcolor="#fcfcfb", plot_bgcolor="#fcfcfb", font=dict(color="#0b0b0b"), showlegend=False,
        yaxis=dict(rangemode="tozero", gridcolor="#e7e6e2", ticksuffix="%" if unit=="%" else ""), xaxis=dict(showgrid=False, tickangle=-40))
    charts.append(fig.to_html(full_html=False, include_plotlyjs=(i==0), config={"displayModeBar":False}))
tiles.append(("Spreadsheets outside the EHR/queue","2","0"))
html = f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sunrise KPI dashboard</title><style>body{{font-family:system-ui,sans-serif;background:#f4f3ef;color:#0b0b0b;margin:24px}}
.g{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin:12px 0}}.c{{background:#fcfcfb;border-radius:8px;padding:12px;min-width:0}}
.v{{font-size:30px;font-weight:600}}.m{{color:#52514e;font-size:13px}}table{{border-collapse:collapse;font-size:12px}}td,th{{border:1px solid #ddd;padding:4px 8px}}</style>
<h1>Sunrise Home Health: AI workflow KPIs</h1><p class="m">Fictional organization, synthetic data. Tiles show the 2026 baseline; charts show quarters. Targets are goals to test, not results.</p>
<div class="g">{"".join(f'<div class="c"><div class="m">{t}</div><div class="v">{v}</div><div class="m">Target: {g}</div></div>' for t,v,g in tiles)}</div>
<div class="g">{"".join(f'<div class="c">{c}</div>' for c in charts)}</div>
<p class="m">* Uses admission time as a proxy for the initial visit; admitted referrals only; return-home and ordered start dates are not modelled.<br>
† Assumed synthetic values. ‡ Hospital-discharge referrals only; planned and unplanned stays are not separated.</p>
<details><summary>Quarterly values</summary>{pd.DataFrame(table).T.to_html(border=0)}</details></html>"""
(here/"dashboard.html").write_text(html, encoding="utf-8")
for t in tiles: print(t)
