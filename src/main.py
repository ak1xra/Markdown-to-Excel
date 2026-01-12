"""Main entry point for Markdown to Excel converter."""
import argparse
from pathlib import Path
from src.agents.md_parser import MDParser
from src.agents.semantic_resolver import SemanticResolver
from src.agents.table_normalizer import TableNormalizer
from src.agents.excel_schema_designer import ExcelSchemaDesigner
from src.agents.formatter import Formatter
from src.agents.validator import Validator


def main() -> None:
    """Main function."""
    parser = argparse.ArgumentParser(description="Convert Markdown to Excel")
    parser.add_argument("input", type=str, help="Input Markdown file path")
    parser.add_argument("-o", "--output", type=str, help="Output Excel file path")
    parser.add_argument("--style", type=str, default="standard", choices=["standard", "spec", "table_heavy"],
                        help="Excel style (default: standard)")
    parser.add_argument("--locale", type=str, default="ja-JP", choices=["ja-JP", "en-US"],
                        help="Locale (default: ja-JP)")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        return

    with open(input_path, "r", encoding="utf-8") as f:
        markdown_source = f.read()

    output_path = args.output or input_path.with_suffix(".xlsx")

    md_parser = MDParser()
    semantic_resolver = SemanticResolver()
    table_normalizer = TableNormalizer()
    excel_schema_designer = ExcelSchemaDesigner()
    formatter = Formatter()
    validator = Validator()

    ast = md_parser.parse(markdown_source)
    semantic_units = semantic_resolver.resolve(ast)
    schema = excel_schema_designer.design(semantic_units)
    errors = validator.validate(schema, ast)

    if errors:
        for error in errors:
            print(f"Validation error: {error}")
        return

    formatter.format(schema, str(output_path))
    print(f"Converted: {input_path} -> {output_path}")


if __name__ == "__main__":
    main()
