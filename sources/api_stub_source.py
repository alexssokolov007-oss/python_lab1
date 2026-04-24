from typing import Any

from task import Task

# Имитация ответа внешнего API — фиксированный набор записей
_STUB_RESPONSES: dict[str, list[dict[str, Any]]] = {
    "default": [
        {"id": "api-1", "payload": {"action": "process",   "data": "hello"}},
        {"id": "api-2", "payload": {"action": "transform", "data": "world"}},
        {"id": "api-3", "payload": {"action": "validate",  "data": "42"}},
    ]
}


class ApiStubTaskSource:
    """
    Источник задач, имитирующий получение данных из внешнего API.

    Заглушка возвращает предопределённый набор записей для указанного endpoint-а.
    """

    def __init__(self, endpoint: str = "default") -> None:
        self._endpoint = endpoint

    def get_tasks(self) -> list[Task]:
        """Возвращает задачи, соответствующие зарегистрированному endpoint-у."""
        raw = _STUB_RESPONSES.get(self._endpoint, [])
        return [Task(id=item["id"], payload=item["payload"]) for item in raw]
