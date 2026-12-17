# Classify the Blodgett mineral-soil PLFA ratio by the assayed material

- Review: 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:23:06.273557Z
- Finished UTC: 2026-12-17T14:24:12.525405Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil extracts. This chemical composition is a measured environmental parameter. The sample-level ratio alone does not establish the fluidity of a bacterial membrane or distinguish physiological adjustment from a shift in community composition.

## Scope And Provenance

One node in the first of two graphs for temperate forest mineral soil. Edge direction, references, evidence text, all other nodes, the Coulissenhieb study, historical records and source membership are retained.

Selection: Of 421 graphs on 141 graph-bearing owners in the 142-owner soil cohort, the Blodgett extract ratio is the only node currently classified as QUALITY. The exact committed audit separately describes each of the 20 QUALITY nodes in the full corpus.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2b6cc40d6f05b8a22459983384b796862b7a12b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ff82e6ad1b | data/habitats/terrestrial/mineral_soil__5474c25b.yaml | generated | temperate forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |

## Scientific And Domain Assessments

### Physicochemical composition of mineral-soil lipid extracts

evidence: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

Zosso et al. (2021) sampled three paired warmed and control blocks after 4.5 years. Warming was about 4 °C at 20–100 cm and about 2.6 °C in the upper 20 cm. The assay compared summed anteiso-branched C14:0, C15:0, C16:0 and C17:0 PLFAs with the corresponding sum of iso homologues in soil lipid extracts. Across the profile the ratio was lower under warming (mixed model, F=7.44, P=.01). Figure 3 reports means and SE of the three plots in each arm. The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil extracts. This chemical composition is a measured environmental parameter. The sample-level ratio alone does not establish the fluidity of a bacterial membrane or distinguish physiological adjustment from a shift in community composition.

## Findings

### F1: A mixed mineral-soil extract ratio was classified as a cellular-component attribute

minor / open / confirmed; issue key: blodgett-mineral-soil-extract-lipid-ratio.

The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil extracts. This chemical composition is a measured environmental parameter. The sample-level ratio alone does not establish the fluidity of a bacterial membrane or distinguish physiological adjustment from a shift in community composition.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the dimensionless PLFA ratio as ENVIRONMENTAL_PARAMETER and identify the measured soil extract in its label.

- Retain all graph and edge identifiers and all evidence.
- Change only the node type and its label, and append the required history.
- Regenerate the native record and preserve the complete separate snow-removal graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum.QUALITY and ENVIRONMENTAL_PARAMETER | supports | QUALITY denotes a measurable cellular-component attribute. ENVIRONMENTAL_PARAMETER denotes a measured physicochemical axis of the habitat. |
| E2 | DOI:10.5194/soil-7-477-2021; Zosso et al., §§2.1–2.3, 3.3 and Figure 3 | supports | Zosso et al. (2021) sampled three paired warmed and control blocks after 4.5 years. Warming was about 4 °C at 20–100 cm and about 2.6 °C in the upper 20 cm. The assay compared summed anteiso-branched C14:0, C15:0, C16:0 and C17:0 PLFAs with the corresponding sum of iso homologues in soil lipid extracts. Across the profile the ratio was lower under warming (mixed model, F=7.44, P=.01). Figure 3 reports means and SE of the three plots in each arm. |
| E3 | data/habitats/terrestrial/mineral_soil__5474c25b.yaml; Blodgett graph, labelled node, description and three edges | supports | One node in the first of two graphs for temperate forest mineral soil. Edge direction, references, evidence text, all other nodes, the Coulissenhieb study, historical records and source membership are retained. The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil extracts. This chemical composition is a measured environmental parameter. The sample-level ratio alone does not establish the fluidity of a bacterial membrane or distinguish physiological adjustment from a shift in community composition. |
| E4 | data/habitats/terrestrial/mineral_soil__5474c25b.yaml; Reproducible census at 5d85e14cfbf16a4bbe432daf2d7a5b47dc7cea8a | supports | Of 421 graphs on 141 graph-bearing owners in the 142-owner soil cohort, the Blodgett extract ratio is the only node currently classified as QUALITY. The exact committed audit separately describes each of the 20 QUALITY nodes in the full corpus. |
| E5 | reviews/structured/20261216T090339Z-fichtelgebirge-mineral-soil-frost/review.yaml; Prior snow-removal study review | supports | One node in the first of two graphs for temperate forest mineral soil. Edge direction, references, evidence text, all other nodes, the Coulissenhieb study, historical records and source membership are retained. |

