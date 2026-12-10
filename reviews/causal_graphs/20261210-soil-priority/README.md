# Soil-priority causal graph curation

Frozen baseline: `39384059ac5cb99733be91b58f54c837d5dc6c85` (2026-12-10).

`inventory.tsv` contains every one of the 3,209 generated records at that revision,
including 113 records with existing graphs. `inputs.sha256` freezes the maintained
curation, raw-source and schema files. The initial 86-record priority screen uses
soil, rhizo, peat, permafrost, tundra, loam, chernozem, podzol, andosol, vertisol or
aridisol in filenames. This is a discovery screen, not a complete soil-membership
assertion; source paths and definitions must refine it. All remaining records stay
in scope. `soil-priority.tsv` expands the screen to 225 candidates using soil
in labels/definitions and membership in the GOLD terrestrial soil branch; false
positives still need item-level decisions. Graph presence and validator success do not establish scientific support.

Each completed batch retains exact reviewed targets, evidence, scope and input
hashes in immutable `reviews/structured/` observations. Progress belongs in
`progress.yaml`; do not rewrite this baseline inventory. Records without a listed
assessment remain pending, including existing graphs. Private original source files,
provider responses and acquisition receipts are retained under
`.temp/soil-causal-20261210/`; copyrighted full text is not committed.
