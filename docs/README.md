# Common Ground — Food Access & Health

A portable, buildless D3 dashboard by Jaideep Manupati, Jack Lyons, and Finn Varley-Twyman. “Common Ground” is a working site identity.

## Run locally

From this folder:

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

Visit http://127.0.0.1:8080. Do not double-click index.html: browsers block local CSV fetches under file://.

No npm install, API keys, external fonts, CDN connection, or build command is required. The CSV is approximately 12.2 MB uncompressed; hosting compression and browser caching may reduce transfers. Initial-load and frame-rate targets have not been benchmarked.

## Share and publish on GitHub Pages

1. Extract the website ZIP into a separate local folder and preview it.
2. In the team's existing GitHub Pages repository, identify the configured publishing folder in Settings → Pages. Preserve unrelated files and existing custom-domain settings.
3. Copy the **contents** of this folder into that publishing folder, including index.html, app.js, styles.css, data/, vendor/, and .nojekyll. Keep relative paths intact. This repository uses /docs; configure Pages to publish main /docs.
4. Commit and push through your team's normal workflow. Wait for the Pages deployment to finish.
5. Open the live repository URL. Verify CSV downloads and browser-console errors. This local package has not been deployed to the team's repository.

All asset URLs are relative, so project URLs such as username.github.io/repository/ work. Never upload the Python virtual environment or the entire raw-data folder as part of the website.

## Files

- index.html: story, controls, methods, sources, AI-use disclosure.
- styles.css: responsive layout, typography, palettes, focus styles.
- app.js: D3/SVG map, grouped bars, scatterplot, linked filtering, profiles, export.
- data/tracts.csv: 82,646 joined tract records, augmented with raw CDC confidence intervals.
- data/audit.json: verified export counts and default group means.
- data/counties-10m.json: US Atlas 3.0.1 **counties-albers-10m.json**, renamed locally; projected Albers USA geometry.
- vendor/: local D3 7.9.0 and TopoJSON Client 3.1.0 with licenses.

The reproducible exporter lives one directory above this website at scripts/build_web_data.py. It reads the original processed CSV and raw CDC CSV without modifying them.

## Analytical rules

The common cohort requires populated tracts and nonmissing diabetes, obesity, and poverty values. By default, it excludes >50% group-quarters tracts. This gives 77,137 tracts; including institutional tracts gives 77,755. The join has 49 states plus D.C., but missing health values in all Pennsylvania and Kentucky rows leave 47 states plus D.C. in the analytical cohort. Connecticut has no joined rows because tract IDs differ between boundary vintages.

All health and poverty summaries are **unweighted tract means**, not official county or population prevalence. Vehicle percentages use TractHUNV / OHU2020 × 100; 40 out-of-range values are marked vehicleInvalid=1 and left blank, and zero denominators stay missing. These source counts can use different vintages; derived ratios are descriptive. Tract confidence intervals are copied from CDC, never averaged into county intervals.

LILA is the supplied USDA flag. The map shows its share of eligible tracts. It does not show the share of residents or an invented composite vulnerability index. The map retains state/national context when a county is selected; bars, scatter, profile, and export narrow to that county. National/state profile benchmarks retain all non-geographic filters. The ranking table ignores geographic selections but respects other filters.

The scatterplot uses a deterministic systematic sample of at most 2,500 points for performance; every summary/export uses the full eligible set. Small groups remain visible with sample counts; no significance claims are made. Colors use fixed map scales with saturation above the labeled maximum. Gray means missing/unmatched/excluded data. Alaska county IDs 02063 (Chugach) and 02066 (Copper River) have data but no matching geometry in the bundled older county map; both remain accessible through search and profiles.

## Acceptance status

| Requirement | Status |
|---|---|
| Authored claim before interaction | Implemented: national grouped bars and explanatory text |
| At least two D3 views bound to SVG | Implemented: map, grouped bars, scatterplot |
| County/state search and local inspection | Implemented; no ZIP/address search |
| Metric / urban-rural / poverty / vehicle / institution filters | Implemented |
| Tract confidence intervals | Implemented for all three health outcomes when available |
| Map state → county → tract polygons | Modified: county map and tract selector; no tract boundaries |
| State comparisons / filtered CSV | Implemented |
| Plain-language sources and limitations | Implemented |
| Value fidelity | Export verifies all three health outcomes against raw CDC; independent audit provided |

## Credits

Data: CDC PLACES 2025 release and supplied USDA SRAM files (local Read Me: initial release July 2026). Map: US Atlas 3.0.1. Libraries: D3 7.9.0, TopoJSON Client 3.1.0. License texts are included alongside assets.
