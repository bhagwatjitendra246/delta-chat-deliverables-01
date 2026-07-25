from __future__ import annotations
from abc import ABC, abstractmethod
from pathlib import Path
from src.canonical.model import CanonicalDocument

class FormatAdapter(ABC):
    @abstractmethod
    def supports(self, path: Path) -> bool: ...

    @abstractmethod
    def ingest(self, pid: str, path: Path) -> CanonicalDocument: ...
