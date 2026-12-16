# Changing the coir fraction altered water capacity, air space and bulk density in a pine-bark potting mixture

- Review: 20261216T092710Z-pine-bark-coir-potting-mixture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:25:27.404166Z
- Finished UTC: 2026-12-16T09:27:10.383620Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 15 cm porometer cores, a pine-bark growing medium containing 65% coconut coir retained more water after drainage and had less air space and a lower dry bulk density than the medium containing 25% coir.

## Scope And Provenance

Basiri Jahromi and colleagues prepared pine-bark container substrates with five proportions of coconut coir by volume. They measured the physical properties of three packed cores per formulation in a 15 cm porometer. This comparison selects the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea study.

Selection: Both selected mixtures contained two constituents and served as substrates for horticultural container production, matching the existing ENVO definition and GOLD potting-soil attestation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03000133 | The native validation passed. |
| overlay | passed | True | ENVO:03000133 | The native validation passed. |
| strict | passed | True | ENVO:03000133 | The native validation passed. |

## Scientific And Domain Assessments

### Water and air volumes and dry density after changing the coir proportion of a potting mixture

evidence: supported. Targets: ENVO:03000133.

Basiri Jahromi and colleagues prepared pine-bark container substrates with five proportions of coconut coir by volume. They measured the physical properties of three packed cores per formulation in a 15 cm porometer. This comparison selects the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea study. Table 1 reports that water retained at container capacity rose from 48% by volume with 25% coir to 59% with 65% coir. The authors saturated and drained each core and calculated retained water from wet and dry weights. The two means have different pairwise grouping letters, b and a. The overall test across five formulations gives P = 0.0006. Table 1 reports 29% air space for 25% coir and 21% for 65% coir, calculated from the drained water volume divided by core volume. The means have different grouping letters, a and b. The overall test gives P = 0.0300. Table 1 reports dry bulk densities of 0.16 and 0.11 g/cm³ for the 25% and 65% coir blends, respectively. The authors measured oven-dry mass per core volume. The two blends have distinct groups b and d in a five-formulation test with P &lt; 0.0001. These comparisons depend on packing, container height, and the specific bark and coir materials. Container capacity measures water remaining after free drainage. It cannot be equated with plant-available water. The total porosity comparison across all five formulations gave P = 0.0600.

## Findings

### F1: The pine-bark and coir experiment provides three directly measured physical responses in agricultural potting mixtures

minor / open / confirmed; issue key: pine-bark-coir-potting-mixture.

Basiri Jahromi and colleagues prepared pine-bark container substrates with five proportions of coconut coir by volume. They measured the physical properties of three packed cores per formulation in a 15 cm porometer. This comparison selects the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea study. Table 1 reports that water retained at container capacity rose from 48% by volume with 25% coir to 59% with 65% coir. The authors saturated and drained each core and calculated retained water from wet and dry weights. The two means have different pairwise grouping letters, b and a. The overall test across five formulations gives P = 0.0006. Table 1 reports 29% air space for 25% coir and 21% for 65% coir, calculated from the drained water volume divided by core volume. The means have different grouping letters, a and b. The overall test gives P = 0.0300. Table 1 reports dry bulk densities of 0.16 and 0.11 g/cm³ for the 25% and 65% coir blends, respectively. The authors measured oven-dry mass per core volume. The two blends have distinct groups b and d in a five-formulation test with P &lt; 0.0001. These comparisons depend on packing, container height, and the specific bark and coir materials. Container capacity measures water remaining after free drainage. It cannot be equated with plant-available water. The total porosity comparison across all five formulations gave P = 0.0600.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured 25% and 65% coir contrast to the agricultural potting mixture.

- Check the 25% and 65% rows, dimensions, units, grouping letters and number of replicate samples in the authors’ Table 1.
- Preserve both previous potting-medium graphs and compare the regenerated owner with its projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_potting_mixture.yaml; Native identity and source attestation | supports | Both selected mixtures contained two constituents and served as substrates for horticultural container production, matching the existing ENVO definition and GOLD potting-soil attestation. |
| E2 | https://doi.org/10.3390/w12020362; Materials and Methods, Physical properties, pp. 2–3. Table 1 and footnotes, p. 3. | supports | Three cores per formulation and measurements on the same packed material establish the 25% and 65% blend comparisons and the units for each substrate property. |

## Limits And Additional Notes

- These comparisons depend on packing, container height, and the specific bark and coir materials. Container capacity measures water remaining after free drainage. It cannot be equated with plant-available water. The total porosity comparison across all five formulations gave P = 0.0600.
- Each reported overall P value covers five formulations. Table 1 gives distinct letters for the particular pair retained here. The graph contains physical properties of the medium.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T092710Z-pine-bark-coir-potting-mixture
kind: record
repository: CultureBotAI/HabitatMech
title: Changing the coir fraction altered water capacity, air space and bulk density
  in a pine-bark potting mixture
started_at: '2026-12-16T09:25:27.404166Z'
finished_at: '2026-12-16T09:27:10.383620Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the USDA-hosted publisher PDF against the journal page
    and read the definitions, footnotes, significance groupings and material formulations
    in Table 1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 15 cm porometer cores, a pine-bark growing medium containing 65% coconut
  coir retained more water after drainage and had less air space and a lower dry bulk
  density than the medium containing 25% coir.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: d642bfcb99b1bc2a7a4e8fbebcafcb5ecdc82d0d8afa5acd9751d458d3066d36
    role: target
  - path: reviews/structured/20261210T200801Z-potting-extract-applied-graph-compost-gap/review.yaml
    sha256: 537c5d6f6dbb84c94deac0b0bb4fe9b01e6f1c158ca7b77cf3ec790d3f79ac44
    role: context
