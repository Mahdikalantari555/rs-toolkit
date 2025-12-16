from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)


class DownloadPanel(QGroupBox):
    output_dir_changed = Signal(str)
    download_clicked = Signal()

    def __init__(self) -> None:
        super().__init__("Download")

        self.output_dir = QLineEdit()
        self.output_dir.setReadOnly(True)
        self.pick_out = QPushButton("Choose folder…")
        self.pick_out.clicked.connect(self._pick_folder)

        out_row = QWidget()
        out_row_layout = QHBoxLayout(out_row)
        out_row_layout.setContentsMargins(0, 0, 0, 0)
        out_row_layout.addWidget(self.output_dir, 1)
        out_row_layout.addWidget(self.pick_out)

        self.parallel = QSpinBox()
        self.parallel.setRange(1, 8)
        self.parallel.setValue(2)

        self.download_btn = QPushButton("Download selected")
        self.download_btn.clicked.connect(self.download_clicked.emit)

        form = QFormLayout()
        form.addRow("Output", out_row)
        form.addRow("Parallel", self.parallel)

        root = QVBoxLayout(self)
        root.addLayout(form)
        root.addWidget(self.download_btn)
        root.addStretch(1)

    def _pick_folder(self) -> None:
        path = QFileDialog.getExistingDirectory(self, "Select output directory")
        if not path:
            return
        self.output_dir.setText(path)
        self.output_dir_changed.emit(path)

