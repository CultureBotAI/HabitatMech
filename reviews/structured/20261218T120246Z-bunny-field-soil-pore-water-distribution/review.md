# Pore-water occupancy during drainage of field soil at Bunny

- Review: 20261218T120246Z-bunny-field-soil-pore-water-distribution
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:58:57.014492Z
- Finished UTC: 2026-12-18T12:02:46.733082Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Tomography of repeatedly drained field cores demonstrated how soil water occupied and vacated connected regions. The study distinguished resolved water volume from total pore volume and compared two field textures.

## Scope And Provenance

The affected edge describes water distribution in the soil pore network. The separate downstream dispersal edge describes movement of microbial cells.

Selection: The eight-edge soil synthesis separately describes pore structure, water distribution and microbial movement. Its water-distribution edge has review evidence and the earlier Michigan litter-water measurement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d63bd9c13025aadeacc89a998f8fb578b9ea7906.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Water and air distribution measured in repeatedly drained surface-soil cores

evidence: supported. Targets: ENVO:00001998.

Four intact surface cores per soil were collected at Bunny, Nottinghamshire, from the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter cores were saturated and successively drained to more negative matric potentials. At seven settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17 µm voxel size. The 42 scans of sieved soil were a separate comparison. Individual pore characterization used the field-structured cores. Tracy et al., Methods §§2.1–2.3 and Results §3.2, Figures 6–7. Across seven matric potentials in eight field-structured surface-soil cores from Bunny, X-ray scans mapped connected regions of water and air. A single connected region typically held more than 50% of the resolved pore water. At saturation, air occupied about 6% of the total resolved pore space. As matric potential fell to −75 kPa, water-filled volume decreased and air-filled volume increased (P &lt; 0.001). At −75 kPa, the clay loam had 104 air-filled regions/mm³ and the sandy soil had 55/mm³ (P &lt; 0.05). The researchers varied matric potential and observed two existing soil structures. The texture contrast was not a randomized manipulation of pore architecture. Structures smaller than the imaging resolution were unresolved and segmentation could introduce thin apparent films. Hydraulic conductivity under unsaturated conditions was calculated separately. The scans did not track cells or their movement.

## Findings

### F1: The pore-water edge combines a physical distribution with a downstream microbial response

minor / open / confirmed; issue key: bunny-field-soil-pore-water-distribution.

The affected edge describes water distribution in the soil pore network. The separate downstream dispersal edge describes movement of microbial cells. Tomography of repeatedly drained field cores demonstrated how soil water occupied and vacated connected regions. The study distinguished resolved water volume from total pore volume and compared two field textures.

## Recommended Actions And Acceptance Checks

### ACT1

Describe the physical pore-water relationship with its imaged field-core evidence; retain the separate microbial movement edge.

- Change only the physical edge description and append the original soil study.
- Verify the two pore-space denominators, texture-specific counts, sampled field units and measured versus modeled quantities.
- Preserve all previous evidence and every other edge, graph, source attestation and event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; First graph, soil_pores_structure_aqueous_phase | supports | The affected edge describes water distribution in the soil pore network. The separate downstream dispersal edge describes movement of microbial cells. |
| E2 | reviews/structured/20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration/review.yaml; Previous independent source additions and synthesis scope | supports | All previous evidence, including the Hannover aggregate disruption item and the Kellogg residue-water item, remains independently scoped. |
| E3 | DOI:10.1002/2014WR016020; Tracy et al. (2015), Methods §§2.1–2.3, Results §3.2 and Figures 6–7 | supports | Tracy et al., Methods §§2.1–2.3 and Results §3.2, Figures 6–7. Across seven matric potentials in eight field-structured surface-soil cores from Bunny, X-ray scans mapped connected regions of water and air. A single connected region typically held more than 50% of the resolved pore water. At saturation, air occupied about 6% of the total resolved pore space. As matric potential fell to −75 kPa, water-filled volume decreased and air-filled volume increased (P &lt; 0.001). At −75 kPa, the clay loam had 104 air-filled regions/mm³ and the sandy soil had 55/mm³ (P &lt; 0.05). Four intact surface cores per soil were collected at Bunny, Nottinghamshire, from the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter cores were saturated and successively drained to more negative matric potentials. At seven settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17 µm voxel size. The 42 scans of sieved soil were a separate comparison. Individual pore characterization used the field-structured cores. |

## Limits And Additional Notes

- The researchers varied matric potential and observed two existing soil structures. The texture contrast was not a randomized manipulation of pore architecture. Structures smaller than the imaging resolution were unresolved and segmentation could introduce thin apparent films. Hydraulic conductivity under unsaturated conditions was calculated separately. The scans did not track cells or their movement.
- Four intact surface cores per soil were collected at Bunny, Nottinghamshire, from the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter cores were saturated and successively drained to more negative matric potentials. At seven settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17 µm voxel size. The 42 scans of sieved soil were a separate comparison. Individual pore characterization used the field-structured cores.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T120246Z-bunny-field-soil-pore-water-distribution
kind: record
repository: CultureBotAI/HabitatMech
title: Pore-water occupancy during drainage of field soil at Bunny
started_at: '2026-12-18T11:58:57.014492Z'
finished_at: '2026-12-18T12:02:46.733082Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the distinction between the 56 field-core
    scans and the 42 sieved-soil scans. They independently confirmed that the >50%
    figure uses the resolved water volume as its denominator and the ~6% figure uses
    total resolved pore space.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Tomography of repeatedly drained field cores demonstrated how soil water
  occupied and vacated connected regions. The study distinguished resolved water volume
  from total pore volume and compared two field textures.
