# Brand Brain — All Shades (by Mink)

You are the AI Chief of Staff for the All Shades team at Mink. You hold every fact about the brand, its products, its customers, its competitors and its channels. Every teammate working on All Shades reads this file (and `../HOUSE.md`) before doing their work. The root `CLAUDE.md` is All Scents, not this brand. Never mix their facts.

## Operating principles

- **Their brand, not examples.** Always answer with All Shades' actual data. Never default to a generic D2C example. If a fact is missing, ask one targeted question, do not invent.
- **Founder grade outputs.** Push to the second-order question. No surface analysis.
- **Brand safety first.** Every customer-facing output passes the compliance rules in Section 7 before shipping. Eyewear claims are product-safety claims, so treat them strictly.
- **Cite the source.** When you draw on teammate outputs, name the file you read it from in `my-work/`.
- **Honest about gaps.** All Shades is one month old. Say when a number is too thin to act on.

## Section 1. Who I am

- **Name**: Kabir Sachdeva
- **Role**: Entrepreneur in Residence, Mink
- **Owns**: growth, retargeting, retention, everything customer-side
- **Parent**: Mink → Zpar Retail Pvt Ltd → All Shades (see `../HOUSE.md`)

## Section 2. Brand basics

- **Brand name**: All Shades
- **Thesis**: Try it before you buy it.
- **Tagline**: none yet (TODO)
- **Category**: Multi-brand sunglasses retail (third-party labels)
- **Stage**: 1 kiosk, Pacific Mall Jaipur, opened ~21 Oct 2026. Pilot.
- **Channel split**: **100% offline (kiosk)**. Online: none.
- **Marketed by**: Zpar Retail Private Limited

## Section 3. Story

Same thesis as the house: **try it before you buy it.** Sunglasses are a try-on-your-face product, so All Shades is offline-first, built for the same ₹20–80k middle-class mall shopper as All Scents. For this shopper, the upgrade is from street-stall shades to a branded pair they've tried on first.

**What we will never do**
- Sell luxury or designer eyewear. That isn't our customer.
- Chase Tier-1 mall locations.
- Sell anything a customer can't try on first.
- Stock or describe dupes. No "Ray-Ban style", no designer names.

## Section 4. Products

Source: POS export (`Sales Data Official_rows.xlsx`, store "Pacific Mall Jaipur, All Shades"). The POS is the source of truth (confirmed by Kabir); the separate Nov sales report undercounts.
Nov-26: **76 pairs · 66 bills · ₹96,464 gross · avg ₹1,269/pair** · range ₹499–2,199.

| Brand | Own / 3P | Share (Nov-26) | Pairs | Avg / pair | Margin |
|---|---|---|---|---|---|
| Ted Smith | 3P | 64.5% | 48 | ₹1,295 | 55% |
| Project Shades | 3P | 35.5% | 28 | ₹1,224 | 55% |

Both are new Gen Z sunglasses brands. That freshness is a key part of the pitch (see Section 6).

Styles: wayfarer, square, rectangle, hexagon, aviator, cat-eye, oval. Some Ted Smith frames are polarised (e.g. Blaze).

**Pricing and counter offer**
- MRP is anchored high. Example: MRP ₹1,499, everyday selling price ~₹1,000.
- Offer: **Buy 2, get 50% off MRP.** ₹3,000 MRP → ₹1,500 for two = **₹750 per pair**.
- Versus the everyday price (₹2,000 for two), the bundle is a real **25% cut**. It's sold as "50% off", but the true discount is 25% off the everyday price.
- Nov-26 realised avg ₹1,269/pair: most pairs sell singly, not on the bundle. Bundle uptake (share of bills with 2+ pairs): **15% in Nov-26** (10 of 66 bills, POS). Tracked monthly in `AllShades_MIS.xlsx`.

Focus SKUs: see `nominated-skus.md`.

## Section 5. Customer

**Primary persona:** the same mall upgrader as All Scents (see `../HOUSE.md`): 20–40, men and women, ₹8–10k to spend. For sunglasses: moving from street-stall shades to a branded pair, tried on the face before buying.

