from __future__ import annotations
import hashlib
from pathlib import Path
import pymupdf as fitz
from src.canonical.model import CanonicalDocument, Element, Region
from src.ingest.base import FormatAdapter

class NativePDFAdapter(FormatAdapter):
    def supports(self, path: Path) -> bool:
        return path.suffix.lower() == '.pdf'

    def ingest(self, pid: str, path: Path) -> CanonicalDocument:
        doc = fitz.open(path)
        elements: list[Element] = []
        total_chars = 0
        for page_no, page in enumerate(doc, start=1):
            blocks = page.get_text('blocks')
            for i, block in enumerate(blocks):
                x0, y0, x1, y1, text, *_ = block
                text = ' '.join(text.split())
                if not text:
                    continue
                total_chars += len(text)
                eid = hashlib.sha1(f'{pid}:{page_no}:{i}:{text}'.encode()).hexdigest()[:12]
                elements.append(Element(eid, 'text_block', text, Region(page_no, (x0,y0,x1,y1)), {}))
        if total_chars < 100:
            raise ValueError('PDF has insufficient extractable text; scanned adapter/OCR required.')
        return CanonicalDocument(pid, str(path), 'native_pdf', len(doc), elements,
                                 {'extractor':'PyMuPDF','extractable_chars':total_chars})
