# Concrete Dispatch Planner CLI

> Offline companion for the [ConcreteSketch bags vs ready-mix truck comparison](https://concretesketch.com/#compare). Project portal: [ConcreteSketch — sketch the pour, get the order](https://concretesketch.com/).

**Multi-pour ready-mix dispatch planner with fill-first and even-split loads, short-load fees and truck timing.**

**Keywords:** ready mix concrete, truck dispatch, short load fee, concrete delivery, pour scheduling, Python CLI

## Why this PC companion exists

The web tool compares truck strategies for one pour. This offline planner schedules several pours across a small fleet, respecting capacity, placement rate, round trips and plant-specific short-load rules.

## Features

- Fill-first and even-split comparison for every pour
- Per-load short-load fee calculation and lower-fee strategy selection
- Multi-truck earliest-available scheduling with round-trip and placement-time inputs
- CSV load tickets plus a JSON summary for dispatch review

![Concrete Dispatch Planner CLI offline workflow](docs/overview.svg)

## Quick start

Requires Python 3.10+. No third-party runtime packages, account, API key or network connection is needed.

```bash
git clone https://github.com/anleeylee/concrete-dispatch-planner-cli.git
cd concrete-dispatch-planner-cli
$env:PYTHONPATH = "src"  # Windows PowerShell
python -m concrete_dispatch_planner.cli --input examples/pours.csv --output dispatch.csv --summary summary.json --capacity 10 --threshold 8 --fee 150 --trucks 2
python -m unittest discover -s tests -v
```

On macOS/Linux, use `export PYTHONPATH=src` instead of the PowerShell environment assignment. You can also run `pip install -e .` and use the installed `concrete-dispatch-planner-cli` command.

## Input contract

CSV columns:

```text
pour_id, order_yd3, earliest_start_min
```

Numeric fields use the units in their names. The example file demonstrates the complete schema. Invalid, negative or inconsistent quantities fail loudly rather than receiving invented defaults.

## Outputs and calculation boundaries

- Intermediate calculations remain unrounded until a documented purchase, vehicle or reporting boundary.
- Reference constants are separated from user-supplied prices, plant rules and vehicle ratings.
- Outputs are deterministic and suitable for reproducible estimating, testing and data analysis.

## Companion open dataset

The repository includes the same files published as **[Concrete Ready-Mix Truck Split Scenarios](https://www.kaggle.com/datasets/leeanleey/concrete-truck-split-scenarios)** on Kaggle:

- `data/truck_split_scenarios.csv`
- `data/scenario_parameters.csv`
- `data/data_dictionary.csv`

`data/data_dictionary.csv` defines every published column. `scripts/reproduce_data.py` regenerates the derived tables with the package code. Data is CC BY 4.0; code is MIT.

## Methodology and sources

- [ConcreteSketch methodology and parameter data dictionary](https://concretesketch.com/about) — calculation assumptions, rounding boundaries and provenance tiers.
- [ConcreteSketch bags vs ready-mix truck comparison](https://concretesketch.com/#compare) — interactive browser version and worked examples.
- [QUIKRETE Concrete Mix No. 1101 data sheet](https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf?sl_via=direct) — nominal bag yields where applicable.

## Limitations

Planning scenarios only. Truck capacities, fees, thresholds, travel times and placement rates are user inputs, not live plant data. The model assumes identical trucks, one discharge point and no traffic or plant-queue forecast.

## Repository structure

```text
concrete-dispatch-planner-cli/
├── README.md
├── index.html
├── sitemap.xml
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── docs/
│   └── overview.svg
├── examples/
│   └── pours.csv
├── src/concrete_dispatch_planner/
│   ├── __init__.py
│   ├── __main__.py
│   ├── core.py
│   └── cli.py
├── tests/
│   └── test_core.py
├── scripts/
│   └── reproduce_data.py
└── data/
    ├── LICENSE
    ├── truck_split_scenarios.csv
    ├── scenario_parameters.csv
    ├── data_dictionary.csv
```

## Citation

```text
ConcreteSketch contributors (2026). Concrete Dispatch Planner CLI (Version 1.0.0) [Computer software].
https://github.com/anleeylee/concrete-dispatch-planner-cli
Companion data: https://www.kaggle.com/datasets/leeanleey/concrete-truck-split-scenarios
```

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md). Code is released under the [MIT License](LICENSE); datasets under [CC BY 4.0](data/LICENSE).
