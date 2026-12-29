# A Stock-Based Probabilistic Mass Appraisal Framework for the High Value Council Tax Surcharge in England

**Independent technical working paper — 29 December 2026.**  
Research demonstrator. Not an HMRC or Valuation Office publication, official valuation,
tax assessment, policy costing, or operational approval. AI-assisted research software.
All data used are public-source or derived aggregates; no confidential VOA information.

## Abstract

A sales-led assessment identifies transferred properties but does not directly identify
the much larger set of dwellings that have not changed hands. This paper develops an
aggregate probabilistic framework using existing Council Tax valuation bands, published
dwelling stock and geographically differentiated historical housing price indices.
It separately evaluates a sales-only price and classification model, explores selection
bias and alternative high-value distributions, and considers professional review
capacity and an independent probability-sampling design. The central scenario
produces about 223 thousand potential candidates, but the results are highly
sensitive to appreciation assumptions and are not calibrated stock-level predictions.
The methodology supports research and evidence prioritisation, not individual
liability or a recommendation to exclude a property. Real EPC-linked validation and
independent representative valuations are outstanding.

## 1. Policy and research question

The government's October 2026 policy paper describes HVCTS for English residential
properties valued at £2m or more, with first charges from April 2028. Its four base
annual rates are £2,500, £3,500, £5,000 and £7,500, with value thresholds at £2m,
£2.5m, £3.5m and £5m. The December 2026 banding guidance describes comparable
sales and physical characteristics as valuation evidence, including comparables
where a property has not sold. [1,2]

The research problem is not to reproduce a set of official assessments. It is to
investigate how aggregate evidence could narrow the search population and quantify
the trade-offs, while avoiding the inference that a sales sample is the dwelling
population. Three questions motivate this work:

1. What scale and geographic distribution of potential candidates follows from
   alternative assumptions about the evolution of the 1991 value distribution?
2. How do statistical detection quality and professional review workload interact?
3. What evidence would be required to establish actual dwelling-stock accuracy?

The analysis is cross-sectional at a March 2026 stock snapshot and an April 2026
valuation reference. Different property characteristics, changes to the stock,
statutory exemptions, discounts, premiums and future ownership are not estimated.

## 2. Data, coverage and lineage

| Evidence | Coverage |
| --- | --- |
| Published English stock | 25,945,040 |
| Stock with HPI | 25,943,870 |
| Authorities with HPI | 295 / 296 |
| Curated sales records | 1,007,639 |
| Indexed distinct address proxies | 753,323 |
| Indexed proxies at or above £2m | 10,900 |
| Sales experiment train / calibration / holdout | 32,938 / 4,471 / 4,270 |
| Real EPC matches used in sales experiment | 0 |

The national stock table (CTSOP1.0) uses England's 296 published local authorities,
joined by ONS codes. The Isles of Scilly lack the required local HPI endpoints and
are withheld rather than treated as having no eligible dwellings. Official counts
are independently rounded; a suppressed cell (one to four dwellings) is represented
by its midpoint 2.5 solely for scenario arithmetic. Band-cell totals and independently
rounded authority totals can differ. [3]

The pinned UK HPI April 2026 vintage supplies the price reference. The sale evidence
is the December 28 curated 106-authority snapshot used in the reconciliation
experiment, not the national dwelling frame. Standard sales are deduplicated by
exact postcode/address proxy and most recent qualifying pre-reference transfer;
ambiguous proxies and incomplete records are excluded from the indexed screen.
An address proxy is not a confirmed UPRN. Recorded post-April transfers are not
indexed to April through the pinned series. [4,5]

The separate sales-model validation uses the eight priority study areas and
chronological address-disjoint cohorts. Its training, calibration and holdout
counts differ from the broad sales screen because its inclusion rules and time
windows differ. Comparisons between these samples must not be conflated.
The official domestic EPC service requires authorised access and applicable
licence compliance; raw or restricted address-level evidence must remain off Git.
No real EPC extract was used. [6]

## 3. Probabilistic stock model

Let N(d,b) denote dwelling stock in district d and existing Council Tax band b.
The English band boundaries (in thousands of 1991 pounds) for A through H are
0–40, 40–52, 52–68, 68–88, 88–120, 120–160, 160–320 and 320+.
These are historical valuation intervals, not observed individual market prices.

The chained appreciation multiplier is

    M(d) = [HPI(d, Apr2026) / HPI(d, Jan1995)]
           × [HPI(r, Jan1995) / HPI(r, Apr1991)].

