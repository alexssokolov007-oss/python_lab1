import pytest
from task import Task


def test_task_creation():
    t = Task(id="t-1", payload={"key": "value"})
    assert t.id == "t-1"
    assert t.payload == {"key": "value"}


def test_task_repr_contains_id_and_payload():
    t = Task(id="abc", payload=42)
    r = repr(t)
    assert "abc" in r
    assert "42" in r


def test_task_equality():
    t1 = Task(id="x", payload="data")
    t2 = Task(id="x", payload="data")
    assert t1 == t2


def test_task_inequality():
    t1 = Task(id="x", payload="a")
    t2 = Task(id="y", payload="b")
    assert t1 != t2


def test_task_with_none_payload():
    t = Task(id="null-task", payload=None)
    assert t.payload is None


def test_task_with_list_payload():
    t = Task(id="list-task", payload=[1, 2, 3])
    assert t.payload == [1, 2, 3]
