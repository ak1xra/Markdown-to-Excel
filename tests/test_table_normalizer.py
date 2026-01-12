"""Tests for Table Normalizer."""
import pytest
from src.agents.table_normalizer import TableNormalizer
from src.models.markdown_ast import TableNode


def test_normalize_table():
    """Test table normalization."""
    normalizer = TableNormalizer()
    table = TableNode(headers=["A", "B"], rows=[["1", "2"]])
    df = normalizer.normalize(table)
    assert not df.empty
    assert len(df.columns) == 2
