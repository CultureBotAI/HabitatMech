# Hydrocarbon loss and cation exchange capacity in soil receiving Ibadan cutting fluids

- Review: 20261217T211405Z-ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:11:51.447136Z
- Finished UTC: 2026-12-17T21:14:05.227206Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The investigators added fresh or spent cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius. The trial included three replicates per treatment and compared measurements at the start and after two months. The paper labels the tested fluid concentrations 10%, 20% and 30%. For both fresh and spent fluid, the fraction of extractable total petroleum hydrocarbons lost from the treated soil after two months was highest at the 10% fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction across the three concentrations. These figures do not provide a separate no-fungus series. In the 10% treatment the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100 g.

## Scope And Provenance

Field-collected workshop cutting fluids and a laboratory study of their interaction with nursery soil.

Selection: The study explicitly identifies workshop metal-cutting fluids and their water-miscible formulation. The existing record denotes fluids used to lubricate and cool metalworking.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.245b61d15e | data/habitats/engineered/metalworking_fluids.yaml | generated | metalworking fluid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.245b61d15e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.245b61d15e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.245b61d15e | The native validation passed. |

## Scientific And Domain Assessments

### Metalworking fluid concentration and measured soil responses

evidence: supported. Targets: habitatmech:GOLD.245b61d15e.

Adenipekun and colleagues obtained fresh and spent water-miscible cutting fluids from Physics and Mechanical Engineering workshops at the University of Ibadan. These are measured examples of machining fluids. The frozen GOLD entry supplies no specimen-level formulation. The investigators added fresh or spent cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius. The trial included three replicates per treatment and compared measurements at the start and after two months. The paper labels the tested fluid concentrations 10%, 20% and 30%. For both fresh and spent fluid, the fraction of extractable total petroleum hydrocarbons lost from the treated soil after two months was highest at the 10% fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction across the three concentrations. These figures do not provide a separate no-fungus series. In the 10% treatment the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100 g. At the 20% and 30% treatments, mean cation exchange capacity changed from 8.12 to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid the pairs were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same significance letter to each of these before-and-after pairs.

## Findings

### F1: The Ibadan soil experiment supplies a bounded comparison for metalworking fluids

minor / open / confirmed; issue key: ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements.

Adenipekun and colleagues obtained fresh and spent water-miscible cutting fluids from Physics and Mechanical Engineering workshops at the University of Ibadan. These are measured examples of machining fluids. The frozen GOLD entry supplies no specimen-level formulation. The investigators added fresh or spent cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius. The trial included three replicates per treatment and compared measurements at the start and after two months. The paper labels the tested fluid concentrations 10%, 20% and 30%. For both fresh and spent fluid, the fraction of extractable total petroleum hydrocarbons lost from the treated soil after two months was highest at the 10% fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction across the three concentrations. These figures do not provide a separate no-fungus series. In the 10% treatment the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100 g. At the 20% and 30% treatments, mean cation exchange capacity changed from 8.12 to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid the pairs were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same significance letter to each of these before-and-after pairs.

## Recommended Actions And Acceptance Checks

### ACT1

Add the soil hydrocarbon and cation exchange measurements for the independently studied cutting fluids.

- Use the tested fluid concentration and preserve the baseline and control comparisons.
- Describe loss of extractable hydrocarbons and keep the fungus-specific effect unresolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/metalworking_fluids.yaml; Native identity and source attestation | supports | The study explicitly identifies workshop metal-cutting fluids and their water-miscible formulation. The existing record denotes fluids used to lubricate and cool metalworking. |
| E2 | https://doi.org/10.5897/ajb2013.12988; Page 6092, sample and fungus collection, workshop material | supports | Adenipekun and colleagues obtained fresh and spent water-miscible cutting fluids from Physics and Mechanical Engineering workshops at the University of Ibadan. These are measured examples of machining fluids. The frozen GOLD entry supplies no specimen-level formulation. |
| E3 | https://doi.org/10.5897/ajb2013.12988; Pages 6092–6093, soil collection and experimental design | supports | The investigators added fresh or spent cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius. The trial included three replicates per treatment and compared measurements at the start and after two months. The paper labels the tested fluid concentrations 10%, 20% and 30%. |
| E4 | https://doi.org/10.5897/ajb2013.12988; Page 6095, Figures 1 and 2 and their results on page 6094 | supports | For both fresh and spent fluid, the fraction of extractable total petroleum hydrocarbons lost from the treated soil after two months was highest at the 10% fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction across the three concentrations. These figures do not provide a separate no-fungus series. |
| E5 | https://doi.org/10.5897/ajb2013.12988; Table 5, control and 10% rows | supports | In the 10% treatment the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100 g. |
| E6 | https://doi.org/10.5897/ajb2013.12988; Table 5, 20% and 30% rows and significance letters | supports | At the 20% and 30% treatments, mean cation exchange capacity changed from 8.12 to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid the pairs were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same significance letter to each of these before-and-after pairs. |
| E7 | https://academicjournals.org/ebook/journal1393852811_AJB%2016%20October%2C%202013%20Issue.pdf#page=60; African Journal of Biotechnology 12(42), pp. 6091–6097, Figures 1–2 and Table 5 | supports | The local source file is a curator transcription of the reported workshop material, soil, replicate counts, directional hydrocarbon comparisons and numerical ion-exchange measurements. |

