# Soil acidity, conductivity and soluble nutrients beside donated human remains in Knoxville

- Review: 20261217T204531Z-knoxville-donated-remains-and-soil-element-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T20:43:51.872967Z
- Finished UTC: 2026-12-17T20:45:31.804985Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three deceased people donated their bodies for decomposition research. At the University of Tennessee field site in Knoxville, each body was in direct contact with forest soil and had an associated upslope control plot. Across the sampling period, mean pH was 6.4 in affected soil and 7.4 in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively. Both overall comparisons had P &lt; 0.001. Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium means were 80.0 and 27.6 µg/g. Both overall contrasts had P &lt; 0.001. For water-extractable boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall comparison did not detect a difference at the 0.05 level (P = 0.067).

## Scope And Provenance

Donated human remains in contact with soil at one Tennessee forest site and the composite soil samples collected at affected and control plots.

Selection: The native human remains path covers a decomposing body. The study used three donated human bodies as field replicates.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.867abac275 | data/habitats/host_associated/decomposed_body__7ba62861.yaml | generated | decomposing human corpse |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.867abac275 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.867abac275 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.867abac275 | The native validation passed. |

## Scientific And Domain Assessments

### Field measurements of soil chemistry beside donated human remains

evidence: supported. Targets: habitatmech:GOLD.867abac275.

Three deceased people donated their bodies for decomposition research. At the University of Tennessee field site in Knoxville, each body was in direct contact with forest soil and had an associated upslope control plot. Samples consisted of five composited 15 cm soil cores per plot, collected beside the donors and at the corresponding controls. The investigators treated the three donors as experimental replicates. Across the sampling period, mean pH was 6.4 in affected soil and 7.4 in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively. Both overall comparisons had P &lt; 0.001. Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium means were 80.0 and 27.6 µg/g. Both overall contrasts had P &lt; 0.001. For water-extractable boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall comparison did not detect a difference at the 0.05 level (P = 0.067).

## Findings

### F1: Composited soil samples support paired-site comparisons of soluble nutrients and soil properties

minor / open / confirmed; issue key: knoxville-donated-remains-and-soil-element-chemistry.

Three deceased people donated their bodies for decomposition research. At the University of Tennessee field site in Knoxville, each body was in direct contact with forest soil and had an associated upslope control plot. Samples consisted of five composited 15 cm soil cores per plot, collected beside the donors and at the corresponding controls. The investigators treated the three donors as experimental replicates. Across the sampling period, mean pH was 6.4 in affected soil and 7.4 in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively. Both overall comparisons had P &lt; 0.001. Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium means were 80.0 and 27.6 µg/g. Both overall contrasts had P &lt; 0.001. For water-extractable boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall comparison did not detect a difference at the 0.05 level (P = 0.067).

## Recommended Actions And Acceptance Checks

### ACT1

Add the Tennessee donor-plot soil comparisons with their replication, measured pools and null boron result.

- Keep three donor sites distinct from repeated dates and subsamples.
- Preserve the water-extractable fraction, study-wide comparisons and study-specific null.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/decomposed_body__7ba62861.yaml; Native identity and source attestation | supports | The native human remains path covers a decomposing body. The study used three donated human bodies as field replicates. |
| E2 | https://doi.org/10.1371/journal.pone.0287094; Materials and methods, site layout and donation | supports | Three deceased people donated their bodies for decomposition research. At the University of Tennessee field site in Knoxville, each body was in direct contact with forest soil and had an associated upslope control plot. |
| E3 | https://doi.org/10.1371/journal.pone.0287094; Sample collection, soil chemical and statistical analyses | supports | Samples consisted of five composited 15 cm soil cores per plot, collected beside the donors and at the corresponding controls. The investigators treated the three donors as experimental replicates. |
| E4 | https://doi.org/10.1371/journal.pone.0287094; Table 3 and Figure 1, study-wide pH and conductivity | supports | Across the sampling period, mean pH was 6.4 in affected soil and 7.4 in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively. Both overall comparisons had P &lt; 0.001. |
| E5 | https://doi.org/10.1371/journal.pone.0287094; Table 3 and Figure 4, water-extractable soil phosphorus and potassium | supports | Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium means were 80.0 and 27.6 µg/g. Both overall contrasts had P &lt; 0.001. |
| E6 | https://doi.org/10.1371/journal.pone.0287094; Table 3, water-extractable boron, overall comparison | supports | For water-extractable boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall comparison did not detect a difference at the 0.05 level (P = 0.067). |

