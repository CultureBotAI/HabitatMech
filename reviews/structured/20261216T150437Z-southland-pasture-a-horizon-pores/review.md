# Pore volume and permeability of the pasture A horizon under contrasting winter sheep grazing in Southland

- Review: 20261216T150437Z-southland-pasture-a-horizon-pores
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:03:39.031026Z
- Finished UTC: 2026-12-16T15:04:37.950715Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On three Southland farms, 5–10 cm A-horizon cores from paddocks with a history of intensive winter sheep grazing had lower macroporosity, air permeability and saturated hydraulic conductivity than those from paired paddocks with less intensive winter grazing. Grazing history was observed in existing paddocks.

## Scope And Provenance

The 5–10 cm A horizon of Pukemutu silt loam in matched sheep paddocks on three farms near Winton.

Selection: The GOLD 8080 pasture A horizon/topsoil path and native definition specify the A horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the A horizon explicitly identified in the original. This field example is independent of the GOLD source and adds no members or count to its attestation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ed11bccaa8 | data/habitats/terrestrial/pasture_soil_a_horizon.yaml | generated | pasture soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |

## Scientific And Domain Assessments

### Southland pasture A-horizon pore volume and transmission of air and water

evidence: supported. Targets: habitatmech:GOLD.ed11bccaa8.

Greenwood and McNamara surveyed three farms on Pukemutu silt loam near Winton, Southland, New Zealand. On each farm they selected two sheep paddocks with contrasting winter grazing histories. The intensive paddock carried 800–2,000 sheep/ha for one to three days each winter. The comparison paddock had a history of less intensive winter grazing. The authors describe the upper 20–25 cm as the A horizon. The selected measurements used intact cores from 5–10 cm, sampled in triplicate at each site during the study in the springs of 1990 and 1991. At 5–10 cm in the Pukemutu A horizon, pores larger than 30 µm occupied about 7% of soil volume in intensively grazed paddocks and 13% in less intensively grazed paddocks. These approximate values are the open and filled squares, respectively, in Fig. 3. The study paired the two paddocks within each of three farms. In the 5–10 cm Pukemutu cores, geometric mean air permeability was approximately 1.5 × 10⁻¹³ m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive winter grazing. These are approximate readings of the open and filled squares on the logarithmic axis in Fig. 4. The 5–10 cm Pukemutu cores had geometric mean saturated hydraulic conductivity of approximately 1–2 × 10⁻⁶ m/s under intensive winter grazing and 2 × 10⁻⁵ m/s under less intensive winter grazing. These are approximate readings from the upper-left panel of Fig. 5, which reports measurements on recovered soil cores.

## Findings

### F1: Paired Southland pasture paddocks supply independent field evidence for A-horizon physical properties

minor / open / confirmed; issue key: southland-pasture-a-horizon-pores.

Greenwood and McNamara surveyed three farms on Pukemutu silt loam near Winton, Southland, New Zealand. On each farm they selected two sheep paddocks with contrasting winter grazing histories. The intensive paddock carried 800–2,000 sheep/ha for one to three days each winter. The comparison paddock had a history of less intensive winter grazing. The authors describe the upper 20–25 cm as the A horizon. The selected measurements used intact cores from 5–10 cm, sampled in triplicate at each site during the study in the springs of 1990 and 1991. At 5–10 cm in the Pukemutu A horizon, pores larger than 30 µm occupied about 7% of soil volume in intensively grazed paddocks and 13% in less intensively grazed paddocks. These approximate values are the open and filled squares, respectively, in Fig. 3. The study paired the two paddocks within each of three farms. In the 5–10 cm Pukemutu cores, geometric mean air permeability was approximately 1.5 × 10⁻¹³ m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive winter grazing. These are approximate readings of the open and filled squares on the logarithmic axis in Fig. 4. The 5–10 cm Pukemutu cores had geometric mean saturated hydraulic conductivity of approximately 1–2 × 10⁻⁶ m/s under intensive winter grazing and 2 × 10⁻⁵ m/s under less intensive winter grazing. These are approximate readings from the upper-left panel of Fig. 5, which reports measurements on recovered soil cores.

## Recommended Actions And Acceptance Checks

### ACT1

Append the matched Pukemutu pasture A-horizon field comparison and its three core measurements.

