# Grassland surface soil releases a short pulse of tracer-enriched carbon dioxide after rewetting

- Review: 20261218T174436Z-sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T17:42:35.536566Z
- Finished UTC: 2026-12-18T17:44:36.477948Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rewetting briefly increased respiration and the carbon-14 enrichment of respired CO₂. Unfumigated soil yielded more extractable organic carbon while measured microbial biomass carbon showed no significant change.

## Scope And Provenance

Ground-collected clay loam from an annual grassland and short-term respiration and carbon extraction after experimental rewetting.

Selection: The source explicitly separates annual grassland surface soil from nearby soil beneath oak canopies. Grassland values are used for respiration totals and the peak increase.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b4b6a45babcb8bd040bdd2fc46db15279470ed7c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005750 | data/habitats/terrestrial/grassland_soil.yaml | generated | grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005750 | The native validation passed. |
| overlay | passed | True | ENVO:00005750 | The native validation passed. |
| strict | passed | True | ENVO:00005750 | The native validation passed. |

## Scientific And Domain Assessments

### Grassland surface soil releases a short pulse of tracer-enriched carbon dioxide after rewetting

evidence: supported. Targets: ENVO:00005750.

The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve. This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four replicate soil samples were monitored through drying and rewetting in the laboratory. Grassland soil respiration rose by up to 370% relative to its rate before drying. Respiration returned to the earlier rate after approximately 5–6 days in both soil types. Grassland samples released 36 µg CO₂-C per gram of soil in the six days after rewetting, compared with 29 µg per gram across an equivalent predrying interval. The authors estimated the excess by subtraction at 7 µg per gram. Radiolabelled carbon release returned to its predrying rate in approximately 1–3 days. Immediately after rewetting, the carbon-14 enrichment of respired CO₂ was 2–3 times its predrying value. These reported ranges cover the grassland and oak soils. In grassland soil, organic carbon in unfumigated extracts rose from about 20 µg C per gram of soil one day before drying to about 45 µg C per gram immediately after rewetting (Fig. 5a, approximate bar heights). Extractable carbon-14 enrichment showed no significant change across the three harvests (Fig. 5b). In both soils, the extractable microbial biomass carbon and its tracer enrichment showed no significant difference between the day before drying and immediately after rewetting. This comparison measures the extractable pool.

## Findings

### F1: Grassland soil rewetting changes respiration and extractable carbon on different time scales

minor / open / confirmed; issue key: sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse.

The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve. This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four replicate soil samples were monitored through drying and rewetting in the laboratory. Grassland soil respiration rose by up to 370% relative to its rate before drying. Respiration returned to the earlier rate after approximately 5–6 days in both soil types. Grassland samples released 36 µg CO₂-C per gram of soil in the six days after rewetting, compared with 29 µg per gram across an equivalent predrying interval. The authors estimated the excess by subtraction at 7 µg per gram. Radiolabelled carbon release returned to its predrying rate in approximately 1–3 days. Immediately after rewetting, the carbon-14 enrichment of respired CO₂ was 2–3 times its predrying value. These reported ranges cover the grassland and oak soils. In grassland soil, organic carbon in unfumigated extracts rose from about 20 µg C per gram of soil one day before drying to about 45 µg C per gram immediately after rewetting (Fig. 5a, approximate bar heights). Extractable carbon-14 enrichment showed no significant change across the three harvests (Fig. 5b). In both soils, the extractable microbial biomass carbon and its tracer enrichment showed no significant difference between the day before drying and immediately after rewetting. This comparison measures the extractable pool.

## Recommended Actions And Acceptance Checks

### ACT1

Add gas flux, radiotracer and carbon pool measurements from the Sedgwick annual grassland soil experiment.

