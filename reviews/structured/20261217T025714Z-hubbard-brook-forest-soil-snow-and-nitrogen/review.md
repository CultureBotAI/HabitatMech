# Early-winter snow removal altered forest-soil freezing and nitrogen retention at Hubbard Brook

- Review: 20261217T025714Z-hubbard-brook-forest-soil-snow-and-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:55:35.785197Z
- Finished UTC: 2026-12-17T02:57:14.147150Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Early-winter snow removal allowed frost to reach greater depths. Fine roots took up less ammonium the following growing seasons, while estimated dissolved inorganic nitrogen export rose in two soil horizons.

## Scope And Provenance

Four pairs of northern hardwood forest plots at Hubbard Brook during two winters and the following growing seasons.

Selection: The study altered snow cover over forest soil and measured frost, nutrient uptake and inorganic nitrogen losses from the soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 20ebc50df673c40c879732f6beda8c5605710088.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002261 | The native validation passed. |
| overlay | passed | True | ENVO:00002261 | The native validation passed. |
| strict | passed | True | ENVO:00002261 | The native validation passed. |

## Scientific And Domain Assessments

### Snow cover, soil frost and nitrogen retention in northern hardwood forest soil

evidence: supported. Targets: ENVO:00002261.

Investigators removed snow during the first half of two winters in four paired treatment and reference plots at Hubbard Brook Experimental Forest, New Hampshire. They measured soil frost and nutrient uptake by sugar maple roots still attached to the trees. Mean maximum frost depths under snow removal and reference cover were 37.2 and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10 (P &lt; 0.001 for each winter). These values are the depths reached in each treatment. The following growing seasons, fine roots took up less ammonium under snow removal than in reference plots (P = 0.023 in 2009 and 0.005 in 2010). The authors found no significant treatment difference for nitrate uptake. Using measured lysimeter concentrations and Brook90 estimates of water movement, the authors calculated excess dissolved inorganic nitrogen export from snow-removal plots. The Oa-horizon excess was 7.0 and 2.8 kg N/ha in the 2009 and 2010 growing seasons, respectively. B-horizon estimates were 1.7 and 0.7 kg N/ha.

## Findings

### F1: Deeper frost accompanied reduced ammonium uptake and higher estimated nitrogen export

minor / open / confirmed; issue key: hubbard-brook-forest-soil-snow-and-nitrogen.

Investigators removed snow during the first half of two winters in four paired treatment and reference plots at Hubbard Brook Experimental Forest, New Hampshire. They measured soil frost and nutrient uptake by sugar maple roots still attached to the trees. Mean maximum frost depths under snow removal and reference cover were 37.2 and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10 (P &lt; 0.001 for each winter). These values are the depths reached in each treatment. The following growing seasons, fine roots took up less ammonium under snow removal than in reference plots (P = 0.023 in 2009 and 0.005 in 2010). The authors found no significant treatment difference for nitrate uptake. Using measured lysimeter concentrations and Brook90 estimates of water movement, the authors calculated excess dissolved inorganic nitrogen export from snow-removal plots. The Oa-horizon excess was 7.0 and 2.8 kg N/ha in the 2009 and 2010 growing seasons, respectively. B-horizon estimates were 1.7 and 0.7 kg N/ha.

## Recommended Actions And Acceptance Checks

### ACT1

Add frost depth, root uptake and horizon-specific nutrient export from the paired forest plots.

