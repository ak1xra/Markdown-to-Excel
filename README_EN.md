# Markdown to Excel Converter

A tool to convert Markdown files to Excel format (.xlsx) while preserving 100% of semantic structure. Provides deterministic and reproducible conversion.

## 📋 About This Tool

This tool converts files written in Markdown format to Excel files (.xlsx) that can be opened and used in Excel.

### Features

- ✅ Converts Markdown tables to Excel sheets
- ✅ Splits multiple headings (H1) into separate sheets
- ✅ Automatically detects data types (numbers, text, dates, etc.)
- ✅ Preserves semantic structure

### Main Use Cases

- Convert data managed in Markdown to Excel for analysis
- Share data with team members as Excel files
- Automate conversion processes in automated systems

---

## 🚀 Quick Start (3 Steps)

### Step 1: Installation

First, make sure Python is installed on your system.

**How to check Python:**
- Windows: Open Command Prompt and type `python --version`
- Mac/Linux: Open Terminal and type `python3 --version`

If a version number is displayed, you're good to go. If not, please install Python from the [Python official website](https://www.python.org/downloads/).

**Install required libraries:**

Navigate to the project folder and run the following command:

```bash
cd Markdown-to-Excel
pip install -r requirements.txt
```

Or

```bash
pip3 install -r requirements.txt
```

### Step 2: Prepare Markdown File

Prepare a Markdown file (.md file) that you want to convert.

**Example: `sample.md`**
```markdown
# Sample Data

## Data Table

| Name | Age | City |
|------|-----|------|
| John Doe | 30 | Tokyo |
| Jane Smith | 25 | Osaka |
```

### Step 3: Run Conversion

Execute the command to convert:

```bash
python src/main.py sample.md -o output.xlsx
```

This will create an Excel file named `output.xlsx`.

---

## 📖 Detailed Usage

### Basic Usage

```bash
python src/main.py <input_file> -o <output_file>
```

**Examples:**
```bash
# Input file: input.md → Output file: output.xlsx
python src/main.py input.md -o output.xlsx

# If output file name is not specified (automatically uses input file name.xlsx)
python src/main.py input.md
```

### Options

#### `-o, --output`: Specify Output File Name

Specifies the path and name of the Excel file after conversion. If not specified, a file with the same name as the input file with `.xlsx` extension will be created.

```bash
python src/main.py input.md --output my_report.xlsx
```

#### `--style`: Specify Excel Style

Changes the appearance of the generated Excel file.

- `standard` (default): Standard style
- `spec`: Specification-compliant style
- `table_heavy`: Style with emphasized table headers

```bash
python src/main.py input.md --style table_heavy
```

#### `--locale`: Specify Locale

Affects date and number display formats.

- `ja-JP` (default): Japanese locale
- `en-US`: English (US) locale

```bash
python src/main.py input.md --locale en-US
```

---

## ❓ Frequently Asked Questions (FAQ)

**Q1: What happens if the Markdown file has no tables?**
A1: If there are no tables, no Excel sheets will be created. Other Markdown elements (lists, code blocks, etc.) are not currently supported.

**Q2: What happens if there are multiple H1 headings?**
A2: Each H1 heading will be converted as a new Excel sheet. Sheet names are automatically generated from the H1 heading text.

**Q3: I cannot open the converted Excel file.**
A3: The `openpyxl` library version may be outdated, or the file may be corrupted. Try updating to the latest version with `pip install --upgrade openpyxl`.

**Q4: Data types are not inferred correctly.**
A4: The current tool infers basic data types (numeric, date, string). For complex data types or specific formats, manual adjustment may be required.

---

## 🛠 Troubleshooting

### `ModuleNotFoundError` Occurs

The `pip install -r requirements.txt` command may not have been executed correctly.
- Check if you are using a virtual environment.
- Try using `pip3` instead of `pip`.
- Try `python -m pip install -r requirements.txt`.

### Permission Error Occurs

You may not have write permissions for the file.
- Check the permissions of the output folder.
- Try outputting to a different folder.

### Other Issues

If the above solutions don't work, please report the issue on the GitHub Issues page. Including the following information will help resolve the issue faster:
- Content of the Markdown file you are using
- Full error message
- Python version you are using
- Operating system type (Windows, macOS, Linux, etc.)

---

## 👨‍💻 For Developers

### Architecture

This tool adopts a pipeline architecture consisting of the following 6 agents:

1. **Agent_MD_Parser**: Converts Markdown to Abstract Syntax Tree (AST)
2. **Agent_Semantic_Resolver**: Extracts semantic units (sheets, sections) from AST
3. **Agent_Table_Normalizer**: Normalizes table data and infers data types
4. **Agent_Excel_Schema_Designer**: Designs Excel schema (sheet names, column definitions)
5. **Agent_Formatter**: Generates Excel files using `openpyxl`
6. **Agent_Validator**: Validates the integrity of the generated Excel schema

### Running Tests

```bash
pytest tests/
```

### Contributing

Bug reports and pull requests for improvements are welcome. For details, please refer to `CONTRIBUTING.md` (currently being created).

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 📦 Installation from PyPI

This package can also be installed from PyPI (coming soon):

```bash
pip install markdown-to-excel
```

After installation, you can use it with:

```bash
markdown-to-excel input.md -o output.xlsx
```

For details, see [`docs/PYPI_PUBLISH_GUIDE.md`](docs/PYPI_PUBLISH_GUIDE.md).

---

**Language:** [日本語 (Japanese)](README.md) | [English](README_EN.md)
