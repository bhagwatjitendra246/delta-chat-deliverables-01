from pathlib import Path
from src.ingest.base import FormatAdapter

class DWGAdapter(FormatAdapter):
    def supports(self, path: Path) -> bool:
        return path.suffix.lower() == '.dwg'
    def ingest(self, pid: str, path: Path):
        raise RuntimeError('DWG adapter seam is present; configure ODA/LibreDWG conversion to PDF/SVG.')