## Limits And Additional Notes

- One node in the first of two graphs for temperate forest mineral soil. Edge direction, references, evidence text, all other nodes, the Coulissenhieb study, historical records and source membership are retained.
- The original source discusses temperature-related changes in microbial membrane composition as a possible interpretation. The three-pair field experiment did not measure membrane fluidity in individual organisms. The reported treatment test is for the profile model.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio
kind: record
repository: CultureBotAI/HabitatMech
title: Classify the Blodgett mineral-soil PLFA ratio by the assayed material
started_at: '2026-12-17T14:23:06.273557Z'
finished_at: '2026-12-17T14:24:12.525405Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original soil extraction Methods and profile comparison,
    checked the native enum definitions and compared the separate forest-biome graph.
    A second reader independently checked the source and interpretation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid
  fatty acids in mineral-soil extracts. This chemical composition is a measured environmental
  parameter. The sample-level ratio alone does not establish the fluidity of a bacterial
  membrane or distinguish physiological adjustment from a shift in community composition.
source:
  git_revision: c2b6cc40d6f05b8a22459983384b796862b7a12b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
    sha256: ef32ecef1b27d8ef58eaa4e1f7400f2db1329d5826f932c2072ee7489d71db57
    role: target
  - path: reviews/structured/20261216T090339Z-fichtelgebirge-mineral-soil-frost/review.yaml
    sha256: cc325eb8f68243765f2f4e7af356cda4e7f4d58045711d0d436409a7ee2b568c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.ff82e6ad1b
  label: temperate forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
scope:
  description: One node in the first of two graphs for temperate forest mineral soil.
    Edge direction, references, evidence text, all other nodes, the Coulissenhieb
    study, historical records and source membership are retained.
  selection: Of 421 graphs on 141 graph-bearing owners in the 142-owner soil cohort,
    the Blodgett extract ratio is the only node currently classified as QUALITY. The
    exact committed audit separately describes each of the 20 QUALITY nodes in the
    full corpus.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ff82e6ad1b
