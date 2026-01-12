# Example 3: CI/CD Automation Use Case

This example demonstrates how to integrate Markdown to Excel conversion into CI/CD pipelines for automated report generation.

## Use Case

Automatically convert build reports, test results, or deployment logs from Markdown to Excel format in CI/CD pipelines, then attach them to release notes or send them via email.

## Sample Markdown Input

See: `fixtures/example_ci_automation.md`

## Conversion Command

```bash
python src/main.py fixtures/example_ci_automation.md -o output/ci_report.xlsx --style spec --locale en-US
```

## Integration Example

### GitHub Actions

```yaml
- name: Convert Markdown to Excel
  run: |
    python src/main.py reports/build_report.md -o artifacts/build_report.xlsx
    
- name: Upload Excel Report
  uses: actions/upload-artifact@v3
  with:
    name: build-report
    path: artifacts/build_report.xlsx
```

## Expected Output

- Excel file with build/test results organized in sheets
- Specification-compliant formatting
- Ready for automated distribution
