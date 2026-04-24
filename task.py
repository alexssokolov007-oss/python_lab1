from dataclasses import dataclass
from typing import Any


@dataclass
class Task:
    """Минимальная структура задачи: идентификатор и произвольные данные."""

    id: str
    payload: Any

    def __repr__(self) -> str:
        return f"Task(id={self.id!r}, payload={self.payload!r})"
