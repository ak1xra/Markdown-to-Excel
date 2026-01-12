"""Agent_Formatter: Excel formatter."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter
from src.models.excel_schema import ExcelSchema, Sheet, Column, Row


class Formatter:
    """Excel formatter agent."""

    def format(self, schema: ExcelSchema, output_path: str) -> None:
        """Format Excel schema to Excel file.

        Args:
            schema: Excel schema
            output_path: Output file path
        """
        wb = Workbook()
        wb.remove(wb.active)

        for sheet_schema in schema.sheets:
            ws = wb.create_sheet(title=sheet_schema.name)

            if sheet_schema.columns:
                header_row = [col.name for col in sheet_schema.columns]
                ws.append(header_row)

                for cell in ws[1]:
                    cell.font = Font(bold=True)
                    cell.alignment = Alignment(horizontal="center", vertical="center")

                ws.freeze_panes = "A2"

                for row_schema in sheet_schema.rows:
                    ws.append(row_schema.values)

                for col_idx, col in enumerate(sheet_schema.columns, start=1):
                    col_letter = get_column_letter(col_idx)
                    ws.column_dimensions[col_letter].width = 15

        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        wb.save(output_path)
