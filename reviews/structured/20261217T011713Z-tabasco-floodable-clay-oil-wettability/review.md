# Field moisture and potential water repellency in oil-affected clay at La Venta

- Review: 20261217T011713Z-tabasco-floodable-clay-oil-wettability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:15:37.138361Z
- Finished UTC: 2026-12-17T01:17:13.027203Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Near a La Venta pipeline, field samples with higher hydrocarbon concentrations showed stronger water repellency when tested dry. The marsh remained moist at the end of the dry season.

## Scope And Provenance

Organic-rich, floodable clay sampled near a pipeline in the La Venta marsh of Tabasco, Mexico.

Selection: The second site was a clayey Gleysol with chronic crude-oil leakage. The first site had sandy soil and a different land-use history.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9bfad712558e481c47608418441c4cacc675aa63.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1987807a0b | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml | generated | oil-contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |

## Scientific And Domain Assessments

### Field moisture and the association between hydrocarbons and dried-sample repellency in marsh clay

evidence: supported. Targets: habitatmech:GOLD.1987807a0b.

Adams and colleagues sampled the upper 25 cm of oil-affected marsh clay at several distances from the contamination source along a pipeline right-of-way near La Venta, Tabasco. The distant reference sample contained 8,950 mg/kg of measured extractable hydrocarbons. Values in nearer samples ranged from 10,600 to 20,980 mg/kg. The authors noted that natural organic compounds could contribute to the reference reading. In dried, screened clay the ethanol concentration needed for drop infiltration ranged from zero at the reference location to 3.6 mol/L closer to the source. Repellency severity was positively correlated with measured hydrocarbon concentration (R = 0.962). After ten dry weeks and four days before the first rains, soil moisture exceeded 80% of field capacity. The investigators observed no surface water repellency in the marsh.

## Findings

### F1: Potential repellency in dried clay increased along a marsh contamination gradient

minor / open / confirmed; issue key: tabasco-floodable-clay-oil-wettability.

Adams and colleagues sampled the upper 25 cm of oil-affected marsh clay at several distances from the contamination source along a pipeline right-of-way near La Venta, Tabasco. The distant reference sample contained 8,950 mg/kg of measured extractable hydrocarbons. Values in nearer samples ranged from 10,600 to 20,980 mg/kg. The authors noted that natural organic compounds could contribute to the reference reading. In dried, screened clay the ethanol concentration needed for drop infiltration ranged from zero at the reference location to 3.6 mol/L closer to the source. Repellency severity was positively correlated with measured hydrocarbon concentration (R = 0.962). After ten dry weeks and four days before the first rains, soil moisture exceeded 80% of field capacity. The investigators observed no surface water repellency in the marsh.

## Recommended Actions And Acceptance Checks

### ACT1

Add the gradient and clay-only wettability measurements together with the field observation.

- Verify soil texture and sampling depth.
- Read the clay-specific measurements and units.
- Distinguish the dry-sample assay from field moisture.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml; Native identity and source attestation | supports | The second site was a clayey Gleysol with chronic crude-oil leakage. The first site had sandy soil and a different land-use history. |
| E2 | https://doi.org/10.1007/BF03326040; Methods, second site and surface collection, p. 446. | supports | Adams and colleagues sampled the upper 25 cm of oil-affected marsh clay at several distances from the contamination source along a pipeline right-of-way near La Venta, Tabasco. |
| E3 | https://doi.org/10.1007/BF03326040; Results, hydrocarbon concentration in clayey soil, p. 449. | supports | The distant reference sample contained 8,950 mg/kg of measured extractable hydrocarbons. Values in nearer samples ranged from 10,600 to 20,980 mg/kg. The authors noted that natural organic compounds could contribute to the reference reading. |
| E4 | https://doi.org/10.1007/BF03326040; Results, water repellency in clayey soil, p. 449, and Figure 6, p. 451. | supports | In dried, screened clay the ethanol concentration needed for drop infiltration ranged from zero at the reference location to 3.6 mol/L closer to the source. Repellency severity was positively correlated with measured hydrocarbon concentration (R = 0.962). |
| E5 | https://doi.org/10.1007/BF03326040; Results, water repellency in clayey soil, p. 449, and field description, p. 446. | supports | After ten dry weeks and four days before the first rains, soil moisture exceeded 80% of field capacity. The investigators observed no surface water repellency in the marsh. |

## Limits And Additional Notes

- Distance, topography and soil organic matter varied. The concentration gradient was observational.
- The distant reference contained extractable material. Tests on dried samples characterize potential repellency.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T011713Z-tabasco-floodable-clay-oil-wettability
kind: record
repository: CultureBotAI/HabitatMech
title: Field moisture and potential water repellency in oil-affected clay at La Venta
started_at: '2026-12-17T01:15:37.138361Z'
finished_at: '2026-12-17T01:17:13.027203Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the second site, sampling depth, soil preparation and
    clay-only Figure 6 in the original paper archived by the University of Toronto.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Near a La Venta pipeline, field samples with higher hydrocarbon concentrations
  showed stronger water repellency when tested dry. The marsh remained moist at the
  end of the dry season.
source:
  git_revision: 9bfad712558e481c47608418441c4cacc675aa63
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
    sha256: 85ce17e2f913f03087c146ab545023995b47e2f9dce6fd43231bf92f40f78bd1
    role: target
  - path: reviews/structured/20261216T135623Z-tabasco-crude-oil-clay-soil/review.yaml
    sha256: f00628301b0bbeb615cc5dd25042d70ebd5999c39ee481eb8353206c04b9fd7f
    role: context
