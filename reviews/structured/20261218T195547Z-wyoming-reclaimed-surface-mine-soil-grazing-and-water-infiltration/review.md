# Field infiltration and soil bulk density under grazing and grazing exclusion in reclaimed Wyoming surface mines

- Review: 20261218T195547Z-wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:52:54.698950Z
- Finished UTC: 2026-12-18T19:55:47.867383Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface bulk density and lower steady infiltration than the grazing-excluded area. Deeper soil density showed no detected difference between areas. Neither the infiltration nor the grazed–ungrazed bulk-density comparison distinguished the two management areas at Dave Johnston.

## Scope And Provenance

Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no link between the GOLD organism and either mine.

Selection: Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no link between the GOLD organism and either mine.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base de420cf8c5da482e2a6df9c683b40131c81da29c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.18caa9152c | data/habitats/terrestrial/reclaimed.yaml | generated | reclaimed surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |

## Scientific And Domain Assessments

### Field infiltration and soil bulk density under grazing and grazing exclusion in reclaimed Wyoming surface mines

evidence: supported. Targets: habitatmech:GOLD.18caa9152c.

Shrestha et al. sampled reclaimed surface coal mine soil during summer 2003 at Jacob’s Ranch and Dave Johnston in the Powder River Basin. Table 2 describes the soils sampled for the grazing comparison as reclaimed 11 and 26 years earlier, respectively. The nearby undisturbed soils were separate reference materials. Tables 2–3 distinguish established grazed areas from grazing-excluded areas. Jacob’s Ranch had experienced five years of short-duration grazing at high stocking rates. Dave Johnston had six years of longer-duration, low-to-moderate stocking. Six spatial sampling points per area came from three transects. The design does not establish six independent grazing assignments. At Jacob’s Ranch, steady surface infiltration was 3.350 mm/min in grazed soil and 6.958 mm/min in excluded soil (P=.0246). Adjacent native soil averaged 3.833 mm/min and differed significantly from neither area. The field method averaged the last two steady single-ring water-level decline rates. Figure 3 shows standard errors. The Jacob’s Ranch 0–5 cm dry bulk density was 1.462 g/cm³ in the grazed area and 1.255 g/cm³ in the excluded area (P=.0358). All three areas, including the native reference, had sandy clay loam soil. The density model detected a depth-by-area interaction (P=.011). Figure 2 shows grazed and excluded Jacob’s Ranch means of approximately 1.50 and 1.44 g/cm³ at 5–15 cm and 1.39 and 1.42 g/cm³ at 15–30 cm. All three areas shared uppercase A at each of these depths. Uppercase letters compare areas within the same depth. The Dave Johnston grazed and excluded areas both have letter a in Figure 3. Their means read approximately 3.5 and 4.3 mm/min, respectively. In this mine the grazed area was sandy clay loam and the excluded area was sandy loam. Statistically significant infiltration differences reported there concerned other management comparisons. At Dave Johnston the authors found no depth-by-treatment interaction and pooled bulk densities over 0–5, 5–15 and 15–30 cm. The paper reports no significant grazed–ungrazed difference. Its reported P=.0018 compares grazed soil with the adjacent native soil.

## Findings

### F1: Grazing and exclusion comparisons of measured infiltration and depth-specific density lack evidence on the reclaimed mine-soil record

minor / open / confirmed; issue key: wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration.

At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface bulk density and lower steady infiltration than the grazing-excluded area. Deeper soil density showed no detected difference between areas. Neither the infiltration nor the grazed–ungrazed bulk-density comparison distinguished the two management areas at Dave Johnston.

## Recommended Actions And Acceptance Checks

### ACT1

Add two field comparisons of soil infiltration and bulk density in managed surface-mine reclamations.

