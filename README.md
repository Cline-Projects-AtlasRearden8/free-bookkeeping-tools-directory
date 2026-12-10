# Free Bookkeeping Tools Directory

Curated no-cost bookkeeping tools for micro-business owners who use spreadsheets and shoeboxes. All tools are free, local-first where possible, and require no subscriptions or trials.

## Directory Structure

- `docs/spreadsheet-templates/` — Free spreadsheet templates organized by task
- `docs/mileage-trackers/` — Mileage tracking tools and templates
- `docs/receipt-scanners/` — Receipt scanning and OCR tools
- `docs/tax-calendars/` — Quarterly tax deadline calendars
- `static/` — Static HTML site

## Usage

Copy-paste these commands to get started:

```bash
# Browse the directory
ls -la docs/

# Read a specific tool guide
cat docs/spreadsheet-templates/simple-bookkeeping-template.md

# Run the static site locally
cd static && python3 -m http.server 8000
```

Visit `http://localhost:8000` to view the HTML site with categorized tool listings.

## Spreadsheet Templates

Simple income/expense tracker with category tags, pre-filled categories, and recommended weekly/monthly/quarterly workflow. Available in CSV format; users can export to ODS or XLSX from their spreadsheet app. Designed for shoebox users migrating to structured tracking.

- [Simple Bookkeeping Template](docs/spreadsheet-templates/simple-bookkeeping-template.md) — Weekly income/expense tracker with category tags
- [CSV Template](docs/spreadsheet-templates/simple-bookkeeping-template.csv) — Pre-populated example entries

## Mileage Trackers

IRS-compliant mileage tracking that works entirely offline. No subscriptions, no phone GPS, no cloud accounts. Records date, start/end odometer, business purpose, and business miles at the 2026 standard rate of 67¢/mi.

- [Simple Mileage Tracker](docs/mileage-trackers/simple-mileage-tracker.md) — IRS-compliant daily log
- [CSV Template](docs/mileage-trackers/mileage-template.csv) — Example entries

## Receipt Scanners

No-cost, local-first receipt scanning and OCR tools that work offline. All listed tools scan receipts and export to CSV/JSON for use with the spreadsheet templates above.

- [Free Receipt Scanning & OCR Tools](docs/receipt-scanners/free-receipt-scanner-tools.md) — Local-first options that work offline
- [Scanning Checklist](docs/receipt-scanners/scanning-checklist.md) — 30-second routine for clean OCR

## Quarterly Tax Calendars

Key federal tax deadlines for sole proprietors and single-member LLCs. Covers quarterly estimated tax deadlines, annual filing requirements, and record-keeping reminders. Includes a tax estimation worksheet (CSV) to plan quarterly payments based on net income.

- [Quarterly Tax Calendar](docs/tax-calendars/quarterly-tax-calendar.md) — Key deadlines for estimated taxes
- [Tax Estimation Worksheet](docs/tax-calendars/tax-estimation-worksheet.csv) — Spreadsheet to plan quarterly payments

## License

This project is licensed under the MIT License.

Copyright (c) 2026 Asdale Dynamics, LLC