targets:
- target_id: habitatmech:GOLD.1987807a0b
  label: oil-contaminated clay soil
  path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Organic-rich, floodable clay sampled near a pipeline in the La Venta
    marsh of Tabasco, Mexico.
  selection: The second site was a clayey Gleysol with chronic crude-oil leakage.
    The first site had sandy soil and a different land-use history.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1987807a0b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  locator: Native identity and source attestation
  summary: The second site was a clayey Gleysol with chronic crude-oil leakage. The
    first site had sandy soil and a different land-use history.
  snapshot_sha256: 85ce17e2f913f03087c146ab545023995b47e2f9dce6fd43231bf92f40f78bd1
  accessed_at: '2026-12-17T01:17:13.027203Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF03326040
  locator: Methods, second site and surface collection, p. 446.
  summary: Adams and colleagues sampled the upper 25 cm of oil-affected marsh clay
    at several distances from the contamination source along a pipeline right-of-way
    near La Venta, Tabasco.
  snapshot_sha256: 02b6c2d2b743bf1ab008558a6dc8427239c2c2034873e573d1fb433efc2067ee
  accessed_at: '2026-12-17T01:17:13.027203Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/BF03326040
  locator: Results, hydrocarbon concentration in clayey soil, p. 449.
  summary: The distant reference sample contained 8,950 mg/kg of measured extractable
    hydrocarbons. Values in nearer samples ranged from 10,600 to 20,980 mg/kg. The
    authors noted that natural organic compounds could contribute to the reference
    reading.
  snapshot_sha256: 02b6c2d2b743bf1ab008558a6dc8427239c2c2034873e573d1fb433efc2067ee
  accessed_at: '2026-12-17T01:17:13.027203Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/BF03326040
  locator: Results, water repellency in clayey soil, p. 449, and Figure 6, p. 451.
  summary: In dried, screened clay the ethanol concentration needed for drop infiltration
    ranged from zero at the reference location to 3.6 mol/L closer to the source.
    Repellency severity was positively correlated with measured hydrocarbon concentration
    (R = 0.962).
  snapshot_sha256: 02b6c2d2b743bf1ab008558a6dc8427239c2c2034873e573d1fb433efc2067ee
  accessed_at: '2026-12-17T01:17:13.027203Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/BF03326040
  locator: Results, water repellency in clayey soil, p. 449, and field description,
    p. 446.
  summary: After ten dry weeks and four days before the first rains, soil moisture
    exceeded 80% of field capacity. The investigators observed no surface water repellency
    in the marsh.
  snapshot_sha256: 02b6c2d2b743bf1ab008558a6dc8427239c2c2034873e573d1fb433efc2067ee
  accessed_at: '2026-12-17T01:17:13.027203Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tabasco-floodable-clay-oil-wettability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tabasco-floodable-clay-oil-wettability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tabasco-floodable-clay-oil-wettability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field moisture and the association between hydrocarbons and dried-sample
    repellency in marsh clay
  outcome: supported
  summary: Adams and colleagues sampled the upper 25 cm of oil-affected marsh clay
    at several distances from the contamination source along a pipeline right-of-way
    near La Venta, Tabasco. The distant reference sample contained 8,950 mg/kg of
    measured extractable hydrocarbons. Values in nearer samples ranged from 10,600
    to 20,980 mg/kg. The authors noted that natural organic compounds could contribute
    to the reference reading. In dried, screened clay the ethanol concentration needed
    for drop infiltration ranged from zero at the reference location to 3.6 mol/L
    closer to the source. Repellency severity was positively correlated with measured
    hydrocarbon concentration (R = 0.962). After ten dry weeks and four days before
    the first rains, soil moisture exceeded 80% of field capacity. The investigators
    observed no surface water repellency in the marsh.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tabasco-floodable-clay-oil-wettability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Potential repellency in dried clay increased along a marsh contamination
    gradient
  description: Adams and colleagues sampled the upper 25 cm of oil-affected marsh
    clay at several distances from the contamination source along a pipeline right-of-way
    near La Venta, Tabasco. The distant reference sample contained 8,950 mg/kg of
    measured extractable hydrocarbons. Values in nearer samples ranged from 10,600
    to 20,980 mg/kg. The authors noted that natural organic compounds could contribute
    to the reference reading. In dried, screened clay the ethanol concentration needed
    for drop infiltration ranged from zero at the reference location to 3.6 mol/L
    closer to the source. Repellency severity was positively correlated with measured
    hydrocarbon concentration (R = 0.962). After ten dry weeks and four days before
    the first rains, soil moisture exceeded 80% of field capacity. The investigators
    observed no surface water repellency in the marsh.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the gradient and clay-only wettability measurements together with
    the field observation.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify soil texture and sampling depth.
  - Read the clay-specific measurements and units.
  - Distinguish the dry-sample assay from field moisture.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- Distance, topography and soil organic matter varied. The concentration gradient
  was observational.
- The distant reference contained extractable material. Tests on dried samples characterize
  potential repellency.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T135623Z-tabasco-crude-oil-clay-soil
  relationship: The prior experiment added grades of oil to collected clay. The La
    Venta study examined an existing contamination gradient and field moisture.
```
