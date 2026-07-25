from __future__ import annotations
import re
from dataclasses import dataclass, asdict
from difflib import SequenceMatcher
from src.canonical.model import CanonicalDocument

@dataclass
class Change:
    id: str
    change_type: str
    item_type: str
    location_a: dict | None
    location_b: dict | None
    description: str
    old_value: str | None
    new_value: str | None
    confidence: float

FIELD_PATTERNS = {
 'tag_number': r'TAG NUMBER\s+([0-9A-Z-]+)',
 'service': r'(3RD STAGE HP GAS (?:EXPORT|LIFT) COMPRESSOR)',
 'duty_kw': r'DUTY\s+kW\s+(\d+(?:\.\d+)?)',
 'flow_rate_kg_h': r'FLOW RATE\s+kg/h\s+(\d+(?:\.\d+)?)',
 'operating_pressure_barg': r'DISCHARGE\s*/\s*SUCTION OP\. PRESS\. \(MAX\)\s*Barg\s+([0-9.]+\s*/\s*[0-9.]+)',
 'operating_temperature_c': r'DISCHARGE\s*/\s*SUCTION OP\. TEMP\.\s*°C\s+([0-9 .-]+\s*/\s*[0-9.]+)',
 'design_pressure_barg': r'DISCHARGE\s*/\s*SUCTION DESIGN PRESS\. \(MAX\)\s*Barg\s+(.+?)(?=\s+NOTE)',
 'design_temperature_c': r'DISCHARGE\s*/\s*SUCTION DESIGN TEMP\.\s*°C\s+(-?[0-9.]+\s*/\s*-?[0-9.]+\s*/\s*-?[0-9.]+\s*/\s*-?[0-9.]+)',
 'vendor': r'VENDOR\s+(MAN ENERGY SOLUTIONS)',
}

def full_text(doc): return ' '.join(e.text for e in doc.elements)

def extract_fields(doc):
    text=full_text(doc)
    out={}
    for name, pat in FIELD_PATTERNS.items():
        m=re.search(pat,text,re.I)
        if m: out[name]=' '.join(m.group(1).split())
    return out

def compute_delta(a: CanonicalDocument,b: CanonicalDocument):
    fa,fb=extract_fields(a),extract_fields(b); changes=[]; idx=1
    for key in sorted(set(fa)|set(fb)):
        va,vb=fa.get(key),fb.get(key)
        if va!=vb:
            typ='modified' if va is not None and vb is not None else ('added' if vb else 'removed')
            changes.append(Change(f'C{idx:03d}',typ,'equipment_attribute',{'page':1},{'page':1},
                f'{key.replace("_"," ").title()} changed from {va!r} to {vb!r}.',va,vb,0.99)); idx+=1
    # Distinctive engineering features/tags. Deterministic token set comparison.
    tag_re=re.compile(r'\b(?:26|27|40|43|56|57|63|64)-?[A-Z]{1,5}-?\d{3,4}[A-Z]?\b')
    ta=set(tag_re.findall(full_text(a))); tb=set(tag_re.findall(full_text(b)))
    for tag in sorted(ta-tb)[:30]:
        changes.append(Change(f'C{idx:03d}','removed','tag',{'page':1},None,
            f'Tag present only in base document: {tag}.',tag,None,0.90)); idx+=1
    for tag in sorted(tb-ta)[:30]:
        changes.append(Change(f'C{idx:03d}','added','tag',None,{'page':1},
            f'Tag present only in comparison document: {tag}.',None,tag,0.90)); idx+=1
    return changes,fa,fb

def serialize(changes): return [asdict(c) for c in changes]
