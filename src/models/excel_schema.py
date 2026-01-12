"""Excel Schema data models."""
from enum import Enum
from typing import List, Optional, Any, Dict
from dataclasses import dataclass, field


class DataType(str, Enum):
    """Excel data types."""
    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    DATE = "date"
    DATETIME = "datetime"
    BOOLEAN = "boolean"


@dataclass
class Column:
    """Excel column definition."""
    name: str
    type: DataType
    description: Optional[str] = None


@dataclass
class Row:
    """Excel row data."""
    values: List[Any] = field(default_factory=list)


@dataclass
class Sheet:
    """Excel sheet definition."""
    name: str
    columns: List[Column] = field(default_factory=list)
    rows: List[Row] = field(default_factory=list)


@dataclass
class ExcelSchema:
    """Excel schema root."""
    sheets: List[Sheet] = field(default_factory=list)
