# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

PDF invoice data extractor. Reads PDF invoices via OCR (Tesseract), extracts financial fields (invoice #, date, client, fee, tax, total) using regex, and outputs an Excel spreadsheet.

## Development Commands

```bash
uv sync              # Install dependencies
uv run main.py       # Run the extractor
```

## Dependencies

- **pytesseract** + **pdf2image**: OCR pipeline (requires system-level Tesseract and poppler installed)
- **pandas** + **openpyxl**: Data processing and Excel output

## Architecture

Single-file script (`main.py`). Config at the top (PDF folder path, Tesseract binary path, regex patterns), `process_pdf()` handles one file, main loop processes all PDFs in the folder and writes to Excel.

## Platform Notes

The hardcoded paths in `main.py` are Windows-style (`C:\...`). Users must update `pdf_folder` and `pytesseract.pytesseract.tesseract_cmd` for their system. On macOS, Tesseract is typically at `/opt/homebrew/bin/tesseract` (Homebrew) and poppler must be installed (`brew install poppler tesseract`).
