# WhatsApp: bill thank-you (order confirmation)
Fires: within 10 minutes of a bill being closed at the POS, bill value above ₹0, valid 10-digit phone not on the suppression list (see `segments/first-time-buyers.md`, "Suppression").
Segment: every billed customer. This is the only message that goes to people who have **not** opted in, because it is a transactional receipt (Utility category), not marketing.
Tone: premium, accessible. Warm, short, a receipt from a person, not a system.
Personalisation tokens: {first_name}, {product_list}, {kiosk_name}, {mall_name}, {bill_link}

## Body

**Version A (default, carries the opt-in ask)**

Hi {first_name}, thank you for stopping by All Scents at {mall_name}. Your bill for {product_list} is here: {bill_link}

Give it a few hours on your skin and see how it settles. If you'd like us to message you when new scents arrive at {kiosk_name}, reply YES.

**Version B (if Meta rejects the opt-in line inside a Utility template)**

Hi {first_name}, thank you for stopping by All Scents at {mall_name}. Your bill for {product_list} is here: {bill_link}

Give it a few hours on your skin and see how it settles.

(With B, the opt-in moves to the counter: staff ask "Can we WhatsApp you when new scents come in?" and tick it on the POS.)

## The one CTA
Open the bill ({bill_link}). Secondary, Version A only: reply YES to opt in to future messages.

## When not to send
- Phone is blank, fails the 10-digit check, or is on the suppression list (dummy/staff/shared numbers: 16.4% of bills in the POS export).
- Bill is a return, exchange-only, zero-value or B2B/corporate bill.
- Customer said at the counter they don't want WhatsApp messages.
- A second bill for the same phone on the same day: send one message for the day, not two.

## Compliance
- Category: Utility (bill/receipt). Needs Meta template approval. Utility templates must not contain promotional content; "reply YES for new scents" is an opt-in request, not a promotion, but Meta reviewers sometimes reject it. That is why Version B exists.
- A YES reply is the opt-in record. Store it with timestamp, phone and kiosk. That record is what unlocks every other template in this folder.
- DPDP Act 2023: the purpose (bill delivery, and with YES, scent updates from the kiosk) must be stated at the point of capture. Counter line to staff: "We'll WhatsApp your bill. Okay?"

## Source
- CLAUDE.md Section 5: phone captured on ~91% of bills; retention comes from the store and the staff, never a discount.
- POS export: 91% of repeat customers come back to the same kiosk, so the message is signed by the kiosk, not by "All Scents HQ".
- Content Lead `whatsapp-01` safety flag 1: no confirmed marketing opt-in exists. This template is the fix.
