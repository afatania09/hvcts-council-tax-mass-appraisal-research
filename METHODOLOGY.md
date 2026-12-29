# Methodology, validation and governance

## Model

The model is evaluated at an April 2026 reference month using a 31 March 2026 aggregate stock snapshot. The chained multiplier for authority d is its local April 2026 / January 1995 index ratio multiplied by the historic regional (or England) January 1995 / April 1991 index ratio.

A uniform latent historical price is assumed within each bounded Council Tax band; Band H follows a Pareto distribution starting at £320,000. Neither prior is empirically calibrated. Conditional value is historical value multiplied by the chained HPI, scenario factor and an independent lognormal residual. The scenario parameters (growth factor, Pareto shape, log dispersion) are lower (0.8, 3, 0.20), central (1, 2, 0.25) and upper (1.2, 1.5, 0.35). Midpoint quantile integration estimates the probability of crossing each threshold. Differences of nested threshold probabilities yield mutually exclusive categories.

Aggregate expected counts can be fractional; they do not identify any individual candidate. Gross base-charge arithmetic excludes reliefs, deferrals, behavioural effects, collection timing and other policy-specific adjustments. The three scenarios are not guaranteed bounds or confidence intervals.

## Selection bias and model validation

A transaction sample is selected by the propensity to sell and register a qualifying transfer. A sales-model threshold cannot be assumed to have the same recall or false-positive rate across all dwellings. The separate research experiment uses a time-ordered and address-disjoint split (32,938 training, 4,471 calibration, 4,270 holdout). Held-out precision of 25.06% at the high-recall threshold shows a significant review burden, even before transport to unsold dwellings.

An independent evaluation would freeze the model, sample all Council Tax bands across geographic strata, use independent adjudicated reference valuations and measure weighted recall, specificity, precision and uncertainty. Nonresponse, disagreement and valuations close to a threshold would be reported, not silently classed as negative. Real EPC-linked validation has not been completed.

## Operational safeguards

The demonstrator is for research and prioritisation only. It must not determine liability, deny review or be used to make individual decisions. Any real operational use would require appropriate governance, privacy and data-access approval, professional scrutiny, security and accessibility assessment, correction channels, and measured workload performance. No such approval is claimed.

## Public sources

- [Council Tax stock of properties 2026](https://www.gov.uk/government/statistics/council-tax-stock-of-properties-2026), HMRC, published aggregate dwelling tables.
- [UK House Price Index: April 2026 downloads](https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-april-2026), HM Land Registry.
- [Price Paid Data](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads), HM Land Registry. Transaction-level data are not distributed here.
- [High Value Council Tax Surcharge policy paper](https://www.gov.uk/government/publications/high-value-council-tax-surcharge-on-residential-properties/additional-council-tax-charge-on-high-value-properties), October 2026.
- [How properties will be banded](https://www.gov.uk/government/publications/banding-properties-for-the-high-value-council-tax-surcharge/how-properties-will-be-banded-for-the-high-value-council-tax-surcharge-hvcts), December 2026.
- [Energy performance of buildings data](https://get-energy-performance-data.communities.gov.uk/), not included or used in the real sales experiment.

Contains HM Land Registry data © Crown copyright and database right 2021. This data is licensed under the Open Government Licence v3.0. The public portfolio includes a pinned local-authority aggregate stock/HPI extract, aggregate derived findings, source links, original code and invented example inputs. No address-level source data are redistributed. Source-specific terms and third-party rights continue to apply; see the linked official publications. The public code is provided for inspection; no broader licence is granted here.

Independent, personal, AI-assisted research. No endorsement, official status or operation is implied.

### Aggregate data release

Stock: published HMRC CTSOP1.0, 31 March 2026, English authority rows only. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Counts remain rounded as published; blank cells indicate suppression, not zero. HPI: UK HPI April 2026 release and earlier historical bridge values. Contains HM Land Registry data © Crown copyright and database right 2020. This data is licensed under the Open Government Licence v3.0. See [UK HPI publication terms](https://www.gov.uk/government/publications/about-the-uk-house-price-index/about-the-uk-house-price-index). The bundled CSV is the derived local-authority table, not the source ODS or complete monthly HPI file.

No individual records, addresses, UPRNs, EPC certificates or private development history are published.
