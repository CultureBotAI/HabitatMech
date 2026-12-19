# Bacterial and fungal diversity during maturation of five commercial composts

- Review: 20261219T041444Z-flanders-commercial-compost-maturation-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:12:52.908867Z
- Finished UTC: 2026-12-19T04:14:44.444431Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four of five batches had higher bacterial Shannon diversity after maturation. Fungal diversity increased numerically in all five. The authors detected no significant within-batch maturation effect for either marker.

## Scope And Provenance

Bacterial and fungal marker profiles at arrival and after maturation of five batches of commercial plant-waste compost from Flanders.

Selection: The GOLD definition describes compost made commercially from mixed organic feedstocks. Five Flemish facilities supplied plant-waste composts. Each site and starting batch is an independent example of the material class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79036f7179709c42a8ca89622d3d76376c7e2c38.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f9bc260cd7 | data/habitats/engineered/commercial_compost.yaml | generated | commercial compost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial and fungal diversity during maturation of five commercial composts

evidence: supported. Targets: habitatmech:GOLD.f9bc260cd7.

Pot and colleagues studied five batches from five commercial facilities in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit and garden-waste compost, and one supplied a mixture of those compost types. The researchers sampled each batch on arrival at the test facility and again after maturation. They took three DNA subsamples per compost sample. Starting material and matured material came from the same batch. The mean bacterial Shannon index rose in batches 1–4 and fell in batch 5. In batch 5 it was approximately 5.1 initially and 4.6 after maturation. None of the within-batch diversity contrasts reached significance. All five fungal Shannon means were higher after maturation. Batch 4 changed from approximately 1.8 to 4.8. The authors detected no significant within-batch differences. Among the five mature batches, fungal community composition differed by batch (Bray–Curtis PERMANOVA P &lt; 0.001). The first two ordination axes explained 24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate facility from feedstock.

## Findings

### F1: The commercial_compost record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: flanders-commercial-compost-maturation-assays.

Pot and colleagues studied five batches from five commercial facilities in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit and garden-waste compost, and one supplied a mixture of those compost types. The researchers sampled each batch on arrival at the test facility and again after maturation. They took three DNA subsamples per compost sample. Starting material and matured material came from the same batch. The mean bacterial Shannon index rose in batches 1–4 and fell in batch 5. In batch 5 it was approximately 5.1 initially and 4.6 after maturation. None of the within-batch diversity contrasts reached significance. All five fungal Shannon means were higher after maturation. Batch 4 changed from approximately 1.8 to 4.8. The authors detected no significant within-batch differences. Among the five mature batches, fungal community composition differed by batch (Bray–Curtis PERMANOVA P &lt; 0.001). The first two ordination axes explained 24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate facility from feedstock.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Pot et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/commercial_compost.yaml; Native identity and source attestation | supports | The GOLD definition describes compost made commercially from mixed organic feedstocks. Five Flemish facilities supplied plant-waste composts. Each site and starting batch is an independent example of the material class. |
| E2 | https://doi.org/10.3389/fmicb.2021.643679; Materials and Methods, Dataset and Treatments. | supports | Pot and colleagues studied five batches from five commercial facilities in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit and garden-waste compost, and one supplied a mixture of those compost types. |
| E3 | https://doi.org/10.3389/fmicb.2021.643679; Materials and Methods, Dataset and Treatments and DNA extraction. | supports | The researchers sampled each batch on arrival at the test facility and again after maturation. They took three DNA subsamples per compost sample. Starting material and matured material came from the same batch. |
| E4 | https://doi.org/10.3389/fmicb.2021.643679; Effect of Compost Maturation and Figure 4, top panels. | supports | The mean bacterial Shannon index rose in batches 1–4 and fell in batch 5. In batch 5 it was approximately 5.1 initially and 4.6 after maturation. None of the within-batch diversity contrasts reached significance. |
| E5 | https://doi.org/10.3389/fmicb.2021.643679; Effect of Compost Maturation and Figure 4, bottom panels. | supports | All five fungal Shannon means were higher after maturation. Batch 4 changed from approximately 1.8 to 4.8. The authors detected no significant within-batch differences. |
| E6 | https://doi.org/10.3389/fmicb.2021.643679; Microbiological Characteristics of Mature Composts and the fungal community ordination. | supports | Among the five mature batches, fungal community composition differed by batch (Bray–Curtis PERMANOVA P &lt; 0.001). The first two ordination axes explained 24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate facility from feedstock. |

## Limits And Additional Notes

- One batch came from each facility. Differences between mature composts can include both feedstock and facility effects.
- The three sequencing subsamples per compost characterize within-material variability. They do not replicate the maturation treatment independently.
- The figures describe marker diversity. Neither a higher plotted mean nor a difference between batches establishes higher cell abundance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041444Z-flanders-commercial-compost-maturation-assays
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial and fungal diversity during maturation of five commercial composts
started_at: '2026-12-19T04:12:52.908867Z'
finished_at: '2026-12-19T04:14:44.444431Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Read the five facility
    and feedstock descriptions, Figure 4 axes and markers, replicate definition and
    mature-compost statistical results. The study’s separate follow-up compost treatments
    are outside the selected comparison. The compost was produced at commercial facilities
    and matured after transport to a test facility. The evidence design is recorded
    as OTHER for this managed bulk-material trial.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four of five batches had higher bacterial Shannon diversity after maturation.
  Fungal diversity increased numerically in all five. The authors detected no significant
  within-batch maturation effect for either marker.
