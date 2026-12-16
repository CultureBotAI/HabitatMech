# Salt distribution and humidity-related deterioration of painted earthen plaster in Mogao Cave 85

- Review: 20261216T232508Z-mogao-painted-earthen-plaster
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:24:09.706810Z
- Finished UTC: 2026-12-16T23:25:08.070188Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The more damaged western walls had higher salt concentrations in their plaster. A salt mixture from the cave took up water at 67% relative humidity. A prolonged humid spell preceded the loss of an already damaged piece of painted ceiling.

## Scope And Provenance

Late Tang murals on earthen plaster in Mogao Cave 85, Dunhuang, China.

Selection: The BacDive habitat's curated definition includes painted wall plaster. The project team examined the earthen substrate of the cave murals, mapped its damage and monitored the conditions of a ceiling loss.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.0bfb662164 | data/habitats/other/painting.yaml | generated | painted artwork surface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.0bfb662164 | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.0bfb662164 | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.0bfb662164 | The native validation passed. |

## Scientific And Domain Assessments

### Salt distributions in mural plaster and moisture uptake by salts

evidence: supported. Targets: habitatmech:BACDIVE.0bfb662164.

The Getty and Dunhuang investigators divided 47 plaster microcores from places with prior paint loss in Cave 85 into four depth intervals. The cores sampled the upper 10 mm of the earthen substrate of the murals. Soluble salt expressed as sodium chloride equivalent reached 2–3.9% by mass on the west wall and western part of the north wall. Values on the east wall and adjoining eastern sections were below 1%. Higher concentrations coincided with greater mapped deterioration. In microcores from the east and west walls, sodium and chloride generally peaked 2–5 mm beneath the surface. The investigators located enrichment in the fine plaster near its interface with the coarser layer. A laboratory humidity test on a salt mixture recovered from Cave 85 showed deliquescence at 67% relative humidity. The material contained sodium chloride and sodium sulfate. In July 1996, relative humidity in Cave 85 stayed above 65% for nearly 11 days, including six consecutive days above 75%. A previously cracked and partly detached piece of painted ceiling plaster fell during this event. The investigators attributed part of the damage to moisture uptake by salts.

## Findings

### F1: Microcore profiles and a humidity test explain a pathway to deterioration of painted earthen plaster

minor / open / confirmed; issue key: mogao-painted-earthen-plaster.

The Getty and Dunhuang investigators divided 47 plaster microcores from places with prior paint loss in Cave 85 into four depth intervals. The cores sampled the upper 10 mm of the earthen substrate of the murals. Soluble salt expressed as sodium chloride equivalent reached 2–3.9% by mass on the west wall and western part of the north wall. Values on the east wall and adjoining eastern sections were below 1%. Higher concentrations coincided with greater mapped deterioration. In microcores from the east and west walls, sodium and chloride generally peaked 2–5 mm beneath the surface. The investigators located enrichment in the fine plaster near its interface with the coarser layer. A laboratory humidity test on a salt mixture recovered from Cave 85 showed deliquescence at 67% relative humidity. The material contained sodium chloride and sodium sulfate. In July 1996, relative humidity in Cave 85 stayed above 65% for nearly 11 days, including six consecutive days above 75%. A previously cracked and partly detached piece of painted ceiling plaster fell during this event. The investigators attributed part of the damage to moisture uptake by salts.

## Recommended Actions And Acceptance Checks

### ACT1

Add the linked field observations and the salt-mixture test with evidence classes for each.

