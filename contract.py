from typing import Protocol, runtime_checkable

from task import Task


@runtime_checkable
class TaskSource(Protocol):
    """Контракт источника задач. Любой класс с методом get_tasks() его удовлетворяет."""

    def get_tasks(self) -> list[Task]:
        ...
