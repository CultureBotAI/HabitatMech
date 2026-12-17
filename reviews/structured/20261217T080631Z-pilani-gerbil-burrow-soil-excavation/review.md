# Burrow openings, tunnel temperature and excavated soil at Pilani

- Review: 20261217T080631Z-pilani-gerbil-burrow-soil-excavation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:04:56.569062Z
- Finished UTC: 2026-12-17T08:06:31.159011Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A field survey near Pilani counted more desert gerbil burrow entrances per plot in the uncultivated dune field than in the cultivated field. Repeated observations of an open-area burrow recorded tunnel warming, drying of excavated soil and a changing mass of soil deposited at the entrance.

## Scope And Provenance

Indian desert gerbil burrows in two sandy fields near Pilani in Rajasthan.

Selection: The source describes an underground rodent habitation. The investigators identified the gerbil, counted entrances and took measurements within active burrows and at their openings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.edb9d1fa5c | data/habitats/terrestrial/rodent_burrow.yaml | generated | rodent burrow |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.edb9d1fa5c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.edb9d1fa5c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.edb9d1fa5c | The native validation passed. |

## Scientific And Domain Assessments

### Field variation in active gerbil burrows and excavated soil

evidence: supported. Targets: habitatmech:GOLD.edb9d1fa5c.

In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed openings over successive days, measuring soil excavated at the opening and noon temperature about 45 cm inside the tunnel. Table 1 reports means of 45 openings per plot in the cultivated field and 99 in the uncultivated field. Of these, the reported means for active openings were 18 and 36, respectively. For the open-area burrow series in Table 3, noon temperature increased from 30 °C in the first entry to 39 °C in the seventh. Moisture in the excavated soil fell from 2.12% to 0.36% across the same entries. In the open-area series, collected excavated soil weighed 9.55 kg in the first observation, 10.78 kg in the fifth and 178 g in the seventh. Excavation varied over time as the tunnel warmed and the soil dried.

## Findings

### F1: Field measurements document the openings, temperature and excavation of desert gerbil burrows

minor / open / confirmed; issue key: pilani-gerbil-burrow-soil-excavation.

In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed openings over successive days, measuring soil excavated at the opening and noon temperature about 45 cm inside the tunnel. Table 1 reports means of 45 openings per plot in the cultivated field and 99 in the uncultivated field. Of these, the reported means for active openings were 18 and 36, respectively. For the open-area burrow series in Table 3, noon temperature increased from 30 °C in the first entry to 39 °C in the seventh. Moisture in the excavated soil fell from 2.12% to 0.36% across the same entries. In the open-area series, collected excavated soil weighed 9.55 kg in the first observation, 10.78 kg in the fifth and 178 g in the seventh. Excavation varied over time as the tunnel warmed and the soil dried.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field observations with plot areas, measurement locations and the open-area series identified.

- Check the plot totals and active-opening means against Table 1.
- Check temperature, moisture and the mass units for the same open-area series in Table 3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rodent_burrow.yaml; Native identity and source attestation | supports | The source describes an underground rodent habitation. The investigators identified the gerbil, counted entrances and took measurements within active burrows and at their openings. |
| E2 | https://epubs.icar.org.in/index.php/AAZ/article/view/64456; Printed pages 268–269, materials and methods | supports | In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed openings over successive days, measuring soil excavated at the opening and noon temperature about 45 cm inside the tunnel. |
| E3 | https://epubs.icar.org.in/index.php/AAZ/article/view/64456; Page 270, Table 1, plot summaries | supports | Table 1 reports means of 45 openings per plot in the cultivated field and 99 in the uncultivated field. Of these, the reported means for active openings were 18 and 36, respectively. |
| E4 | https://epubs.icar.org.in/index.php/AAZ/article/view/64456; Page 272, Table 3, open-area burrow, observations 1 and 7 | supports | For the open-area burrow series in Table 3, noon temperature increased from 30 °C in the first entry to 39 °C in the seventh. Moisture in the excavated soil fell from 2.12% to 0.36% across the same entries. |
| E5 | https://epubs.icar.org.in/index.php/AAZ/article/view/64456; Page 272, Table 3, open-area burrow, observations 1, 5 and 7 | supports | In the open-area series, collected excavated soil weighed 9.55 kg in the first observation, 10.78 kg in the fifth and 178 g in the seventh. Excavation varied over time as the tunnel warmed and the soil dried. |

## Limits And Additional Notes

- Cultivation and dune stabilization differed between the two fields. The field comparison cannot establish a cultivation effect.
- Tunnel temperature and moisture covaried naturally. The observations cannot isolate their effects on excavation. Conflicting printed extrapolations in the abstract, results and Table 2 preclude a reliable area-wide mass estimate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T080631Z-pilani-gerbil-burrow-soil-excavation
kind: record
repository: CultureBotAI/HabitatMech
title: Burrow openings, tunnel temperature and excavated soil at Pilani
started_at: '2026-12-17T08:04:56.569062Z'
finished_at: '2026-12-17T08:06:31.159011Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked Tables 1–3 against the scanned 1975 issue. Used the
    plot counts and directly measured open-area series. Compared the published area-wide
    estimates with the inconsistent entries in Table 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A field survey near Pilani counted more desert gerbil burrow entrances per
  plot in the uncultivated dune field than in the cultivated field. Repeated observations
  of an open-area burrow recorded tunnel warming, drying of excavated soil and a changing
  mass of soil deposited at the entrance.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/rodent_burrow.yaml
    sha256: b7a30a5a12d9f155c156b69d479bde34d617898ab13be02237123dc69def3f4a
    role: target
  - path: reviews/structured/20261213T084438Z-rodent-burrow-moisture-proposal/review.yaml
    sha256: 0fb262974fa12ecad47a537dbadd62a5e67c1b54299bb87d601f285fc7c1fffc
    role: context
