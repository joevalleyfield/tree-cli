from tree_cli.cli import walk


def test_walk_smoke(tmp_path, capsys):
    (tmp_path / "dir").mkdir()
    (tmp_path / "file.txt").write_text("x")

    walk(str(tmp_path))
    out = capsys.readouterr().out

    assert "dir" in out
    assert "file.txt" in out
