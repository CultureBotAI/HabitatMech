# Tillage history and crop management were associated with microbial community composition in Kotkanoja clay soil

- Review: 20261217T225715Z-kotkanoja-clay-soil-tillage-and-microbial-communities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:53:20.628666Z
- Finished UTC: 2026-12-17T22:57:15.517324Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay. Four management treatments had four plots each. Each microbial sample combined at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation with or without ploughing. Subsequent October samples also included crop changes. Fungal communities separated by tillage history before diversification. Across samples, the four management treatments explained 16.09% of variation in fungal composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages span both the earlier tillage and later crop contrasts. Bacterial communities also separated by tillage history in May 2018. Across samples, management treatment explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for each). Season and year are part of the sampling-time comparison.

## Scope And Provenance

Bulk soil community measurements before and after crop diversification in a long-term tillage trial in southern Finland.

Selection: Soil which is primarily composed of clay.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 68ca43bcd06af91a7808d4c3f336370b4460c6ab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002262 | The native validation passed. |
| overlay | passed | True | ENVO:00002262 | The native validation passed. |
| strict | passed | True | ENVO:00002262 | The native validation passed. |

## Scientific And Domain Assessments

### Tillage history and crop management were associated with microbial community composition in Kotkanoja clay soil

evidence: supported. Targets: ENVO:00002262.

Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay. Four management treatments had four plots each. Each microbial sample combined at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation with or without ploughing. Subsequent October samples also included crop changes. Fungal communities separated by tillage history before diversification. Across samples, the four management treatments explained 16.09% of variation in fungal composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages span both the earlier tillage and later crop contrasts. Bacterial communities also separated by tillage history in May 2018. Across samples, management treatment explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for each). Season and year are part of the sampling-time comparison. The May comparison found no significant ten-year tillage effect on qPCR abundances of amoA, narG or nirK in bulk soil. These are DNA measurements. Gene expression and in situ process rates were not measured by qPCR. Ten years of tillage management had no detectable baseline effect on potential nitrification. Later measurements differed across sampling dates and management treatments, with a significant treatment by time interaction. The assay reports potential activity.

## Findings

### F1: Tillage history and crop management were associated with microbial community composition in Kotkanoja clay soil

minor / open / confirmed; issue key: kotkanoja-clay-soil-tillage-and-microbial-communities.

Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay. Four management treatments had four plots each. Each microbial sample combined at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation with or without ploughing. Subsequent October samples also included crop changes. Fungal communities separated by tillage history before diversification. Across samples, the four management treatments explained 16.09% of variation in fungal composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages span both the earlier tillage and later crop contrasts. Bacterial communities also separated by tillage history in May 2018. Across samples, management treatment explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for each). Season and year are part of the sampling-time comparison. The May comparison found no significant ten-year tillage effect on qPCR abundances of amoA, narG or nirK in bulk soil. These are DNA measurements. Gene expression and in situ process rates were not measured by qPCR. Ten years of tillage management had no detectable baseline effect on potential nitrification. Later measurements differed across sampling dates and management treatments, with a significant treatment by time interaction. The assay reports potential activity.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_soil.yaml; Native identity and source attestation | supports | Soil which is primarily composed of clay. |
| E2 | https://doi.org/10.1007/s00374-024-01797-x; Methods, site treatments, Table 1 and sampling | supports | Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay. Four management treatments had four plots each. Each microbial sample combined at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation with or without ploughing. Subsequent October samples also included crop changes. |
| E3 | https://doi.org/10.1007/s00374-024-01797-x; Figure 1 and Table 2 | supports | Fungal communities separated by tillage history before diversification. Across samples, the four management treatments explained 16.09% of variation in fungal composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages span both the earlier tillage and later crop contrasts. |
| E4 | https://doi.org/10.1007/s00374-024-01797-x; Figure 2 and Table 2 | supports | Bacterial communities also separated by tillage history in May 2018. Across samples, management treatment explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for each). Season and year are part of the sampling-time comparison. |
| E5 | https://doi.org/10.1007/s00374-024-01797-x; Results, N cycle, and ten-year contrast reported for Table S6 | supports | The May comparison found no significant ten-year tillage effect on qPCR abundances of amoA, narG or nirK in bulk soil. These are DNA measurements. Gene expression and in situ process rates were not measured by qPCR. |
| E6 | https://doi.org/10.1007/s00374-024-01797-x; Results, N cycle, Table 3 and reported Table S6 baseline comparison | supports | Ten years of tillage management had no detectable baseline effect on potential nitrification. Later measurements differed across sampling dates and management treatments, with a significant treatment by time interaction. The assay reports potential activity. |

