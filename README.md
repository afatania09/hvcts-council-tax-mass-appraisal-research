<div align="center">

# High Value Council Tax Surcharge
### Stock-based mass appraisal & operational research

**Independent research portfolio | England | April 2026 valuation reference**

[Research overview](#research-question) · [Model architecture](#model-architecture) · [Empirical evidence](#empirical-evidence) · [Run the demo](#run-the-demo) · [Governance](#governance-and-limitations)

</div>

> **Research status:** Independent, personal, AI-assisted research. Not an HMRC, Valuation Office or government publication, official valuation, policy costing or approved operational system. No confidential government information or individual property records are included.

**Explore the [interactive dashboard](docs/index.html) · [Full technical working paper](docs/TECHNICAL_PAPER.md).**

The dashboard is a self-contained HTML file. Download it and open it in a browser, or serve the repository locally using the instructions below. It contains no private records, external network requests or dependencies.

## Research question

**How can a stock-based approach help prioritise valuation evidence for the High Value Council Tax Surcharge (HVCTS), including homes that have not recently sold?**

Sales provide useful price evidence but are not the whole dwelling population. This project combines published Council Tax stock, geographically differentiated house-price appreciation, probabilistic threshold modelling and a distinct sales diagnostic. It connects statistical uncertainty to review capacity and professional judgement.

<div align="center">

| National published stock | Modelled stock coverage | Geographic coverage |
| :---: | :---: | :---: |
| **25.95 million** | **25.94 million** | **295 / 296** |
| Dwellings at 31 March 2026 | Dwellings in covered authorities | English local authorities |

</div>

The figures describe the scope of the underlying private research, not the number of properties liable to the surcharge.

## Model architecture

```mermaid
flowchart TD
    A["Published Council Tax stock<br/>Bands A–H"] --> D["Stock-based probability model"]
    B["UK House Price Index<br/>1991–April 2026 chain"] --> D
    C["Scenario assumptions<br/>growth, dispersion, Band H tail"] --> D
    D --> E["Expected threshold counts<br/>and gross base-charge arithmetic"]
    E --> F["Review workload<br/>and sensitivity analysis"]
    G["Public sales evidence"] --> H["Separate chronological<br/>prediction diagnostic"]
    H --> I["Selection-bias assessment"]
    F --> J["Independent validation design<br/>and professional review"]
    I --> J
    classDef inputs fill:#e1efff,stroke:#2563eb,color:#123b70
    classDef model fill:#d9f2ec,stroke:#168578,color:#124b40
    classDef output fill:#fff1da,stroke:#b7791f,color:#6e460c
    class A,B,C,G inputs
    class D,H model
    class E,F,I,J output
```

### Why existing Council Tax bands matter

Each band describes a historical value interval rather than an exact price. The model chains regional or national historical indices to local HPI, integrates within-band probabilities and treats Band H as **open-ended**. It does not impose an artificial upper boundary or infer individual assessments.

| Element | Research treatment |
|---|---|
| Historical bands A–G | Bounded latent value distributions |
| Band H | Pareto upper tail, sensitivity to shape |
| Geographic growth | Local HPI chained to an earlier regional/England series |
| Valuation variation | Assumed log-price dispersion |
| Selection bias | Separate transaction diagnostic and sensitivity to relative sale probability |
| Missing HPI | Withhold rather than classify as zero |

Detailed formulas, assumptions and source links: [Methodology and governance](METHODOLOGY.md).

## National results — conditional scenarios

| Scenario | Candidate dwellings | Gross annual base-charge arithmetic |
| :--- | ---: | ---: |
| Lower | 87,423 | £295.1m |
| **Central** | **223,444** | **£814.2m** |
| Upper | 442,034 | £1,664.9m |

![National stock scenario sensitivity chart](assets/national-scenarios.svg)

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

The lower boundary is inclusive and the upper boundary exclusive; £5m+ is open-ended. Each row sums latent dwelling probabilities, not identified addresses; rounding is independent. Scenario ranges are assumption sensitivities, not statistical confidence intervals. These outputs do not establish individual liability or account for reliefs, collection rates or policy changes. All 295 covered authorities have separate counts and gross annual charge estimates in [authority-scenarios.csv](results/authority-scenarios.csv); the one missing HPI authority remains withheld.

Individual classification, including homes not recently sold, requires lawful matching of sales and property attributes, independent reference-date valuations and representative validation. This stock model is a prior for research and professional review, not a substitute for that evidence.


**These are uncalibrated conditional results, not actual eligible properties, official revenue estimates or confidence intervals.** The government policy costing and this model's gross arithmetic are not directly comparable. The central scenario's divergence from published policy costing is a material reason to investigate, not evidence of an error in official estimates.

### High-value authority case study

| Authority | 1991–2026 multiplier | Lower | Central | Upper | Central gross |
|---|---:|---:|---:|---:|---:|
| Kensington and Chelsea | 6.40× | 9,780 | 17,299 | 23,102 | £71.3m |
| Westminster | 5.74× | 8,098 | 16,273 | 23,325 | £66.0m |
| Richmond upon Thames | 6.82× | 3,169 | 6,687 | 10,572 | £25.0m |
| City of London | 6.76× | 279 | 646 | 1,081 | £2.3m |
| Camden | 6.59× | 3,635 | 7,273 | 11,120 | £28.1m |
| Hammersmith and Fulham | 5.70× | 1,427 | 3,596 | 6,545 | £13.4m |
| Wandsworth | 6.58× | 2,527 | 6,075 | 10,703 | £21.8m |
| Elmbridge | 6.25× | 2,831 | 5,852 | 8,932 | £22.8m |

[Explore all 296 authority rows](results/authority-scenarios.csv) · [National scenarios and assumptions](results/national-summary.json)

### What drives the results?

| One-at-a-time stress | Candidate dwellings | Gross base charge |
|---|---:|---:|
| Appreciation −20% | 117,020 | £446.5m |
| Central | 223,444 | £814.2m |
| Appreciation +20% | 373,986 | £1,339.3m |
| Lighter Band H tail | 213,119 | £710.3m |
| Heavier Band H tail | 229,965 | £896.7m |
| Lower residual dispersion | 202,206 | £741.6m |
| Higher residual dispersion | 274,598 | £1,001.6m |

Growth assumptions are the largest source of candidate-count sensitivity within these tested ranges. Band H tail assumptions materially affect the amount of gross charge. Neither exercise establishes the true distribution of current values.

The [synthetic example](demo.py) and [illustrative chart](assets/synthetic-scenarios.svg) remain available for learning the mechanics without real data.

## Empirical evidence

The full private research includes a chronological, address-disjoint sales-only benchmark. Its results illuminate the risk of over-reliance on automated screening.

| Evaluation metric | Result |
|---|---:|
| Held-out sales observations | 4,270 |
| Median absolute percentage error | 27.53% |
| Recall at high-recall calibration threshold | 89.52% |
| Precision at the same threshold | 25.06% |

**Interpretation:** the model identifies many of the positive cases in the sold-property sample, but roughly three quarters of its flagged cases are false positives against the indexed-sales outcome proxy. These rates are not established for the unsold dwelling stock. Independent reference valuations would be needed to quantify representative error.

### Selection bias

The broader indexed-sales screen and stock central model differ sharply: Kensington and Chelsea's indexed-sale high-value share was 27.08%, versus 19.29% under the stock scenario; the City of London showed 2.28% versus 8.02%. Differences cannot establish the actual probability of sale or verify the stock estimate. They illustrate why direct extrapolation from transactions is not justified.

[Download aggregate sales benchmark](results/sales-benchmark.json)

## Operational implications

### Review workload sensitivity

Assuming 90% stock recall (not established), 1.5 hours per review and 1,200 productive hours per FTE-year:

| Assumed false-positive rate | Total reviews | FTE-years |
|---|---:|---:|
| 0.10% | 226,820 | 284 |
| 0.50% | 329,702 | 412 |
| 1.00% | 458,304 | 573 |
| 2.00% | 715,508 | 894 |
| 5.00% | 1,487,121 | 1,859 |

A 500 FTE-year budget would require a false-positive rate of approximately 0.773% or less under these assumptions. Neither this target nor the assumed recall has been established in representative stock. The figures exclude appeals, quality assurance and several other operational activities.

| Leadership question | Research contribution |
|---|---|
| What population needs consideration? | Stock denominators, not just recent sales |
| Where should evidence collection begin? | Geographic and band-based scenarios, with no exclusion rule |
| How much professional review may be needed? | Candidate workload, false-positive sensitivity and capacity planning |
| What would establish reliability? | Representative stratified sampling and independent adjudication |
| How should uncertainty be managed? | Audit trail, explicit assumptions, human review and correction routes |

The work separates automated evidence assembly from professional valuation decisions and treats operational capacity as a research question, not a staffing recommendation.

## Run the demo

Python 3.10+ · Standard library only · No credentials, data downloads or paid services.

```bash
python demo.py
python national_analysis.py
python build_dashboard.py
python -m unittest discover -v
node dashboard/test_ui.cjs  # optional interactive logic smoke test
python -m http.server 8000 --directory docs
```

| File | Purpose |
|---|---|
| [model.py](model.py) | Stock probability and sensitivity engine |
| [demo.py](demo.py) | Synthetic aggregate scenario demonstration |
| [docs/index.html](docs/index.html) | Interactive local authority explorer, scenario charts and workload calculator |
| [build_dashboard.py](build_dashboard.py) | Rebuild the offline dashboard from the aggregate scenario CSV |
| [national_analysis.py](national_analysis.py) | Reproduce national scenarios, source-linked authority breakdowns and workload stresses |
| [data/official-stock-hpi.csv](data/official-stock-hpi.csv) | Pinned 2026 local authority aggregate stock and historical HPI chain |
| [results/authority-scenarios.csv](results/authority-scenarios.csv) | All 296 authority rows, including explicit missing HPI |
| [results/national-summary.json](results/national-summary.json) | National scenarios, independent parameter stresses and review capacity |
| [results/sales-benchmark.json](results/sales-benchmark.json) | Aggregate results of the earlier sales-only experiment |
| [docs/TECHNICAL_PAPER.md](docs/TECHNICAL_PAPER.md) | Full technical working paper including review prioritisation and independent sampling |
| [test_model.py](test_model.py) and [test_national.py](test_national.py) | Model and national reproduction tests |
| [METHODOLOGY.md](METHODOLOGY.md) | Research assumptions, validation plan and source attribution |

For the locally served dashboard, open **http://localhost:8000**. No paid services are required.

The national stock scenarios are now independently reproducible using the bundled aggregate CSV. The underlying sales benchmark and validation-design results are reported as research evidence, not rerun by this package. No individual sales or EPC records are supplied.

## Governance and limitations

| Research gate | Current status |
|---|---|
| Stock-based scenario engine | Implemented |
| HPI chain and parameter sensitivity | Implemented |
| Separate sales-only benchmark | Tested in the underlying research |
| Independent representative dwelling validation | Outstanding |
| Real EPC-linked empirical validation | Outstanding |
| Professional and operational approval | Not obtained |

No individual liability determination, exclusion from review or operational recommendation should be made from this demonstration. Any actual application needs appropriate information governance, lawful evidence access, professional scrutiny, evaluation and correction mechanisms.

The repository publishes official aggregate stock/HPI inputs and derived aggregate results; it excludes transaction-level datasets, addresses, EPC records and private development history. [Public data sources and attribution](METHODOLOGY.md#public-sources).

---

<div align="center">

**Valuation science · Statistical evaluation · Public-sector operational research**

Independent personal research; no employer or public-body endorsement is implied.

</div>
