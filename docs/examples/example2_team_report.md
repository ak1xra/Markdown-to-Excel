# Example 2: Team Report Use Case

This example demonstrates how to convert team reports from Markdown to Excel for sharing with stakeholders.

## Use Case

Convert project progress reports, status updates, or meeting minutes stored in Markdown format to Excel format for easy sharing and review by team members and management.

## Sample Markdown Input

See: `fixtures/example_team_report.md`

## Conversion Command

```bash
python src/main.py fixtures/example_team_report.md -o output/team_report.xlsx --style table_heavy
```

## Expected Output

- Excel file with multiple sheets for different report sections
- Emphasized table headers for better readability
- Professional formatting suitable for presentations
