from typing import Protocol, runtime_checkable

from task import Task


@runtime_checkable
class TaskSource(Protocol):
    """
    Контракт источника задач.

    Любой объект, реализующий метод get_tasks() с правильной сигнатурой,
    автоматически удовлетворяет этому контракту (duck typing через Protocol).
    Общий базовый класс не требуется и не используется.
    """

    def get_tasks(self) -> list[Task]:
        """Возвращает список задач из источника."""
        ...
