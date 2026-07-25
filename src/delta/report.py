from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

def write_reports(changes, fields_a, fields_b, pid_a, pid_b, out_dir='outputs'):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    counts=Counter(c.change_type for c in changes)
    payload={'base_pid':pid_a,'comparison_pid':pid_b,'comparison_mode':'cross-document comparative delta',
             'warning':'Inputs represent different compressor services, not confirmed revisions of one drawing.',
             'summary':dict(counts),'fields':{'base':fields_a,'comparison':fields_b},
             'changes':[c.__dict__ for c in changes]}
    (out/'delta_report.json').write_text(json.dumps(payload,indent=2),encoding='utf-8')
    lines=['# P&ID Comparative Delta Report','',f'**Base PID:** `{pid_a}`  ',f'**Comparison PID:** `{pid_b}`  ',
           '', '> **Scope warning:** The supplied drawings describe different compressor services. This is a comparative delta, not a validated revision-to-revision change set.',
           '',f'## Summary','',f'- Modified: {counts.get("modified",0)}',f'- Added: {counts.get("added",0)}',f'- Removed: {counts.get("removed",0)}','',
           '## Key equipment attributes','', '| Attribute | Base | Comparison |','|---|---|---|']
    for k in sorted(set(fields_a)|set(fields_b)):
        lines.append(f'| {k.replace("_"," ").title()} | {fields_a.get(k,"—")} | {fields_b.get(k,"—")} |')
    lines += ['', '## Structured changes','']
    for c in changes:
        lines += [f'### {c.id} — {c.change_type.upper()} {c.item_type}', c.description,
                  f'- Location: base page {c.location_a.get("page") if c.location_a else "—"}; comparison page {c.location_b.get("page") if c.location_b else "—"}',
                  f'- Confidence: {c.confidence:.2f}','']
    (out/'delta_report.md').write_text('\n'.join(lines),encoding='utf-8')
    return out/'delta_report.json',out/'delta_report.md'
