"""Integration tests."""
import pytest
import tempfile
from pathlib import Path
from src.main import main
from src.agents.md_parser import MDParser
from src.agents.semantic_resolver import SemanticResolver
from src.agents.excel_schema_designer import ExcelSchemaDesigner
from src.agents.formatter import Formatter
from src.agents.validator import Validator


def test_full_pipeline():
    """Test full conversion pipeline."""
    md = "# Sheet1\n\n| A | B |\n|---|---|\n| 1 | 2 |"

    parser = MDParser()
    resolver = SemanticResolver()
    designer = ExcelSchemaDesigner()
    formatter = Formatter()
    validator = Validator()

    ast = parser.parse(md)
    units = resolver.resolve(ast)
    schema = designer.design(units)
    errors = validator.validate(schema, ast)

    assert len(errors) == 0

    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as f:
        output_path = f.name
        formatter.format(schema, output_path)
        assert Path(output_path).exists()
        Path(output_path).unlink()
