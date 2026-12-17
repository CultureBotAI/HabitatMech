# Field-soil origin and bacterial diversity inside Noccaea roots and leaves

- Review: 20261217T125745Z-chenavari-largentiere-plant-endosphere
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:56:02.098162Z
- Finished UTC: 2026-12-17T12:57:45.048531Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In an experiment crossing two seed populations with two field soils, Noccaea roots had greater bacterial evenness on Chenavari soil, while leaves had greater inverse Simpson diversity on Largentière soil. Observed bacterial richness did not differ detectably between soils within either tissue.

## Scope And Provenance

Bacterial evenness, inverse Simpson diversity and observed richness in the root and leaf interiors of Noccaea caerulescens grown on two French field soils.

Selection: The BacDive definition includes plant internal tissues and carries two strain assertions. The experimental plant populations provide an independent example with separately sampled root and leaf interiors.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.3e4680f074 | data/habitats/host_associated/endosphere.yaml | generated | endosphere environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.3e4680f074 | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.3e4680f074 | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.3e4680f074 | The native validation passed. |

## Scientific And Domain Assessments

### Soil of growth and bacterial community diversity in root and leaf interiors

evidence: supported. Targets: habitatmech:BACDIVE.3e4680f074.

Durand and colleagues analysed bacterial communities inside surface-decontaminated roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They recovered the root-adhering soil separately. The researchers grew plants from each of two seed populations in both field soils, with one plant per pot and seven pots initially assigned to each of the four combinations in a randomized block design. Chenavari supplied the nonmetalliferous soil and Largentière supplied the calamine soil. Mean bacterial Shannon evenness in the root endosphere was 0.78 ± 0.007 on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil (seven plants). Table 6 assigns different letters to the two means at P &lt; 0.05. Values are means ± SD across samples pooled by soil of growth. Leaf bacterial inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari soil (14 plants) and 71.79 ± 13.67 on Largentière soil (eight plants). The Table 6 groups share no letter at P &lt; 0.05. Values are means ± SD. Table 6 shows no detected between-soil difference in the number of observed bacterial OTUs within either organ at 3,000 reads per sample. Chenavari and Largentière root means were 307 ± 27 and 327 ± 96 OTUs, and leaf means were 459 ± 18 and 503 ± 42 (mean ± SD).

## Findings

### F1: Growing soil affected root evenness and leaf inverse Simpson diversity

minor / open / confirmed; issue key: chenavari-largentiere-plant-endosphere.

Durand and colleagues analysed bacterial communities inside surface-decontaminated roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They recovered the root-adhering soil separately. The researchers grew plants from each of two seed populations in both field soils, with one plant per pot and seven pots initially assigned to each of the four combinations in a randomized block design. Chenavari supplied the nonmetalliferous soil and Largentière supplied the calamine soil. Mean bacterial Shannon evenness in the root endosphere was 0.78 ± 0.007 on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil (seven plants). Table 6 assigns different letters to the two means at P &lt; 0.05. Values are means ± SD across samples pooled by soil of growth. Leaf bacterial inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari soil (14 plants) and 71.79 ± 13.67 on Largentière soil (eight plants). The Table 6 groups share no letter at P &lt; 0.05. Values are means ± SD. Table 6 shows no detected between-soil difference in the number of observed bacterial OTUs within either organ at 3,000 reads per sample. Chenavari and Largentière root means were 307 ± 27 and 327 ± 96 OTUs, and leaf means were 459 ± 18 and 503 ± 42 (mean ± SD).

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled comparison of endosphere diversity and retain the observed-richness results for both plant organs.

- Verify root and leaf indices, group letters, dispersion and sample counts in Tables 4 and 6.
- Distinguish pots, soil origins and plant compartments from the two BacDive strain assertions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/endosphere.yaml; Native identity and source attestation | supports | The BacDive definition includes plant internal tissues and carries two strain assertions. The experimental plant populations provide an independent example with separately sampled root and leaf interiors. |
| E2 | https://doi.org/10.1007/s11104-021-05226-y; Methods, plant harvest and separation of internal tissues | supports | Durand and colleagues analysed bacterial communities inside surface-decontaminated roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They recovered the root-adhering soil separately. |
| E3 | https://doi.org/10.1007/s11104-021-05226-y; Experimental design and Tables 1 and 4 | supports | The researchers grew plants from each of two seed populations in both field soils, with one plant per pot and seven pots initially assigned to each of the four combinations in a randomized block design. Chenavari supplied the nonmetalliferous soil and Largentière supplied the calamine soil. |
| E4 | https://doi.org/10.1007/s11104-021-05226-y; Table 6, C-RE and L-RE Shannon evenness | supports | Mean bacterial Shannon evenness in the root endosphere was 0.78 ± 0.007 on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil (seven plants). Table 6 assigns different letters to the two means at P &lt; 0.05. Values are means ± SD across samples pooled by soil of growth. |
| E5 | https://doi.org/10.1007/s11104-021-05226-y; Table 6, C-LE and L-LE inverse Simpson diversity | supports | Leaf bacterial inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari soil (14 plants) and 71.79 ± 13.67 on Largentière soil (eight plants). The Table 6 groups share no letter at P &lt; 0.05. Values are means ± SD. |
| E6 | https://doi.org/10.1007/s11104-021-05226-y; Tables 4 and 6, root and leaf observed OTUs and letters | supports | Table 6 shows no detected between-soil difference in the number of observed bacterial OTUs within either organ at 3,000 reads per sample. Chenavari and Largentière root means were 307 ± 27 and 327 ± 96 OTUs, and leaf means were 459 ± 18 and 503 ± 42 (mean ± SD). |

