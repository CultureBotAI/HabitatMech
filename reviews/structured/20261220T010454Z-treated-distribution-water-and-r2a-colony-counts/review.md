# Recovery of heterotrophic colonies from distribution water on R2A agar

- Review: 20261220T010454Z-treated-distribution-water-and-r2a-colony-counts
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T01:03:03.018746Z
- Finished UTC: 2026-12-20T01:04:54.668944Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original water study recovered higher mean counts with R2A than plate count agar under a common spread method. With R2A, spread plates had higher means than membrane filters in a separate comparison.

## Scope And Provenance

Measured effects of agar type and plating method on the colony count recovered from treated distribution water.

Selection: R2A is the named material used in the original 1985 potable-water comparison. The water samples belong to that publication. The later GOLD project includes R2A and plant litter and retains the membership limitations documented in the prior review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4a4dd0001d | data/habitats/engineered/r2a_agar.yaml | generated | R2A agar medium |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4a4dd0001d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4a4dd0001d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4a4dd0001d | The native validation passed. |

## Scientific And Domain Assessments

### How did the medium and plating method affect the reported colony counts?

evidence: supported. Targets: habitatmech:GOLD.4a4dd0001d.

Reasoner and Geldreich used R2A agar to count heterotrophic colonies from treated distribution water. They compared the same water on different media and compared two counting methods on R2A. Each table reports means across water samples. Across three water samples, final mean counts on spread plates were 3,800 CFU/mL on R2A and 430 CFU/mL on plate count agar. Both results use the same plating method and 168-hour reading. Across ten distribution-water samples, final R2A means were 4,300 CFU/mL by spread plating and 1,500 CFU/mL by membrane filtration. The 168-hour values measure colonies recovered by each method.

## Findings

### F1: The R2A agar record lacks its original measured colony-count comparisons

minor / open / confirmed; issue key: treated-distribution-water-and-r2a-colony-counts.

Reasoner and Geldreich used R2A agar to count heterotrophic colonies from treated distribution water. They compared the same water on different media and compared two counting methods on R2A. Each table reports means across water samples. Across three water samples, final mean counts on spread plates were 3,800 CFU/mL on R2A and 430 CFU/mL on plate count agar. Both results use the same plating method and 168-hour reading. Across ten distribution-water samples, final R2A means were 4,300 CFU/mL by spread plating and 1,500 CFU/mL by membrane filtration. The 168-hour values measure colonies recovered by each method.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two matched comparisons and cite DOI:10.1128/aem.49.1.1-7.1985 (PMID 3883894).

- Check the same-method medium contrast, units and sample count.
- Compare the two R2A methods on the ten-sample series.
- Verify the PMID and separately identify the GOLD cohort limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/r2a_agar.yaml; Native identity and source attestation | supports | R2A is the named material used in the original 1985 potable-water comparison. The water samples belong to that publication. The later GOLD project includes R2A and plant litter and retains the membership limitations documented in the prior review. |
| E2 | https://doi.org/10.1128/aem.49.1.1-7.1985; Initial studies and Tables 2–3, printed page 2. | supports | Reasoner and Geldreich used R2A agar to count heterotrophic colonies from treated distribution water. They compared the same water on different media and compared two counting methods on R2A. Each table reports means across water samples. |
| E3 | https://doi.org/10.1128/aem.49.1.1-7.1985; Table 2, spread plates, 168-hour column, three samples. | supports | Across three water samples, final mean counts on spread plates were 3,800 CFU/mL on R2A and 430 CFU/mL on plate count agar. Both results use the same plating method and 168-hour reading. |
| E4 | https://doi.org/10.1128/aem.49.1.1-7.1985; Table 3, R2A spread and membrane-filter rows, 168-hour column, ten samples. | supports | Across ten distribution-water samples, final R2A means were 4,300 CFU/mL by spread plating and 1,500 CFU/mL by membrane filtration. The 168-hour values measure colonies recovered by each method. |

## Limits And Additional Notes

- Counts apply to culturable colony-forming units. The study does not measure species-specific recovery or population abundance in the original waters.
- Tables 2 and 3 describe three and ten samples respectively. Their means lack dispersion, and the overlap between these sample sets is unspecified.
- The historical decision and definition notes pair the original DOI with unrelated PMID 3880702. The R2A publication is PMID 3883894.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T010454Z-treated-distribution-water-and-r2a-colony-counts
kind: record
repository: CultureBotAI/HabitatMech
title: Recovery of heterotrophic colonies from distribution water on R2A agar
started_at: '2026-12-20T01:03:03.018746Z'
finished_at: '2026-12-20T01:04:54.668944Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared both rows against the original tables and sampling
    descriptions. A second reader verified the printed numbers and units. Checked
    the DOI and PubMed identifiers.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The original water study recovered higher mean counts with R2A than plate
  count agar under a common spread method. With R2A, spread plates had higher means
  than membrane filters in a separate comparison.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/engineered/r2a_agar.yaml
    sha256: dd7c599a3b8a1764242b32bf3365d7ec04def10f5525f2394e43d531e6ff51f2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261010T024621Z-r2a_agar/review.yaml
    sha256: 68377b2520d40043738ce6ca3eed879e47eb31a5aa59b3f91123c613b3c7c3e4
    role: context
