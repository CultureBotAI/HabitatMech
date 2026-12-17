# Oxygen and water content control initial nitrous oxide production in Heinersreuth garden soil

- Review: 20261217T093100Z-heinersreuth-garden-soil-oxygen-and-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T09:28:35.024820Z
- Finished UTC: 2026-12-17T09:31:00.048820Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In unamended garden soil from Heinersreuth, initial nitrous oxide production became detectable when oxygen was removed. Under anoxia, production per gram dry soil declined as water content increased.

## Scope And Provenance

Initial nitrous oxide production in unamended garden soil in the oxygen and water treatments of Table 4.

Selection: Table 1 identifies site H as a garden at Heinersreuth. Table 4 explicitly identifies soil from site H as its experimental material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7f4914c2d51e67cf2ff77673df8d223614ba6be8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002263 | The native validation passed. |
| overlay | passed | True | ENVO:00002263 | The native validation passed. |
| strict | passed | True | ENVO:00002263 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrous oxide production by garden soil under oxic and anoxic conditions

evidence: supported. Targets: ENVO:00002263.

Horn et al. used unamended sandy clay loam from site H, an organically managed garden at Heinersreuth. They measured initial nitrous oxide production in triplicate microcosms. The paper reports linear rates during the first 10 to 24 hours. At the fresh soil water content of 18%, mean nitrous oxide production was undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil per hour under anoxia. Table 4 gives means and standard deviations of three microcosms. Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and 0.18 nmol per gram dry soil per hour at 18%, 50% and 70% water content, respectively. The decline was observed in unamended soil from site H.

## Findings

### F1: A controlled garden soil study distinguishes oxygen and water-content effects on gas production

minor / open / confirmed; issue key: heinersreuth-garden-soil-oxygen-and-moisture.

Horn et al. used unamended sandy clay loam from site H, an organically managed garden at Heinersreuth. They measured initial nitrous oxide production in triplicate microcosms. The paper reports linear rates during the first 10 to 24 hours. At the fresh soil water content of 18%, mean nitrous oxide production was undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil per hour under anoxia. Table 4 gives means and standard deviations of three microcosms. Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and 0.18 nmol per gram dry soil per hour at 18%, 50% and 70% water content, respectively. The decline was observed in unamended soil from site H.

## Recommended Actions And Acceptance Checks

### ACT1

Add the oxygen comparison at fresh soil water content and the water-content series under anoxia.

- Match Table 4 site H to the garden in Table 1.
- Distinguish fresh-water-content oxic versus anoxic conditions from the separate water series under anoxia.
- Verify the initial rate, units and three earlier graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden_soil.yaml; Native identity and source attestation | supports | Table 1 identifies site H as a garden at Heinersreuth. Table 4 explicitly identifies soil from site H as its experimental material. |
| E2 | https://doi.org/10.1128/AEM.69.3.1662-1669.2003; Methods, Table 1 and Table 4 footnotes | supports | Horn et al. used unamended sandy clay loam from site H, an organically managed garden at Heinersreuth. They measured initial nitrous oxide production in triplicate microcosms. The paper reports linear rates during the first 10 to 24 hours. Table 4 compares oxygen availability at the fresh soil water content and compares three water contents under anoxia. |
| E3 | https://doi.org/10.1128/AEM.69.3.1662-1669.2003; Results, Table 4, oxic and anoxic fresh soil | supports | At the fresh soil water content of 18%, mean nitrous oxide production was undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil per hour under anoxia. Table 4 gives means and standard deviations of three microcosms. |
| E4 | https://doi.org/10.1128/AEM.69.3.1662-1669.2003; Results, Table 4, anoxic water-content series | supports | Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and 0.18 nmol per gram dry soil per hour at 18%, 50% and 70% water content, respectively. The decline was observed in unamended soil from site H. |

## Limits And Additional Notes

- The results describe potential gas production in laboratory microcosms prepared from one garden. The assay does not identify a responsible organism or quantify field flux.
- The authors suggest dilution of nitrate or nitrite as an explanation for the water-content effect. They did not independently test this mechanism in Table 4.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T093100Z-heinersreuth-garden-soil-oxygen-and-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Oxygen and water content control initial nitrous oxide production in Heinersreuth
  garden soil
started_at: '2026-12-17T09:28:35.024820Z'
finished_at: '2026-12-17T09:31:00.048820Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the source site and soil in Table 1, the treatment means,
    errors and replication in Table 4, and the rate definition in footnote a.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In unamended garden soil from Heinersreuth, initial nitrous oxide production
  became detectable when oxygen was removed. Under anoxia, production per gram dry
  soil declined as water content increased.
