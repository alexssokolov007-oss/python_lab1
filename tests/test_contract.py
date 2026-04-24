import pytest
from contract import TaskSource
from task import Task
from sources import FileTaskSource, GeneratorTaskSource, ApiStubTaskSource


def test_generator_source_satisfies_protocol():
    assert isinstance(GeneratorTaskSource(count=1), TaskSource)


def test_file_source_satisfies_protocol(tmp_path):
    f = tmp_path / "t.json"
    f.write_text('[{"id": "x", "payload": {}}]', encoding="utf-8")
    assert isinstance(FileTaskSource(f), TaskSource)


def test_api_stub_source_satisfies_protocol():
    assert isinstance(ApiStubTaskSource(), TaskSource)


def test_plain_class_does_not_satisfy_protocol():
    class NoGetTasks:
        pass

    assert not isinstance(NoGetTasks(), TaskSource)


def test_class_with_get_tasks_satisfies_protocol():
    class CustomSource:
        def get_tasks(self) -> list[Task]:
            return []

    assert isinstance(CustomSource(), TaskSource)


def test_issubclass_known_sources():
    assert issubclass(GeneratorTaskSource, TaskSource)
    assert issubclass(FileTaskSource, TaskSource)
    assert issubclass(ApiStubTaskSource, TaskSource)
