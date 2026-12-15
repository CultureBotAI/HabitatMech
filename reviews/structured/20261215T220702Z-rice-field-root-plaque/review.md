# Seasonal iron accumulation at the surface of field-grown rice roots

- Review: 20261215T220702Z-rice-field-root-plaque
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:05:09.069763Z
- Finished UTC: 2026-12-15T22:07:02.557735Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The amount of extractable iron in rice root plaque per gram of dry root rose over the season in a study of twelve outdoor paddy plots in Delaware.

## Scope And Provenance

The sampled exterior of rice roots growing in paddy soil and the iron plaque retained there after removal of the surrounding soil.

Selection: The native rhizoplane includes the outer root surface and material closely adhering to it. The sampled plaque occupied that surface.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001181 | data/habitats/host_associated/rhizoplane.yaml | generated | rhizoplane |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001181 | The native validation passed. |
| overlay | passed | True | ENVO:01001181 | The native validation passed. |
| strict | passed | True | ENVO:01001181 | The native validation passed. |

## Scientific And Domain Assessments

### Time series of extractable iron on paddy-grown rice root surfaces

evidence: supported. Targets: ENVO:01001181.

Chan et al. measured plaque iron over five stages through harvest and reported its fastest increases from day 71 to 88 and day 88 to 98 after transplanting.

## Findings

### F1: The existing rhizoplane graph covers a seedling assay and leaves field surface chemistry unrepresented

minor / open / confirmed; issue key: rice-field-root-plaque.

The field study measured an adhering mineral deposit on a defined component of the rhizoplane across the rice growing season.

## Recommended Actions And Acceptance Checks

### ACT1

Add the plaque iron time course as a field observation with its sampling compartment and normalization.

- Preserve the complete seedling assay and its original evidence.
- Identify plaque on the cleaned root, five growth stages and iron mass per dry root mass.
- Report the seasonal association without assigning a specific microbial cause.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizoplane.yaml; Native definition, GOLD path and existing experimental graph | supports | The record includes the outer root surface with closely adhering material. |
| E2 | https://doi.org/10.1128/aem.00570-23; Figure 1A, results for plaque iron, root and soil sampling, and plaque iron analysis. The snapshot records the curator's reading. | supports | Chan et al. measured seasonal iron accumulation in root plaque across twelve paddy plots and normalized the extracted iron to the dry mass of each sampled root system. |
| E3 | https://doi.org/10.1128/aem.00570-23; Publisher-deposited article title, authors and DOI | supports | Chan and colleagues published the rice root plaque study in Applied and Environmental Microbiology. |

## Limits And Additional Notes

- Growth stage, elapsed time and changes in the outdoor paddy covary.
- Each time point used different plants. The published seasonal series includes plots with differing prior silicon amendments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T220702Z-rice-field-root-plaque
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal iron accumulation at the surface of field-grown rice roots
started_at: '2026-12-15T22:05:09.069763Z'
finished_at: '2026-12-15T22:07:02.557735Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the native owner and existing seedling assay against
    the field sampling design, the method used to distinguish plaque from soil, the
    authors' account of the time course and Figure 1A.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The amount of extractable iron in rice root plaque per gram of dry root rose
  over the season in a study of twelve outdoor paddy plots in Delaware.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizoplane.yaml
    sha256: fc6ec2f9534b3e19e118c44f53fb66949767a7c76f3ba3bfa6ed3ae8674085fc
    role: target
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: ENVO:01001181
  label: rhizoplane
  path: data/habitats/host_associated/rhizoplane.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
scope:
  description: The sampled exterior of rice roots growing in paddy soil and the iron
    plaque retained there after removal of the surrounding soil.
  selection: The native rhizoplane includes the outer root surface and material closely
    adhering to it. The sampled plaque occupied that surface.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001181
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizoplane.yaml
  locator: Native definition, GOLD path and existing experimental graph
  summary: The record includes the outer root surface with closely adhering material.
  snapshot_sha256: fc6ec2f9534b3e19e118c44f53fb66949767a7c76f3ba3bfa6ed3ae8674085fc
  accessed_at: '2026-12-15T22:07:02.557735Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00570-23
  locator: Figure 1A, results for plaque iron, root and soil sampling, and plaque
    iron analysis. The snapshot records the curator's reading.
  summary: Chan et al. measured seasonal iron accumulation in root plaque across twelve
    paddy plots and normalized the extracted iron to the dry mass of each sampled
    root system.
  snapshot_sha256: e2060f605974a8486a54b1ce73dc67d8ea9c996a228ccf41cf393a34ec6be736
  accessed_at: '2026-12-15T22:07:02.557735Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00570-23
  locator: Publisher-deposited article title, authors and DOI
  summary: Chan and colleagues published the rice root plaque study in Applied and
    Environmental Microbiology.
  snapshot_sha256: 76298b2e8bf8a9a2419721b38d981fb62818d1644489dabba804b92e5a700cac
  accessed_at: '2026-12-15T22:07:02.557735Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizoplane.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rice-field-root-plaque/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rice-field-root-plaque/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rice-field-root-plaque/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Time series of extractable iron on paddy-grown rice root surfaces
  outcome: supported
  summary: Chan et al. measured plaque iron over five stages through harvest and reported
    its fastest increases from day 71 to 88 and day 88 to 98 after transplanting.
  target_ids:
  - ENVO:01001181
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: rice-field-root-plaque
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing rhizoplane graph covers a seedling assay and leaves field surface
    chemistry unrepresented
  description: The field study measured an adhering mineral deposit on a defined component
    of the rhizoplane across the rice growing season.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the plaque iron time course as a field observation with its sampling
    compartment and normalization.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the complete seedling assay and its original evidence.
  - Identify plaque on the cleaned root, five growth stages and iron mass per dry
    root mass.
  - Report the seasonal association without assigning a specific microbial cause.
  target_ids:
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
limitations:
- Growth stage, elapsed time and changes in the outdoor paddy covary.
- Each time point used different plants. The published seasonal series includes plots
  with differing prior silicon amendments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The earlier assessment examined the laboratory seedling evidence.
    The present study adds measurements from soil-grown plants outdoors.
```
