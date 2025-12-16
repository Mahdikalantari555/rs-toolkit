from __future__ import annotations

from datetime import date, timedelta

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QFormLayout,
    QGroupBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from ..services.dataset_registry import load_registry


class QueryPanel(QGroupBox):
    query_clicked = Signal()

    def __init__(self) -> None:
        super().__init__("Query")

        self.dataset = QComboBox()
        self._registry = load_registry()
        self.dataset.addItems(self._registry.labels())

        today = date.today()
        one_year_ago = today - timedelta(days=365)

        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDate(one_year_ago)

        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDate(today)

        self.max_cloud = QSpinBox()
        self.max_cloud.setRange(0, 100)
        self.max_cloud.setValue(100)
        self.max_cloud.setSuffix("%")

        self.query_btn = QPushButton("Search")
        self.query_btn.clicked.connect(self.query_clicked.emit)

        form = QFormLayout()
        form.addRow("Dataset", self.dataset)
        form.addRow("Start", self.start_date)
        form.addRow("End", self.end_date)
        form.addRow("Max cloud", self.max_cloud)

        root = QVBoxLayout(self)
        root.addLayout(form)
        root.addWidget(self.query_btn)
        root.addStretch(1)

    def selected_dataset_key(self) -> str:
        label = self.dataset.currentText()
        return self._registry.get_by_label(label).key
