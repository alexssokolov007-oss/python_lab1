from typing import Callable, Any

from task import Task


class GeneratorTaskSource:
    """Генерирует задачи программно."""

    def __init__(
        self,
        count: int,
        factory: Callable[[int], Any] | None = None,
    ) -> None:
        self._count = count
        self._factory: Callable[[int], Any] = factory or (lambda i: {"value": i * 10})

    def get_tasks(self) -> list[Task]:
        return [
            Task(id=f"gen-{i}", payload=self._factory(i))
            for i in range(self._count)
        ]
