from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMessageBox,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)

from .ui.download_panel import DownloadPanel
from .ui.query_panel import QueryPanel
from .ui.results_table import ResultsTable
from .ui.roi_panel import ROIPanel

from .controllers.roi_controller import ROIController
from .controllers.query_controller import QueryController
from .models.query import QueryModel


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MPC Image Downloader")
        self.resize(1200, 800)

        root = QWidget()
        self.setCentralWidget(root)

        self.roi_panel = ROIPanel()
        self.query_panel = QueryPanel()
        self.results_table = ResultsTable()
        self.download_panel = DownloadPanel()

        self.roi_controller = ROIController()
        self.query_controller = QueryController()

        layout = QHBoxLayout(root)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(12)

        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        left_layout.addWidget(self.roi_panel)
        left_layout.addWidget(self.query_panel)
        left_layout.addStretch(1)

        layout.addWidget(left, 0)
        layout.addWidget(self.results_table, 1)
        layout.addWidget(self.download_panel, 0)

        self.roi_panel.shapefile_selected.connect(self._on_shapefile_selected)
        self.roi_panel.bbox_changed.connect(self._on_manual_bbox_changed)
        self.query_panel.query_clicked.connect(self._on_query_clicked)

        self.setWindowFlag(Qt.WindowMaximizeButtonHint, True)

    def _on_shapefile_selected(self, path: str) -> None:
        try:
            bbox = self.roi_controller.load_shapefile(path)
        except Exception as e:
            QMessageBox.critical(self, "Invalid shapefile", str(e))
            self.roi_panel.set_bbox_label("bbox: (not set)")
            return

        self.roi_panel.set_bbox_label(f"bbox: {bbox.as_tuple()}")

    def _on_manual_bbox_changed(self, ul_lat: str, ul_lon: str, lr_lat: str, lr_lon: str) -> None:
        # Only update label when all fields have content; avoid spamming errors on partial typing.
        if not (ul_lat and ul_lon and lr_lat and lr_lon):
            return
        try:
            bbox = self.roi_controller.set_manual_bbox(ul_lat=ul_lat, ul_lon=ul_lon, lr_lat=lr_lat, lr_lon=lr_lon)
        except Exception:
            # Keep quiet while user types; validation is enforced before query.
            return
        self.roi_panel.set_bbox_label(f"bbox: {bbox.as_tuple()}")

    def _on_query_clicked(self) -> None:
        if self.roi_controller.state.bbox is None:
            QMessageBox.warning(self, "Missing ROI", "Please set an ROI (shapefile or bbox) before searching.")
            return

        start = self.query_panel.start_date.date().toPython()
        end = self.query_panel.end_date.date().toPython()
        if start > end:
            QMessageBox.warning(self, "Invalid dates", "Start date must be before or equal to end date")
            return

        dataset_key = self.query_panel.selected_dataset_key()
        max_cloud = int(self.query_panel.max_cloud.value())

        query = QueryModel(
            dataset_key=dataset_key,
            bbox=self.roi_controller.state.bbox,
            start_date=start,
            end_date=end,
            max_cloud=max_cloud,
        )

        self.results_table.clear()
        worker = self.query_controller.execute(query)
        worker.signals.batch_ready.connect(self.results_table.add_items)
        worker.signals.error.connect(lambda msg: QMessageBox.critical(self, "Query error", msg))
