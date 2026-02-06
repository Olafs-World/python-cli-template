"""Core business logic for my-tool.

Keep the CLI thin - put actual logic here so it's testable.
"""

from typing import Any


def search(query: str, limit: int = 10) -> dict[str, Any]:
    """Search for something.

    Args:
        query: The search query
        limit: Maximum number of results to return

    Returns:
        Dictionary containing search results

    Example:
        >>> results = search("example", limit=5)
        >>> print(results["results"])
    """
    # TODO: Implement actual search logic
    # This is a placeholder that returns mock data

    if not query:
        raise ValueError("Query cannot be empty")

    if limit < 1:
        raise ValueError("Limit must be at least 1")

    # Mock results for template
    results = [f"Result {i + 1} for '{query}'" for i in range(min(limit, 3))]

    return {
        "query": query,
        "limit": limit,
        "count": len(results),
        "results": results,
    }
