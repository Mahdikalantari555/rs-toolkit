from __future__ import annotations

from datetime import datetime

from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt
from PySide6.QtWidgets import QGroupBox, QTableView, QVBoxLayout

from ..models.item import ItemModel


class ResultsTableModel(QAbstractTableModel):
    headers = ["Item ID", "Date", "Cloud %", "Platform", "Tile/Path-Row"]

    def __init__(self) -> None:
        super().__init__()
        self._items: list[ItemModel] = []

    def clear(self) -> None:
        self.beginResetModel()
        self._items = []
        self.endResetModel()

    def add_items(self, items: list[ItemModel]) -> None:
        if not items:
            return
        start = len(self._items)
        end = start + len(items) - 1
        self.beginInsertRows(QModelIndex(), start, end)
        self._items.extend(items)
        self.endInsertRows()

    def rowCount(self, parent: QModelIndex | None = None) -> int:  # noqa: N802
        return len(self._items)

    def columnCount(self, parent: QModelIndex | None = None) -> int:  # noqa: N802
        return len(self.headers)

    def headerData(self, section: int, orientation: Qt.Orientation, role: int = Qt.DisplayRole):  # noqa: N802
        if role != Qt.DisplayRole:
            return None
        if orientation == Qt.Horizontal:
            return self.headers[section]
        return str(section)

    def data(self, index: QModelIndex, role: int = Qt.DisplayRole):  # noqa: N802
        if not index.isValid() or role not in (Qt.DisplayRole,):
            return None

        item = self._items[index.row()]
        col = index.column()
        if col == 0:
            return item.item_id
        if col == 1:
            if item.datetime is None:
                return ""
            if isinstance(item.datetime, datetime):
                return item.datetime.date().isoformat()
            return str(item.datetime)
        if col == 2:
            return "" if item.cloud_cover is None else f"{item.cloud_cover:.1f}"
        if col == 3:
            return item.platform or ""
        if col == 4:
            return item.tile or ""
        return None

    def sort(self, column: int, order: Qt.SortOrder = Qt.AscendingOrder) -> None:  # noqa: N802
        reverse = order == Qt.DescendingOrder

        def key_fn(it: ItemModel):
            if column == 0:
                return it.item_id
            if column == 1:
                return it.datetime or datetime.min
            if column == 2:
                return it.cloud_cover if it.cloud_cover is not None else 1e9
            if column == 3:
                return it.platform or ""
            if column == 4:
                return it.tile or ""
            return it.item_id

        self.layoutAboutToBeChanged.emit()
        self._items.sort(key=key_fn, reverse=reverse)
        self.layoutChanged.emit()


class ResultsTable(QGroupBox):
    def __init__(self) -> None:
        super().__init__("Results")

        self.model = ResultsTableModel()
        self.table = QTableView()
        self.table.setModel(self.model)
        self.table.setSortingEnabled(True)
        self.table.setSelectionBehavior(QTableView.SelectRows)
        self.table.setSelectionMode(QTableView.ExtendedSelection)

        root = QVBoxLayout(self)
        root.addWidget(self.table)

    def clear(self) -> None:
        self.model.clear()

    def add_items(self, items: list[ItemModel]) -> None:
        self.model.add_items(items)