- Check that the paper explicitly identifies the depth of the A horizon and places the 5–10 cm samples inside it.
- Match the Pukemutu intensive and lax symbols, core depth, and figure-specific units for pore volume, air permeability, and saturated hydraulic conductivity.
- Keep farm pairs and triplicate cores distinct and retain earlier Moorepark evidence and F27 disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture_soil_a_horizon.yaml; Native identity and source attestation | supports | The GOLD 8080 pasture A horizon/topsoil path and native definition specify the A horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the A horizon explicitly identified in the original. This field example is independent of the GOLD source and adds no members or count to its attestation. |
| E2 | https://doi.org/10.33584/jnzg.1992.54.2054; Greenwood and McNamara (1992), pp. 71–73, Methods and Results. Farm selection, site management, core intervals, and A horizon depth. | supports | Greenwood and McNamara surveyed three farms on Pukemutu silt loam near Winton, Southland, New Zealand. On each farm they selected two sheep paddocks with contrasting winter grazing histories. The intensive paddock carried 800–2,000 sheep/ha for one to three days each winter. The comparison paddock had a history of less intensive winter grazing. The authors describe the upper 20–25 cm as the A horizon. The selected measurements used intact cores from 5–10 cm, sampled in triplicate at each site during the study in the springs of 1990 and 1991. |
| E3 | https://doi.org/10.33584/jnzg.1992.54.2054; Figure 3, Pukemutu squares in the 5–10 cm interval. Original printed page 73. | supports | At 5–10 cm in the Pukemutu A horizon, pores larger than 30 µm occupied about 7% of soil volume in intensively grazed paddocks and 13% in less intensively grazed paddocks. These approximate values are the open and filled squares, respectively, in Fig. 3. The study paired the two paddocks within each of three farms. |
| E4 | https://doi.org/10.33584/jnzg.1992.54.2054; Figure 4, same Pukemutu interval, log-scaled air permeability. | supports | In the 5–10 cm Pukemutu cores, geometric mean air permeability was approximately 1.5 × 10⁻¹³ m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive winter grazing. These are approximate readings of the open and filled squares on the logarithmic axis in Fig. 4. |
| E5 | https://doi.org/10.33584/jnzg.1992.54.2054; Figure 5, Pukemutu upper-left saturated-conductivity panel, 5–10 cm. | supports | The 5–10 cm Pukemutu cores had geometric mean saturated hydraulic conductivity of approximately 1–2 × 10⁻⁶ m/s under intensive winter grazing and 2 × 10⁻⁵ m/s under less intensive winter grazing. These are approximate readings from the upper-left panel of Fig. 5, which reports measurements on recovered soil cores. |

## Limits And Additional Notes

- The unit of comparison is the paired intensive and less intensive paddock on each of three preselected farms, with a history of contrasting sheep management. The study did not randomly assign sheep stocking densities. Antecedent conditions and other paddock differences could contribute to the observed contrasts.
- The original included an additional group of three farms on Waikiwi silt loam near Woodlands. The graph uses only the Pukemutu group at 5–10 cm. Three cores per depth and site provide within-paddock subsampling. The paper dates its study to spring 1990 and spring 1991 and does not assign the selected farms or plotted values to individual years.
- The figures use a depth coordinate near 7.5 cm for the 5–10 cm interval. Macroporosity is a percentage of total soil volume. Air permeability is in m², and saturated hydraulic conductivity in m/s. Log-axis point estimates are approximate. The plots use triangles for marked same-depth comparisons at P≤0.05. They do not give confidence limits for these means.
- The permeability and conductivity refer to measured properties of intact cores. Whole-paddock infiltration, storm runoff and oxygen status were not measured in these comparisons. Distinct flow paths and the causal contribution of hoof traffic were not isolated.
- The GOLD 8080 pasture A horizon/topsoil path and native definition specify the A horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the A horizon explicitly identified in the original. This field example is independent of the GOLD source and adds no members or count to its attestation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T150437Z-southland-pasture-a-horizon-pores
kind: record
repository: CultureBotAI/HabitatMech
title: Pore volume and permeability of the pasture A horizon under contrasting winter
  sheep grazing in Southland
