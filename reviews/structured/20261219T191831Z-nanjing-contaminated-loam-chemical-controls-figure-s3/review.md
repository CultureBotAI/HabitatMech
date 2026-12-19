# Review the Nanjing loam phenanthrene controls against Supplementary Figure S3

- Review: 20261219T191831Z-nanjing-contaminated-loam-chemical-controls-figure-s3
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T19:17:03.200867Z
- Finished UTC: 2026-12-19T19:18:31.430634Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At day 60, nano-biochar and the unamended spiked control give approximately 5.2 and 6.7 mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in the matched inhibited soil (open symbols, right axis). Both sets are means ± SD of three microcosms per arm. Methods §2.2 corrects disappearance in each live replicate using the mean disappearance in the matched inhibited treatment at the same sampling time. Figure 1a and Table 1 report day-60 corrected disappearance of 68.17 ± 1.10% with nano-biochar and 58.31 ± 2.04% without amendment (mean ± SD, n = 3). Table 1 lists fitted parameters and a derived maximum rate separately.

## Scope And Provenance

Zhang et al. followed solvent-extractable phenanthrene in one field-collected, experimentally contaminated agricultural loam from Nanjing. The selected comparison is soil amended with nano-biochar and the same spiked soil without carbon amendment.

Selection: Zhang et al. followed solvent-extractable phenanthrene in one field-collected, experimentally contaminated agricultural loam from Nanjing. The selected comparison is soil amended with nano-biochar and the same spiked soil without carbon amendment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5ba2b50e49088d1bc505844e2935e0437f765327.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6df8395f3e | data/habitats/terrestrial/contaminated_loam_soil.yaml | generated | contaminated loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |

## Scientific And Domain Assessments

### Day-60 extractable phenanthrene and the matched inhibition correction

evidence: supported. Targets: habitatmech:GOLD.6df8395f3e.

Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At day 60, nano-biochar and the unamended spiked control give approximately 5.2 and 6.7 mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in the matched inhibited soil (open symbols, right axis). Both sets are means ± SD of three microcosms per arm. Methods §2.2 corrects disappearance in each live replicate using the mean disappearance in the matched inhibited treatment at the same sampling time. Figure 1a and Table 1 report day-60 corrected disappearance of 68.17 ± 1.10% with nano-biochar and 58.31 ± 2.04% without amendment (mean ± SD, n = 3). Table 1 lists fitted parameters and a derived maximum rate separately.

## Findings

### F1: The Nanjing chemical evidence note reports the published control figure as unavailable

minor / open / confirmed; issue key: nanjing-contaminated-loam-chemical-controls-figure-s3.

The archived publisher ZIP contains the PDF with Figure S3. The control figure and its sampling units can now be cited directly.

## Recommended Actions And Acceptance Checks

### ACT1

Correct the chemical disappearance evidence note using the published live and inhibited concentrations, the day-60 corrected percentages and their limits.

- Change only the named evidence note and retain its reference, edge and graph identifiers.
- Verify the two Figure S3 axes, plotting units, replication and uncertainty.
- Retain the two sibling studies, the other seven Nanjing edges and all prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.6df8395f3e; First graph, evidence note for contaminated_loam_zhang2026_increases_disappearance | supports | Original Results 3.1, visually inspected Figure 1a and Table 1 on page 8 report a 60-day corrected disappearance of 68.17% for NBC versus 58.31% for the phenanthrene-only control, with three microcosms per arm. These are endpoint means, distinct from fitted maximum rates. The figure and table do not give a pairwise significance label for this endpoint; no exact P value is asserted. Matched inhibited controls are described in Methods 2.2, but supplementary Figure S3 and replicate raw data were unavailable. No mineralization or specific biodegradation pathway is inferred. |
| E2 | DOI:10.3390/agriculture16171861; Methods §2.2, Results §3.1, Fig. 1a and Table 1, pp. 4 and 8; Supplementary Materials. | supports | Methods §2.2 corrects disappearance in each live replicate using the mean disappearance in the matched inhibited treatment at the same sampling time. Figure 1a and Table 1 report day-60 corrected disappearance of 68.17 ± 1.10% with nano-biochar and 58.31 ± 2.04% without amendment (mean ± SD, n = 3). Table 1 lists fitted parameters and a derived maximum rate separately. |
| E3 | DOI:10.3390/agriculture16171861; Publisher supplementary PDF, Fig. S3, p. S12, left panel, caption and both ordinates. | supports | Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At day 60, nano-biochar and the unamended spiked control give approximately 5.2 and 6.7 mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in the matched inhibited soil (open symbols, right axis). Both sets are means ± SD of three microcosms per arm. |

