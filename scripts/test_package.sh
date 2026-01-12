#!/bin/bash
# Test script for installing and testing the package

set -euo pipefail

echo "=========================================="
echo "Testing markdown-to-excel package"
echo "=========================================="
echo ""

# Create temporary virtual environment
TEST_DIR=$(mktemp -d)
VENV_DIR="$TEST_DIR/venv"
PACKAGE_DIR="$TEST_DIR/package"

echo "Creating temporary test environment..."
mkdir -p "$PACKAGE_DIR"
echo "✓ Test directory created: $TEST_DIR"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"
echo "✓ Virtual environment created and activated"
echo ""

# Install build dependencies
echo "Installing build dependencies..."
pip install --upgrade pip
pip install build
echo "✓ Build dependencies installed"
echo ""

# Build package
echo "Building package..."
cd "$(dirname "$0")/.."
python3 -m build --outdir "$PACKAGE_DIR"
echo "✓ Package built"
echo ""

# Install package
echo "Installing package..."
PACKAGE_FILE=$(ls "$PACKAGE_DIR"/*.whl | head -1)
pip install "$PACKAGE_FILE"
echo "✓ Package installed"
echo ""

# Test CLI command
echo "Testing CLI command..."
if command -v markdown-to-excel &> /dev/null; then
    echo "✓ CLI command 'markdown-to-excel' is available"
    markdown-to-excel --help || true
else
    echo "✗ CLI command 'markdown-to-excel' not found"
    exit 1
fi
echo ""

# Test Python import
echo "Testing Python import..."
python3 -c "
from src import __version__
from src.agents import MDParser, SemanticResolver
print(f'✓ Package version: {__version__}')
print('✓ Main classes imported successfully')
"
echo ""

# Cleanup
echo "Cleaning up..."
deactivate
rm -rf "$TEST_DIR"
echo "✓ Cleanup completed"
echo ""

echo "=========================================="
echo "Package test completed successfully!"
echo "=========================================="
