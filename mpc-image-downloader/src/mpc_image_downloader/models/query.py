from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from ..utils.validation import BoundingBox


@dataclass(frozen=True)
class QueryModel:
    dataset_key: str
    bbox: BoundingBox
    start_date: date
    end_date: date
    max_cloud: int | None  # 0..100; None means no filter

