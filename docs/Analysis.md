# Commercial review | January to November 2011

Loom is a fictional management team for a historical UK giftware business selling directly and to wholesale customers. Its income comes from merchandise orders. The CFO needs to understand sales quality before approving more retention spend. Trading owns the market review, finance owns the credit reconciliation, and CRM owns any experiment. The dataset has no margin ledger or campaign history.

## Decision one | Reconcile customer identification before investing

Net merchandise sales rose from £8,406,439.65 to £8,590,689.43, up £184,249.78 or 2.19%. Orders fell 3.71% to 17,407 while gross basket rose 6.86% to £510.01. Larger invoices absorbed the volume decline. Unit mix, wholesale activity and price changes all remain plausible explanations. Gross basket includes orders that were later credited.

Unlinked sales gained £250,355.16. Identified sales lost £66,105.38. The unlinked share rose from 11.22% to 13.89%. A change in capture practice alone could move sales between these groups. Check monthly ID coverage against checkout and bulk-import logs before assigning credit to acquisition. Track both net sales and the share linked by value to prevent a mechanical improvement in one KPI from masking deterioration in another.

[Buyer bridge](../analysis/bridge.csv) splits the identified change by positive purchase activity in the two matching windows. 2,596 IDs active in both contributed £351,159.24 less. The 1,572 active in 2011 alone contributed a change of +£1,391,666.21, the 1,531 active in 2010 alone contributed −£1,106,391.42, and credit-only IDs contributed −£220.93. Credits can post in an otherwise inactive year. These classifications use hindsight and cannot establish acquisition or permanent loss.

## Decision two | Investigate corrections before tightening credit policy

Gross sales rose £249,868.46. Credits rose £65,618.68 to £286,989.56. A 74,215-unit line at £1.04 on 18 January 2011 at 10:01 was offset at 10:17. Both entries share the item, magnitude, date and market. Operational cause remains unknown. Credit intensity rose from 2.57% to 3.23%. Removing both legs in a sensitivity calculation gives £209,805.96 divided by £8,800,495.39, or 2.38%. Net is unchanged. This one pair exceeds the whole credit increase.

Finance should match the documents and sample large credits before changing customer terms. Keep the reported rate visible with the sensitivity to avoid hiding genuine returns. Monitor confirmed corrections, credit value and response time. No conclusive return reason is available.

## Decision three | Look beyond the average market

The UK contributed £7.21m of 2011 net sales but grew just £2,668.07. Australia gained £106,675.50, France £60,816.85 and Ireland lost £81,105.23. Other pools remaining locations. Review the largest accounts and freight costs before allocating expansion funds. Concentration makes a small number of invoices a plausible explanation. Country describes the buyer and does not prove shipment destination.

April lost £155,982.81 against the prior year. September gained £169,342.41. November was the largest month in both windows. Reconcile exceptional wholesale invoices and the trading calendar before extrapolating a seasonal pattern from two years. See [market](../analysis/market.csv), [monthly movements](../analysis/mon.csv) and [exploration plots](../analysis/exploration.png).

## Decision four | Test a reminder for occasional buyers

1,040 of 1,774 identified buyers active in Q1 2011 returned in Q2, or 58.62%. With follow-up through May the share is 48.53%, rising to 71.87% through September. Among those buying on one distinct Q1 day, 552 of 1,181 returned in Q2 (46.74%). Among buyers active on at least three days, 250 of 276 did (90.58%). Longer tenure and wholesale mix could explain the gap. A buyer can place several orders on one day.

Randomise eligible, contactable one-day buyers before Q2 in a comparable future cohort. Compare one reminder with business as usual, use intention-to-treat and track net margin after incentives, contacts and opt-outs. The 629 historical non-repeaters are known only after Q2. They cannot be selected in advance. A hypothetical 2 percentage point gain across all 1,181 buyers implies about 24 additional buyers under full rollout. It is an assumption. At this volume a half-and-half test is poorly powered for a two-point lift. At 5% two-sided significance and 80% power, the normal approximation gives about 8.1 points detectable, using 2.8 × sqrt(2 × 0.467 × 0.533 / 590). Pool multiple cohorts or test a larger effect before drawing conclusions.

| Priority | Owner and action | Potential benefit | Effort / confidence / timing | Main guardrail |
|---|---|---|---|---|
| 1 | Finance, verify the reversal | Avoid a policy change based on one posting | Low / high arithmetic confidence / now | Preserve the gross ledger |
| 2 | Data operations, audit missing IDs | More reliable attribution of £1.19m in sales | Medium / high evidence of missingness / this month | No inferred identities |
| 3 | Trading, review Ireland and Australia | Understand opposite swings worth £188k in absolute changes | Medium / cause uncertain / next review | Check contribution margin |
| 4 | CRM, pilot a reminder | Estimate incremental repeat and contribution | Medium / causal benefit unknown / after eligibility review | Holdout and opt-outs |

## Predictive test | Would scoring improve the choice?

The prediction date is 31 March. Target is any positive eligible purchase from 1 April to 30 June. Training uses 1,783 Q1 2010 buyers with a stratified random validation subset of 446 (seed 42). Each candidate standardises within the fitting fold. Select logistic regularisation by validation Brier score over C = 0.01, 0.1, 1, 10. The minimum, 0.21177 at C = 0.01, determined the refit on all 2010 records. The next year is a chronological test, never used for fitting. The purchase and non-purchase classes both have substantial support, so retain natural prevalence.

Features use only Q1 purchase days, days since last purchase, first-to-last span, log1p gross pounds, log1p distinct products and UK indicator. No buyer ID, target-window values or hindsight bridge categories enter X. The largest positive standardized coefficients were log value (+0.336), span (+0.293) and days (+0.241). Correlated features and selection prevent causal interpretations. A large positive posting that was cancelled can still affect these inputs.

| Test benchmark | ROC AUC | Average precision | Brier loss |
|---|---:|---:|---:|
| Prior-year base rate | 0.500 | 0.586 | 0.2431 |
| Prior-year rate by purchase-day group | 0.672 | 0.717 | 0.2133 |
| Frozen logistic model | 0.721 | 0.800 | 0.2096 |

Ranking improved more clearly than probability accuracy. Mean prediction was 60.04% against 58.62% observed. The paired test-buyer bootstrap (2,000 resamples) gives a 95% Brier reduction interval of roughly 0.00005 to 0.00758 against frequency alone. Its lower end is close to zero. This ignores retraining and year-to-year uncertainty. Of 1,774 test buyers, 831 also appear in the training cohort. Among the remaining 943 the model predicted 56.17% against 48.14% observed. The under-30% band had only 20 buyers, nine of whom returned. Use the segmented experiment first. A ranking model estimates purchase propensity and cannot determine who is persuaded by a reminder.

[Validation and test metrics](../analysis/model.csv) · [Coefficients](../analysis/coefficients.csv) · [Calibration](../analysis/calibration.csv) · [Horizon sensitivity](../analysis/depth.csv). All figures describe historical activity. No campaign, realised ROI, CLV or future revenue is claimed.
