# Farming system and aggregate stability in arable soil at Therwil

- Review: 20261217T075839Z-therwil-silt-loam-aggregate-stability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:56:48.624785Z
- Finished UTC: 2026-12-17T07:58:39.432738Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the DOK arable-soil experiment at Therwil, soil from the two organic systems showed higher percolation stability than soil from conventionally manured plots. Differences in wet-sieved aggregate stability depended on the farming system and whether the soil was moist or dried.

## Scope And Provenance

Aggregate stability of cultivated soil at the Swiss DOK field experiment.

Selection: The authors document a long history of cultivation and the soil material used in the stability tests. The primary paper identifies silt loam on alluvial loess.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 23a96cc6d8bbf7a2c10d0af620ff1e4c118322a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005742 | The native validation passed. |
| overlay | passed | True | ENVO:00005742 | The native validation passed. |
| strict | passed | True | ENVO:00005742 | The native validation passed. |

## Scientific And Domain Assessments

### Farming systems and stability of arable soil aggregates

evidence: supported. Targets: ENVO:00005742.

The DOK trial at Therwil assigned farming systems to plots on long-cultivated arable soil. Crop rotations and tillage were similar across systems, while fertilization and plant protection differed. The 1993 percolation test gave about 30% greater aggregate stability in the two organic systems than in the conventional system receiving manure. The conventional manured reference was 43 mL per minute. In 1999, wet sieving of field-moist soil showed a larger proportion of aggregates above 250 μm in the biodynamic plots than in the conventional manured reference. The bio-organic plots lay close to the reference. With dried samples, the investigators reported that wet sieving could no longer distinguish aggregate stability between farming systems.

## Findings

### F1: The Therwil field trial distinguishes management effects by aggregate-stability method

minor / open / confirmed; issue key: therwil-silt-loam-aggregate-stability.

The DOK trial at Therwil assigned farming systems to plots on long-cultivated arable soil. Crop rotations and tillage were similar across systems, while fertilization and plant protection differed. The 1993 percolation test gave about 30% greater aggregate stability in the two organic systems than in the conventional system receiving manure. The conventional manured reference was 43 mL per minute. In 1999, wet sieving of field-moist soil showed a larger proportion of aggregates above 250 μm in the biodynamic plots than in the conventional manured reference. The bio-organic plots lay close to the reference. With dried samples, the investigators reported that wet sieving could no longer distinguish aggregate stability between farming systems.

## Recommended Actions And Acceptance Checks

### ACT1

Add the plot comparison and the assay-specific outcomes, including the result for dried soil.

- Check the randomized field context and the conventional manured reference.
- Verify the years, methods and differences against the two panels on page 10.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; Native identity and source attestation | supports | The authors document a long history of cultivation and the soil material used in the stability tests. The primary paper identifies silt loam on alluvial loess. |
| E2 | https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf; Pages 3–4, experimental design | supports | The DOK trial at Therwil assigned farming systems to plots on long-cultivated arable soil. Crop rotations and tillage were similar across systems, while fertilization and plant protection differed. |
| E3 | https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf; Page 10, 1993 percolation panel, treatment key on page 2 | supports | The 1993 percolation test gave about 30% greater aggregate stability in the two organic systems than in the conventional system receiving manure. The conventional manured reference was 43 mL per minute. |
| E4 | https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf; Page 10, 1999 field-moist wet-sieving panel | supports | In 1999, wet sieving of field-moist soil showed a larger proportion of aggregates above 250 μm in the biodynamic plots than in the conventional manured reference. The bio-organic plots lay close to the reference. |
| E5 | https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf; Page 10, caption on dried samples | supports | With dried samples, the investigators reported that wet sieving could no longer distinguish aggregate stability between farming systems. |
| E6 | https://doi.org/10.1016/S0167-8809(98)00113-3; Investigators’ abstract, site and measurements in 1992–1993 | supports | The field trial compared management of silt loam on alluvial loess. Percolation distinguished systems more clearly than splash erosion and rainfall simulation. |

## Limits And Additional Notes

- The systems combine fertilization and plant protection. Their individual contributions cannot be isolated.
- Percolation and field-moist wet sieving were reported for different years. Neither endpoint directly measures field soil loss.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T075839Z-therwil-silt-loam-aggregate-stability
kind: record
repository: CultureBotAI/HabitatMech
title: Farming system and aggregate stability in arable soil at Therwil
started_at: '2026-12-17T07:56:48.624785Z'
finished_at: '2026-12-17T07:58:39.432738Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the trial design, treatment key and original 1993 and 1999
    data panels. Checked the site and percolation findings against the investigators’
    journal abstract.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the DOK arable-soil experiment at Therwil, soil from the two organic systems
  showed higher percolation stability than soil from conventionally manured plots.
  Differences in wet-sieved aggregate stability depended on the farming system and
  whether the soil was moist or dried.
source:
  git_revision: 23a96cc6d8bbf7a2c10d0af620ff1e4c118322a4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: 29be05e6c47ecebc54e9cebf356be65ae64ee49cbdd5211c1e6f15cd99b12cd6
    role: target
  - path: reviews/structured/20261217T011205Z-risuty-arable-soil-erosion/review.yaml
    sha256: b9f43b7a09075181848a1748ccbb59b4aea06519393e72e16e03dfa7caf4e340
    role: context