Use the regional back-series where available and an explicitly labelled England
bridge otherwise. Index ratios are geographically differentiated; no CPI proxy
or extrapolation past the reference month is required. The bridge imposes a common
historic trajectory before 1995 within its region and cannot capture individual
property appreciation, alterations, lease terms or hyperlocal market differences.

For bands A–G, assume a uniform latent historical value X over the band's bounded
interval. For Band H, an upper limit is not invented: use a Pareto tail with minimum
£320,000, survival P(X > x) = (320000/x)^alpha above that threshold. A conditional
April 2026 value is V = X × M(d) × s × exp(e), with e normal of mean zero and
standard deviation sigma. The central scenario uses (s,alpha,sigma) =
(1,2,0.25); lower uses (0.8,3,0.20); upper uses (1.2,1.5,0.35). The zero log
residual implies a median, not mean, scale factor of one. None of these latent
distributions is estimated from linked representative stock values.

For each threshold t, numerically integrate P(V >= t) over midpoint historical
quantiles (256 nodes). Differences of nested exceedance probabilities yield five
categories: below £2m and the four charge bands. Multiplying by dwelling counts
and summing produces expected category counts. Gross charge equals the sum of
the four expected counts multiplied by the respective base rates. Results may
be fractional; present rounded counts and do not interpret them as identified
dwellings. The reproducible code retains underlying precision.

## 4. Stock scenario results

| Scenario | Stock candidates | Gross annual base charge | Candidate-only FTE-years |
| --- | --- | --- | --- |
| lower | 87,423 | £295.1m | 109 |
| central | 223,444 | £814.2m | 279 |
| upper | 442,034 | £1,664.9m | 553 |

These are sensitivities, not confidence intervals or an identified set of
guaranteed bounds. The government's policy costing is around £400m a year,
with £365m reported for 2028–29 in the October impact note. [1] The central
research model gives a substantially higher gross base-charge total. Those
quantities are not directly comparable: the model does not incorporate policy
reliefs, premiums, deferrals, behavioural responses, collection timing or
legally determined coverage. In addition, the historical distribution and
appreciation assumptions are uncalibrated. The gap is a reason to investigate,
not evidence that the published costing is wrong or that the model is accurate.

### 4.1 Priority authority study

| Authority | 1991–2026 multiplier | Lower | Central | Upper | Central gross |
| --- | --- | --- | --- | --- | --- |
| Kensington and Chelsea | 6.40× | 9,780 | 17,299 | 23,102 | £71.3m |
| Westminster | 5.74× | 8,098 | 16,273 | 23,325 | £66.0m |
| Richmond upon Thames | 6.82× | 3,169 | 6,687 | 10,572 | £25.0m |
| City of London | 6.76× | 279 | 646 | 1,081 | £2.3m |
| Camden | 6.59× | 3,635 | 7,273 | 11,120 | £28.1m |
| Hammersmith and Fulham | 5.70× | 1,427 | 3,596 | 6,545 | £13.4m |
| Wandsworth | 6.58× | 2,527 | 6,075 | 10,703 | £21.8m |
| Elmbridge | 6.25× | 2,831 | 5,852 | 8,932 | £22.8m |

The locations are deliberately selected to test high-value and contrasting
markets, not as a random national sample. A district multiplier represents
aggregate index growth; within each authority, flats, houses, tenure and
micro-location may have very different trajectories. High Band H stock alone
does not identify actual qualifying dwellings.

### 4.2 Parameter sensitivity

| One-at-a-time stress | Candidates | Gross |
| --- | --- | --- |
| central | 223,444 | £814.2m |
| appreciation minus 20pct | 117,020 | £446.5m |
| appreciation plus 20pct | 373,986 | £1,339.3m |
| lighter H tail | 213,119 | £710.3m |
| heavier H tail | 229,965 | £896.7m |
| lower dispersion | 202,206 | £741.6m |
| higher dispersion | 274,598 | £1,001.6m |

Changing one assumption at a time demonstrates how strongly assumed value
growth drives candidate counts. Band H tail assumptions can change the
charge-band composition and gross revenue even when count changes are smaller.
The scenarios neither estimate the joint parameter distribution nor measure
a standard error. Suppression, historical bridges, index revisions and stock
changes add further uncertainty. Appropriate future work includes linked
historical valuation information, property-type growth, alternative bounded
priors, locally varying dispersion and validation of the upper tail.

