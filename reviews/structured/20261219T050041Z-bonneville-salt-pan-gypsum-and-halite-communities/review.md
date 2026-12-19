# Microbial communities across mineral layers in the Bonneville salt pan

- Review: 20261219T050041Z-bonneville-salt-pan-gypsum-and-halite-communities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:59:14.844165Z
- Finished UTC: 2026-12-19T05:00:41.681330Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Many marker sequence variants differed in abundance between surface halite and upper gypsum. Simpson diversity showed no consistent spatial or depth trend. The study reports associations with field layers.

## Scope And Provenance

Evaporite layers in the upper 30 cm of the perennial Bonneville salt pan, sampled from eight pits in September 2016.

Selection: The field site is a perennial salt pan. Its shallow evaporite layers are the material sampled within that landform. These are field community measurements in a study area also used for a later incubation experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b8bdfce50f54af13cb38dfaee5c4c3ba8af813f9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000279 | data/habitats/terrestrial/saline_pan.yaml | generated | saline pan |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000279 | The native validation passed. |
| overlay | passed | True | ENVO:00000279 | The native validation passed. |
| strict | passed | True | ENVO:00000279 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial communities across mineral layers in the Bonneville salt pan

evidence: supported. Targets: ENVO:00000279.

The investigators collected sediment from eight pits at the Bonneville Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the perennial pan by color and texture. Community marker profiles from field sediment were compared across adjacent mineral groups. The authors weighted sequence proportions using an estimate based on extracted DNA. Each comparison had at least two samples per group. In the dataset the authors call bacterial, 524 sequence variants were enriched in surface halite and 676 in upper gypsum at a false discovery rate below 0.05. This assay also recovered archaeal sequences. These are variant counts. The archaeal dataset had 34 variants enriched in upper gypsum and 182 in lower halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay detected no significantly enriched variants in either group. The investigators found no consistent association of Simpson diversity with location or depth. Individual marker variants could differ among layers even when this whole-community diversity measure showed no consistent trend.

## Findings

### F1: The saline_pan record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: bonneville-salt-pan-gypsum-and-halite-communities.

The investigators collected sediment from eight pits at the Bonneville Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the perennial pan by color and texture. Community marker profiles from field sediment were compared across adjacent mineral groups. The authors weighted sequence proportions using an estimate based on extracted DNA. Each comparison had at least two samples per group. In the dataset the authors call bacterial, 524 sequence variants were enriched in surface halite and 676 in upper gypsum at a false discovery rate below 0.05. This assay also recovered archaeal sequences. These are variant counts. The archaeal dataset had 34 variants enriched in upper gypsum and 182 in lower halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay detected no significantly enriched variants in either group. The investigators found no consistent association of Simpson diversity with location or depth. Individual marker variants could differ among layers even when this whole-community diversity measure showed no consistent trend.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from McGonigle et al. (2019) and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saline_pan.yaml; Native identity and source attestation | supports | The field site is a perennial salt pan. Its shallow evaporite layers are the material sampled within that landform. These are field community measurements in a study area also used for a later incubation experiment. |
| E2 | https://doi.org/10.1128/mSphere.00378-19; Introduction, Methods, sampling, and Figure 1. | supports | The investigators collected sediment from eight pits at the Bonneville Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the perennial pan by color and texture. |
| E3 | https://doi.org/10.1128/mSphere.00378-19; Figure 1, Results on sediment layer classifications, and Methods on bioinformatics. | supports | Community marker profiles from field sediment were compared across adjacent mineral groups. The authors weighted sequence proportions using an estimate based on extracted DNA. Each comparison had at least two samples per group. |
| E4 | https://doi.org/10.1128/mSphere.00378-19; Differential abundance results and Figure 2, groups 1 and 2. | supports | In the dataset the authors call bacterial, 524 sequence variants were enriched in surface halite and 676 in upper gypsum at a false discovery rate below 0.05. This assay also recovered archaeal sequences. These are variant counts. |
| E5 | https://doi.org/10.1128/mSphere.00378-19; Differential abundance results, archaeal dataset, groups 2–4. | supports | The archaeal dataset had 34 variants enriched in upper gypsum and 182 in lower halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay detected no significantly enriched variants in either group. |
| E6 | https://doi.org/10.1128/mSphere.00378-19; Results on whole-community composition, Table S2. | supports | The investigators found no consistent association of Simpson diversity with location or depth. Individual marker variants could differ among layers even when this whole-community diversity measure showed no consistent trend. |

## Limits And Additional Notes

- The abundance comparisons use sequence proportions weighted by a biomass estimate from extracted DNA. The estimate may include preserved extracellular DNA.
- The datasets use different marker assays, and the one described as bacterial also recovered archaeal sequences. Counts of enriched variants describe assay results.
- Mineral composition and depth can covary. The spatial comparison does not isolate mineral composition as a cause or assign metabolic flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050041Z-bonneville-salt-pan-gypsum-and-halite-communities
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial communities across mineral layers in the Bonneville salt pan
started_at: '2026-12-19T04:59:14.844165Z'
finished_at: '2026-12-19T05:00:41.681330Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Checked the field
    sampling, mineral groups, biomass weighting, adjacent-layer contrasts, multiple-testing
    criterion and the original Simpson result.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Many marker sequence variants differed in abundance between surface halite
  and upper gypsum. Simpson diversity showed no consistent spatial or depth trend.
  The study reports associations with field layers.
source:
  git_revision: b8bdfce50f54af13cb38dfaee5c4c3ba8af813f9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/saline_pan.yaml
    sha256: e41c3f1ad8ec3962a11a56973e732aa480ca214f081472471f25cf5d9bce8f2d
    role: target
  - path: reviews/structured/20261218T165713Z-sua-pan-soil-aggregate-dispersion-and-wind-threshold/review.yaml
    sha256: 8cbbf45ff21173148c12155f8d4f38bddb8494e45a1c2704fc35e088f6b6a72a
    role: context
