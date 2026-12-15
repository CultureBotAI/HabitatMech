# Field and laboratory evidence for sulfate reduction in Mono Lake sediment

- Review: 20261215T161111Z-mono-lake-sediment-evidence-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T16:08:36Z
- Finished UTC: 2026-12-15T16:11:11.026902Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The first edge documents field provenance. The second connects the collected sediment to the laboratory comparison, and the third reports the measured difference in potential sulfate reduction. The original study supports all three claims at their existing scope.

## Scope And Provenance

Study setting and evidential support on all three edges of the existing Mono Lake sulfate-reduction graph.

Selection: All three claim-level citations in one existing graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 956ea1e8217d7d517298acd89df6e5b0d99437d3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002209 | data/habitats/aquatic/saline_lake_sediment.yaml | generated | saline lake sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed-schema validation | passed | True | ENVO:00002209 | The existing record passed closed validation. |
| Baseline strict validation | passed | True | ENVO:00002209 | The source record passed strict validation. |
| Assessed evidence overlay | passed | True | ENVO:00002209 | Native validation passed on the proposed three-item assessment. |
| Projection and strict validation | passed | True | ENVO:00002209 | One owner changed among 3,218 in the native rebuild. The strictly validated projection differs from the current graph by exactly five optional evidence fields. |

## Scientific And Domain Assessments

### Mono Lake littoral sediment

identity: supported. Targets: ENVO:00002209.

The named field collection directly supports the study example. The alias question predates this graph and receives no new evidence here.

### Laboratory sediment comparison

evidence: supported. Targets: ENVO:00002209.

The primary Methods describe both the material provenance and the laboratory manipulation. The second edge specifically identifies the sediment supplying the experimental salinity comparison.

### Directly measured potential sulfate reduction rates

graph: supported. Targets: ENVO:00002209.

The numerical decrease is supported in this matched salinity comparison. The two measured rates do not establish pairwise statistical significance or an in situ sulfur flux.

## Findings

### F4: Five available evidence assessments are missing from the Mono Lake graph

minor / open / confirmed; issue key: envo-00002209-kulp2007-evidence-settings-support.

The source supports one field provenance claim and two claims from a laboratory comparison of removed sediment.

## Recommended Actions And Acceptance Checks

### A1

Add FIELD_STUDY to the habitat example, IN_VITRO to the laboratory comparison source, and SUPPORT to each of the three cited claims.

- Verify the entire original graph and all existing evidence text after removing the five new fields.
- Force the validated canary; preserve past events and both source assertion units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/saline_lake_sediment.yaml; Complete current habitat record, source evidence and graph | supports | The existing record describes saline-lake bottom sediment with the Mono Lake case. Its exact grounding, source attestations and graph are available for a field-specific assessment. |
| E2 | curation/causal_graphs/saline_lake_sediment.yaml; Three evidence items in saline_lake_sediment_kulp2007_salinity_sulfate_reduction | supports | All three claims cite the original report. The first two lack evidence-source types, the rate evidence is already marked IN_VITRO, and all three lack explicit support assessments. |
| E3 | https://doi.org/10.1128/AEM.00771-07; Study sites and sampling, p. 5131 | supports | The investigators collected surficial sediment from the shallow littoral zone of Mono Lake. This directly supports the field habitat example. |
| E4 | https://doi.org/10.1128/AEM.00771-07; Sediment preparation and sulfate assays, p. 5131 | supports | The investigators used the collected sediment in an imposed salinity comparison outside the lake. The two selected lactate-amended treatments used matched sulfate and electron donor conditions. |
| E5 | https://doi.org/10.1128/AEM.00771-07; Sulfate reduction results, p. 5134, Figure 4D and caption | supports | The seven-day slurry comparison yielded potential sulfate reduction rates of 0.66 and 0.26 µmol/mL/day at 25 and 90 g/L, respectively. The open symbols denote Mono Lake. A pairwise test for these two values is unreported. |
| E6 | reviews/structured/20261215T105303Z-saline-lake-sediment-sulfate-and-alias/review.yaml; Applied graph source F3 and separate unresolved synonym F2 | supports | The prior review supported adding the measured graph and left the ontology alias question open. |

## Limits And Additional Notes

- The two potential rates describe amended slurries. The paper reports no pairwise significance test for the 25 and 90 g/L values. The replicate slurries are from the sampled material.
- The graph does not measure a field sulfate-reduction rate or a lake-wide flux. This claim-level assessment leaves the source and synonym findings independent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T161111Z-mono-lake-sediment-evidence-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: Field and laboratory evidence for sulfate reduction in Mono Lake sediment
started_at: '2026-12-15T16:08:36Z'
finished_at: '2026-12-15T16:11:11.026902Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the original paper and visually inspected
    the cited figure, the axes, the open Mono Lake series and the accompanying rates
    independently of the prior saved review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 956ea1e8217d7d517298acd89df6e5b0d99437d3
  state: git_commit
  inputs:
  - path: curation/causal_graphs/saline_lake_sediment.yaml
    sha256: cd5bad9f78c3fe8ddebb54281ee97cc0f4d0b054354fab869e7b292f834ca2d2
    role: context
  - path: data/habitats/aquatic/saline_lake_sediment.yaml
    sha256: d3a434abbd4eeb272932cae19387d5391894a8e09be528881cd8c599e993c8e9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T111106Z-saline_lake_sediment/review.yaml
    sha256: b8890f1568c0ec2454e132dbf7067ed5aaabef86403f8a5daad46319b44d9da4
    role: context
  - path: reviews/structured/20261012T115107Z-saline_lake_sediment-followup/review.yaml
    sha256: 738705016f2073fe27777e331927e9615954b0a6a3ea52d2368d1c523fa7d96b
    role: context
  - path: reviews/structured/20261215T105303Z-saline-lake-sediment-sulfate-and-alias/review.yaml
    sha256: c96eb910a8471b8231663b2c35681e0f774994bf0fffbb1b9e13321df5944ec0
    role: context
