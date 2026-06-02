# PDF Downloader from Excel

This script reads loan numbers and PDF URLs from an Excel file and downloads the PDFs to a local folder.

## Features

* Reads data from Excel (`.xlsx`)
* Downloads PDFs from URLs
* Saves files using the loan number as the filename
* Supports downloading a specific row range
* Automatically creates the output directory if it does not exist
* Handles download errors gracefully

## Project Structure

```text
project/
│
├── download_pdfs.py
├── requirements.txt
├── loans.xlsx
├── downloads/
└── README.md
```

## Installation

### 1. Clone or Download the Project

```bash
git clone https://github.com/Surendhar-23/PDF-downloader-from-excel.git
cd project
```

### 2. Create Virtual Environment (Recommended)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Excel Format

Example:

| LoanNo   | URL                           |
| -------- | ----------------------------- |
| LN100001 | https://example.com/file1.pdf |
| LN100002 | https://example.com/file2.pdf |

### Required Columns

| Column | Description                                 |
| ------ | ------------------------------------------- |
| LoanNo | Unique loan number used as the PDF filename |
| URL    | Direct PDF download URL                     |

## Configuration

Update the constants at the top of the script:

```python
EXCEL_FILE = "loans.xlsx"
LOAN_NO_COLUMN = "LoanNo"
URL_COLUMN = "URL"
START_ROW = 1
END_ROW = 100
OUTPUT_DIR = "downloads"
```

### Parameters

| Parameter      | Description                     |
| -------------- | ------------------------------- |
| EXCEL_FILE     | Excel file path                 |
| LOAN_NO_COLUMN | Column containing loan numbers  |
| URL_COLUMN     | Column containing PDF URLs      |
| START_ROW      | Starting row number (1-based)   |
| END_ROW        | Ending row number (inclusive)   |
| OUTPUT_DIR     | Folder where PDFs will be saved |

## Running the Script

```bash
python download_pdfs.py
```

## Output

Downloaded files will be stored in:

```text
downloads/
├── LN100001.pdf
├── LN100002.pdf
├── LN100003.pdf
└── ...
```

## Sample Console Output

```text
Downloading LN100001...
Saved: downloads/LN100001.pdf

Downloading LN100002...
Saved: downloads/LN100002.pdf
```

## Error Handling

If a row contains invalid data or the download fails:

```text
Failed row 5: 404 Client Error
```

The script will continue processing the remaining rows.

## Notes

* URLs should point directly to PDF files.
* Loan numbers are sanitized to remove invalid filename characters.
* Existing files with the same name will be overwritten.
* Ensure the Excel file contains the configured column names.
