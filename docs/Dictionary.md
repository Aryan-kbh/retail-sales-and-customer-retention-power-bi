# Data dictionary

## Raw workbook

Both sheets contain invoice lines. A composite of sheet and row position identifies a source row.

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Invoice | text | Invoice reference | C… | Count orders or credits | Repeats across lines |
| StockCode | text | Stock identifier | 23166 | Scope merchandise | Special codes, one padded value |
| Description | text | Product label | WHITE HANGING HEART T-LIGHT HOLDER | QA only | Missing and padded values |
| Quantity | integer | Signed units | -74215 | Extend line value | Large reversals |
| InvoiceDate | timestamp | Invoice posting time | 2011-01-18 10:17 | Date and recency | Multiple times per invoice possible |
| Price | decimal | GBP per unit | 1.04 | Value | Negative and zero prices outside scope |
| Customer ID | text | Buyer identifier | missing | Link purchases | Incomplete, values withheld |
| Country | text | Buyer country | United Kingdom | Market | Includes unspecified labels |

## Band · 4 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Band | text | Predicted repeat probability interval | Under 30% | Calibration | Small cells |
| Position | integer | Ordinal | 1 | Sorting | Fixed categories |

## Calendar · 730 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Date | date | Calendar day | 2010-01-01 | Chronology | December outside scope |
| DateKey | integer | YYYYMMDD | 20100101 | Join calendar | Posting date only |
| Year | integer | Gregorian year | 2010 | Comparison | Fixed years |
| MonthNo | integer | Month number | 1 | Sort month | 1 to 12 |
| Month | text | Short month | Jan | Selection | Sort numerically |
| Quarter | text | Calendar quarter | Q1 | Hierarchy | Q4 partial |

## Cohort · 39 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Market | text | Market group | Australia | Geography | Other pools smaller markets |
| Depth | text | Distinct Q1 purchase days, banded | 1 day | Frequency | Three or more combined |
| Band | text | Predicted repeat probability interval | 30 to <50% | Calibration | Small cells |
| Buyers | integer | Eligible Q1 buyers | 3 | Denominator | Identified only |
| Events | integer | Buyers purchasing in Q2 | 1 | Numerator | Any positive purchase |
| Predicted | integer | Sum of probabilities scaled by one million | 1290413 | Weighted mean | Rounded per buyer |
| Brief | integer | Repeaters by May end | 0 | Short horizon | Starts April |
| Long | integer | Repeaters by September end | 2 | Extended horizon | Starts April |

## Depth · 3 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Depth | text | Distinct Q1 purchase days, banded | 1 day | Frequency | Three or more combined |
| Position | integer | Ordinal | 1 | Sorting | Fixed categories |

## Identity · 2 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Identity | text | ID present or absent | Identified | Coverage | Unlinked sales stay in totals |
| Position | integer | Ordinal | 1 | Sorting | Fixed categories |

## Market · 7 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| Market | text | Market group | Australia | Geography | Other pools smaller markets |
| Position | integer | Ordinal | 1 | Sorting | Fixed categories |

## Trade · 2,867 rows

| Column | Type | Definition | Example | Purpose | Concern |
| --- | --- | --- | --- | --- | --- |
| DateKey | integer | YYYYMMDD | 20100104 | Join calendar | Posting date only |
| Market | text | Market group | Germany | Geography | Other pools smaller markets |
| Identity | text | ID present or absent | Identified | Coverage | Unlinked sales stay in totals |
| Gross | integer | Positive value in pence | 0 | Gross sales | Includes reversals |
| Credits | integer | Negative value magnitude in pence | 1629 | Credit intensity | Includes cancellations |
| Orders | integer | Positive invoices | 0 | Volume | Excludes credit invoices |
| Lines | integer | Eligible invoice lines | 3 | Audit scope | Repeated lines retained |
| Pair | integer | Magnitude of flagged credit in pence | 0 | Sensitivity | One matched event |

Metrics has a single hidden integer marker of 1, used only to host measures.