## Limits And Additional Notes

- The figure displays means and standard deviations. The publisher supplement contains one PDF and gives no individual replicate concentrations for Fig. S3.
- The endpoint comparison has no reported pairwise significance test. The correction estimates disappearance of recoverable parent compound. The study did not trace mineralization or establish a specific degradation pathway.
- Each arm comprised three independently allocated soil microcosms from one field soil. Successive collection dates are repeated observations of those microcosms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T191831Z-nanjing-contaminated-loam-chemical-controls-figure-s3
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Nanjing loam phenanthrene controls against Supplementary Figure
  S3
started_at: '2026-12-19T19:17:03.200867Z'
finished_at: '2026-12-19T19:18:31.430634Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the single PDF in the publisher ZIP byte for byte,
    compared its left and right figure scales with a separate reader, and checked
    the published Table 1 values and their derivation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At day
  60, nano-biochar and the unamended spiked control give approximately 5.2 and 6.7
  mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in the matched
  inhibited soil (open symbols, right axis). Both sets are means ± SD of three microcosms
  per arm. Methods §2.2 corrects disappearance in each live replicate using the mean
  disappearance in the matched inhibited treatment at the same sampling time. Figure
  1a and Table 1 report day-60 corrected disappearance of 68.17 ± 1.10% with nano-biochar
  and 58.31 ± 2.04% without amendment (mean ± SD, n = 3). Table 1 lists fitted parameters
  and a derived maximum rate separately.
