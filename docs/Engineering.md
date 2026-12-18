# Source contract and modelling decisions

## Acquisition

18 December 2026. HTTPS GET [UCI ZIP](https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip) via curl with redirects, then independent Python urllib retrieval. File online+retail+ii.zip contains online_retail_II.xlsx. SHA-256 of archive is 572e36277c2390fbfde10664750731e0a86f55e33470d91919085f0408e67bfb. The importer refuses drift. It reads the unmodified workbook with openpyxl, preserving identifier text and blank values. The scripts use local, freshly generated pickle files only. Do not load downloaded pickles. [Full column profile](../analysis/audit.csv) lists physical types, extremes, quantiles, distinct and missing counts. [Country counts](../analysis/geography.csv) and [value waterfall](../analysis/scope.csv) preserve the broader source context. [Dictionary](Dictionary.md) gives field meanings.

## Invoice audit

| Check | 2009–10 sheet | 2010–11 sheet | Decision |
|---|---:|---:|---|
| Lines × fields |525,461 × 8|541,910 × 8| Preserve both sheets |
| Date span |1 Dec 2009 to 9 Dec 2010|1 Dec 2010 to 9 Dec 2011| Match Jan–Nov only |
| Distinct invoices |28,816|25,900| Invoice repeats by item |
| Missing IDs |107,927|135,080| Label unlinked, exclude from repeat model |
| Missing descriptions |2,928|1,454| Use stock code for scope |
| Exact duplicates after first |6,865|5,268| Keep within sheet, no unique line number |
| Description whitespace |99,586|113,453| Do not join on descriptions |

The 1–9 December 2010 overlap has the same 22,523 line hashes with matching multiplicity in each sheet. Retain the later sheet for that range. From 1,044,848 remaining lines, remove 113,235 December rows across all years, 5,501 stock codes without five leading digits and 5,363 nonpositive-price rows in that order. The 920,749 included lines are 451,706 in 2010 and 469,043 in 2011. The SKU rule allows suffixes, omits postage, adjustments, fees and some genuine differently coded goods. It is an operational merchandise proxy. This prevents treating charges as products but precludes statutory revenue claims. Currency is GBP. Negative eligible quantities always have C-prefixed invoices. The 15,943 negative lines include reversals, so credits cannot be interpreted as physical returns.

Distinct timestamps sometimes share an invoice. All lines on eligible invoices agree on day, market, identity status and at most one buyer, which makes the aggregated order count additive. Total line value is converted to integer pence after checking exact cent precision. The audit keeps large values. Collapsing all identical eligible rows instead raises net growth to about 2.33% from 2.19%. Omitting lines above £10,000 in absolute value leaves a positive net change. The matched pair has equal and opposite value. See [sensitivity](../analysis/sensitivity.csv). Credit corrections may fall outside the observation window.

## Structure

- **Trade** contains 2,867 rows by day, market and linkage. **Cohort** contains 39 nonempty combinations of first Q1 market, purchase-day group and score band in 2011. One eligible ID enters one cell. Gross value per buyer and IDs are excluded from the model. Neither fact joins directly to the other.
- **Calendar** has 730 contiguous days, a unique date, year, quarter, month, day hierarchy and numeric month sort. December remains in the calendar to preserve complete years. There are no December facts. Selecting it alone in Desktop should give blank metrics. The HTML picker lists only trading months. The two-year comparison deliberately fixes year inside each measure. Do not add a competing date-range filter. A missing day is unknown rather than a claimed closure.
- **Market** groups UK, Ireland (EIRE), Netherlands, France, Germany, Australia and Other. These are reporting groups, not geocodable countries. Market refers to each invoice for trade and the first Q1 order for cohorts. **Identity** splits linked and unlinked lines. **Depth** and **Band** use explicit ordinal sort. **Metrics** holds calculations grouped by display folder. All six relationships are active, one-to-many, single-direction from dimension to fact. This avoids ambiguous paths and fact-to-fact multiplication.
- **Python** handles workbook checks, persistent row-level features, model training and aggregation. **SQLite** recomputes sales and distinct orders from eligible lines and day-group cohort results independently. Scope definitions are shared, so the SQL test cannot detect a flawed business rule. **Power Query** decodes each Base64 JSON array, names fields, and assigns types in en-GB. The portable snapshot eliminates drive paths. Queries are exported in [queries](queries). **DAX** calculates ratios and changes at query grain. No calculated columns are needed. A larger refreshable production source would move aggregates to governed tables and partition by date. This prototype has no live connection, RLS or scheduled refresh.
- The [DAX query](measures.dax) and [measure catalogue](KPIs.md) derive from the same definitions used in model.bim. The separately generated [expected values](../tests/measures.csv) use locally computed inputs. Compare those with native results before relying on the report. The compact model saves space at the cost of invoice-level drill-through. There is deliberately no person-level export.
