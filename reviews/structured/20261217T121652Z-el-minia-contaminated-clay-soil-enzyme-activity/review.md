# Cobalt addition, cellulose-degrading enzyme activity and paper mass loss in Nile Valley clay soil

- Review: 20261217T121652Z-el-minia-contaminated-clay-soil-enzyme-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:15:21.873248Z
- Finished UTC: 2026-12-17T12:16:52.935341Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding cobalt to field-collected Nile Valley clay reduced measured cellulase and β-glucosidase activity. Untreated filter paper beneath similarly treated soil lost a smaller fraction of its mass in a separate 21-day assay.

## Scope And Provenance

Cellulose-degrading enzyme activities and loss of dry filter-paper mass following a controlled cobalt addition to field-collected Egyptian clay soil.

Selection: GOLD counts nine organisms for a path describing contaminated clay soil. This experiment is an independent example of clay soil deliberately contaminated with cobalt after collection.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2b02c7a0e848e8d2a8abe9f5c3bd595ad70f08be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f389946d7 | data/habitats/terrestrial/contaminated_clay_soil.yaml | generated | contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |

## Scientific And Domain Assessments

### Soil enzyme activity and cellulose substrate mass loss in cobalt-contaminated clay

evidence: supported. Targets: habitatmech:GOLD.7f389946d7.

Haddad and colleagues collected Nile Valley soil from the upper 15 cm of fields before cultivation in El-Minia, Egypt. The soil contained 55.54% clay, 25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated clay soil. The experiment compared clay soil with 250 mg added cobalt per kilogram against clay soil treated with distilled water. The starting soil contained 6.55 mg total cobalt per kilogram. A parallel decomposition assay placed untreated filter paper beneath each soil treatment. At this cobalt addition, assayed cellulase activity was 21.9% lower than in the water-treated clay soil. Table 4 reports a least significant difference among metals of 2.3 percentage points at P &lt; 0.05 for this enzyme. Assayed β-glucosidase activity was 13.2% lower in cobalt-treated clay soil than in the water-treated clay soil. The least significant difference among metals for this enzyme was 1.3 percentage points at P &lt; 0.05. In a separate 21-day assay, untreated filter paper lost approximately 80% of its initial dry mass beneath control clay soil and 38% beneath clay soil with 250 mg added cobalt per kilogram (Figure 3b, filled circles). Five dishes represented each treatment.

## Findings

### F1: Adding cobalt to Nile Valley clay reduced two soil enzyme activities and loss of cellulose substrate mass

minor / open / confirmed; issue key: el-minia-contaminated-clay-soil-enzyme-activity.

Haddad and colleagues collected Nile Valley soil from the upper 15 cm of fields before cultivation in El-Minia, Egypt. The soil contained 55.54% clay, 25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated clay soil. The experiment compared clay soil with 250 mg added cobalt per kilogram against clay soil treated with distilled water. The starting soil contained 6.55 mg total cobalt per kilogram. A parallel decomposition assay placed untreated filter paper beneath each soil treatment. At this cobalt addition, assayed cellulase activity was 21.9% lower than in the water-treated clay soil. Table 4 reports a least significant difference among metals of 2.3 percentage points at P &lt; 0.05 for this enzyme. Assayed β-glucosidase activity was 13.2% lower in cobalt-treated clay soil than in the water-treated clay soil. The least significant difference among metals for this enzyme was 1.3 percentage points at P &lt; 0.05. In a separate 21-day assay, untreated filter paper lost approximately 80% of its initial dry mass beneath control clay soil and 38% beneath clay soil with 250 mg added cobalt per kilogram (Figure 3b, filled circles). Five dishes represented each treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the cobalt-contaminated Nile Valley clay experiment and distinguish laboratory enzyme activities from the separate dry-mass response.

- Verify the clay particle-size fractions, field source and the arm that contaminates the soil.
- Read the inhibition percentages and comparator in Table 4 and the clay-soil markers in Figure 3b.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_clay_soil.yaml; Native identity and source attestation | supports | GOLD counts nine organisms for a path describing contaminated clay soil. This experiment is an independent example of clay soil deliberately contaminated with cobalt after collection. |
| E2 | https://doi.org/10.1007/s13762-018-1918-1; Methods and Table 1, field provenance and texture | supports | Haddad and colleagues collected Nile Valley soil from the upper 15 cm of fields before cultivation in El-Minia, Egypt. The soil contained 55.54% clay, 25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated clay soil. |
| E3 | https://doi.org/10.1007/s13762-018-1918-1; Methods, enzyme and paper assays, and Table 1, starting cobalt | supports | The experiment compared clay soil with 250 mg added cobalt per kilogram against clay soil treated with distilled water. The starting soil contained 6.55 mg total cobalt per kilogram. A parallel decomposition assay placed untreated filter paper beneath each soil treatment. |
| E4 | https://doi.org/10.1007/s13762-018-1918-1; Table 4, cobalt, clay soil, cellulase inhibition | supports | At this cobalt addition, assayed cellulase activity was 21.9% lower than in the water-treated clay soil. Table 4 reports a least significant difference among metals of 2.3 percentage points at P &lt; 0.05 for this enzyme. |
| E5 | https://doi.org/10.1007/s13762-018-1918-1; Table 4, cobalt, clay soil, beta-glucosidase inhibition | supports | Assayed β-glucosidase activity was 13.2% lower in cobalt-treated clay soil than in the water-treated clay soil. The least significant difference among metals for this enzyme was 1.3 percentage points at P &lt; 0.05. |
| E6 | https://doi.org/10.1007/s13762-018-1918-1; Figure 3b, metal-enriched clay soil, filled circles | supports | In a separate 21-day assay, untreated filter paper lost approximately 80% of its initial dry mass beneath control clay soil and 38% beneath clay soil with 250 mg added cobalt per kilogram (Figure 3b, filled circles). Five dishes represented each treatment. |

