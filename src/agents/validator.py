"""Agent_Validator: Schema validator."""
from typing import List, Dict, Any
from src.models.excel_schema import ExcelSchema, Sheet
from src.models.markdown_ast import MarkdownAST


class Validator:
    """Schema validator agent."""

    def validate(self, schema: ExcelSchema, ast: MarkdownAST) -> List[str]:
        """Validate Excel schema against Markdown AST.

        Args:
            schema: Excel schema
            ast: Markdown AST

        Returns:
            List of validation errors
        """
        errors: List[str] = []

        errors.extend(self._validate_structure(schema))
        errors.extend(self._validate_data_integrity(schema))
        errors.extend(self._validate_semantic_consistency(schema, ast))

        return errors

    def _validate_structure(self, schema: ExcelSchema) -> List[str]:
        """Validate schema structure.

        Args:
            schema: Excel schema

        Returns:
            List of errors
        """
        errors: List[str] = []
        if not schema.sheets:
            errors.append("Schema has no sheets")
        for sheet in schema.sheets:
            if not sheet.columns:
                errors.append(f"Sheet '{sheet.name}' has no columns")
            for row in sheet.rows:
                if len(row.values) != len(sheet.columns):
                    errors.append(f"Row in sheet '{sheet.name}' has mismatched column count")
        return errors

    def _validate_data_integrity(self, schema: ExcelSchema) -> List[str]:
        """Validate data integrity.

        Args:
            schema: Excel schema

        Returns:
            List of errors
        """
        errors: List[str] = []
        for sheet in schema.sheets:
            if not sheet.rows:
                continue
            expected_cols = len(sheet.columns)
            for idx, row in enumerate(sheet.rows, start=1):
                if len(row.values) != expected_cols:
                    errors.append(f"Sheet '{sheet.name}' row {idx} has {len(row.values)} values, expected {expected_cols}")
        return errors

    def _validate_semantic_consistency(self, schema: ExcelSchema, ast: MarkdownAST) -> List[str]:
        """Validate semantic consistency.

        Args:
            schema: Excel schema
            ast: Markdown AST

        Returns:
            List of errors
        """
        errors: List[str] = []
        h1_count = sum(1 for child in ast.children if hasattr(child, "level") and child.level == 1)
        if len(schema.sheets) != h1_count and h1_count > 0:
            errors.append(f"Sheet count ({len(schema.sheets)}) does not match H1 count ({h1_count})")
        return errors
