from __future__ import annotations

from datetime import datetime
from typing import Any, Iterable

from ..models.item import ItemModel
from ..models.query import QueryModel
from .dataset_registry import DatasetRegistry, load_registry


class MPCService:
    """Encapsulates Microsoft Planetary Computer STAC access.

    Imports `pystac_client` and `planetary_computer` lazily so unit tests can run
    without the full dependency stack installed.
    """

    def __init__(self, registry: DatasetRegistry | None = None) -> None:
        self._registry = registry or load_registry()

    def search_items(self, query: QueryModel, *, limit: int | None = None) -> Iterable[ItemModel]:
        pystac_client = _lazy_import("pystac_client")
        planetary_computer = _lazy_import("planetary_computer")

        cfg = self._registry.get_by_key(query.dataset_key)

        client = pystac_client.Client.open("https://planetarycomputer.microsoft.com/api/stac/v1")
        search = client.search(
            collections=[cfg.collection],
            bbox=list(query.bbox.as_tuple()),
            datetime=f"{query.start_date.isoformat()}/{query.end_date.isoformat()}",
        )

        n = 0
        for item in search.items():
            if limit is not None and n >= limit:
                break

            signed = planetary_computer.sign(item)
            model = _item_to_model(signed, cloud_field=cfg.cloud_field)

            if query.max_cloud is not None and model.cloud_cover is not None:
                if model.cloud_cover > float(query.max_cloud):
                    continue

            n += 1
            yield model


def _lazy_import(module_name: str):
    try:
        return __import__(module_name)
    except Exception as e:
        raise RuntimeError(
            f"Missing dependency '{module_name}'. Install requirements from mpc-image-downloader/requirements.txt"
        ) from e


def _item_to_model(item: Any, *, cloud_field: str) -> ItemModel:
    props = getattr(item, "properties", {}) or {}
    item_id = getattr(item, "id", "") or ""

    dt_raw = props.get("datetime")
    dt: datetime | None = None
    if isinstance(dt_raw, datetime):
        dt = dt_raw
    elif isinstance(dt_raw, str):
        try:
            dt = datetime.fromisoformat(dt_raw.replace("Z", "+00:00"))
        except Exception:
            dt = None

    cloud = props.get(cloud_field)
    cloud_f: float | None = None
    if isinstance(cloud, (int, float)):
        cloud_f = float(cloud)

    platform = props.get("platform")
    platform_s: str | None = str(platform) if platform is not None else None

    # Dataset-dependent; best-effort.
    tile = props.get("s2:mgrs_tile") or props.get("landsat:wrs_path")
    tile_s: str | None = str(tile) if tile is not None else None

    assets_dict = getattr(item, "assets", {}) or {}
    assets = sorted([str(k) for k in assets_dict.keys()])

    return ItemModel(
        item_id=item_id,
        datetime=dt,
        cloud_cover=cloud_f,
        platform=platform_s,
        tile=tile_s,
        assets=assets,
    )

