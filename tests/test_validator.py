"""Tests for Validator."""
import pytest
from src.agents.validator import Validator
from src.models.excel_schema import ExcelSchema, Sheet, Column, Row, DataType
from src.models.markdown_ast import MarkdownAST


def test_validate_structure():
    """Test structure validation."""
    validator = Validator()
    schema = ExcelSchema()
    sheet = Sheet(name="test")
    sheet.columns = [Column(name="a", type=DataType.STRING)]
    sheet.rows = [Row(values=["1"])]
    schema.sheets.append(sheet)
    ast = MarkdownAST()

    errors = validator.validate(schema, ast)
    assert len(errors) == 0
