# Review carbon mineralization in Samoylov Island tundra permafrost

- Review: 20261217T153226Z-samoylov-tundra-permafrost-carbon-partition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:28:05.553659Z
- Finished UTC: 2026-12-17T15:32:26.782918Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A greater fraction of added sedge carbon and native permafrost carbon was mineralized in oxic vessels than in anoxic vessels from the same wet-tundra core interval. Gas isotope ratios supplied the carbon-source estimates. Each oxygen history also had a different litter addition.

## Scope And Provenance

Assess isotope partitioning in one wet-tundra permafrost interval following litter addition.

Selection: GOLD node 7802 places permafrost under terrestrial soil and tundra. It has one organism assertion and 106 separately counted BioSamples. The native definition covers permafrost underlying tundra. The investigators describe wet tundra and direct permafrost coring on Samoylov Island.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6debadf878ac0bb90ff85aafe984e073525c88b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.83818dd6ed | data/habitats/terrestrial/permafrost__db55a8c6.yaml | generated | tundra permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |

## Scientific And Domain Assessments

### Carbon mineralization in thawed Samoylov Island tundra permafrost after labelled sedge litter addition

evidence: supported. Targets: habitatmech:GOLD.83818dd6ed.

Knoblauch and colleagues sampled a core drilled to 4.5 m through wet sedge tundra into permafrost on Samoylov Island in the Lena River Delta. This comparison uses sample 09-1372, a late-Holocene sandy deposit from 0.58–0.80 m in Table A1. The organic carbon content was 5.7 mg C g⁻¹ and sand made up 85.2% of the material. Three laboratory vessels per oxygen regime received portions of the same depth interval. After four years of thawed pre-incubation, the authors added ¹³C-labelled sedge litter to replace carbon mineralized during that period and continued the incubations at 4 °C for approximately nine years. Oxic and anoxic samples received different litter amounts, respectively 0.30 and 0.15 mg C g⁻¹ soil (Table A1). Gas quantities and carbon isotope ratios were measured. A two-endmember calculation attributed carbon to the labelled litter or native permafrost material. The oxic series used CO₂ and the anoxic series used CO₂ plus CH₄. For cumulative results each percentage uses its own substrate’s initial amount at litter addition as denominator. At the last observations (about 3,290 days in oxic material and 3,263 days in anoxic material), 70.65 ± 7.18% versus 51.14 ± 2.71% of added litter carbon was recovered as mineralized gas carbon. Values are arithmetic means ± sample SD for three vessels per arm, calculated from the final rows of the investigators’ S1 and S2 workbooks. In those vessels the terminal gas series attributed 14.17 ± 2.14% versus 3.50 ± 0.96% of initial native carbon to mineralized gases in oxic and anoxic material. The separate S3 summary gives 14.19% and 3.54%. Both summaries give the same direction. The article provides no reconciliation of those small differences. At the end of about nine years Table A3 gives mean litter-carbon mineralization rates of 220 and 41.3 µmol C mol⁻¹ remaining litter C d⁻¹, and native-carbon rates of 48.7 and 9.7 µmol C mol⁻¹ remaining native C d⁻¹, for oxic and anoxic material respectively. These rates used the last three measurements. Their denominators differ from those for cumulative mineralization. The material represents one interval of a single core. The three vials per regime and repeated gas observations do not provide independent tundra sites. The oxygen histories and added litter amounts varied together. The paper gives no test for this depth alone. The incubation measures laboratory production with thawed material.

## Findings

### F1: The tundra permafrost record lacks the Samoylov carbon source comparison

minor / open / confirmed; issue key: samoylov-tundra-permafrost-carbon-partition.

A greater fraction of added sedge carbon and native permafrost carbon was mineralized in oxic vessels than in anoxic vessels from the same wet-tundra core interval. Gas isotope ratios supplied the carbon-source estimates. Each oxygen history also had a different litter addition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field material and its laboratory cumulative and terminal carbon mineralization responses.

