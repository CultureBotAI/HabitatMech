# Review dose-specific effects on water-extractable carbon and nitrogen in Fujian forest topsoil

- Review: 20261218T100338Z-fujian-forest-a-horizon-nitrogen-and-soluble-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:55:08.316020Z
- Finished UTC: 2026-12-18T10:03:38.459716Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Low N increased water-extractable organic carbon. High N increased water-extractable organic nitrogen and reduced soil pH. The January A-horizon samples showed no significant treatment differences in extractable ammonium-N or nitrate-N.

## Scope And Provenance

Evaluate A-horizon soil pH and extractable organic and inorganic pools after field N additions in a natural mixed forest.

Selection: At the Castanopsis kawakamii Nature Reserve, twelve field plots were assigned at random to control, low and high nitrogen additions, four plots per arm. The authors sampled five 0–10 cm A-horizon cores per subplot after removing litter in January 2016. Treatments began in November 2012. The four plots per arm provided treatment replication.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 562b1b1d63e31775bc23225947e25812aaff7f42.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.224d905e99 | data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml | generated | subtropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.224d905e99 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.224d905e99 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.224d905e99 | The native validation passed. |

## Scientific And Domain Assessments

### Dose-specific soluble carbon and nitrogen responses in Fujian forest topsoil

graph: concern. Targets: habitatmech:GOLD.224d905e99.

Table 1 gives water-extractable dissolved organic carbon of 41.93 ± 12.36, 66.80 ± 3.43 and 39.88 ± 8.03 mg/kg soil in controls, low N and high N (mean ± SD, n = 4). Low N differed from both other arms by Tukey’s test, and control and high N shared a letter. The N-treatments-versus-control contrast was P = 0.003. In control, low-N and high-N plots, Table 1 reports water-extractable dissolved organic nitrogen of 49.95 ± 5.32, 58.66 ± 6.98 and 132.32 ± 12.93 mg/kg soil. Only the high-N treatment had a distinct Tukey group. The contrast comparing the N treatments with controls had P &lt; 0.001. Table 1 gives soil pH in water of 4.08 ± 0.06 (a), 3.97 ± 0.09 (ab) and 3.95 ± 0.09 (b) in control, low-N and high-N plots. The Tukey comparison between control and high N met P &lt; 0.05. The separate contrast of the N treatments with control gave P = 0.096. These are means ± SD for four plots per arm.

## Findings

### F1: The existing graph omits the dose-specific soil chemical responses of the sampled mineral horizon

minor / open / confirmed; issue key: fujian-forest-a-horizon-nitrogen-and-soluble-carbon.

Low N increased water-extractable organic carbon. High N increased water-extractable organic nitrogen and reduced soil pH. The January A-horizon samples showed no significant treatment differences in extractable ammonium-N or nitrate-N.

## Recommended Actions And Acceptance Checks

### ACT1

Add the low-N comparison and the measured organic carbon, organic nitrogen, pH and inorganic nitrogen contrasts. Preserve the earlier lipid evidence.

- Check the dose, units, four-plot standard deviations and treatment letters for each response.
- Distinguish the pooled pH contrast from the control versus high-N Tukey comparison.
- Preserve the three prior study edges, two other graphs and original field-study identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.3390/f10050435; Zhou et al. Methods §§2.1–2.3, 2.7–2.8 and Results §3.1 | supports | At the Castanopsis kawakamii Nature Reserve, twelve field plots were assigned at random to control, low and high nitrogen additions, four plots per arm. The authors sampled five 0–10 cm A-horizon cores per subplot after removing litter in January 2016. Treatments began in November 2012. The four plots per arm provided treatment replication. |
| E2 | https://doi.org/10.3390/f10050435; Original Methods p. 3, plot allocation and A-horizon sampling | supports | At the Castanopsis kawakamii Nature Reserve, twelve field plots were assigned at random to control, low and high nitrogen additions, four plots per arm. The authors sampled five 0–10 cm A-horizon cores per subplot after removing litter in January 2016. Treatments began in November 2012. The four plots per arm provided treatment replication. |
| E3 | https://doi.org/10.3390/f10050435; Table 1, means with SD and Tukey grouping alongside pooled contrast | supports | Table 1 gives water-extractable dissolved organic carbon of 41.93 ± 12.36, 66.80 ± 3.43 and 39.88 ± 8.03 mg/kg soil in controls, low N and high N (mean ± SD, n = 4). Low N differed from both other arms by Tukey’s test, and control and high N shared a letter. The N-treatments-versus-control contrast was P = 0.003. In control, low-N and high-N plots, Table 1 reports water-extractable dissolved organic nitrogen of 49.95 ± 5.32, 58.66 ± 6.98 and 132.32 ± 12.93 mg/kg soil. Only the high-N treatment had a distinct Tukey group. The contrast comparing the N treatments with controls had P &lt; 0.001. Table 1 gives soil pH in water of 4.08 ± 0.06 (a), 3.97 ± 0.09 (ab) and 3.95 ± 0.09 (b) in control, low-N and high-N plots. The Tukey comparison between control and high N met P &lt; 0.05. The separate contrast of the N treatments with control gave P = 0.096. These are means ± SD for four plots per arm. The January samples contained 10.79 ± 2.50, 7.21 ± 0.96 and 9.57 ± 4.21 mg extractable ammonium-N/kg soil in control, low-N and high-N plots. Table 1 and Results §3.1 report no significant treatment difference. The separate N-treatments-versus-control contrast had P = 0.053. Table 1 gives 1.37 ± 0.32, 1.62 ± 0.53 and 1.59 ± 0.57 mg extractable nitrate-N/kg soil in control, low-N and high-N plots. Results §3.1 reports no significant treatment difference, and the contrast of the N treatments with controls gave P = 0.070. |