- Keep grassland respiration totals distinct from the oak-soil totals.
- Check the tracer measurement and extraction results against the original results and Figs. 3–5.
- Preserve the four earlier grassland graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_soil.yaml; Native identity and source attestation | supports | The source explicitly separates annual grassland surface soil from nearby soil beneath oak canopies. Grassland values are used for respiration totals and the peak increase. |
| E2 | https://doi.org/10.2136/sssaj2003.7980; Methods, p. 799 | supports | The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve. This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four replicate soil samples were monitored through drying and rewetting in the laboratory. |
| E3 | https://doi.org/10.2136/sssaj2003.7980; Results, p. 800, Fig. 2 | supports | Grassland soil respiration rose by up to 370% relative to its rate before drying. Respiration returned to the earlier rate after approximately 5–6 days in both soil types. |
| E4 | https://doi.org/10.2136/sssaj2003.7980; Results, p. 800, Fig. 2 | supports | Grassland samples released 36 µg CO₂-C per gram of soil in the six days after rewetting, compared with 29 µg per gram across an equivalent predrying interval. The authors estimated the excess by subtraction at 7 µg per gram. |
| E5 | https://doi.org/10.2136/sssaj2003.7980; Results, p. 800, Fig. 3a–b | supports | Radiolabelled carbon release returned to its predrying rate in approximately 1–3 days. Immediately after rewetting, the carbon-14 enrichment of respired CO₂ was 2–3 times its predrying value. These reported ranges cover the grassland and oak soils. |
| E6 | https://doi.org/10.2136/sssaj2003.7980; Results, p. 801, Fig. 5 | supports | In grassland soil, organic carbon in unfumigated extracts rose from about 20 µg C per gram of soil one day before drying to about 45 µg C per gram immediately after rewetting (Fig. 5a, approximate bar heights). Extractable carbon-14 enrichment showed no significant change across the three harvests (Fig. 5b). |
| E7 | https://doi.org/10.2136/sssaj2003.7980; Results, p. 800, Fig. 4 | supports | In both soils, the extractable microbial biomass carbon and its tracer enrichment showed no significant difference between the day before drying and immediately after rewetting. This comparison measures the extractable pool. |

## Limits And Additional Notes

- The six-day excess is a before-and-after difference. The tracer supports a microbial contribution but does not identify individual solutes or demonstrate cell lysis.
- The 1–3 day tracer and 5–6 day total-respiration intervals are reported for both soils. The oak-only flux values are excluded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T174436Z-sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse
kind: record
repository: CultureBotAI/HabitatMech
title: Grassland surface soil releases a short pulse of tracer-enriched carbon dioxide
  after rewetting
started_at: '2026-12-18T17:42:35.536566Z'
finished_at: '2026-12-18T17:44:36.477948Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original results against Figs. 2–5. Compared the
    soil origin, four existing graphs and the matched grassland and oak results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rewetting briefly increased respiration and the carbon-14 enrichment of respired
  CO₂. Unfumigated soil yielded more extractable organic carbon while measured microbial
  biomass carbon showed no significant change.
source:
  git_revision: b4b6a45babcb8bd040bdd2fc46db15279470ed7c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 6f221ca2174de1fdc414a96c361512dccc82df55c81ae0c56b89dbae6affcb12
    role: target
  - path: reviews/structured/20261218T024130Z-california-grassland-soil-wetting-growth-and-respiration/review.yaml
    sha256: b0ba402fede5aa116c747981487fd89e3f7a06f02deae0495444491a411c2c13
    role: context
