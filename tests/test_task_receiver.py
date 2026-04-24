import pytest
from task import Task
from task_receiver import validate_source, receive_tasks, receive_from_many
from sources import GeneratorTaskSource, ApiStubTaskSource


class ValidSource:
    def get_tasks(self) -> list[Task]:
        return [Task(id="v-1", payload="ok")]


class InvalidSource:
    pass


def test_validate_source_accepts_valid():
    validate_source(ValidSource())


def test_validate_source_rejects_invalid():
    with pytest.raises(TypeError, match="не реализует контракт TaskSource"):
        validate_source(InvalidSource())


def test_validate_source_error_message_contains_class_name():
    with pytest.raises(TypeError, match="InvalidSource"):
        validate_source(InvalidSource())


def test_receive_tasks_returns_list():
    result = receive_tasks(ValidSource())
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0].id == "v-1"


def test_receive_tasks_raises_for_bad_source():
    with pytest.raises(TypeError):
        receive_tasks(InvalidSource())  # type: ignore


def test_receive_from_many_combines_sources():
    s1 = GeneratorTaskSource(count=2)
    s2 = GeneratorTaskSource(count=3)
    result = receive_from_many([s1, s2])
    assert len(result) == 5


def test_receive_from_many_empty_list():
    assert receive_from_many([]) == []


def test_receive_from_many_single_source():
    result = receive_from_many([ApiStubTaskSource()])
    assert len(result) == 3


def test_receive_from_many_preserves_order():
    s1 = GeneratorTaskSource(count=2)
    s2 = ApiStubTaskSource()
    result = receive_from_many([s1, s2])
    assert result[0].id.startswith("gen-")
    assert result[2].id.startswith("api-")
