# Contributing

Thank you for improving this ConcreteSketch companion project.

## Development setup

1. Use Python 3.10 or newer. Runtime code uses only the Python standard library.
2. Create a virtual environment and install the package in editable mode if desired.
3. Run `python -m unittest discover -s tests -v` before submitting a change.
4. Run the README example against `examples/` and inspect the generated report.

## Data and calculation changes

- Keep user input separate from published constants and site defaults.
- Add a source URL, scope note and provenance tier for every new reference value.
- Never turn an illustrative price, payload or plant rule into a claimed market average.
- Preserve unrounded intermediate values; round only at documented purchase or reporting boundaries.
- Add regression tests for formula, rounding and validation changes.

## Pull requests

Explain the use case, input/output changes, tests run and any documentation updates. Do not include client names, addresses, private quote files, access tokens or other job-site secrets.
