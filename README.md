# Retail Sales and Customer Retention | Power BI

**How did sales grow when customers placed fewer orders?**

A UK online gift retailer received **670 fewer orders** in January to November 2011 than in the same months of 2010. Yet net merchandise sales grew by **£184,250**. The average order rose from **£477 to £510**, enough to cover both the drop in orders and the increase in credits.

This four-page Power BI report explores where sales changed, how cancellations affected the numbers, and which customers bought again. **Loom** is the fictional name used in the dashboard. The transactions come from a real retailer in the [UCI Online Retail II dataset](https://doi.org/10.24432/C5CG6D).

[Executive summary (PDF)](docs/Executive.pdf) · [Power BI opening guide](powerbi/START_HERE.md) · [Interactive browser preview](previews/Loom.html) · [Full analysis](docs/Analysis.md)

![Sales overview showing monthly sales, changes by market and sales with and without a customer ID](previews/page1.png)

*The images come from the interactive HTML companion. Download the HTML file and open it locally to try the filters without Power BI.*

## Reading the first page

On the Trading page, **“What drove net sales?”** asks what explains the difference between the two years. Net sales here means the value of merchandise sold less credits recorded in the same period. Credits include cancellations and reversals. The data does not include costs, so the report cannot tell us whether profit rose.

| January to November | 2010 | 2011 | Change |
|---|---:|---:|---:|
| Orders | 18,077 | 17,407 | −3.71% |
| Average order before credits | £477.28 | £510.01 | +6.86% |
| Gross merchandise sales | £8,627,810.53 | £8,877,678.99 | +£249,868.46 |
| Credits deducted | £221,370.88 | £286,989.56 | +£65,618.68 |
| **Net merchandise sales** | **£8,406,439.65** | **£8,590,689.43** | **+£184,249.78 (+2.19%)** |

The monthly chart shows **when** sales changed. April fell by about £156,000, while September gained £169,000. The market chart shows **where** the change occurred. Australia added £106,676, while Ireland lost £81,105. These are two views of the same change, so their contributions should never be added together.

The table at the bottom shows **which sales can be linked to customers**. Sales with a customer ID fell by £66,105.38. Sales without one rose by £250,355.16. Before concluding that the retailer won new customers, management should check whether the way it recorded customer IDs changed.

## Explore all four pages

| Dashboard page | Question | What to look for |
|---|---|---|
| [1. Trading](previews/page1.png) | How did the business sell more with fewer orders? | Compare order size, monthly sales, market changes and customer ID coverage. |
| [2. Credits](previews/page2.png) | Did cancellations become more costly? | A £77,183.60 sale was reversed within 16 minutes. Excluding both entries lowers the 2011 credit rate from 3.23% to 2.38% without changing net sales. |
| [3. Repeat buying](previews/page3.png) | Who bought again between April and June? | Of 1,774 identified buyers in January to March 2011, 1,040 returned in the next quarter. That is a 58.62% repeat rate. |
| [4. Model review](previews/page4.png) | How well did the model predict a second-quarter purchase? | Compare predicted and actual rates for each group. Only 20 buyers were in the lowest probability group, so its result is uncertain. |

**Try a customer segment.** Open Repeat buying and select **1 day** under **Depth**. This means the customer bought on one distinct day in the first quarter. They may have placed several orders that day. Of 1,181 such buyers, 552 bought again in the next quarter (46.74%). Among buyers active on three or more days, 250 of 276 returned (90.58%). The dark decision notes always describe the full sample, even when filters change.

**What should the retailer do?** Check how customer IDs and large credits were recorded. Then test a reminder with a randomly selected group of eligible one-day buyers and compare them with a group receiving no reminder. Track repeat purchases, campaign costs and opt-outs. The historic data alone cannot establish whether a reminder would work.

## Open the project

1. Download the complete repository using **Code → Download ZIP** and extract it, or clone it with Git.
2. On Windows, open [Loom.pbip](powerbi/Loom.pbip) in Power BI Desktop. Keep the two neighbouring project folders in place.
3. Select **Home → Refresh**. The report contains a fixed, aggregated snapshot. No external credentials or Python installation are needed to view it.
4. Start on **Trading** with both filters set to **All**. The expected net sales figure is **£8,590,689.43**. Choose **UK** and **Nov** to see **£1,264,300.58**.

## How the analysis works

- **Python and pandas** checked 1,067,371 invoice lines across two worksheets. The sheets shared 22,523 records. The pipeline counted that overlap once and compared January to November because the last December was incomplete. The final analysis covers 920,749 merchandise lines, including credits.
- **SQLite** independently checked sales, credits and invoice counts across 214 combinations of year, month, market and customer ID status. A separate query verified repeat purchases by number of shopping days.
- **Power Query and DAX** load eight tables and calculate 31 measures. The sales and repeat-purchase tables share a market filter. Sales include purchases without IDs, while repeat rates use identified buyers only.
- **Scikit-learn** fitted logistic regression on 2010 buyers and tested it on 2011 buyers. Its ROC AUC was 0.721 versus 0.672 for a simple purchase-frequency rule. The model was better at ranking buyers by likelihood of returning. It cannot identify who would change their behaviour after receiving an offer.

<details>
<summary>Data model, source code and validation</summary>

![Model diagram showing separate trading and cohort tables linked to a shared market lookup](docs/Model.png)

| Resource | Contents |
|---|---|
| [Power BI project](powerbi/) | Editable report, semantic model and theme |
| [Data preparation](scripts/analyse.py) and [SQL checks](analysis/) | Cleaning, reconciliation, model training and results |
| [Data dictionary](docs/Dictionary.md) and [audit](docs/Engineering.md) | Definitions, data quality and exclusions |
| [KPI catalogue](docs/KPIs.md) and [DAX](docs/measures.dax) | Formulas and expected values |
| [Model evaluation](analysis/model.csv) and [calibration](analysis/calibration.csv) | Benchmark scores and observed repeat rates |
| [Test record](tests/Review.md) | Local checks and remaining Power BI validation |

Python and SQL results agree. The Model review totals were also confirmed in Power BI Desktop. Full testing of all native pages and filter combinations remains open.

</details>

<details>
<summary>Rebuild from the original UCI workbook</summary>

Use Python 3.12 in a virtual environment at the repository root. The first run downloads the public workbook and Chromium.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python run.py
```

The runner verifies the archive checksum, prepares the aggregate tables, trains the model, regenerates the Power BI definitions and tests the browser companion. Rebuilding replaces generated files, so save any report edits first. See the [validation instructions](tests/Review.md) for additional schema and parser checks.

</details>

## Source and scope

Adapted from Daqing Chen (2012), [Online Retail II](https://doi.org/10.24432/C5CG6D), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The repository includes aggregated data and excludes raw customer and invoice identifiers. See [licensing and reuse](LICENSE.md).

This is a historical portfolio case. This is a demonstration of analytical skills using past retail transactions, rather than a live business engagement. No campaign was run and no financial benefit is claimed.
