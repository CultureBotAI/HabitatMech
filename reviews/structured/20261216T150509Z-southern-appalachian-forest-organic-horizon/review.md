# Loss of surface organic-horizon mass, carbon and nitrogen following understory burning

- Review: 20261216T150509Z-southern-appalachian-forest-organic-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:04:16.645864Z
- Finished UTC: 2026-12-16T15:05:09.507037Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Understory burning in southern Appalachian oak–pine forest reduced dry mass and estimated carbon and nitrogen stocks in the surface Oi horizon. Adjacent subplots were sampled one week before and one week after the burn.

## Scope And Provenance

Area-based organic matter, carbon and nitrogen in the directly sampled Oi subhorizon at the forest-floor surface.

Selection: The GOLD source path places this forest soil in the organic layer. The original field study explicitly separated the Oi subhorizon from the deeper fermentation and humus layers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.037e9fd186 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml | generated | forest soil organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |

## Scientific And Domain Assessments

### Oi-layer dry mass and element stocks following an understory burn

evidence: supported. Targets: habitatmech:GOLD.037e9fd186.

Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor subplots one week before and one week after understory burning in mixed oak–pine stands in the Conasauga River watershed. Mean dry mass of the Oi layer fell from 6,028 to 1,833 kg/ha. Table 1 reports the before–after decrease as significant at the study threshold of P &lt; 0.1. The estimated Oi carbon pool fell from 3,105 to 901 kg C/ha, using the litter mass and measured carbon content. Table 2 marks this decrease significant at P &lt; 0.1. The estimated Oi nitrogen pool fell from 58.1 to 15.1 kg N/ha, using the litter mass and measured nitrogen content. Table 2 marks this decrease significant at P &lt; 0.1.

## Findings

### F1: A forest underburn study measured loss of mass, carbon and nitrogen from the surface Oi layer

minor / open / confirmed; issue key: southern-appalachian-forest-organic-horizon.

Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor subplots one week before and one week after understory burning in mixed oak–pine stands in the Conasauga River watershed. Mean dry mass of the Oi layer fell from 6,028 to 1,833 kg/ha. Table 1 reports the before–after decrease as significant at the study threshold of P &lt; 0.1. The estimated Oi carbon pool fell from 3,105 to 901 kg C/ha, using the litter mass and measured carbon content. Table 2 marks this decrease significant at P &lt; 0.1. The estimated Oi nitrogen pool fell from 58.1 to 15.1 kg N/ha, using the litter mass and measured nitrogen content. Table 2 marks this decrease significant at P &lt; 0.1.

## Recommended Actions And Acceptance Checks

### ACT1

Append the three Oi-layer responses while retaining the Swedish trenching experiment.

- Preserve the prior root-disruption graph.
- Keep C and N as area-based pools.
- Label the one-week comparison and the authors’ significance threshold.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml; Native identity and source attestation | supports | The GOLD source path places this forest soil in the organic layer. The original field study explicitly separated the Oi subhorizon from the deeper fermentation and humus layers. |
| E2 | https://doi.org/10.1016/j.foreco.2003.10.021; Methods section 2.4, forest-floor sampling one week before and after burning. | supports | Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor subplots one week before and one week after understory burning in mixed oak–pine stands in the Conasauga River watershed. |
| E3 | https://doi.org/10.1016/j.foreco.2003.10.021; Table 1, Litter (Oi) row, pre-burn and post-burn dry mass in kg/ha. | supports | Mean dry mass of the Oi layer fell from 6,028 to 1,833 kg/ha. Table 1 reports the before–after decrease as significant at the study threshold of P &lt; 0.1. |
| E4 | https://doi.org/10.1016/j.foreco.2003.10.021; Table 2, Litter (Oi) row, carbon stock per hectare. | supports | The estimated Oi carbon pool fell from 3,105 to 901 kg C/ha, using the litter mass and measured carbon content. Table 2 marks this decrease significant at P &lt; 0.1. |
| E5 | https://doi.org/10.1016/j.foreco.2003.10.021; Table 2, Litter (Oi) row, nitrogen stock per hectare. | supports | The estimated Oi nitrogen pool fell from 58.1 to 15.1 kg N/ha, using the litter mass and measured nitrogen content. Table 2 marks this decrease significant at P &lt; 0.1. |

## Limits And Additional Notes

- In the combined Oe and Oa layers the authors estimated post-burn mass using a temperature-based model. Their nonsignificant change there does not provide a direct measurement of deeper mass loss.
- The measured change in the Oi nutrient pool does not establish how much left the site in gases, runoff or particulate matter.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T150509Z-southern-appalachian-forest-organic-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Loss of surface organic-horizon mass, carbon and nitrogen following understory
  burning
started_at: '2026-12-16T15:04:16.645864Z'
finished_at: '2026-12-16T15:05:09.507037Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read section 2.4 and Tables 1–2 in the Forest Service copy of
    the original article. Verified the DOI and title against the publisher metadata,
    the pre/post means, significance threshold and the distinction between direct
    and model-based mass estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Understory burning in southern Appalachian oak–pine forest reduced dry mass
  and estimated carbon and nitrogen stocks in the surface Oi horizon. Adjacent subplots
  were sampled one week before and one week after the burn.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
    sha256: 5ac0b209856ee24376d92ee9bd6e7255163f2febb91cd9ecdd5bfa8603e78865
    role: target
  - path: reviews/structured/20261212T092251Z-forest-soil--58a3c03e-applied-assessment/review.yaml
    sha256: fd5ff3fdc437de1bdf98e5896febede15e854851d61183c1db3a9f9abfdcb8f0
    role: context
