# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- GitHub Actions CI/CD workflows for automated testing and releases
- PyPI package preparation (scripts, MANIFEST.in, LICENSE)
- English README (README_EN.md)
- Usage examples and sample Markdown files
- Demo guide (demo.md)

## [1.0.0] - 2025-01-12

### Added
- Initial release of Markdown to Excel Converter
- Core conversion functionality with 6-agent pipeline architecture
- Support for Markdown tables to Excel sheets conversion
- Automatic data type inference (string, integer, float, boolean, date)
- Multiple H1 headings split into separate Excel sheets
- Excel formatting with table styles and header row freezing
- CLI interface with style and locale options
- Comprehensive documentation (README, requirements.md)
- Unit and integration test framework

### Features
- **Agent_MD_Parser**: Converts Markdown to Abstract Syntax Tree (AST)
- **Agent_Semantic_Resolver**: Extracts semantic units (sheets, sections) from AST
- **Agent_Table_Normalizer**: Normalizes table data and infers data types
- **Agent_Excel_Schema_Designer**: Designs Excel schema (sheet names, column definitions)
- **Agent_Formatter**: Generates Excel files using `openpyxl`
- **Agent_Validator**: Validates the integrity of the generated Excel schema

### Technical Details
- Python 3.8+ support
- Dependencies: markdown-it-py, pandas, openpyxl, lxml, pydantic
- Test coverage with pytest
- Code quality tools: black, ruff, mypy

## [0.1.0] - 2025-01-01

### Added
- Initial project setup
- Basic project structure
- Specification document (markdown_to_excel_spec.md)

---

## Version History

- **1.0.0**: First stable release with full conversion functionality
- **0.1.0**: Initial project setup and specification

## Release Notes Format

Each version section includes:
- **Added**: New features
- **Changed**: Changes in existing functionality
- **Deprecated**: Soon-to-be removed features
- **Removed**: Removed features
- **Fixed**: Bug fixes
- **Security**: Security vulnerability fixes

---

For detailed information about each release, please refer to the [GitHub Releases](https://github.com/ak1xra/Markdown-to-Excel/releases) page.
