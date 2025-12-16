from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetAssets:
    groups: dict[str, list[str]]

    def group_names(self) -> list[str]:
        return sorted(self.groups.keys())

    def assets_for_group(self, group: str) -> list[str]:
        if group not in self.groups:
            raise KeyError(f"Unknown asset group: {group}")
        return list(self.groups[group])


@dataclass(frozen=True)
class DatasetTable:
    columns: list[str]


@dataclass(frozen=True)
class DatasetConfig:
    key: str
    label: str
    collection: str
    cloud_field: str
    datetime_field: str
    table: DatasetTable
    assets: DatasetAssets