## Limits And Additional Notes

- A single nursery soil was tested in laboratory vessels. The nominal percentages describe the fluid preparations in the experiment and are not a soil mass fraction or a field exposure rate.
- The reported loss concerns extractable hydrocarbons. The study does not give a carbon balance or establish the fraction mineralized, and Figures 1 and 2 do not quantify a fungus-specific benefit over uninoculated soil.
- The time-course values apply to soil treated with rice straw and the fungus. Zero-fluid controls also changed in cation exchange capacity. The source does not establish which component caused the difference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T211405Z-ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Hydrocarbon loss and cation exchange capacity in soil receiving Ibadan cutting
  fluids
started_at: '2026-12-17T21:11:51.447136Z'
finished_at: '2026-12-17T21:14:05.227206Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the collection and treatment design, the percentage-loss
    plots and all four Table 5 rows, checked the two source nodes in the frozen GOLD
    edges, and distinguished the workshop example from archived source membership.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The investigators added fresh or spent cutting fluid to nursery topsoil collected
  at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius. The trial
  included three replicates per treatment and compared measurements at the start and
  after two months. The paper labels the tested fluid concentrations 10%, 20% and
  30%. For both fresh and spent fluid, the fraction of extractable total petroleum
  hydrocarbons lost from the treated soil after two months was highest at the 10%
  fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction
  across the three concentrations. These figures do not provide a separate no-fungus
  series. In the 10% treatment the mean soil cation exchange capacity increased from
  7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh
  fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11
  and from 3.96 to 6.21 meq/100 g.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/metalworking_fluids.yaml
    sha256: aaf4a2f1961cec8009d65225093550965f61d6caf51cfa28a25604b3a63c0420
    role: target
  - path: reviews/structured/20261009T104639Z-metalworking_fluids/review.yaml
    sha256: 1d0ab7200fee831b8a7e6b8e4e1fe643561b2606882d68353a54e24e93efc9b2
    role: context
targets:
- target_id: habitatmech:GOLD.245b61d15e
  label: metalworking fluid
  path: data/habitats/engineered/metalworking_fluids.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/metalworking_fluids.yaml
    role: Authoritative study graph