## Limits And Additional Notes

- Each soil came from a single source field in Ardèche. The growing medium contrasted chemical properties, native communities and other field differences together. The experiment did not identify a single metal or other soil constituent responsible.
- Seven pots per soil-by-seed-origin treatment were started. The published organ analyses pooled seed origins. Fewer Largentière plants met the growth criterion, and one further root sample did not meet the read threshold. Root and leaf measurements from one plant sample different organs of the same individual.
- The measurements are relative community diversity indices. They do not measure bacterial population size, metabolic activity or transmission of individual lineages. In contrast to the Results prose about leaf evenness, Table 6 gives both leaf evenness values the same letter; the leaf result here uses the separately supported inverse Simpson index.
- The two BacDive strain assertions and the separate earlier Alhagi root-isolate proposal retain their own provenance. Neither ranked strain was tested in this trial. The two inherited bibliographic notes are outside this graph revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T125745Z-chenavari-largentiere-plant-endosphere
kind: record
repository: CultureBotAI/HabitatMech
title: Field-soil origin and bacterial diversity inside Noccaea roots and leaves
started_at: '2026-12-17T12:56:02.098162Z'
finished_at: '2026-12-17T12:57:45.048531Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently examined the laboratory study, including
    the sampling and exclusion counts in Table 4, the tissue-specific contrasts in
    Table 6 and the authors’ significance grouping. The BacDive owner was checked
    at both the public base and the current working branch.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In an experiment crossing two seed populations with two field soils, Noccaea
  roots had greater bacterial evenness on Chenavari soil, while leaves had greater
  inverse Simpson diversity on Largentière soil. Observed bacterial richness did not
  differ detectably between soils within either tissue.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/endosphere.yaml
    sha256: 9cc37e05aa4930c303e68e63698c17bd61646ae4693c5b42b6c183ebd6518d08
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: reviews/structured/20261101T061222Z-endosphere-record/review.yaml
    sha256: 77e5ef2a87dd291e9404a591cae9c60f9e37d57697895843009efa9a720cbb0f
    role: context
targets:
- target_id: habitatmech:BACDIVE.3e4680f074
  label: endosphere environment
  path: data/habitats/host_associated/endosphere.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere.yaml
    role: Authoritative study graph