## Limits And Additional Notes

- The authors did not enumerate independent field sites or cores. The laboratory treatment introduced the cobalt contamination after soil collection.
- Table 4 expresses enzyme inhibition relative to the water-treated soil and identifies the values as means of replicate determinations on a dry-soil basis. The authors do not give an assay-specific replicate count. Table 4’s least significant differences apply to comparisons among metal treatments.
- Figure 3b reports the fraction of initial dry filter-paper mass lost after 21 days. The assay did not partition physical and microbial losses or the contribution of either enzyme. A different arm treated the paper and left the soil untreated. The three pots per arm described elsewhere supported a separate population survey.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T121652Z-el-minia-contaminated-clay-soil-enzyme-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Cobalt addition, cellulose-degrading enzyme activity and paper mass loss in
  Nile Valley clay soil
started_at: '2026-12-17T12:15:21.873248Z'
finished_at: '2026-12-17T12:16:52.935341Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Methods, Tables 1 and 4 and Figure 3b. A second
    reader independently checked texture, provenance, the treated material, both enzymes,
    the plotted endpoints and replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding cobalt to field-collected Nile Valley clay reduced measured cellulase
  and β-glucosidase activity. Untreated filter paper beneath similarly treated soil
  lost a smaller fraction of its mass in a separate 21-day assay.
source:
  git_revision: 2b02c7a0e848e8d2a8abe9f5c3bd595ad70f08be
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_clay_soil.yaml
    sha256: 2ad7d6adea116073b4d1a292529b6c01098778626c11ed9035ffaa297251dbca
    role: target
  - path: reviews/structured/20261216T141110Z-beneku-contaminated-clay-physics/review.yaml
    sha256: 246b31a2d1a19de58cb0702763d2f1509b450c65e2594fdc51d73ae2950b6073
    role: context