- Preserve the original source, three graphs and history.
- Check management-site sampling separately from individual points and cores.
- Keep the two mines distinct and retain deep-layer and second-mine comparisons.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.18caa9152c; Native reclaimed surface mine soil and GOLD path. | supports | Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no link between the GOLD organism and either mine. |
| E2 | DOI:10.21000/JASMR05011042; Original study, pp. 1042, 1046–1052, Tables 1–3 and Figures 1–3. | supports | At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface bulk density and lower steady infiltration than the grazing-excluded area. Deeper soil density showed no detected difference between areas. Neither the infiltration nor the grazed–ungrazed bulk-density comparison distinguished the two management areas at Dave Johnston. Within each management area, two points on each of three randomly positioned transects yielded six infiltration observations and six bulk-density samples per depth. The authors compared established areas within each mine. They describe neither random assignment of grazing nor multiple independently assigned paddocks per condition. Management duration, soil texture and reclamation age varied across mines. |
| E3 | DOI:10.21000/JASMR05011042; Figure 2, Jacob’s Ranch soil bulk density and depth comparisons. | supports | The Jacob’s Ranch 0–5 cm dry bulk density was 1.462 g/cm³ in the grazed area and 1.255 g/cm³ in the excluded area (P=.0358). All three areas, including the native reference, had sandy clay loam soil. The density model detected a depth-by-area interaction (P=.011). Figure 2 shows grazed and excluded Jacob’s Ranch means of approximately 1.50 and 1.44 g/cm³ at 5–15 cm and 1.39 and 1.42 g/cm³ at 15–30 cm. All three areas shared uppercase A at each of these depths. Uppercase letters compare areas within the same depth. |
| E4 | DOI:10.21000/JASMR05011042; Figure 3, site-specific infiltration comparisons. | supports | At Jacob’s Ranch, steady surface infiltration was 3.350 mm/min in grazed soil and 6.958 mm/min in excluded soil (P=.0246). Adjacent native soil averaged 3.833 mm/min and differed significantly from neither area. The field method averaged the last two steady single-ring water-level decline rates. Figure 3 shows standard errors. The Dave Johnston grazed and excluded areas both have letter a in Figure 3. Their means read approximately 3.5 and 4.3 mm/min, respectively. In this mine the grazed area was sandy clay loam and the excluded area was sandy loam. Statistically significant infiltration differences reported there concerned other management comparisons. |
| E5 | reviews/structured/20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity/review.yaml; Reviewed Oak Hill mine-soil strength and infiltration study. | supports | Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no link between the GOLD organism and either mine. |

## Limits And Additional Notes

- Within each management area, two points on each of three randomly positioned transects yielded six infiltration observations and six bulk-density samples per depth. The authors compared established areas within each mine. They describe neither random assignment of grazing nor multiple independently assigned paddocks per condition. Management duration, soil texture and reclamation age varied across mines.
- The study names the same field infiltration endpoint differently in the Figure 3 caption and Methods.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T195547Z-wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Field infiltration and soil bulk density under grazing and grazing exclusion
  in reclaimed Wyoming surface mines
started_at: '2026-12-18T19:52:54.698950Z'
finished_at: '2026-12-18T19:55:47.867383Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field design, checked grazed areas against
    their own mine and depth, inspected original figures, and obtained a separate
    reading of the field measurements and units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface
  bulk density and lower steady infiltration than the grazing-excluded area. Deeper
  soil density showed no detected difference between areas. Neither the infiltration
  nor the grazed–ungrazed bulk-density comparison distinguished the two management
  areas at Dave Johnston.
source:
  git_revision: de420cf8c5da482e2a6df9c683b40131c81da29c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/reclaimed.yaml
    sha256: 3106bbfe681765b258aa75ac8719221e4395a99c656bab82ccb9a7d9636eb86d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity/review.yaml
    sha256: 8c664878a182dc6b88afdb54e3ca3ecc5e6dfc71e7ee22916ea30c96c838b81f
    role: context
