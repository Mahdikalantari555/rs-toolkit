from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import QObject, QRunnable, Signal

from ..models.item import ItemModel
from ..models.query import QueryModel
from ..services.mpc_service import MPCService


class QueryWorkerSignals(QObject):
    batch_ready = Signal(list)
    finished = Signal(int)
    error = Signal(str)


@dataclass(frozen=True)
class QueryWorkerConfig:
    batch_size: int = 100
    limit: int | None = None


class QueryWorker(QRunnable):
    def __init__(
        self,
        *,
        service: MPCService,
        query: QueryModel,
        config: QueryWorkerConfig | None = None,
        cancel_flag: dict[str, bool] | None = None,
    ) -> None:
        super().__init__()
        self.signals = QueryWorkerSignals()
        self._service = service
        self._query = query
        self._cfg = config or QueryWorkerConfig()
        self._cancel = cancel_flag if cancel_flag is not None else {"cancel": False}

    def run(self) -> None:
        try:
            batch: list[ItemModel] = []
            total = 0

            for item in self._service.search_items(self._query, limit=self._cfg.limit):
                if self._cancel.get("cancel"):
                    break

                batch.append(item)
                total += 1
                if len(batch) >= self._cfg.batch_size:
                    self.signals.batch_ready.emit(batch)
                    batch = []

            if batch:
                self.signals.batch_ready.emit(batch)
            self.signals.finished.emit(total)

        except Exception as e:
            self.signals.error.emit(str(e))

