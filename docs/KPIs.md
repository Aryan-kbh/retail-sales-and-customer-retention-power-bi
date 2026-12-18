# Metric register

All measures live in Metrics. The code names the inputs and dependent measures. Read money as GBP, rates as fractions before formatting and differences labelled pp as percentage points. Values below are calculated independently of Desktop. No DAX runtime results are available. See [filtered cases](../tests/expected.csv) for the comparison data, with sales in pence, basket in pounds and delta in pounds. The CSV inventory maps each reference below to a visual ID. Ratios divide totals in current context.

## Gross 2011

4 • Operational · Trading · Credits / tableEx

Positive merchandise lines in pounds. Assess sales volume before reversals. Higher generally supports growth. Check margin and mix.

```dax
Gross 2011 = CALCULATE(SUM('Trade'[Gross]), 'Calendar'[Year] = 2011)/100
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **8,877,678.99** · Desktop execution pending.

## Credits 2011

2 • Diagnostic · Trading · Credits / card, Credits / tableEx

Magnitude of negative merchandise lines in pounds. Investigate unusually large cancellations. Lower usually merits a positive reading after mix and volume checks.

```dax
Credits 2011 = CALCULATE(SUM('Trade'[Credits]), 'Calendar'[Year] = 2011)/100
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **286,989.56** · Desktop execution pending.

## Orders 2011

1 • Executive · Trading · Trading / card, Trading / tableEx

Distinct positive invoices. Plan order handling capacity. Higher generally supports growth. Check margin and mix.

```dax
Orders 2011 = CALCULATE(SUM('Trade'[Orders]), 'Calendar'[Year] = 2011)
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `#,0` · Expected unfiltered value **17,407** · Desktop execution pending.

## Net 2011

1 • Executive · Trading · Trading / card, Trading / lineChart, Trading / tableEx

Gross less credits in the posting period. Locate growth or contraction. Higher generally supports growth. Check margin and mix.

```dax
Net 2011 = [Gross 2011] - [Credits 2011]
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **8,590,689.43** · Desktop execution pending.

## Credit rate 2011

2 • Diagnostic · Quality · Credits / card, Credits / lineChart, Credits / tableEx

Credits divided by gross sales. Compare reversal intensity with the same months. Lower usually merits a positive reading after mix and volume checks.

```dax
Credit rate 2011 = DIVIDE([Credits 2011], [Gross 2011])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.03232709** · Desktop execution pending.

## Basket 2011

1 • Executive · Trading · Trading / card

Gross pounds per positive invoice. Distinguish changes in order size from volume. Higher generally supports growth. Check margin and mix.

```dax
Basket 2011 = DIVIDE([Gross 2011], [Orders 2011])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **510.00626127** · Desktop execution pending.

## Gross 2010

4 • Operational · Trading · Model helper or optional diagnostic

Positive merchandise lines in pounds. Assess sales volume before reversals. Higher generally supports growth. Check margin and mix.

```dax
Gross 2010 = CALCULATE(SUM('Trade'[Gross]), 'Calendar'[Year] = 2010)/100
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **8,627,810.53** · Desktop execution pending.

## Credits 2010

4 • Operational · Trading · Model helper or optional diagnostic

Magnitude of negative merchandise lines in pounds. Investigate unusually large cancellations. Lower usually merits a positive reading after mix and volume checks.

```dax
Credits 2010 = CALCULATE(SUM('Trade'[Credits]), 'Calendar'[Year] = 2010)/100
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **221,370.88** · Desktop execution pending.

## Orders 2010

4 • Operational · Trading · Model helper or optional diagnostic

Distinct positive invoices. Plan order handling capacity. Higher generally supports growth. Check margin and mix.

```dax
Orders 2010 = CALCULATE(SUM('Trade'[Orders]), 'Calendar'[Year] = 2010)
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `#,0` · Expected unfiltered value **18,077** · Desktop execution pending.

## Net 2010

4 • Operational · Trading · Trading / lineChart, Trading / tableEx

Gross less credits in the posting period. Locate growth or contraction. Higher generally supports growth. Check margin and mix.

