# A day of cattle grazing reduced surface-soil macroporosity and unsaturated hydraulic conductivity in a wet Waikato pasture

- Review: 20261216T210454Z-te-kowhai-pasture-cattle-treading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T21:02:32.614023Z
- Finished UTC: 2026-12-16T21:04:54.812634Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a blocked field experiment at Ruakura No. 5 Dairy, the upper 5 cm of wet pasture soil had a smaller macropore fraction and lower unsaturated hydraulic conductivity after 24 hours of cattle occupancy than under mown controls. Intact cores supplied the physical measurements. The comparison includes all effects of the grazing event.

## Scope And Provenance

The 2001 field manipulation compared a single grazing event with a mown control in one irrigated dairy paddock. Core measurements followed the field intervention.

Selection: ENVO:00000266 denotes a grassland used to graze livestock on a farm or ranch. The experimental pasture at Ruakura No. 5 Dairy, near Hamilton, New Zealand, contained Te Kowhai silt loam under a ryegrass and white-clover sward. This graph concerns soil sampled in paddock E3b. The PREGO record has two taxon assertions. The existing Ryals and Silver study measured responses to compost in California grazing land.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000266 | data/habitats/terrestrial/pasture.yaml | generated | pasture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000266 | The native validation passed. |
| overlay | passed | True | ENVO:00000266 | The native validation passed. |
| strict | passed | True | ENVO:00000266 | The native validation passed. |

## Scientific And Domain Assessments

### Surface-soil pore space and core hydraulic conductivity after a cattle-treading event

evidence: supported. Targets: ENVO:00000266.

In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle occupancy with controls mown to the residual sward height of the three-hour grazing treatment. Each of three blocks contained one plot for each of four grazing durations. Random assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81% water by dry mass. In the upper 5 cm on 9 August, pores larger than 30 µm occupied 0.10 cm³/cm³ in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July, before treading, the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p. 360) gives the plot-treatment means. Section 5.2.2 reports P &lt; 0.01 for the post-treatment pair. On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5 cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls. On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p. 396) reports geometric means of plot means. Section 5.3.2 gives P &lt; 0.05 for the post-treatment pair.

## Findings

### F1: The pasture graph covers compost application but lacks a field comparison of cattle treading and soil structure

minor / open / confirmed; issue key: te-kowhai-pasture-cattle-treading.

In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle occupancy with controls mown to the residual sward height of the three-hour grazing treatment. Each of three blocks contained one plot for each of four grazing durations. Random assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81% water by dry mass. In the upper 5 cm on 9 August, pores larger than 30 µm occupied 0.10 cm³/cm³ in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July, before treading, the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p. 360) gives the plot-treatment means. Section 5.2.2 reports P &lt; 0.01 for the post-treatment pair. On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5 cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls. On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p. 396) reports geometric means of plot means. Section 5.3.2 gives P &lt; 0.05 for the post-treatment pair.

## Recommended Actions And Acceptance Checks

### ACT1

Append the 2001 Te Kowhai pasture field comparison of cattle occupancy and mown controls, with its measured soil porosity and unsaturated hydraulic conductivity.

- Verify the working dairy pasture, dated exposure, plot allocation, mown controls and the three-block design.
- Check each upper-soil endpoint, units, baseline, timing and pairwise statistical statement in the original thesis.
- Check the original pasture graph, events, two PREGO assertions and other identity fields byte-for-byte.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture.yaml; Native identity and source attestation | supports | ENVO:00000266 denotes a grassland used to graze livestock on a farm or ranch. The experimental pasture at Ruakura No. 5 Dairy, near Hamilton, New Zealand, contained Te Kowhai silt loam under a ryegrass and white-clover sward. This graph concerns soil sampled in paddock E3b. The PREGO record has two taxon assertions. The existing Ryals and Silver study measured responses to compost in California grazing land. |
| E2 | https://hdl.handle.net/10289/12707; Sections 4.2, 4.4 and 4.7. Table 6.1, dates of the 81% gravimetric soil moisture experiment. | supports | In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle occupancy with controls mown to the residual sward height of the three-hour grazing treatment. Each of three blocks contained one plot for each of four grazing durations. Random assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81% water by dry mass. |
| E3 | https://hdl.handle.net/10289/12707; Sections 3.5 and 5.2.2. Appendix V.1.3, p. 360, 81% GSM, 0–5 cm, before and after. | supports | In the upper 5 cm on 9 August, pores larger than 30 µm occupied 0.10 cm³/cm³ in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July, before treading, the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p. 360) gives the plot-treatment means. Section 5.2.2 reports P &lt; 0.01 for the post-treatment pair. |
| E4 | https://hdl.handle.net/10289/12707; Sections 3.4 and 5.3.2. Appendix VI.1, p. 396, 81% GSM, 0–5 cm, before and after. | supports | On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5 cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls. On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p. 396) reports geometric means of plot means. Section 5.3.2 gives P &lt; 0.05 for the post-treatment pair. |

