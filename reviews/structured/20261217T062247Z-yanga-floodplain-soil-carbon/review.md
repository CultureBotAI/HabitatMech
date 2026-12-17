# Organic matter and extractable carbon in Yanga floodplain soil before and during managed inundation

- Review: 20261217T062247Z-yanga-floodplain-soil-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:20:25.475238Z
- Finished UTC: 2026-12-17T06:22:47.645690Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Within 16 days of managed flooding at Yanga National Park, organic matter and two measured carbon fractions declined in surface soil at three broad floodplain sites. Those fractions showed no significant change at the three unflooded sites over the same period. All locations were followed during one watering event.

## Scope And Provenance

Upper soil from the broad, forested Murrumbidgee floodplain in Yanga National Park, before and after 16 days of managed inundation in 2009.

Selection: The soil was taken directly from floodplain sites after clearing surface litter. Separate flood-runner sites and measurements in overlying floodwater are outside these comparisons. The selected sites provide an independent field example for the two native GOLD paths.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 573d01c93a79769b46f9c37889fba64744788f58.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |

## Scientific And Domain Assessments

### Changes in soil organic matter and operationally defined carbon fractions during floodplain inundation

evidence: supported. Targets: habitatmech:GOLD.07fe1c5b62.

In July 2009, a managed flood reached three broad floodplain sites in Yanga National Park, Australia. Three other floodplain sites remained unflooded. Litter was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before the flood arrived and again 16 days later. Five auger samples were taken within 5 m at each site on each visit. In the flooded stratum, mean organic matter in the soil fraction passing a 10-mm sieve fell from 10.7 ± 1.53% before inundation to 6.4 ± 0.3% on day 16. The corresponding unflooded control means were 9.5 ± 1.3% and 8.9 ± 0.5%. Table 1 reports means ± SE on a dry-mass basis. Loss on ignition measured organic matter. Only the flooded stratum showed a significant change in this comparison (P &lt; 0.05). Permanganate-oxidizable carbon in flooded surface soil fell from 2.8 ± 0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days. Control means were 2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically oxidizable fraction as reported in Table 1. The within-stratum change reached P &lt; 0.05 at flooded sites only. Potassium sulfate-extractable carbon in the same flooded stratum fell from 56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil on day 16, versus 50 ± 2 and 47 ± 2 mg C/kg in the unflooded control. Table 1 reports means ± SE and marks the change at the flooded sites significant (P &lt; 0.05). The measured fraction came from extraction of field-moist soil.

## Findings

### F1: Yanga supplies a controlled field comparison of organic matter and carbon in floodplain surface soil

minor / open / confirmed; issue key: yanga-floodplain-soil-carbon.

In July 2009, a managed flood reached three broad floodplain sites in Yanga National Park, Australia. Three other floodplain sites remained unflooded. Litter was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before the flood arrived and again 16 days later. Five auger samples were taken within 5 m at each site on each visit. In the flooded stratum, mean organic matter in the soil fraction passing a 10-mm sieve fell from 10.7 ± 1.53% before inundation to 6.4 ± 0.3% on day 16. The corresponding unflooded control means were 9.5 ± 1.3% and 8.9 ± 0.5%. Table 1 reports means ± SE on a dry-mass basis. Loss on ignition measured organic matter. Only the flooded stratum showed a significant change in this comparison (P &lt; 0.05). Permanganate-oxidizable carbon in flooded surface soil fell from 2.8 ± 0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days. Control means were 2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically oxidizable fraction as reported in Table 1. The within-stratum change reached P &lt; 0.05 at flooded sites only. Potassium sulfate-extractable carbon in the same flooded stratum fell from 56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil on day 16, versus 50 ± 2 and 47 ± 2 mg C/kg in the unflooded control. Table 1 reports means ± SE and marks the change at the flooded sites significant (P &lt; 0.05). The measured fraction came from extraction of field-moist soil.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Yanga managed-flood comparison, including the contemporaneous unflooded sites, the measured soil fractions and the unit of replication.