- Retain the earlier Barrow and Green Cabin studies.
- Distinguish a single depth interval from vessel replication and the two different litter additions.
- Preserve the distinction between initial and remaining substrate denominators, and between the gas series and S3 summary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.83818dd6ed; GOLD node 7802, tundra permafrost material and previous studies. | supports | GOLD node 7802 places permafrost under terrestrial soil and tundra. It has one organism assertion and 106 separately counted BioSamples. The native definition covers permafrost underlying tundra. The investigators describe wet tundra and direct permafrost coring on Samoylov Island. |
| E2 | https://doi.org/10.5194/bg-23-3615-2026; Methods §§2.1–2.3, Table A1 interval 0.58–0.80 m and Table A3 interval 0.6–0.8 m. | supports | Knoblauch and colleagues sampled a core drilled to 4.5 m through wet sedge tundra into permafrost on Samoylov Island in the Lena River Delta. This comparison uses sample 09-1372, a late-Holocene sandy deposit from 0.58–0.80 m in Table A1. The organic carbon content was 5.7 mg C g⁻¹ and sand made up 85.2% of the material. Three laboratory vessels per oxygen regime received portions of the same depth interval. After four years of thawed pre-incubation, the authors added ¹³C-labelled sedge litter to replace carbon mineralized during that period and continued the incubations at 4 °C for approximately nine years. Oxic and anoxic samples received different litter amounts, respectively 0.30 and 0.15 mg C g⁻¹ soil (Table A1). Gas quantities and carbon isotope ratios were measured. A two-endmember calculation attributed carbon to the labelled litter or native permafrost material. The oxic series used CO₂ and the anoxic series used CO₂ plus CH₄. For cumulative results each percentage uses its own substrate’s initial amount at litter addition as denominator. At the end of about nine years Table A3 gives mean litter-carbon mineralization rates of 220 and 41.3 µmol C mol⁻¹ remaining litter C d⁻¹, and native-carbon rates of 48.7 and 9.7 µmol C mol⁻¹ remaining native C d⁻¹, for oxic and anoxic material respectively. These rates used the last three measurements. Their denominators differ from those for cumulative mineralization. |
| E3 | https://doi.org/10.5281/zenodo.20037052; S1/S2 sheets 09-1372-1–6, S3 oxic and anoxic rows for 09-1372. | supports | At the last observations (about 3,290 days in oxic material and 3,263 days in anoxic material), 70.65 ± 7.18% versus 51.14 ± 2.71% of added litter carbon was recovered as mineralized gas carbon. Values are arithmetic means ± sample SD for three vessels per arm, calculated from the final rows of the investigators’ S1 and S2 workbooks. In those vessels the terminal gas series attributed 14.17 ± 2.14% versus 3.50 ± 0.96% of initial native carbon to mineralized gases in oxic and anoxic material. The separate S3 summary gives 14.19% and 3.54%. Both summaries give the same direction. The article provides no reconciliation of those small differences. |
| E4 | 20261216T154456Z-green-cabin-tundra-permafrost; Prior Green Cabin tundra permafrost study. | supports | The Barrow temperature-incubation study and the Green Cabin ice-wedge subsidence study are separate from the Samoylov substrate and isotope comparisons. |

## Limits And Additional Notes

- The material represents one interval of a single core. The three vials per regime and repeated gas observations do not provide independent tundra sites. The oxygen histories and added litter amounts varied together. The paper gives no test for this depth alone. The incubation measures laboratory production with thawed material.
- In those vessels the terminal gas series attributed 14.17 ± 2.14% versus 3.50 ± 0.96% of initial native carbon to mineralized gases in oxic and anoxic material. The separate S3 summary gives 14.19% and 3.54%. Both summaries give the same direction. The article provides no reconciliation of those small differences.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T153226Z-samoylov-tundra-permafrost-carbon-partition
kind: record
repository: CultureBotAI/HabitatMech
title: Review carbon mineralization in Samoylov Island tundra permafrost
started_at: '2026-12-17T15:28:05.553659Z'
finished_at: '2026-12-17T15:32:26.782918Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original study, the isotope model and Tables A1
    and A3. I reduced the final readings in six time-series worksheets against the
    separate S3 summary. An independent reader checked the material, incubation history,
    litter addition and archived source-specific estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A greater fraction of added sedge carbon and native permafrost carbon was
  mineralized in oxic vessels than in anoxic vessels from the same wet-tundra core
  interval. Gas isotope ratios supplied the carbon-source estimates. Each oxygen history
  also had a different litter addition.
