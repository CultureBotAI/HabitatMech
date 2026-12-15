# Moisture and bulk density in no-till plots at the Botanic Garden of the University of Craiova

- Review: 20261215T215006Z-craiova-botanical-garden-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:48:55.089942Z
- Finished UTC: 2026-12-15T21:50:06.505789Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Craiova garden experiment measured higher 0–10 cm soil moisture under pea cover with retained residues than under bare no-till management on two dates. June bulk density was lower in the 5–15 cm layer. Both results are descriptive comparisons within this experiment.

## Scope And Provenance

Field measurements of soil moisture and bulk density in the two selected no-till treatments at Craiova in 2017.

Selection: The study explicitly identifies the experimental field as part of the Botanic Garden. The samples represent layers in the garden soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d47196cd59 | data/habitats/terrestrial/botanical_garden_soil.yaml | generated | botanical garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record | passed | True | habitatmech:GOLD.d47196cd59 | The existing record passed validation. |
| Candidate overlay | passed | True | habitatmech:GOLD.d47196cd59 | Both graphs passed native overlay validation. |
| Projected record | passed | True | habitatmech:GOLD.d47196cd59 | The projected record passed strict validation. |
| Full native projection | passed | True | habitatmech:GOLD.d47196cd59 | Only this record changed among 3,218. Assigned paths, the earlier graph, prior events and other owner content were preserved. |

## Scientific And Domain Assessments

### Field soil in the documented garden

identity: supported. Targets: habitatmech:GOLD.d47196cd59.

The study directly identifies the garden where the plots were established. The field soil matches this general record; the narrower bulk-soil source lacks a documented match. Neither GOLD ecosystem node identifies a Craiova specimen.

### Field comparison and depth-specific results

graph: supported. Targets: habitatmech:GOLD.d47196cd59.

The intervention includes growing and terminating the pea crop and leaving its chopped residue. The measured contrasts are limited to the two dates and layers specified. The June profile reverses direction at 10–20 cm. No individual mechanism of moisture retention or pore change was isolated.

### Independent field and laboratory studies

completeness: supported. Targets: habitatmech:GOLD.d47196cd59.

Craiova provides the first directly measured field soil physical comparison on this record. The Utrecht assay has a separate source and remains a single experiment reused on two related records. The earlier F16 stays resolved.

## Findings

### F1: The garden-soil record lacks the Craiova managed field comparison

minor / open / confirmed; issue key: gold-d47196cd59-craiova-soil-physical-field-comparison.

The existing graph concerns processed Utrecht soil. The independent Craiova experiment measured physical properties in garden field soil under pea cover and bare no-till management.

## Recommended Actions And Acceptance Checks

### ACT1

Append the three Craiova field-evidence edges and record their native curation event and history.

- Check treatment codes in Methods and the selected depth, date, units, and direction against original Table 2.
- Require one changed owner in the full projection and exact equality between its forced canary and the reviewed projection plus the event. Preserve the older graph, event bytes and GOLD source rows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/botanical_garden_soil.yaml; GOLD 5866 and 8395, definition, parents and Utrecht experiment | supports | The owner covers soil in a botanical garden. Its sole graph describes a growth-chamber experiment using processed garden soil from Utrecht. |
| E2 | data/habitats/terrestrial/bulk_soil__72bc946c.yaml; GOLD 5867, botanical garden bulk-soil path | supports | The separately minted botanical garden bulk soil has one organism assertion and the same prior Utrecht study. The Craiova sampling descriptions specify depths without identifying a root-free bulk fraction. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F16, reserve-garden-shrubland-soil-experimental-graph-gaps | supports | The shared experimental coverage finding was resolved after the earlier study was added. It remains resolved. |
| E4 | https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538; Osiceanu, Dobre and Osiceanu (2017), Methods pp. 189–190 and Figure 1 | supports | Five field treatments were run in triplicate at the Botanic Garden of the University of Craiova. Treatment V3 included both a growing pea cover and its chopped residues retained on the surface. V2 was no-till soil with no mulch. In both treatments seedbed preparation was restricted to the planting row. |
| E5 | https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538; Table 2 p. 191, V3 and V2, soil moisture by date and depth | supports | At 0–10 cm, moisture was 14.3% versus 13.5% on 15 June and 13.5% versus 12.5% on 10 July. At 10–20 cm the June values were 14.0% versus 14.5%, reversing the shallow ordering. The authors do not specify a gravimetric or volumetric moisture basis. |
| E6 | https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538; Table 2 p. 191, 15 June, soil bulk density at 5–15 cm | supports | Bulk densities were 1.27 and 1.45 g/cm³ for V3 and V2. The July density heading omits the depth. No dispersion or test for the measured soil outcomes is supplied. |

