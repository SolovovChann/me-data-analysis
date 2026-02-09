# Macroeconomic data analysis

A command-line application designed to process economic data and generate summary reports

## Requirements

- `Python 3.10` or higher
- `tabulate 0.9.0`

## Installation

Ensure you have Python 3.9+ installed, then run:

```bash
pip install -U pip
pip install -r requirements.txt
```

## Usage

Generate an average GDP report from sample datasets:

```bash
python main.py --files .\files\economic1.csv .\files\economic2.csv --report average-gdp
```

## Testing

Run all tests:

```bash
python -m pytest
```
