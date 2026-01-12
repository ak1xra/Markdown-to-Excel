# PyPI Publishing Guide

This guide explains how to publish the Markdown to Excel Converter package to PyPI.

## Prerequisites

1. **PyPI Account**: Create an account at [PyPI](https://pypi.org/account/register/)
2. **TestPyPI Account**: Create an account at [TestPyPI](https://test.pypi.org/account/register/)
3. **API Token**: Generate an API token from your PyPI account settings

## Step 1: Install Build Tools

```bash
pip install --upgrade pip
pip install build twine
```

## Step 2: Build the Package

```bash
# Clean previous builds
rm -rf build/ dist/ *.egg-info

# Build the package
python -m build
```

This will create:
- `dist/markdown-to-excel-1.0.0.tar.gz` (source distribution)
- `dist/markdown_to_excel-1.0.0-py3-none-any.whl` (wheel distribution)

## Step 3: Check the Package

```bash
twine check dist/*
```

This validates the package metadata and files.

## Step 4: Test on TestPyPI

### Upload to TestPyPI

```bash
twine upload --repository testpypi dist/*
```

You will be prompted for:
- Username: `__token__`
- Password: Your TestPyPI API token (starts with `pypi-`)

### Test Installation from TestPyPI

```bash
# Create a clean virtual environment
python -m venv test_env
source test_env/bin/activate  # On Windows: test_env\Scripts\activate

# Install from TestPyPI
pip install --index-url https://test.pypi.org/simple/ markdown-to-excel

# Test the installation
markdown-to-excel --help
python -c "from src import __version__; print(__version__)"
```

## Step 5: Publish to PyPI

Once testing on TestPyPI is successful:

```bash
twine upload dist/*
```

You will be prompted for:
- Username: `__token__`
- Password: Your PyPI API token (starts with `pypi-`)

## Step 6: Verify Publication

1. Visit https://pypi.org/project/markdown-to-excel/
2. Verify the package information is correct
3. Test installation:
   ```bash
   pip install markdown-to-excel
   markdown-to-excel --help
   ```

## Automated Publishing with GitHub Actions

The project includes a GitHub Actions workflow (`.github/workflows/release.yml`) that can automatically publish to PyPI when a tag is pushed.

### Setup

1. Add PyPI API token to GitHub Secrets:
   - Go to Repository Settings → Secrets and variables → Actions
   - Add a new secret named `PYPI_API_TOKEN`
   - Paste your PyPI API token

2. Create and push a tag:
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

3. The workflow will:
   - Build the package
   - Run tests
   - Publish to PyPI (if tag starts with `v`)

## Version Management

### Semantic Versioning

Follow [Semantic Versioning](https://semver.org/):
- **MAJOR**: Incompatible API changes
- **MINOR**: Backward-compatible functionality additions
- **PATCH**: Backward-compatible bug fixes

### Updating Version

1. Update version in `pyproject.toml`:
   ```toml
   version = "1.0.1"
   ```

2. Update version in `src/__init__.py`:
   ```python
   __version__ = "1.0.1"
   ```

3. Update `CHANGELOG.md` with new version section

4. Commit and tag:
   ```bash
   git add pyproject.toml src/__init__.py CHANGELOG.md
   git commit -m "Bump version to 1.0.1"
   git tag v1.0.1
   git push origin main --tags
   ```

## Troubleshooting

### Error: "File already exists"

The version already exists on PyPI. Update the version number and try again.

### Error: "Invalid distribution"

Check that all required files are included in `MANIFEST.in`.

### Error: "Authentication failed"

Verify your API token is correct and has the necessary permissions.

## Security Notes

- Never commit API tokens to the repository
- Use GitHub Secrets for CI/CD workflows
- Rotate tokens regularly
- Use TestPyPI for testing before publishing to production PyPI
