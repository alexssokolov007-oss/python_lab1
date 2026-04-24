from contract import TaskSource
from task import Task


def validate_source(source: object) -> None:
    """
    Runtime-проверка соблюдения контракта TaskSource.
    Поднимает TypeError, если объект не реализует протокол.
    """
    if not isinstance(source, TaskSource):
        raise TypeError(
            f"{type(source).__name__} не реализует контракт TaskSource: "
            "требуется метод get_tasks() -> list[Task]"
        )


def receive_tasks(source: TaskSource) -> list[Task]:
    """
    Принимает задачи из произвольного источника, соответствующего контракту.

    Выполняет runtime-проверку контракта перед обращением к источнику.
    Архитектура открыта для новых источников без изменения этого кода.
    """
    validate_source(source)
    tasks = source.get_tasks()
    return tasks


def receive_from_many(sources: list[TaskSource]) -> list[Task]:
    """Принимает и объединяет задачи из нескольких источников."""
    all_tasks: list[Task] = []
    for source in sources:
        all_tasks.extend(receive_tasks(source))
    return all_tasks
