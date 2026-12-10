# Receipt Scanning Checklist

A 30-second routine to get clean OCR every time you scan a receipt. Follow these steps before, during, and after each scan.

## Before You Scan

- [ ] **Lighting check**: Position the receipt under even, bright light. Natural daylight or a desk lamp works best. Avoid dim rooms — poor lighting is the #1 cause of OCR failures.
- [ ] **Background clear**: Remove the receipt from the shoebox and place it on a plain, contrasting surface. A dark table with light receipt, or a light table with dark receipt, provides the best contrast. Remove crumpled edges or stray paper bits.
- [ ] **Phone charged**: Ensure your phone or camera has sufficient battery. A low-light situation with a dying battery will produce grainy images that OCR can't read.

## During the Scan

- [ ] **Angle perpendicular**: Hold your camera directly above the receipt so the lens is at a 90-degree angle. Any tilt (keystone effect) will distort the text and confuse OCR.
- [ ] **Frame tightly**: Use your camera's viewfinder to crop exactly to the receipt edges. Eliminate all background — no table surface, no hand, no stray items. The frame should be just barely larger than the receipt itself.
- [ ] **Focus manually**: Tap the screen on the exact area of the receipt where the text is. Don't rely on auto-focus; mobile cameras often focus on the center or the closest object, which may not be the receipt text.
- [ ] **Resolve at highest resolution**: Use the camera's highest resolution setting. More pixels per character = better OCR accuracy. Avoid "quick" or "low-quality" modes.
- [ ] **Color mode**: If your camera app has a "Document" or "Scan" mode, use it. These modes often apply optimization (enhanced contrast, deskewing) that helps OCR. Otherwise, color mode is fine as long as the lighting is good.

## After the Scan

- [ ] **Immediate review**: Before putting the phone down, glance at the auto-preview. Can you read the vendor name, date, and amount? If the text looks garbled or stretched, retake the scan immediately while your eyes are already adjusted to the receipt.
- [ ] **Check key fields**: Verify that the following are legible in the preview:
  - Vendor/merchant name
  - Date of transaction
  - Total amount (and subtax, if visible)
  - Any invoice or reference numbers
- [ ] **File naming**: Rename the file immediately using the convention: `YYYY-MM-DD_vendor-description.pdf`. Do not leave files as "IMG_0012.jpg". Good: `2026-02-10_office-supplies.pdf`.
- [ ] **Store in designated folder**: Move the file to your receipts folder (e.g., `~/receipts/2026/`). Do not leave it in the default "Downloads" folder where it will be lost among other files.

## Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| OCR text is jumbled or missing words | Receipt was tilted or not perpendicular | Rescan keeping camera perfectly vertical |
| Vendor name is cut off | Frame was too tight; text near the edge | Rescan with slightly wider frame; trim later in editor |
| Date appears as "06/1/2026" instead of "06/01/2026" | Low resolution; small text | Use highest resolution; zoom in crop later |
| Whole receipt is too dark | Insufficient lighting or flash glare | Use even, diffuse light; avoid direct flash on glossy receipts |
| Scan is sideways (90 or 180 degrees rotated) | Auto-rotate failed | Manually rotate in your phone's editing tool before saving |

## Weekly Habit

- **Set a recurring alarm** every Wednesday at 2 PM: "Scan receipts from the week."
- Keep this checklist taped to your monitor or inside your shoebox lid.
- The 30 seconds you spend following this checklist save you 30 minutes of frustration during tax season.

Print this page and keep it above your scanning station. After a few weeks, the steps will become second nature.