# Concrete Ready-Mix Truck Split Scenarios

> Citation-ready open data companion to the [ConcreteSketch bags vs ready-mix truck comparison](https://concretesketch.com/#compare). Maintained with links to [ConcreteSketch](https://concretesketch.com/).

## Overview

Every row is a reproducible synthetic dispatch scenario, not a plant tariff. Fill-first loads exhaust truck capacity before the final partial load. Even-split divides the same order equally across the same number of trucks. The recommended strategy minimizes flat short-load fees; ties retain fill-first.

## Files

- `truck_split_scenarios.csv` — 32 data rows.
- `scenario_parameters.csv` — 4 data rows.
- `data_dictionary.csv` — field names, inferred data types and definitions for every file.
- `datapackage.json` — machine-readable resource manifest.
- `dataset-metadata.json` — Kaggle publication metadata.

## Data provenance and scope

- **Source-listed rows** retain publisher, URL, verification status and applicability notes.
- **Derived rows** are deterministic calculations from the documented formulas, not field measurements.
- **Synthetic scenarios** test algorithms under explicit inputs; they are not presented as supplier prices, legal vehicle ratings or universal plant policies.
- Empty or unknown values are not imputed. Check `record_type`, `verification_status`, `scope` and source URLs before reuse.

## Sources and methodology

- [ConcreteSketch truck comparison](https://concretesketch.com/#compare)
- [ConcreteSketch parameter dictionary](https://concretesketch.com/about#data-dictionary)

## Reuse and citation

CSV files use UTF-8 encoding and comma delimiters. Numeric values retain enough precision to reproduce the published results; display rounding alone does not define purchase rounding.

```text
ConcreteSketch contributors (2026). Concrete Ready-Mix Truck Split Scenarios (Version 1.0.0) [Data set].
https://www.kaggle.com/datasets/leeanleey/concrete-truck-split-scenarios
Project portal: https://concretesketch.com/
```

License: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribute ConcreteSketch, link to the license and indicate changes. Code that regenerates derived tables is available in the matching GitHub repository and is MIT licensed.

## Version

- 1.0.0 — initial public release, 2026-12-19.
