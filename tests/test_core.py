"""Tests for core business logic."""

import pytest

from my_tool.core import search


def test_search_basic():
    """Test basic search functionality."""
    result = search("test query")

    assert result["query"] == "test query"
    assert result["limit"] == 10
    assert "results" in result
    assert isinstance(result["results"], list)


def test_search_with_limit():
    """Test search respects limit parameter."""
    result = search("test", limit=5)
    assert result["limit"] == 5


def test_search_empty_query():
    """Test that empty query raises error."""
    with pytest.raises(ValueError, match="cannot be empty"):
        search("")


def test_search_invalid_limit():
    """Test that invalid limit raises error."""
    with pytest.raises(ValueError, match="at least 1"):
        search("test", limit=0)


def test_search_returns_count():
    """Test that count matches results length."""
    result = search("test", limit=10)
    assert result["count"] == len(result["results"])


class TestSearchEdgeCases:
    """Edge case tests for search function."""

    def test_special_characters(self):
        """Test query with special characters."""
        result = search("test & query <with> special")
        assert result["query"] == "test & query <with> special"

    def test_unicode(self):
        """Test query with unicode characters."""
        result = search("日本語 테스트")
        assert result["query"] == "日本語 테스트"

    def test_very_long_query(self):
        """Test with very long query string."""
        long_query = "test " * 100
        result = search(long_query)
        assert result["query"] == long_query
