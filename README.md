# scrapy_kemendikbud

Utilities for working with Kemendikbud book data in JSON form. The project can download PDF files from the JSON records, filter titles by subject, and export JSON data to Excel.

## Libraries Used

- `requests` - used by `download_book.py` to download PDF files
- `pandas` - used by `filter_json_to_excel.py` to build the Excel table
- `openpyxl` - used by `filter_json_to_excel.py` to format and merge Excel cells

## Project Files

- `download_book.py` - downloads PDF attachments from `buku_kemendikbud.json`
- `filter_json_to_excel.py` - exports JSON records to a merged Excel workbook
- `parsing.py` - filters and prints book titles by subject
- `buku_kemendikbud.json` - input data file

## Requirements

- Python 3.10 or newer
- Internet connection for downloading PDF files

## Setup

1. Create and activate a virtual environment:

	```bash
	python -m venv .venv
	source .venv/bin/activate
	```

2. Install the required packages:

	```bash
	pip install requests pandas openpyxl
	```

## How to Run

### 1. Download PDF books

Run the downloader to read `buku_kemendikbud.json` and save PDFs into folders based on `subject` and `book_type`:

```bash
python download_book.py
```

Output files will be saved into folders like `SUBJECT/BOOK TYPE/filename.pdf`.

### 2. Filter book titles by subject

Edit the `subject_filters` list in `parsing.py`, then run:

```bash
python parsing.py
```

The script prints matching book titles to the terminal.

### 3. Export JSON to Excel

Use the Excel exporter with an input file and optional output name:

```bash
python filter_json_to_excel.py --input buku_kemendikbud.json --output merged_subject_books.xlsx
```

If `--output` is omitted, the script writes to `merged_subject_books.xlsx` by default.

## Notes

- The downloader skips files that already exist.
- The Excel script expects the JSON root object to contain a `results` array.
- The `.venv/` folder is ignored by Git.
