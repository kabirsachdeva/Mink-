# SOP: Zero-value bill control (testers, free gifts, damages)
Owner: Kabir (founder side), until delegated to the area managers
Trigger: Any one of these, checked every Monday from the POS export for the previous 7 days:
1. A kiosk issues **more than 6 zero-value perfume bottles** in the week, counting every reason except `GWP` (the gift offer has its own rule in trigger 4).
2. **Any** zero-value line has no reason code in the remark field.
3. A **single zero-value bill carries 5 or more bottles**, with or without a code.
4. A gift breaks the offer rule: **a gift on a bill under ₹2,000, or more than one gift per ₹2,000 of paid value.**
5. A kiosk gives a gift on **fewer than 50% of its ₹2,000+ bills** in the week. The offer is live at all 51 kiosks (confirmed 2 Dec 2026), so a low rate means staff aren't running it.
First time vs steady state: The first run takes about 2 hours, mostly to trace the ~515 bottles that went out on Nov-26 bills with nothing paid. In steady state, the weekly check takes about 20 minutes.

## When to use this
Every bottle that leaves a kiosk at ₹0 costs us its landed cost (roughly ₹300 per 100ml at our blended margin). The MIS doesn't show this cost, because it books CM1 as a flat 55% of net sales. This SOP makes every free bottle visible, coded and approved by one named role.

## Why this SOP, with evidence
Source: `Sales Data Official_rows.xlsx` POS export (retail kiosks only; warehouse and dummy rows excluded), analysed 2 Dec 2026.

| Nov-26 | Bottles | Note |
|---|---|---|
| Paid perfume bottles | 15,442 | |
| Free gift on a paid bill (**deliberate offer**, confirmed 2 Dec), no remark | ~946 | Luxure Oud, Control, Sugar Baby, Sun Kissed, Solid, Nautical Noir. 40 kiosks. ~₹7.85 L at MRP |
| Zero-value bill with nothing paid, **no remark** | ~515 | e.g. one bill carried 37 bottles |
| Tagged "tester" | 288 | |
| Tagged "damage" | 14 | |
| **Total zero-value** | **~1,860 (12% of paid bottles)** | ≈ **₹5.5 L at landed cost**, against Mink CM2 of −₹4.1 L |

- Since Dec-25, 4,318 bottles have been tagged as testers, worth ₹64 L at MRP. Old Money, Sinful Rose, Persian Oud, Love Drunk and Vetiver Oud lead tester use.
- Approvals today are written as free text naming five different people. The same remark is spelled several ways ("tester", "testar", "taster", "teaster").
- In Oct-26, 17 free bottles sat on paid bills. In Nov-26 there were ~959. Kabir confirmed on 2 Dec 2026 that this is a deliberate gift-with-purchase offer.

### The gift offer, read from the Nov-26 bills
- **Working rule (inferred, confirm):** one free 100ml from the gift list for every ₹2,000 on the paid bill. 95% of gift bills sit at ₹2,000 or above, and 67 of the 74 bills with 2+ gifts are at ₹4,000 or above.
- **Staff follow it well.** Only 7 bills broke it (about 33 bottles). Four of the seven were at Nexus Ludhiana.
- **Gift bills are bigger:** ₹2,917 average and 3.3 bottles, against ₹1,569 and 1.9 bottles on other bills. 11.3% of paid bills carried a gift.
- **It looks like it pays.** Kiosks running the offer grew average bill by 7.7% from Oct to Nov. The 13 kiosks not running it fell 1.9%. At ~₹300 landed cost per gift, the offer costs about ₹37 per bill across those kiosks, against about ₹70 of extra CM1 per bill from the uplift. **Caveat:** that's one month, only 13 kiosks as a comparison, and festive season in the mix. Treat it as a direction, not proof.
- **Under-used, and it's an execution gap, not a stock gap.** The offer is live at all kiosks (confirmed 2 Dec), but only 38% of ₹2,000+ bills got a gift in Nov-26.
  - **Never gave a gift in Nov-26:** Mani Square, Uncommon EBO Ghaziabad, MGF Jaipur, South City, Avani, Z Square Kanpur, Cosmos Siliguri, iThums Galleria, and the pop-up.
  - **Under 10%:** Mall of Faridabad, Pink Square Jaipur, Fun Republic Lucknow, City Centre 2 Hatiara, Pacific Dehradun.
  - **Delhi Pacific malls are low too:** Jasola 12%, Pitampura 17%, Dwarka 19%, Subhash Nagar 24%.
  - **Best:** RR Surat 100%, Polo Agartala 88%, P&M Jamshedpur 83%. The top 20 kiosks all sit at 72% or above.
  - **The stock was there.** These kiosks sold the gift scents at full price in Oct and Nov (Ghaziabad 87 bottles, Mani Square 68, South City 67), so the gift bottles were on the shelf.
  - **This is also a trust risk.** If the offer card is on the counter and a ₹2,000+ shopper leaves without the gift, that's a broken promise at the counter.
  - South City and Fun Republic are also among the three worst kiosks by CM2.
  - **907 bills landed at ₹1,600 to ₹1,999.** At billing, those are one small add-on away from a gift.