```dax
Net 2010 = [Gross 2010] - [Credits 2010]
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **8,406,439.65** · Desktop execution pending.

## Credit rate 2010

2 • Diagnostic · Quality · Credits / card

Credits divided by gross sales. Compare reversal intensity with the same months. Lower usually merits a positive reading after mix and volume checks.

```dax
Credit rate 2010 = DIVIDE([Credits 2010], [Gross 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.02565783** · Desktop execution pending.

## Basket 2010

4 • Operational · Trading · Model helper or optional diagnostic

Gross pounds per positive invoice. Distinguish changes in order size from volume. Higher generally supports growth. Check margin and mix.

```dax
Basket 2010 = DIVIDE([Gross 2010], [Orders 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **477.28110472** · Desktop execution pending.

## Net change

3 • Analytical · Growth · Trading / clusteredBarChart, Trading / tableEx

Change in comparable net sales. Rank market contributions by pounds. Higher generally supports growth. Check margin and mix.

```dax
Net change = IF(NOT ISBLANK([Net 2011]) || NOT ISBLANK([Net 2010]), [Net 2011] - [Net 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **184,249.78** · Desktop execution pending.

## Net growth

1 • Executive · Growth · Trading / card, Trading / tableEx

Relative change from 2010. Compare growth across markets with different scale. Higher generally supports growth. Check margin and mix.

```dax
Net growth = DIVIDE([Net change], [Net 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `+0.00%;-0.00%;0.00%` · Expected unfiltered value **0.02191769** · Desktop execution pending.

## Order growth

3 • Analytical · Growth · Model helper or optional diagnostic

Relative change in positive invoices. Review order demand. Higher generally supports growth. Check margin and mix.

```dax
Order growth = DIVIDE([Orders 2011] - [Orders 2010], [Orders 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `+0.00%;-0.00%;0.00%` · Expected unfiltered value **-0.03706367** · Desktop execution pending.

## Basket growth

3 • Analytical · Growth · Model helper or optional diagnostic

Change in gross value per positive invoice. Check price or mix before inferring performance. Higher generally supports growth. Check margin and mix.

```dax
Basket growth = DIVIDE([Basket 2011] - [Basket 2010], [Basket 2010])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `+0.00%;-0.00%;0.00%` · Expected unfiltered value **0.06856579** · Desktop execution pending.

## Reversal

4 • Operational · Quality · Credits / tableEx

Value of the January offsetting credit in scope. Trace the exception before changing policy. Context only. Review sample size and composition.

```dax
Reversal = CALCULATE(SUM('Trade'[Pair]), 'Calendar'[Year] = 2011)/100
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `£#,0.00;(£#,0.00);£0.00` · Expected unfiltered value **77,183.6** · Desktop execution pending.

## Adjusted rate

2 • Diagnostic · Quality · Credits / card, Credits / lineChart, Credits / tableEx

Sensitivity excluding both legs of a matched reversal. Separate a single event from the wider credit trend. Lower usually merits a positive reading after mix and volume checks.

```dax
Adjusted rate = DIVIDE([Credits 2011] - [Reversal], [Gross 2011] - [Reversal])
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.02384024** · Desktop execution pending.

## Rate shift

4 • Operational · Quality · Credits / clusteredBarChart

Change in credit rate in percentage points. Review markets with large movements. Lower usually merits a positive reading after mix and volume checks.

```dax
Rate shift = IF(NOT ISBLANK([Credit rate 2011]) && NOT ISBLANK([Credit rate 2010]), 100*([Credit rate 2011] - [Credit rate 2010]))
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `+0.00" pp";-0.00" pp";0.00" pp"` · Expected unfiltered value **0.66692655** · Desktop execution pending.

## Q1 buyers

2 • Diagnostic · Cohort · Repeat buying / card, Repeat buying / tableEx, Model review / card, Model review / clusteredBarChart, Model review / tableEx

Identified Q1 2011 buyers • Size the eligible population. Size the eligible population. Context only. Review sample size and composition.

```dax
Q1 buyers = SUM('Cohort'[Buyers])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `#,0` · Expected unfiltered value **1,774** · Desktop execution pending.

## Q2 buyers

2 • Diagnostic · Cohort · Repeat buying / card, Repeat buying / tableEx, Model review / tableEx

Identified Q1 2011 buyers • Count buyers with any April to June purchase. Count buyers with any April to June purchase. Higher signals more observed returns to purchase.

```dax
Q2 buyers = SUM('Cohort'[Events])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `#,0` · Expected unfiltered value **1,040** · Desktop execution pending.

## By May

3 • Analytical · Cohort · Model helper or optional diagnostic

Identified Q1 2011 buyers • Check shorter follow-up. Check shorter follow-up. Context only. Review sample size and composition.

```dax
By May = SUM('Cohort'[Brief])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `#,0` · Expected unfiltered value **861** · Desktop execution pending.

## By September

3 • Analytical · Cohort · Model helper or optional diagnostic

Identified Q1 2011 buyers • Check longer follow-up. Check longer follow-up. Context only. Review sample size and composition.

```dax
By September = SUM('Cohort'[Long])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `#,0` · Expected unfiltered value **1,275** · Desktop execution pending.

## Repeat rate

2 • Diagnostic · Cohort · Repeat buying / card, Repeat buying / clusteredColumnChart, Repeat buying / tableEx, Model review / card, Model review / clusteredColumnChart, Model review / tableEx

Measure return in the next quarter as a share of the Q1 base. Measure return in the next quarter. Higher signals more observed returns to purchase.

```dax
Repeat rate = DIVIDE([Q2 buyers], [Q1 buyers])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.58624577** · Desktop execution pending.

## Two months

3 • Analytical · Cohort · Repeat buying / clusteredColumnChart, Repeat buying / tableEx

Assess a shorter contact window as a share of the Q1 base. Assess a shorter contact window. Higher signals more observed returns to purchase.

```dax
Two months = DIVIDE([By May], [Q1 buyers])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.48534386** · Desktop execution pending.

## Six months

3 • Analytical · Cohort · Repeat buying / clusteredColumnChart, Repeat buying / tableEx

Test sensitivity to slow purchase cycles as a share of the Q1 base. Test sensitivity to slow purchase cycles. Higher signals more observed returns to purchase.

```dax
Six months = DIVIDE([By September], [Q1 buyers])
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.71871477** · Desktop execution pending.

## No repeat

2 • Diagnostic · Cohort · Repeat buying / card, Repeat buying / clusteredBarChart

Q1 buyers with no Q2 purchase. Size an experiment without calling this churn. Lower usually merits a positive reading after mix and volume checks.

```dax
No repeat = [Q1 buyers] - [Q2 buyers]
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `#,0` · Expected unfiltered value **734** · Desktop execution pending.

## Predicted rate

2 • Diagnostic · Model · Model review / card, Model review / clusteredColumnChart, Model review / tableEx

Buyer-weighted average of estimated Q2 probabilities. Compare with realized repeat by band. Context only. Review sample size and composition.

```dax
Predicted rate = DIVIDE(SUM('Cohort'[Predicted]), [Q1 buyers]*1000000)
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `0.00%;-0.00%;0.00%` · Expected unfiltered value **0.60044686** · Desktop execution pending.

## Calibration gap

2 • Diagnostic · Model · Model review / card, Model review / tableEx

Actual minus predicted in percentage points. Detect overprediction or underprediction. Closer to zero signals better aggregate calibration.

```dax
Calibration gap = IF([Q1 buyers] > 0, 100*([Repeat rate] - [Predicted rate]))
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `+0.00" pp";-0.00" pp";0.00" pp"` · Expected unfiltered value **-1.42010913** · Desktop execution pending.

## Evidence

3 • Analytical · Model · Model helper or optional diagnostic

Flags cells with under 30 buyers as a caution. Avoid decisions based on thin groups. Context only. Review sample size and composition.

```dax
Evidence = SWITCH(TRUE(), ISBLANK([Q1 buyers]), "No data", [Q1 buyers] < 30, "Small base", "Review gap")
```

Fixed Q1 2011 cohort. Market is the first observed Q1 market. Depth and score band narrow the denominator. Month and identity do not filter this fact. Empty bases yield blank rates. Treat groups under 30 with caution.

Format `text` · Expected unfiltered value **Review gap** · Desktop execution pending.

## Trading cue

4 • Operational · Context · Model helper or optional diagnostic

Net movement and order comparison for selection. Check whether volume is supporting growth. Context only. Review sample size and composition.

```dax
Trading cue = IF(ISBLANK([Net change]), "No comparable activity", IF([Net change] >= 0, "Net gain   +", "Net decline   -") & FORMAT(ABS([Net change]), "£#,0.00") & "    |    Order growth   " & FORMAT([Order growth], "+0.0%;-0.0%;0.0%"))
```

Fixed reporting years retain month, market and customer ID coverage. Compare the same months in 2010 and 2011. December has no eligible data. Missing bases yield blank ratios. A one-sided sales change treats the absent side as zero.

Format `text` · Expected unfiltered value **Net gain   +£184,249.78    |    Order growth   -3.7%** · Desktop execution pending.
