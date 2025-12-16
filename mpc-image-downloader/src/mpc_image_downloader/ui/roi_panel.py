from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class ROIPanel(QGroupBox):
    shapefile_selected = Signal(str)
    bbox_changed = Signal(str, str, str, str)

    def __init__(self) -> None:
        super().__init__("ROI")

        self.shp_path = QLineEdit()
        self.shp_path.setReadOnly(True)
        self.shp_pick = QPushButton("Choose shapefile…")
        self.shp_pick.clicked.connect(self._pick_shapefile)

        shp_row = QWidget()
        shp_row_layout = QHBoxLayout(shp_row)
        shp_row_layout.setContentsMargins(0, 0, 0, 0)
        shp_row_layout.addWidget(self.shp_path, 1)
        shp_row_layout.addWidget(self.shp_pick)

        self.ul_lat = QLineEdit()
        self.ul_lon = QLineEdit()
        self.lr_lat = QLineEdit()
        self.lr_lon = QLineEdit()

        for w in (self.ul_lat, self.ul_lon, self.lr_lat, self.lr_lon):
            w.textChanged.connect(self._emit_bbox_changed)

        form = QFormLayout()
        form.addRow(QLabel("Shapefile"), shp_row)
        form.addRow("UL lat", self.ul_lat)
        form.addRow("UL lon", self.ul_lon)
        form.addRow("LR lat", self.lr_lat)
        form.addRow("LR lon", self.lr_lon)

        self.normalized_bbox = QLabel("bbox: (not set)")

        root = QVBoxLayout(self)
        root.addLayout(form)
        root.addWidget(self.normalized_bbox)
        root.addStretch(1)

    def _pick_shapefile(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Select .shp", filter="Shapefile (*.shp)")
        if not path:
            return
        self.shp_path.setText(path)
        self.shapefile_selected.emit(path)

    def set_bbox_label(self, text: str) -> None:
        self.normalized_bbox.setText(text)

    def _emit_bbox_changed(self) -> None:
        self.bbox_changed.emit(self.ul_lat.text(), self.ul_lon.text(), self.lr_lat.text(), self.lr_lon.text())

