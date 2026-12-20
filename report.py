import json
from html import escape
from pathlib import Path

rows=json.loads(Path('runs.json').read_text())
page="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Runbook routing | Evaluation</title>
<style>body{max-width:860px;margin:5% auto;padding:0 5%;font:16px/1.55 system-ui;color:#132942;background:#fafbf8}h1{font-size:36px;letter-spacing:-1px}small,b{color:#08675d}details{padding:12px;border-bottom:1px solid #ccd6da;background:white}summary{cursor:pointer}pre{overflow:auto;background:#edf2f4;padding:12px}i{color:#a4381b}h2{margin-top:36px}</style>
<small>APPLIED AI &nbsp; / &nbsp; OFFLINE EVALUATION</small><h1>When should a runbook search abstain?</h1>
<p>Three deterministic policies, 40 synthetic questions and a four-action budget. Open any row to inspect its retrieval scores and decisions. Misses appear first.</p>
<p><b>Baseline</b> uses TF-IDF. <b>Retry</b> adds a 429 lookup for an empty result. <b>Normalized</b> also rewrites “out of storage” before search. These rules target development errors.</p>"""
for suite in ['challenge','development']:
    page+=f'<h2>{suite.title()}</h2>'
    for policy in ['baseline','retry','normalized']:
        group=[r for r in rows if r['suite']==suite and r['policy']==policy]
        page+=f"<h3>{policy.title()} &nbsp; {sum(r['correct'] for r in group)} / {len(group)}</h3>"
        for r in sorted(group,key=lambda x:x['correct']):
            mark='<b>Pass</b>' if r['correct'] else '<i>Miss</i>'
            page+=f"<details><summary>{mark} &nbsp; {escape(r['question'])}</summary>Expected {r['expected'] or 'abstention'} · Observed {r['result'] or r['status']}<pre>{escape(json.dumps(r['trace'],indent=2))}</pre></details>"
Path('Report.html').write_text(page,encoding='utf8')
