from tree_cli.cli import walk

def test_ignore_directory(tmp_path, capsys):
    (tmp_path / "__pycache__").mkdir()
    (tmp_path / "visible").mkdir()

    walk(str(tmp_path), ignore=["__pycache__"])
    out = capsys.readouterr().out

    assert "__pycache__" not in out
    assert "visible" in out


def test_ignore_wildcard(tmp_path, capsys):
    (tmp_path / "a.pyc").write_text("x")
    (tmp_path / "b.txt").write_text("x")

    walk(str(tmp_path), ignore=["*.pyc"])
    out = capsys.readouterr().out

    assert "a.pyc" not in out
    assert "b.txt" in out


def test_walk_smoke(tmp_path, capsys):
    (tmp_path / "dir").mkdir()
    (tmp_path / "file.txt").write_text("x")

    walk(str(tmp_path))
    out = capsys.readouterr().out

    assert "dir" in out
    assert "file.txt" in out
