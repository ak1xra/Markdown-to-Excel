"""Agent_Excel_Schema_Designer: Excel schema designer."""
from typing import List, Dict, Any, Optional
import re
import pandas as pd
from src.models.excel_schema import (
    ExcelSchema,
    Sheet,
    Column,
    Row,
    DataType,
)
from src.agents.table_normalizer import TableNormalizer
from src.models.markdown_ast import TableNode


class ExcelSchemaDesigner:
    """Excel schema designer agent."""

    def __init__(self) -> None:
        """Initialize designer."""
        self.table_normalizer = TableNormalizer()

    def design(self, semantic_units: List[Dict[str, Any]]) -> ExcelSchema:
        """Design Excel schema from semantic units.

        Args:
            semantic_units: Semantic units

        Returns:
            Excel schema
        """
        schema = ExcelSchema()

        for unit in semantic_units:
            sheet = self._create_sheet(unit)
            if sheet:
                schema.sheets.append(sheet)

        return schema

    def _create_sheet(self, unit: Dict[str, Any]) -> Optional[Sheet]:
        """Create sheet from semantic unit.

        Args:
            unit: Semantic unit

        Returns:
            Sheet or None
        """
        sheet_name = self._to_snake_case(unit["name"])
        sheet = Sheet(name=sheet_name)

        tables = [c for c in unit["content"] if isinstance(c, TableNode)]

        if tables:
            for table in tables:
                df = self.table_normalizer.normalize(table)
                if not df.empty:
                    columns = [
                        Column(name=self._to_snake_case(str(col)), type=self._infer_column_type(df[col]))
                        for col in df.columns
                    ]
                    sheet.columns = columns
                    for _, row in df.iterrows():
                        sheet.rows.append(Row(values=row.tolist()))
                    break

        return sheet if sheet.columns else None

    def _to_snake_case(self, text: str) -> str:
        """Convert text to snake_case.

        Args:
            text: Input text

        Returns:
            Snake case text
        """
        text = re.sub(r"[^\w\s-]", "", text.lower())
        text = re.sub(r"[\s_-]+", "_", text)
        text = text.strip("_")
        return text

    def _infer_column_type(self, series: Any) -> DataType:
        """Infer column data type.

        Args:
            series: Pandas series

        Returns:
            DataType
        """
        if pd.api.types.is_integer_dtype(series):
            return DataType.INTEGER
        elif pd.api.types.is_float_dtype(series):
            return DataType.FLOAT
        elif pd.api.types.is_datetime64_any_dtype(series):
            return DataType.DATETIME
        elif pd.api.types.is_bool_dtype(series):
            return DataType.BOOLEAN
        else:
            return DataType.STRING
