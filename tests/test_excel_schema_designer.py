"""Tests for Excel Schema Designer."""
import pytest
from src.agents.excel_schema_designer import ExcelSchemaDesigner
from src.models.markdown_ast import TableNode


def test_design_schema():
    """Test schema design."""
    designer = ExcelSchemaDesigner()
    units = [{
        "name": "Test Sheet",
        "sections": [],
        "content": [TableNode(headers=["A", "B"], rows=[["1", "2"]])],
    }]
    schema = designer.design(units)
    assert len(schema.sheets) > 0
    assert schema.sheets[0].name == "test_sheet"
