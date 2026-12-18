# Review methane measurements in the Capay rice-soil greenhouse experiment

- Review: 20261218T044746Z-capay-rice-soil-whole-pot-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:45:37.438046Z
- Finished UTC: 2026-12-18T04:47:46.115834Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Supplementary Figure 3b reports the area under each tub’s emission-rate curve in arbitrary units. The archived values for five tubs per planted group give means ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and 92.61 ± 9.11 for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The four-group analysis gave F(3,14) = 38.38, P &lt; 0.0001. The supplementary figure assigns each group a different letter under Tukey comparisons at P &lt; 0.05. The separate 2022 experiment sampled a different combination of lines at four visits. No tub integral for PSY1-9 appears in the archived 2024 comparison.

## Scope And Provenance

Measured greenhouse pot emissions and tub-level integration in the first paddy field soil graph.

Selection: The ENVO paddy field soil record contains four graphs. This assessment addresses the Capay soil in the first graph, retaining the three independent paddy studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89121e3a83ad2c1f750c17d3e70aec759ace8ad2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005740 | The native validation passed. |
| overlay | passed | True | ENVO:00005740 | The native validation passed. |
| strict | passed | True | ENVO:00005740 | The native validation passed. |

## Scientific And Domain Assessments

### Endpoint, measurement units and experimental unit for the greenhouse gas response

graph: concern. Targets: ENVO:00005740.

Shi et al. compared net methane emissions from pots containing 2 kg of submerged Capay-series rice-field soil collected in Davis, California. In the spring–summer 2024 greenhouse experiment, the researchers measured pots planted with Kitaake, PSY1-17 or PSY2-34 and unplanted soil controls. Individual plants were removed at successive visits. The authors integrated the emission-rate series by tub. Supplementary Figure 3a and its Source Data sheet report emission rates in mg CH₄ m⁻² h⁻¹. At the final listed observation, day 73 after transplanting, the means ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17, 1.4267 ± 0.3389 for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet gives group summaries for each visit. It has 13 dated rows from day 10 to day 73. The Methods describe 12 visits in 2024 and the Results describe a 70-day growth period. Supplementary Figure 3b reports the area under each tub’s emission-rate curve in arbitrary units. The archived values for five tubs per planted group give means ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and 92.61 ± 9.11 for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The chamber measured net gas release from the whole planted pot. The flux alone does not separate methane production, oxidation or transport through rice plants. The paper’s July 2026 correction adds a funding acknowledgement.

## Findings

### F1: The graph classifies emissions from a planted pot as a microbial community process

minor / open / confirmed; issue key: capay-rice-soil-whole-pot-methane.

The whole-pot chamber result integrates multiple contributors. Its cumulative endpoint is a tub-level area under a curve in arbitrary units, with different denominators in the planted and unplanted groups.

## Recommended Actions And Acceptance Checks

### ACT1

Represent net methane emission as a measured environmental parameter and record the two tested line contrasts using the published tub-level integrals.

- Keep all three existing edges, all four nodes, and the other three paddy studies.
- Verify the four group means, contributing tubs, last observation, units and reported tests against the archived workbook.
- Distinguish the 2024 series from the separate four-visit 2022 experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1038/s41467-026-68640-9; Methane emission measurements and change history | supports | Shi et al. compared net methane emissions from pots containing 2 kg of submerged Capay-series rice-field soil collected in Davis, California. In the spring–summer 2024 greenhouse experiment, the researchers measured pots planted with Kitaake, PSY1-17 or PSY2-34 and unplanted soil controls. Individual plants were removed at successive visits. The authors integrated the emission-rate series by tub. The chamber measured net gas release from the whole planted pot. The flux alone does not separate methane production, oxidation or transport through rice plants. The paper’s July 2026 correction adds a funding acknowledgement. |
| E2 | DOI:10.1038/s41467-026-68640-9; Supplementary Figure 3a–b, original PDF page 4 | supports | Supplementary Figure 3a and its Source Data sheet report emission rates in mg CH₄ m⁻² h⁻¹. At the final listed observation, day 73 after transplanting, the means ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17, 1.4267 ± 0.3389 for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet gives group summaries for each visit. It has 13 dated rows from day 10 to day 73. The Methods describe 12 visits in 2024 and the Results describe a 70-day growth period. The four-group analysis gave F(3,14) = 38.38, P &lt; 0.0001. The supplementary figure assigns each group a different letter under Tukey comparisons at P &lt; 0.05. The separate 2022 experiment sampled a different combination of lines at four visits. No tub integral for PSY1-9 appears in the archived 2024 comparison. |
| E3 | DOI:10.1038/s41467-026-68640-9; Source Data, Suppl. Fig. 3, C3:K16 and B19:M25 | supports | Supplementary Figure 3b reports the area under each tub’s emission-rate curve in arbitrary units. The archived values for five tubs per planted group give means ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and 92.61 ± 9.11 for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The two percentages computed against the Kitaake mean are 37.10% and 58.46%. |