## Limits And Additional Notes

- The article reports three replicates per treatment but does not describe random allocation or the number of subsamples. Table 2 gives no uncertainty or tests for the soil measurements.
- The unspecified soil moisture basis precludes conversion to a mass or volume basis. The July density heading gives no depth. The selected numerical density evidence is confined to June.
- The two treatments also differed in preceding live cover, so the measurements cannot isolate residue effects or quantify evaporation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T215006Z-craiova-botanical-garden-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Moisture and bulk density in no-till plots at the Botanic Garden of the University
  of Craiova
started_at: '2026-12-15T21:48:55.089942Z'
finished_at: '2026-12-15T21:50:06.505789Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original article, inspected the rendered
    Table 2 and checked the archived source and existing canonical findings. A second
    reader independently verified the treatment codes, June density and date-specific
    moisture values in both soil layers.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Craiova garden experiment measured higher 0–10 cm soil moisture under
  pea cover with retained residues than under bare no-till management on two dates.
  June bulk density was lower in the 5–15 cm layer. Both results are descriptive comparisons
  within this experiment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/botanical_garden_soil.yaml
    sha256: c12b53eab08e01736e3c70958223d5dc8ca70e676c9b9f5778a489bf42de6e7b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/botanical_garden_soil.yaml
    sha256: 6d3a269b1f8d6a1aaa7498094f448e984e7755d019dcddb006554b3750acc80d
    role: target
  - path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
    sha256: 7a11e56ff7d2b1c446b095a53283c3ff7614e6f6ff0bd833b599fd03a94469c3
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T123153Z-botanical-bulk-soil-graph-rebased/review.yaml
    sha256: b7de4c2f9012dbbf8f6437aee633fe70d3eb4d3f142ab304b98e280dcd94d055
    role: context
  - path: reviews/structured/20261211T150530Z-reserve-garden-shrubland-soil-experiments/review.yaml
    sha256: ac2cd218eb4863e272196dd1ff5045a33dc9f22a83af633d1cca8e00bdd3182b
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.d47196cd59
  label: botanical garden soil
  path: data/habitats/terrestrial/botanical_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Maintained causal overlay for botanical garden soil
scope:
  description: Field measurements of soil moisture and bulk density in the two selected
    no-till treatments at Craiova in 2017.
  selection: The study explicitly identifies the experimental field as part of the
    Botanic Garden. The samples represent layers in the garden soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d47196cd59
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/botanical_garden_soil.yaml
  locator: GOLD 5866 and 8395, definition, parents and Utrecht experiment
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: The owner covers soil in a botanical garden. Its sole graph describes a
    growth-chamber experiment using processed garden soil from Utrecht.
  snapshot_sha256: 6d3a269b1f8d6a1aaa7498094f448e984e7755d019dcddb006554b3750acc80d
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  locator: GOLD 5867, botanical garden bulk-soil path
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: The separately minted botanical garden bulk soil has one organism assertion
    and the same prior Utrecht study. The Craiova sampling descriptions specify depths
    without identifying a root-free bulk fraction.
  snapshot_sha256: 7a11e56ff7d2b1c446b095a53283c3ff7614e6f6ff0bd833b599fd03a94469c3
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F16, reserve-garden-shrubland-soil-experimental-graph-gaps
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: The shared experimental coverage finding was resolved after the earlier
    study was added. It remains resolved.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E4
  kind: primary_source
  reference: https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538
  locator: Osiceanu, Dobre and Osiceanu (2017), Methods pp. 189–190 and Figure 1
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: Five field treatments were run in triplicate at the Botanic Garden of the
    University of Craiova. Treatment V3 included both a growing pea cover and its
    chopped residues retained on the surface. V2 was no-till soil with no mulch. In
    both treatments seedbed preparation was restricted to the planting row.
  snapshot_sha256: fa66f0f57d3cff8271fa72918bd2fb49544b75a8bdc2c6f9644677af146f0305