- Locate the cores at sites of pre-existing paint loss.
- Preserve the investigators' salt equivalents and sampling depths.
- Identify structural weakness before the observed plaster loss.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/painting.yaml; Native identity and source attestation | supports | The BacDive habitat's curated definition includes painted wall plaster. The project team examined the earthen substrate of the cave murals, mapped its damage and monitored the conditions of a ceiling loss. |
| E2 | https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf; Chapter 16, pp. 239–240 and Figure 16.5, plaster microcores. | supports | The Getty and Dunhuang investigators divided 47 plaster microcores from places with prior paint loss in Cave 85 into four depth intervals. The cores sampled the upper 10 mm of the earthen substrate of the murals. |
| E3 | https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf; Chapter 16, pp. 239–240, Figures 16.7–16.8 and Appendix 16.B. | supports | Soluble salt expressed as sodium chloride equivalent reached 2–3.9% by mass on the west wall and western part of the north wall. Values on the east wall and adjoining eastern sections were below 1%. Higher concentrations coincided with greater mapped deterioration. |
| E4 | https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf; Chapter 16, p. 240 and Appendix 16.C, sodium and chloride depth profiles. | supports | In microcores from the east and west walls, sodium and chloride generally peaked 2–5 mm beneath the surface. The investigators located enrichment in the fine plaster near its interface with the coarser layer. |
| E5 | https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf; Chapter 16, p. 254, moisture sorption isotherm of the Cave 85 salt mixture. | supports | A laboratory humidity test on a salt mixture recovered from Cave 85 showed deliquescence at 67% relative humidity. The material contained sodium chloride and sodium sulfate. |
| E6 | https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf; Chapter 16, p. 255 and Figures 16.24–16.25, the July 1996 ceiling loss. | supports | In July 1996, relative humidity in Cave 85 stayed above 65% for nearly 11 days, including six consecutive days above 75%. A previously cracked and partly detached piece of painted ceiling plaster fell during this event. The investigators attributed part of the damage to moisture uptake by salts. |

## Limits And Additional Notes

- The microcores came from areas with prior paint loss.
- The deliquescence threshold applies to the tested salt mixture.
- A single collapse cannot apportion the effects of earlier cracking and elevated humidity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T232508Z-mogao-painted-earthen-plaster
kind: record
repository: CultureBotAI/HabitatMech
title: Salt distribution and humidity-related deterioration of painted earthen plaster
  in Mogao Cave 85
started_at: '2026-12-16T23:24:09.706810Z'
finished_at: '2026-12-16T23:25:08.070188Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read chapter 16 and checked its microcore sample size, depth
    and concentration units, the Cave 85 salt-mixture experiment and the timing of
    the 1996 collapse.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The more damaged western walls had higher salt concentrations in their plaster.
  A salt mixture from the cave took up water at 67% relative humidity. A prolonged
  humid spell preceded the loss of an already damaged piece of painted ceiling.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/painting.yaml
    sha256: 6a1e3d78efba497b666050f60e9836b8bea324044289774d3df3b50d58f9abc7
    role: target
targets:
- target_id: habitatmech:BACDIVE.0bfb662164
  label: painted artwork surface
  path: data/habitats/other/painting.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/painting.yaml
    role: Authoritative study graph