- Preserve the two previous graphs, both GOLD path attestations and their native source counts.
- Verify the Table 1 dry-mass denominators, errors, strata, sample timing and scope of the statistical tests.
- Force the one-owner canary and check the native schema, committed strict evidence and graph/writer tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/floodplain.yaml; Native identity and source attestation | supports | The soil was taken directly from floodplain sites after clearing surface litter. Separate flood-runner sites and measurements in overlying floodwater are outside these comparisons. The selected sites provide an independent field example for the two native GOLD paths. |
| E2 | https://doi.org/10.1086/681009; Methods, pp. 432–434, field stratification, soil sampling and analysis | supports | In July 2009, a managed flood reached three broad floodplain sites in Yanga National Park, Australia. Three other floodplain sites remained unflooded. Litter was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before the flood arrived and again 16 days later. Five auger samples were taken within 5 m at each site on each visit. |
| E3 | https://doi.org/10.1086/681009; Table 1, p. 435, TOM&lt;10mm row and Chemical analyses, p. 433 | supports | In the flooded stratum, mean organic matter in the soil fraction passing a 10-mm sieve fell from 10.7 ± 1.53% before inundation to 6.4 ± 0.3% on day 16. The corresponding unflooded control means were 9.5 ± 1.3% and 8.9 ± 0.5%. Table 1 reports means ± SE on a dry-mass basis. Loss on ignition measured organic matter. Only the flooded stratum showed a significant change in this comparison (P &lt; 0.05). |
| E4 | https://doi.org/10.1086/681009; Table 1, p. 435, KMnO4-C row and oxidation method, pp. 433–434 | supports | Permanganate-oxidizable carbon in flooded surface soil fell from 2.8 ± 0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days. Control means were 2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically oxidizable fraction as reported in Table 1. The within-stratum change reached P &lt; 0.05 at flooded sites only. |
| E5 | https://doi.org/10.1086/681009; Table 1, p. 435, K2SO4-C row and extraction, p. 433 | supports | Potassium sulfate-extractable carbon in the same flooded stratum fell from 56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil on day 16, versus 50 ± 2 and 47 ± 2 mg C/kg in the unflooded control. Table 1 reports means ± SE and marks the change at the flooded sites significant (P &lt; 0.05). The measured fraction came from extraction of field-moist soil. |

## Limits And Additional Notes

- One managed watering event inundated a broad area after operation of Redbank Weir and the local regulators. The three flooded sites and three unflooded sites were selected within strata. Sites and individual soil samples do not replicate independently assigned flood releases.
- The investigators cleared surface litter and augered the top 5 to 10 cm. They combined aliquots for moisture measurement. The carbon fractions used individual samples with a random effect for site in the mixed models. Chemical concentrations used dry soil mass. Each Table 1 significance marker tests a change over time within the indicated stratum.
- Total organic matter was estimated by loss on ignition of the soil passing a 10-mm sieve, subsequently ground and sieved at 2 mm. Its percentage measures a dry soil fraction. It does not give elemental carbon mass per square metre. The two chemical carbon fractions were estimated by distinct assays.
- The separate flood runner, which confined flow downstream, had a different material and response after recession. This graph uses the broad floodplain stratum and controls only. Rain fell shortly after the pretreatment sampling. Carbon mineralization, particulate redistribution and leaching could all influence soil mass fractions. The measurements do not allocate the changes among them.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T062247Z-yanga-floodplain-soil-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Organic matter and extractable carbon in Yanga floodplain soil before and during
  managed inundation
started_at: '2026-12-17T06:20:25.475238Z'
finished_at: '2026-12-17T06:22:47.645690Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the institution-hosted original, published Table 1, sampling
    plan, analytical methods and mixed-model description. A second reader verified
    the organic matter and permanganate-carbon values, sample hierarchy and timing.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Within 16 days of managed flooding at Yanga National Park, organic matter
  and two measured carbon fractions declined in surface soil at three broad floodplain
  sites. Those fractions showed no significant change at the three unflooded sites
  over the same period. All locations were followed during one watering event.
source:
  git_revision: 573d01c93a79769b46f9c37889fba64744788f58
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: 511a68c6022b24d1e954648975b7ce7cc73013f5b271bd8a9c938e97b151ab70
    role: target
  - path: reviews/structured/20261216T002802Z-loddon-floodplain-soil-porewater/review.yaml
    sha256: 9392ef51264acd7057da848a17880b110348a581fd1857c682e16b87fc0309a2
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  label: floodplain soil
  path: data/habitats/terrestrial/floodplain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