- **The real leak is not the gift.** It's the ~515 bottles on bills with nothing paid and no remark. Step 5 goes after those first.

## The playbook
1. **Lock the reason codes (once, 30 min).** Every zero-value line must carry one code in the remark field, exactly as written: `TST` (new tester), `GWP` (gift with purchase), `DMG` (damaged), `AUD` (audit adjustment), `STF` (staff or mall use), `XCH` (exchange). Put the list up at every counter. Template: `my-work/ops-manager/templates/zero-value-reason-codes.md`.
2. **Name one approver per code (once, 15 min).** One role per code, not one person per region. Proposed: `TST` and `DMG` by the area manager, `GWP` set by the offer rule (no approval per bill), `AUD` and `STF` by ops head only. Staff type the code plus the approver's role, never a person's name.
3. **Set the tester rule (once).** One open tester per SKU on the counter. A new tester opens only when the old one is empty or broken, and staff bring the empty bottle back to the area manager. Old Money, Vetiver Oud, Sinful Rose, Love Drunk and Beach Holiday are allowed two each.
4. **Monday check (20 min, Claude can do it).** Export last week's POS rows and run: *"Read the POS export for last week. For each kiosk, count zero-value perfume bottles by remark code, flag uncoded lines, flag any single zero-value bill with 5+ bottles, flag GWP gifts on bills under ₹2,000 or above one gift per ₹2,000, report the share of ₹2,000+ bills that got a gift, and compare with paid bottles. Save to my-work/ops-manager/weekly/<date>-zero-value.md."*
5. **Clear the flags (by Tuesday noon).** For each flagged kiosk, the area manager gets the bill numbers and has 24 hours to code them. Template: `my-work/ops-manager/templates/zero-value-query-to-area-manager.md`.
5b. **Fix gift execution (same week, for trigger 5).** The area manager visits or calls the kiosk. They check the offer card is on the counter and gift stock is in the drawer, and they walk staff through the billing line. Template: `my-work/ops-manager/templates/gift-offer-counter-line.md`. Re-check the following Monday.
6. **Reconcile testers against empties (monthly, 1 hour).** Count `TST` bottles per kiosk against empty testers returned. A gap means stock left the kiosk without being used as a tester.
7. **Book the true cost (monthly, 15 min).** Add a "zero-value stock at landed cost" line to the MIS under CM1, split by code. Until it's there, every kiosk's CM2 looks better than it is.
8. **Recover from brands (quarterly).** Total `TST` bottles by brand and send the tester-supply request. Template: `my-work/ops-manager/vendor-kit/tester-supply-request.md`.

## Decision points
- **Decision 1, the gift rule (offer confirmed deliberate, 2 Dec 2026).** Still open:
  - Confirm the rule as one gift per ₹2,000 paid, and write it down with the gift list and an end date.
  - Set a monthly gift budget in bottles. November ran about 950.
  - Find out what a gift bottle really costs. If the gift scents are slow-moving stock, the true cost is lower than ₹300 and the offer is stronger.
  - Keep it, change it or stop it at the end of December. Keep it if average bill at gift kiosks stays at least ₹150 above the non-gift kiosks. Stop or raise the threshold if it doesn't.
- **Decision 2, the weekly cap.** 6 bottles a week per kiosk is a starting cap, about 2% of a median kiosk's ~65 bottles a week. Raise it for kiosks in launch month (new testers for the full range).
- **Decision 3, discipline.** After two flagged weeks in a row at the same kiosk, decide between a coaching conversation and making the zero-value stock count against the kiosk's incentive.

## Templates this uses
- `my-work/ops-manager/templates/zero-value-reason-codes.md`
- `my-work/ops-manager/templates/zero-value-query-to-area-manager.md`
- `my-work/ops-manager/templates/gift-offer-counter-line.md`
- `my-work/ops-manager/vendor-kit/tester-supply-request.md`

## When to escalate
Stop following the SOP and call Kabir when:
- a single kiosk issues more than 20 zero-value bottles in a week, or one bill carries more than 10 with no approval;
- the uncoded lines aren't explained within 48 hours;
- `TST` bottles and returned empties differ by more than 5 at any kiosk in a month (possible stock leaving the kiosk).

## Done
- [ ] Every zero-value line last week carries a code
- [ ] No kiosk over its weekly cap without a written reason
- [ ] Tester count matches empties returned (±2)
- [ ] Zero-value cost line updated in the MIS
- [ ] Brand tester totals logged for the quarterly request
