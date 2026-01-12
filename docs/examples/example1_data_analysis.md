# Example 1: Data Analysis Use Case

This example demonstrates how to convert Markdown data tables to Excel for data analysis.

## Use Case

Convert survey results or research data stored in Markdown format to Excel for statistical analysis, chart creation, and report generation.

## Sample Markdown Input

See: `fixtures/example_data_analysis.md`

## Conversion Command

```bash
python src/main.py fixtures/example_data_analysis.md -o output/data_analysis.xlsx --style standard
```

## Expected Output

- Excel file with survey results organized in sheets
- Data types automatically detected (numbers, dates, text)
- Ready for pivot tables and charts in Excel
