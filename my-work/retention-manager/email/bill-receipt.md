# Email: bill receipt (order confirmation, for the record)
Fires: within 10 minutes of bill close, only if an email address was captured on the bill.
Segment: every billed customer with an email on file.
Tone: premium, accessible. Clean receipt, one warm line.
Personalisation tokens: {first_name}, {bill_number}, {bill_date}, {product_list}, {bill_total}, {kiosk_name}, {mall_name}, {unsubscribe_link}

## Subject lines (3 variants)
1. Your All Scents bill, {bill_date}
2. {first_name}, your bill from All Scents {mall_name}
3. Bill {bill_number}: thank you for trying with us

## Body

Hi {first_name},

Thank you for visiting All Scents at {mall_name} today. Your bill is below.

{product_list}
Total: {bill_total}
Bill number: {bill_number}

A small tip from the counter: give a new scent a few hours on your skin before you decide how you feel about it. Scents change as they settle.

Whenever you're back in the mall, the {kiosk_name} team will be happy to help you try a few more.

All Scents, by Mink
{kiosk_name}, {mall_name}

(85 words)

## The one CTA
None beyond the receipt. Keep it a receipt.

## When not to send
- No email on the bill.
- Return, exchange or zero-value bill.

## Compliance
- Transactional, so no marketing consent needed, but include {unsubscribe_link} anyway (cheap, and the address is also used by later marketing emails).
- Sender: Zpar Retail Private Limited, with a postal address in the footer.

## Source
- CLAUDE.md Section 2: 100% offline. Section 7: try-first ritual is where premium comes from.

## SAFETY FLAGS
1. **Blocking: no email is captured at billing today** (the POS export has no email column). This template cannot ship until the counter asks for it. WhatsApp is the real channel for this brand; email is a record copy.