started_at: '2026-12-16T15:03:39.031026Z'
finished_at: '2026-12-16T15:04:37.950715Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher facsimile, matched the original open and
    filled symbols against the Methods and figure captions, and compared independent
    estimates of all three core measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On three Southland farms, 5–10 cm A-horizon cores from paddocks with a history
  of intensive winter sheep grazing had lower macroporosity, air permeability and
  saturated hydraulic conductivity than those from paired paddocks with less intensive
  winter grazing. Grazing history was observed in existing paddocks.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
    sha256: 5a204ef9f10dd38c04b25b6a711b832011ec2eef69f7d39be341cac48eedc5e4
    role: target
  - path: reviews/structured/20261211T154027Z-pasture-a-horizon-moisture-experiment/review.yaml
    sha256: 9e50b8f76cac22d1d6a1f0425474c47f04b36af601762d037ab8877e13fa691f
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.ed11bccaa8
  label: pasture soil A horizon
  path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: The 5–10 cm A horizon of Pukemutu silt loam in matched sheep paddocks
    on three farms near Winton.
  selection: The GOLD 8080 pasture A horizon/topsoil path and native definition specify
    the A horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the
    A horizon explicitly identified in the original. This field example is independent
    of the GOLD source and adds no members or count to its attestation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ed11bccaa8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  locator: Native identity and source attestation
  summary: The GOLD 8080 pasture A horizon/topsoil path and native definition specify
    the A horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the
    A horizon explicitly identified in the original. This field example is independent
    of the GOLD source and adds no members or count to its attestation.
  snapshot_sha256: 5a204ef9f10dd38c04b25b6a711b832011ec2eef69f7d39be341cac48eedc5e4
  accessed_at: '2026-12-16T15:04:37.950715Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1992.54.2054
  locator: Greenwood and McNamara (1992), pp. 71–73, Methods and Results. Farm selection,
    site management, core intervals, and A horizon depth.
  summary: Greenwood and McNamara surveyed three farms on Pukemutu silt loam near
    Winton, Southland, New Zealand. On each farm they selected two sheep paddocks
    with contrasting winter grazing histories. The intensive paddock carried 800–2,000
    sheep/ha for one to three days each winter. The comparison paddock had a history
    of less intensive winter grazing. The authors describe the upper 20–25 cm as the
    A horizon. The selected measurements used intact cores from 5–10 cm, sampled in
    triplicate at each site during the study in the springs of 1990 and 1991.
  snapshot_sha256: 4c0fae139267bdb7aecbb59f11c395bfabe37630bec663e9c7a9eaed50da352e
  accessed_at: '2026-12-16T15:04:37.950715Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1992.54.2054
  locator: Figure 3, Pukemutu squares in the 5–10 cm interval. Original printed page
    73.
  summary: At 5–10 cm in the Pukemutu A horizon, pores larger than 30 µm occupied
    about 7% of soil volume in intensively grazed paddocks and 13% in less intensively
    grazed paddocks. These approximate values are the open and filled squares, respectively,
    in Fig. 3. The study paired the two paddocks within each of three farms.
  snapshot_sha256: 8411be2c01fbdcf5dc4ef76f58b0630227641b93d5879af4579a75b6718992ff
  accessed_at: '2026-12-16T15:04:37.950715Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1992.54.2054
  locator: Figure 4, same Pukemutu interval, log-scaled air permeability.
  summary: In the 5–10 cm Pukemutu cores, geometric mean air permeability was approximately
    1.5 × 10⁻¹³ m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive
    winter grazing. These are approximate readings of the open and filled squares
    on the logarithmic axis in Fig. 4.
  snapshot_sha256: 8411be2c01fbdcf5dc4ef76f58b0630227641b93d5879af4579a75b6718992ff
  accessed_at: '2026-12-16T15:04:37.950715Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1992.54.2054
  locator: Figure 5, Pukemutu upper-left saturated-conductivity panel, 5–10 cm.
  summary: The 5–10 cm Pukemutu cores had geometric mean saturated hydraulic conductivity
    of approximately 1–2 × 10⁻⁶ m/s under intensive winter grazing and 2 × 10⁻⁵ m/s
    under less intensive winter grazing. These are approximate readings from the upper-left
    panel of Fig. 5, which reports measurements on recovered soil cores.
  snapshot_sha256: 8411be2c01fbdcf5dc4ef76f58b0630227641b93d5879af4579a75b6718992ff
  accessed_at: '2026-12-16T15:04:37.950715Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/southland-pasture-a-horizon-pores/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/southland-pasture-a-horizon-pores/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/southland-pasture-a-horizon-pores/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Southland pasture A-horizon pore volume and transmission of air and water
  outcome: supported
  summary: Greenwood and McNamara surveyed three farms on Pukemutu silt loam near
    Winton, Southland, New Zealand. On each farm they selected two sheep paddocks
    with contrasting winter grazing histories. The intensive paddock carried 800–2,000
    sheep/ha for one to three days each winter. The comparison paddock had a history
    of less intensive winter grazing. The authors describe the upper 20–25 cm as the
    A horizon. The selected measurements used intact cores from 5–10 cm, sampled in
    triplicate at each site during the study in the springs of 1990 and 1991. At 5–10
    cm in the Pukemutu A horizon, pores larger than 30 µm occupied about 7% of soil
    volume in intensively grazed paddocks and 13% in less intensively grazed paddocks.
    These approximate values are the open and filled squares, respectively, in Fig.
    3. The study paired the two paddocks within each of three farms. In the 5–10 cm
    Pukemutu cores, geometric mean air permeability was approximately 1.5 × 10⁻¹³
    m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive winter
    grazing. These are approximate readings of the open and filled squares on the
    logarithmic axis in Fig. 4. The 5–10 cm Pukemutu cores had geometric mean saturated
    hydraulic conductivity of approximately 1–2 × 10⁻⁶ m/s under intensive winter
    grazing and 2 × 10⁻⁵ m/s under less intensive winter grazing. These are approximate
    readings from the upper-left panel of Fig. 5, which reports measurements on recovered
    soil cores.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: southland-pasture-a-horizon-pores
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired Southland pasture paddocks supply independent field evidence for A-horizon
    physical properties
  description: Greenwood and McNamara surveyed three farms on Pukemutu silt loam near
    Winton, Southland, New Zealand. On each farm they selected two sheep paddocks
    with contrasting winter grazing histories. The intensive paddock carried 800–2,000
    sheep/ha for one to three days each winter. The comparison paddock had a history
    of less intensive winter grazing. The authors describe the upper 20–25 cm as the
    A horizon. The selected measurements used intact cores from 5–10 cm, sampled in
    triplicate at each site during the study in the springs of 1990 and 1991. At 5–10
    cm in the Pukemutu A horizon, pores larger than 30 µm occupied about 7% of soil
    volume in intensively grazed paddocks and 13% in less intensively grazed paddocks.
    These approximate values are the open and filled squares, respectively, in Fig.
    3. The study paired the two paddocks within each of three farms. In the 5–10 cm
    Pukemutu cores, geometric mean air permeability was approximately 1.5 × 10⁻¹³
    m² under intensive winter grazing and 9 × 10⁻¹² m² under less intensive winter
    grazing. These are approximate readings of the open and filled squares on the
    logarithmic axis in Fig. 4. The 5–10 cm Pukemutu cores had geometric mean saturated
    hydraulic conductivity of approximately 1–2 × 10⁻⁶ m/s under intensive winter
    grazing and 2 × 10⁻⁵ m/s under less intensive winter grazing. These are approximate
    readings from the upper-left panel of Fig. 5, which reports measurements on recovered
    soil cores.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the matched Pukemutu pasture A-horizon field comparison and
    its three core measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Check that the paper explicitly identifies the depth of the A horizon and places
    the 5–10 cm samples inside it.
  - Match the Pukemutu intensive and lax symbols, core depth, and figure-specific
    units for pore volume, air permeability, and saturated hydraulic conductivity.
  - Keep farm pairs and triplicate cores distinct and retain earlier Moorepark evidence
    and F27 disposition.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The unit of comparison is the paired intensive and less intensive paddock on each
  of three preselected farms, with a history of contrasting sheep management. The
  study did not randomly assign sheep stocking densities. Antecedent conditions and
  other paddock differences could contribute to the observed contrasts.
