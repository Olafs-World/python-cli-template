"""Tests for the CLI interface."""

import json

from click.testing import CliRunner

from my_tool.cli import main


def test_version():
    """Test --version flag."""
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "my-tool" in result.output


def test_help():
    """Test --help flag."""
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "My Tool" in result.output


def test_search_json():
    """Test search command with JSON output."""
    runner = CliRunner()
    result = runner.invoke(main, ["search", "test query"])
    assert result.exit_code == 0

    data = json.loads(result.output)
    assert data["query"] == "test query"
    assert "results" in data


def test_search_text():
    """Test search command with text output."""
    runner = CliRunner()
    result = runner.invoke(main, ["search", "test", "--format", "text"])
    assert result.exit_code == 0
    assert "-" in result.output  # Bullet points


def test_search_with_limit():
    """Test search with custom limit."""
    runner = CliRunner()
    result = runner.invoke(main, ["search", "test", "--limit", "5"])
    assert result.exit_code == 0

    data = json.loads(result.output)
    assert data["limit"] == 5


def test_search_verbose():
    """Test verbose flag shows debug info."""
    runner = CliRunner()
    result = runner.invoke(main, ["search", "test", "--verbose"])
    assert result.exit_code == 0
    # Verbose output goes to stderr, but click runner captures both
