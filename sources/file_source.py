import json
from pathlib import Path
from typing import Any

from task import Task


class FileTaskSource:
    """Источник задач, загружаемых из JSON-файла."""

    def __init__(self, filepath: str | Path) -> None:
        self._filepath = Path(filepath)

    def get_tasks(self) -> list[Task]:
        """Читает задачи из JSON-файла. Ожидает массив объектов {id, payload}."""
        with self._filepath.open(encoding="utf-8") as fh:
            raw: list[dict[str, Any]] = json.load(fh)
        return [Task(id=str(item["id"]), payload=item["payload"]) for item in raw]
