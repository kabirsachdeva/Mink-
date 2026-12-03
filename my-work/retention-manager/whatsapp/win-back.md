# WhatsApp: win-back
Fires: day 60 after the last bill, for customers with bills on 2 or more different days, if no bill since. One send only. If no reply and no visit within 14 days, stop. Do not send again for 180 days.
Segment: `segments/repeat-buyers.md`, band "lapsing" (last visit 60 to 180 days ago), opted-in only.
Tone: premium, accessible. Personal, short. They know us.
Personalisation tokens: {first_name}, {kiosk_name}, {mall_name}, {last_product}, {brand}, {new_scent}, {new_brand}

## Body

Hi {first_name}, {kiosk_name} team at {mall_name} here. We haven't seen you in a while.

A few new ones have come in since your {last_product}, including {new_scent} by {new_brand}. Come try them on your wrist when you're next in the mall, we'd love to see you.

## The one CTA
Visit the kiosk.

## When not to send
- No YES opt-in on record.
- Any bill since day 0, at any kiosk.
- Open complaint, return or exchange in their history in the last 180 days.
- Their kiosk has closed or rebranded (several "Uncommon EBO" and Mini counter locations no longer trade): route to the nearest open kiosk only if it's in the same mall or city, otherwise don't send.
- They already got a win-back in the last 180 days.
- {new_scent} not in stock at their kiosk.

## Compliance
- Category: Marketing. Needs template approval and opt-in.
- No discount. If Kabir later wants an incentive for this segment, it goes in as `{discount_value}`, set by him. None is written here.
- One send, then stop. No sequence.

## Source
- POS export: repeat customers are 6.3% of customers and 15.4% of revenue (my cleaning; CLAUDE.md says 6.7% / 19.3% on a different cut, see index). Avg second visit ₹1,731 vs ₹1,568 first. These are the customers already trading up.
- CLAUDE.md Section 5: they come back for the range ("a few new ones have come in") and the staff ("we'd love to see you").

## SAFETY FLAGS
1. **{new_scent}** needs a real, in-stock new arrival per kiosk each month. If no new scent exists, use the fallback line: "Come try a few you haven't smelled yet." Do not invent arrivals.
