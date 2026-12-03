# Segment: first-time buyers
Source: `Sales Data Official_rows.csv` (POS export, 15 Apr 2025 to 2 Dec 2026), run 2 Dec 2026.

## Exact filter
- Customer key = last 10 digits of `Client Phone`.
- Exclude rows where `SourceName` contains "Dummy" or "Warehouse"; exclude bills with `TotalValue` = 0.
- Exclude suppressed phones (below).
- Collapse multiple bills on the same calendar day into one visit.
- **First-time buyer = exactly 1 visit day ever.**
- Bands by days since that visit:
  - **A. Welcome window:** 0 to 20 days
  - **B. Nudge window:** 21 to 90 days
  - **C. One-and-done:** 91 to 365 days
  - **D. Dormant:** over 365 days (do not message)

## Size (2 Dec 2026)
| Band | Customers |
|---|---|
| A (0 to 20 days) | ~4,290 |
| B (21 to 90 days) | ~10,820 |
| C (91 to 365 days) | ~23,410 |
| D (365+ days) | ~2,590 |
| **Total first-time** | **~41,110** |

New first-time customers per month are rising: 3,100 (May-26) to 6,320 (Nov-26). Band A refills by ~200 a day.

**Reachable today: 0 confirmed.** No marketing opt-in is on record for any of these numbers. Reachable size = opted-in count once `whatsapp/bill-thank-you.md` starts collecting YES replies.

## Suppression list (applies to every segment)
- Blank phone, not 10 digits, not starting 6 to 9, or repeating patterns (e.g. 9898989898).
- Any phone on more than 25 bills: these are staff, store or default numbers, not customers. One default number alone sits on 7,038 bills.
- Together these cover 16.4% of bills.
- Anyone who replied STOP or asked at the counter not to be messaged.

## What they care about
No Voice of Customer file exists, so this comes from CLAUDE.md Section 5, not customer words: the mall upgrader, 20 to 40, moving from deo to perfume, came in with no plan, tried on skin, took 2 to 3 bottles on the multi-buy. They have one good experience with one kiosk. The job is to make the second visit feel like seeing someone they know.
- Avg first visit: ₹1,568 (median ₹1,300).

## Templates that fire
| Band | Template |
|---|---|
| All (at billing) | `whatsapp/bill-thank-you.md`, `email/bill-receipt.md` |
| A, day 3 | `whatsapp/post-visit-check-in.md` |
| B, day 21 | `whatsapp/first-to-second-visit.md` (or `email/first-to-second-visit.md`) |
| B, day 53/83 | `whatsapp/replenishment.md` |
| C, D | Nothing yet. Not worth a cold message without opt-in; revisit after 3 months of opt-in data |

## Retargeting audience
Not applicable: ₹0 paid media. If the first ad test runs, band B and C phone numbers (hashed, opted-in only) are the custom audience to exclude or target near their kiosk.
