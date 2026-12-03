---
name: refresh-dashboard
description: Rebuild the Mink kiosks dashboard (my-work/growth-analyst/dashboard.html) on the newest sales and cost data for All Scents, All Shades and All Bling. Use when Kabir types "refresh dashboard", "update dashboard", "fresh dashboard", "rebuild the dashboard", "new dashboard", or asks for the latest kiosk P&L, weekly numbers or kiosk insights.
---

# Refresh dashboard

One command, one fresh dashboard. The page has six tabs: Overview (this week, monthly trend, alerts), Kiosk P&L, Insights, Repeat & WhatsApp, Home delivery, Data & sources. Everything is computed by `my-work/growth-analyst/pipeline/refresh.py` from files; this skill gets fresh files and runs it.

Scope is fixed: **All Scents, All Shades, All Bling kiosks only.** Mini counters, Estailo, Love & More, Noise, Chattarpur Warehouse and dummy/test logins are dropped by `pipeline/store_master.json`.

## Inputs (the pipeline picks the newest automatically)

| Input | Where | What it gives |
|---|---|---|
| `TheMink_MIS_*.xlsx` | Downloads | Rent, staff, other costs and official gross per kiosk per month (sheet `Stores Data`) |
| `Sales Data Official_rows*.csv` | Downloads | Every POS bill: weekly view, counter metrics, gross after the MIS |
| `pipeline/kiosk_master.xlsx` | repo | ASM, Sq ft, City, Region per kiosk (filters and sales per sq ft). New kiosks get appended with ASM and Sq ft blank; ask Kabir to fill them |
| `all-shades/AllShades_MIS.xlsx` | repo | All Shades costs (sheet `Monthly Data`) |
| Cloud sales exports | `Downloads/cloud-sales/` (`scents.xlsx`, `bling.xlsx`, `shades.xlsx`) | **The sales source of truth** (Kabir, 3 Dec 2026: "the cloud sales are the actual sales"). allscents.themink.cloud/sales → brand switcher → All time → By Location → Export Excel, once per store brand. P&L gross and Shades payouts use these; the MIS gives costs only |

## Steps

1. **Check what's fresh.** List Downloads for the files above with their saved times. If the POS CSV ends more than 3 days before today, fresh sales are needed.

2. **Get fresh sales from the site.** Kabir gave a standing OK for this one download on 3 Dec 2026 ("yes download the excel export each refresh"). It covers only the Sales → All time → By Location "Export Excel" file from allscents.themink.cloud. Any other download still needs his OK. In the report, name the file and its source. Steps:
   - Load the Claude in Chrome tools in one ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate, computer, find, read_page, tabs_close_mcp).
   - Open a **new tab** on `https://allscents.themink.cloud/sales`. Kabir is normally signed in; if a login page shows, ask him to sign in. Never type a password.
   - For each store brand (top-right switcher: **All Scents**, **All Bling**, **All Shades**): wait until the page finishes loading, then Date picker → **All time** → Apply (switching brand resets the dates). View → **By Location**. Click **Export Excel**. The file saves as `AllScents_Sales_location_<from>-<to>.xlsx` whatever the brand, so move it straight away to `Downloads/cloud-sales/scents.xlsx`, `bling.xlsx` or `shades.xlsx`.
   - Close the tab you opened.
   - Don't read page scripts, network calls or storage to pull data another way, and never look for keys or tokens.
   - If he says no, or the site fails, carry on with the files already in Downloads and say so.

   The cloud exports give sales by kiosk and month only. The weekly view and counter metrics need the POS CSV: if it is stale, ask Kabir for a fresh `Sales Data Official_rows` CSV. The pipeline warns when an `.xlsx` copy is newer than the CSV.

3. **Costs after the MIS (Kabir's rule, 3 Dec 2026):** "repeat last month's costs, mark them estimated and not a fresh MIS given". For every month after the newest month in the MIS `Stores Data` sheet, the pipeline reuses each kiosk's last MIS rent, staff, logistics, electricity and billing. Those months are marked estimated in the P&L table, the kiosk statement and the CSV, and the page notes "Costs estimated: repeating <month> MIS costs, no newer MIS file given". A newer `TheMink_MIS_*.xlsx` in Downloads is still picked up automatically on each run. Mention the estimate in the report.

4. **Run the pipeline.**
   ```
   cd my-work/growth-analyst/pipeline
   PYTHONIOENCODING=utf-8 python -W ignore refresh.py
   ```
   Add `--site "<path>"` if the site export wasn't auto-found. It archives the previous `dashboard.html` to `data/archive/<timestamp>-dashboard.html`, writes the new page and `data/dashboard-data.json`, and prints a summary plus `WARN:` lines.

5. **Check it renders.** Open `my-work/growth-analyst/dashboard.html` in the built-in browser, read the Overview, and check the console has no errors. Spot-check one number against the MIS (e.g. last full month CM2 for All Scents with the brand filter on Scents).

6. **Publish to Netlify.** The pipeline also writes `site/index.html` (plus `robots.txt` and `_headers`, which tell search engines not to index the site). Netlify site `rococo-chaja-af58c8` deploys `site/` automatically from GitHub `kabirsachdeva/Mink-` (branch `main`), so commit and push:
   ```
   git add -A && git commit -m "Dashboard refresh <date>" && git push
   ```
   The repo is **public** (Kabir's choice, 3 Dec 2026) and the Netlify link is unlisted with no password. Never commit POS CSVs or anything with customer phone numbers (`.gitignore` blocks `*.csv`). If the push is blocked in this session, ask Kabir to run `git push` in PowerShell from the repo folder. Live link: https://rococo-chaja-af58c8.netlify.app (about 30 seconds after the push).

7. **Report in chat (short, founder-grade):**
   - The Overview headline (week gross, WoW, like-for-like, last month CM2 and kiosks positive).
   - What changed since the previous build: compare `data/dashboard-data.json` with the last archive (new kiosks, kiosks that flipped CM2 sign, new alerts).
   - The top 2 or 3 "Needs your attention" items.
   - Every `WARN:` line in plain words, with the cheapest fix.
   - Link the file: [dashboard.html](my-work/growth-analyst/dashboard.html).

## Fixing data

- Kiosk ASM, sq ft, city or region: edit `pipeline/kiosk_master.xlsx` (close it in Excel before refreshing).
- Kiosk P&L tab metrics: Vintage (full months open), CM2 % (CM2 ÷ net), Misc (logistics + electricity + billing, expandable), Sales/sq ft annual (net per month ÷ sq ft × 12), averages not medians everywhere.
- New POS login, wrong city, new competitor: edit `pipeline/store_master.json` (`pos_to_mis`, `city`, `competitors`, exclusion lists). Re-run.
- A kiosk shows "no cost data": its costs aren't in the MIS yet. Ask Kabir for rent and staff, or wait for the next MIS.
- CM1 is a flat 55% (MIS rule). The page has a 53% toggle for the true brand blend. Don't change the default without Kabir.

## Rules

- CLAUDE.md voice and compliance rules apply to any text you add to the page.
- Never put customer phone numbers or names in the page or the chat. The pipeline only outputs aggregates.
- Don't edit `dashboard.html` by hand; change `pipeline/template.html` or `refresh.py` and re-run, so the next refresh keeps the change.
- The "Fix first: GST on discounted bills" card (Insights) and the bill card (Repeat & WhatsApp) live in `pipeline/template.html`. Update or remove them there when Massist CRM fixes the bill.
- The `growth-analyst` skill also writes `dashboard.html`. If it runs, re-run this pipeline afterwards, or point growth-analyst at a different file.
