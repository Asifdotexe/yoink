from unittest.mock import patch

import pytest

from yoink.cli.main import main


def test_cli_help():
    with patch("sys.argv", ["yoink", "--help"]):
        try:
            main()
        except SystemExit as e:
            assert e.code == 0


def test_cli_raw(tmp_path):
    # Setup test file
    test_file = tmp_path / "foo.py"
    test_file.write_text("def run():\n    # Comment to be kept\n    pass")

    output_file = tmp_path / "output.md"

    # Run in --raw mode
    with patch("sys.argv", ["yoink", str(test_file), "-o", str(output_file), "--raw"]):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "# Comment to be kept" in content


def test_cli_max_size(tmp_path):
    # Setup test file that is relatively large (e.g., 5 KB)
    test_file = tmp_path / "large.py"
    # Write 5000 characters (approx 5 KB)
    test_file.write_text("a" * 5000)

    output_file = tmp_path / "output.md"

    # Run with --max-size 2 (2 KB limit, so 5 KB file should be skipped)
    with patch(
        "sys.argv", ["yoink", str(test_file), "-o", str(output_file), "--max-size", "2"]
    ):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "File skipped: size" in content
    assert "exceeds limit" in content
    assert "[Skipped >" in content
    assert "`large.py`" in content
    assert "--max-size" in content
    assert content.index("[Skipped >") < content.index("## FL")


def test_cli_no_tree(tmp_path):
    test_file = tmp_path / "simple.py"
    test_file.write_text("print('hello')")
    output_file = tmp_path / "output_notree.md"

    with patch("sys.argv", ["yoink", str(test_file), "-o", str(output_file), "--no-tree"]):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "## FL" in content
    assert "## DT" not in content


@pytest.mark.parametrize("key", ["visualize", "visualise"])
def test_cli_config_visualize(tmp_path, key):
    test_file = tmp_path / "simple.py"
    test_file.write_text("print('hello')")
    config_file = tmp_path / ".yoinkconfig.json"
    config_file.write_text(f'{{"{key}": false}}')
    output_file = tmp_path / f"output_config_{key}.md"

    with patch(
        "sys.argv",
        ["yoink", str(tmp_path), "-o", str(output_file), "-c", str(config_file)],
    ):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "## FL" in content
    assert "## DT" not in content


def test_cli_default_visualize(tmp_path):
    test_file = tmp_path / "simple.py"
    test_file.write_text("print('hello')")
    output_file = tmp_path / "output_default.md"

    with patch("sys.argv", ["yoink", str(test_file), "-o", str(output_file)]):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "## FL" in content
    assert "## DT" in content


def test_cli_config_censor(tmp_path):
    test_file = tmp_path / "app.py"
    test_file.write_text(
        "def connect_to_google():\n    return 'http://db.internal.net'"
    )
    config_file = tmp_path / ".yoinkconfig.json"
    config_file.write_text(
        '{"censor_words": ["Google"], "censor_domains": ["internal.net"]}'
    )
    output_file = tmp_path / "output.md"

    with patch(
        "sys.argv",
        ["yoink", str(test_file), "-o", str(output_file), "-c", str(config_file)],
    ):
        main()

    assert output_file.exists()
    content = output_file.read_text()
    assert "Google" not in content
    assert "internal.net" not in content

    from yoink.core.shield import generate_pseudonym

    google_pseudo = generate_pseudonym("Google")
    assert f"connect_to_{google_pseudo}" in content


def test_cli_censor_tui_call():
    with (
        patch("sys.argv", ["yoink", "censor", "tui"]),
        patch("yoink.cli.tui.run_censor_tui") as mock_tui,
    ):
        try:
            main()
        except SystemExit as e:
            assert e.code == 0
        mock_tui.assert_called_once()


def test_cli_censor_init_call():
    with (
        patch("sys.argv", ["yoink", "censor", "init"]),
        patch("yoink.cli.tui.run_censor_init") as mock_init,
    ):
        try:
            main()
        except SystemExit as e:
            assert e.code == 0
        mock_init.assert_called_once()


def test_cli_censor_show_call():
    with (
        patch("sys.argv", ["yoink", "censor", "show"]),
        patch("yoink.cli.tui.run_censor_show") as mock_show,
    ):
        try:
            main()
        except SystemExit as e:
            assert e.code == 0
        mock_show.assert_called_once()


@pytest.mark.parametrize("flag", ["-V", "--version"])
def test_cli_version(capsys, flag):
    from yoink import __version__

    with patch("sys.argv", ["yoink", flag]):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 0

    captured = capsys.readouterr()
    assert __version__ in captured.out


@pytest.mark.parametrize("flag", ["-h", "--help"])
def test_cli_censor_help(capsys, flag):
    with patch("sys.argv", ["yoink", "censor", flag]):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 0

    out = capsys.readouterr().out
    assert "init" in out
    assert "show" in out
    assert "tui" in out


def test_cli_max_size_zero_unlimited(tmp_path):
    test_file = tmp_path / "big.py"
    test_file.write_text("x = 1\n" * 20000)  # ~120 KB (> 100 KB default)
    output_file = tmp_path / "output.md"

    with patch(
        "sys.argv", ["yoink", str(test_file), "-o", str(output_file), "--max-size", "0"]
    ):
        main()

    content = output_file.read_text()
    assert "File skipped" not in content
    assert "[Skipped >" not in content
    assert "x = 1" in content


def test_cli_compress_rate_implies_compress(tmp_path):
    test_file = tmp_path / "notes.md"
    test_file.write_text("# Hello\n\nSome prose.\n")
    output_file = tmp_path / "output.md"

    with (
        patch(
            "sys.argv",
            ["yoink", str(test_file), "-o", str(output_file), "--compress-rate", "0.3"],
        ),
        patch("yoink.cli.main.pack_codebase", return_value="# YP\n") as mock_pack,
    ):
        main()

    mock_pack.assert_called_once()
    options = mock_pack.call_args.kwargs["options"]
    assert options.compress is True
    assert options.compress_rate == 0.3


def test_cli_negative_max_size_rejected(tmp_path, capsys):
    test_file = tmp_path / "a.py"
    test_file.write_text("x = 1\n")

    with patch("sys.argv", ["yoink", str(test_file), "--max-size", "-1"]):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1

    assert "non-negative" in capsys.readouterr().err


def test_cli_negative_config_max_size_rejected(tmp_path, capsys):
    test_file = tmp_path / "a.py"
    test_file.write_text("x = 1\n")
    cfg = tmp_path / ".yoinkconfig.json"
    cfg.write_text('{"max_file_size_kb": -5}')

    with patch("sys.argv", ["yoink", str(test_file), "-c", str(cfg)]):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1

    assert "non-negative" in capsys.readouterr().err