targets:
- target_id: habitatmech:GOLD.037e9fd186
  label: forest soil organic horizon
  path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
scope:
  description: Area-based organic matter, carbon and nitrogen in the directly sampled
    Oi subhorizon at the forest-floor surface.
  selection: The GOLD source path places this forest soil in the organic layer. The
    original field study explicitly separated the Oi subhorizon from the deeper fermentation
    and humus layers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.037e9fd186
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  locator: Native identity and source attestation
  summary: The GOLD source path places this forest soil in the organic layer. The
    original field study explicitly separated the Oi subhorizon from the deeper fermentation
    and humus layers.
  snapshot_sha256: 5ac0b209856ee24376d92ee9bd6e7255163f2febb91cd9ecdd5bfa8603e78865
  accessed_at: '2026-12-16T15:05:09.507037Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2003.10.021
  locator: Methods section 2.4, forest-floor sampling one week before and after burning.
  summary: Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor
    subplots one week before and one week after understory burning in mixed oak–pine
    stands in the Conasauga River watershed.
  snapshot_sha256: b026bf7477999dc77f5f2ac5e923f8fedf9f4450a122714589f1274258a7570e
  accessed_at: '2026-12-16T15:05:09.507037Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2003.10.021
  locator: Table 1, Litter (Oi) row, pre-burn and post-burn dry mass in kg/ha.
  summary: Mean dry mass of the Oi layer fell from 6,028 to 1,833 kg/ha. Table 1 reports
    the before–after decrease as significant at the study threshold of P < 0.1.
  snapshot_sha256: b026bf7477999dc77f5f2ac5e923f8fedf9f4450a122714589f1274258a7570e
  accessed_at: '2026-12-16T15:05:09.507037Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2003.10.021
  locator: Table 2, Litter (Oi) row, carbon stock per hectare.
  summary: The estimated Oi carbon pool fell from 3,105 to 901 kg C/ha, using the
    litter mass and measured carbon content. Table 2 marks this decrease significant
    at P < 0.1.
  snapshot_sha256: b026bf7477999dc77f5f2ac5e923f8fedf9f4450a122714589f1274258a7570e
  accessed_at: '2026-12-16T15:05:09.507037Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2003.10.021
  locator: Table 2, Litter (Oi) row, nitrogen stock per hectare.
  summary: The estimated Oi nitrogen pool fell from 58.1 to 15.1 kg N/ha, using the
    litter mass and measured nitrogen content. Table 2 marks this decrease significant
    at P < 0.1.
  snapshot_sha256: b026bf7477999dc77f5f2ac5e923f8fedf9f4450a122714589f1274258a7570e
  accessed_at: '2026-12-16T15:05:09.507037Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/southern-appalachian-forest-organic-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/southern-appalachian-forest-organic-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/southern-appalachian-forest-organic-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Oi-layer dry mass and element stocks following an understory burn
  outcome: supported
  summary: Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor
    subplots one week before and one week after understory burning in mixed oak–pine
    stands in the Conasauga River watershed. Mean dry mass of the Oi layer fell from
    6,028 to 1,833 kg/ha. Table 1 reports the before–after decrease as significant
    at the study threshold of P < 0.1. The estimated Oi carbon pool fell from 3,105
    to 901 kg C/ha, using the litter mass and measured carbon content. Table 2 marks
    this decrease significant at P < 0.1. The estimated Oi nitrogen pool fell from
    58.1 to 15.1 kg N/ha, using the litter mass and measured nitrogen content. Table
    2 marks this decrease significant at P < 0.1.
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: southern-appalachian-forest-organic-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A forest underburn study measured loss of mass, carbon and nitrogen from
    the surface Oi layer
  description: Hubbard and colleagues sampled surface Oi litter in adjacent forest-floor
    subplots one week before and one week after understory burning in mixed oak–pine
    stands in the Conasauga River watershed. Mean dry mass of the Oi layer fell from
    6,028 to 1,833 kg/ha. Table 1 reports the before–after decrease as significant
    at the study threshold of P < 0.1. The estimated Oi carbon pool fell from 3,105
    to 901 kg C/ha, using the litter mass and measured carbon content. Table 2 marks
    this decrease significant at P < 0.1. The estimated Oi nitrogen pool fell from
    58.1 to 15.1 kg N/ha, using the litter mass and measured nitrogen content. Table
    2 marks this decrease significant at P < 0.1.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.037e9fd186
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the three Oi-layer responses while retaining the Swedish trenching
    experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the prior root-disruption graph.
  - Keep C and N as area-based pools.
  - Label the one-week comparison and the authors’ significance threshold.
  target_ids:
  - habitatmech:GOLD.037e9fd186
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
limitations:
- In the combined Oe and Oa layers the authors estimated post-burn mass using a temperature-based
  model. Their nonsignificant change there does not provide a direct measurement of
  deeper mass loss.
- The measured change in the Oi nutrient pool does not establish how much left the
  site in gases, runoff or particulate matter.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T092251Z-forest-soil--58a3c03e-applied-assessment
  relationship: The earlier review covered Swedish forest-root disruption. This southern
    Appalachian experiment changes the surface forest floor by burning and reports
    distinct area-based outcomes.
```
