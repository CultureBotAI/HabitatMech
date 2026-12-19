# Frequency of fungal colonization in liverwort rhizoids on South Georgia

- Review: 20261219T044153Z-south-georgia-liverwort-rhizoid-hyphal-colonization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:40:25.731406Z
- Finished UTC: 2026-12-19T04:41:53.268737Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The frequency of stained hyphae in rhizoids differed descriptively among leafy liverwort species. Means from four recorded percentages per species were 82.66% in Cephaloziella varians and 2.71% in Cephalozia badia.

## Scope And Provenance

Hyphae scored microscopically in rhizoids of field-collected leafy liverworts on the Thatcher Peninsula, South Georgia.

Selection: The native record includes a GOLD liverwort-rhizoid path. The field study examined individual rhizoids and reported colonization independently from measurements of the liverwort stem.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d7696c8175f97daf51dc87a5918e275663193ee9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PO:0030078 | data/habitats/host_associated/rhizoid__d73561e8.yaml | generated | rhizoid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | PO:0030078 | The native validation passed. |
| overlay | passed | True | PO:0030078 | The native validation passed. |
| strict | passed | True | PO:0030078 | The native validation passed. |

## Scientific And Domain Assessments

### Frequency of fungal colonization in liverwort rhizoids on South Georgia

evidence: supported. Targets: PO:0030078.

The study sampled 83 leafy liverwort specimens representing 16 species at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae in 2,541 individual rhizoids. Figure 2B shows the percentage of rhizoids with fungal hyphae. The separate measurements of stem length used 4,442 microscopic intersections. Those intersections are not a denominator for rhizoid frequency. The authors reported mean rhizoid colonization above 40% for seven species, including Cephaloziella varians, and 4–30% for another six. The comparisons describe the hosts and sites sampled. The four available percentages for Cephaloziella varians averaged 82.66%. The four numeric percentages for Cephalozia badia averaged 2.71%, including one observed zero. The two remaining C. badia rows are marked NA. These are unweighted specimen-row means. Of 83 archived rows, 73 have a numeric rhizoid percentage, nine are marked NA and one cell is empty. Chiloscyphus koeppensis has no numeric rhizoid rows. Pachyglossa spegazziniana has one numeric value among three rows, and the authors withheld a species mean.

## Findings

### F1: The rhizoid__d73561e8 record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: south-georgia-liverwort-rhizoid-hyphal-colonization.

The study sampled 83 leafy liverwort specimens representing 16 species at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae in 2,541 individual rhizoids. Figure 2B shows the percentage of rhizoids with fungal hyphae. The separate measurements of stem length used 4,442 microscopic intersections. Those intersections are not a denominator for rhizoid frequency. The authors reported mean rhizoid colonization above 40% for seven species, including Cephaloziella varians, and 4–30% for another six. The comparisons describe the hosts and sites sampled. The four available percentages for Cephaloziella varians averaged 82.66%. The four numeric percentages for Cephalozia badia averaged 2.71%, including one observed zero. The two remaining C. badia rows are marked NA. These are unweighted specimen-row means. Of 83 archived rows, 73 have a numeric rhizoid percentage, nine are marked NA and one cell is empty. Chiloscyphus koeppensis has no numeric rhizoid rows. Pachyglossa spegazziniana has one numeric value among three rows, and the authors withheld a species mean.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Newsham et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizoid__d73561e8.yaml; Native identity and source attestation | supports | The native record includes a GOLD liverwort-rhizoid path. The field study examined individual rhizoids and reported colonization independently from measurements of the liverwort stem. |
| E2 | https://doi.org/10.1016/j.funbio.2023.11.006; Materials and Methods §§2.1–2.2 and Table 1, collection and rhizoid microscopy. | supports | The study sampled 83 leafy liverwort specimens representing 16 species at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae in 2,541 individual rhizoids. |
| E3 | https://doi.org/10.1016/j.funbio.2023.11.006; Methods §2.2 and Figure 2, rhizoid and stem endpoints. | supports | Figure 2B shows the percentage of rhizoids with fungal hyphae. The separate measurements of stem length used 4,442 microscopic intersections. Those intersections are not a denominator for rhizoid frequency. |
| E4 | https://doi.org/10.1016/j.funbio.2023.11.006; Results §3.1 and Figure 2B, field specimens. | supports | The authors reported mean rhizoid colonization above 40% for seven species, including Cephaloziella varians, and 4–30% for another six. The comparisons describe the hosts and sites sampled. |
| E5 | https://doi.org/10.5285/87fd0d61-7405-4a66-9620-2be10c25d452; Newsham (2022), Liverwort_colonisation_data.csv, rhizoid_colonisation_percentage and leafy_liverwort_species. | supports | The four available percentages for Cephaloziella varians averaged 82.66%. The four numeric percentages for Cephalozia badia averaged 2.71%, including one observed zero. The two remaining C. badia rows are marked NA. These are unweighted specimen-row means. |
| E6 | https://doi.org/10.5285/87fd0d61-7405-4a66-9620-2be10c25d452; UK Polar Data Centre version 1.0, raw specimen rows and rhizoid_colonisation_percentage. | supports | Of 83 archived rows, 73 have a numeric rhizoid percentage, nine are marked NA and one cell is empty. Chiloscyphus koeppensis has no numeric rhizoid rows. Pachyglossa spegazziniana has one numeric value among three rows, and the authors withheld a species mean. |