targets:
- target_id: habitatmech:GOLD.4a4dd0001d
  label: R2A agar medium
  path: data/habitats/engineered/r2a_agar.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/r2a_agar.yaml
    role: Authoritative study graph
scope:
  description: Measured effects of agar type and plating method on the colony count
    recovered from treated distribution water.
  selection: R2A is the named material used in the original 1985 potable-water comparison.
    The water samples belong to that publication. The later GOLD project includes
    R2A and plant litter and retains the membership limitations documented in the
    prior review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4a4dd0001d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/r2a_agar.yaml
  locator: Native identity and source attestation
  summary: R2A is the named material used in the original 1985 potable-water comparison.
    The water samples belong to that publication. The later GOLD project includes
    R2A and plant litter and retains the membership limitations documented in the
    prior review.
  snapshot_sha256: dd7c599a3b8a1764242b32bf3365d7ec04def10f5525f2394e43d531e6ff51f2
  accessed_at: '2026-12-20T01:04:54.668944Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/aem.49.1.1-7.1985
  locator: Initial studies and Tables 2–3, printed page 2.
  summary: Reasoner and Geldreich used R2A agar to count heterotrophic colonies from
    treated distribution water. They compared the same water on different media and
    compared two counting methods on R2A. Each table reports means across water samples.
  snapshot_sha256: 0f24d629c9e13fe7080928b60b11f30fc5a73a52f7e252fee29f4b224db01cab
  accessed_at: '2026-12-20T01:04:54.668944Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.49.1.1-7.1985
  locator: Table 2, spread plates, 168-hour column, three samples.
  summary: Across three water samples, final mean counts on spread plates were 3,800
    CFU/mL on R2A and 430 CFU/mL on plate count agar. Both results use the same plating
    method and 168-hour reading.
  snapshot_sha256: 0f24d629c9e13fe7080928b60b11f30fc5a73a52f7e252fee29f4b224db01cab
  accessed_at: '2026-12-20T01:04:54.668944Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/aem.49.1.1-7.1985
  locator: Table 3, R2A spread and membrane-filter rows, 168-hour column, ten samples.
  summary: Across ten distribution-water samples, final R2A means were 4,300 CFU/mL
    by spread plating and 1,500 CFU/mL by membrane filtration. The 168-hour values
    measure colonies recovered by each method.
  snapshot_sha256: 0f24d629c9e13fe7080928b60b11f30fc5a73a52f7e252fee29f4b224db01cab
  accessed_at: '2026-12-20T01:04:54.668944Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/r2a_agar.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-ecology-c384/.temp/treated-distribution-water-and-r2a-colony-counts/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-ecology-c384/.temp/treated-distribution-water-and-r2a-colony-counts/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-ecology-c384/.temp/treated-distribution-water-and-r2a-colony-counts/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did the medium and plating method affect the reported colony counts?
  outcome: supported
  summary: Reasoner and Geldreich used R2A agar to count heterotrophic colonies from
    treated distribution water. They compared the same water on different media and
    compared two counting methods on R2A. Each table reports means across water samples.
    Across three water samples, final mean counts on spread plates were 3,800 CFU/mL
    on R2A and 430 CFU/mL on plate count agar. Both results use the same plating method
    and 168-hour reading. Across ten distribution-water samples, final R2A means were
    4,300 CFU/mL by spread plating and 1,500 CFU/mL by membrane filtration. The 168-hour
    values measure colonies recovered by each method.
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: treated-distribution-water-and-r2a-colony-counts
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The R2A agar record lacks its original measured colony-count comparisons
  description: Reasoner and Geldreich used R2A agar to count heterotrophic colonies
    from treated distribution water. They compared the same water on different media
    and compared two counting methods on R2A. Each table reports means across water
    samples. Across three water samples, final mean counts on spread plates were 3,800
    CFU/mL on R2A and 430 CFU/mL on plate count agar. Both results use the same plating
    method and 168-hour reading. Across ten distribution-water samples, final R2A
    means were 4,300 CFU/mL by spread plating and 1,500 CFU/mL by membrane filtration.
    The 168-hour values measure colonies recovered by each method.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/r2a_agar.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two matched comparisons and cite DOI:10.1128/aem.49.1.1-7.1985
    (PMID 3883894).
  finding_ids:
  - F1
  acceptance_checks:
  - Check the same-method medium contrast, units and sample count.
  - Compare the two R2A methods on the ten-sample series.
  - Verify the PMID and separately identify the GOLD cohort limits.
  target_ids:
  - habitatmech:GOLD.4a4dd0001d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/r2a_agar.yaml
    role: Authoritative study graph
limitations:
- Counts apply to culturable colony-forming units. The study does not measure species-specific
  recovery or population abundance in the original waters.
- Tables 2 and 3 describe three and ten samples respectively. Their means lack dispersion,
  and the overlap between these sample sets is unspecified.
- The historical decision and definition notes pair the original DOI with unrelated
  PMID 3880702. The R2A publication is PMID 3883894.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261010T024621Z-r2a_agar
  relationship: follows_up
```