scope:
  description: Bacterial evenness, inverse Simpson diversity and observed richness
    in the root and leaf interiors of Noccaea caerulescens grown on two French field
    soils.
  selection: The BacDive definition includes plant internal tissues and carries two
    strain assertions. The experimental plant populations provide an independent example
    with separately sampled root and leaf interiors.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.3e4680f074
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/endosphere.yaml
  locator: Native identity and source attestation
  summary: The BacDive definition includes plant internal tissues and carries two
    strain assertions. The experimental plant populations provide an independent example
    with separately sampled root and leaf interiors.
  snapshot_sha256: 9cc37e05aa4930c303e68e63698c17bd61646ae4693c5b42b6c183ebd6518d08
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-021-05226-y
  locator: Methods, plant harvest and separation of internal tissues
  summary: Durand and colleagues analysed bacterial communities inside surface-decontaminated
    roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They
    recovered the root-adhering soil separately.
  snapshot_sha256: cedaa77b5c2b9b0bc38a4d36eb05bfa1c2be4566a0619460340f038f990338fd
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-021-05226-y
  locator: Experimental design and Tables 1 and 4
  summary: The researchers grew plants from each of two seed populations in both field
    soils, with one plant per pot and seven pots initially assigned to each of the
    four combinations in a randomized block design. Chenavari supplied the nonmetalliferous
    soil and Largentière supplied the calamine soil.
  snapshot_sha256: cedaa77b5c2b9b0bc38a4d36eb05bfa1c2be4566a0619460340f038f990338fd
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-021-05226-y
  locator: Table 6, C-RE and L-RE Shannon evenness
  summary: Mean bacterial Shannon evenness in the root endosphere was 0.78 ± 0.007
    on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil (seven plants).
    Table 6 assigns different letters to the two means at P < 0.05. Values are means
    ± SD across samples pooled by soil of growth.
  snapshot_sha256: cedaa77b5c2b9b0bc38a4d36eb05bfa1c2be4566a0619460340f038f990338fd
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-021-05226-y
  locator: Table 6, C-LE and L-LE inverse Simpson diversity
  summary: Leaf bacterial inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari
    soil (14 plants) and 71.79 ± 13.67 on Largentière soil (eight plants). The Table
    6 groups share no letter at P < 0.05. Values are means ± SD.
  snapshot_sha256: cedaa77b5c2b9b0bc38a4d36eb05bfa1c2be4566a0619460340f038f990338fd
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-021-05226-y
  locator: Tables 4 and 6, root and leaf observed OTUs and letters
  summary: Table 6 shows no detected between-soil difference in the number of observed
    bacterial OTUs within either organ at 3,000 reads per sample. Chenavari and Largentière
    root means were 307 ± 27 and 327 ± 96 OTUs, and leaf means were 459 ± 18 and 503
    ± 42 (mean ± SD).
  snapshot_sha256: cedaa77b5c2b9b0bc38a4d36eb05bfa1c2be4566a0619460340f038f990338fd
  accessed_at: '2026-12-17T12:57:45.048531Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/endosphere.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/chenavari-largentiere-plant-endosphere/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/chenavari-largentiere-plant-endosphere/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/chenavari-largentiere-plant-endosphere/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil of growth and bacterial community diversity in root and leaf interiors
  outcome: supported
  summary: Durand and colleagues analysed bacterial communities inside surface-decontaminated
    roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They
    recovered the root-adhering soil separately. The researchers grew plants from
    each of two seed populations in both field soils, with one plant per pot and seven
    pots initially assigned to each of the four combinations in a randomized block
    design. Chenavari supplied the nonmetalliferous soil and Largentière supplied
    the calamine soil. Mean bacterial Shannon evenness in the root endosphere was
    0.78 ± 0.007 on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil
    (seven plants). Table 6 assigns different letters to the two means at P < 0.05.
    Values are means ± SD across samples pooled by soil of growth. Leaf bacterial
    inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari soil (14 plants)
    and 71.79 ± 13.67 on Largentière soil (eight plants). The Table 6 groups share
    no letter at P < 0.05. Values are means ± SD. Table 6 shows no detected between-soil
    difference in the number of observed bacterial OTUs within either organ at 3,000
    reads per sample. Chenavari and Largentière root means were 307 ± 27 and 327 ±
    96 OTUs, and leaf means were 459 ± 18 and 503 ± 42 (mean ± SD).
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: chenavari-largentiere-plant-endosphere
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Growing soil affected root evenness and leaf inverse Simpson diversity
  description: Durand and colleagues analysed bacterial communities inside surface-decontaminated
    roots and leaves of Noccaea caerulescens at harvest, 29 weeks after sowing. They
    recovered the root-adhering soil separately. The researchers grew plants from
    each of two seed populations in both field soils, with one plant per pot and seven
    pots initially assigned to each of the four combinations in a randomized block
    design. Chenavari supplied the nonmetalliferous soil and Largentière supplied
    the calamine soil. Mean bacterial Shannon evenness in the root endosphere was
    0.78 ± 0.007 on Chenavari soil (14 plants) and 0.69 ± 0.061 on Largentière soil
    (seven plants). Table 6 assigns different letters to the two means at P < 0.05.
    Values are means ± SD across samples pooled by soil of growth. Leaf bacterial
    inverse Simpson diversity averaged 41.54 ± 8.29 on Chenavari soil (14 plants)
    and 71.79 ± 13.67 on Largentière soil (eight plants). The Table 6 groups share
    no letter at P < 0.05. Values are means ± SD. Table 6 shows no detected between-soil
    difference in the number of observed bacterial OTUs within either organ at 3,000
    reads per sample. Chenavari and Largentière root means were 307 ± 27 and 327 ±
    96 OTUs, and leaf means were 459 ± 18 and 503 ± 42 (mean ± SD).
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
  - habitatmech:BACDIVE.3e4680f074
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled comparison of endosphere diversity and retain the
    observed-richness results for both plant organs.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify root and leaf indices, group letters, dispersion and sample counts in Tables
    4 and 6.
  - Distinguish pots, soil origins and plant compartments from the two BacDive strain
    assertions.
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere.yaml
    role: Authoritative study graph
limitations:
- Each soil came from a single source field in Ardèche. The growing medium contrasted
  chemical properties, native communities and other field differences together. The
  experiment did not identify a single metal or other soil constituent responsible.
- Seven pots per soil-by-seed-origin treatment were started. The published organ analyses
  pooled seed origins. Fewer Largentière plants met the growth criterion, and one
  further root sample did not meet the read threshold. Root and leaf measurements
  from one plant sample different organs of the same individual.
- The measurements are relative community diversity indices. They do not measure bacterial
  population size, metabolic activity or transmission of individual lineages. In contrast
  to the Results prose about leaf evenness, Table 6 gives both leaf evenness values
  the same letter; the leaf result here uses the separately supported inverse Simpson
  index.
- The two BacDive strain assertions and the separate earlier Alhagi root-isolate proposal
  retain their own provenance. Neither ranked strain was tested in this trial. The
  two inherited bibliographic notes are outside this graph revision.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261101T061222Z-endosphere-record
  relationship: follows_up
```
