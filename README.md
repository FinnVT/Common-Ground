# foodaccess.github.io

## Common Ground: Food Access, Chronic Illness & Socioeconomic Inequality

Team: Jaideep Manupati, Jack Lyons, Finn Varley-Twyman.

An interactive D3 data story using the supplied CDC PLACES and USDA SRAM data. Start with the national income/access comparison, then explore counties, tract estimates, transportation, and health patterns. These are descriptive community-level associations, not causal or individual health predictions.

## Run the website locally

From the repository root, run:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8080/. No npm install or build is needed. Do not open index.html with file:// because the data is fetched over HTTP.

## Repository structure

- `docs/`: complete static website, processed display data, county geometry, local libraries, and license notices.
- `scripts/build_web_data.py`: regenerates `docs/data/tracts.csv` and `docs/data/audit.json` from the included input files.
- `scripts/verify_dashboard.py`: validates exported data and package references; writes a local report into ignored `output/`.
- `data/raw/cdc_places_2025.csv`: supplied raw CDC file, including model confidence intervals.
- `data/processed/tract_food_access_health_merged.csv`: existing Part 2 joined input used by the website exporter.

The two input datasets are included so the website export and verification can be reproduced. This repository does not reproduce the entire original Part 2 raw-data cleaning pipeline; the joined Part 2 CSV is its starting input.

## Rebuild and verify

Python 3 standard library only; no packages are required:

```sh
python3 scripts/build_web_data.py
python3 scripts/verify_dashboard.py
```

Optionally check JavaScript syntax with Node.js:

```sh
node --check docs/app.js
```

See [the website guide](docs/README.md) for analytical rules, source credits, limitations, and requirement status. See [verification notes](docs/VERIFICATION.md) for completed checks.

## Coverage and interpretation

The joined input has 82,646 tracts. The default cohort has 77,137. Connecticut has no joined records; Pennsylvania and Kentucky have missing health measures in the supplied CDC file. Health summaries are unweighted tract means. High group-quarters tracts are excluded by default. Forty derived vehicle ratios outside 0–100% are flagged and omitted from vehicle calculations. Sources, model uncertainty, and geographic limitations are explained on the website.

## AI assistance

LLMs simulated stakeholder conversations and assisted with coding syntax, layout, implementation, and data checks. AI-assisted code and content were checked through data verification, browser testing, and visual review. The team remains responsible for the submitted work.

## Third-party credits

D3 7.9.0, TopoJSON Client 3.1.0, and US Atlas 3.0.1 map geometry are bundled with their respective license notices. Data sources are linked in the website's About section.
