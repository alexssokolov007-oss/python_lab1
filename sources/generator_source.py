from typing import Callable, Any

from task import Task


class GeneratorTaskSource:
    """Источник задач, генерируемых программно по заданной функции-фабрике."""

    def __init__(
        self,
        count: int,
        factory: Callable[[int], Any] | None = None,
    ) -> None:
        self._count = count
        # Фабрика по умолчанию — простые числовые payload-ы
        self._factory: Callable[[int], Any] = factory or (lambda i: {"value": i * 10})

    def get_tasks(self) -> list[Task]:
        """Генерирует count задач, применяя фабрику к каждому индексу."""
        return [
            Task(id=f"gen-{i}", payload=self._factory(i))
            for i in range(self._count)
        ]
