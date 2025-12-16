from __future__ import annotations

from pathlib import Path

import geopandas as gpd

from .validation import BoundingBox


def bbox_from_shapefile(path: str) -> BoundingBox:
    """Compute EPSG:4326 bbox from a shapefile path.

    v1.0: bbox-only; does not preserve polygon for clipping.
    """

    p = Path(path)
    if p.suffix.lower() != ".shp":
        raise ValueError("ROI file must be a .shp")

    # Sidecars commonly required; enforce shx/dbf at minimum.
    for ext in (".shx", ".dbf"):
        if not p.with_suffix(ext).exists():
            raise ValueError(f"Missing required shapefile sidecar: {p.with_suffix(ext).name}")

    gdf = gpd.read_file(p)
    if gdf.empty:
        raise ValueError("Shapefile contains no features")
    if gdf.crs is None:
        raise ValueError("Shapefile CRS is missing; please provide a .prj or define CRS")

    gdf_4326 = gdf.to_crs(epsg=4326)
    minx, miny, maxx, maxy = gdf_4326.total_bounds

    if minx == maxx or miny == maxy:
        raise ValueError("ROI bbox must have non-zero width and height")

    return BoundingBox(min_lon=float(minx), min_lat=float(miny), max_lon=float(maxx), max_lat=float(maxy))