targets:
- target_id: ENVO:00000279
  label: saline pan
  path: data/habitats/terrestrial/saline_pan.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
scope:
  description: Evaporite layers in the upper 30 cm of the perennial Bonneville salt
    pan, sampled from eight pits in September 2016.
  selection: The field site is a perennial salt pan. Its shallow evaporite layers
    are the material sampled within that landform. These are field community measurements
    in a study area also used for a later incubation experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000279
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saline_pan.yaml
  locator: Native identity and source attestation
  summary: The field site is a perennial salt pan. Its shallow evaporite layers are
    the material sampled within that landform. These are field community measurements
    in a study area also used for a later incubation experiment.
  snapshot_sha256: e41c3f1ad8ec3962a11a56973e732aa480ca214f081472471f25cf5d9bce8f2d
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00378-19
  locator: Introduction, Methods, sampling, and Figure 1.
  summary: The investigators collected sediment from eight pits at the Bonneville
    Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the
    perennial pan by color and texture.
  snapshot_sha256: 004cb912adca7464efd38fc9fd3adc92c882e27da0db78ab77eb901877a229e7
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00378-19
  locator: Figure 1, Results on sediment layer classifications, and Methods on bioinformatics.
  summary: Community marker profiles from field sediment were compared across adjacent
    mineral groups. The authors weighted sequence proportions using an estimate based
    on extracted DNA. Each comparison had at least two samples per group.
  snapshot_sha256: 004cb912adca7464efd38fc9fd3adc92c882e27da0db78ab77eb901877a229e7
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00378-19
  locator: Differential abundance results and Figure 2, groups 1 and 2.
  summary: In the dataset the authors call bacterial, 524 sequence variants were enriched
    in surface halite and 676 in upper gypsum at a false discovery rate below 0.05.
    This assay also recovered archaeal sequences. These are variant counts.
  snapshot_sha256: 004cb912adca7464efd38fc9fd3adc92c882e27da0db78ab77eb901877a229e7
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00378-19
  locator: Differential abundance results, archaeal dataset, groups 2–4.
  summary: The archaeal dataset had 34 variants enriched in upper gypsum and 182 in
    lower halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay
    detected no significantly enriched variants in either group.
  snapshot_sha256: 004cb912adca7464efd38fc9fd3adc92c882e27da0db78ab77eb901877a229e7
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00378-19
  locator: Results on whole-community composition, Table S2.
  summary: The investigators found no consistent association of Simpson diversity
    with location or depth. Individual marker variants could differ among layers even
    when this whole-community diversity measure showed no consistent trend.
  snapshot_sha256: 004cb912adca7464efd38fc9fd3adc92c882e27da0db78ab77eb901877a229e7
  accessed_at: '2026-12-19T05:00:41.681330Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saline_pan.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/bonneville-salt-pan-gypsum-and-halite-communities/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/bonneville-salt-pan-gypsum-and-halite-communities/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/bonneville-salt-pan-gypsum-and-halite-communities/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial communities across mineral layers in the Bonneville salt pan
  outcome: supported
  summary: The investigators collected sediment from eight pits at the Bonneville
    Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the
    perennial pan by color and texture. Community marker profiles from field sediment
    were compared across adjacent mineral groups. The authors weighted sequence proportions
    using an estimate based on extracted DNA. Each comparison had at least two samples
    per group. In the dataset the authors call bacterial, 524 sequence variants were
    enriched in surface halite and 676 in upper gypsum at a false discovery rate below
    0.05. This assay also recovered archaeal sequences. These are variant counts.
    The archaeal dataset had 34 variants enriched in upper gypsum and 182 in lower
    halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay detected
    no significantly enriched variants in either group. The investigators found no
    consistent association of Simpson diversity with location or depth. Individual
    marker variants could differ among layers even when this whole-community diversity
    measure showed no consistent trend.
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: bonneville-salt-pan-gypsum-and-halite-communities
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The saline_pan record lacks a microbial measurement from this field comparison
  description: The investigators collected sediment from eight pits at the Bonneville
    Salt Flats in September 2016, distinguishing layers in the upper 30 cm of the
    perennial pan by color and texture. Community marker profiles from field sediment
    were compared across adjacent mineral groups. The authors weighted sequence proportions
    using an estimate based on extracted DNA. Each comparison had at least two samples
    per group. In the dataset the authors call bacterial, 524 sequence variants were
    enriched in surface halite and 676 in upper gypsum at a false discovery rate below
    0.05. This assay also recovered archaeal sequences. These are variant counts.
    The archaeal dataset had 34 variants enriched in upper gypsum and 182 in lower
    halite in the comparison of groups 2 and 3. For groups 3 and 4 this assay detected
    no significantly enriched variants in either group. The investigators found no
    consistent association of Simpson diversity with location or depth. Individual
    marker variants could differ among layers even when this whole-community diversity
    measure showed no consistent trend.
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
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from McGonigle et al. (2019) and
    preserve its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
limitations:
- The abundance comparisons use sequence proportions weighted by a biomass estimate
  from extracted DNA. The estimate may include preserved extracellular DNA.
- The datasets use different marker assays, and the one described as bacterial also
  recovered archaeal sequences. Counts of enriched variants describe assay results.
- Mineral composition and depth can covary. The spatial comparison does not isolate
  mineral composition as a cause or assign metabolic flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T165713Z-sua-pan-soil-aggregate-dispersion-and-wind-threshold
  relationship: The prior graphs describe sediment carbon-tracer incubations and pan
    surface processes. The field survey represents mineral-layer community measurements
    from the same landform.
```
