from __future__ import annotations
import json, time, uuid
from contextlib import contextmanager
from pathlib import Path

class Trace:
    def __init__(self, trace_dir='traces'):
        self.id = str(uuid.uuid4())
        self.started = time.time()
        self.events = []
        self.trace_dir = Path(trace_dir)
        self.trace_dir.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def span(self, name, **attrs):
        start = time.time(); error = None
        try:
            yield
        except Exception as exc:
            error = repr(exc); raise
        finally:
            self.events.append({'stage':name,'duration_ms':round((time.time()-start)*1000,2),
                                'status':'error' if error else 'ok','error':error,**attrs})

    def save(self, **summary):
        payload={'trace_id':self.id,'total_ms':round((time.time()-self.started)*1000,2),
                 'events':self.events,**summary}
        path=self.trace_dir/f'{self.id}.json'
        path.write_text(json.dumps(payload,indent=2),encoding='utf-8')
        return path