scope:
  description: Field-collected workshop cutting fluids and a laboratory study of their
    interaction with nursery soil.
  selection: The study explicitly identifies workshop metal-cutting fluids and their
    water-miscible formulation. The existing record denotes fluids used to lubricate
    and cool metalworking.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.245b61d15e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/metalworking_fluids.yaml
  locator: Native identity and source attestation
  summary: The study explicitly identifies workshop metal-cutting fluids and their
    water-miscible formulation. The existing record denotes fluids used to lubricate
    and cool metalworking.
  snapshot_sha256: aaf4a2f1961cec8009d65225093550965f61d6caf51cfa28a25604b3a63c0420
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5897/ajb2013.12988
  locator: Page 6092, sample and fungus collection, workshop material
  summary: Adenipekun and colleagues obtained fresh and spent water-miscible cutting
    fluids from Physics and Mechanical Engineering workshops at the University of
    Ibadan. These are measured examples of machining fluids. The frozen GOLD entry
    supplies no specimen-level formulation.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5897/ajb2013.12988
  locator: Pages 6092–6093, soil collection and experimental design
  summary: The investigators added fresh or spent cutting fluid to nursery topsoil
    collected at 1–10 cm in Ibadan and examined soil treated with Pleurotus pulmonarius.
    The trial included three replicates per treatment and compared measurements at
    the start and after two months. The paper labels the tested fluid concentrations
    10%, 20% and 30%.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5897/ajb2013.12988
  locator: Page 6095, Figures 1 and 2 and their results on page 6094
  summary: For both fresh and spent fluid, the fraction of extractable total petroleum
    hydrocarbons lost from the treated soil after two months was highest at the 10%
    fluid concentration and lowest at 30%. Figures 1 and 2 show a decreasing fraction
    across the three concentrations. These figures do not provide a separate no-fungus
    series.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5897/ajb2013.12988
  locator: Table 5, control and 10% rows
  summary: In the 10% treatment the mean soil cation exchange capacity increased from
    7.30 to 11.0 meq/100 g with spent fluid and from 7.30 to 10.1 meq/100 g with fresh
    fluid. In the corresponding zero-fluid controls the values went from 3.96 to 6.11
    and from 3.96 to 6.21 meq/100 g.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5897/ajb2013.12988
  locator: Table 5, 20% and 30% rows and significance letters
  summary: At the 20% and 30% treatments, mean cation exchange capacity changed from
    8.12 to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid
    the pairs were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same
    significance letter to each of these before-and-after pairs.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://academicjournals.org/ebook/journal1393852811_AJB%2016%20October%2C%202013%20Issue.pdf#page=60
  locator: African Journal of Biotechnology 12(42), pp. 6091–6097, Figures 1–2 and
    Table 5
  summary: The local source file is a curator transcription of the reported workshop
    material, soil, replicate counts, directional hydrocarbon comparisons and numerical
    ion-exchange measurements.
  snapshot_sha256: ebd9926c91a30fb14786702a9456ab1c2e2fc1e24817b25c662df93d2e4e8371
  accessed_at: '2026-12-17T21:14:05.227206Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/metalworking_fluids.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245b61d15e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245b61d15e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245b61d15e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Metalworking fluid concentration and measured soil responses
  outcome: supported
  summary: Adenipekun and colleagues obtained fresh and spent water-miscible cutting
    fluids from Physics and Mechanical Engineering workshops at the University of
    Ibadan. These are measured examples of machining fluids. The frozen GOLD entry
    supplies no specimen-level formulation. The investigators added fresh or spent
    cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil
    treated with Pleurotus pulmonarius. The trial included three replicates per treatment
    and compared measurements at the start and after two months. The paper labels
    the tested fluid concentrations 10%, 20% and 30%. For both fresh and spent fluid,
    the fraction of extractable total petroleum hydrocarbons lost from the treated
    soil after two months was highest at the 10% fluid concentration and lowest at
    30%. Figures 1 and 2 show a decreasing fraction across the three concentrations.
    These figures do not provide a separate no-fungus series. In the 10% treatment
    the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with
    spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding
    zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100
    g. At the 20% and 30% treatments, mean cation exchange capacity changed from 8.12
    to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid the pairs
    were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same significance
    letter to each of these before-and-after pairs.
  target_ids:
  - habitatmech:GOLD.245b61d15e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: ibadan-metalworking-fluid-and-soil-hydrocarbon-measurements
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Ibadan soil experiment supplies a bounded comparison for metalworking
    fluids
  description: Adenipekun and colleagues obtained fresh and spent water-miscible cutting
    fluids from Physics and Mechanical Engineering workshops at the University of
    Ibadan. These are measured examples of machining fluids. The frozen GOLD entry
    supplies no specimen-level formulation. The investigators added fresh or spent
    cutting fluid to nursery topsoil collected at 1–10 cm in Ibadan and examined soil
    treated with Pleurotus pulmonarius. The trial included three replicates per treatment
    and compared measurements at the start and after two months. The paper labels
    the tested fluid concentrations 10%, 20% and 30%. For both fresh and spent fluid,
    the fraction of extractable total petroleum hydrocarbons lost from the treated
    soil after two months was highest at the 10% fluid concentration and lowest at
    30%. Figures 1 and 2 show a decreasing fraction across the three concentrations.
    These figures do not provide a separate no-fungus series. In the 10% treatment
    the mean soil cation exchange capacity increased from 7.30 to 11.0 meq/100 g with
    spent fluid and from 7.30 to 10.1 meq/100 g with fresh fluid. In the corresponding
    zero-fluid controls the values went from 3.96 to 6.11 and from 3.96 to 6.21 meq/100
    g. At the 20% and 30% treatments, mean cation exchange capacity changed from 8.12
    to 7.94 and from 8.62 to 8.35 meq/100 g for spent fluid. For fresh fluid the pairs
    were 8.43 to 8.32 and 8.83 to 8.47 meq/100 g. Table 5 assigns the same significance
    letter to each of these before-and-after pairs.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.245b61d15e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/metalworking_fluids.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the soil hydrocarbon and cation exchange measurements for the independently
    studied cutting fluids.
  finding_ids:
  - F1
  acceptance_checks:
  - Use the tested fluid concentration and preserve the baseline and control comparisons.
  - Describe loss of extractable hydrocarbons and keep the fungus-specific effect
    unresolved.
  target_ids:
  - habitatmech:GOLD.245b61d15e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/metalworking_fluids.yaml
    role: Authoritative study graph
limitations:
- A single nursery soil was tested in laboratory vessels. The nominal percentages
  describe the fluid preparations in the experiment and are not a soil mass fraction
  or a field exposure rate.
- The reported loss concerns extractable hydrocarbons. The study does not give a carbon
  balance or establish the fraction mineralized, and Figures 1 and 2 do not quantify
  a fungus-specific benefit over uninoculated soil.
- The time-course values apply to soil treated with rice straw and the fungus. Zero-fluid
  controls also changed in cation exchange capacity. The source does not establish
  which component caused the difference.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261009T104639Z-metalworking_fluids
  relationship: The earlier review assessed the chemical-product habitat and uncertainty
    about historical formulations. This independent workshop example does not identify
    either GOLD node’s original formulation.
```
