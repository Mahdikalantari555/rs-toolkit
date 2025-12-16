from __future__ import annotations

import pytest

from mpc_image_downloader.utils.validation import bbox_from_ul_lr


def test_bbox_from_ul_lr_normalizes_order() -> None:
    bbox = bbox_from_ul_lr(ul_lat="10", ul_lon="20", lr_lat="-5", lr_lon="25")
    assert bbox.as_tuple() == (20.0, -5.0, 25.0, 10.0)


@pytest.mark.parametrize(
    "ul_lat, ul_lon, lr_lat, lr_lon",
    [
        ("91", "0", "0", "1"),
        ("0", "181", "-1", "0"),
        ("0", "0", "0", "1"),
        ("a", "0", "0", "1"),
    ],
)
def test_bbox_from_ul_lr_invalid_inputs(ul_lat: str, ul_lon: str, lr_lat: str, lr_lon: str) -> None:
    with pytest.raises(ValueError):
        bbox_from_ul_lr(ul_lat=ul_lat, ul_lon=ul_lon, lr_lat=lr_lat, lr_lon=lr_lon)

