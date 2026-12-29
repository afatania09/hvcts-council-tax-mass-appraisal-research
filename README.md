<div align="center">

# High Value Council Tax Surcharge
### Stock-based mass appraisal & operational research

**Independent research portfolio | England | April 2026 valuation reference**

[Research overview](#research-question) · [Model architecture](#model-architecture) · [Empirical evidence](#empirical-evidence) · [Run the demo](#run-the-demo) · [Governance](#governance-and-limitations)

</div>

> **Research status:** Independent, personal, AI-assisted research. Not an HMRC, Valuation Office or government publication, official valuation, policy costing or approved operational system. No confidential government information or individual property records are included.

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

## Scenario demonstration

The chart below shows what the executable model does with **invented dwelling counts and invented HPI inputs**. It is not a national forecast or a real local authority.

![Synthetic scenario chart showing 283, 685 and 1,235 illustrative candidate counts, respectively](assets/synthetic-scenarios.svg)

The scenarios vary appreciation, upper-tail shape and residual dispersion jointly. They demonstrate the importance of model risk; they are not confidence intervals or guaranteed bounds.

## Empirical evidence

The full private research includes a chronological, address-disjoint sales-only benchmark. Its results illuminate the risk of over-reliance on automated screening.

| Evaluation metric | Result |
|---|---:|
| Held-out sales observations | 4,270 |
| Median absolute percentage error | 27.53% |
| Recall at high-recall calibration threshold | 89.52% |
| Precision at the same threshold | 25.06% |

**Interpretation:** the model identifies many of the positive cases in the sold-property sample, but roughly three quarters of its flagged cases are false positives against the indexed-sales outcome proxy. These rates are not established for the unsold dwelling stock. Independent reference valuations would be needed to quantify representative error.

## Operational implications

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
python -m unittest discover -v
```

| File | Purpose |
|---|---|
| [model.py](model.py) | Stock probability and sensitivity engine |
| [demo.py](demo.py) | Synthetic aggregate scenario demonstration |
| [test_model.py](test_model.py) | Four regression tests for probabilities, growth, arithmetic and selection |
| [METHODOLOGY.md](METHODOLOGY.md) | Research assumptions, validation plan and source attribution |

This curated public extract does not reproduce the national aggregate results: those require separately sourced and versioned official statistical inputs and the full research pipeline.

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

The repository intentionally excludes transaction-level datasets, addresses, EPC records and private development history. [Public data sources and attribution](METHODOLOGY.md#public-sources).

---

<div align="center">

**Valuation science · Statistical evaluation · Public-sector operational research**

Independent personal research; no employer or public-body endorsement is implied.

</div>
