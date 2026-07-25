from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Any

@dataclass(frozen=True)
class Region:
    page: int
    bbox: tuple[float, float, float, float] | None = None

@dataclass(frozen=True)
class Element:
    id: str
    kind: str
    text: str
    location: Region
    metadata: dict[str, Any]

@dataclass
class CanonicalDocument:
    pid: str
    source_path: str
    format: str
    page_count: int
    elements: list[Element]
    metadata: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