targets:
- target_id: habitatmech:GOLD.18caa9152c
  label: reclaimed surface mine soil
  path: data/habitats/terrestrial/reclaimed.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
scope:
  description: Shrestha, Stahl and Ingram measured soil at five reclaimed surface
    coal mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide
    independent geographic examples of the GOLD reclaimed surface-mine soil. The paper
    gives no link between the GOLD organism and either mine.
  selection: Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal
    mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent
    geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no
    link between the GOLD organism and either mine.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.18caa9152c
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.18caa9152c
  locator: Native reclaimed surface mine soil and GOLD path.
  summary: Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal
    mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent
    geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no
    link between the GOLD organism and either mine.
  snapshot_sha256: 3106bbfe681765b258aa75ac8719221e4395a99c656bab82ccb9a7d9636eb86d
  accessed_at: '2026-12-18T19:55:47.867383Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.21000/JASMR05011042
  locator: Original study, pp. 1042, 1046–1052, Tables 1–3 and Figures 1–3.
  summary: At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface
    bulk density and lower steady infiltration than the grazing-excluded area. Deeper
    soil density showed no detected difference between areas. Neither the infiltration
    nor the grazed–ungrazed bulk-density comparison distinguished the two management
    areas at Dave Johnston. Within each management area, two points on each of three
    randomly positioned transects yielded six infiltration observations and six bulk-density
    samples per depth. The authors compared established areas within each mine. They
    describe neither random assignment of grazing nor multiple independently assigned
    paddocks per condition. Management duration, soil texture and reclamation age
    varied across mines.
  snapshot_sha256: 612504334cff3a02ff24269fbda2bb03e402680405a8ab6db77f93b42c449428
  accessed_at: '2026-12-18T19:55:47.867383Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.21000/JASMR05011042
  locator: Figure 2, Jacob’s Ranch soil bulk density and depth comparisons.
  summary: The Jacob’s Ranch 0–5 cm dry bulk density was 1.462 g/cm³ in the grazed
    area and 1.255 g/cm³ in the excluded area (P=.0358). All three areas, including
    the native reference, had sandy clay loam soil. The density model detected a depth-by-area
    interaction (P=.011). Figure 2 shows grazed and excluded Jacob’s Ranch means of
    approximately 1.50 and 1.44 g/cm³ at 5–15 cm and 1.39 and 1.42 g/cm³ at 15–30
    cm. All three areas shared uppercase A at each of these depths. Uppercase letters
    compare areas within the same depth.
  snapshot_sha256: ee93f8682f3a2bf13dee8449b667877b23f4042b71f1e30397c0f4ae85644c44
  accessed_at: '2026-12-18T19:55:47.867383Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.21000/JASMR05011042
  locator: Figure 3, site-specific infiltration comparisons.
  summary: At Jacob’s Ranch, steady surface infiltration was 3.350 mm/min in grazed
    soil and 6.958 mm/min in excluded soil (P=.0246). Adjacent native soil averaged
    3.833 mm/min and differed significantly from neither area. The field method averaged
    the last two steady single-ring water-level decline rates. Figure 3 shows standard
    errors. The Dave Johnston grazed and excluded areas both have letter a in Figure
    3. Their means read approximately 3.5 and 4.3 mm/min, respectively. In this mine
    the grazed area was sandy clay loam and the excluded area was sandy loam. Statistically
    significant infiltration differences reported there concerned other management
    comparisons.
  snapshot_sha256: d6e2de350f0cae6b49e39bc5ece385cdfa90defc39c6d5e11004b29bd0def50e
  accessed_at: '2026-12-18T19:55:47.867383Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity/review.yaml
  locator: Reviewed Oak Hill mine-soil strength and infiltration study.
  summary: Shrestha, Stahl and Ingram measured soil at five reclaimed surface coal
    mines in Wyoming in 2003. Grazed and ungrazed areas at two mines provide independent
    geographic examples of the GOLD reclaimed surface-mine soil. The paper gives no
    link between the GOLD organism and either mine.
  snapshot_sha256: 8c664878a182dc6b88afdb54e3ca3ecc5e6dfc71e7ee22916ea30c96c838b81f
  accessed_at: '2026-12-18T19:55:47.867383Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field infiltration and soil bulk density under grazing and grazing exclusion
    in reclaimed Wyoming surface mines
  outcome: supported
  summary: Shrestha et al. sampled reclaimed surface coal mine soil during summer
    2003 at Jacob’s Ranch and Dave Johnston in the Powder River Basin. Table 2 describes
    the soils sampled for the grazing comparison as reclaimed 11 and 26 years earlier,
    respectively. The nearby undisturbed soils were separate reference materials.
    Tables 2–3 distinguish established grazed areas from grazing-excluded areas. Jacob’s
    Ranch had experienced five years of short-duration grazing at high stocking rates.
    Dave Johnston had six years of longer-duration, low-to-moderate stocking. Six
    spatial sampling points per area came from three transects. The design does not
    establish six independent grazing assignments. At Jacob’s Ranch, steady surface
    infiltration was 3.350 mm/min in grazed soil and 6.958 mm/min in excluded soil
    (P=.0246). Adjacent native soil averaged 3.833 mm/min and differed significantly
    from neither area. The field method averaged the last two steady single-ring water-level
    decline rates. Figure 3 shows standard errors. The Jacob’s Ranch 0–5 cm dry bulk
    density was 1.462 g/cm³ in the grazed area and 1.255 g/cm³ in the excluded area
    (P=.0358). All three areas, including the native reference, had sandy clay loam
    soil. The density model detected a depth-by-area interaction (P=.011). Figure
    2 shows grazed and excluded Jacob’s Ranch means of approximately 1.50 and 1.44
    g/cm³ at 5–15 cm and 1.39 and 1.42 g/cm³ at 15–30 cm. All three areas shared uppercase
    A at each of these depths. Uppercase letters compare areas within the same depth.
    The Dave Johnston grazed and excluded areas both have letter a in Figure 3. Their
    means read approximately 3.5 and 4.3 mm/min, respectively. In this mine the grazed
    area was sandy clay loam and the excluded area was sandy loam. Statistically significant
    infiltration differences reported there concerned other management comparisons.
    At Dave Johnston the authors found no depth-by-treatment interaction and pooled
    bulk densities over 0–5, 5–15 and 15–30 cm. The paper reports no significant grazed–ungrazed
    difference. Its reported P=.0018 compares grazed soil with the adjacent native
    soil.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: wyoming-reclaimed-surface-mine-soil-grazing-and-water-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Grazing and exclusion comparisons of measured infiltration and depth-specific
    density lack evidence on the reclaimed mine-soil record
  description: At Jacob’s Ranch, reclaimed soil in the grazed area had greater near-surface
    bulk density and lower steady infiltration than the grazing-excluded area. Deeper
    soil density showed no detected difference between areas. Neither the infiltration
    nor the grazed–ungrazed bulk-density comparison distinguished the two management
    areas at Dave Johnston.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add two field comparisons of soil infiltration and bulk density in
    managed surface-mine reclamations.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the original source, three graphs and history.
  - Check management-site sampling separately from individual points and cores.
  - Keep the two mines distinct and retain deep-layer and second-mine comparisons.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
limitations:
- Within each management area, two points on each of three randomly positioned transects
  yielded six infiltration observations and six bulk-density samples per depth. The
  authors compared established areas within each mine. They describe neither random
  assignment of grazing nor multiple independently assigned paddocks per condition.
  Management duration, soil texture and reclamation age varied across mines.
- The study names the same field infiltration endpoint differently in the Figure 3
  caption and Methods.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity
  relationship: The earlier Oak Hill study measured field tillage and soil strength.
    The Wyoming field observations relate grazing history to soil water infiltration
    and density.
```
