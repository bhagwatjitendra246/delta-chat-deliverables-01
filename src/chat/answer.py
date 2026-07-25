from __future__ import annotations
import re

def answer_question(question, doc_a, doc_b, changes, fields_a, fields_b):
    q=question.lower()
    if any(x in q for x in ['duty','duties','power']):
        return f"Base duty is {fields_a.get('duty_kw','not found')} kW; comparison duty is {fields_b.get('duty_kw','not found')} kW. [PID:{doc_a.pid}:p1] [PID:{doc_b.pid}:p1]"
    if 'flow' in q:
        return f"Base flow rate is {fields_a.get('flow_rate_kg_h','not found')} kg/h; comparison flow rate is {fields_b.get('flow_rate_kg_h','not found')} kg/h. [PID:{doc_a.pid}:p1] [PID:{doc_b.pid}:p1]"
    if 'pressure' in q:
        return f"Operating discharge/suction pressure: base {fields_a.get('operating_pressure_barg','not found')} barg; comparison {fields_b.get('operating_pressure_barg','not found')} barg. [PID:{doc_a.pid}:p1] [PID:{doc_b.pid}:p1]"
    if 'temperature' in q:
        return f"Operating discharge/suction temperature: base {fields_a.get('operating_temperature_c','not found')} °C; comparison {fields_b.get('operating_temperature_c','not found')} °C. [PID:{doc_a.pid}:p1] [PID:{doc_b.pid}:p1]"
    if 'what changed' in q or 'difference' in q or 'delta' in q:
        key=[c for c in changes if c.item_type=='equipment_attribute'][:8]
        return ' '.join(c.description+f' [DELTA:{c.id}]' for c in key)
    terms=[t for t in re.findall(r'[a-z0-9-]+',q) if len(t)>3]
    candidates=[]
    for doc in [doc_a,doc_b]:
        for e in doc.elements:
            score=sum(t in e.text.lower() for t in terms)
            if score: candidates.append((score,e,doc.pid))
    candidates.sort(key=lambda x:x[0],reverse=True)
    if not candidates:
        return 'I could not find grounded evidence for that question in the extracted content.'
    return ' '.join(f'{e.text[:260]} [PID:{pid}:p{e.location.page}]' for _,e,pid in candidates[:3])
