# Field warming and surface carbon dioxide efflux from root-excluded montane grassland soil

- Review: 20261216T032528Z-nilgiri-grassland-bulk-soil-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:23:49.936388Z
- Finished UTC: 2026-12-16T03:25:28.755801Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface carbon dioxide efflux was higher in passively warmed grassland plots in both root-exclusion treatments. The mixed-effects estimates compare warmed and adjacent ambient plots within each collar design. The study found a warming effect across the treatments and could not distinguish the three partitioning treatments statistically.

## Scope And Provenance

Root-exclusion collars refilled with local grassland soil at Avalanche in the Nilgiris Biosphere Reserve, Tamil Nadu, India. Surface carbon dioxide efflux was measured from November 2014 to January 2017.

Selection: Researchers sifted severed roots from excavated grassland soil before refilling the collars. Side mesh excluded fine roots in one treatment and solid sides excluded both roots and lateral arbuscular mycorrhizal hyphae in another. Both are physically defined bulk-soil compartments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0455b502 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml | generated | grassland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |

## Scientific And Domain Assessments

### Field warming and carbon dioxide efflux from root-excluded grassland bulk soil

evidence: supported. Targets: habitatmech:GOLD.af0455b502.

Figures 1 and 3 and Results section 3.2 link the fitted average efflux to each collar design. In the mesh-sided treatment it rose from 0.56 to 0.94 g CO₂ m⁻² h⁻¹, and in the solid-sided treatment from 0.46 to 0.87 g CO₂ m⁻² h⁻¹.

## Findings

### F1: The Nilgiri field study measured surface efflux separately in two root-excluded grassland soil compartments

minor / open / confirmed; issue key: nilgiri-grassland-bulk-soil-respiration.

Figures 1 and 3 and Results section 3.2 link the fitted average efflux to each collar design. In the mesh-sided treatment it rose from 0.56 to 0.94 g CO₂ m⁻² h⁻¹, and in the solid-sided treatment from 0.46 to 0.87 g CO₂ m⁻² h⁻¹.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired field warming comparison for the two root-excluded soil compartments.

- Use only the two root-excluded collar estimates. Report the model means with their original units and distinguish them from raw means pooled across all three treatments.
- Specify ambient and warmed conditions in that order, distinguish the two collar designs and preserve both 95% confidence intervals.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml; Native identity and source attestation | supports | Researchers sifted severed roots from excavated grassland soil before refilling the collars. Side mesh excluded fine roots in one treatment and solid sides excluded both roots and lateral arbuscular mycorrhizal hyphae in another. Both are physically defined bulk-soil compartments. |
| E2 | https://doi.org/10.1016/j.agrformet.2019.107619; Sections 2.2–2.3, 3.1–3.2 and 4, Table 1 and Figures 1 and 3. | supports | The two root-exclusion treatments had distinct collar sides. The authors report mixed-effects estimates and 95% confidence intervals for both in ambient and warmed plots. |

## Limits And Additional Notes

- Soil moisture was also lower under the warming chambers. The field treatment combines these microclimatic changes.
- Carbon dioxide from deeper roots could diffuse upward from beneath the 35 cm exclusion layer. The measurements quantify surface efflux and cannot isolate respiration by an individual organism or quantify net soil carbon loss.
- The partitioning treatments were statistically indistinguishable. The separate fitted fluxes cannot establish a hyphal contribution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T032528Z-nilgiri-grassland-bulk-soil-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Field warming and surface carbon dioxide efflux from root-excluded montane
  grassland soil
started_at: '2026-12-16T03:23:49.936388Z'
finished_at: '2026-12-16T03:25:28.755801Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface carbon dioxide efflux was higher in passively warmed grassland plots
  in both root-exclusion treatments. The mixed-effects estimates compare warmed and
  adjacent ambient plots within each collar design. The study found a warming effect
  across the treatments and could not distinguish the three partitioning treatments
  statistically.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
    sha256: f9f23ff085ee3146a4e4ac611732cdec8803ab42a37c8fe6de8685be89d196cc
    role: target
  - path: reviews/structured/20261211T123157Z-grassland-bulk-soil-graph-rebased/review.yaml
    sha256: 2bfa4692804b0d432475cf39c648ccb3f4a3c3114b2a3d440acc6a9a37d4512f
    role: context