targets:
- target_id: ENVO:00002209
  path: data/habitats/aquatic/saline_lake_sediment.yaml
  kind: generated
  label: saline lake sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Saline lake sediment causal overlay
scope:
  description: Study setting and evidential support on all three edges of the existing
    Mono Lake sulfate-reduction graph.
  selection: All three claim-level citations in one existing graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002209
summary: The first edge documents field provenance. The second connects the collected
  sediment to the laboratory comparison, and the third reports the measured difference
  in potential sulfate reduction. The original study supports all three claims at
  their existing scope.
checks:
- check_id: C1
  name: Baseline closed-schema validation
  command: just validate data/habitats/aquatic/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The existing record passed closed validation.
- check_id: C2
  name: Baseline strict validation
  command: just validate-strict data/habitats/aquatic/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The source record passed strict validation.
- check_id: C3
  name: Assessed evidence overlay
  command: just validate-causal .temp/mono-edge-assessment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: Native validation passed on the proposed three-item assessment.
- check_id: C4
  name: Projection and strict validation
  command: just validate-strict .temp/mono-edge-assessment/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: One owner changed among 3,218 in the native rebuild. The strictly validated
    projection differs from the current graph by exactly five optional evidence fields.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/saline_lake_sediment.yaml
  locator: Complete current habitat record, source evidence and graph
  summary: The existing record describes saline-lake bottom sediment with the Mono
    Lake case. Its exact grounding, source attestations and graph are available for
    a field-specific assessment.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: d3a434abbd4eeb272932cae19387d5391894a8e09be528881cd8c599e993c8e9
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/saline_lake_sediment.yaml
  locator: Three evidence items in saline_lake_sediment_kulp2007_salinity_sulfate_reduction
  summary: All three claims cite the original report. The first two lack evidence-source
    types, the rate evidence is already marked IN_VITRO, and all three lack explicit
    support assessments.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: cd5bad9f78c3fe8ddebb54281ee97cc0f4d0b054354fab869e7b292f834ca2d2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00771-07
  locator: Study sites and sampling, p. 5131
  summary: The investigators collected surficial sediment from the shallow littoral
    zone of Mono Lake. This directly supports the field habitat example.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: 9795f6b02d30e6e6630dfff9918afe3d205bb92ddd178228ec76e94a39eebe1a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00771-07
  locator: Sediment preparation and sulfate assays, p. 5131
  summary: The investigators used the collected sediment in an imposed salinity comparison
    outside the lake. The two selected lactate-amended treatments used matched sulfate
    and electron donor conditions.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: 9795f6b02d30e6e6630dfff9918afe3d205bb92ddd178228ec76e94a39eebe1a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00771-07
  locator: Sulfate reduction results, p. 5134, Figure 4D and caption
  summary: The seven-day slurry comparison yielded potential sulfate reduction rates
    of 0.66 and 0.26 µmol/mL/day at 25 and 90 g/L, respectively. The open symbols
    denote Mono Lake. A pairwise test for these two values is unreported.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: 9795f6b02d30e6e6630dfff9918afe3d205bb92ddd178228ec76e94a39eebe1a
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261215T105303Z-saline-lake-sediment-sulfate-and-alias/review.yaml
  locator: Applied graph source F3 and separate unresolved synonym F2
  summary: The prior review supported adding the measured graph and left the ontology
    alias question open.
  support: supports
  accessed_at: '2026-12-15T16:11:11.021537Z'
  snapshot_sha256: c96eb910a8471b8231663b2c35681e0f774994bf0fffbb1b9e13321df5944ec0
assessments:
- assessment_id: A1
  area: identity
  topic: Mono Lake littoral sediment
  outcome: supported
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The named field collection directly supports the study example. The alias
    question predates this graph and receives no new evidence here.
- assessment_id: A2
  area: evidence
  topic: Laboratory sediment comparison
  outcome: supported
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The primary Methods describe both the material provenance and the laboratory
    manipulation. The second edge specifically identifies the sediment supplying the
    experimental salinity comparison.
- assessment_id: A3
  area: graph
  topic: Directly measured potential sulfate reduction rates
  outcome: supported
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E2
  - E4
  - E5
  summary: The numerical decrease is supported in this matched salinity comparison.
    The two measured rates do not establish pairwise statistical significance or an
    in situ sulfur flux.
findings:
- finding_id: F4
  issue_key: envo-00002209-kulp2007-evidence-settings-support
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Five available evidence assessments are missing from the Mono Lake graph
  description: The source supports one field provenance claim and two claims from
    a laboratory comparison of removed sediment.
  target_ids:
  - ENVO:00002209
  field_paths:
  - causal_graphs
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Saline lake sediment causal overlay
actions:
- action_id: A1
  description: Add FIELD_STUDY to the habitat example, IN_VITRO to the laboratory
    comparison source, and SUPPORT to each of the three cited claims.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00002209
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Saline lake sediment causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the entire original graph and all existing evidence text after removing
    the five new fields.
  - Force the validated canary; preserve past events and both source assertion units.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T105303Z-saline-lake-sediment-sulfate-and-alias
  relationship: Assesses the evidence on the graph proposed in F3. The separate ontology
    synonym F2 remains open.
limitations:
- The two potential rates describe amended slurries. The paper reports no pairwise
  significance test for the 25 and 90 g/L values. The replicate slurries are from
  the sampled material.
- The graph does not measure a field sulfate-reduction rate or a lake-wide flux. This
  claim-level assessment leaves the source and synonym findings independent.
```