targets:
- target_id: ENVO:00005742
  label: arable soil
  path: data/habitats/terrestrial/arable_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
scope:
  description: Aggregate stability of cultivated soil at the Swiss DOK field experiment.
  selection: The authors document a long history of cultivation and the soil material
    used in the stability tests. The primary paper identifies silt loam on alluvial
    loess.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: Native identity and source attestation
  summary: The authors document a long history of cultivation and the soil material
    used in the stability tests. The primary paper identifies silt loam on alluvial
    loess.
  snapshot_sha256: 29be05e6c47ecebc54e9cebf356be65ae64ee49cbdd5211c1e6f15cd99b12cd6
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf
  locator: Pages 3–4, experimental design
  summary: The DOK trial at Therwil assigned farming systems to plots on long-cultivated
    arable soil. Crop rotations and tillage were similar across systems, while fertilization
    and plant protection differed.
  snapshot_sha256: 085910e3fd1ad1e86f735f2cb93e5b2a4670d9a9e9dda9b1992f5ed78c3e6446
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf
  locator: Page 10, 1993 percolation panel, treatment key on page 2
  summary: The 1993 percolation test gave about 30% greater aggregate stability in
    the two organic systems than in the conventional system receiving manure. The
    conventional manured reference was 43 mL per minute.
  snapshot_sha256: 085910e3fd1ad1e86f735f2cb93e5b2a4670d9a9e9dda9b1992f5ed78c3e6446
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf
  locator: Page 10, 1999 field-moist wet-sieving panel
  summary: In 1999, wet sieving of field-moist soil showed a larger proportion of
    aggregates above 250 μm in the biodynamic plots than in the conventional manured
    reference. The bio-organic plots lay close to the reference.
  snapshot_sha256: 085910e3fd1ad1e86f735f2cb93e5b2a4670d9a9e9dda9b1992f5ed78c3e6446
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.fibl.org/fileadmin/documents/shop/1090-doc.pdf
  locator: Page 10, caption on dried samples
  summary: With dried samples, the investigators reported that wet sieving could no
    longer distinguish aggregate stability between farming systems.
  snapshot_sha256: 085910e3fd1ad1e86f735f2cb93e5b2a4670d9a9e9dda9b1992f5ed78c3e6446
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/S0167-8809(98)00113-3
  locator: Investigators’ abstract, site and measurements in 1992–1993
  summary: The field trial compared management of silt loam on alluvial loess. Percolation
    distinguished systems more clearly than splash erosion and rainfall simulation.
  snapshot_sha256: e89ecb50e7e88a6af6ff5542ff7bcaceeed358f1a26cd2fa1d98964b34586f1c
  accessed_at: '2026-12-17T07:58:39.432738Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/therwil-silt-loam-aggregate-stability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/therwil-silt-loam-aggregate-stability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/therwil-silt-loam-aggregate-stability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Farming systems and stability of arable soil aggregates
  outcome: supported
  summary: The DOK trial at Therwil assigned farming systems to plots on long-cultivated
    arable soil. Crop rotations and tillage were similar across systems, while fertilization
    and plant protection differed. The 1993 percolation test gave about 30% greater
    aggregate stability in the two organic systems than in the conventional system
    receiving manure. The conventional manured reference was 43 mL per minute. In
    1999, wet sieving of field-moist soil showed a larger proportion of aggregates
    above 250 μm in the biodynamic plots than in the conventional manured reference.
    The bio-organic plots lay close to the reference. With dried samples, the investigators
    reported that wet sieving could no longer distinguish aggregate stability between
    farming systems.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: therwil-silt-loam-aggregate-stability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Therwil field trial distinguishes management effects by aggregate-stability
    method
  description: The DOK trial at Therwil assigned farming systems to plots on long-cultivated
    arable soil. Crop rotations and tillage were similar across systems, while fertilization
    and plant protection differed. The 1993 percolation test gave about 30% greater
    aggregate stability in the two organic systems than in the conventional system
    receiving manure. The conventional manured reference was 43 mL per minute. In
    1999, wet sieving of field-moist soil showed a larger proportion of aggregates
    above 250 μm in the biodynamic plots than in the conventional manured reference.
    The bio-organic plots lay close to the reference. With dried samples, the investigators
    reported that wet sieving could no longer distinguish aggregate stability between
    farming systems.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the plot comparison and the assay-specific outcomes, including
    the result for dried soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the randomized field context and the conventional manured reference.
  - Verify the years, methods and differences against the two panels on page 10.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- The systems combine fertilization and plant protection. Their individual contributions
  cannot be isolated.
- Percolation and field-moist wet sieving were reported for different years. Neither
  endpoint directly measures field soil loss.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T011205Z-risuty-arable-soil-erosion
  relationship: The Řisuty study measured runoff and soil export during simulated
    rainfall. Therwil compares farm management systems and aggregate stability in
    sampled soil.
```
