#!/bin/bash
# Build script for markdown-to-excel package

set -euo pipefail

echo "=========================================="
echo "Building markdown-to-excel package"
echo "=========================================="
echo ""

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build/ dist/ *.egg-info
echo "✓ Cleaned previous builds"
echo ""

# Install build dependencies
echo "Installing build dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install build twine
echo "✓ Installed build dependencies"
echo ""

# Build package
echo "Building package..."
python3 -m build
echo "✓ Package built successfully"
echo ""

# Check package
echo "Checking package..."
twine check dist/*
echo "✓ Package check passed"
echo ""

echo "=========================================="
echo "Build completed successfully!"
echo "=========================================="
echo ""
echo "Built packages:"
ls -lh dist/
echo ""
echo "To upload to TestPyPI:"
echo "  twine upload --repository testpypi dist/*"
echo ""
echo "To upload to PyPI:"
echo "  twine upload dist/*"
