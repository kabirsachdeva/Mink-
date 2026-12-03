# Email: first to second visit (the story)
Fires: day 21 after first-ever bill, no second bill, email on file and marketing consent given. Pair with `whatsapp/first-to-second-visit.md`: if WhatsApp is opted in, send WhatsApp only; email is the fallback, not a second hit.
Segment: `segments/first-time-buyers.md`, band B.
Tone: premium, accessible. Room for the why.
Personalisation tokens: {first_name}, {product}, {brand}, {kiosk_name}, {mall_name}, {unsubscribe_link}

## Subject lines (3 variants)
1. {first_name}, how is {product} wearing?
2. Why we let you try before you buy
3. Three more to try, next time you're in {mall_name}

## Body

Hi {first_name},

A few weeks ago you picked {product} by {brand} at our {mall_name} kiosk. We hope it has found its place in your day.

We built All Scents on one simple idea: a scent should be tried on your own skin before you pay for it. A bottle on a screen can't tell you how it will settle on you. Your wrist can.

That's also why our counter carries many brands side by side. Next time you're in the mall, tell us what you like: sweet, spicy, gourmand or floral. We'll put three next to each other and let your skin choose.

See you at the counter,
The {kiosk_name} team, {mall_name}

(110 words)

## The one CTA
Visit the kiosk.

## When not to send
- No email marketing consent.
- WhatsApp version already sent (opted-in on WhatsApp).
- Second bill exists. Open complaint or return. First bill was a gift.

## Compliance
- Marketing email: {unsubscribe_link} mandatory in footer, plus sender identity and address (DPDP Act 2023).
- No claims, no price, no never-list words.

## Source
- CLAUDE.md Section 3 (thesis: try it before you buy it) and Section 5 (range).
- POS export: day 21 timing, see the WhatsApp twin.

## SAFETY FLAGS
1. **Blocking: no email list exists.** Same as `bill-receipt.md`.