## Limits And Additional Notes

- One forest stand supplied the plots. The five cores per subplot were subsamples.
- Extractable carbon and nitrogen are operationally defined soil pool concentrations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T100338Z-fujian-forest-a-horizon-nitrogen-and-soluble-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Review dose-specific effects on water-extractable carbon and nitrogen in Fujian
  forest topsoil
started_at: '2026-12-18T09:55:08.316020Z'
finished_at: '2026-12-18T10:03:38.459716Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original Table 1 cells, dispersion,
    treatment letters and separate contrast P values against the stated sampling and
    analysis design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Low N increased water-extractable organic carbon. High N increased water-extractable
  organic nitrogen and reduced soil pH. The January A-horizon samples showed no significant
  treatment differences in extractable ammonium-N or nitrate-N.
source:
  git_revision: 562b1b1d63e31775bc23225947e25812aaff7f42
  state: git_commit
  inputs:
  - path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    sha256: 54aaffb9a696848972622989a2fe2fc59c5f961db991fdfa0f15651fe067accb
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
  - path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
    sha256: ac8fad7a85558a443507dd86c8de1affa842e2900ce9237370f678985ca8a1f8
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T195503Z-zhejiang-subtropical-forest-a-horizon-and-adjacent-tea-soil/review.yaml
    sha256: 051538d14a91459961f89ca947e931629b3c47456b74d557d8124629f1cd40b3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.224d905e99
  label: subtropical forest soil A horizon
  path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Evaluate A-horizon soil pH and extractable organic and inorganic pools
    after field N additions in a natural mixed forest.
  selection: At the Castanopsis kawakamii Nature Reserve, twelve field plots were
    assigned at random to control, low and high nitrogen additions, four plots per
    arm. The authors sampled five 0–10 cm A-horizon cores per subplot after removing
    litter in January 2016. Treatments began in November 2012. The four plots per
    arm provided treatment replication.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.224d905e99
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.3390/f10050435
  locator: Zhou et al. Methods §§2.1–2.3, 2.7–2.8 and Results §3.1
  summary: At the Castanopsis kawakamii Nature Reserve, twelve field plots were assigned
    at random to control, low and high nitrogen additions, four plots per arm. The
    authors sampled five 0–10 cm A-horizon cores per subplot after removing litter
    in January 2016. Treatments began in November 2012. The four plots per arm provided
    treatment replication.
  snapshot_sha256: 4201b774943b7f519c8652a68632331126c8a332980e09d6e802267f046cd916
  accessed_at: '2026-12-18T10:03:38.459716Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/f10050435
  locator: Original Methods p. 3, plot allocation and A-horizon sampling
  summary: At the Castanopsis kawakamii Nature Reserve, twelve field plots were assigned
    at random to control, low and high nitrogen additions, four plots per arm. The
    authors sampled five 0–10 cm A-horizon cores per subplot after removing litter
    in January 2016. Treatments began in November 2012. The four plots per arm provided
    treatment replication.
  snapshot_sha256: d1391387159fa71f2985b1a088938e1dda0f26bc11af5c08c0cfcd27183be43f
  accessed_at: '2026-12-18T10:03:38.459716Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f10050435
  locator: Table 1, means with SD and Tukey grouping alongside pooled contrast
  summary: Table 1 gives water-extractable dissolved organic carbon of 41.93 ± 12.36,
    66.80 ± 3.43 and 39.88 ± 8.03 mg/kg soil in controls, low N and high N (mean ±
    SD, n = 4). Low N differed from both other arms by Tukey’s test, and control and
    high N shared a letter. The N-treatments-versus-control contrast was P = 0.003.
    In control, low-N and high-N plots, Table 1 reports water-extractable dissolved
    organic nitrogen of 49.95 ± 5.32, 58.66 ± 6.98 and 132.32 ± 12.93 mg/kg soil.
    Only the high-N treatment had a distinct Tukey group. The contrast comparing the
    N treatments with controls had P < 0.001. Table 1 gives soil pH in water of 4.08
    ± 0.06 (a), 3.97 ± 0.09 (ab) and 3.95 ± 0.09 (b) in control, low-N and high-N
    plots. The Tukey comparison between control and high N met P < 0.05. The separate
    contrast of the N treatments with control gave P = 0.096. These are means ± SD
    for four plots per arm. The January samples contained 10.79 ± 2.50, 7.21 ± 0.96
    and 9.57 ± 4.21 mg extractable ammonium-N/kg soil in control, low-N and high-N
    plots. Table 1 and Results §3.1 report no significant treatment difference. The
    separate N-treatments-versus-control contrast had P = 0.053. Table 1 gives 1.37
    ± 0.32, 1.62 ± 0.53 and 1.59 ± 0.57 mg extractable nitrate-N/kg soil in control,
    low-N and high-N plots. Results §3.1 reports no significant treatment difference,
    and the contrast of the N treatments with controls gave P = 0.070.
  snapshot_sha256: 751a85fd6b49ed597387366c811d0e41b31c879bd7af2ffbfaf89642071fde87
  accessed_at: '2026-12-18T10:03:38.459716Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fujian-forest-a-horizon-nitrogen-and-soluble-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fujian-forest-a-horizon-nitrogen-and-soluble-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fujian-forest-a-horizon-nitrogen-and-soluble-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Dose-specific soluble carbon and nitrogen responses in Fujian forest topsoil
  outcome: concern
  summary: Table 1 gives water-extractable dissolved organic carbon of 41.93 ± 12.36,
    66.80 ± 3.43 and 39.88 ± 8.03 mg/kg soil in controls, low N and high N (mean ±
    SD, n = 4). Low N differed from both other arms by Tukey’s test, and control and
    high N shared a letter. The N-treatments-versus-control contrast was P = 0.003.
    In control, low-N and high-N plots, Table 1 reports water-extractable dissolved
    organic nitrogen of 49.95 ± 5.32, 58.66 ± 6.98 and 132.32 ± 12.93 mg/kg soil.
    Only the high-N treatment had a distinct Tukey group. The contrast comparing the
    N treatments with controls had P < 0.001. Table 1 gives soil pH in water of 4.08
    ± 0.06 (a), 3.97 ± 0.09 (ab) and 3.95 ± 0.09 (b) in control, low-N and high-N
    plots. The Tukey comparison between control and high N met P < 0.05. The separate
    contrast of the N treatments with control gave P = 0.096. These are means ± SD
    for four plots per arm.
  target_ids:
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: fujian-forest-a-horizon-nitrogen-and-soluble-carbon
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The existing graph omits the dose-specific soil chemical responses of the
    sampled mineral horizon
  description: Low N increased water-extractable organic carbon. High N increased
    water-extractable organic nitrogen and reduced soil pH. The January A-horizon
    samples showed no significant treatment differences in extractable ammonium-N
    or nitrate-N.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.224d905e99
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the low-N comparison and the measured organic carbon, organic nitrogen,
    pH and inorganic nitrogen contrasts. Preserve the earlier lipid evidence.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the dose, units, four-plot standard deviations and treatment letters for
    each response.
  - Distinguish the pooled pH contrast from the control versus high-N Tukey comparison.
  - Preserve the three prior study edges, two other graphs and original field-study
    identity.
  target_ids:
  - habitatmech:GOLD.224d905e99
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- One forest stand supplied the plots. The five cores per subplot were subsamples.
- Extractable carbon and nitrogen are operationally defined soil pool concentrations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T195503Z-zhejiang-subtropical-forest-a-horizon-and-adjacent-tea-soil
  relationship: Preserves the Zhejiang Ah comparison while extending the previous
    field nitrogen treatment study on the same subtropical forest A-horizon record.
```
