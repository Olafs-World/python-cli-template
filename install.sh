#!/usr/bin/env bash
# Install my-tool using the best available method

set -e

PACKAGE="my-tool"

echo "Installing $PACKAGE..."

# Try uv first (fastest)
if command -v uv &> /dev/null; then
    echo "Using uv..."
    uv tool install "$PACKAGE"
    echo "✓ Installed with uv"
    exit 0
fi

# Try pipx (isolated environments)
if command -v pipx &> /dev/null; then
    echo "Using pipx..."
    pipx install "$PACKAGE"
    echo "✓ Installed with pipx"
    exit 0
fi

# Fall back to pip
if command -v pip &> /dev/null; then
    echo "Using pip..."
    pip install --user "$PACKAGE"
    echo "✓ Installed with pip"
    echo "Note: Consider installing uv or pipx for better isolation"
    exit 0
fi

echo "Error: No package manager found. Install uv, pipx, or pip first."
echo "  uv:   curl -LsSf https://astral.sh/uv/install.sh | sh"
echo "  pipx: python3 -m pip install --user pipx"
exit 1