## Limits And Additional Notes

- Three plots per treatment in one pasture supplied the experimental replication. Five soil cores per plot and depth were subsamples. The pre- and post-treatment collections sampled the same plot treatments on different dates.
- The mown controls experienced herbage removal. Grazing combined hoof loading, grazing, animal movement and excreta. This field contrast does not isolate their individual effects.
- The 81% gravimetric soil moisture at treatment followed irrigation and temporary blockage of a drain. The comparison does not independently test soil wetness. The separate Bruntwood ridge was outside the plots.
- The measured hydraulic response is conductivity of recovered intact cores at a specified matric potential. The study does not establish a paddock runoff rate or show that loss of macropores mediated the conductivity difference.
- The two PREGO taxon assertions and the earlier Ryals compost trial have independent provenance. The separate saturated-conductivity analysis had a reported after-treatment omnibus P of 0.057 and is outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T210454Z-te-kowhai-pasture-cattle-treading
kind: record
repository: CultureBotAI/HabitatMech
title: A day of cattle grazing reduced surface-soil macroporosity and unsaturated
  hydraulic conductivity in a wet Waikato pasture
started_at: '2026-12-16T21:02:32.614023Z'
finished_at: '2026-12-16T21:04:54.812634Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the University of Waikato thesis, checked the experimental
    design and treatment dates, and inspected the original appendix tables. A second
    reader independently verified the before and after values, replication, aggregation
    and comparison tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a blocked field experiment at Ruakura No. 5 Dairy, the upper 5 cm of wet
  pasture soil had a smaller macropore fraction and lower unsaturated hydraulic conductivity
  after 24 hours of cattle occupancy than under mown controls. Intact cores supplied
  the physical measurements. The comparison includes all effects of the grazing event.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture.yaml
    sha256: 4bbb98e71e83a145a0d412b0fdea2e0ef09de4493721509cc99d8bfc39d2cd5b
    role: target
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261211T141738Z-rangeland-field-compost-responses/review.yaml
    sha256: 1b57bf5ebce97583453d57d304ec256320e26ec4a8ec36a18533fb0c7f40a8d9
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:00000266
  label: pasture
  path: data/habitats/terrestrial/pasture.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
