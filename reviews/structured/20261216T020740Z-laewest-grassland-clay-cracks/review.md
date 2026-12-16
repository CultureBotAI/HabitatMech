# Surface cracks across a Texas tallgrass prairie clay plot

- Review: 20261216T020740Z-laewest-grassland-clay-cracks
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:05:25.635520Z
- Finished UTC: 2026-12-16T02:07:40.341989Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated mapping found the largest crack area per unit ground area on local highs and slopes. Across the plot, crack width explained roughly half the variation in measured crack depth in a linear fit.

## Scope And Provenance

A 100 m² patch of Laewest clay with natural gilgai relief under native tallgrass in the Texas Gulf Coast Prairie, 1989–1998.

Selection: Both the clay texture and the grassland cover were identified for the plot where the cracks were mapped.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b17b82ecc | data/habitats/terrestrial/clay_grassland_soil.yaml | generated | clay grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |

## Scientific And Domain Assessments

### Field-observed cracking of grassland clay across gilgai relief

evidence: supported. Targets: habitatmech:GOLD.2b17b82ecc.

Observed crack area density and the potential for cracking are distinct. The reported linear depth–width relationship is an association across the study observations.

## Findings

### F1: Field-observed cracking of grassland clay across gilgai relief has direct field evidence

minor / open / confirmed; issue key: laewest-grassland-clay-cracks.

Observed crack area density and the potential for cracking are distinct. The reported linear depth–width relationship is an association across the study observations.

## Recommended Actions And Acceptance Checks

### ACT1

Add field measurements of crack area and geometry in prairie clay.

- Keep the 42 sampling dates separate from independent field plots.
- Distinguish observed crack area density on the highs and slopes from potential cracking in the lows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_grassland_soil.yaml; Native identity and source attestation | supports | Both the clay texture and the grassland cover were identified for the plot where the cracks were mapped. |
| E2 | https://doi.org/10.2136/sssaj2008.0081; Kishné et al. (2009), author abstract supplied by Wiley and deposited in Crossref, methods and observed crack geometry. | supports | Cracks were mapped on 42 dates across a single native tallgrass plot on Laewest clay. The authors separated microhighs, slopes and lows, and related crack width to measured depth. |

## Limits And Additional Notes

- These observations are from one 100 m² prairie plot. Its local highs and lows were naturally occurring.
- The depth–width association is descriptive. Its fit does not establish that crack width drives depth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T020740Z-laewest-grassland-clay-cracks
kind: record
repository: CultureBotAI/HabitatMech
title: Surface cracks across a Texas tallgrass prairie clay plot
started_at: '2026-12-16T02:05:25.635520Z'
finished_at: '2026-12-16T02:07:40.341989Z'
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
summary: Repeated mapping found the largest crack area per unit ground area on local
  highs and slopes. Across the plot, crack width explained roughly half the variation
  in measured crack depth in a linear fit.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_grassland_soil.yaml
    sha256: 6011f47440b4392f2edc3ae94d1b6fb546074084bc492b54607b7d34d6f62ecf
    role: target
  - path: reviews/structured/20261211T144145Z-clay-litter-co2-response/review.yaml
    sha256: 5eb828067991a62081c8a3e71a33702e586e487b6244b28314accf2f1562cf07
    role: context
targets:
- target_id: habitatmech:GOLD.2b17b82ecc
  label: clay grassland soil
  path: data/habitats/terrestrial/clay_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: A 100 m² patch of Laewest clay with natural gilgai relief under native
    tallgrass in the Texas Gulf Coast Prairie, 1989–1998.
  selection: Both the clay texture and the grassland cover were identified for the
    plot where the cracks were mapped.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b17b82ecc
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_grassland_soil.yaml
  locator: Native identity and source attestation
  summary: Both the clay texture and the grassland cover were identified for the plot
    where the cracks were mapped.
  snapshot_sha256: 6011f47440b4392f2edc3ae94d1b6fb546074084bc492b54607b7d34d6f62ecf
  accessed_at: '2026-12-16T02:07:40.341989Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2008.0081
  locator: Kishné et al. (2009), author abstract supplied by Wiley and deposited in
    Crossref, methods and observed crack geometry.
  summary: Cracks were mapped on 42 dates across a single native tallgrass plot on
    Laewest clay. The authors separated microhighs, slopes and lows, and related crack
    width to measured depth.
  snapshot_sha256: 728c95d2ea4094d155211368f88a944c2fe46e7b620343ad93bc8765eaed2f29
  accessed_at: '2026-12-16T02:07:40.341989Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/laewest-grassland-clay-cracks/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/laewest-grassland-clay-cracks/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/laewest-grassland-clay-cracks/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field-observed cracking of grassland clay across gilgai relief
  outcome: supported
  summary: Observed crack area density and the potential for cracking are distinct.
    The reported linear depth–width relationship is an association across the study
    observations.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: laewest-grassland-clay-cracks
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field-observed cracking of grassland clay across gilgai relief has direct
    field evidence
  description: Observed crack area density and the potential for cracking are distinct.
    The reported linear depth–width relationship is an association across the study
    observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field measurements of crack area and geometry in prairie clay.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the 42 sampling dates separate from independent field plots.
  - Distinguish observed crack area density on the highs and slopes from potential
    cracking in the lows.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- These observations are from one 100 m² prairie plot. Its local highs and lows were
  naturally occurring.
- The depth–width association is descriptive. Its fit does not establish that crack
  width drives depth.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T144145Z-clay-litter-co2-response
  relationship: The prior review documents the source identity and its existing qualifications.
```
