from __future__ import annotations
from pathlib import Path
from src.ingest.base import FormatAdapter

class ScannedPDFAdapter(FormatAdapter):
    def supports(self, path: Path) -> bool:
        return path.suffix.lower() == '.pdf'

    def ingest(self, pid: str, path: Path):
        raise RuntimeError('Scanned PDF detected. Install OCR backend (Tesseract/PaddleOCR) and implement here.')
