from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BoundingBox:
    """Normalized bounding box in EPSG:4326.

    Order matches STAC bbox: [min_lon, min_lat, max_lon, max_lat]
    """

    min_lon: float
    min_lat: float
    max_lon: float
    max_lat: float

    def as_tuple(self) -> tuple[float, float, float, float]:
        return (self.min_lon, self.min_lat, self.max_lon, self.max_lat)


def _parse_float(name: str, raw: str) -> float:
    try:
        v = float(raw)
    except Exception as e:
        raise ValueError(f"{name} must be a number") from e
    return v


def validate_lat(name: str, v: float) -> float:
    if v < -90.0 or v > 90.0:
        raise ValueError(f"{name} must be in [-90, 90]")
    return v


def validate_lon(name: str, v: float) -> float:
    if v < -180.0 or v > 180.0:
        raise ValueError(f"{name} must be in [-180, 180]")
    return v


def bbox_from_ul_lr(
    *,
    ul_lat: str,
    ul_lon: str,
    lr_lat: str,
    lr_lon: str,
) -> BoundingBox:
    """Build a normalized EPSG:4326 bbox from UL/LR strings.

    v1.0 restriction: blocks antimeridian crossing.
    """

    ul_lat_f = validate_lat("UL lat", _parse_float("UL lat", ul_lat))
    ul_lon_f = validate_lon("UL lon", _parse_float("UL lon", ul_lon))
    lr_lat_f = validate_lat("LR lat", _parse_float("LR lat", lr_lat))
    lr_lon_f = validate_lon("LR lon", _parse_float("LR lon", lr_lon))

    min_lat = min(ul_lat_f, lr_lat_f)
    max_lat = max(ul_lat_f, lr_lat_f)
    min_lon = min(ul_lon_f, lr_lon_f)
    max_lon = max(ul_lon_f, lr_lon_f)

    # Antimeridian handling is out-of-scope for v1.0.
    if (ul_lon_f > 0 and lr_lon_f < 0) and (abs(ul_lon_f - lr_lon_f) > 180):
        raise ValueError("ROI appears to cross the antimeridian; not supported in v1.0")

    if min_lon == max_lon or min_lat == max_lat:
        raise ValueError("ROI bbox must have non-zero width and height")

    return BoundingBox(min_lon=min_lon, min_lat=min_lat, max_lon=max_lon, max_lat=max_lat)

