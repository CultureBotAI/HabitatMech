# Pasture soil moisture at ploughing and sediment losses from North Wyke fields

- Review: 20261217T052338Z-north-wyke-pasture-soil-ploughing-and-sediment-loss
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:21:46.787631Z
- Finished UTC: 2026-12-17T05:23:38.341385Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Suspended sediment concentrations rose after ploughing and reseeding at North Wyke. In two fields with repeated operations, the wetter autumn ploughing was followed by a greater annualized sediment yield than the earlier summer ploughing.

## Scope And Provenance

Renovation of improved grazing pasture on slowly permeable soils at North Wyke, Devon, England, during 2012–2019.

Selection: The experimental fields carried grazed pasture. The source documents the texture, pasture management, soil water content at ploughing, and sediment delivered to monitored outlets.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base af96e96db18e998f0fb1d65edf2a7bd6fc1c4ff2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005773 | The native validation passed. |
| overlay | passed | True | ENVO:00005773 | The native validation passed. |
| strict | passed | True | ENVO:00005773 | The native validation passed. |

## Scientific And Domain Assessments

### Pasture ploughing and soil sediment exported in edge-of-field runoff

evidence: supported. Targets: ENVO:00005773.

Pulley and Collins monitored ten ploughed and reseeded grazing-pasture catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich subsoil. Outlet flumes recorded runoff and suspended sediment before and after field operations. For a given runoff rate, suspended sediment concentrations increased in each of the ten catchments in the post-plough period through the following March. The size of the increase differed among fields. Longlands North and Longlands East were each ploughed twice. Soil water contents on the July 2013 plough date were 19.3% and 31.0% by volume. In autumn 2017 the respective values were 37.0% and 37.2%. The two fields were ploughed in September and October, respectively. Annualized post-plough sediment yield in Longlands North rose from 0.72 t ha⁻¹ yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands East it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017 was lower than in 2013 at both outlets.

## Findings

### F1: Field monitoring links pasture renovation to higher suspended sediment in runoff

minor / open / confirmed; issue key: north-wyke-pasture-soil-ploughing-and-sediment-loss.

Pulley and Collins monitored ten ploughed and reseeded grazing-pasture catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich subsoil. Outlet flumes recorded runoff and suspended sediment before and after field operations. For a given runoff rate, suspended sediment concentrations increased in each of the ten catchments in the post-plough period through the following March. The size of the increase differed among fields. Longlands North and Longlands East were each ploughed twice. Soil water contents on the July 2013 plough date were 19.3% and 31.0% by volume. In autumn 2017 the respective values were 37.0% and 37.2%. The two fields were ploughed in September and October, respectively. Annualized post-plough sediment yield in Longlands North rose from 0.72 t ha⁻¹ yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands East it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017 was lower than in 2013 at both outlets.

## Recommended Actions And Acceptance Checks

### ACT1

Record the outlet concentrations and the annualized yield comparisons in the two repeatedly ploughed catchments.

- Preserve catchment identity and the dates, volumetric water contents and annualized yield units in each comparison.
- Keep sediment concentration at a given runoff rate distinct from annualized sediment yield.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture_soil.yaml; Native identity and source attestation | supports | The experimental fields carried grazed pasture. The source documents the texture, pasture management, soil water content at ploughing, and sediment delivered to monitored outlets. |
| E2 | https://doi.org/10.1016/j.still.2020.104746; Study site and Table 1, ten drained pasture catchments | supports | Pulley and Collins monitored ten ploughed and reseeded grazing-pasture catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich subsoil. Outlet flumes recorded runoff and suspended sediment before and after field operations. |
| E3 | https://doi.org/10.1016/j.still.2020.104746; Results section 3.1 and Figure 2, concentration at a given flow rate | supports | For a given runoff rate, suspended sediment concentrations increased in each of the ten catchments in the post-plough period through the following March. The size of the increase differed among fields. |
| E4 | https://doi.org/10.1016/j.still.2020.104746; Tables 1 and 3, flumes 14 and 15 and volumetric moisture on the plough date | supports | Longlands North and Longlands East were each ploughed twice. Soil water contents on the July 2013 plough date were 19.3% and 31.0% by volume. In autumn 2017 the respective values were 37.0% and 37.2%. The two fields were ploughed in September and October, respectively. |
| E5 | https://doi.org/10.1016/j.still.2020.104746; Table 2, flumes 14 and 15, annualized yields and rainfall after each operation | supports | Annualized post-plough sediment yield in Longlands North rose from 0.72 t ha⁻¹ yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands East it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017 was lower than in 2013 at both outlets. |

