"""Tests for Semantic Resolver."""
import pytest
from src.agents.semantic_resolver import SemanticResolver
from src.agents.md_parser import MDParser
from src.models.markdown_ast import MarkdownAST


def test_resolve_h1_sheets():
    """Test H1 sheet resolution."""
    resolver = SemanticResolver()
    parser = MDParser()
    md = "# Sheet1\n\n## Section\n\n# Sheet2"
    ast = parser.parse(md)
    units = resolver.resolve(ast)
    assert len(units) >= 1