## Limits And Additional Notes

- Field treatment, repeated sampling and within-plot subsampling are different observation units.
- The later management groups combine tillage and crop history. The fourth group received a one-time ploughing, and whole-study variance components cannot be assigned to tillage alone.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T225715Z-kotkanoja-clay-soil-tillage-and-microbial-communities
kind: record
repository: CultureBotAI/HabitatMech
title: Tillage history and crop management were associated with microbial community
  composition in Kotkanoja clay soil
started_at: '2026-12-17T22:53:20.628666Z'
finished_at: '2026-12-17T22:57:15.517324Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay.
  Four management treatments had four plots each. Each microbial sample combined at
  least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation
  with or without ploughing. Subsequent October samples also included crop changes.
  Fungal communities separated by tillage history before diversification. Across samples,
  the four management treatments explained 16.09% of variation in fungal composition
  (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages span
  both the earlier tillage and later crop contrasts. Bacterial communities also separated
  by tillage history in May 2018. Across samples, management treatment explained 9.88%
  of variation and sampling time explained 19.25% (P = 0.001 for each). Season and
  year are part of the sampling-time comparison.
source:
  git_revision: 68ca43bcd06af91a7808d4c3f336370b4460c6ab
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: 65d726e301d9b14baffa6de1f9185cfa93c36ff2df3d1825c6e5c33df08b0873
    role: target
  - path: reviews/structured/20261215T231640Z-swedish-clay-subsoil-traffic/review.yaml
    sha256: abefa4cdde7f9cc172da6aae1c1643ea673da0812682b9a719e64c6bd77f8e99
    role: context
targets:
- target_id: ENVO:00002262
  label: clay soil
  path: data/habitats/terrestrial/clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Bulk soil community measurements before and after crop diversification
    in a long-term tillage trial in southern Finland.
  selection: Soil which is primarily composed of clay.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_soil.yaml
  locator: Native identity and source attestation
  summary: Soil which is primarily composed of clay.
  snapshot_sha256: 65d726e301d9b14baffa6de1f9185cfa93c36ff2df3d1825c6e5c33df08b0873
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-024-01797-x
  locator: Methods, site treatments, Table 1 and sampling
  summary: Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay.
    Four management treatments had four plots each. Each microbial sample combined
    at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation
    with or without ploughing. Subsequent October samples also included crop changes.
  snapshot_sha256: 136c2d1a61e21ce4f4b818f43e3a8d805f64ec96a625fe8bcbc5bd7710d8f345
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-024-01797-x
  locator: Figure 1 and Table 2
  summary: Fungal communities separated by tillage history before diversification.
    Across samples, the four management treatments explained 16.09% of variation in
    fungal composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These
    percentages span both the earlier tillage and later crop contrasts.
  snapshot_sha256: 136c2d1a61e21ce4f4b818f43e3a8d805f64ec96a625fe8bcbc5bd7710d8f345
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-024-01797-x
  locator: Figure 2 and Table 2
  summary: Bacterial communities also separated by tillage history in May 2018. Across
    samples, management treatment explained 9.88% of variation and sampling time explained
    19.25% (P = 0.001 for each). Season and year are part of the sampling-time comparison.
  snapshot_sha256: 136c2d1a61e21ce4f4b818f43e3a8d805f64ec96a625fe8bcbc5bd7710d8f345
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-024-01797-x
  locator: Results, N cycle, and ten-year contrast reported for Table S6
  summary: The May comparison found no significant ten-year tillage effect on qPCR
    abundances of amoA, narG or nirK in bulk soil. These are DNA measurements. Gene
    expression and in situ process rates were not measured by qPCR.
  snapshot_sha256: 136c2d1a61e21ce4f4b818f43e3a8d805f64ec96a625fe8bcbc5bd7710d8f345
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-024-01797-x
  locator: Results, N cycle, Table 3 and reported Table S6 baseline comparison
  summary: Ten years of tillage management had no detectable baseline effect on potential
    nitrification. Later measurements differed across sampling dates and management
    treatments, with a significant treatment by time interaction. The assay reports
    potential activity.
  snapshot_sha256: 136c2d1a61e21ce4f4b818f43e3a8d805f64ec96a625fe8bcbc5bd7710d8f345
  accessed_at: '2026-12-17T22:57:15.517324Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kotkanoja-clay-soil-tillage-and-microbial-communities/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kotkanoja-clay-soil-tillage-and-microbial-communities/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kotkanoja-clay-soil-tillage-and-microbial-communities/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tillage history and crop management were associated with microbial community
    composition in Kotkanoja clay soil
  outcome: supported
  summary: Fritze and colleagues sampled bulk soil in a Finnish field with 64.8% clay.
    Four management treatments had four plots each. Each microbial sample combined
    at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation
    with or without ploughing. Subsequent October samples also included crop changes.
    Fungal communities separated by tillage history before diversification. Across
    samples, the four management treatments explained 16.09% of variation in fungal
    composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages
    span both the earlier tillage and later crop contrasts. Bacterial communities
    also separated by tillage history in May 2018. Across samples, management treatment
    explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for
    each). Season and year are part of the sampling-time comparison. The May comparison
    found no significant ten-year tillage effect on qPCR abundances of amoA, narG
    or nirK in bulk soil. These are DNA measurements. Gene expression and in situ
    process rates were not measured by qPCR. Ten years of tillage management had no
    detectable baseline effect on potential nitrification. Later measurements differed
    across sampling dates and management treatments, with a significant treatment
    by time interaction. The assay reports potential activity.
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: kotkanoja-clay-soil-tillage-and-microbial-communities
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tillage history and crop management were associated with microbial community
    composition in Kotkanoja clay soil
  description: Fritze and colleagues sampled bulk soil in a Finnish field with 64.8%
    clay. Four management treatments had four plots each. Each microbial sample combined
    at least nine subsamples from 5–10 cm. May 2018 followed ten years of cereal rotation
    with or without ploughing. Subsequent October samples also included crop changes.
    Fungal communities separated by tillage history before diversification. Across
    samples, the four management treatments explained 16.09% of variation in fungal
    composition (PERMANOVA P = 0.001), and sampling time explained 9.61%. These percentages
    span both the earlier tillage and later crop contrasts. Bacterial communities
    also separated by tillage history in May 2018. Across samples, management treatment
    explained 9.88% of variation and sampling time explained 19.25% (P = 0.001 for
    each). Season and year are part of the sampling-time comparison. The May comparison
    found no significant ten-year tillage effect on qPCR abundances of amoA, narG
    or nirK in bulk soil. These are DNA measurements. Gene expression and in situ
    process rates were not measured by qPCR. Ten years of tillage management had no
    detectable baseline effect on potential nitrification. Later measurements differed
    across sampling dates and management treatments, with a significant treatment
    by time interaction. The assay reports potential activity.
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
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
limitations:
- Field treatment, repeated sampling and within-plot subsampling are different observation
  units.
- The later management groups combine tillage and crop history. The fourth group received
  a one-time ploughing, and whole-study variance components cannot be assigned to
  tillage alone.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T231640Z-swedish-clay-subsoil-traffic
  relationship: Earlier studies examine runoff, subsoil traffic and added litter.
    This field experiment measured fungal and bacterial communities, nitrogen-cycle
    DNA markers and potential nitrification.
```
