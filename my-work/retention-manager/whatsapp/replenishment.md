# WhatsApp: replenishment
Fires: day 83 after the last bill (assumed 90-day wear-out of a 100ml bottle at daily use, minus 7 days), only if no bill since. Bills that were 50ml-only fire at day 53 (assumed 60-day wear-out).
Segment: `segments/repeat-buyers.md` and `segments/first-time-buyers.md` band B, opted-in only, who bought for themselves.
Tone: premium, accessible.
Personalisation tokens: {first_name}, {product}, {brand}, {kiosk_name}, {mall_name}

## Body

Hi {first_name}, {kiosk_name} team at {mall_name} here. Your {product} by {brand} is probably getting low by now.

Come by for a refill, or try something new alongside it. We'll keep {product} ready on the counter for you to smell again.

## The one CTA
Visit the kiosk. Optional: "Reply and we'll keep it aside for you" (only if the kiosk can actually hold stock; confirm with Ops).

## When not to send
- No YES opt-in on record.
- Any bill on this phone since the trigger bill.
- Product is out of stock at that kiosk or discontinued (check against the Ops stock file; see `my-work/ops-manager/sops/top-sku-stockout-response.md`).
- Bill was a gift or gift set.
- First-to-second visit template sent in the last 14 days (don't stack).

## Compliance
- Category: Marketing. Needs template approval and opt-in.
- "Probably getting low" is soft on purpose: we don't know how much they wear. No claim about how long a bottle lasts.

## Source
- POS export: 70% of returners came back within 90 days, 88% within 180.
- CLAUDE.md Section 5: the mall upgrader is moving up from ₹800 to ₹1,000 next time. The "try something new alongside it" line is the trade-up door.

## SAFETY FLAGS
1. **Wear-out window is an assumption.** There is no data on how fast customers finish a bottle. Cheapest fix: staff ask "how long did your last bottle last?" for two weeks and log it. Adjust day 83 / day 53 from the answer.
2. Bottle size must come from the SKU name (e.g. "100 ML") in the POS; mixed bills use the largest bottle.