## Limits And Additional Notes

- The source table reports percentages per specimen row. The host-species means here weight numeric rows equally. They are not weighted by the number of rhizoids.
- Microscopy identifies fungal structures in the rhizoid. It does not identify the fungus in each cell, nutrient transfer, or the causal effect of host identity.
- Rhizoid frequency and percentage of stem length bearing coils have different denominators. The paper withholds two species means for insufficient rhizoids.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T044153Z-south-georgia-liverwort-rhizoid-hyphal-colonization
kind: record
repository: CultureBotAI/HabitatMech
title: Frequency of fungal colonization in liverwort rhizoids on South Georgia
started_at: '2026-12-19T04:40:25.731406Z'
finished_at: '2026-12-19T04:41:53.268737Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Compared Figure
    2B and the authors’ study design against all 83 original CSV rows. Preserved numeric
    zeros and distinguished explicit NA values, the empty cell and the paper’s decision
    about insufficient observations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The frequency of stained hyphae in rhizoids differed descriptively among
  leafy liverwort species. Means from four recorded percentages per species were 82.66%
  in Cephaloziella varians and 2.71% in Cephalozia badia.
source:
  git_revision: d7696c8175f97daf51dc87a5918e275663193ee9
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizoid__d73561e8.yaml
    sha256: 0f190b2425d9e535902b2730d8941f7714c99c0b0f7cbc78c0ae36f37ccdafc0
    role: target
  - path: reviews/structured/20261216T204950Z-bryophyte-rhizoid-sediment-binding/review.yaml
    sha256: 255f1ecf8c5f21537c8e109f6cc69295091397d46fa67944fafd94e7f3392512
    role: context
targets:
- target_id: PO:0030078
  label: rhizoid
  path: data/habitats/host_associated/rhizoid__d73561e8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
