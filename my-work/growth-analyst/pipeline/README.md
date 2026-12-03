# Dashboard pipeline

Builds `../dashboard.html` for All Scents, All Shades and All Bling kiosks.

```
PYTHONIOENCODING=utf-8 python -W ignore refresh.py            # newest files in Downloads
PYTHONIOENCODING=utf-8 python -W ignore refresh.py --site X   # also use a site Export Excel
```

| File | What it is |
|---|---|
| `refresh.py` | Reads MIS + POS CSV + All Shades MIS (+ site export), computes everything, writes `../dashboard.html` and `../data/dashboard-data.json`, archives the old page |
| `../../<teammate>/*.md` | **Your team tabs** (Chief of Staff, Growth Analyst, Retention Manager, Market Analyst). Each tab shows a brief worked out live from the data on every refresh, plus that teammate's latest report: `captain/*-90-day-roadmap.md` (parsed into a tickable plan; ticks are saved per browser), `growth-analyst/*-brief.md`, `retention-manager/*-index.md` and its templates, `market-analyst/*-intel-report-v2.md`. Write a newer dated file and refresh to update a tab |
| `template.html` | The page design and all chart/table logic. Data is injected at `/*DATA*/null` |
| `store_master.json` | Exclusions, POS-login → MIS-name map, city/region, competitors. Edit this, not the code |
| `../kiosk-sizes.xlsx` | Kiosk floor sizes from the fit-out invoices, matched to dashboard kiosks (Exact / Probable / Missing). Sq ft from here is copied into `kiosk_master.xlsx` |
| `../../../all-shades/AllShades_Payouts.xlsx` | All Shades brand payout ledger. Add a row per payment (date, brand, amount, month, UTR); the Shades payouts tab shows owed, paid and due now. Brand share = 1 − our margin (store_master.json), on customer price incl. GST |
| `kiosk_master.xlsx` | One row per kiosk: City, Region, ASM, Sq ft, Opened. Fill ASM and Sq ft here; they drive the region/city/ASM filters and sales per sq ft. City and Region here override `store_master.json`. New kiosks are added automatically on refresh |
| `refresh-dashboard.SKILL.md` | The skill. Copy to `.claude/skills/refresh-dashboard/SKILL.md` |
| `legacy/` | The 2 Dec scripts the previous dashboard was built with (reference only) |

## Publishing

`refresh.py` also writes `/site` (dashboard + noindex rules). Netlify (`rococo-chaja-af58c8.netlify.app`) deploys `/site` from GitHub `kabirsachdeva/Mink-` on every push to `main`. The repo is public: never commit POS exports.
