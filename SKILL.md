# My Tool

A brief description of what this tool does.

## Installation

```bash
# Using uv (recommended)
uv tool install my-tool

# Using pip
pip install my-tool

# Using curl installer
curl -fsSL https://raw.githubusercontent.com/Olafs-World/my-tool/main/install.sh | bash
```

## Usage

```bash
# Basic usage
my-tool --help

# Example command
my-tool search "query" --limit 10
```

## Examples

### Example 1: Basic Search

```bash
my-tool search "example query"
```

Output:
```json
{
  "results": [...]
}
```

### Example 2: With Options

```bash
my-tool search "example" --format json --limit 5
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--format` | Output format (json, text) | json |
| `--limit` | Max results | 10 |
| `--verbose` | Show debug info | false |

## Links

- **PyPI**: https://pypi.org/project/my-tool/
- **GitHub**: https://github.com/Olafs-World/my-tool
- **Issues**: https://github.com/Olafs-World/my-tool/issues