- evidence_id: E5
  kind: primary_source
  reference: https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538
  locator: Table 2 p. 191, V3 and V2, soil moisture by date and depth
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: At 0–10 cm, moisture was 14.3% versus 13.5% on 15 June and 13.5% versus
    12.5% on 10 July. At 10–20 cm the June values were 14.0% versus 14.5%, reversing
    the shallow ordering. The authors do not specify a gravimetric or volumetric moisture
    basis.
  snapshot_sha256: fa66f0f57d3cff8271fa72918bd2fb49544b75a8bdc2c6f9644677af146f0305
- evidence_id: E6
  kind: primary_source
  reference: https://anale.agro-craiova.ro/index.php/aamc/article/download/577/538
  locator: Table 2 p. 191, 15 June, soil bulk density at 5–15 cm
  accessed_at: '2026-12-15T21:50:06.505789Z'
  support: supports
  summary: Bulk densities were 1.27 and 1.45 g/cm³ for V3 and V2. The July density
    heading omits the depth. No dispersion or test for the measured soil outcomes
    is supplied.
  snapshot_sha256: fa66f0f57d3cff8271fa72918bd2fb49544b75a8bdc2c6f9644677af146f0305
checks:
- check_id: C1
  name: Current record
  command: just validate data/habitats/terrestrial/botanical_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The existing record passed validation.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/craiova/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: Both graphs passed native overlay validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/craiova/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The projected record passed strict validation.
- check_id: C4
  name: Full native projection
  command: python .temp/craiova/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: Only this record changed among 3,218. Assigned paths, the earlier graph,
    prior events and other owner content were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Field soil in the documented garden
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The study directly identifies the garden where the plots were established.
    The field soil matches this general record; the narrower bulk-soil source lacks
    a documented match. Neither GOLD ecosystem node identifies a Craiova specimen.
- assessment_id: A2
  area: graph
  topic: Field comparison and depth-specific results
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E4
  - E5
  - E6
  summary: The intervention includes growing and terminating the pea crop and leaving
    its chopped residue. The measured contrasts are limited to the two dates and layers
    specified. The June profile reverses direction at 10–20 cm. No individual mechanism
    of moisture retention or pore change was isolated.
- assessment_id: A3
  area: completeness
  topic: Independent field and laboratory studies
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Craiova provides the first directly measured field soil physical comparison
    on this record. The Utrecht assay has a separate source and remains a single experiment
    reused on two related records. The earlier F16 stays resolved.
findings:
- finding_id: F1
  issue_key: gold-d47196cd59-craiova-soil-physical-field-comparison
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The garden-soil record lacks the Craiova managed field comparison
  description: The existing graph concerns processed Utrecht soil. The independent
    Craiova experiment measured physical properties in garden field soil under pea
    cover and bare no-till management.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Maintained causal overlay for botanical garden soil
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
actions:
- action_id: ACT1
  description: Append the three Craiova field-evidence edges and record their native
    curation event and history.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Maintained causal overlay for botanical garden soil
  acceptance_checks:
  - Check treatment codes in Methods and the selected depth, date, units, and direction
    against original Table 2.
  - Require one changed owner in the full projection and exact equality between its
    forced canary and the reviewed projection plus the event. Preserve the older graph,
    event bytes and GOLD source rows.
limitations:
- The article reports three replicates per treatment but does not describe random
  allocation or the number of subsamples. Table 2 gives no uncertainty or tests for
  the soil measurements.
- The unspecified soil moisture basis precludes conversion to a mass or volume basis.
  The July density heading gives no depth. The selected numerical density evidence
  is confined to June.
- The two treatments also differed in preceding live cover, so the measurements cannot
  isolate residue effects or quantify evaporation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T150530Z-reserve-garden-shrubland-soil-experiments
  relationship: Earlier curation of the processed-soil experiment.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123153Z-botanical-bulk-soil-graph-rebased
  relationship: Earlier review for the separately identified bulk-soil material.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Applied follow-up preserving the resolved shared F16.
```