scope:
  description: Upper soil from the broad, forested Murrumbidgee floodplain in Yanga
    National Park, before and after 16 days of managed inundation in 2009.
  selection: The soil was taken directly from floodplain sites after clearing surface
    litter. Separate flood-runner sites and measurements in overlying floodwater are
    outside these comparisons. The selected sites provide an independent field example
    for the two native GOLD paths.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/floodplain.yaml
  locator: Native identity and source attestation
  summary: The soil was taken directly from floodplain sites after clearing surface
    litter. Separate flood-runner sites and measurements in overlying floodwater are
    outside these comparisons. The selected sites provide an independent field example
    for the two native GOLD paths.
  snapshot_sha256: 511a68c6022b24d1e954648975b7ce7cc73013f5b271bd8a9c938e97b151ab70
  accessed_at: '2026-12-17T06:22:47.645690Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1086/681009
  locator: Methods, pp. 432–434, field stratification, soil sampling and analysis
  summary: In July 2009, a managed flood reached three broad floodplain sites in Yanga
    National Park, Australia. Three other floodplain sites remained unflooded. Litter
    was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before the flood
    arrived and again 16 days later. Five auger samples were taken within 5 m at each
    site on each visit.
  snapshot_sha256: 956d2c65b4d2a288b6ce1ebe07210d819ad47ee1a06b4a5e7cdb49bf6ae9a8ff
  accessed_at: '2026-12-17T06:22:47.645690Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1086/681009
  locator: Table 1, p. 435, TOM<10mm row and Chemical analyses, p. 433
  summary: In the flooded stratum, mean organic matter in the soil fraction passing
    a 10-mm sieve fell from 10.7 ± 1.53% before inundation to 6.4 ± 0.3% on day 16.
    The corresponding unflooded control means were 9.5 ± 1.3% and 8.9 ± 0.5%. Table
    1 reports means ± SE on a dry-mass basis. Loss on ignition measured organic matter.
    Only the flooded stratum showed a significant change in this comparison (P < 0.05).
  snapshot_sha256: 956d2c65b4d2a288b6ce1ebe07210d819ad47ee1a06b4a5e7cdb49bf6ae9a8ff
  accessed_at: '2026-12-17T06:22:47.645690Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1086/681009
  locator: Table 1, p. 435, KMnO4-C row and oxidation method, pp. 433–434
  summary: Permanganate-oxidizable carbon in flooded surface soil fell from 2.8 ±
    0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days. Control means were
    2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically oxidizable
    fraction as reported in Table 1. The within-stratum change reached P < 0.05 at
    flooded sites only.
  snapshot_sha256: 956d2c65b4d2a288b6ce1ebe07210d819ad47ee1a06b4a5e7cdb49bf6ae9a8ff
  accessed_at: '2026-12-17T06:22:47.645690Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1086/681009
  locator: Table 1, p. 435, K2SO4-C row and extraction, p. 433
  summary: Potassium sulfate-extractable carbon in the same flooded stratum fell from
    56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil on day 16, versus 50 ±
    2 and 47 ± 2 mg C/kg in the unflooded control. Table 1 reports means ± SE and
    marks the change at the flooded sites significant (P < 0.05). The measured fraction
    came from extraction of field-moist soil.
  snapshot_sha256: 956d2c65b4d2a288b6ce1ebe07210d819ad47ee1a06b4a5e7cdb49bf6ae9a8ff
  accessed_at: '2026-12-17T06:22:47.645690Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/floodplain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yanga-floodplain-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yanga-floodplain-soil-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yanga-floodplain-soil-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Changes in soil organic matter and operationally defined carbon fractions
    during floodplain inundation
  outcome: supported
  summary: In July 2009, a managed flood reached three broad floodplain sites in Yanga
    National Park, Australia. Three other floodplain sites remained unflooded. Litter
    was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before the flood
    arrived and again 16 days later. Five auger samples were taken within 5 m at each
    site on each visit. In the flooded stratum, mean organic matter in the soil fraction
    passing a 10-mm sieve fell from 10.7 ± 1.53% before inundation to 6.4 ± 0.3% on
    day 16. The corresponding unflooded control means were 9.5 ± 1.3% and 8.9 ± 0.5%.
    Table 1 reports means ± SE on a dry-mass basis. Loss on ignition measured organic
    matter. Only the flooded stratum showed a significant change in this comparison
    (P < 0.05). Permanganate-oxidizable carbon in flooded surface soil fell from 2.8
    ± 0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days. Control means were
    2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically oxidizable
    fraction as reported in Table 1. The within-stratum change reached P < 0.05 at
    flooded sites only. Potassium sulfate-extractable carbon in the same flooded stratum
    fell from 56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil on day 16, versus
    50 ± 2 and 47 ± 2 mg C/kg in the unflooded control. Table 1 reports means ± SE
    and marks the change at the flooded sites significant (P < 0.05). The measured
    fraction came from extraction of field-moist soil.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: yanga-floodplain-soil-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Yanga supplies a controlled field comparison of organic matter and carbon
    in floodplain surface soil
  description: In July 2009, a managed flood reached three broad floodplain sites
    in Yanga National Park, Australia. Three other floodplain sites remained unflooded.
    Litter was removed and the upper 5 to 10 cm of soil was sampled 0.5–6 h before
    the flood arrived and again 16 days later. Five auger samples were taken within
    5 m at each site on each visit. In the flooded stratum, mean organic matter in
    the soil fraction passing a 10-mm sieve fell from 10.7 ± 1.53% before inundation
    to 6.4 ± 0.3% on day 16. The corresponding unflooded control means were 9.5 ±
    1.3% and 8.9 ± 0.5%. Table 1 reports means ± SE on a dry-mass basis. Loss on ignition
    measured organic matter. Only the flooded stratum showed a significant change
    in this comparison (P < 0.05). Permanganate-oxidizable carbon in flooded surface
    soil fell from 2.8 ± 0.5 to 0.83 ± 0.02 mg C/kg dry soil over the first 16 days.
    Control means were 2.5 ± 0.3 and 2.0 ± 0.1 mg C/kg. These means ± SE are the chemically
    oxidizable fraction as reported in Table 1. The within-stratum change reached
    P < 0.05 at flooded sites only. Potassium sulfate-extractable carbon in the same
    flooded stratum fell from 56 ± 21 before inundation to 8.8 ± 0.7 mg C/kg dry soil
    on day 16, versus 50 ± 2 and 47 ± 2 mg C/kg in the unflooded control. Table 1
    reports means ± SE and marks the change at the flooded sites significant (P <
    0.05). The measured fraction came from extraction of field-moist soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Yanga managed-flood comparison, including the contemporaneous
    unflooded sites, the measured soil fractions and the unit of replication.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two previous graphs, both GOLD path attestations and their native
    source counts.
  - Verify the Table 1 dry-mass denominators, errors, strata, sample timing and scope
    of the statistical tests.
  - Force the one-owner canary and check the native schema, committed strict evidence
    and graph/writer tests.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