## Limits And Additional Notes

- Repeated sampling and composited cores do not increase the three independent donor sites. Results are study-wide comparisons.
- Water-extractable concentrations represent soluble pools. The study did not apportion elements between donated material, soil minerals and pre-existing organic matter.
- The exact GOLD path has zero counted specimens. This study is an independent ecological example. The inherited PMID associated with the Metcalf DOI requires a separate source-note correction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T204531Z-knoxville-donated-remains-and-soil-element-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Soil acidity, conductivity and soluble nutrients beside donated human remains
  in Knoxville
started_at: '2026-12-17T20:43:51.872967Z'
finished_at: '2026-12-17T20:45:31.804985Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the native human remains path, its decision notes and
    earlier scientific review against site selection, sampling, analytical methods,
    and Table 3 in the publisher XML.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Three deceased people donated their bodies for decomposition research. At
  the University of Tennessee field site in Knoxville, each body was in direct contact
  with forest soil and had an associated upslope control plot. Across the sampling
  period, mean pH was 6.4 in affected soil and 7.4 in controls. Mean electrical conductivity
  was 266.7 and 70.8 µS/cm, respectively. Both overall comparisons had P < 0.001.
  Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots versus 1.0
  at controls. Corresponding potassium means were 80.0 and 27.6 µg/g. Both overall
  contrasts had P < 0.001. For water-extractable boron, affected and control soils
  averaged 0.53 and 0.36 µg/g dry soil. The overall comparison did not detect a difference
  at the 0.05 level (P = 0.067).
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/decomposed_body__7ba62861.yaml
    sha256: 1f2a9d3d6d33d4e1664625a0bf8a0f256690adb63796ea21101aa16e7a683e61
    role: target
  - path: reviews/structured/20261016T073710Z-decomposed_body__7ba62861-record/review.yaml
    sha256: 44995a17c47125e75b29fc07ee24c16ef53bc8d1069e9b61679ccf70755d3a17
    role: context
targets:
- target_id: habitatmech:GOLD.867abac275
  label: decomposing human corpse
  path: data/habitats/host_associated/decomposed_body__7ba62861.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decomposed_body__7ba62861.yaml
    role: Authoritative study graph
