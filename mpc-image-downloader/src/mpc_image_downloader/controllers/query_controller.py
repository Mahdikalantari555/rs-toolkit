from __future__ import annotations

from PySide6.QtCore import QThreadPool

from ..models.query import QueryModel
from ..services.mpc_service import MPCService
from ..workers.query_worker import QueryWorker


class QueryController:
    def __init__(self, *, pool: QThreadPool | None = None, service: MPCService | None = None) -> None:
        self._pool = pool or QThreadPool.globalInstance()
        self._service = service or MPCService()
        self._cancel = {"cancel": False}

    def cancel(self) -> None:
        self._cancel["cancel"] = True

    def execute(self, query: QueryModel) -> QueryWorker:
        self._cancel["cancel"] = False
        worker = QueryWorker(service=self._service, query=query, cancel_flag=self._cancel)
        self._pool.start(worker)
        return worker

