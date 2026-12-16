# Soil organic carbon stocks at Chesapeake Bay salt-marsh and forest boundaries

- Review: 20261216T051524Z-chesapeake-marsh-forest-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:13:39.171231Z
- Finished UTC: 2026-12-16T05:15:24.904397Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across four Chesapeake Bay sites, transition-zone soils held more organic carbon per square metre than soils in the three forest zones. Within the transition-zone profile, the interval from 10 cm to parent material held more carbon per square metre than the upper 10 cm.

## Scope And Provenance

Soils in the authors’ transition zone at Goodwin Island, Phillips Creek, Monie Bay and Moneystump Swamp. Adjacent marsh and forest plots provide the spatial comparisons.

Selection: The transition zone lies between tidal salt marsh and upland forest. About half its standing trees had died, and marsh vegetation occupied the understory. The field measurements supply an example for GOLD ecosystem 8254.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c9a78faa131e4a0d5463efae299356c52fc024fb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |

## Scientific And Domain Assessments

### Depth-resolved soil carbon stocks at the Chesapeake marsh–forest boundary

evidence: supported. Targets: habitatmech:GOLD.0bf8cdd127.

Figure 2d assigns the transition zone and high marsh to group I and all three forest zones to group II for whole-profile soil carbon stock. The deep segment of the mean transition-zone bar exceeds its shallow segment. The figure provides no within-profile significance test for that contrast.

## Findings

### F1: Four Chesapeake Bay marsh–forest boundaries have depth-resolved measurements for transition-zone soil carbon

minor / open / confirmed; issue key: chesapeake-marsh-forest-soil.

Figure 2d assigns the transition zone and high marsh to group I and all three forest zones to group II for whole-profile soil carbon stock. The deep segment of the mean transition-zone bar exceeds its shallow segment. The figure provides no within-profile significance test for that contrast.

## Recommended Actions And Acceptance Checks

### ACT1

Add the four-site field measurements of transition-zone soil carbon stock alongside the Goodwin Islands laboratory isotope study.

- Verify transition-zone vegetation and the three soil samples per plot in Methods 2.1–2.2.
- Read the group labels and relative segment heights directly from the soil-only panel in Figure 2d.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh.yaml; Native identity and source attestation | supports | The transition zone lies between tidal salt marsh and upland forest. About half its standing trees had died, and marsh vegetation occupied the understory. The field measurements supply an example for GOLD ecosystem 8254. |
| E2 | https://doi.org/10.1029/2021GL092420; Sections 2.1, 2.2 and 3.1, and Figure 2d with its caption. | supports | Smith and Kirwan measured soil carbon stocks by depth interval and vegetation zone. The published bars give four-site means. |

## Limits And Additional Notes

- The observations compare vegetation zones in space. A change through time, an annual accumulation rate, and a causal effect of salinity cannot be estimated from this comparison.
- The deeper interval ends at parent material and varies in thickness. Its areal stock cannot be interpreted as carbon concentration. The authors dated separate cores collected in the high marsh.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T051524Z-chesapeake-marsh-forest-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Soil organic carbon stocks at Chesapeake Bay salt-marsh and forest boundaries
started_at: '2026-12-16T05:13:39.171231Z'
finished_at: '2026-12-16T05:15:24.904397Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared Methods 2.1–2.2 with the depth intervals, zone labels,
    stacked bars and statistical groupings in Figure 2d of the original author manuscript.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across four Chesapeake Bay sites, transition-zone soils held more organic
  carbon per square metre than soils in the three forest zones. Within the transition-zone
  profile, the interval from 10 cm to parent material held more carbon per square
  metre than the upper 10 cm.
source:
  git_revision: c9a78faa131e4a0d5463efae299356c52fc024fb
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: a4048b7eea5d8e8ab97fb1550924203777d84be1aa5400bebd3b59676a0cdbea
    role: target
  - path: reviews/structured/20261215T121841Z-wilson-transition-soil-assay-design/review.yaml
    sha256: 2fe1db490cf4c2fddfd1e92222bf0c9bf31b5112155b1c495c4af637a47813d6
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  label: wetland-upland transition salt marsh soil
  path: data/habitats/terrestrial/salt_marsh.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
scope:
  description: Soils in the authors’ transition zone at Goodwin Island, Phillips Creek,
    Monie Bay and Moneystump Swamp. Adjacent marsh and forest plots provide the spatial
    comparisons.
  selection: The transition zone lies between tidal salt marsh and upland forest.
    About half its standing trees had died, and marsh vegetation occupied the understory.
    The field measurements supply an example for GOLD ecosystem 8254.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh.yaml
  locator: Native identity and source attestation
  summary: The transition zone lies between tidal salt marsh and upland forest. About
    half its standing trees had died, and marsh vegetation occupied the understory.
    The field measurements supply an example for GOLD ecosystem 8254.
  snapshot_sha256: a4048b7eea5d8e8ab97fb1550924203777d84be1aa5400bebd3b59676a0cdbea
  accessed_at: '2026-12-16T05:15:24.904397Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2021GL092420
  locator: Sections 2.1, 2.2 and 3.1, and Figure 2d with its caption.
  summary: Smith and Kirwan measured soil carbon stocks by depth interval and vegetation
    zone. The published bars give four-site means.
  snapshot_sha256: 5cf97c0c249f84cfec222eeb8f8956204f6e914556b52fb794e415796748b839
  accessed_at: '2026-12-16T05:15:24.904397Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chesapeake-marsh-forest-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chesapeake-marsh-forest-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chesapeake-marsh-forest-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth-resolved soil carbon stocks at the Chesapeake marsh–forest boundary
  outcome: supported
  summary: Figure 2d assigns the transition zone and high marsh to group I and all
    three forest zones to group II for whole-profile soil carbon stock. The deep segment
    of the mean transition-zone bar exceeds its shallow segment. The figure provides
    no within-profile significance test for that contrast.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: chesapeake-marsh-forest-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Four Chesapeake Bay marsh–forest boundaries have depth-resolved measurements
    for transition-zone soil carbon
  description: Figure 2d assigns the transition zone and high marsh to group I and
    all three forest zones to group II for whole-profile soil carbon stock. The deep
    segment of the mean transition-zone bar exceeds its shallow segment. The figure
    provides no within-profile significance test for that contrast.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four-site field measurements of transition-zone soil carbon
    stock alongside the Goodwin Islands laboratory isotope study.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify transition-zone vegetation and the three soil samples per plot in Methods
    2.1–2.2.
  - Read the group labels and relative segment heights directly from the soil-only
    panel in Figure 2d.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
limitations:
- The observations compare vegetation zones in space. A change through time, an annual
  accumulation rate, and a causal effect of salinity cannot be estimated from this
  comparison.
- The deeper interval ends at parent material and varies in thickness. Its areal stock
  cannot be interpreted as carbon concentration. The authors dated separate cores
  collected in the high marsh.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T121841Z-wilson-transition-soil-assay-design
  relationship: The previous review classified the Goodwin transition-soil isotope
    incubation. The four-site soil carbon stock survey is a separate field study.
```