## 5. Independent sales-only diagnostic

Use regularised additive log-price regression with authority, postcode sector,
property type and tenure effects. An optional pre-sale log floor-area term is
implemented but not used in the real benchmark. Prices are retrospectively
indexed to April 2026, not future forecasts. The chronology is January 2024–
September 2025 training, October–December 2025 calibration and January–April
2026 holdout, with holdout and calibration address proxies excluded from fitting.
A pooled calibration residual distribution gives category probabilities and
prediction intervals. A separate hierarchical empirical frequency model
shrinks progressively specific market strata towards broader priors and blends
with the pooled residual model. Hyperparameters and review thresholds are
selected on calibration only.

| Metric | Value |
| --- | --- |
| Median absolute percentage error | 27.53% |
| Mean absolute error | £413,458 |
| Point cutoff recall | 29.18% |
| Point cutoff precision | 74.10% |
| Pooled baseline 90% interval coverage | 90.82% |
| Baseline Brier | 0.05208 |
| Hierarchical ensemble Brier | 0.04950 |

| Calibration recall target | Holdout recall | Precision | Flagged | Missed | FPR |
| --- | --- | --- | --- | --- | --- |
| 80.00% | 78.19% | 35.89% | 769 | 77 | 12.59% |
| 90.00% | 89.52% | 25.06% | 1,261 | 37 | 24.13% |
| 95.00% | 96.03% | 20.29% | 1,671 | 14 | 34.01% |

The ensemble improves Brier score slightly and permits substantial recall
improvement, but recall is bought with low precision and high false-positive
rates. Median percentage error measures price-prediction performance; recall
measures threshold detection; Brier measures squared probability error. None
is directly transportable to representative unsold stock. A nominal 90% interval
coverage in sold homes does not establish calibrated stock valuation intervals.
Small local holdout subsets are especially unsuitable for definitive claims.
The experiment is temporal and address-disjoint, but not independently held-out
geography, an entirely independent market data source or independently
adjudicated April 2026 market values.

## 6. Selection and transportability

Let q be the share of sampled sales above the threshold, p the stock prevalence
and r the ratio of inclusion probabilities for high-value versus other homes.
Under the simplified binary inclusion model,

    p = q / [q + r(1-q)].

The inclusion ratio implied by an assumed stock prevalence is
[q/(1-q)]/[p/(1-p)]. Ratios are hypothetical and absorb both selection effects
and stock-model error. A broader sales screen gives:

| Authority | Indexed sales share | Central stock share | Implied inclusion ratio |
| --- | --- | --- | --- |
| Kensington and Chelsea | 27.08% | 19.29% | 1.55 |
| Westminster | 17.68% | 12.33% | 1.53 |
| Richmond upon Thames | 6.53% | 7.79% | 0.83 |
| City of London | 2.28% | 8.02% | 0.27 |

The differences vary in sign and magnitude. This does not establish an actual
selection probability. A national adjustment factor cannot be justified on
these results. A separate diagnostic uses published flat versus house stock
totals for coarse post-stratification of the holdout; this adjusts observable
mixture only, not differences among sold and unsold properties within a stratum.
Physical characteristics and interactions between age, floor area, tenure,
condition and location are still essential.

The EPC pipeline stages authorised evidence locally, requires exact and
unambiguous matches, rejects post-sale inspection dates for training, documents
attrition and binds approval to reviewed data. A matched-cohort ablation compares
identical chronological cohorts with and without floor area. The implemented
synthetic tests are not real evidence of valuation improvement.

## 7. Prioritisation and workforce implications

Existing Council Tax band is a possible first-stage prioritisation feature, not
an exclusion rule. Compare nested band scopes, then fixed populations ranked by
modelled district-band candidate density. The partial marginal stratum assumes
uniform selection within that group. Ranking by central-model density is
mathematically optimal for expected capture under these equal-cost assumptions,
not independent proof of better predictive accuracy.

| Scope | Stock | Lower capture | Central capture | Upper capture |
| --- | --- | --- | --- | --- |
| H-H | 155,380 | 83.32% | 54.09% | 31.06% |
| G-H | 1,071,810 | 99.99% | 99.41% | 90.46% |
| F-H | 2,427,450 | 100.00% | 99.96% | 97.68% |
| E-H | 4,983,880 | 100.00% | 100.00% | 99.66% |

