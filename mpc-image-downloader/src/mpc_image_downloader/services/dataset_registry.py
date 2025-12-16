from __future__ import annotations

from dataclasses import dataclass
from importlib import resources

import yaml

from ..models.datasets import DatasetAssets, DatasetConfig, DatasetTable


@dataclass(frozen=True)
class DatasetRegistry:
    by_key: dict[str, DatasetConfig]

    def keys(self) -> list[str]:
        return list(self.by_key.keys())

    def labels(self) -> list[str]:
        return [cfg.label for cfg in self.by_key.values()]

    def get_by_key(self, key: str) -> DatasetConfig:
        if key not in self.by_key:
            raise KeyError(f"Unknown dataset key: {key}")
        return self.by_key[key]

    def get_by_label(self, label: str) -> DatasetConfig:
        for cfg in self.by_key.values():
            if cfg.label == label:
                return cfg
        raise KeyError(f"Unknown dataset label: {label}")


def load_registry() -> DatasetRegistry:
    """Load datasets from packaged YAML config."""

    # File lives in mpc_image_downloader/config/datasets.yaml
    raw = resources.files("mpc_image_downloader").joinpath("config/datasets.yaml").read_text(encoding="utf-8")
    data = yaml.safe_load(raw) or {}
    if not isinstance(data, dict) or not data:
        raise ValueError("datasets.yaml is empty or invalid")

    by_key: dict[str, DatasetConfig] = {}
    for key, v in data.items():
        if not isinstance(v, dict):
            raise ValueError(f"Dataset entry {key} must be a mapping")

        try:
            label = str(v["label"])
            collection = str(v["collection"])
            cloud_field = str(v["cloud_field"])
            datetime_field = str(v.get("datetime_field", "datetime"))
            table_cols = list(v.get("table", {}).get("columns", []))
            asset_groups = dict(v.get("assets", {}).get("groups", {}))
        except Exception as e:
            raise ValueError(f"Dataset entry {key} is missing required fields") from e

        if not table_cols:
            raise ValueError(f"Dataset entry {key} must define table.columns")
        if not asset_groups:
            raise ValueError(f"Dataset entry {key} must define assets.groups")

        cfg = DatasetConfig(
            key=str(key),
            label=label,
            collection=collection,
            cloud_field=cloud_field,
            datetime_field=datetime_field,
            table=DatasetTable(columns=[str(c) for c in table_cols]),
            assets=DatasetAssets(groups={str(k): [str(a) for a in v] for k, v in asset_groups.items()}),
        )

        if cfg.key in by_key:
            raise ValueError(f"Duplicate dataset key: {cfg.key}")
        by_key[cfg.key] = cfg

    return DatasetRegistry(by_key=by_key)