source:
  git_revision: 79036f7179709c42a8ca89622d3d76376c7e2c38
  state: git_commit
  inputs:
  - path: data/habitats/engineered/commercial_compost.yaml
    sha256: ad2689334684e48dcccf9ae3fa4b9a9c9a0c48dbdf05b6240855d764fc6c3cf6
    role: target
  - path: reviews/structured/20261216T205326Z-west-marin-commercial-manure-compost/review.yaml
    sha256: d82c2084681fe7982ffc4261c36ce465c7526713c5d578fd24fd540d42836ef8
    role: context
targets:
- target_id: habitatmech:GOLD.f9bc260cd7
  label: commercial compost
  path: data/habitats/engineered/commercial_compost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
scope:
  description: Bacterial and fungal marker profiles at arrival and after maturation
    of five batches of commercial plant-waste compost from Flanders.
  selection: The GOLD definition describes compost made commercially from mixed organic
    feedstocks. Five Flemish facilities supplied plant-waste composts. Each site and
    starting batch is an independent example of the material class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f9bc260cd7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/commercial_compost.yaml
  locator: Native identity and source attestation
  summary: The GOLD definition describes compost made commercially from mixed organic
    feedstocks. Five Flemish facilities supplied plant-waste composts. Each site and
    starting batch is an independent example of the material class.
  snapshot_sha256: ad2689334684e48dcccf9ae3fa4b9a9c9a0c48dbdf05b6240855d764fc6c3cf6
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.643679
  locator: Materials and Methods, Dataset and Treatments.
  summary: Pot and colleagues studied five batches from five commercial facilities
    in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit
    and garden-waste compost, and one supplied a mixture of those compost types.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.643679
  locator: Materials and Methods, Dataset and Treatments and DNA extraction.
  summary: The researchers sampled each batch on arrival at the test facility and
    again after maturation. They took three DNA subsamples per compost sample. Starting
    material and matured material came from the same batch.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.643679
  locator: Effect of Compost Maturation and Figure 4, top panels.
  summary: The mean bacterial Shannon index rose in batches 1–4 and fell in batch
    5. In batch 5 it was approximately 5.1 initially and 4.6 after maturation. None
    of the within-batch diversity contrasts reached significance.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.643679
  locator: Effect of Compost Maturation and Figure 4, bottom panels.
  summary: All five fungal Shannon means were higher after maturation. Batch 4 changed
    from approximately 1.8 to 4.8. The authors detected no significant within-batch
    differences.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.643679
  locator: Microbiological Characteristics of Mature Composts and the fungal community
    ordination.
  summary: Among the five mature batches, fungal community composition differed by
    batch (Bray–Curtis PERMANOVA P < 0.001). The first two ordination axes explained
    24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate
    facility from feedstock.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T04:14:44.444431Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/commercial_compost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/flanders-commercial-compost-maturation-assays/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/flanders-commercial-compost-maturation-assays/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/flanders-commercial-compost-maturation-assays/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial and fungal diversity during maturation of five commercial composts
  outcome: supported
  summary: Pot and colleagues studied five batches from five commercial facilities
    in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit
    and garden-waste compost, and one supplied a mixture of those compost types. The
    researchers sampled each batch on arrival at the test facility and again after
    maturation. They took three DNA subsamples per compost sample. Starting material
    and matured material came from the same batch. The mean bacterial Shannon index
    rose in batches 1–4 and fell in batch 5. In batch 5 it was approximately 5.1 initially
    and 4.6 after maturation. None of the within-batch diversity contrasts reached
    significance. All five fungal Shannon means were higher after maturation. Batch
    4 changed from approximately 1.8 to 4.8. The authors detected no significant within-batch
    differences. Among the five mature batches, fungal community composition differed
    by batch (Bray–Curtis PERMANOVA P < 0.001). The first two ordination axes explained
    24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate
    facility from feedstock.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: flanders-commercial-compost-maturation-assays
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The commercial_compost record lacks a microbial measurement from this field
    comparison
  description: Pot and colleagues studied five batches from five commercial facilities
    in Flanders. Three supplied green-waste compost, one supplied vegetable, fruit
    and garden-waste compost, and one supplied a mixture of those compost types. The
    researchers sampled each batch on arrival at the test facility and again after
    maturation. They took three DNA subsamples per compost sample. Starting material
    and matured material came from the same batch. The mean bacterial Shannon index
    rose in batches 1–4 and fell in batch 5. In batch 5 it was approximately 5.1 initially
    and 4.6 after maturation. None of the within-batch diversity contrasts reached
    significance. All five fungal Shannon means were higher after maturation. Batch
    4 changed from approximately 1.8 to 4.8. The authors detected no significant within-batch
    differences. Among the five mature batches, fungal community composition differed
    by batch (Bray–Curtis PERMANOVA P < 0.001). The first two ordination axes explained
    24.2% and 15.4% of variation. The comparison uses subsamples and cannot separate
    facility from feedstock.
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
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Pot et al. and preserve its
    sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
limitations:
- One batch came from each facility. Differences between mature composts can include
  both feedstock and facility effects.
- The three sequencing subsamples per compost characterize within-material variability.
  They do not replicate the maturation treatment independently.
- The figures describe marker diversity. Neither a higher plotted mean nor a difference
  between batches establishes higher cell abundance.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T205326Z-west-marin-commercial-manure-compost
  relationship: The previous West Marin study measured windrow carbon, nitrogen and
    pore space. This independent survey measured bacterial and fungal communities
    in commercial compost.
```
