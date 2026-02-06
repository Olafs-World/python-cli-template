"""Command-line interface for my-tool."""

import json
import sys

import click

from . import __version__
from .core import search


@click.group()
@click.version_option(__version__, prog_name="my-tool")
def main():
    """My Tool - A brief description of what this tool does."""
    pass


@main.command()
@click.argument("query")
@click.option("--limit", "-l", default=10, help="Maximum number of results")
@click.option(
    "--format", "-f", "output_format",
    type=click.Choice(["json", "text"]),
    default="json",
    help="Output format"
)
@click.option("--verbose", "-v", is_flag=True, help="Show debug information")
def search_cmd(query: str, limit: int, output_format: str, verbose: bool):
    """Search for something.

    Example: my-tool search "query" --limit 5
    """
    if verbose:
        click.echo(f"Searching for: {query}", err=True)

    try:
        results = search(query, limit=limit)

        if output_format == "json":
            click.echo(json.dumps(results, indent=2))
        else:
            for item in results.get("results", []):
                click.echo(f"- {item}")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


# Alias for convenience
main.add_command(search_cmd, name="search")


if __name__ == "__main__":
    main()
