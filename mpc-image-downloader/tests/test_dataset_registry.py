from __future__ import annotations

from mpc_image_downloader.services.dataset_registry import load_registry


def test_load_registry_contains_expected_datasets() -> None:
    reg = load_registry()
    # Keys come from config/datasets.yaml
    assert "sentinel2_l2a" in reg.by_key
    assert "landsat_c2_l2" in reg.by_key


def test_registry_lookup_by_label_roundtrips() -> None:
    reg = load_registry()
    cfg = reg.get_by_key("sentinel2_l2a")
    assert reg.get_by_label(cfg.label).key == cfg.key

