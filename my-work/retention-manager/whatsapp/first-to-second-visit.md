# WhatsApp: first to second visit
Fires: day 21 after a customer's first-ever bill, if there is still no second bill on that phone. 11:00 am Saturday nearest to day 21 (mall footfall peaks at weekends).
Segment: `segments/first-time-buyers.md`, band B (day 21 to 90), opted-in only.
Tone: premium, accessible. An invitation, not a reminder.
Personalisation tokens: {first_name}, {product}, {brand}, {kiosk_name}, {mall_name}, {kiosk_landmark}

## Body

Hi {first_name}, {kiosk_name} team at {mall_name} here. You took home {product} by {brand} a few weeks back.

Next time you're in the mall, come smell what's new on the counter. Tell us if you like sweet, spicy, gourmand or floral and we'll put three side by side for you.

{kiosk_landmark}

## The one CTA
Visit the kiosk. (No link. Footfall is the funnel.)

## When not to send
- No YES opt-in on record.
- Second bill already exists, at any kiosk.
- Open complaint, return or exchange.
- First bill was a gift set (if tagged).
- They received the post-visit check-in and replied negatively: hand to the kiosk for a personal reply instead.

## Compliance
- Category: Marketing. Needs template approval and opt-in.
- No offer, no urgency, no price. Passes the never-list (no "luxury", "curated", "signature scent", no discount lead).
- STOP footer on.

## Source
- POS export (`Sales Data Official_rows.csv`, run 2 Dec 2026): of customers who did come back, 25% returned within 14 days, 39% within 30 days, median gap 47 days. Day 21 lands after the fast returners and before the median, so it nudges the middle.
- Only ~6% of first-timers ever return. This is the biggest pool and the cheapest lift.
- CLAUDE.md Section 7, counter voice: the sweet/spicy/gourmand/floral question.