source:
  git_revision: 7f4914c2d51e67cf2ff77673df8d223614ba6be8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: 3ec2385521ce6531d5eea4294801682891df761000d37a4bef1cdef817466b16
    role: target
  - path: reviews/structured/20261216T131742Z-mizoram-garden-soil-compost/review.yaml
    sha256: db9f657dd70a11563c6f855748897cf66283993e612041bffde8b60be0b7048c
    role: context
targets:
- target_id: ENVO:00002263
  label: garden soil
  path: data/habitats/terrestrial/garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Initial nitrous oxide production in unamended garden soil in the oxygen
    and water treatments of Table 4.
  selection: Table 1 identifies site H as a garden at Heinersreuth. Table 4 explicitly
    identifies soil from site H as its experimental material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002263
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden_soil.yaml
  locator: Native identity and source attestation
  summary: Table 1 identifies site H as a garden at Heinersreuth. Table 4 explicitly
    identifies soil from site H as its experimental material.
  snapshot_sha256: 3ec2385521ce6531d5eea4294801682891df761000d37a4bef1cdef817466b16
  accessed_at: '2026-12-17T09:31:00.048820Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.3.1662-1669.2003
  locator: Methods, Table 1 and Table 4 footnotes
  summary: Horn et al. used unamended sandy clay loam from site H, an organically
    managed garden at Heinersreuth. They measured initial nitrous oxide production
    in triplicate microcosms. The paper reports linear rates during the first 10 to
    24 hours. Table 4 compares oxygen availability at the fresh soil water content
    and compares three water contents under anoxia.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-17T09:31:00.048820Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.3.1662-1669.2003
  locator: Results, Table 4, oxic and anoxic fresh soil
  summary: At the fresh soil water content of 18%, mean nitrous oxide production was
    undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil per
    hour under anoxia. Table 4 gives means and standard deviations of three microcosms.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-17T09:31:00.048820Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.3.1662-1669.2003
  locator: Results, Table 4, anoxic water-content series
  summary: Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and
    0.18 nmol per gram dry soil per hour at 18%, 50% and 70% water content, respectively.
    The decline was observed in unamended soil from site H.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-17T09:31:00.048820Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/heinersreuth-garden-soil-oxygen-and-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/heinersreuth-garden-soil-oxygen-and-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/heinersreuth-garden-soil-oxygen-and-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrous oxide production by garden soil under oxic and anoxic conditions
  outcome: supported
  summary: Horn et al. used unamended sandy clay loam from site H, an organically
    managed garden at Heinersreuth. They measured initial nitrous oxide production
    in triplicate microcosms. The paper reports linear rates during the first 10 to
    24 hours. At the fresh soil water content of 18%, mean nitrous oxide production
    was undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil
    per hour under anoxia. Table 4 gives means and standard deviations of three microcosms.
    Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and 0.18 nmol
    per gram dry soil per hour at 18%, 50% and 70% water content, respectively. The
    decline was observed in unamended soil from site H.
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: heinersreuth-garden-soil-oxygen-and-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled garden soil study distinguishes oxygen and water-content effects
    on gas production
  description: Horn et al. used unamended sandy clay loam from site H, an organically
    managed garden at Heinersreuth. They measured initial nitrous oxide production
    in triplicate microcosms. The paper reports linear rates during the first 10 to
    24 hours. At the fresh soil water content of 18%, mean nitrous oxide production
    was undetectable under oxic conditions and 0.90 ± 0.19 nmol per gram dry soil
    per hour under anoxia. Table 4 gives means and standard deviations of three microcosms.
    Under anoxia, mean initial nitrous oxide production was 0.90, 0.21 and 0.18 nmol
    per gram dry soil per hour at 18%, 50% and 70% water content, respectively. The
    decline was observed in unamended soil from site H.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the oxygen comparison at fresh soil water content and the water-content
    series under anoxia.
  finding_ids:
  - F1
  acceptance_checks:
  - Match Table 4 site H to the garden in Table 1.
  - Distinguish fresh-water-content oxic versus anoxic conditions from the separate
    water series under anoxia.
  - Verify the initial rate, units and three earlier graphs.
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
limitations:
- The results describe potential gas production in laboratory microcosms prepared
  from one garden. The assay does not identify a responsible organism or quantify
  field flux.
- The authors suggest dilution of nitrate or nitrite as an explanation for the water-content
  effect. They did not independently test this mechanism in Table 4.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T131742Z-mizoram-garden-soil-compost
  relationship: Earlier garden soil graphs address amendments, soil water and chemistry.
    This experiment tested oxygen and added water as controls on microbial gas production
    in unamended soil.
```