evidence:
- evidence_id: E1
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum.QUALITY and ENVIRONMENTAL_PARAMETER
  summary: QUALITY denotes a measurable cellular-component attribute. ENVIRONMENTAL_PARAMETER
    denotes a measured physicochemical axis of the habitat.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-17T14:24:12.525405Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/soil-7-477-2021
  locator: Zosso et al., §§2.1–2.3, 3.3 and Figure 3
  summary: Zosso et al. (2021) sampled three paired warmed and control blocks after
    4.5 years. Warming was about 4 °C at 20–100 cm and about 2.6 °C in the upper 20
    cm. The assay compared summed anteiso-branched C14:0, C15:0, C16:0 and C17:0 PLFAs
    with the corresponding sum of iso homologues in soil lipid extracts. Across the
    profile the ratio was lower under warming (mixed model, F=7.44, P=.01). Figure
    3 reports means and SE of the three plots in each arm.
  snapshot_sha256: ad940f8a73da7e32ff60c77b46bb54eda5b2b1122e3eef6c607818580a2e4b0f
  accessed_at: '2026-12-17T14:24:12.525405Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  locator: Blodgett graph, labelled node, description and three edges
  summary: One node in the first of two graphs for temperate forest mineral soil.
    Edge direction, references, evidence text, all other nodes, the Coulissenhieb
    study, historical records and source membership are retained. The Blodgett warming
    study measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil
    extracts. This chemical composition is a measured environmental parameter. The
    sample-level ratio alone does not establish the fluidity of a bacterial membrane
    or distinguish physiological adjustment from a shift in community composition.
  snapshot_sha256: ef32ecef1b27d8ef58eaa4e1f7400f2db1329d5826f932c2072ee7489d71db57
  accessed_at: '2026-12-17T14:24:12.525405Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  locator: Reproducible census at 5d85e14cfbf16a4bbe432daf2d7a5b47dc7cea8a
  summary: Of 421 graphs on 141 graph-bearing owners in the 142-owner soil cohort,
    the Blodgett extract ratio is the only node currently classified as QUALITY. The
    exact committed audit separately describes each of the 20 QUALITY nodes in the
    full corpus.
  snapshot_sha256: f3857475300c5d57bf6f7baca45ae2d9ceb1f3564afa33c3c04a580eb706ec65
  accessed_at: '2026-12-17T14:24:12.525405Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261216T090339Z-fichtelgebirge-mineral-soil-frost/review.yaml
  locator: Prior snow-removal study review
  summary: One node in the first of two graphs for temperate forest mineral soil.
    Edge direction, references, evidence text, all other nodes, the Coulissenhieb
    study, historical records and source membership are retained.
  snapshot_sha256: cc325eb8f68243765f2f4e7af356cda4e7f4d58045711d0d436409a7ee2b568c
  accessed_at: '2026-12-17T14:24:12.525405Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/blodgett-mineral-soil-extract-lipid-ratio/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/blodgett-mineral-soil-extract-lipid-ratio/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/blodgett-mineral-soil-extract-lipid-ratio/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physicochemical composition of mineral-soil lipid extracts
  outcome: supported
  summary: Zosso et al. (2021) sampled three paired warmed and control blocks after
    4.5 years. Warming was about 4 °C at 20–100 cm and about 2.6 °C in the upper 20
    cm. The assay compared summed anteiso-branched C14:0, C15:0, C16:0 and C17:0 PLFAs
    with the corresponding sum of iso homologues in soil lipid extracts. Across the
    profile the ratio was lower under warming (mixed model, F=7.44, P=.01). Figure
    3 reports means and SE of the three plots in each arm. The Blodgett warming study
    measured the anteiso-to-iso ratio of phospholipid fatty acids in mineral-soil
    extracts. This chemical composition is a measured environmental parameter. The
    sample-level ratio alone does not establish the fluidity of a bacterial membrane
    or distinguish physiological adjustment from a shift in community composition.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: blodgett-mineral-soil-extract-lipid-ratio
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: A mixed mineral-soil extract ratio was classified as a cellular-component
    attribute
  description: The Blodgett warming study measured the anteiso-to-iso ratio of phospholipid
    fatty acids in mineral-soil extracts. This chemical composition is a measured
    environmental parameter. The sample-level ratio alone does not establish the fluidity
    of a bacterial membrane or distinguish physiological adjustment from a shift in
    community composition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the dimensionless PLFA ratio as ENVIRONMENTAL_PARAMETER and
    identify the measured soil extract in its label.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all graph and edge identifiers and all evidence.
  - Change only the node type and its label, and append the required history.
  - Regenerate the native record and preserve the complete separate snow-removal graph.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
limitations:
- One node in the first of two graphs for temperate forest mineral soil. Edge direction,
  references, evidence text, all other nodes, the Coulissenhieb study, historical
  records and source membership are retained.
- The original source discusses temperature-related changes in microbial membrane
  composition as a possible interpretation. The three-pair field experiment did not
  measure membrane fluidity in individual organisms. The reported treatment test is
  for the profile model.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T090339Z-fichtelgebirge-mineral-soil-frost
  relationship: Leaves the reviewed Coulissenhieb study and prior source scope intact;
    corrects the type in the earlier Blodgett graph.
```