limitations:
- One managed watering event inundated a broad area after operation of Redbank Weir
  and the local regulators. The three flooded sites and three unflooded sites were
  selected within strata. Sites and individual soil samples do not replicate independently
  assigned flood releases.
- The investigators cleared surface litter and augered the top 5 to 10 cm. They combined
  aliquots for moisture measurement. The carbon fractions used individual samples
  with a random effect for site in the mixed models. Chemical concentrations used
  dry soil mass. Each Table 1 significance marker tests a change over time within
  the indicated stratum.
- Total organic matter was estimated by loss on ignition of the soil passing a 10-mm
  sieve, subsequently ground and sieved at 2 mm. Its percentage measures a dry soil
  fraction. It does not give elemental carbon mass per square metre. The two chemical
  carbon fractions were estimated by distinct assays.
- The separate flood runner, which confined flow downstream, had a different material
  and response after recession. This graph uses the broad floodplain stratum and controls
  only. Rain fell shortly after the pretreatment sampling. Carbon mineralization,
  particulate redistribution and leaching could all influence soil mass fractions.
  The measurements do not allocate the changes among them.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002802Z-loddon-floodplain-soil-porewater
  relationship: The prior field study sampled porewater at Loddon Meadow during a
    natural flood. The earlier Roley study assayed floodplain soil after stream-water
    addition. Yanga measures organic matter and two carbon fractions in solid, field-sampled
    floodplain soil during a managed inundation.
```