targets:
- target_id: habitatmech:GOLD.7f389946d7
  label: contaminated clay soil
  path: data/habitats/terrestrial/contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Cellulose-degrading enzyme activities and loss of dry filter-paper
    mass following a controlled cobalt addition to field-collected Egyptian clay soil.
  selection: GOLD counts nine organisms for a path describing contaminated clay soil.
    This experiment is an independent example of clay soil deliberately contaminated
    with cobalt after collection.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f389946d7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_clay_soil.yaml
  locator: Native identity and source attestation
  summary: GOLD counts nine organisms for a path describing contaminated clay soil.
    This experiment is an independent example of clay soil deliberately contaminated
    with cobalt after collection.
  snapshot_sha256: 2ad7d6adea116073b4d1a292529b6c01098778626c11ed9035ffaa297251dbca
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s13762-018-1918-1
  locator: Methods and Table 1, field provenance and texture
  summary: Haddad and colleagues collected Nile Valley soil from the upper 15 cm of
    fields before cultivation in El-Minia, Egypt. The soil contained 55.54% clay,
    25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated
    clay soil.
  snapshot_sha256: c5804c23c1d6d5b0475f44f04221dac38af24759389d93c1716179c6cec261fe
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s13762-018-1918-1
  locator: Methods, enzyme and paper assays, and Table 1, starting cobalt
  summary: The experiment compared clay soil with 250 mg added cobalt per kilogram
    against clay soil treated with distilled water. The starting soil contained 6.55
    mg total cobalt per kilogram. A parallel decomposition assay placed untreated
    filter paper beneath each soil treatment.
  snapshot_sha256: c5804c23c1d6d5b0475f44f04221dac38af24759389d93c1716179c6cec261fe
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s13762-018-1918-1
  locator: Table 4, cobalt, clay soil, cellulase inhibition
  summary: At this cobalt addition, assayed cellulase activity was 21.9% lower than
    in the water-treated clay soil. Table 4 reports a least significant difference
    among metals of 2.3 percentage points at P < 0.05 for this enzyme.
  snapshot_sha256: c5804c23c1d6d5b0475f44f04221dac38af24759389d93c1716179c6cec261fe
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s13762-018-1918-1
  locator: Table 4, cobalt, clay soil, beta-glucosidase inhibition
  summary: Assayed β-glucosidase activity was 13.2% lower in cobalt-treated clay soil
    than in the water-treated clay soil. The least significant difference among metals
    for this enzyme was 1.3 percentage points at P < 0.05.
  snapshot_sha256: c5804c23c1d6d5b0475f44f04221dac38af24759389d93c1716179c6cec261fe
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s13762-018-1918-1
  locator: Figure 3b, metal-enriched clay soil, filled circles
  summary: In a separate 21-day assay, untreated filter paper lost approximately 80%
    of its initial dry mass beneath control clay soil and 38% beneath clay soil with
    250 mg added cobalt per kilogram (Figure 3b, filled circles). Five dishes represented
    each treatment.
  snapshot_sha256: c5804c23c1d6d5b0475f44f04221dac38af24759389d93c1716179c6cec261fe
  accessed_at: '2026-12-17T12:16:52.935341Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/el-minia-contaminated-clay-soil-enzyme-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/el-minia-contaminated-clay-soil-enzyme-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/el-minia-contaminated-clay-soil-enzyme-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil enzyme activity and cellulose substrate mass loss in cobalt-contaminated
    clay
  outcome: supported
  summary: Haddad and colleagues collected Nile Valley soil from the upper 15 cm of
    fields before cultivation in El-Minia, Egypt. The soil contained 55.54% clay,
    25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated
    clay soil. The experiment compared clay soil with 250 mg added cobalt per kilogram
    against clay soil treated with distilled water. The starting soil contained 6.55
    mg total cobalt per kilogram. A parallel decomposition assay placed untreated
    filter paper beneath each soil treatment. At this cobalt addition, assayed cellulase
    activity was 21.9% lower than in the water-treated clay soil. Table 4 reports
    a least significant difference among metals of 2.3 percentage points at P < 0.05
    for this enzyme. Assayed β-glucosidase activity was 13.2% lower in cobalt-treated
    clay soil than in the water-treated clay soil. The least significant difference
    among metals for this enzyme was 1.3 percentage points at P < 0.05. In a separate
    21-day assay, untreated filter paper lost approximately 80% of its initial dry
    mass beneath control clay soil and 38% beneath clay soil with 250 mg added cobalt
    per kilogram (Figure 3b, filled circles). Five dishes represented each treatment.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: el-minia-contaminated-clay-soil-enzyme-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Adding cobalt to Nile Valley clay reduced two soil enzyme activities and
    loss of cellulose substrate mass
  description: Haddad and colleagues collected Nile Valley soil from the upper 15
    cm of fields before cultivation in El-Minia, Egypt. The soil contained 55.54%
    clay, 25.14% silt and 19.32% sand. They used this material to prepare the laboratory-contaminated
    clay soil. The experiment compared clay soil with 250 mg added cobalt per kilogram
    against clay soil treated with distilled water. The starting soil contained 6.55
    mg total cobalt per kilogram. A parallel decomposition assay placed untreated
    filter paper beneath each soil treatment. At this cobalt addition, assayed cellulase
    activity was 21.9% lower than in the water-treated clay soil. Table 4 reports
    a least significant difference among metals of 2.3 percentage points at P < 0.05
    for this enzyme. Assayed β-glucosidase activity was 13.2% lower in cobalt-treated
    clay soil than in the water-treated clay soil. The least significant difference
    among metals for this enzyme was 1.3 percentage points at P < 0.05. In a separate
    21-day assay, untreated filter paper lost approximately 80% of its initial dry
    mass beneath control clay soil and 38% beneath clay soil with 250 mg added cobalt
    per kilogram (Figure 3b, filled circles). Five dishes represented each treatment.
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
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the cobalt-contaminated Nile Valley clay experiment and distinguish
    laboratory enzyme activities from the separate dry-mass response.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the clay particle-size fractions, field source and the arm that contaminates
    the soil.
  - Read the inhibition percentages and comparator in Table 4 and the clay-soil markers
    in Figure 3b.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- The authors did not enumerate independent field sites or cores. The laboratory treatment
  introduced the cobalt contamination after soil collection.
- Table 4 expresses enzyme inhibition relative to the water-treated soil and identifies
  the values as means of replicate determinations on a dry-soil basis. The authors
  do not give an assay-specific replicate count. Table 4’s least significant differences
  apply to comparisons among metal treatments.
- Figure 3b reports the fraction of initial dry filter-paper mass lost after 21 days.
  The assay did not partition physical and microbial losses or the contribution of
  either enzyme. A different arm treated the paper and left the soil untreated. The
  three pots per arm described elsewhere supported a separate population survey.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T141110Z-beneku-contaminated-clay-physics
  relationship: follows_up
```