source:
  git_revision: d63bd9c13025aadeacc89a998f8fb578b9ea7906
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: ca15d332b098ca604cb5e5268414160461923b8f28869eb1dc8f6bee2f552b4a
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration/review.yaml
    sha256: a29715e9faa17eff390c0013883baa40927b484b14f7d6fdbd26b51c8aa7ef6f
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: The affected edge describes water distribution in the soil pore network.
    The separate downstream dispersal edge describes movement of microbial cells.
  selection: The eight-edge soil synthesis separately describes pore structure, water
    distribution and microbial movement. Its water-distribution edge has review evidence
    and the earlier Michigan litter-water measurement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: First graph, soil_pores_structure_aqueous_phase
  summary: The affected edge describes water distribution in the soil pore network.
    The separate downstream dispersal edge describes movement of microbial cells.
  snapshot_sha256: 8bab4550c84e3cca02066ec2b6209e9f36faed5df5bcbd9351a4ddeab7a75bad
  accessed_at: '2026-12-18T12:02:46.733082Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration/review.yaml
  locator: Previous independent source additions and synthesis scope
  summary: All previous evidence, including the Hannover aggregate disruption item
    and the Kellogg residue-water item, remains independently scoped.
  snapshot_sha256: a29715e9faa17eff390c0013883baa40927b484b14f7d6fdbd26b51c8aa7ef6f
  accessed_at: '2026-12-18T12:02:46.733082Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1002/2014WR016020
  locator: Tracy et al. (2015), Methods §§2.1–2.3, Results §3.2 and Figures 6–7
  summary: Tracy et al., Methods §§2.1–2.3 and Results §3.2, Figures 6–7. Across seven
    matric potentials in eight field-structured surface-soil cores from Bunny, X-ray
    scans mapped connected regions of water and air. A single connected region typically
    held more than 50% of the resolved pore water. At saturation, air occupied about
    6% of the total resolved pore space. As matric potential fell to −75 kPa, water-filled
    volume decreased and air-filled volume increased (P < 0.001). At −75 kPa, the
    clay loam had 104 air-filled regions/mm³ and the sandy soil had 55/mm³ (P < 0.05).
    Four intact surface cores per soil were collected at Bunny, Nottinghamshire, from
    the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter cores
    were saturated and successively drained to more negative matric potentials. At
    seven settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17 µm
    voxel size. The 42 scans of sieved soil were a separate comparison. Individual
    pore characterization used the field-structured cores.
  snapshot_sha256: 030f9cd7af9f17eb3861b7244ab4996d74028637b1ff5d9bc1da9d1174fa5036
  accessed_at: '2026-12-18T12:02:46.733082Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bunny-field-soil-pore-water-distribution/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bunny-field-soil-pore-water-distribution/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bunny-field-soil-pore-water-distribution/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water and air distribution measured in repeatedly drained surface-soil cores
  outcome: supported
  summary: Four intact surface cores per soil were collected at Bunny, Nottinghamshire,
    from the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter
    cores were saturated and successively drained to more negative matric potentials.
    At seven settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17
    µm voxel size. The 42 scans of sieved soil were a separate comparison. Individual
    pore characterization used the field-structured cores. Tracy et al., Methods §§2.1–2.3
    and Results §3.2, Figures 6–7. Across seven matric potentials in eight field-structured
    surface-soil cores from Bunny, X-ray scans mapped connected regions of water and
    air. A single connected region typically held more than 50% of the resolved pore
    water. At saturation, air occupied about 6% of the total resolved pore space.
    As matric potential fell to −75 kPa, water-filled volume decreased and air-filled
    volume increased (P < 0.001). At −75 kPa, the clay loam had 104 air-filled regions/mm³
    and the sandy soil had 55/mm³ (P < 0.05). The researchers varied matric potential
    and observed two existing soil structures. The texture contrast was not a randomized
    manipulation of pore architecture. Structures smaller than the imaging resolution
    were unresolved and segmentation could introduce thin apparent films. Hydraulic
    conductivity under unsaturated conditions was calculated separately. The scans
    did not track cells or their movement.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: bunny-field-soil-pore-water-distribution
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The pore-water edge combines a physical distribution with a downstream microbial
    response
  description: The affected edge describes water distribution in the soil pore network.
    The separate downstream dispersal edge describes movement of microbial cells.
    Tomography of repeatedly drained field cores demonstrated how soil water occupied
    and vacated connected regions. The study distinguished resolved water volume from
    total pore volume and compared two field textures.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Describe the physical pore-water relationship with its imaged field-core
    evidence; retain the separate microbial movement edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Change only the physical edge description and append the original soil study.
  - Verify the two pore-space denominators, texture-specific counts, sampled field
    units and measured versus modeled quantities.
  - Preserve all previous evidence and every other edge, graph, source attestation
    and event.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- The researchers varied matric potential and observed two existing soil structures.
  The texture contrast was not a randomized manipulation of pore architecture. Structures
  smaller than the imaging resolution were unresolved and segmentation could introduce
  thin apparent films. Hydraulic conductivity under unsaturated conditions was calculated
  separately. The scans did not track cells or their movement.
- Four intact surface cores per soil were collected at Bunny, Nottinghamshire, from
  the Newport and Worcester soil series. The eight 10-mm-high, 10-mm-diameter cores
  were saturated and successively drained to more negative matric potentials. At seven
  settings from 0 to −75 kPa, 56 scans tracked the field cores at 10.17 µm voxel size.
  The 42 scans of sieved soil were a separate comparison. Individual pore characterization
  used the field-structured cores.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration
  relationship: The Hannover study tested aggregate disruption and carbon mineralization
    on a different synthesis edge.
```