| Budget | Central density, central capture | Band only, central capture | Central density, upper capture |
| --- | --- | --- | --- |
| 100,000 | 37.44% | 34.81% | 20.70% |
| 250,000 | 66.33% | 58.77% | 41.70% |
| 500,000 | 83.80% | 71.13% | 62.16% |
| 1,000,000 | 98.99% | 95.86% | 88.83% |

A professional review workload is not merely the predicted eligible count.
For covered stock N, scenario candidate count C, assumed recall r and false
positive rate f among non-candidates, reviews = C*r + (N-C)*f. At an assumed
1.5 hours per case and 1,200 productive hours per FTE-year, the central
scenario and 90% assumed recall produce:

| Assumed FPR | Non-candidate reviews | Total reviews | FTE-years |
| --- | --- | --- | --- |
| 0.10% | 25,720 | 226,820 | 284 |
| 0.50% | 128,602 | 329,702 | 412 |
| 1.00% | 257,204 | 458,304 | 573 |
| 2.00% | 514,409 | 715,508 | 894 |
| 5.00% | 1,286,021 | 1,487,121 | 1,859 |

For a 500 FTE-year budget, the maximum tolerable false-positive rate is
approximately 0.773%. The held-out sales benchmark's rate is much higher, but
it must not be transported to stock. A 250 FTE-year capacity is inadequate
at the chosen recall even if there are no false positives. These are planning
equivalents, not actual staff numbers or operating costs. They omit separate
handling of data acquisition, case complexity, quality assurance, correspondence,
disputes, inspections, appeals, supervisory time and changes to stock.

An appropriate operational research design would distinguish automated evidence
assembly, triage, comparable verification, professional valuation and review.
Require continuing routes for lower-band properties, uncertain evidence,
newly altered dwellings and corrections. No model should determine liability.

## 8. Independent validation protocol

An exact dwelling frame and authorised representative probability sample are
required. Stratify all bands A–H across priority and other authorities, retain
minimum coverage of each stratum, and sample randomly within strata. Freeze
the model and rules before collecting independently adjudicated April 2026
valuation labels, blind reviewers to the model where feasible, and obtain
second assessments near thresholds. Record uncertain and missing cases rather
than treating them as negatives. The scenario-oriented sample design allocates
additional reviews using the maximum assumed binomial standard deviation among
the three stock scenarios; this is a variance-oriented heuristic.

| Reviews | Expected positives, proportional | Expected positives, targeted |
| --- | --- | --- |
| 1,000 | 93 | 107 |
| 5,000 | 100 | 528 |
| 10,000 | 118 | 1,089 |

The projected positives assume the scenario prevalence, not independent observed
prevalence. The 5,000-review targeted design does not guarantee sufficient positive
or negative observations for every metric or area. Under an independent simple
random binomial approximation, about 139 positive labels would be required for
90% recall with a five percentage point half-width, and about 4,715 negative
labels for a 0.773% FPR with a 0.25 percentage point half-width. Stratification,
weights, nonresponse and clustering change effective precision. The supplied
aggregate audit estimator uses N/n weights and finite-population corrected
linearised ratio variance; interval inference at boundaries is withheld.
Independent reference valuations are themselves imperfect; disagreement and
uncertainty should be reported explicitly.

## 9. Model risk, governance and release criteria

The principal model risks are the historic latent distribution, open-ended
Band H tail, broad geographic indexation, unobserved property attributes,
selection bias, address matching, rounded aggregate stock, policy scope and
the difference between retrospective indexed sales and adjudicated values.

| Release criterion | Current research status |
|---|---|
| Pinned public aggregate sources, hashes and reproducible scenario arithmetic | Implemented |
| National stock coverage and explicit withholding | Implemented |
| Chronological sales benchmark and workload sensitivity | Implemented |
| Independent geography and independent stock valuation labels | Outstanding |
| Lawful EPC acquisition and empirically reviewed matches | Outstanding |
| Real matched-cohort ablation and calibration | Outstanding |
| Representative stock error and false-positive estimates | Outstanding |
| Professional, legal, privacy and operational approval | Not obtained |

The underlying dashboard is research software, not an official service. Avoid
redistribution of restricted records, use data minimisation, and keep raw EPC
files and individual assessment evidence local and protected. An actual
deployment would additionally need information governance review, lawful basis
and data-access approvals, user testing, accessibility, security assessment,
versioning, redress arrangements and operational ownership. No such approval
is claimed by a passing software test.