targets:
- target_id: habitatmech:GOLD.af0455b502
  label: grassland bulk soil
  path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
scope:
  description: Root-exclusion collars refilled with local grassland soil at Avalanche
    in the Nilgiris Biosphere Reserve, Tamil Nadu, India. Surface carbon dioxide efflux
    was measured from November 2014 to January 2017.
  selection: Researchers sifted severed roots from excavated grassland soil before
    refilling the collars. Side mesh excluded fine roots in one treatment and solid
    sides excluded both roots and lateral arbuscular mycorrhizal hyphae in another.
    Both are physically defined bulk-soil compartments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0455b502
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  locator: Native identity and source attestation
  summary: Researchers sifted severed roots from excavated grassland soil before refilling
    the collars. Side mesh excluded fine roots in one treatment and solid sides excluded
    both roots and lateral arbuscular mycorrhizal hyphae in another. Both are physically
    defined bulk-soil compartments.
  snapshot_sha256: f9f23ff085ee3146a4e4ac611732cdec8803ab42a37c8fe6de8685be89d196cc
  accessed_at: '2026-12-16T03:25:28.755801Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2019.107619
  locator: Sections 2.2–2.3, 3.1–3.2 and 4, Table 1 and Figures 1 and 3.
  summary: The two root-exclusion treatments had distinct collar sides. The authors
    report mixed-effects estimates and 95% confidence intervals for both in ambient
    and warmed plots.
  snapshot_sha256: 860a9473239f3c212a68dae371e43eff185567d52dbbb0023d2bb46d2d5f02f6
  accessed_at: '2026-12-16T03:25:28.755801Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/nilgiri-grassland-bulk-soil-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/nilgiri-grassland-bulk-soil-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/nilgiri-grassland-bulk-soil-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field warming and carbon dioxide efflux from root-excluded grassland bulk
    soil
  outcome: supported
  summary: Figures 1 and 3 and Results section 3.2 link the fitted average efflux
    to each collar design. In the mesh-sided treatment it rose from 0.56 to 0.94 g
    CO₂ m⁻² h⁻¹, and in the solid-sided treatment from 0.46 to 0.87 g CO₂ m⁻² h⁻¹.
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: nilgiri-grassland-bulk-soil-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Nilgiri field study measured surface efflux separately in two root-excluded
    grassland soil compartments
  description: Figures 1 and 3 and Results section 3.2 link the fitted average efflux
    to each collar design. In the mesh-sided treatment it rose from 0.56 to 0.94 g
    CO₂ m⁻² h⁻¹, and in the solid-sided treatment from 0.46 to 0.87 g CO₂ m⁻² h⁻¹.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired field warming comparison for the two root-excluded soil
    compartments.
  finding_ids:
  - F1
  acceptance_checks:
  - Use only the two root-excluded collar estimates. Report the model means with their
    original units and distinguish them from raw means pooled across all three treatments.
  - Specify ambient and warmed conditions in that order, distinguish the two collar
    designs and preserve both 95% confidence intervals.
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
limitations:
- Soil moisture was also lower under the warming chambers. The field treatment combines
  these microclimatic changes.
- Carbon dioxide from deeper roots could diffuse upward from beneath the 35 cm exclusion
  layer. The measurements quantify surface efflux and cannot isolate respiration by
  an individual organism or quantify net soil carbon loss.
- The partitioning treatments were statistically indistinguishable. The separate fitted
  fluxes cannot establish a hyphal contribution.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123157Z-grassland-bulk-soil-graph-rebased
  relationship: The prior review documents the source identity and its existing qualifications.
```
