from typing import Any

from task import Task

_STUB_RESPONSES: dict[str, list[dict[str, Any]]] = {
    "default": [
        {"id": "api-1", "payload": {"action": "process",   "data": "hello"}},
        {"id": "api-2", "payload": {"action": "transform", "data": "world"}},
        {"id": "api-3", "payload": {"action": "validate",  "data": "42"}},
    ]
}


class ApiStubTaskSource:
    """Имитирует получение задач из внешнего API."""

    def __init__(self, endpoint: str = "default") -> None:
        self._endpoint = endpoint

    def get_tasks(self) -> list[Task]:
        raw = _STUB_RESPONSES.get(self._endpoint, [])
        return [Task(id=item["id"], payload=item["payload"]) for item in raw]