targets:
- target_id: habitatmech:GOLD.edb9d1fa5c
  label: rodent burrow
  path: data/habitats/terrestrial/rodent_burrow.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Authoritative study graph
scope:
  description: Indian desert gerbil burrows in two sandy fields near Pilani in Rajasthan.
  selection: The source describes an underground rodent habitation. The investigators
    identified the gerbil, counted entrances and took measurements within active burrows
    and at their openings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.edb9d1fa5c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rodent_burrow.yaml
  locator: Native identity and source attestation
  summary: The source describes an underground rodent habitation. The investigators
    identified the gerbil, counted entrances and took measurements within active burrows
    and at their openings.
  snapshot_sha256: b7a30a5a12d9f155c156b69d479bde34d617898ab13be02237123dc69def3f4a
  accessed_at: '2026-12-17T08:06:31.159011Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://epubs.icar.org.in/index.php/AAZ/article/view/64456
  locator: Printed pages 268–269, materials and methods
  summary: In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings
    in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed
    openings over successive days, measuring soil excavated at the opening and noon
    temperature about 45 cm inside the tunnel.
  snapshot_sha256: 1939ef83681e9660bf03dc8c7cc29dc70f57cd75ea95ea2f2fae8eb98b3f284a
  accessed_at: '2026-12-17T08:06:31.159011Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://epubs.icar.org.in/index.php/AAZ/article/view/64456
  locator: Page 270, Table 1, plot summaries
  summary: Table 1 reports means of 45 openings per plot in the cultivated field and
    99 in the uncultivated field. Of these, the reported means for active openings
    were 18 and 36, respectively.
  snapshot_sha256: 1939ef83681e9660bf03dc8c7cc29dc70f57cd75ea95ea2f2fae8eb98b3f284a
  accessed_at: '2026-12-17T08:06:31.159011Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://epubs.icar.org.in/index.php/AAZ/article/view/64456
  locator: Page 272, Table 3, open-area burrow, observations 1 and 7
  summary: For the open-area burrow series in Table 3, noon temperature increased
    from 30 °C in the first entry to 39 °C in the seventh. Moisture in the excavated
    soil fell from 2.12% to 0.36% across the same entries.
  snapshot_sha256: 1939ef83681e9660bf03dc8c7cc29dc70f57cd75ea95ea2f2fae8eb98b3f284a
  accessed_at: '2026-12-17T08:06:31.159011Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://epubs.icar.org.in/index.php/AAZ/article/view/64456
  locator: Page 272, Table 3, open-area burrow, observations 1, 5 and 7
  summary: In the open-area series, collected excavated soil weighed 9.55 kg in the
    first observation, 10.78 kg in the fifth and 178 g in the seventh. Excavation
    varied over time as the tunnel warmed and the soil dried.
  snapshot_sha256: 1939ef83681e9660bf03dc8c7cc29dc70f57cd75ea95ea2f2fae8eb98b3f284a
  accessed_at: '2026-12-17T08:06:31.159011Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/rodent_burrow.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/pilani-gerbil-burrow-soil-excavation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/pilani-gerbil-burrow-soil-excavation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/pilani-gerbil-burrow-soil-excavation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field variation in active gerbil burrows and excavated soil
  outcome: supported
  summary: In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings
    in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed
    openings over successive days, measuring soil excavated at the opening and noon
    temperature about 45 cm inside the tunnel. Table 1 reports means of 45 openings
    per plot in the cultivated field and 99 in the uncultivated field. Of these, the
    reported means for active openings were 18 and 36, respectively. For the open-area
    burrow series in Table 3, noon temperature increased from 30 °C in the first entry
    to 39 °C in the seventh. Moisture in the excavated soil fell from 2.12% to 0.36%
    across the same entries. In the open-area series, collected excavated soil weighed
    9.55 kg in the first observation, 10.78 kg in the fifth and 178 g in the seventh.
    Excavation varied over time as the tunnel warmed and the soil dried.
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: pilani-gerbil-burrow-soil-excavation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field measurements document the openings, temperature and excavation of desert
    gerbil burrows
  description: In May–June 1972, Sharma and Joshi counted desert gerbil burrow openings
    in four 15 × 15 m plots in each of two sandy fields near Pilani. They also followed
    openings over successive days, measuring soil excavated at the opening and noon
    temperature about 45 cm inside the tunnel. Table 1 reports means of 45 openings
    per plot in the cultivated field and 99 in the uncultivated field. Of these, the
    reported means for active openings were 18 and 36, respectively. For the open-area
    burrow series in Table 3, noon temperature increased from 30 °C in the first entry
    to 39 °C in the seventh. Moisture in the excavated soil fell from 2.12% to 0.36%
    across the same entries. In the open-area series, collected excavated soil weighed
    9.55 kg in the first observation, 10.78 kg in the fifth and 178 g in the seventh.
    Excavation varied over time as the tunnel warmed and the soil dried.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field observations with plot areas, measurement locations and
    the open-area series identified.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the plot totals and active-opening means against Table 1.
  - Check temperature, moisture and the mass units for the same open-area series in
    Table 3.
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Authoritative study graph
limitations:
- Cultivation and dune stabilization differed between the two fields. The field comparison
  cannot establish a cultivation effect.
- Tunnel temperature and moisture covaried naturally. The observations cannot isolate
  their effects on excavation. Conflicting printed extrapolations in the abstract,
  results and Table 2 preclude a reliable area-wide mass estimate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T084438Z-rodent-burrow-moisture-proposal
  relationship: The earlier review concerned a controlled moisture assay on vizcacha
    burrow soil. The Pilani observations describe field excavation and the physical
    conditions of desert gerbil burrows.
```
