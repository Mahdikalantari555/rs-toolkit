from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ItemModel:
    item_id: str
    datetime: datetime | None
    cloud_cover: float | None
    platform: str | None
    tile: str | None
    assets: list[str]