scope:
  description: Donated human remains in contact with soil at one Tennessee forest
    site and the composite soil samples collected at affected and control plots.
  selection: The native human remains path covers a decomposing body. The study used
    three donated human bodies as field replicates.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.867abac275
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/decomposed_body__7ba62861.yaml
  locator: Native identity and source attestation
  summary: The native human remains path covers a decomposing body. The study used
    three donated human bodies as field replicates.
  snapshot_sha256: 1f2a9d3d6d33d4e1664625a0bf8a0f256690adb63796ea21101aa16e7a683e61
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0287094
  locator: Materials and methods, site layout and donation
  summary: Three deceased people donated their bodies for decomposition research.
    At the University of Tennessee field site in Knoxville, each body was in direct
    contact with forest soil and had an associated upslope control plot.
  snapshot_sha256: 93ca5928bf7cc66ae8b24a5d01164c2ec0f3f05453e4f4376839b39c979e9ce4
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0287094
  locator: Sample collection, soil chemical and statistical analyses
  summary: Samples consisted of five composited 15 cm soil cores per plot, collected
    beside the donors and at the corresponding controls. The investigators treated
    the three donors as experimental replicates.
  snapshot_sha256: 93ca5928bf7cc66ae8b24a5d01164c2ec0f3f05453e4f4376839b39c979e9ce4
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0287094
  locator: Table 3 and Figure 1, study-wide pH and conductivity
  summary: Across the sampling period, mean pH was 6.4 in affected soil and 7.4 in
    controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively.
    Both overall comparisons had P < 0.001.
  snapshot_sha256: 93ca5928bf7cc66ae8b24a5d01164c2ec0f3f05453e4f4376839b39c979e9ce4
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0287094
  locator: Table 3 and Figure 4, water-extractable soil phosphorus and potassium
  summary: Mean water-extractable phosphorus was 9.8 µg/g dry soil at donor plots
    versus 1.0 at controls. Corresponding potassium means were 80.0 and 27.6 µg/g.
    Both overall contrasts had P < 0.001.
  snapshot_sha256: 93ca5928bf7cc66ae8b24a5d01164c2ec0f3f05453e4f4376839b39c979e9ce4
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0287094
  locator: Table 3, water-extractable boron, overall comparison
  summary: For water-extractable boron, affected and control soils averaged 0.53 and
    0.36 µg/g dry soil. The overall comparison did not detect a difference at the
    0.05 level (P = 0.067).
  snapshot_sha256: 93ca5928bf7cc66ae8b24a5d01164c2ec0f3f05453e4f4376839b39c979e9ce4
  accessed_at: '2026-12-17T20:45:31.804985Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/decomposed_body__7ba62861.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.867abac275
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/knoxville-donated-remains-and-soil-element-chemistry/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.867abac275
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/knoxville-donated-remains-and-soil-element-chemistry/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/knoxville-donated-remains-and-soil-element-chemistry/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.867abac275
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field measurements of soil chemistry beside donated human remains
  outcome: supported
  summary: Three deceased people donated their bodies for decomposition research.
    At the University of Tennessee field site in Knoxville, each body was in direct
    contact with forest soil and had an associated upslope control plot. Samples consisted
    of five composited 15 cm soil cores per plot, collected beside the donors and
    at the corresponding controls. The investigators treated the three donors as experimental
    replicates. Across the sampling period, mean pH was 6.4 in affected soil and 7.4
    in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively.
    Both overall comparisons had P < 0.001. Mean water-extractable phosphorus was
    9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium
    means were 80.0 and 27.6 µg/g. Both overall contrasts had P < 0.001. For water-extractable
    boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall
    comparison did not detect a difference at the 0.05 level (P = 0.067).
  target_ids:
  - habitatmech:GOLD.867abac275
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: knoxville-donated-remains-and-soil-element-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Composited soil samples support paired-site comparisons of soluble nutrients
    and soil properties
  description: Three deceased people donated their bodies for decomposition research.
    At the University of Tennessee field site in Knoxville, each body was in direct
    contact with forest soil and had an associated upslope control plot. Samples consisted
    of five composited 15 cm soil cores per plot, collected beside the donors and
    at the corresponding controls. The investigators treated the three donors as experimental
    replicates. Across the sampling period, mean pH was 6.4 in affected soil and 7.4
    in controls. Mean electrical conductivity was 266.7 and 70.8 µS/cm, respectively.
    Both overall comparisons had P < 0.001. Mean water-extractable phosphorus was
    9.8 µg/g dry soil at donor plots versus 1.0 at controls. Corresponding potassium
    means were 80.0 and 27.6 µg/g. Both overall contrasts had P < 0.001. For water-extractable
    boron, affected and control soils averaged 0.53 and 0.36 µg/g dry soil. The overall
    comparison did not detect a difference at the 0.05 level (P = 0.067).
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
  - habitatmech:GOLD.867abac275
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decomposed_body__7ba62861.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Tennessee donor-plot soil comparisons with their replication,
    measured pools and null boron result.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep three donor sites distinct from repeated dates and subsamples.
  - Preserve the water-extractable fraction, study-wide comparisons and study-specific
    null.
  target_ids:
  - habitatmech:GOLD.867abac275
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decomposed_body__7ba62861.yaml
    role: Authoritative study graph
limitations:
- Repeated sampling and composited cores do not increase the three independent donor
  sites. Results are study-wide comparisons.
- Water-extractable concentrations represent soluble pools. The study did not apportion
  elements between donated material, soil minerals and pre-existing organic matter.
- The exact GOLD path has zero counted specimens. This study is an independent ecological
  example. The inherited PMID associated with the Metcalf DOI requires a separate
  source-note correction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T073710Z-decomposed_body__7ba62861-record
  relationship: The earlier review distinguishes the whole human body from the post-mortem
    process and other mammalian sources. This study adds measurements from the adjacent
    soil.
```