- Give absolute frost depths for each treatment.
- Keep the results for nitrate and ammonium separate.
- Mark water-flow-derived nitrogen losses as estimates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil.yaml; Native identity and source attestation | supports | The study altered snow cover over forest soil and measured frost, nutrient uptake and inorganic nitrogen losses from the soil. |
| E2 | https://doi.org/10.1111/gcb.12532; Methods, Snow removal and Root nitrogen uptake. | supports | Investigators removed snow during the first half of two winters in four paired treatment and reference plots at Hubbard Brook Experimental Forest, New Hampshire. They measured soil frost and nutrient uptake by sugar maple roots still attached to the trees. |
| E3 | https://doi.org/10.1111/gcb.12532; Results, Snow depth and soil frost, and Figure 1. | supports | Mean maximum frost depths under snow removal and reference cover were 37.2 and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10 (P &lt; 0.001 for each winter). These values are the depths reached in each treatment. |
| E4 | https://doi.org/10.1111/gcb.12532; Results, Root nitrogen uptake, and Figure 2. | supports | The following growing seasons, fine roots took up less ammonium under snow removal than in reference plots (P = 0.023 in 2009 and 0.005 in 2010). The authors found no significant treatment difference for nitrate uptake. |
| E5 | https://doi.org/10.1111/gcb.12532; Methods, Soil solution, Results and Table 1. | supports | Using measured lysimeter concentrations and Brook90 estimates of water movement, the authors calculated excess dissolved inorganic nitrogen export from snow-removal plots. The Oa-horizon excess was 7.0 and 2.8 kg N/ha in the 2009 and 2010 growing seasons, respectively. B-horizon estimates were 1.7 and 0.7 kg N/ha. |

## Limits And Additional Notes

- The field experiment covers a single forest and two winters.
- Flux estimates combine measured concentrations with modeled water movement through soil horizons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T025714Z-hubbard-brook-forest-soil-snow-and-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Early-winter snow removal altered forest-soil freezing and nitrogen retention
  at Hubbard Brook
started_at: '2026-12-17T02:55:35.785197Z'
finished_at: '2026-12-17T02:57:14.147150Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the design, Figures 1–3 and Table 1. Checked frost depths
    against reference plots and distinguished direct root uptake from modeled nutrient
    export.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Early-winter snow removal allowed frost to reach greater depths. Fine roots
  took up less ammonium the following growing seasons, while estimated dissolved inorganic
  nitrogen export rose in two soil horizons.
source:
  git_revision: 20ebc50df673c40c879732f6beda8c5605710088
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: 218d818d1204132bd6b4629732ab7a5d8ebdbe2729acf7dd09dfd58a5b735017
    role: target
  - path: reviews/structured/20261215T181326Z-prospect-hill-forest-soil/review.yaml
    sha256: b1b8eb4efdd3571ad86811f47532bcc6720c86d8594081a556bc967829f09f2a
    role: context