- The original included an additional group of three farms on Waikiwi silt loam near
  Woodlands. The graph uses only the Pukemutu group at 5–10 cm. Three cores per depth
  and site provide within-paddock subsampling. The paper dates its study to spring
  1990 and spring 1991 and does not assign the selected farms or plotted values to
  individual years.
- The figures use a depth coordinate near 7.5 cm for the 5–10 cm interval. Macroporosity
  is a percentage of total soil volume. Air permeability is in m², and saturated hydraulic
  conductivity in m/s. Log-axis point estimates are approximate. The plots use triangles
  for marked same-depth comparisons at P≤0.05. They do not give confidence limits
  for these means.
- The permeability and conductivity refer to measured properties of intact cores.
  Whole-paddock infiltration, storm runoff and oxygen status were not measured in
  these comparisons. Distinct flow paths and the causal contribution of hoof traffic
  were not isolated.
- The GOLD 8080 pasture A horizon/topsoil path and native definition specify the A
  horizon of a pasture soil profile. Pukemutu 5–10 cm is wholly within the A horizon
  explicitly identified in the original. This field example is independent of the
  GOLD source and adds no members or count to its attestation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The earlier review and F27 follow-up establish the Moorepark repacked-pasture-soil
    moisture and nitrogen gas study. This independent Southland field comparison preserves
    that graph, the earlier finding disposition, and the native source attestation
    and mapping.
```