scope:
  description: The 2001 field manipulation compared a single grazing event with a
    mown control in one irrigated dairy paddock. Core measurements followed the field
    intervention.
  selection: ENVO:00000266 denotes a grassland used to graze livestock on a farm or
    ranch. The experimental pasture at Ruakura No. 5 Dairy, near Hamilton, New Zealand,
    contained Te Kowhai silt loam under a ryegrass and white-clover sward. This graph
    concerns soil sampled in paddock E3b. The PREGO record has two taxon assertions.
    The existing Ryals and Silver study measured responses to compost in California
    grazing land.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000266
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture.yaml
  locator: Native identity and source attestation
  summary: ENVO:00000266 denotes a grassland used to graze livestock on a farm or
    ranch. The experimental pasture at Ruakura No. 5 Dairy, near Hamilton, New Zealand,
    contained Te Kowhai silt loam under a ryegrass and white-clover sward. This graph
    concerns soil sampled in paddock E3b. The PREGO record has two taxon assertions.
    The existing Ryals and Silver study measured responses to compost in California
    grazing land.
  snapshot_sha256: 4bbb98e71e83a145a0d412b0fdea2e0ef09de4493721509cc99d8bfc39d2cd5b
  accessed_at: '2026-12-16T21:04:54.812634Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://hdl.handle.net/10289/12707
  locator: Sections 4.2, 4.4 and 4.7. Table 6.1, dates of the 81% gravimetric soil
    moisture experiment.
  summary: In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle occupancy
    with controls mown to the residual sward height of the three-hour grazing treatment.
    Each of three blocks contained one plot for each of four grazing durations. Random
    assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian
    cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81%
    water by dry mass.
  snapshot_sha256: 5332fc0f776b19e1984f94c20cbb0cb95eb74de988a59de3c4ca21da206e975f
  accessed_at: '2026-12-16T21:04:54.812634Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/10289/12707
  locator: Sections 3.5 and 5.2.2. Appendix V.1.3, p. 360, 81% GSM, 0–5 cm, before
    and after.
  summary: In the upper 5 cm on 9 August, pores larger than 30 µm occupied 0.10 cm³/cm³
    in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July, before treading,
    the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p. 360) gives the
    plot-treatment means. Section 5.2.2 reports P < 0.01 for the post-treatment pair.
  snapshot_sha256: 5332fc0f776b19e1984f94c20cbb0cb95eb74de988a59de3c4ca21da206e975f
  accessed_at: '2026-12-16T21:04:54.812634Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/10289/12707
  locator: Sections 3.4 and 5.3.2. Appendix VI.1, p. 396, 81% GSM, 0–5 cm, before
    and after.
  summary: On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5
    cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls.
    On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p.
    396) reports geometric means of plot means. Section 5.3.2 gives P < 0.05 for the
    post-treatment pair.
  snapshot_sha256: 5332fc0f776b19e1984f94c20cbb0cb95eb74de988a59de3c4ca21da206e975f
  accessed_at: '2026-12-16T21:04:54.812634Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/te-kowhai-pasture-cattle-treading/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/te-kowhai-pasture-cattle-treading/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/te-kowhai-pasture-cattle-treading/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface-soil pore space and core hydraulic conductivity after a cattle-treading
    event
  outcome: supported
  summary: In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle occupancy
    with controls mown to the residual sward height of the three-hour grazing treatment.
    Each of three blocks contained one plot for each of four grazing durations. Random
    assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian
    cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81%
    water by dry mass. In the upper 5 cm on 9 August, pores larger than 30 µm occupied
    0.10 cm³/cm³ in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July,
    before treading, the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p.
    360) gives the plot-treatment means. Section 5.2.2 reports P < 0.01 for the post-treatment
    pair. On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5
    cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls.
    On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p.
    396) reports geometric means of plot means. Section 5.3.2 gives P < 0.05 for the
    post-treatment pair.
  target_ids:
  - ENVO:00000266
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: te-kowhai-pasture-cattle-treading
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pasture graph covers compost application but lacks a field comparison
    of cattle treading and soil structure
  description: In paddock E3b on 6 August 2001, Zegwaard compared 24 hours of cattle
    occupancy with controls mown to the residual sward height of the three-hour grazing
    treatment. Each of three blocks contained one plot for each of four grazing durations.
    Random assignment kept the nine-hour and 24-hour plots apart. Five lactating Friesian
    cows occupied each grazed 166.65 m² plot. The wetted pasture soil contained 81%
    water by dry mass. In the upper 5 cm on 9 August, pores larger than 30 µm occupied
    0.10 cm³/cm³ in the 24-hour plots and 0.20 cm³/cm³ in mown controls. On 28 July,
    before treading, the respective fractions were 0.21 and 0.23. Appendix V.1.3 (p.
    360) gives the plot-treatment means. Section 5.2.2 reports P < 0.01 for the post-treatment
    pair. On 9 August, unsaturated hydraulic conductivity at −0.4 kPa in intact 0–5
    cm cores was 17.25 mm/h in the 24-hour plots and 39.39 mm/h in mown controls.
    On 28 July, the respective values were 48.06 and 36.71 mm/h. Appendix VI.1 (p.
    396) reports geometric means of plot means. Section 5.3.2 gives P < 0.05 for the
    post-treatment pair.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000266
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the 2001 Te Kowhai pasture field comparison of cattle occupancy
    and mown controls, with its measured soil porosity and unsaturated hydraulic conductivity.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the working dairy pasture, dated exposure, plot allocation, mown controls
    and the three-block design.
  - Check each upper-soil endpoint, units, baseline, timing and pairwise statistical
    statement in the original thesis.
  - Check the original pasture graph, events, two PREGO assertions and other identity
    fields byte-for-byte.
  target_ids:
  - ENVO:00000266
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
limitations:
- Three plots per treatment in one pasture supplied the experimental replication.
  Five soil cores per plot and depth were subsamples. The pre- and post-treatment
  collections sampled the same plot treatments on different dates.
- The mown controls experienced herbage removal. Grazing combined hoof loading, grazing,
  animal movement and excreta. This field contrast does not isolate their individual
  effects.
- The 81% gravimetric soil moisture at treatment followed irrigation and temporary
  blockage of a drain. The comparison does not independently test soil wetness. The
  separate Bruntwood ridge was outside the plots.
- The measured hydraulic response is conductivity of recovered intact cores at a specified
  matric potential. The study does not establish a paddock runoff rate or show that
  loss of macropores mediated the conductivity difference.
- The two PREGO taxon assertions and the earlier Ryals compost trial have independent
  provenance. The separate saturated-conductivity analysis had a reported after-treatment
  omnibus P of 0.057 and is outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T141738Z-rangeland-field-compost-responses
  relationship: The prior pasture review documents Ryals and Silver’s field compost
    study. Its three pasture-related projections reuse the same California intervention.
```