## Limits And Additional Notes

- The repeated operations occurred in different years and seasons. Soil water content, weather and the opportunity for vegetation to recover covaried.
- The flumes measured sediment exported from each monitored catchment. Soil detachment and gross erosion elsewhere in the field were not measured separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T052338Z-north-wyke-pasture-soil-ploughing-and-sediment-loss
kind: record
repository: CultureBotAI/HabitatMech
title: Pasture soil moisture at ploughing and sediment losses from North Wyke fields
started_at: '2026-12-17T05:21:46.787631Z'
finished_at: '2026-12-17T05:23:38.341385Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked field names and the timing of both operations in Table
    1, the runoff comparison in Figure 2, and the paired yield and soil water observations
    in Tables 2 and 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Suspended sediment concentrations rose after ploughing and reseeding at North
  Wyke. In two fields with repeated operations, the wetter autumn ploughing was followed
  by a greater annualized sediment yield than the earlier summer ploughing.
source:
  git_revision: af96e96db18e998f0fb1d65edf2a7bd6fc1c4ff2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: 490778a427cb4bf8b10545c40607067b5d2a821e68f58cd22e0c5439a91bc036
    role: target
  - path: reviews/structured/20261217T001551Z-otago-pasture-soil-earthworm-infiltration/review.yaml
    sha256: 3495cf9ced56b043d5c74d5c36dd9a6abb7334678210de7330748942b9bf4d09
    role: context
targets:
- target_id: ENVO:00005773
  label: pasture soil
  path: data/habitats/terrestrial/pasture_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
