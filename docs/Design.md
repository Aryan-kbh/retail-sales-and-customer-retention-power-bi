# Visual and interaction specification

The [inventory](visuals.csv) gives every visual ID, exact box, binding, role, sort, colour and purpose. Match the ID to Loom.Report/definition/pages/{page}/visuals/{id}/visual.json. The 1600 × 900 grid has 32 px outer margins, 16 px gutters, four 372 px KPI slots, a 900/620 analysis split and a 1010/510 detail split. Read from the business question and scope to four measures, the principal explanation, the breakdown and the reconciliation. Dark notes always describe the full sample.

- Trading uses monthly lines for matched periods, a ranked market delta to preserve sign, then the identity table to reconcile the gain. Credits uses the same month axis to isolate January, then shifts by market and the pairing calculation.
- Repeat buying compares three horizons in chronological order across purchase-day bands. The Q2 rate is the middle series. The adjacent chart sizes the pool without a Q2 purchase. Model review puts probabilities side by side and counts on their own scale so a small band cannot look as persuasive as a large one.
- The preview is a separate implementation. It uses short signed labels, different marker shapes, a dashed prior line and diverging bar colours. Native PBIR relies on the theme, series legends, positions, numeric signs, tables and built-in tooltips. Native hover, label density, exact line treatment and card fit depend on Desktop. There are no custom visual packages, bookmark states, report-page tooltips, drill-through pages or hidden panels. A detail table and ordinary chart selection cover the intended investigations.

## Interaction contract

| Purpose and user action | Implementation | Responds / stays fixed | Reset and acceptance |
|---|---|---|---|
| Keep market context between questions | Market dropdown, sync group AllMarkets with field and filter changes | All data visuals on all four pages. Notes and headings stay fixed | Clear the slicer. UK on Trading should give £7,209,019.25. |
| Match calendar months | Month dropdown on Trading and Credits, group Month, year fixed in DAX | Both trading pages. Cohorts stay fixed | Eraser restores Jan–Nov. UK and Nov yields £1,264,300.58 net. |
| Compare purchase frequency | Depth dropdown synced on pages 3 and 4 | Cohort cards, charts and tables only | Clear Depth. One day gives 1,181 buyers and 629 without Q2 activity. |
| Inspect a mark or group | Page visualInteractions use DataFilter from charts and table to other data visuals | Same page, excluding the source, slicers, navigation and fixed text | Click blank canvas or reselect. Lowest probability band gives 20 buyers. |
| Read exact values | Native category and projected measures on hover, detailed table below | Hover does not change totals | Move pointer away. Compare January with the sensitivity table. |
| Navigate or start again | pageNavigator plus native tabs. HTML has a separate clear button and chart focus | Synced slicers persist across pages. Static notes stay unchanged | Ctrl+click in Desktop edit mode. Clear market, month and depth where applicable. |

## Design tokens

Segoe UI regular and Semibold. Page heading 24 pt, brand 16, card figure 26, visual title 13, note heading 18, note body 14, navigation 12, table 11 and axes 10–11. Flat square panels, no shadows or decorative icons. One-pixel separators. The first card has the strongest contrast. Pound amounts and rates use two decimals, order counts use thousands separators, pp means percentage points. Month labels use English abbreviations.

| Use | HEX |
|---|---|
| Page / visual | #EDF2F3 / #FFFFFF |
| Primary brand, headings and main text | #102F45 |
| Secondary brand, selections, positive | #006862 |
| Secondary and muted text, neutral | #526677 |
| Series and accents | #006862, #37608F, #984419 |
| Negative cue in preview | #984419 with minus and axis position |
| Lines / table header | #DFE8EB / #E4EEF0 |
| Hover / selected text / note kicker | #D8E9E9 / #FFFFFF / #A9DDDA |

[Contrast checks](Contrast.md) cover normal and simulated vision. Series have similar brightness, so use labels, order and the table for exact comparison. Screen-reader order, zoom and keyboard handling still need native review.