## Limits And Additional Notes

- The chamber measured net gas release from the whole planted pot. The flux alone does not separate methane production, oxidation or transport through rice plants. The paper’s July 2026 correction adds a funding acknowledgement.
- Supplementary Figure 3a and its Source Data sheet report emission rates in mg CH₄ m⁻² h⁻¹. At the final listed observation, day 73 after transplanting, the means ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17, 1.4267 ± 0.3389 for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet gives group summaries for each visit. It has 13 dated rows from day 10 to day 73. The Methods describe 12 visits in 2024 and the Results describe a 70-day growth period.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T044746Z-capay-rice-soil-whole-pot-methane
kind: record
repository: CultureBotAI/HabitatMech
title: Review methane measurements in the Capay rice-soil greenhouse experiment
started_at: '2026-12-18T04:45:37.438046Z'
finished_at: '2026-12-18T04:47:46.115834Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article and its published correction, inspected
    the original supplementary figure and independently reduced all recorded tub integrals
    in the archived Source Data workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Supplementary Figure 3b reports the area under each tub’s emission-rate curve
  in arbitrary units. The archived values for five tubs per planted group give means
  ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and 92.61 ± 9.11
  for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The four-group analysis gave
  F(3,14) = 38.38, P < 0.0001. The supplementary figure assigns each group a different
  letter under Tukey comparisons at P < 0.05. The separate 2022 experiment sampled
  a different combination of lines at four visits. No tub integral for PSY1-9 appears
  in the archived 2024 comparison.
