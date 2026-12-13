"""Tests for the CLI entry point."""

from my_cli_tool.cli import main


def test_greet_with_name(capsys):
    assert main(["World"]) == 0
    out = capsys.readouterr().out
    assert "Hello, World!" in out


def test_greet_default(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "my-cli-tool" in out
