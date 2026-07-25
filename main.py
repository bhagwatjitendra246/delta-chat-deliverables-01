from __future__ import annotations
import argparse, json
from pathlib import Path
from src.ingest.pdf_native import NativePDFAdapter
from src.delta.engine import compute_delta
from src.delta.report import write_reports
from src.chat.answer import answer_question
from src.observability.tracing import Trace

def run(a_path,b_path,chat=False):
    trace=Trace('traces'); adapter=NativePDFAdapter()
    with trace.span('ingest_base',path=a_path): a=adapter.ingest('PID-EXPORT',Path(a_path))
    with trace.span('ingest_comparison',path=b_path): b=adapter.ingest('PID-LIFT',Path(b_path))
    with trace.span('delta'):
        changes,fa,fb=compute_delta(a,b)
    with trace.span('report'):
        jp,mp=write_reports(changes,fa,fb,a.pid,b.pid)
    trace_path=trace.save(delta_count=len(changes),llm_calls=0,tokens=0,estimated_cost_usd=0)
    print(f'Created {jp}, {mp}, and {trace_path}')
    if chat:
        print('Grounded chat. Type exit to stop.')
        while True:
            q=input('> ').strip()
            if q.lower() in {'exit','quit'}: break
            print(answer_question(q,a,b,changes,fa,fb))
    return a,b,changes,fa,fb

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--base',default='data/samples/export_gas_compressor.pdf')
    p.add_argument('--comparison',default='data/samples/lift_gas_compressor.pdf')
    p.add_argument('--chat',action='store_true')
    args=p.parse_args(); run(args.base,args.comparison,args.chat)
