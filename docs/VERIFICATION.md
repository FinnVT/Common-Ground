## Data checks

- Export retains all 82,646 unique IDs from the processed tract CSV.
- Exporter checks all three health outcomes against raw CDC values for every joined row.
- Independent seeded sample of 20 rows passes health, confidence-interval, poverty, and county-ID checks.
- Default eligible count: 77,137; institutional tracts included: 77,755.
- Four headline diabetes means independently reproduced to numerical precision.
- Forty derived vehicle ratios outside 0–100% are flagged and omitted from vehicle calculations.
- Known absent analytical coverage: Connecticut (no joined records); Pennsylvania and Kentucky (missing diabetes/obesity in source).
- Geometry mismatch: Alaska county-equivalent IDs 02063 and 02066 are searchable but lack corresponding polygons.

## Browser checks

Tested in browser against a local HTTP server:

- National opening and all three D3 visualization types render.
- Search “Guilford, NC”: 122 default tracts.
- Tract 37081010100: diabetes 19.0%, 95% model CI 16.6–21.6%.
- Rural Guilford filter: 21 tracts; changing health measure updates charts and captions.
- Health map layer changes its title and legend.
- Connecticut selection: explicit explanation, empty charts, disabled export.
- Pennsylvania selection: explicit missing-source-health explanation.
- Institutional checkbox updates count to 77,755.
- Poverty 60% + vehicle 50%, institutional included: 57 eligible tracts.
- Reset restores defaults.
- County-filtered CSV download succeeds.
- Desktop layout inspected at 1440×1000; mobile at 390×844.
- Mobile document width equals viewport width: no horizontal page overflow.
- Console error log empty during tested interactions.