source:
  git_revision: 89121e3a83ad2c1f750c17d3e70aec759ace8ad2
  state: git_commit
  inputs:
  - path: curation/causal_graphs/paddy_field_soil.yaml
    sha256: 038693fc3ecd7e98494508b049cae12265fa324c10a3927ca40c82a32998b5ff
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: c76e5aff51bd98861938a32b7a2b6ea61d129d3073984dc9aac58d0477d63a9b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T232318Z-lombardy-paddy-field-soil-porewater-iron/review.yaml
    sha256: fe0fa9485ba6d9a500a518406a9be99cd4a5475c0cb0c2ec15f0542a3310a0c8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005740
  label: paddy field soil
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Measured greenhouse pot emissions and tub-level integration in the
    first paddy field soil graph.
  selection: The ENVO paddy field soil record contains four graphs. This assessment
    addresses the Capay soil in the first graph, retaining the three independent paddy
    studies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1038/s41467-026-68640-9
  locator: Methane emission measurements and change history
  summary: Shi et al. compared net methane emissions from pots containing 2 kg of
    submerged Capay-series rice-field soil collected in Davis, California. In the
    spring–summer 2024 greenhouse experiment, the researchers measured pots planted
    with Kitaake, PSY1-17 or PSY2-34 and unplanted soil controls. Individual plants
    were removed at successive visits. The authors integrated the emission-rate series
    by tub. The chamber measured net gas release from the whole planted pot. The flux
    alone does not separate methane production, oxidation or transport through rice
    plants. The paper’s July 2026 correction adds a funding acknowledgement.
  snapshot_sha256: ca1222186cb9dbc6ab76a035190fc1e01ca82fee0c7d730d21f4f2f381d040d0
  accessed_at: '2026-12-18T04:47:46.115834Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s41467-026-68640-9
  locator: Supplementary Figure 3a–b, original PDF page 4
  summary: Supplementary Figure 3a and its Source Data sheet report emission rates
    in mg CH₄ m⁻² h⁻¹. At the final listed observation, day 73 after transplanting,
    the means ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17,
    1.4267 ± 0.3389 for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet
    gives group summaries for each visit. It has 13 dated rows from day 10 to day
    73. The Methods describe 12 visits in 2024 and the Results describe a 70-day growth
    period. The four-group analysis gave F(3,14) = 38.38, P < 0.0001. The supplementary
    figure assigns each group a different letter under Tukey comparisons at P < 0.05.
    The separate 2022 experiment sampled a different combination of lines at four
    visits. No tub integral for PSY1-9 appears in the archived 2024 comparison.
  snapshot_sha256: 00036a088788b182315e9810e0598850d34f633cf0887e057eadc97fc06bdd33
  accessed_at: '2026-12-18T04:47:46.115834Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/s41467-026-68640-9
  locator: Source Data, Suppl. Fig. 3, C3:K16 and B19:M25
  summary: Supplementary Figure 3b reports the area under each tub’s emission-rate
    curve in arbitrary units. The archived values for five tubs per planted group
    give means ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and
    92.61 ± 9.11 for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The two percentages
    computed against the Kitaake mean are 37.10% and 58.46%.
  snapshot_sha256: b22c1036033eef283d3a438dfb098e3679af2f18352a41de8c433e41bd154020
  accessed_at: '2026-12-18T04:47:46.115834Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/capay-rice-soil-whole-pot-methane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/capay-rice-soil-whole-pot-methane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/capay-rice-soil-whole-pot-methane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Endpoint, measurement units and experimental unit for the greenhouse gas
    response
  outcome: concern
  summary: Shi et al. compared net methane emissions from pots containing 2 kg of
    submerged Capay-series rice-field soil collected in Davis, California. In the
    spring–summer 2024 greenhouse experiment, the researchers measured pots planted
    with Kitaake, PSY1-17 or PSY2-34 and unplanted soil controls. Individual plants
    were removed at successive visits. The authors integrated the emission-rate series
    by tub. Supplementary Figure 3a and its Source Data sheet report emission rates
    in mg CH₄ m⁻² h⁻¹. At the final listed observation, day 73 after transplanting,
    the means ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17,
    1.4267 ± 0.3389 for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet
    gives group summaries for each visit. It has 13 dated rows from day 10 to day
    73. The Methods describe 12 visits in 2024 and the Results describe a 70-day growth
    period. Supplementary Figure 3b reports the area under each tub’s emission-rate
    curve in arbitrary units. The archived values for five tubs per planted group
    give means ± SEM of 222.94 ± 19.19 for Kitaake, 140.24 ± 11.84 for PSY1-17 and
    92.61 ± 9.11 for PSY2-34. Three unplanted tubs give 5.15 ± 1.03. The chamber measured
    net gas release from the whole planted pot. The flux alone does not separate methane
    production, oxidation or transport through rice plants. The paper’s July 2026
    correction adds a funding acknowledgement.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: capay-rice-soil-whole-pot-methane
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph classifies emissions from a planted pot as a microbial community
    process
  description: The whole-pot chamber result integrates multiple contributors. Its
    cumulative endpoint is a tub-level area under a curve in arbitrary units, with
    different denominators in the planted and unplanted groups.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent net methane emission as a measured environmental parameter
    and record the two tested line contrasts using the published tub-level integrals.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep all three existing edges, all four nodes, and the other three paddy studies.
  - Verify the four group means, contributing tubs, last observation, units and reported
    tests against the archived workbook.
  - Distinguish the 2024 series from the separate four-visit 2022 experiment.
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- The chamber measured net gas release from the whole planted pot. The flux alone
  does not separate methane production, oxidation or transport through rice plants.
  The paper’s July 2026 correction adds a funding acknowledgement.
- Supplementary Figure 3a and its Source Data sheet report emission rates in mg CH₄
  m⁻² h⁻¹. At the final listed observation, day 73 after transplanting, the means
  ± SEM were 2.3125 ± 0.3499 for Kitaake, 1.9920 ± 0.3964 for PSY1-17, 1.4267 ± 0.3389
  for PSY2-34 and 0.3150 ± 0.1850 for unplanted soil. This sheet gives group summaries
  for each visit. It has 13 dated rows from day 10 to day 73. The Methods describe
  12 visits in 2024 and the Results describe a 70-day growth period.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T232318Z-lombardy-paddy-field-soil-porewater-iron
  relationship: Preserves the separately measured Lombardy porewater iron study and
    the prior paddy field soil evidence.
```