source:
  git_revision: 6debadf878ac0bb90ff85aafe984e073525c88b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/permafrost__db55a8c6.yaml
    sha256: bfab4ffb44ef23bfac6e2fadf573baa81d6125a365ac2e1a3efa5889118aea4b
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
  - path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
    sha256: e83c9a29ce2f77b6b80fcd72a367584477b74b61a944babafe69e170162175a4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T154456Z-green-cabin-tundra-permafrost/review.yaml
    sha256: e03392c0244247c24202faeb086ca376f130b9284426e53a6afba921fc0dcc45
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.83818dd6ed
  label: tundra permafrost
  path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
scope:
  description: Assess isotope partitioning in one wet-tundra permafrost interval following
    litter addition.
  selection: GOLD node 7802 places permafrost under terrestrial soil and tundra. It
    has one organism assertion and 106 separately counted BioSamples. The native definition
    covers permafrost underlying tundra. The investigators describe wet tundra and
    direct permafrost coring on Samoylov Island.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.83818dd6ed
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.83818dd6ed
  locator: GOLD node 7802, tundra permafrost material and previous studies.
  summary: GOLD node 7802 places permafrost under terrestrial soil and tundra. It
    has one organism assertion and 106 separately counted BioSamples. The native definition
    covers permafrost underlying tundra. The investigators describe wet tundra and
    direct permafrost coring on Samoylov Island.
  snapshot_sha256: e83c9a29ce2f77b6b80fcd72a367584477b74b61a944babafe69e170162175a4
  accessed_at: '2026-12-17T15:32:26.782918Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-23-3615-2026
  locator: Methods §§2.1–2.3, Table A1 interval 0.58–0.80 m and Table A3 interval
    0.6–0.8 m.
  summary: Knoblauch and colleagues sampled a core drilled to 4.5 m through wet sedge
    tundra into permafrost on Samoylov Island in the Lena River Delta. This comparison
    uses sample 09-1372, a late-Holocene sandy deposit from 0.58–0.80 m in Table A1.
    The organic carbon content was 5.7 mg C g⁻¹ and sand made up 85.2% of the material.
    Three laboratory vessels per oxygen regime received portions of the same depth
    interval. After four years of thawed pre-incubation, the authors added ¹³C-labelled
    sedge litter to replace carbon mineralized during that period and continued the
    incubations at 4 °C for approximately nine years. Oxic and anoxic samples received
    different litter amounts, respectively 0.30 and 0.15 mg C g⁻¹ soil (Table A1).
    Gas quantities and carbon isotope ratios were measured. A two-endmember calculation
    attributed carbon to the labelled litter or native permafrost material. The oxic
    series used CO₂ and the anoxic series used CO₂ plus CH₄. For cumulative results
    each percentage uses its own substrate’s initial amount at litter addition as
    denominator. At the end of about nine years Table A3 gives mean litter-carbon
    mineralization rates of 220 and 41.3 µmol C mol⁻¹ remaining litter C d⁻¹, and
    native-carbon rates of 48.7 and 9.7 µmol C mol⁻¹ remaining native C d⁻¹, for oxic
    and anoxic material respectively. These rates used the last three measurements.
    Their denominators differ from those for cumulative mineralization.
  snapshot_sha256: ead0d8ccded3127762a25a26614830c3a0e60f38605eee18f5841337b8dd5906
  accessed_at: '2026-12-17T15:32:26.782918Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.20037052
  locator: S1/S2 sheets 09-1372-1–6, S3 oxic and anoxic rows for 09-1372.
  summary: At the last observations (about 3,290 days in oxic material and 3,263 days
    in anoxic material), 70.65 ± 7.18% versus 51.14 ± 2.71% of added litter carbon
    was recovered as mineralized gas carbon. Values are arithmetic means ± sample
    SD for three vessels per arm, calculated from the final rows of the investigators’
    S1 and S2 workbooks. In those vessels the terminal gas series attributed 14.17
    ± 2.14% versus 3.50 ± 0.96% of initial native carbon to mineralized gases in oxic
    and anoxic material. The separate S3 summary gives 14.19% and 3.54%. Both summaries
    give the same direction. The article provides no reconciliation of those small
    differences.
  snapshot_sha256: ff6b9ef41711d9888eb17308ec30c7f3ab4bd5ed8fffac2b1a0b3d2c462d35a2
  accessed_at: '2026-12-17T15:32:26.782918Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T154456Z-green-cabin-tundra-permafrost
  locator: Prior Green Cabin tundra permafrost study.
  summary: The Barrow temperature-incubation study and the Green Cabin ice-wedge subsidence
    study are separate from the Samoylov substrate and isotope comparisons.
  snapshot_sha256: e03392c0244247c24202faeb086ca376f130b9284426e53a6afba921fc0dcc45
  accessed_at: '2026-12-17T15:32:26.782918Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__db55a8c6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/samoylov-tundra-permafrost-carbon-partition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/samoylov-tundra-permafrost-carbon-partition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/samoylov-tundra-permafrost-carbon-partition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon mineralization in thawed Samoylov Island tundra permafrost after labelled
    sedge litter addition
  outcome: supported
  summary: Knoblauch and colleagues sampled a core drilled to 4.5 m through wet sedge
    tundra into permafrost on Samoylov Island in the Lena River Delta. This comparison
    uses sample 09-1372, a late-Holocene sandy deposit from 0.58–0.80 m in Table A1.
    The organic carbon content was 5.7 mg C g⁻¹ and sand made up 85.2% of the material.
    Three laboratory vessels per oxygen regime received portions of the same depth
    interval. After four years of thawed pre-incubation, the authors added ¹³C-labelled
    sedge litter to replace carbon mineralized during that period and continued the
    incubations at 4 °C for approximately nine years. Oxic and anoxic samples received
    different litter amounts, respectively 0.30 and 0.15 mg C g⁻¹ soil (Table A1).
    Gas quantities and carbon isotope ratios were measured. A two-endmember calculation
    attributed carbon to the labelled litter or native permafrost material. The oxic
    series used CO₂ and the anoxic series used CO₂ plus CH₄. For cumulative results
    each percentage uses its own substrate’s initial amount at litter addition as
    denominator. At the last observations (about 3,290 days in oxic material and 3,263
    days in anoxic material), 70.65 ± 7.18% versus 51.14 ± 2.71% of added litter carbon
    was recovered as mineralized gas carbon. Values are arithmetic means ± sample
    SD for three vessels per arm, calculated from the final rows of the investigators’
    S1 and S2 workbooks. In those vessels the terminal gas series attributed 14.17
    ± 2.14% versus 3.50 ± 0.96% of initial native carbon to mineralized gases in oxic
    and anoxic material. The separate S3 summary gives 14.19% and 3.54%. Both summaries
    give the same direction. The article provides no reconciliation of those small
    differences. At the end of about nine years Table A3 gives mean litter-carbon
    mineralization rates of 220 and 41.3 µmol C mol⁻¹ remaining litter C d⁻¹, and
    native-carbon rates of 48.7 and 9.7 µmol C mol⁻¹ remaining native C d⁻¹, for oxic
    and anoxic material respectively. These rates used the last three measurements.
    Their denominators differ from those for cumulative mineralization. The material
    represents one interval of a single core. The three vials per regime and repeated
    gas observations do not provide independent tundra sites. The oxygen histories
    and added litter amounts varied together. The paper gives no test for this depth
    alone. The incubation measures laboratory production with thawed material.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: samoylov-tundra-permafrost-carbon-partition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tundra permafrost record lacks the Samoylov carbon source comparison
  description: A greater fraction of added sedge carbon and native permafrost carbon
    was mineralized in oxic vessels than in anoxic vessels from the same wet-tundra
    core interval. Gas isotope ratios supplied the carbon-source estimates. Each oxygen
    history also had a different litter addition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field material and its laboratory cumulative and terminal carbon
    mineralization responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the earlier Barrow and Green Cabin studies.
  - Distinguish a single depth interval from vessel replication and the two different
    litter additions.
  - Preserve the distinction between initial and remaining substrate denominators,
    and between the gas series and S3 summary.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
limitations:
- The material represents one interval of a single core. The three vials per regime
  and repeated gas observations do not provide independent tundra sites. The oxygen
  histories and added litter amounts varied together. The paper gives no test for
  this depth alone. The incubation measures laboratory production with thawed material.
- In those vessels the terminal gas series attributed 14.17 ± 2.14% versus 3.50 ±
  0.96% of initial native carbon to mineralized gases in oxic and anoxic material.
  The separate S3 summary gives 14.19% and 3.54%. Both summaries give the same direction.
  The article provides no reconciliation of those small differences.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T154456Z-green-cabin-tundra-permafrost
  relationship: The Barrow temperature-incubation study and the Green Cabin ice-wedge
    subsidence study are separate from the Samoylov substrate and isotope comparisons.
```
