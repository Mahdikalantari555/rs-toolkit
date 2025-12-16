from __future__ import annotations

from dataclasses import dataclass

from ..utils.geometry import bbox_from_shapefile
from ..utils.validation import BoundingBox, bbox_from_ul_lr


@dataclass
class ROIState:
    bbox: BoundingBox | None = None
    source: str | None = None  # "shapefile" | "manual"


class ROIController:
    def __init__(self) -> None:
        self.state = ROIState()

    def load_shapefile(self, path: str) -> BoundingBox:
        bbox = bbox_from_shapefile(path)
        self.state.bbox = bbox
        self.state.source = "shapefile"
        return bbox

    def set_manual_bbox(self, ul_lat: str, ul_lon: str, lr_lat: str, lr_lon: str) -> BoundingBox:
        bbox = bbox_from_ul_lr(ul_lat=ul_lat, ul_lon=ul_lon, lr_lat=lr_lat, lr_lon=lr_lon)
        self.state.bbox = bbox
        self.state.source = "manual"
        return bbox

