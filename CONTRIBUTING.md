# Developer Guide

This guide is for developers who want to contribute to PassioGo or build the package locally.

## Development Setup

1. Clone the repository:
```bash
git clone https://github.com/athuler/PassioGo.git
cd PassioGo
```

2. Install the package in editable mode:
```bash
pip install -e .
```

3. Install development dependencies:
```bash
pip install build twine pytest
```

## Building the Package

The project uses modern Python packaging standards with both `setup.py` and `pyproject.toml`.

### Build from Source

To build the package locally:

```bash
python -m build
```

This will create both a source distribution (`.tar.gz`) and a wheel distribution (`.whl`) in the `dist/` directory.

### Install Locally

To install the built package locally:

```bash
# Note: Package name is normalized to lowercase in wheel filename
pip install dist/passiogo-0.2.2-py3-none-any.whl
```

## Testing

Run tests using pytest:

```bash
pytest tests/
```

## Publishing to PyPI

**Note:** Only maintainers with appropriate credentials should publish to PyPI.

### Publishing to Test PyPI

```bash
python -m twine upload --repository testpypi dist/*
```

### Publishing to PyPI

```bash
python -m twine upload dist/*
```

## Package Structure

```
PassioGo/
├── passiogo/           # Main package code
│   └── __init__.py     # Core functionality
├── tests/              # Test files
│   └── test_main.py    # Main test suite
├── docs/               # Documentation
├── setup.py            # Package setup (legacy)
├── pyproject.toml      # Modern package configuration
├── MANIFEST.in         # Include/exclude files for distribution
├── requirements.txt    # Package dependencies
└── README.md           # User documentation
```

## Project Configuration Files

- **`setup.py`**: Legacy setup file, still supported for backward compatibility
- **`pyproject.toml`**: Modern package configuration following PEP 517/518
- **`MANIFEST.in`**: Specifies which files to include in the source distribution
- **`requirements.txt`**: Lists package dependencies

## Release Checklist

1. Update version number in:
   - `setup.py`
   - `pyproject.toml`
   
2. Update `CHANGELOG.md` with release notes

3. Build the package:
   ```bash
   python -m build
   ```

4. Test the package installation:
   ```bash
   # Note: Package name is normalized to lowercase in wheel filename
   pip install dist/passiogo-<version>-py3-none-any.whl
   ```

5. Publish to PyPI:
   ```bash
   python -m twine upload dist/*
   ```

6. Create a git tag:
   ```bash
   git tag -a vX.Y.Z -m "Release version X.Y.Z"
   git push origin vX.Y.Z
   ```
