import json
from pathlib import Path
from typing import Any

from task import Task


class FileTaskSource:
    """Загружает задачи из JSON-файла."""

    def __init__(self, filepath: str | Path) -> None:
        self._filepath = Path(filepath)

    def get_tasks(self) -> list[Task]:
        with self._filepath.open(encoding="utf-8") as fh:
            raw: list[dict[str, Any]] = json.load(fh)
        return [Task(id=str(item["id"]), payload=item["payload"]) for item in raw]