scope:
  description: Late Tang murals on earthen plaster in Mogao Cave 85, Dunhuang, China.
  selection: The BacDive habitat's curated definition includes painted wall plaster.
    The project team examined the earthen substrate of the cave murals, mapped its
    damage and monitored the conditions of a ceiling loss.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.0bfb662164
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/painting.yaml
  locator: Native identity and source attestation
  summary: The BacDive habitat's curated definition includes painted wall plaster.
    The project team examined the earthen substrate of the cave murals, mapped its
    damage and monitored the conditions of a ceiling loss.
  snapshot_sha256: 6a1e3d78efba497b666050f60e9836b8bea324044289774d3df3b50d58f9abc7
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf
  locator: Chapter 16, pp. 239–240 and Figure 16.5, plaster microcores.
  summary: The Getty and Dunhuang investigators divided 47 plaster microcores from
    places with prior paint loss in Cave 85 into four depth intervals. The cores sampled
    the upper 10 mm of the earthen substrate of the murals.
  snapshot_sha256: 68775f157237c76d890ca0a376f8002a3a9c479f2ccfb8816843382fce72fdc8
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf
  locator: Chapter 16, pp. 239–240, Figures 16.7–16.8 and Appendix 16.B.
  summary: Soluble salt expressed as sodium chloride equivalent reached 2–3.9% by
    mass on the west wall and western part of the north wall. Values on the east wall
    and adjoining eastern sections were below 1%. Higher concentrations coincided
    with greater mapped deterioration.
  snapshot_sha256: 68775f157237c76d890ca0a376f8002a3a9c479f2ccfb8816843382fce72fdc8
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf
  locator: Chapter 16, p. 240 and Appendix 16.C, sodium and chloride depth profiles.
  summary: In microcores from the east and west walls, sodium and chloride generally
    peaked 2–5 mm beneath the surface. The investigators located enrichment in the
    fine plaster near its interface with the coarser layer.
  snapshot_sha256: 68775f157237c76d890ca0a376f8002a3a9c479f2ccfb8816843382fce72fdc8
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf
  locator: Chapter 16, p. 254, moisture sorption isotherm of the Cave 85 salt mixture.
  summary: A laboratory humidity test on a salt mixture recovered from Cave 85 showed
    deliquescence at 67% relative humidity. The material contained sodium chloride
    and sodium sulfate.
  snapshot_sha256: 68775f157237c76d890ca0a376f8002a3a9c479f2ccfb8816843382fce72fdc8
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.getty.edu/publications/virtuallibrary/pdf/9781606061572.pdf
  locator: Chapter 16, p. 255 and Figures 16.24–16.25, the July 1996 ceiling loss.
  summary: In July 1996, relative humidity in Cave 85 stayed above 65% for nearly
    11 days, including six consecutive days above 75%. A previously cracked and partly
    detached piece of painted ceiling plaster fell during this event. The investigators
    attributed part of the damage to moisture uptake by salts.
  snapshot_sha256: 68775f157237c76d890ca0a376f8002a3a9c479f2ccfb8816843382fce72fdc8
  accessed_at: '2026-12-16T23:25:08.070188Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/painting.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0bfb662164
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/mogao-painted-earthen-plaster/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0bfb662164
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/mogao-painted-earthen-plaster/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/mogao-painted-earthen-plaster/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0bfb662164
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Salt distributions in mural plaster and moisture uptake by salts
  outcome: supported
  summary: The Getty and Dunhuang investigators divided 47 plaster microcores from
    places with prior paint loss in Cave 85 into four depth intervals. The cores sampled
    the upper 10 mm of the earthen substrate of the murals. Soluble salt expressed
    as sodium chloride equivalent reached 2–3.9% by mass on the west wall and western
    part of the north wall. Values on the east wall and adjoining eastern sections
    were below 1%. Higher concentrations coincided with greater mapped deterioration.
    In microcores from the east and west walls, sodium and chloride generally peaked
    2–5 mm beneath the surface. The investigators located enrichment in the fine plaster
    near its interface with the coarser layer. A laboratory humidity test on a salt
    mixture recovered from Cave 85 showed deliquescence at 67% relative humidity.
    The material contained sodium chloride and sodium sulfate. In July 1996, relative
    humidity in Cave 85 stayed above 65% for nearly 11 days, including six consecutive
    days above 75%. A previously cracked and partly detached piece of painted ceiling
    plaster fell during this event. The investigators attributed part of the damage
    to moisture uptake by salts.
  target_ids:
  - habitatmech:BACDIVE.0bfb662164
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: mogao-painted-earthen-plaster
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Microcore profiles and a humidity test explain a pathway to deterioration
    of painted earthen plaster
  description: The Getty and Dunhuang investigators divided 47 plaster microcores
    from places with prior paint loss in Cave 85 into four depth intervals. The cores
    sampled the upper 10 mm of the earthen substrate of the murals. Soluble salt expressed
    as sodium chloride equivalent reached 2–3.9% by mass on the west wall and western
    part of the north wall. Values on the east wall and adjoining eastern sections
    were below 1%. Higher concentrations coincided with greater mapped deterioration.
    In microcores from the east and west walls, sodium and chloride generally peaked
    2–5 mm beneath the surface. The investigators located enrichment in the fine plaster
    near its interface with the coarser layer. A laboratory humidity test on a salt
    mixture recovered from Cave 85 showed deliquescence at 67% relative humidity.
    The material contained sodium chloride and sodium sulfate. In July 1996, relative
    humidity in Cave 85 stayed above 65% for nearly 11 days, including six consecutive
    days above 75%. A previously cracked and partly detached piece of painted ceiling
    plaster fell during this event. The investigators attributed part of the damage
    to moisture uptake by salts.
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
  - habitatmech:BACDIVE.0bfb662164
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/painting.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the linked field observations and the salt-mixture test with evidence
    classes for each.
  finding_ids:
  - F1
  acceptance_checks:
  - Locate the cores at sites of pre-existing paint loss.
  - Preserve the investigators' salt equivalents and sampling depths.
  - Identify structural weakness before the observed plaster loss.
  target_ids:
  - habitatmech:BACDIVE.0bfb662164
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/painting.yaml
    role: Authoritative study graph
limitations:
- The microcores came from areas with prior paint loss.
- The deliquescence threshold applies to the tested salt mixture.
- A single collapse cannot apportion the effects of earlier cracking and elevated
  humidity.
related_reviews: []
```