targets:
- target_id: ENVO:03000133
  label: agricultural potting mixture
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
scope:
  description: Basiri Jahromi and colleagues prepared pine-bark container substrates
    with five proportions of coconut coir by volume. They measured the physical properties
    of three packed cores per formulation in a 15 cm porometer. This comparison selects
    the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea
    study.
  selection: Both selected mixtures contained two constituents and served as substrates
    for horticultural container production, matching the existing ENVO definition
    and GOLD potting-soil attestation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000133
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Native identity and source attestation
  summary: Both selected mixtures contained two constituents and served as substrates
    for horticultural container production, matching the existing ENVO definition
    and GOLD potting-soil attestation.
  snapshot_sha256: d642bfcb99b1bc2a7a4e8fbebcafcb5ecdc82d0d8afa5acd9751d458d3066d36
  accessed_at: '2026-12-16T09:27:10.383620Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w12020362
  locator: Materials and Methods, Physical properties, pp. 2–3. Table 1 and footnotes,
    p. 3.
  summary: Three cores per formulation and measurements on the same packed material
    establish the 25% and 65% blend comparisons and the units for each substrate property.
  snapshot_sha256: 578f4cd5487c9f19c3e4ec3c7f6bc22c53afa421292ba1dd20298f25846fc101
  accessed_at: '2026-12-16T09:27:10.383620Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_potting_mixture.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/pine-bark-coir-potting-mixture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/pine-bark-coir-potting-mixture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/pine-bark-coir-potting-mixture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water and air volumes and dry density after changing the coir proportion
    of a potting mixture
  outcome: supported
  summary: Basiri Jahromi and colleagues prepared pine-bark container substrates with
    five proportions of coconut coir by volume. They measured the physical properties
    of three packed cores per formulation in a 15 cm porometer. This comparison selects
    the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea
    study. Table 1 reports that water retained at container capacity rose from 48%
    by volume with 25% coir to 59% with 65% coir. The authors saturated and drained
    each core and calculated retained water from wet and dry weights. The two means
    have different pairwise grouping letters, b and a. The overall test across five
    formulations gives P = 0.0006. Table 1 reports 29% air space for 25% coir and
    21% for 65% coir, calculated from the drained water volume divided by core volume.
    The means have different grouping letters, a and b. The overall test gives P =
    0.0300. Table 1 reports dry bulk densities of 0.16 and 0.11 g/cm³ for the 25%
    and 65% coir blends, respectively. The authors measured oven-dry mass per core
    volume. The two blends have distinct groups b and d in a five-formulation test
    with P < 0.0001. These comparisons depend on packing, container height, and the
    specific bark and coir materials. Container capacity measures water remaining
    after free drainage. It cannot be equated with plant-available water. The total
    porosity comparison across all five formulations gave P = 0.0600.
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: pine-bark-coir-potting-mixture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pine-bark and coir experiment provides three directly measured physical
    responses in agricultural potting mixtures
  description: Basiri Jahromi and colleagues prepared pine-bark container substrates
    with five proportions of coconut coir by volume. They measured the physical properties
    of three packed cores per formulation in a 15 cm porometer. This comparison selects
    the 25% and 65% coir blends, both used as growing media in the accompanying hydrangea
    study. Table 1 reports that water retained at container capacity rose from 48%
    by volume with 25% coir to 59% with 65% coir. The authors saturated and drained
    each core and calculated retained water from wet and dry weights. The two means
    have different pairwise grouping letters, b and a. The overall test across five
    formulations gives P = 0.0006. Table 1 reports 29% air space for 25% coir and
    21% for 65% coir, calculated from the drained water volume divided by core volume.
    The means have different grouping letters, a and b. The overall test gives P =
    0.0300. Table 1 reports dry bulk densities of 0.16 and 0.11 g/cm³ for the 25%
    and 65% coir blends, respectively. The authors measured oven-dry mass per core
    volume. The two blends have distinct groups b and d in a five-formulation test
    with P < 0.0001. These comparisons depend on packing, container height, and the
    specific bark and coir materials. Container capacity measures water remaining
    after free drainage. It cannot be equated with plant-available water. The total
    porosity comparison across all five formulations gave P = 0.0600.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured 25% and 65% coir contrast to the agricultural potting
    mixture.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the 25% and 65% rows, dimensions, units, grouping letters and number of
    replicate samples in the authors’ Table 1.
  - Preserve both previous potting-medium graphs and compare the regenerated owner
    with its projection.
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
limitations:
- These comparisons depend on packing, container height, and the specific bark and
  coir materials. Container capacity measures water remaining after free drainage.
  It cannot be equated with plant-available water. The total porosity comparison across
  all five formulations gave P = 0.0600.
- Each reported overall P value covers five formulations. Table 1 gives distinct letters
  for the particular pair retained here. The graph contains physical properties of
  the medium.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T200801Z-potting-extract-applied-graph-compost-gap
  relationship: The two earlier potting-mixture graphs cover biological assays and
    extract inoculation. This addition concerns directly measured properties of intact
    packed growing media.
```
