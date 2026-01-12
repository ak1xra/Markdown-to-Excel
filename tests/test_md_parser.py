"""Tests for MD Parser."""
import pytest
from src.agents.md_parser import MDParser
from src.models.markdown_ast import HeadingNode, TableNode


def test_parse_heading():
    """Test heading parsing."""
    parser = MDParser()
    md = "# Title\n\n## Section"
    ast = parser.parse(md)
    assert len(ast.children) > 0
    assert isinstance(ast.children[0], HeadingNode)
    assert ast.children[0].level == 1
    assert ast.children[0].text == "Title"


def test_parse_table():
    """Test table parsing."""
    parser = MDParser()
    md = "| A | B |\n|---|---|\n| 1 | 2 |"
    ast = parser.parse(md)
    tables = [c for c in ast.children if isinstance(c, TableNode)]
    assert len(tables) > 0


def test_parse_list():
    """Test list parsing."""
    parser = MDParser()
    md = "- Item 1\n- Item 2"
    ast = parser.parse(md)
    assert len(ast.children) > 0