source:
  git_revision: 5ba2b50e49088d1bc505844e2935e0437f765327
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_loam_soil.yaml
    sha256: 7d15a62da9cb237eb6c41fbaad4234f0c64843ae47348a41d5dd98804f84d910
    role: target
  - path: reviews/structured/20261219T050034Z-nanjing-contaminated-loam-and-bacterial-community-diversity/review.yaml
    sha256: ed4168b4dc3b641c76e35d566d91634757e431251d6c2d920ae74400954cd180
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6df8395f3e
  label: contaminated loam soil
  path: data/habitats/terrestrial/contaminated_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: Zhang et al. followed solvent-extractable phenanthrene in one field-collected,
    experimentally contaminated agricultural loam from Nanjing. The selected comparison
    is soil amended with nano-biochar and the same spiked soil without carbon amendment.
  selection: Zhang et al. followed solvent-extractable phenanthrene in one field-collected,
    experimentally contaminated agricultural loam from Nanjing. The selected comparison
    is soil amended with nano-biochar and the same spiked soil without carbon amendment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6df8395f3e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.6df8395f3e
  locator: First graph, evidence note for contaminated_loam_zhang2026_increases_disappearance
  summary: Original Results 3.1, visually inspected Figure 1a and Table 1 on page
    8 report a 60-day corrected disappearance of 68.17% for NBC versus 58.31% for
    the phenanthrene-only control, with three microcosms per arm. These are endpoint
    means, distinct from fitted maximum rates. The figure and table do not give a
    pairwise significance label for this endpoint; no exact P value is asserted. Matched
    inhibited controls are described in Methods 2.2, but supplementary Figure S3 and
    replicate raw data were unavailable. No mineralization or specific biodegradation
    pathway is inferred.
  snapshot_sha256: 7d15a62da9cb237eb6c41fbaad4234f0c64843ae47348a41d5dd98804f84d910
  accessed_at: '2026-12-19T19:18:31.430634Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/agriculture16171861
  locator: Methods §2.2, Results §3.1, Fig. 1a and Table 1, pp. 4 and 8; Supplementary
    Materials.
  summary: Methods §2.2 corrects disappearance in each live replicate using the mean
    disappearance in the matched inhibited treatment at the same sampling time. Figure
    1a and Table 1 report day-60 corrected disappearance of 68.17 ± 1.10% with nano-biochar
    and 58.31 ± 2.04% without amendment (mean ± SD, n = 3). Table 1 lists fitted parameters
    and a derived maximum rate separately.
  snapshot_sha256: 031714acdc3e6e339a6cf71ab564ab7245cbcf462d23838b7cc1a953b4b9e698
  accessed_at: '2026-12-19T19:18:31.430634Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/agriculture16171861
  locator: Publisher supplementary PDF, Fig. S3, p. S12, left panel, caption and both
    ordinates.
  summary: Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At
    day 60, nano-biochar and the unamended spiked control give approximately 5.2 and
    6.7 mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in
    the matched inhibited soil (open symbols, right axis). Both sets are means ± SD
    of three microcosms per arm.
  snapshot_sha256: b22574f8803aaf712467f73ce5f8b4fa6e0584acaaa60a1ff2d66c2633a1d36a
  accessed_at: '2026-12-19T19:18:31.430634Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/nanjing-contaminated-loam-chemical-controls-figure-s3/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/nanjing-contaminated-loam-chemical-controls-figure-s3/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/nanjing-contaminated-loam-chemical-controls-figure-s3/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Day-60 extractable phenanthrene and the matched inhibition correction
  outcome: supported
  summary: Figure S3 (p. S12, left panel) plots residual phenanthrene in mg/kg. At
    day 60, nano-biochar and the unamended spiked control give approximately 5.2 and
    6.7 mg/kg in live soil (solid symbols, left axis), and 18.3 and 17.9 mg/kg in
    the matched inhibited soil (open symbols, right axis). Both sets are means ± SD
    of three microcosms per arm. Methods §2.2 corrects disappearance in each live
    replicate using the mean disappearance in the matched inhibited treatment at the
    same sampling time. Figure 1a and Table 1 report day-60 corrected disappearance
    of 68.17 ± 1.10% with nano-biochar and 58.31 ± 2.04% without amendment (mean ±
    SD, n = 3). Table 1 lists fitted parameters and a derived maximum rate separately.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: nanjing-contaminated-loam-chemical-controls-figure-s3
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The Nanjing chemical evidence note reports the published control figure as
    unavailable
  description: The archived publisher ZIP contains the PDF with Figure S3. The control
    figure and its sampling units can now be cited directly.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Correct the chemical disappearance evidence note using the published
    live and inhibited concentrations, the day-60 corrected percentages and their
    limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Change only the named evidence note and retain its reference, edge and graph identifiers.
  - Verify the two Figure S3 axes, plotting units, replication and uncertainty.
  - Retain the two sibling studies, the other seven Nanjing edges and all prior history.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
limitations:
- The figure displays means and standard deviations. The publisher supplement contains
  one PDF and gives no individual replicate concentrations for Fig. S3.
- The endpoint comparison has no reported pairwise significance test. The correction
  estimates disappearance of recoverable parent compound. The study did not trace
  mineralization or establish a specific degradation pathway.
- Each arm comprised three independently allocated soil microcosms from one field
  soil. Successive collection dates are repeated observations of those microcosms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T050034Z-nanjing-contaminated-loam-and-bacterial-community-diversity
  relationship: The preceding review covered the community indices in this Nanjing
    graph. This review concerns the chemical disappearance edge.
```
