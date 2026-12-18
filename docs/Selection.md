# Choosing a commercial case

Research snapshot, 18 December 2026. All six files were downloaded without payment or a login by HTTPS GET with redirects followed. Dimensions below come from local inspection of the files. Scoring, effort, suggested pages, potential issues outside the chosen workbook and hiring value are judgments. Links are the retrieval endpoints tested for this study. Access and licence terms may change.

## Weighted comparison

Ratings range from 0 to 10. Multiply each by the weight shown and divide the sum by 10. Commercial fit and executive decisions together account for 40 points. Feasibility reflects rights and reproducibility as well as file access.

| Candidate | Business 20 | KPI 20 | Depth 15 | Richness 10 | Time 10 | Model 10 | Originality 5 | ML 5 | Access 5 | /100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Online Retail II |10|10|10|8|9|10|6|9|10|94.5|
| Brazilian E-Commerce |10|9|9|9|8|10|7|9|6|89.5|
| Bike Sharing |8|8|8|8|10|7|6|9|10|81.5|
| Bank Marketing |9|7|8|8|4|6|5|9|10|74|
| Appliances Energy Prediction |6|6|8|8|6|5|7|9|10|68|
| Financial Sample |8|8|5|6|6|6|2|3|7|63.5|

### 1. [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) · [ZIP](https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip)

Daqing Chen via UCI, UK giftware retailer. Two sheets, 525,461 and 541,910 rows × 8, 1 Dec 2009 to 9 Dec 2011. Buyer, invoice, item, time, units, price and country allow trade and repeat-purchase facts to share a market dimension. A director can separate genuine trading changes from identity coverage and cancellations, then decide whether a repeat campaign deserves a pilot. Net sales, basket, credit intensity and repurchase feed the four pages. Historical overlap, missing IDs and no costs reduce quality. CC BY 4.0 with attribution. Medium to high effort. A known dataset earns its place through the reversal sensitivity, cohort linkage and future-period validation. Sales alone would make this a generic example.

### 2. [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · [ZIP](https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce)

Olist via Kaggle. Nine CSVs with purchase timestamps 4 Sep 2016 to 17 Oct 2018. Orders 99,441 × 8, items 112,650 × 7, payments 103,886 × 5, reviews 99,224 × 7, customers 99,441 × 5, sellers 3,095 × 4, products 32,951 × 9, geography 1,000,163 × 5, translation 71 × 2. Promised and actual dates, freight and reviews support an on-time dashboard, seller exceptions and late delivery prediction. Excellent multi-fact challenge. Joining several child tables directly can multiply sales. Review selection effects and sparse boundary months need attention. High effort and strong logistics hiring signal. [Secondary licensing evidence](https://github.com/profadept/olist-brazilian-ecommerce/blob/main/SOURCE.md) reports CC BY-NC-SA 4.0. Confirm provider terms before reuse. No Olist content is distributed. Less straightforward for a public customer portfolio than UCI.

### 3. [Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) · [ZIP](https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip)

Hadi Fanaee-T, Capital Bikeshare via UCI. Two tables, 17,379 × 17 hourly and 731 × 16 daily, 1 Jan 2011 to 31 Dec 2012. Use the actual hourly count over UCI's 17,389 headline. Forecast hourly rentals by weather, workday and season for staffing. Overview, peak demand and forecast error pages could track volume, casual mix and MAE. Calendar and weather dimensions, one hourly fact, daily totals as controls. Missing hours need interpretation. Excellent seasonal coverage and Danish mobility relevance, limited customer economics and no station stocks. Medium effort. CC BY 4.0.

### 4. [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) · [ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)

Moro and collaborators, Portuguese bank via UCI. Selected bank-additional-full.csv, 41,188 × 21, plus a 4,119-row sample in the nested archive. UCI reports May 2008 to Nov 2010. The archive also offers the older bank version, excluded from comparison. Campaign count, previous outcomes, subscription flag and contact type can inform contact prioritisation, conversion and precision at capacity. Funnel and propensity pages over campaign records and contact dimensions. Call duration leaks outcome information at targeting time. Calendar precision is limited and individual targeting requires governance. Medium effort, credible classification story but a weaker trend dashboard. CC BY 4.0.

### 5. [Appliances Energy Prediction](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction) · [ZIP](https://archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip)

Candanedo, Feldheim and Deramaix via UCI. Belgian residential sensor data, 19,735 × 29 in one file, 11 Jan to 27 May 2016. Appliance Wh, temperature, humidity and lights support peak-load scheduling, time-of-day intensity and forecast errors. Monitoring and anomalies pages with time and sensor dimensions. Correlated signals, random controls and only one building constrain generalisation. Medium effort, worthwhile for energy employers. Limited financial and segmentation options. CC BY 4.0.

### 6. [Financial Sample](https://learn.microsoft.com/en-us/power-bi/create-reports/sample-financial-download) · [Excel](https://go.microsoft.com/fwlink/?LinkID=521962)

Microsoft sample, 700 × 16, one sheet, Sep 2013 to Dec 2014 monthly dates. Sales, discounts, profit, units and country suit a margin review by product and segment. Overview and discount bridge over a dimensional sales fact. Clean narrative, easy execution, short history and aggregated rows. Trailing or leading spaces require normalisation. Limited defensible ML and familiar tutorial material lower differentiation. Free workbook, separate redistribution terms unconfirmed. Excluded from outputs.

## Danish roles reviewed

A small convenience sample of indexed job descriptions, accessed 18 December 2026. Availability at application time is unverified. These descriptions cannot estimate labour-market prevalence.

| Role | Observed emphasis | Portfolio response |
|---|---|---|
| [GN, student data analyst, Ballerup](https://jobbank.dk/en/job/3177920//) | Report maintenance, validation, semantic models, communicating with finance, optional Power Query and DAX | Explain the credit reversal to finance, then show SQL checks and the model. |
| [Heimstaden Bostad, Data & Analytics Student Assistant, Copenhagen](https://dk.linkedin.com/jobs/view/data-analytics-student-assistant-at-heimstaden-bostad-4494046054) | Practical Power BI, M/DAX, SQL or Python and business curiosity | Demonstrate one measure from line inputs through its visual. |
| [Fellowmind Denmark, Student Assistant](https://jobs.evolc.com/job/fellowmind-denmark-a-s-student-assistant-til-fellowmind-tw3d5) | SQL and familiarity with BI tooling | Explain grain and how joins can inflate counts. |

The choice to show a benchmark and an experiment proposal is editorial. None of these postings was used to claim a specific model is required. No company endorsement is implied.
