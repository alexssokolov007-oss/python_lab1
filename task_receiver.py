from contract import TaskSource
from task import Task


def validate_source(source: object) -> None:
    if not isinstance(source, TaskSource):
        raise TypeError(
            f"{type(source).__name__} не реализует контракт TaskSource "
            "(нужен метод get_tasks() -> list[Task])"
        )


def receive_tasks(source: TaskSource) -> list[Task]:
    validate_source(source)
    return source.get_tasks()


def receive_from_many(sources: list[TaskSource]) -> list[Task]:
    all_tasks: list[Task] = []
    for source in sources:
        all_tasks.extend(receive_tasks(source))
    return all_tasks