scope:
  description: Hyphae scored microscopically in rhizoids of field-collected leafy
    liverworts on the Thatcher Peninsula, South Georgia.
  selection: The native record includes a GOLD liverwort-rhizoid path. The field study
    examined individual rhizoids and reported colonization independently from measurements
    of the liverwort stem.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - PO:0030078
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizoid__d73561e8.yaml
  locator: Native identity and source attestation
  summary: The native record includes a GOLD liverwort-rhizoid path. The field study
    examined individual rhizoids and reported colonization independently from measurements
    of the liverwort stem.
  snapshot_sha256: 0f190b2425d9e535902b2730d8941f7714c99c0b0f7cbc78c0ae36f37ccdafc0
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.funbio.2023.11.006
  locator: Materials and Methods §§2.1–2.2 and Table 1, collection and rhizoid microscopy.
  summary: The study sampled 83 leafy liverwort specimens representing 16 species
    at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae
    in 2,541 individual rhizoids.
  snapshot_sha256: e437aaa64b4607e62b015093a5fd5258cb744fc814a92d71c388b39600e962d9
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.funbio.2023.11.006
  locator: Methods §2.2 and Figure 2, rhizoid and stem endpoints.
  summary: Figure 2B shows the percentage of rhizoids with fungal hyphae. The separate
    measurements of stem length used 4,442 microscopic intersections. Those intersections
    are not a denominator for rhizoid frequency.
  snapshot_sha256: e437aaa64b4607e62b015093a5fd5258cb744fc814a92d71c388b39600e962d9
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.funbio.2023.11.006
  locator: Results §3.1 and Figure 2B, field specimens.
  summary: The authors reported mean rhizoid colonization above 40% for seven species,
    including Cephaloziella varians, and 4–30% for another six. The comparisons describe
    the hosts and sites sampled.
  snapshot_sha256: e437aaa64b4607e62b015093a5fd5258cb744fc814a92d71c388b39600e962d9
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5285/87fd0d61-7405-4a66-9620-2be10c25d452
  locator: Newsham (2022), Liverwort_colonisation_data.csv, rhizoid_colonisation_percentage
    and leafy_liverwort_species.
  summary: The four available percentages for Cephaloziella varians averaged 82.66%.
    The four numeric percentages for Cephalozia badia averaged 2.71%, including one
    observed zero. The two remaining C. badia rows are marked NA. These are unweighted
    specimen-row means.
  snapshot_sha256: 727e0c88557530db9a6c70ee3580787b75d0dc700a340e68c13b56932e9f8d2f
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5285/87fd0d61-7405-4a66-9620-2be10c25d452
  locator: UK Polar Data Centre version 1.0, raw specimen rows and rhizoid_colonisation_percentage.
  summary: Of 83 archived rows, 73 have a numeric rhizoid percentage, nine are marked
    NA and one cell is empty. Chiloscyphus koeppensis has no numeric rhizoid rows.
    Pachyglossa spegazziniana has one numeric value among three rows, and the authors
    withheld a species mean.
  snapshot_sha256: 727e0c88557530db9a6c70ee3580787b75d0dc700a340e68c13b56932e9f8d2f
  accessed_at: '2026-12-19T04:41:53.268737Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizoid__d73561e8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/south-georgia-liverwort-rhizoid-hyphal-colonization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/south-georgia-liverwort-rhizoid-hyphal-colonization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/south-georgia-liverwort-rhizoid-hyphal-colonization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Frequency of fungal colonization in liverwort rhizoids on South Georgia
  outcome: supported
  summary: The study sampled 83 leafy liverwort specimens representing 16 species
    at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae
    in 2,541 individual rhizoids. Figure 2B shows the percentage of rhizoids with
    fungal hyphae. The separate measurements of stem length used 4,442 microscopic
    intersections. Those intersections are not a denominator for rhizoid frequency.
    The authors reported mean rhizoid colonization above 40% for seven species, including
    Cephaloziella varians, and 4–30% for another six. The comparisons describe the
    hosts and sites sampled. The four available percentages for Cephaloziella varians
    averaged 82.66%. The four numeric percentages for Cephalozia badia averaged 2.71%,
    including one observed zero. The two remaining C. badia rows are marked NA. These
    are unweighted specimen-row means. Of 83 archived rows, 73 have a numeric rhizoid
    percentage, nine are marked NA and one cell is empty. Chiloscyphus koeppensis
    has no numeric rhizoid rows. Pachyglossa spegazziniana has one numeric value among
    three rows, and the authors withheld a species mean.
  target_ids:
  - PO:0030078
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: south-georgia-liverwort-rhizoid-hyphal-colonization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rhizoid__d73561e8 record lacks a microbial measurement from this field
    comparison
  description: The study sampled 83 leafy liverwort specimens representing 16 species
    at 12 sites on South Georgia in 2011 and 2016. The investigators assessed hyphae
    in 2,541 individual rhizoids. Figure 2B shows the percentage of rhizoids with
    fungal hyphae. The separate measurements of stem length used 4,442 microscopic
    intersections. Those intersections are not a denominator for rhizoid frequency.
    The authors reported mean rhizoid colonization above 40% for seven species, including
    Cephaloziella varians, and 4–30% for another six. The comparisons describe the
    hosts and sites sampled. The four available percentages for Cephaloziella varians
    averaged 82.66%. The four numeric percentages for Cephalozia badia averaged 2.71%,
    including one observed zero. The two remaining C. badia rows are marked NA. These
    are unweighted specimen-row means. Of 83 archived rows, 73 have a numeric rhizoid
    percentage, nine are marked NA and one cell is empty. Chiloscyphus koeppensis
    has no numeric rhizoid rows. Pachyglossa spegazziniana has one numeric value among
    three rows, and the authors withheld a species mean.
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
  - PO:0030078
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Newsham et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - PO:0030078
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
limitations:
- The source table reports percentages per specimen row. The host-species means here
  weight numeric rows equally. They are not weighted by the number of rhizoids.
- Microscopy identifies fungal structures in the rhizoid. It does not identify the
  fungus in each cell, nutrient transfer, or the causal effect of host identity.
- Rhizoid frequency and percentage of stem length bearing coils have different denominators.
  The paper withholds two species means for insufficient rhizoids.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T204950Z-bryophyte-rhizoid-sediment-binding
  relationship: Existing graphs measure host growth in a different liverwort experiment
    and the trapping of mineral particles. These field data quantify the frequency
    of hyphae in the organ.
```
