# WhatsApp: post-visit check-in (the kiosk's "delivery check-in")
Fires: day 3 after the bill, 6:30 pm local time (after work, before dinner). All Scents has no delivery, so the moment is "they have worn it for three days".
Segment: opted-in customers, first-time or repeat (`segments/first-time-buyers.md`, `segments/repeat-buyers.md`).
Tone: premium, accessible. A counter person asking a real question.
Personalisation tokens: {first_name}, {product}, {brand}, {kiosk_name}, {mall_name}, {google_review_link}

## Body

Hi {first_name}, {kiosk_name} team at {mall_name} here. It's been three days with {product} by {brand}. How is it settling on you, does it last through your day?

Reply and tell us. Kuch aur try karna ho, next time we'll keep a few ready for you.

**Follow-up (only if their reply is positive, sent as a free-form reply inside the 24-hour window, not a template)**

So glad it's working for you. If you have a minute, a short Google review for our {mall_name} kiosk helps others find us: {google_review_link}

## The one CTA
Reply with how the scent is wearing.

## When not to send
- No YES opt-in on record.
- They came back and bought again in the last 3 days (they've already told you, at the counter).
- Any open complaint, return or exchange request on the bill.
- Bill was a gift set or the customer said it was a gift (the wearer isn't the person we're messaging). If gift isn't tagged at the POS, accept this risk for now and tag it later.
- More than one bill in the 3 days: check in on the latest one only.

## Compliance
- Category: Marketing (Meta classifies feedback-plus-relationship messages as marketing). Needs template approval and opt-in.
- No longevity promise anywhere. The question asks them; it does not claim.
- The review request goes only in a free-form reply to a happy customer. Never offer anything in exchange for a review (ASCI, Google policy). Never ask only happy customers in a way that filters reviews at scale: the follow-up goes to every positive reply, and the honest note is that this does tilt reviews positive. Flagged below.
- Reply STOP to opt out: added by the platform footer, confirm it is on.

## Source
- CLAUDE.md Section 5: customers return for the staff member and the range. The check-in is the staff member, remotely.
- Market Analyst v2 action (b): WhatsApp review asks linking to each kiosk's Google listing. MYOP has 1 lakh reviews, we have 0.

## SAFETY FLAGS
1. **Review gating:** sending the review link only after a positive reply is a mild form of review gating. Google's policy discourages selectively soliciting reviews from happy customers. Safer variant: send the review link to everyone who replies, positive or not. Kabir to decide.
2. **{google_review_link}:** needs a Google Business Profile per kiosk. Unknown how many of the 51 have one.
