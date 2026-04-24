# Лабораторная работа №1 — Duck Typing и контракты источников задач

## Описание

Проект демонстрирует использование **duck typing** и **Protocol** (`typing.Protocol`) в Python для описания контрактов между компонентами. Реализованы три источника задач, которые соответствуют единому интерфейсу `TaskSource` без наследования от общего базового класса.

---

## Команды для запуска

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск основной программы

```bash
python main.py
```

### Запуск тестов

```bash
pytest
```

### Запуск тестов с отчётом о покрытии

```bash
pytest --cov=. --cov-report=term-missing
```

### Запуск отдельного модуля тестов

```bash
pytest tests/test_sources.py -v
```

---

## Архитектура

```
python lab1/
├── main.py               # Точка входа, демонстрационные сценарии
├── contract.py           # Протокол TaskSource (контракт)
├── task.py               # Датакласс Task
├── task_receiver.py      # Логика получения и валидации задач
├── tasks.json            # Пример данных для FileTaskSource
├── requirements.txt      # Зависимости проекта
├── pytest.ini            # Конфигурация pytest (coverage >= 80%)
├── sources/
│   ├── __init__.py
│   ├── file_source.py    # Источник: чтение из JSON-файла
│   ├── generator_source.py  # Источник: программная генерация
│   └── api_stub_source.py   # Источник: заглушка внешнего API
└── tests/
    ├── __init__.py
    ├── test_task.py
    ├── test_contract.py
    ├── test_task_receiver.py
    └── test_sources.py
```

### Компоненты

| Модуль | Назначение |
|---|---|
| `contract.py` | `TaskSource` — `@runtime_checkable Protocol` с методом `get_tasks()` |
| `task.py` | `Task(id, payload)` — универсальный датакласс задачи |
| `task_receiver.py` | `receive_tasks()`, `receive_from_many()` — приём и агрегация задач |
| `sources/file_source.py` | `FileTaskSource` — загрузка задач из JSON-файла |
| `sources/generator_source.py` | `GeneratorTaskSource` — генерация задач по счётчику и фабрике |
| `sources/api_stub_source.py` | `ApiStubTaskSource` — фиксированные ответы-заглушки API |

---

## Документация

### `TaskSource` (contract.py)

```python
@runtime_checkable
class TaskSource(Protocol):
    def get_tasks(self) -> list[Task]: ...
```

Любой класс, реализующий метод `get_tasks() -> list[Task]`, автоматически удовлетворяет контракту — без явного наследования. Поддерживается `isinstance()` и `issubclass()`.

---

### `Task` (task.py)

```python
@dataclass
class Task:
    id: str
    payload: Any
```

Базовая единица данных. `id` — строковый идентификатор, `payload` — произвольные данные задачи.

---

### `receive_tasks(source)` (task_receiver.py)

Принимает объект-источник, проверяет соответствие контракту `TaskSource` и возвращает список задач. При несоответствии выбрасывает `TypeError`.

```python
tasks = receive_tasks(FileTaskSource("tasks.json"))
```

---

### `receive_from_many(sources)` (task_receiver.py)

Принимает список источников, собирает задачи из каждого и возвращает объединённый список.

```python
tasks = receive_from_many([FileTaskSource("tasks.json"), GeneratorTaskSource(count=5)])
```

---

### `FileTaskSource(filepath)` (sources/file_source.py)

Загружает задачи из JSON-файла. Файл должен содержать массив объектов с полями `id` и `payload`.

```python
source = FileTaskSource("tasks.json")
tasks = source.get_tasks()
```

---

### `GeneratorTaskSource(count, factory=None)` (sources/generator_source.py)

Генерирует `count` задач. Опциональный параметр `factory: Callable[[int], Any]` определяет содержимое `payload` по индексу.

```python
source = GeneratorTaskSource(count=5, factory=lambda i: {"step": i})
tasks = source.get_tasks()  # [Task(id='gen-0', ...), ..., Task(id='gen-4', ...)]
```

---

### `ApiStubTaskSource(endpoint='default')` (sources/api_stub_source.py)

Имитирует ответ внешнего API. Endpoint `"default"` возвращает 3 фиксированные задачи. Неизвестный endpoint возвращает пустой список.

```python
source = ApiStubTaskSource(endpoint="default")
tasks = source.get_tasks()
```
