# Segment: repeat buyers
Source: `Sales Data Official_rows.csv` (POS export, 15 Apr 2025 to 2 Dec 2026), run 2 Dec 2026.

## Exact filter
Same key, exclusions and suppression as `first-time-buyers.md`, then:
- **Repeat buyer = visits on 2 or more different calendar days.**
- Bands by days since last visit:
  - **Active:** 0 to 59 days
  - **Lapsing:** 60 to 180 days (win-back fires at day 60)
  - **Lapsed:** over 180 days (do not message)
- **High-value flag:** lifetime bill value ₹3,000 or more and last visit within 180 days.

## Size (2 Dec 2026)
| Band | Customers |
|---|---|
| Active (0 to 59 days) | ~1,030 |
| Lapsing (60 to 180 days) | ~1,060 |
| Lapsed (180+ days) | ~660 |
| **Total repeat** | **~2,750** (6.3% of customers, 15.4% of revenue) |
| High-value flag (LTV ₹3,000+, last visit ≤180 days) | ~1,255 |
| 3+ visit days ever | ~600 |

Repeat share differs from CLAUDE.md (6.7% / 19.3%) because this cut drops shared/staff phones and counts same-day bills as one visit. Neither is wrong; this one is stricter.

**Reachable today: 0 confirmed** (no opt-in on record).

## What they care about
From CLAUDE.md Section 5 (no VoC file): they come back for the staff member who guided them and for the range, not the offer.
- **91% of repeat customers only ever used one kiosk.** Retention is local. Every message signs off as that kiosk.
- Second visit averages ₹1,731 vs ₹1,568 first: they trade up.
- Timing of second visit after first: 25% within 14 days, 39% within 30, median 47 days, 70% within 90.

## Templates that fire
| Band | Template |
|---|---|
| Every bill | `whatsapp/bill-thank-you.md`, `whatsapp/post-visit-check-in.md` |
| Active, day 53/83 | `whatsapp/replenishment.md` |
| Lapsing, day 60 | `whatsapp/win-back.md` (email twin `email/win-back.md` if no WhatsApp) |
| Lapsed | Nothing |

## Retargeting audience
Not applicable (₹0 paid media). If the first ad test runs, the high-value group is the seed for a lookalike, opted-in numbers only.

## Gap
POS logs the kiosk login, not the person who served the customer (`Employee Name` equals the store name on most rows). So "{staff_name}, who helped you last time" cannot be pulled from data. Cheapest fix: a 2-digit staff code on each bill.
