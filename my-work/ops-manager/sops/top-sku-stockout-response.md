# SOP: Top-SKU stockout at a kiosk
Owner: Kabir (founder side), until delegated to the warehouse lead
Trigger: Either of these, for any of the top 10 scents in `CLAUDE.md` Section 4, or Jannat (Oud Legacy):
1. **Stock rule (when kiosk stock counts exist):** the kiosk holds **3 or fewer sellable units** of a scent it sold 15 or more of last month.
2. **POS rule (works today, with no stock data):** a kiosk that sells the scent at least every other day (15+ units in the last 30 open days) records **no sale for 7 open days in a row**.
First time vs steady state: The first run takes about 2 hours to agree minimum stock levels with the warehouse. In steady state, the weekly check takes 15 minutes and a restock takes 2 to 3 days.

## When to use this
The shopper walks by, tries, and buys today or never. They won't wait for a restock. If the bottle isn't on the counter, the sale is lost or goes to a lower-margin scent. This SOP gets the bottle back on the counter before the gap costs a week of sales.

## Why this SOP, with evidence
Source: `Sales Data Official_rows.xlsx` POS export, Sep to Nov 2026, 100 kiosk-scent pairs that sell at least every other day.
- **15 pairs went 10 or more open days without one sale; 47 went 7 or more.** At these sell rates, a 10-day gap by chance is very unlikely. The likeliest cause is no stock (or no tester).
- Strongest cases: Old Money at BMS Jagdalpur (sells ~1/day, 10-day gap), Old Money at TI Bhilai and Varanasi (10 days each), Be My Cookie at Viviana (~0.9/day, 11 days), Love Drunk at Faridabad (15 days).
- Rough cost: ~15 gaps × ~10 days × ~0.65 bottles/day ≈ 100 bottles, or **~₹75k of sales lost in one quarter**, before counting the multi-buy bottles that would have come with them.
- **Caveat:** this is a proxy. We have no kiosk stock data. A gap can also mean the tester ran dry or the scent was taken off the counter. Step 1 closes that gap.
- Returns aren't the problem: 22 bottles returned against ~119k sold since Apr-25 (0.02%). No returns SOP is needed today.

## The playbook
1. **Set minimum stock (once, 1 hour).** For each kiosk and each top-11 scent, minimum = 7 days of sales, with a floor of 4 units. Reorder point = minimum + 3 days of sales (the dispatch lead time). Store it as one sheet the warehouse can see.
2. **Weekly check (Monday, 15 min, Claude can do it).** Run: *"Read last week's POS export. For each kiosk, list top-10 scents plus Jannat where the kiosk averaged 0.5+ sales a day over the last 30 open days and had no sale in the last 7 open days. Save to my-work/ops-manager/weekly/<date>-stockout-watch.md."* Add the stock rule once the warehouse shares counts.
3. **Confirm with the kiosk (same day, 10 min).** Message the kiosk: is the scent out of stock, is the tester empty, or is it in stock and simply not selling? Template: `my-work/ops-manager/templates/kiosk-stock-check.md`.
4. **Raise the restock (same day).** If stock is out, send the restock request to the warehouse with the quantity needed to reach minimum + 7 days. Template: `my-work/ops-manager/templates/kiosk-restock-request.md`. If the tester is empty, open a new tester under code `TST` (see `zero-value-bill-control.md`).
5. **If the warehouse is short too (day 2).** Ask the brand for a delivery date. Fraganote and Bla Bli Blu cover 8 of the top 10. Use the brand's usual PO channel and ask for a confirmed dispatch date in writing.
6. **Brief the counter (same day).** Tell staff which scent is short and which in-stock scent to offer by the same notes. Template: `my-work/ops-manager/templates/counter-out-of-stock-line.md`. Never promise a date to the customer unless the restock has dispatched.
7. **Close the loop (on arrival).** The kiosk confirms the units received. Then check that the next 7 days show sales again.

## Decision points
- **Inter-kiosk transfer or wait for the warehouse.** Transfer when a nearby kiosk (same city) holds more than 2× its minimum and the warehouse needs more than 3 days. Otherwise wait.
- **Swap the counter slot.** If a brand can't confirm a date within 7 days, give the slot to the closest in-stock scent with equal or better margin (Fraganote or Oud Legacy over Bla Bli Blu, see Section 4 margins).
- **Raise the minimum.** Any kiosk-scent pair that triggers twice in a month gets its minimum raised by 50%.

## Templates this uses
- `my-work/ops-manager/templates/kiosk-stock-check.md`
- `my-work/ops-manager/templates/kiosk-restock-request.md`
- `my-work/ops-manager/templates/counter-out-of-stock-line.md`

## When to escalate
Call Kabir when:
- Old Money, Vetiver Oud or Sinful Rose (the top 3, 13% of sales) is out at 3 or more kiosks at once;
- the warehouse itself is at zero on any top-10 scent;
- a brand gives no dispatch date within 5 working days.

## Done
- [ ] Kiosk confirms units received and counted
- [ ] Kiosk back above minimum stock
- [ ] Tester open and full
- [ ] Sales recorded again within 7 open days
- [ ] Minimum raised if this pair has triggered twice this month
