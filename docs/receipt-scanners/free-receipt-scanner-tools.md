# Free Receipt Scanning & OCR Tools

No-cost, local-first receipt scanning and OCR tools for micro-business owners. All tools listed work offline and export to CSV/JSON for use with the spreadsheet templates above.

## 1. Google Keep (Offline Mode)

- **Cost**: Free with Google account
- **Platform**: Android, iOS, Web
- **Offline capability**: Yes — scans saved locally sync when connection restored
- **OCR**: Powered by Google's engine, works on-device for recent scans
- **Export**: Notes can be copied as text; export via Keep's file sharing
- **Best for**: Quick snap-and-save, minimal organization needs
- **Limitations**: Not built for bookkeeping; limited search/export features

## 2. Simple OCR (Desktop)

- **Cost**: Free, open-source
- **Platform**: Windows, macOS, Linux (via Python)
- **Offline capability**: Yes — all processing on local machine
- **OCR**: Tesseract engine, configurable language packs
- **Export**: TXT, CSV, JSON output
- **Best for**: Tech-savvy users who want full control over OCR quality
- **Limitations**: Requires some command-line comfort; batch processing needs config

## 3. Adobe Acrobat Reader (Free)

- **Cost**: Free
- **Platform**: Windows, macOS, iOS, Android
- **Offline capability**: Yes — OCR runs on device for saved PDFs
- **OCR**: Select "Enhance Scans" → "Recognize Text" 
- **Export**: Searchable PDF, TXT, Image export
- **Best for**: Users already in the Adobe ecosystem
- **Limitations**: Free version has OCR page limits; some features require subscription

## 4. Microsoft Lens

- **Cost**: Free
- **Platform**: Android, iOS
- **Offline capability**: Yes — scans stored locally on device
- **OCR**: Powered by Azure but works offline on device
- **Export**: Word, PDF, PowerPoint, Excel, OneNote
- **Best for**: Quick mobile scanning with Microsoft account
- **Limitations**: Requires Microsoft account for full features; cloud-reliant for some exports

## Workflow: From Receipt to Spreadsheet

1. **Scan**: Use Microsoft Lens or Google Keep to photograph receipt.
2. **Export**: Save as PDF or copy OCR text.
3. **Entry**: Transfer date, description, amount, category to your spreadsheet template.
4. **Store**: Keep the digital file named by date + vendor (e.g., `2026-02-10_office-supplies.pdf`).

## Tips

- Crop photos tightly — avoid background clutter for better OCR.
- Ensure good lighting; glare is the #1 OCR killer.
- Reconcile weekly so OCR text is still fresh in your memory.

## Download

- OCR batch script (Python + Tesseract): `docs/receipt-scanners/ocr-batch-script.py`
- Scanning checklist: `docs/receipt-scanners/scanning-checklist.md`