## 10. Conclusion

The demonstrator makes three contributions: the national dwelling stock rather
than sales is the denominator; value growth and upper-tail uncertainty are
explicit; and detection performance is connected to professional workload
and a prospective independent validation design. Its most consequential result
is that assumptions can materially change candidate counts and gross revenue.
The method justifies further research, not a particular national forecast.
The evidence required to complete validation is materially different from
further refinement of code or assumptions. A lawful representative dwelling
frame, physical and tenure evidence, independently adjudicated valuations
and model-governance arrangements are the critical next steps.

## References and reproduction

1. HMRC, October 2026, [High Value Council Tax Surcharge policy
   paper](https://www.gov.uk/government/publications/high-value-council-tax-surcharge-on-residential-properties/additional-council-tax-charge-on-high-value-properties)
   and [policy overview](https://www.gov.uk/government/publications/high-value-council-tax-surcharge/high-value-council-tax-surcharge).
2. HMRC, 23 December 2026, [How properties will be banded for HVCTS](https://www.gov.uk/government/publications/banding-properties-for-the-high-value-council-tax-surcharge/how-properties-will-be-banded-for-the-high-value-council-tax-surcharge-hvcts).
3. HMRC, September 2026, [Council Tax stock of properties 2026](https://www.gov.uk/government/statistics/council-tax-stock-of-properties-2026), CTSOP1.0 and CTSOP3.0.
4. HM Land Registry, June 2026, [April 2026 UK HPI downloads](https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-april-2026).
5. HM Land Registry, [Price Paid Data downloads](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads).
6. MHCLG, [Get energy performance of buildings data](https://get-energy-performance-data.communities.gov.uk/).

Public-source material used under applicable licensing and attribution terms.
The public release includes the pinned aggregate stock/HPI table and a standalone national reproduction. Run `python national_analysis.py` and `python -m unittest discover -v` from the repository root. The scenario results and workload sensitivities are reproducible using these aggregate inputs; the sales benchmark, ranking and independent audit design are research results from the underlying development study, not independently rerun by this public package. No transaction-level or EPC records are distributed.

See [methodology and attribution](../METHODOLOGY.md), [aggregate input](../data/official-stock-hpi.csv), [national results](../results/national-summary.json) and [authority results](../results/authority-scenarios.csv).


## Four surcharge value bands — stock estimates

| April 2026 value interval | Annual charge | Lower count | Central count | Upper count | Central gross |
|---|---:|---:|---:|---:|---:|
| £2m–£2.5m | £2,500 | 45,811 | 106,424 | 188,122 | £266.06m |
| £2.5m–£3.5m | £3,500 | 26,780 | 65,705 | 142,133 | £229.97m |
| £3.5m–£5m | £5,000 | 9,749 | 26,689 | 56,469 | £133.44m |
| £5m+ | £7,500 | 5,083 | 24,626 | 55,311 | £184.70m |

| Priority authority | £2m–£2.5m | £2.5m–£3.5m | £3.5m–£5m | £5m+ |
|---|---:|---:|---:|---:|
| Kensington and Chelsea | 5,635 | 5,639 | 3,073 | 2,952 |
| Westminster | 5,684 | 5,191 | 2,754 | 2,644 |
| Richmond upon Thames | 2,897 | 2,136 | 865 | 790 |
| City of London | 304 | 203 | 74 | 66 |
| Camden | 2,903 | 2,311 | 1,062 | 997 |
| Hammersmith and Fulham | 1,636 | 1,048 | 468 | 444 |
| Wandsworth | 2,907 | 1,868 | 682 | 617 |
| Elmbridge | 2,322 | 1,831 | 872 | 827 |

The lower boundary is inclusive and the upper boundary exclusive; £5m+ is open-ended. Each row sums latent dwelling probabilities, not identified addresses; rounding is independent. Scenario ranges are assumption sensitivities, not statistical confidence intervals. These outputs do not establish individual liability or account for reliefs, collection rates or policy changes. All 295 covered authorities have separate counts and gross annual charge estimates in [authority-scenarios.csv](../results/authority-scenarios.csv); the one missing HPI authority remains withheld.

Individual classification, including homes not recently sold, requires lawful matching of sales and property attributes, independent reference-date valuations and representative validation. This stock model is a prior for research and professional review, not a substitute for that evidence.
