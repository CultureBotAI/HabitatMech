# Total organic carbon across treatment of Lake Mälaren water and in the chloraminated product

- Review: 20261217T144125Z-malaren-chloraminated-finished-water-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:39:34.497526Z
- Finished UTC: 2026-12-17T14:41:25.737677Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mean total organic carbon declined from 7.9 to 4.3 mg per litre across the initial treatment stages. Subsequent carbon filtration and finishing with UV and monochloramine yielded no further reported reduction.

## Scope And Provenance

Bulk water sampled along the established full-scale treatment process through its chloraminated finished-water outlet.

Selection: The native record describes drinking water treated with monochloramine. Camberley GOLD samples document that material independently of the Swedish field study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1aca20ff55 | data/habitats/aquatic/chloraminated.yaml | generated | chloraminated drinking water |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1aca20ff55 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1aca20ff55 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1aca20ff55 | The native validation passed. |

## Scientific And Domain Assessments

### Bulk organic carbon along the production of chloraminated drinking water

evidence: supported. Targets: habitatmech:GOLD.1aca20ff55.

Ullberg and colleagues sampled finished drinking water following biological activated carbon filtration, UV treatment, monochloramine addition and pH adjustment. Figure 2 reports 62 measurements of total organic carbon in finished water. The full-scale works treated Lake Mälaren water. From the intake to the outlet of rapid sand filtration, mean total organic carbon declined from 7.9 ± 0.4 to 4.3 ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded sand filtration. The observed change covers these steps together. The authors report no further removal of total organic carbon across biological activated carbon filtration and the subsequent finishing steps, which included UV treatment and monochloramine addition. This is a whole-process observation without a separate monochloramine control.

## Findings

### F1: Full-scale carbon measurements distinguish the earlier reduction from the finished-water comparison

minor / open / confirmed; issue key: malaren-chloraminated-finished-water-carbon.

Ullberg and colleagues sampled finished drinking water following biological activated carbon filtration, UV treatment, monochloramine addition and pH adjustment. Figure 2 reports 62 measurements of total organic carbon in finished water. The full-scale works treated Lake Mälaren water. From the intake to the outlet of rapid sand filtration, mean total organic carbon declined from 7.9 ± 0.4 to 4.3 ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded sand filtration. The observed change covers these steps together. The authors report no further removal of total organic carbon across biological activated carbon filtration and the subsequent finishing steps, which included UV treatment and monochloramine addition. This is a whole-process observation without a separate monochloramine control.

## Recommended Actions And Acceptance Checks

### ACT1

Add the stage-specific total organic carbon results through production of finished chloraminated water.

- Verify the full-scale results, sample counts and concentration units against Figures 1 and 2.
- Keep intermediate sand-filtered water and the finished chloraminated water distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/chloraminated.yaml; Native identity and source attestation | supports | The native record describes drinking water treated with monochloramine. Camberley GOLD samples document that material independently of the Swedish field study. |
| E2 | https://doi.org/10.1039/D0EW00933D; Methods and Figures 1–2, full-scale finished water and carbon sample counts | supports | Ullberg and colleagues sampled finished drinking water following biological activated carbon filtration, UV treatment, monochloramine addition and pH adjustment. Figure 2 reports 62 measurements of total organic carbon in finished water. |
| E3 | https://doi.org/10.1039/D0EW00933D; Full-scale results and Figure 2, intake and rapid-sand-filter outlet | supports | The full-scale works treated Lake Mälaren water. From the intake to the outlet of rapid sand filtration, mean total organic carbon declined from 7.9 ± 0.4 to 4.3 ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded sand filtration. The observed change covers these steps together. |
| E4 | https://doi.org/10.1039/D0EW00933D; Full-scale results and Figure 2, carbon filter and finished product | supports | The authors report no further removal of total organic carbon across biological activated carbon filtration and the subsequent finishing steps, which included UV treatment and monochloramine addition. This is a whole-process observation without a separate monochloramine control. |
| E5 | https://gold.jgi.doe.gov/download; GOLD node 5856, separate path BioSample table and public workbook | supports | The path has 32 BioSamples in the separate count table. Later sample descriptions include chloraminated drinking water at Camberley in England. The Swedish authors studied a different water system. |

## Limits And Additional Notes

- The authors sampled points in one operating treatment train. Several steps intervene between samples, preventing attribution of carbon removal to an individual unit or disinfectant.
- Concentrations are bulk total organic carbon. No soil source fraction or microbial mechanism was measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T144125Z-malaren-chloraminated-finished-water-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Total organic carbon across treatment of Lake Mälaren water and in the chloraminated
  product
started_at: '2026-12-17T14:39:34.497526Z'
finished_at: '2026-12-17T14:41:25.737677Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the sampling points, number of carbon measurements
    and full-scale carbon results against the journal PDF. Checked the separate GOLD
    BioSample counts and sample material.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mean total organic carbon declined from 7.9 to 4.3 mg per litre across the
  initial treatment stages. Subsequent carbon filtration and finishing with UV and
  monochloramine yielded no further reported reduction.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/chloraminated.yaml
    sha256: 78a30728d8c12b907259748438a389cd5391ef201c0c7cb296f822eda0f02ddd
    role: target
  - path: reviews/structured/20261011T225732Z-chloraminated/review.yaml
    sha256: 466b15d99c72d11ad5ce2372470ffa6cb0ac32a4f980e93fbf6b1daf182224b2
    role: context