scope:
  description: Renovation of improved grazing pasture on slowly permeable soils at
    North Wyke, Devon, England, during 2012–2019.
  selection: The experimental fields carried grazed pasture. The source documents
    the texture, pasture management, soil water content at ploughing, and sediment
    delivered to monitored outlets.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005773
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture_soil.yaml
  locator: Native identity and source attestation
  summary: The experimental fields carried grazed pasture. The source documents the
    texture, pasture management, soil water content at ploughing, and sediment delivered
    to monitored outlets.
  snapshot_sha256: 490778a427cb4bf8b10545c40607067b5d2a821e68f58cd22e0c5439a91bc036
  accessed_at: '2026-12-17T05:23:38.341385Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2020.104746
  locator: Study site and Table 1, ten drained pasture catchments
  summary: Pulley and Collins monitored ten ploughed and reseeded grazing-pasture
    catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich
    subsoil. Outlet flumes recorded runoff and suspended sediment before and after
    field operations.
  snapshot_sha256: 6287cb64f0f7f20159fb0969a69fcade86df1377a2fa861c953543f3266460d6
  accessed_at: '2026-12-17T05:23:38.341385Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2020.104746
  locator: Results section 3.1 and Figure 2, concentration at a given flow rate
  summary: For a given runoff rate, suspended sediment concentrations increased in
    each of the ten catchments in the post-plough period through the following March.
    The size of the increase differed among fields.
  snapshot_sha256: 6287cb64f0f7f20159fb0969a69fcade86df1377a2fa861c953543f3266460d6
  accessed_at: '2026-12-17T05:23:38.341385Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2020.104746
  locator: Tables 1 and 3, flumes 14 and 15 and volumetric moisture on the plough
    date
  summary: Longlands North and Longlands East were each ploughed twice. Soil water
    contents on the July 2013 plough date were 19.3% and 31.0% by volume. In autumn
    2017 the respective values were 37.0% and 37.2%. The two fields were ploughed
    in September and October, respectively.
  snapshot_sha256: 6287cb64f0f7f20159fb0969a69fcade86df1377a2fa861c953543f3266460d6
  accessed_at: '2026-12-17T05:23:38.341385Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2020.104746
  locator: Table 2, flumes 14 and 15, annualized yields and rainfall after each operation
  summary: Annualized post-plough sediment yield in Longlands North rose from 0.72
    t ha⁻¹ yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands
    East it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017
    was lower than in 2013 at both outlets.
  snapshot_sha256: 6287cb64f0f7f20159fb0969a69fcade86df1377a2fa861c953543f3266460d6
  accessed_at: '2026-12-17T05:23:38.341385Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/north-wyke-pasture-soil-ploughing-and-sediment-loss/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/north-wyke-pasture-soil-ploughing-and-sediment-loss/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/north-wyke-pasture-soil-ploughing-and-sediment-loss/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Pasture ploughing and soil sediment exported in edge-of-field runoff
  outcome: supported
  summary: Pulley and Collins monitored ten ploughed and reseeded grazing-pasture
    catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich
    subsoil. Outlet flumes recorded runoff and suspended sediment before and after
    field operations. For a given runoff rate, suspended sediment concentrations increased
    in each of the ten catchments in the post-plough period through the following
    March. The size of the increase differed among fields. Longlands North and Longlands
    East were each ploughed twice. Soil water contents on the July 2013 plough date
    were 19.3% and 31.0% by volume. In autumn 2017 the respective values were 37.0%
    and 37.2%. The two fields were ploughed in September and October, respectively.
    Annualized post-plough sediment yield in Longlands North rose from 0.72 t ha⁻¹
    yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands East
    it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017 was
    lower than in 2013 at both outlets.
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: north-wyke-pasture-soil-ploughing-and-sediment-loss
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field monitoring links pasture renovation to higher suspended sediment in
    runoff
  description: Pulley and Collins monitored ten ploughed and reseeded grazing-pasture
    catchments at North Wyke in Devon. Slowly draining clay-loam topsoil overlay clay-rich
    subsoil. Outlet flumes recorded runoff and suspended sediment before and after
    field operations. For a given runoff rate, suspended sediment concentrations increased
    in each of the ten catchments in the post-plough period through the following
    March. The size of the increase differed among fields. Longlands North and Longlands
    East were each ploughed twice. Soil water contents on the July 2013 plough date
    were 19.3% and 31.0% by volume. In autumn 2017 the respective values were 37.0%
    and 37.2%. The two fields were ploughed in September and October, respectively.
    Annualized post-plough sediment yield in Longlands North rose from 0.72 t ha⁻¹
    yr⁻¹ after the 2013 operation to 2.57 after the 2017 operation. In Longlands East
    it rose from 0.73 to 3.13 in the same units. Post-plough rainfall in 2017 was
    lower than in 2013 at both outlets.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the outlet concentrations and the annualized yield comparisons
    in the two repeatedly ploughed catchments.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve catchment identity and the dates, volumetric water contents and annualized
    yield units in each comparison.
  - Keep sediment concentration at a given runoff rate distinct from annualized sediment
    yield.
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
limitations:
- The repeated operations occurred in different years and seasons. Soil water content,
  weather and the opportunity for vegetation to recover covaried.
- The flumes measured sediment exported from each monitored catchment. Soil detachment
  and gross erosion elsewhere in the field were not measured separately.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T001551Z-otago-pasture-soil-earthworm-infiltration
  relationship: The earlier assessment concerned soil hydrology and earthworm activity
    in Otago. The English farm study independently examined how ploughing and reseeding
    related to water content and sediment loss.
```
