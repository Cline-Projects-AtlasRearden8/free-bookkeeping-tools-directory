# Simple Mileage Tracker

IRS-compliant mileage tracking for micro-business owners. Works entirely offline with a pen-and-paper-inspired spreadsheet. Designed for freelancers, gig workers, and micro-business owners who need to track business miles without expensive software or cloud accounts.

## Why This Tracker Exists

Most mileage tracking apps require constant internet, phone GPS forever-running, and monthly subscriptions of $5-$15/month. For a micro-business owner earning $50K/year, that's $60-$180/year — money better saved or put toward actual business needs. This tracker gives you IR-qualified records without any monthly fee, phone-home checks, or data sent to the cloud.

## How the IRS Requires Mileage to Be Recorded

The IRS does not require GPS data or phone apps. The legal requirements are much simpler:

1. **Date** of each business trip
2. **Starting and ending odometer readings** (or total miles driven for the trip)
3. **Business purpose** — where you went and why
4. **Miles driven for business** — the actual number of business miles

That's it. No timestamp, no GPS coordinate, no phone model information is legally required. This tracker meets those requirements exactly.

## Daily Log Layout

Print this sheet or open it in your spreadsheet app. Fill in one row per business trip.

| Date (YYYY-MM-DD) | Start Odometer | End Odometer | Business Miles | Purpose / Location | Notes |
|-------------------|----------------|--------------|----------------|--------------------|-------|
| Example: 2026-01-15 | Example: 12456 | Example: 12600 | Example: 144 | Example: Client meeting - downtown office | Example: Bought coffee for meeting |

### How to Calculate Business Miles

**Method 1 (Most Common)**: End odometer minus start odometer, minus any personal miles driven during the trip.

```
Business Miles = End Odometer - Start Odometer - Personal Miles
```

**Method 2 (If you only track business miles directly)**: Simply record the number of business miles you drove, as determined by your own reasonable calculation (e.g., " drove 15 miles to client site + 10 miles to post office = 25 business miles").

## 2026 Standard Mileage Rate

The IRS sets a standard mileage rate each year. For 2026, the rate is **67¢ per business mile** (this is the announced rate; verify current IRS publication at the start of each tax year).

**Your deduction** = Business Miles × 67¢

**Example**: 144 business miles × $0.67 = $96.48 deduction

**Important**: If you claim the standard mileage rate for a vehicle, you must choose it in the first year the vehicle is used for business. In subsequent years you can choose either the standard mileage rate or actual expense method, but not both. Consult a CPA if you're unsure which method suits your situation.

## Weekly Summary

| Week Starting (YYYY-MM-DD) | Total Business Miles | Rate (¢/mi) | Deduction Amount | Trips Logged |
|----------------------------|----------------------|-------------|------------------|--------------|
| 2026-01-13 | 289 | 67 | $193.63 | 5 |
| 2026-01-20 | 156 | 67 | $104.52 | 3 |

## Monthly Summary

| Month | Total Business Miles | Rate (¢/mi) | Deduction Amount | Trips Logged | Notes |
|-------|----------------------|-------------|------------------|--------------|-------|
| January 2026 | 874 | 67 | $585.58 | 19 | |
| February 2026 | | 67 | $0.00 | 0 | Winter slowdown |
| March 2026 | | 67 | $0.00 | 0 | |

## Tips for Shoebox Users

- **Keep a pen and small notebook in your vehicle**: Every time you drive for business, jot down the date, start mileage, end mileage, and purpose before you forget. Then enter it into the spreadsheet when you get home.
- **Photo your odometer once a month**: Take a picture of your odometer on the last day of each month. Save it as `2026-01_odometer.jpg`. This gives you a reliable starting point for the next month if you forget to log the first trip's start mileage.
- **Enter logs weekly, not monthly**: It takes 2 minutes per week. Doing it monthly takes 20 minutes of rummaging through napkins and receipts.
- **One log per trip, not one log per day**: If you make 3 trips in one day, log 3 separate rows. This gives you better data for tracking patterns.
- **Use the "Notes" column for context**: "Client meeting," "Bank run," "Post office," "Airport." This helps you remember why you drove later without having to re-read every odometer number.

## What If You Have Two Vehicles?

Track each vehicle separately. Use two copies of the log, distinguished by vehicle (e.g., "Car: 2015 Toyota Camry" and "Van: 2018 Ford Transit"). If you claim the standard mileage rate for both, the IRS requires that each vehicle be tracked independently from the start.

## What If You Mix Personal and Business Trips?

This is very common. The key is to log **only the business portion**. 

**Example**: You drive to a client meeting 10 miles away, then stop at the grocery store on the way home (4 miles personal). You would log:
- 10 miles business (client meeting)
- 0 miles business for the grocery stop (personal)

**Do not** log 14 miles and claim it all as business. Be honest about the business portion only. The IRS allows you to deduct only the business portion, and auditors do look for patterns of over-claiming.

## Downloads

- Printable PDF log sheet: `docs/mileage-trackers/mileage-log.pdf` (you can print this)
- CSV template: `docs/mileage-trackers/mileage-template.csv` (already included)
- ODS template: `docs/mileage-trackers/mileage-template.ods` (export from your spreadsheet app)

## License

This tracker is free to use for personal and business record-keeping. No affiliation with the IRS or any government agency. The 67¢/mi rate is as announced for 2026; verify each tax year. Crediting Asdale Dynamics, LLC is appreciated.