targets:
- target_id: habitatmech:GOLD.1aca20ff55
  label: chloraminated drinking water
  path: data/habitats/aquatic/chloraminated.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chloraminated.yaml
    role: Authoritative study graph
scope:
  description: Bulk water sampled along the established full-scale treatment process
    through its chloraminated finished-water outlet.
  selection: The native record describes drinking water treated with monochloramine.
    Camberley GOLD samples document that material independently of the Swedish field
    study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1aca20ff55
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/chloraminated.yaml
  locator: Native identity and source attestation
  summary: The native record describes drinking water treated with monochloramine.
    Camberley GOLD samples document that material independently of the Swedish field
    study.
  snapshot_sha256: 78a30728d8c12b907259748438a389cd5391ef201c0c7cb296f822eda0f02ddd
  accessed_at: '2026-12-17T14:41:25.737677Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1039/D0EW00933D
  locator: Methods and Figures 1–2, full-scale finished water and carbon sample counts
  summary: Ullberg and colleagues sampled finished drinking water following biological
    activated carbon filtration, UV treatment, monochloramine addition and pH adjustment.
    Figure 2 reports 62 measurements of total organic carbon in finished water.
  snapshot_sha256: 7669caf5696c8ba70d5f818cd5ef8c2818daa694ab7eaee410d62f0f5b20f6e9
  accessed_at: '2026-12-17T14:41:25.737677Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1039/D0EW00933D
  locator: Full-scale results and Figure 2, intake and rapid-sand-filter outlet
  summary: The full-scale works treated Lake Mälaren water. From the intake to the
    outlet of rapid sand filtration, mean total organic carbon declined from 7.9 ±
    0.4 to 4.3 ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded
    sand filtration. The observed change covers these steps together.
  snapshot_sha256: 7669caf5696c8ba70d5f818cd5ef8c2818daa694ab7eaee410d62f0f5b20f6e9
  accessed_at: '2026-12-17T14:41:25.737677Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1039/D0EW00933D
  locator: Full-scale results and Figure 2, carbon filter and finished product
  summary: The authors report no further removal of total organic carbon across biological
    activated carbon filtration and the subsequent finishing steps, which included
    UV treatment and monochloramine addition. This is a whole-process observation
    without a separate monochloramine control.
  snapshot_sha256: 7669caf5696c8ba70d5f818cd5ef8c2818daa694ab7eaee410d62f0f5b20f6e9
  accessed_at: '2026-12-17T14:41:25.737677Z'
  support: supports
- evidence_id: E5
  kind: database
  reference: https://gold.jgi.doe.gov/download
  locator: GOLD node 5856, separate path BioSample table and public workbook
  summary: The path has 32 BioSamples in the separate count table. Later sample descriptions
    include chloraminated drinking water at Camberley in England. The Swedish authors
    studied a different water system.
  snapshot_sha256: 87fe8e97ee73b50239b836692e33043272b460daf27ead45c34bacbdadf49320
  accessed_at: '2026-12-17T14:41:25.737677Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/chloraminated.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/malaren-chloraminated-finished-water-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/malaren-chloraminated-finished-water-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/malaren-chloraminated-finished-water-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk organic carbon along the production of chloraminated drinking water
  outcome: supported
  summary: Ullberg and colleagues sampled finished drinking water following biological
    activated carbon filtration, UV treatment, monochloramine addition and pH adjustment.
    Figure 2 reports 62 measurements of total organic carbon in finished water. The
    full-scale works treated Lake Mälaren water. From the intake to the outlet of
    rapid sand filtration, mean total organic carbon declined from 7.9 ± 0.4 to 4.3
    ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded sand
    filtration. The observed change covers these steps together. The authors report
    no further removal of total organic carbon across biological activated carbon
    filtration and the subsequent finishing steps, which included UV treatment and
    monochloramine addition. This is a whole-process observation without a separate
    monochloramine control.
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: malaren-chloraminated-finished-water-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Full-scale carbon measurements distinguish the earlier reduction from the
    finished-water comparison
  description: Ullberg and colleagues sampled finished drinking water following biological
    activated carbon filtration, UV treatment, monochloramine addition and pH adjustment.
    Figure 2 reports 62 measurements of total organic carbon in finished water. The
    full-scale works treated Lake Mälaren water. From the intake to the outlet of
    rapid sand filtration, mean total organic carbon declined from 7.9 ± 0.4 to 4.3
    ± 0.1 mg per litre. Coagulation, flocculation and sedimentation preceded sand
    filtration. The observed change covers these steps together. The authors report
    no further removal of total organic carbon across biological activated carbon
    filtration and the subsequent finishing steps, which included UV treatment and
    monochloramine addition. This is a whole-process observation without a separate
    monochloramine control.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chloraminated.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the stage-specific total organic carbon results through production
    of finished chloraminated water.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the full-scale results, sample counts and concentration units against Figures
    1 and 2.
  - Keep intermediate sand-filtered water and the finished chloraminated water distinct.
  target_ids:
  - habitatmech:GOLD.1aca20ff55
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chloraminated.yaml
    role: Authoritative study graph
limitations:
- The authors sampled points in one operating treatment train. Several steps intervene
  between samples, preventing attribution of carbon removal to an individual unit
  or disinfectant.
- Concentrations are bulk total organic carbon. No soil source fraction or microbial
  mechanism was measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T225732Z-chloraminated
  relationship: The field study supplies a measured example of the qualified water
    material described by the earlier review. Camberley and Lake Mälaren represent
    distinct systems.
```
