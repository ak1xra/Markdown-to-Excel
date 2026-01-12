"""Tests for Formatter."""
import pytest
import tempfile
from pathlib import Path
from src.agents.formatter import Formatter
from src.models.excel_schema import ExcelSchema, Sheet, Column, Row, DataType


def test_format_schema():
    """Test schema formatting."""
    formatter = Formatter()
    schema = ExcelSchema()
    sheet = Sheet(name="test")
    sheet.columns = [Column(name="a", type=DataType.STRING)]
    sheet.rows = [Row(values=["1"])]
    schema.sheets.append(sheet)

    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as f:
        output_path = f.name
        formatter.format(schema, output_path)
        assert Path(output_path).exists()
        Path(output_path).unlink()