targets:
- target_id: ENVO:00005750
  label: grassland soil
  path: data/habitats/terrestrial/grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Ground-collected clay loam from an annual grassland and short-term
    respiration and carbon extraction after experimental rewetting.
  selection: The source explicitly separates annual grassland surface soil from nearby
    soil beneath oak canopies. Grassland values are used for respiration totals and
    the peak increase.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005750
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_soil.yaml
  locator: Native identity and source attestation
  summary: The source explicitly separates annual grassland surface soil from nearby
    soil beneath oak canopies. Grassland values are used for respiration totals and
    the peak increase.
  snapshot_sha256: 6f221ca2174de1fdc414a96c361512dccc82df55c81ae0c56b89dbae6affcb12
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Methods, p. 799
  summary: The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve.
    This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four
    replicate soil samples were monitored through drying and rewetting in the laboratory.
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Results, p. 800, Fig. 2
  summary: Grassland soil respiration rose by up to 370% relative to its rate before
    drying. Respiration returned to the earlier rate after approximately 5–6 days
    in both soil types.
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Results, p. 800, Fig. 2
  summary: Grassland samples released 36 µg CO₂-C per gram of soil in the six days
    after rewetting, compared with 29 µg per gram across an equivalent predrying interval.
    The authors estimated the excess by subtraction at 7 µg per gram.
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Results, p. 800, Fig. 3a–b
  summary: Radiolabelled carbon release returned to its predrying rate in approximately
    1–3 days. Immediately after rewetting, the carbon-14 enrichment of respired CO₂
    was 2–3 times its predrying value. These reported ranges cover the grassland and
    oak soils.
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Results, p. 801, Fig. 5
  summary: In grassland soil, organic carbon in unfumigated extracts rose from about
    20 µg C per gram of soil one day before drying to about 45 µg C per gram immediately
    after rewetting (Fig. 5a, approximate bar heights). Extractable carbon-14 enrichment
    showed no significant change across the three harvests (Fig. 5b).
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2003.7980
  locator: Results, p. 800, Fig. 4
  summary: In both soils, the extractable microbial biomass carbon and its tracer
    enrichment showed no significant difference between the day before drying and
    immediately after rewetting. This comparison measures the extractable pool.
  snapshot_sha256: d7e3cd946ff243b287e6388442893e4fe2c1d489f812b6495a3574ef9f6f0d24
  accessed_at: '2026-12-18T17:44:36.477948Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Grassland surface soil releases a short pulse of tracer-enriched carbon dioxide
    after rewetting
  outcome: supported
  summary: The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve.
    This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four
    replicate soil samples were monitored through drying and rewetting in the laboratory.
    Grassland soil respiration rose by up to 370% relative to its rate before drying.
    Respiration returned to the earlier rate after approximately 5–6 days in both
    soil types. Grassland samples released 36 µg CO₂-C per gram of soil in the six
    days after rewetting, compared with 29 µg per gram across an equivalent predrying
    interval. The authors estimated the excess by subtraction at 7 µg per gram. Radiolabelled
    carbon release returned to its predrying rate in approximately 1–3 days. Immediately
    after rewetting, the carbon-14 enrichment of respired CO₂ was 2–3 times its predrying
    value. These reported ranges cover the grassland and oak soils. In grassland soil,
    organic carbon in unfumigated extracts rose from about 20 µg C per gram of soil
    one day before drying to about 45 µg C per gram immediately after rewetting (Fig.
    5a, approximate bar heights). Extractable carbon-14 enrichment showed no significant
    change across the three harvests (Fig. 5b). In both soils, the extractable microbial
    biomass carbon and its tracer enrichment showed no significant difference between
    the day before drying and immediately after rewetting. This comparison measures
    the extractable pool.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: sedgwick-grassland-soil-rewetting-and-carbon-isotope-pulse
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Grassland soil rewetting changes respiration and extractable carbon on different
    time scales
  description: The study used the upper 0–10 cm of annual grassland at Sedgwick Reserve.
    This clay loam had pH 6.5 in water, 2% total carbon and 0.2% total nitrogen. Four
    replicate soil samples were monitored through drying and rewetting in the laboratory.
    Grassland soil respiration rose by up to 370% relative to its rate before drying.
    Respiration returned to the earlier rate after approximately 5–6 days in both
    soil types. Grassland samples released 36 µg CO₂-C per gram of soil in the six
    days after rewetting, compared with 29 µg per gram across an equivalent predrying
    interval. The authors estimated the excess by subtraction at 7 µg per gram. Radiolabelled
    carbon release returned to its predrying rate in approximately 1–3 days. Immediately
    after rewetting, the carbon-14 enrichment of respired CO₂ was 2–3 times its predrying
    value. These reported ranges cover the grassland and oak soils. In grassland soil,
    organic carbon in unfumigated extracts rose from about 20 µg C per gram of soil
    one day before drying to about 45 µg C per gram immediately after rewetting (Fig.
    5a, approximate bar heights). Extractable carbon-14 enrichment showed no significant
    change across the three harvests (Fig. 5b). In both soils, the extractable microbial
    biomass carbon and its tracer enrichment showed no significant difference between
    the day before drying and immediately after rewetting. This comparison measures
    the extractable pool.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00005750
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add gas flux, radiotracer and carbon pool measurements from the Sedgwick
    annual grassland soil experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep grassland respiration totals distinct from the oak-soil totals.
  - Check the tracer measurement and extraction results against the original results
    and Figs. 3–5.
  - Preserve the four earlier grassland graphs.
  target_ids:
  - ENVO:00005750
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
limitations:
- The six-day excess is a before-and-after difference. The tracer supports a microbial
  contribution but does not identify individual solutes or demonstrate cell lysis.
- The 1–3 day tracer and 5–6 day total-respiration intervals are reported for both
  soils. The oak-only flux values are excluded.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T024130Z-california-grassland-soil-wetting-growth-and-respiration
  relationship: follows_up
```