targets:
- target_id: ENVO:00002261
  label: forest soil
  path: data/habitats/terrestrial/forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Four pairs of northern hardwood forest plots at Hubbard Brook during
    two winters and the following growing seasons.
  selection: The study altered snow cover over forest soil and measured frost, nutrient
    uptake and inorganic nitrogen losses from the soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002261
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil.yaml
  locator: Native identity and source attestation
  summary: The study altered snow cover over forest soil and measured frost, nutrient
    uptake and inorganic nitrogen losses from the soil.
  snapshot_sha256: 218d818d1204132bd6b4629732ab7a5d8ebdbe2729acf7dd09dfd58a5b735017
  accessed_at: '2026-12-17T02:57:14.147150Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12532
  locator: Methods, Snow removal and Root nitrogen uptake.
  summary: Investigators removed snow during the first half of two winters in four
    paired treatment and reference plots at Hubbard Brook Experimental Forest, New
    Hampshire. They measured soil frost and nutrient uptake by sugar maple roots still
    attached to the trees.
  snapshot_sha256: 6a985c0ae40ded6ad6377f30cddea5a385a2c7ef2ffd27be5574b765db739fcf
  accessed_at: '2026-12-17T02:57:14.147150Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12532
  locator: Results, Snow depth and soil frost, and Figure 1.
  summary: Mean maximum frost depths under snow removal and reference cover were 37.2
    and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10 (P < 0.001 for each winter).
    These values are the depths reached in each treatment.
  snapshot_sha256: 6a985c0ae40ded6ad6377f30cddea5a385a2c7ef2ffd27be5574b765db739fcf
  accessed_at: '2026-12-17T02:57:14.147150Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12532
  locator: Results, Root nitrogen uptake, and Figure 2.
  summary: The following growing seasons, fine roots took up less ammonium under snow
    removal than in reference plots (P = 0.023 in 2009 and 0.005 in 2010). The authors
    found no significant treatment difference for nitrate uptake.
  snapshot_sha256: 6a985c0ae40ded6ad6377f30cddea5a385a2c7ef2ffd27be5574b765db739fcf
  accessed_at: '2026-12-17T02:57:14.147150Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12532
  locator: Methods, Soil solution, Results and Table 1.
  summary: Using measured lysimeter concentrations and Brook90 estimates of water
    movement, the authors calculated excess dissolved inorganic nitrogen export from
    snow-removal plots. The Oa-horizon excess was 7.0 and 2.8 kg N/ha in the 2009
    and 2010 growing seasons, respectively. B-horizon estimates were 1.7 and 0.7 kg
    N/ha.
  snapshot_sha256: 6a985c0ae40ded6ad6377f30cddea5a385a2c7ef2ffd27be5574b765db739fcf
  accessed_at: '2026-12-17T02:57:14.147150Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hubbard-brook-forest-soil-snow-and-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hubbard-brook-forest-soil-snow-and-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hubbard-brook-forest-soil-snow-and-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Snow cover, soil frost and nitrogen retention in northern hardwood forest
    soil
  outcome: supported
  summary: Investigators removed snow during the first half of two winters in four
    paired treatment and reference plots at Hubbard Brook Experimental Forest, New
    Hampshire. They measured soil frost and nutrient uptake by sugar maple roots still
    attached to the trees. Mean maximum frost depths under snow removal and reference
    cover were 37.2 and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10 (P < 0.001
    for each winter). These values are the depths reached in each treatment. The following
    growing seasons, fine roots took up less ammonium under snow removal than in reference
    plots (P = 0.023 in 2009 and 0.005 in 2010). The authors found no significant
    treatment difference for nitrate uptake. Using measured lysimeter concentrations
    and Brook90 estimates of water movement, the authors calculated excess dissolved
    inorganic nitrogen export from snow-removal plots. The Oa-horizon excess was 7.0
    and 2.8 kg N/ha in the 2009 and 2010 growing seasons, respectively. B-horizon
    estimates were 1.7 and 0.7 kg N/ha.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hubbard-brook-forest-soil-snow-and-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Deeper frost accompanied reduced ammonium uptake and higher estimated nitrogen
    export
  description: Investigators removed snow during the first half of two winters in
    four paired treatment and reference plots at Hubbard Brook Experimental Forest,
    New Hampshire. They measured soil frost and nutrient uptake by sugar maple roots
    still attached to the trees. Mean maximum frost depths under snow removal and
    reference cover were 37.2 and 6.5 cm in 2008–09, and 39.5 and 6.7 cm in 2009–10
    (P < 0.001 for each winter). These values are the depths reached in each treatment.
    The following growing seasons, fine roots took up less ammonium under snow removal
    than in reference plots (P = 0.023 in 2009 and 0.005 in 2010). The authors found
    no significant treatment difference for nitrate uptake. Using measured lysimeter
    concentrations and Brook90 estimates of water movement, the authors calculated
    excess dissolved inorganic nitrogen export from snow-removal plots. The Oa-horizon
    excess was 7.0 and 2.8 kg N/ha in the 2009 and 2010 growing seasons, respectively.
    B-horizon estimates were 1.7 and 0.7 kg N/ha.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add frost depth, root uptake and horizon-specific nutrient export from
    the paired forest plots.
  finding_ids:
  - F1
  acceptance_checks:
  - Give absolute frost depths for each treatment.
  - Keep the results for nitrate and ammonium separate.
  - Mark water-flow-derived nitrogen losses as estimates.
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
limitations:
- The field experiment covers a single forest and two winters.
- Flux estimates combine measured concentrations with modeled water movement through
  soil horizons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T181326Z-prospect-hill-forest-soil
  relationship: The previous review addressed forest warming and carbon. The national-forest
    record separately covers root injury at Hubbard Brook during these winters. The
    nutrient measurements are specific to this paper.
```
