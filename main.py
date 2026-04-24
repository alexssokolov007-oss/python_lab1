"""
Лабораторная работа №1 — демонстрационный запуск.

Показывает работу с тремя источниками задач через единый контракт TaskSource.
"""

from contract import TaskSource
from task_receiver import receive_tasks, receive_from_many
from sources import FileTaskSource, GeneratorTaskSource, ApiStubTaskSource


def print_section(title: str) -> None:
    print(f"\n{'=' * 50}")
    print(f"  {title}")
    print('=' * 50)


def demo_single_sources() -> None:
    print_section("1. Источник: файл (tasks.json)")
    file_source = FileTaskSource("tasks.json")
    for task in receive_tasks(file_source):
        print(f"  {task}")

    print_section("2. Источник: программный генератор (5 задач)")
    gen_source = GeneratorTaskSource(count=5)
    for task in receive_tasks(gen_source):
        print(f"  {task}")

    print_section("3. Источник: API-заглушка")
    api_source = ApiStubTaskSource(endpoint="default")
    for task in receive_tasks(api_source):
        print(f"  {task}")


def demo_combined_sources() -> None:
    print_section("4. Объединённый приём из всех источников")
    sources: list[TaskSource] = [
        FileTaskSource("tasks.json"),
        GeneratorTaskSource(count=3, factory=lambda i: {"step": i, "done": False}),
        ApiStubTaskSource(),
    ]
    all_tasks = receive_from_many(sources)
    print(f"  Всего задач получено: {len(all_tasks)}")
    for task in all_tasks:
        print(f"  {task}")


def demo_runtime_check() -> None:
    print_section("5. Runtime-проверка контракта")

    # Проверка корректного источника
    valid = GeneratorTaskSource(count=2)
    print(f"  GeneratorTaskSource — isinstance(TaskSource): {isinstance(valid, TaskSource)}")

    # Проверка объекта, не реализующего контракт
    class BadSource:
        pass

    bad = BadSource()
    print(f"  BadSource           — isinstance(TaskSource): {isinstance(bad, TaskSource)}")

    print("\n  Попытка передать BadSource в receive_tasks():")
    try:
        receive_tasks(bad)  # type: ignore[arg-type]
    except TypeError as exc:
        print(f"  TypeError поймана: {exc}")

    # issubclass — проверка на уровне класса
    print(f"\n  issubclass(FileTaskSource, TaskSource):      {issubclass(FileTaskSource, TaskSource)}")
    print(f"  issubclass(BadSource, TaskSource):           {issubclass(BadSource, TaskSource)}")


if __name__ == "__main__":
    demo_single_sources()
    demo_combined_sources()
    demo_runtime_check()
