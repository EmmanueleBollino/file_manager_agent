import os
import pytest
from types import SimpleNamespace
from tools.file_manager_tools import list_files, read_file, write_file, delete_file

# Dummy RunContext
ctx = SimpleNamespace()


@pytest.fixture
def temp_file(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello, world!")
    return test_file


def test_list_files(tmp_path, monkeypatch):
    (tmp_path / "a.txt").write_text("a")
    (tmp_path / "b.txt").write_text("b")

    monkeypatch.setenv("BASE_DIR", str(tmp_path))
    result = list_files(ctx)
    assert "a.txt" in result
    assert "b.txt" in result


def test_read_file(temp_file, monkeypatch):
    monkeypatch.setenv("BASE_DIR", str(temp_file.parent))
    result = read_file(ctx, filename="test.txt")
    assert result == "Hello, world!"


def test_write_file(tmp_path, monkeypatch):
    monkeypatch.setenv("BASE_DIR", str(tmp_path))
    result = write_file(ctx, filename="new.txt", content="Hi!", mode="w")
    assert result == "File 'new.txt' written in mode 'w'."
    assert (tmp_path / "new.txt").read_text() == "Hi!"


def test_delete_file(tmp_path, monkeypatch):
    monkeypatch.setenv("BASE_DIR", str(tmp_path))
    file = tmp_path / "del.txt"
    file.write_text("bye")
    result = delete_file(ctx, filename="del.txt")
    assert result == "File 'del.txt' deleted."
    assert not file.exists()


def test_read_nonexistent_file(tmp_path, monkeypatch):
    monkeypatch.setenv("BASE_DIR", str(tmp_path))
    with pytest.raises(FileNotFoundError):
        read_file(ctx, filename="ghost.txt")


def test_delete_nonexistent_file(tmp_path, monkeypatch):
    monkeypatch.setenv("BASE_DIR", str(tmp_path))
    with pytest.raises(FileNotFoundError):
        delete_file(ctx, filename="missing.txt")