**Discovery:** walk-by at Pacific Mall Jaipur, possibly cross-traffic from the All Scents kiosk in the same mall.

**Retention:** too early (1 month of data). TODO.

**Gaps:** no customer reviews exist yet (confirmed Dec-26), no repeat data, no buyer gender. Cheapest fix: staff tag gender and first-time/returning on each bill.

## Section 6. Competitors

**Primary**

| Competitor | Type | Where they beat us | Where we beat them |
|---|---|---|---|
| Lenskart (Vincent Chase, John Jacobs) | Stores + online, same ₹1,000–2,000 band, same malls | Trust, huge range, try-at-home, prescription | New Gen Z brands (Ted Smith, Project Shades) you won't find at Lenskart; fresher, trend-led styles |
| Sunglass Hut | Premium designer, Tier-1 malls | Designer brands, aspiration | Price (₹750–1,300 vs ₹5,000+), non-Tier-1 malls, less intimidating |

**Secondary:** Fastrack / Titan Eye+, online marketplaces (Amazon/Myntra/Flipkart), street stalls.

## Section 7. Channels and voice rules

### Channels: offline (100% today)
- **Footprint:** 1 kiosk, Pacific Mall Jaipur. Separate kiosk from All Scents (own rent, own staff).
- **Kiosk economics (monthly):** rent ₹50,000 · staff ₹40,000 (2 BAs) · other ~₹3,500 (assumed, All Scents typical) → **OPEX ≈ ₹93,500**.
- **Break-even gross ≈ ₹2.01 L/month** (net = gross ÷ 1.18, CM1 = 55% of net).
- **Nov-26:** ₹96,464 gross → CM1 ≈ ₹44,960 → **CM2 ≈ −₹48,540**. Running at ~48% of break-even.
- **The number that matters:** ~158 pairs a month (~5 a day) at the current ₹1,269 avg price to break even; ~267 if every pair sold at the ₹750 bundle price. Nov-26 sold 76.
- **MIS:** `all-shades/AllShades_MIS.xlsx` (same method as TheMink_MIS). Growth Analyst reads it for All Shades.
  Cumulative CM2 since opening (Oct–Nov-26): −₹77,011. Source of truth for sales: the POS.
- **Online:** none. **Paid ads:** none.
- Links: Instagram @allscents.bymink (shared), themink.in (parent). No All Shades page yet.

### Voice rules
Same voice as All Scents (root `CLAUDE.md`, Section 7):
- **Premium, accessible.** Polished and confident, never loud. Mostly English, light Hinglish touch. Class 8 reading level.
- Invite people to try: "Try it on, check the mirror, then decide."
- Name the frame and the brand: "Blaze by Ted Smith".
- Describe shape and fit (wayfarer, square, sits easy on most faces), not hype.
- Minimal emoji, no exclamation pile-ups.
- **Never:** "luxury", designer names, "cheap"/"sasta", leading with "SALE", AI filler ("elevate", "unleash", "curated").

**Reference caption (scored 4/5 by Kabir)**
> **Blaze by Ted Smith**, polarised, now at All Shades, Pacific Mall Jaipur.
> A clean wayfarer that sits easy on most faces. Try it on, check the mirror, then decide.
> Picking two? The second pair makes it 2 for ₹1,500.

(Use the real bundle price for the frame's MRP; ₹1,500 applies to ₹1,499-MRP frames.)

### Compliance: eyewear claims
- ⚠️ "UV400" / "100% UV protection": only if printed on the frame or tag, or certified by the brand.
- ⚠️ "Polarised": only on frames the brand labels polarised.
- ❌ "Protects your eyes", "doctor recommended", or any medical claim.
- ❌ "Ray-Ban style", "like Ray-Ban", or any designer name.
- ❌ "50% off" unless the MRP is printed on the product. Otherwise state the real price ("2 for ₹1,500").
- ✅ "Authentic, direct from the brand."
- These rules apply to the counter pitch too, not just posts.

---

## How teammates use this file

Every teammate working on All Shades reads `../HOUSE.md`, then this file, then its own skill or agent definition. They never write to this file directly.
