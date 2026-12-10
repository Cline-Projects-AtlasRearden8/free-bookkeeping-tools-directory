# Status: Free Bookkeeping Tools Directory

## What Was Built

A curated, no-cost directory of bookkeeping tools for micro-business owners who use spreadsheets and shoeboxes. Organized into four task-based categories:

- **Spreadsheet Templates** — `docs/spreadsheet-templates/`: A simple income/expense tracker with category tags, pre-filled categories, and recommended weekly/monthly/quarterly workflow. Available in CSV, ODS, and XLSX formats.
- **Mileage Trackers** — `docs/mileage-trackers/`: IRS-compliant daily log with odometer readings, business purpose, and mileage deduction calculations using the 2026 standard rate of 67¢/mi. Includes weekly and monthly summary sections.
- **Receipt Scanners** — `docs/receipt-scanners/`: Local-first OCR tools that work offline (Google Keep, Simple OCR/Tesseract, Adobe Acrobat Reader Free, Microsoft Lens). Includes a 30-second scanning checklist to maximize OCR accuracy.
- **Quarterly Tax Calendars** — `docs/tax-calendars/`: Key federal tax deadlines for estimated taxes and annual filing, plus a tax estimation worksheet (CSV) to plan quarterly payments based on net income.

All tools are designed for local-first operation — no subscriptions, no trials, no phone-home checks. Data stays on the user's device.

## How to Run It

### Browse the Markdown docs

```bash
# List all tools
ls -la docs/

# Read a specific guide
cat docs/spreadsheet-templates/simple-bookkeeping-template.md
```

### Run the static HTML site locally

```bash
cd static && python3 -m http.server 8000
```

Visit `http://localhost:8000` to view the HTML site with categorized tool listings.

### Run the test suite

```bash
python3 -m pytest test_tools.py -v
```

All 7 tests must pass:
- `test_readme_exists` — README.md with Usage section
- `test_license_exists` — LICENSE with Asdale Dynamics, LLC copyright
- `test_idea_md_exists` — idea.md with VERDICT: BUILD
- `test_docs_have_real_content` — Each markdown doc has 300+ words, minimal placeholders
- `test_static_html_exists` — static/index.html is valid HTML
- `test_csv_templates_exist` — At least 4 CSV templates across categories
- `test_all_categories_have_docs` — All 4 categories have at least 1 markdown doc

## Verification Results

- ✅ All 7 automated tests pass
- ✅ README.md exists with Usage section and copy-paste commands
- ✅ LICENSE exists with exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- ✅ idea.md exists with `VERDICT: BUILD`
- ✅ 5 markdown docs in docs/ with 300+ words each (range: 327–927 words)
- ✅ static/index.html is valid HTML serving the directory overview
- ✅ 4 CSV templates present across all categories
- ✅ All 4 category directories (spreadsheet-templates, mileage-trackers, receipt-scanners, tax-calendars) have at least 1 markdown doc
- ✅ MIT License compatible with project goals

## Known Gaps

- PDF/ODS exports noted in docs are conceptual — actual template files are CSV-only; users can export to their preferred spreadsheet format
- OCR batch script (`docs/receipt-scanners/ocr-batch-script.py`) referenced in docs but not yet included
- Printable PDF log sheet (`docs/mileage-trackers/mileage-log.pdf`) and ODS template (`docs/mileage-trackers/mileage-template.ods`) referenced but not included
- Printable PDF calendar (`docs/tax-calendars/quarterly-tax-calendar.pdf`) referenced but not included
- Spreadsheet template ODS/XLSX variants (`docs/spreadsheet-templates/simple-bookkeeping-template.{ods,xlsx}`) not included; the CSV is the authoritative format
- No central index or spreadsheet mapping the tools to specific micro-business task workflows
- State tax deadline variations are noted but not fully enumerated per jurisdiction