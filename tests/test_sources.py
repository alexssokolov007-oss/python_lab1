import json
import pytest
from task import Task
from sources import FileTaskSource, GeneratorTaskSource, ApiStubTaskSource


# --- FileTaskSource ---

def test_file_source_loads_tasks(tmp_path):
    data = [
        {"id": "f-1", "payload": {"text": "task one"}},
        {"id": "f-2", "payload": {"text": "task two"}},
    ]
    p = tmp_path / "tasks.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    source = FileTaskSource(p)
    tasks = source.get_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == "f-1"
    assert tasks[1].payload == {"text": "task two"}


def test_file_source_returns_task_instances(tmp_path):
    data = [{"id": "x", "payload": None}]
    p = tmp_path / "t.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    tasks = FileTaskSource(p).get_tasks()
    assert all(isinstance(t, Task) for t in tasks)


def test_file_source_empty_file(tmp_path):
    p = tmp_path / "empty.json"
    p.write_text("[]", encoding="utf-8")
    assert FileTaskSource(p).get_tasks() == []


def test_file_source_id_is_string(tmp_path):
    data = [{"id": 99, "payload": {}}]
    p = tmp_path / "t.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    tasks = FileTaskSource(p).get_tasks()
    assert tasks[0].id == "99"
    assert isinstance(tasks[0].id, str)


# --- GeneratorTaskSource ---

def test_generator_default_factory():
    tasks = GeneratorTaskSource(count=3).get_tasks()
    assert len(tasks) == 3
    assert tasks[0].payload == {"value": 0}
    assert tasks[2].payload == {"value": 20}


def test_generator_custom_factory():
    tasks = GeneratorTaskSource(count=2, factory=lambda i: i * 5).get_tasks()
    assert tasks[0].payload == 0
    assert tasks[1].payload == 5


def test_generator_ids():
    tasks = GeneratorTaskSource(count=3).get_tasks()
    assert [t.id for t in tasks] == ["gen-0", "gen-1", "gen-2"]


def test_generator_zero_count():
    assert GeneratorTaskSource(count=0).get_tasks() == []


def test_generator_returns_task_instances():
    tasks = GeneratorTaskSource(count=4).get_tasks()
    assert all(isinstance(t, Task) for t in tasks)


# --- ApiStubTaskSource ---

def test_api_stub_default_endpoint():
    tasks = ApiStubTaskSource().get_tasks()
    assert len(tasks) == 3
    assert tasks[0].id == "api-1"


def test_api_stub_explicit_default_endpoint():
    tasks = ApiStubTaskSource(endpoint="default").get_tasks()
    assert len(tasks) == 3


def test_api_stub_unknown_endpoint_returns_empty():
    tasks = ApiStubTaskSource(endpoint="nonexistent").get_tasks()
    assert tasks == []


def test_api_stub_returns_task_instances():
    tasks = ApiStubTaskSource().get_tasks()
    assert all(isinstance(t, Task) for t in tasks)


def test_api_stub_payload_structure():
    tasks = ApiStubTaskSource().get_tasks()
    assert "action" in tasks[0].payload
    assert "data" in tasks[0].payload
