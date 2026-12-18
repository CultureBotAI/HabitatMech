# Review soil pH and nitrate reversals in the Moorepark pasture A horizon

- Review: 20261218T092344Z-moorepark-pasture-a-horizon-ph-and-nitrate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:22:18.191976Z
- Finished UTC: 2026-12-18T09:23:44.926374Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In urea-treated pasture A-horizon cores, near-saturated soil had lower pH and more extractable nitrate than field-capacity soil on day 21. Both comparisons reversed by day 63.

## Scope And Provenance

Compare soil acidity and extractable nitrate at common nitrogen input over the controlled moisture time course.

Selection: Clough and colleagues sampled 5–20 cm of an A horizon in one County Cork dairy pasture. They compared repacked soil at −1 and −10 kPa with the same urea addition. Each visit used four separate cores per treatment for soil chemistry. The gas series used repeated measurements of the final batch. A flat-surface electrode measured soil pH. The nitrate results were normalized to dry soil mass.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da7b4c2fe2ce42e89bc86186b01c39bf1bf57133.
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

### Timing and reversal of the moisture effect on pasture A-horizon pH and nitrate

graph: concern. Targets: habitatmech:GOLD.ed11bccaa8.

In Fig. 2, the urea-treated soil at −1/−10 kPa reached pH 8.57/8.78 on day 3. The moisture contrast was nonsignificant at that visit. Near-saturated soil was more acidic on days 21 (about 6.25/7.8) and 35 (about 5.35/6.65), P &lt; 0.001 at both visits. The order reversed on day 63 (about 6.2/5.7, P &lt; 0.05). The symbols represent means of four cores with SE. The pooled unamended pH was 5.49 ± 0.11 SD. In Fig. 4c, near-saturated and field-capacity urea-treated cores at −1/−10 kPa had approximately 175/75 µg nitrate-N per gram dry soil on day 21 (P &lt; 0.001). At day 35 the plotted means were about 430/335 and the contrast was nonsignificant. At day 63 the order reversed, about 220/375 µg nitrate-N per gram dry soil (P &lt; 0.01). Each plotted mean represents four destructively sampled cores with SE. These are extractable soil nitrate concentrations.

## Findings

### F1: Soil chemistry changes direction during the existing moisture experiment

minor / open / confirmed; issue key: moorepark-pasture-a-horizon-ph-and-nitrate.

In urea-treated pasture A-horizon cores, near-saturated soil had lower pH and more extractable nitrate than field-capacity soil on day 21. Both comparisons reversed by day 63.

## Recommended Actions And Acceptance Checks

### ACT1

Retain the three gas-study edges and add the two temporal responses in the sampled A-horizon soil.

- Check both moisture arms on days 21, 35 and 63, including the nonsignificant nitrate contrast.
- Verify the dry-soil denominator, destructive replicate count and four-core SE.
- Preserve the earlier gas evidence and both other studies on this A-horizon record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1038/s41598-017-02278-y; Clough et al., Methods pp. 9–10 and Results pp. 3–4 | supports | Clough and colleagues sampled 5–20 cm of an A horizon in one County Cork dairy pasture. They compared repacked soil at −1 and −10 kPa with the same urea addition. Each visit used four separate cores per treatment for soil chemistry. The gas series used repeated measurements of the final batch. A flat-surface electrode measured soil pH. The nitrate results were normalized to dry soil mass. |
| E2 | https://doi.org/10.1038/s41598-017-02278-y; Fig. 2 and p. 3 Results, moisture pairs with urea | supports | In Fig. 2, the urea-treated soil at −1/−10 kPa reached pH 8.57/8.78 on day 3. The moisture contrast was nonsignificant at that visit. Near-saturated soil was more acidic on days 21 (about 6.25/7.8) and 35 (about 5.35/6.65), P &lt; 0.001 at both visits. The order reversed on day 63 (about 6.2/5.7, P &lt; 0.05). The symbols represent means of four cores with SE. The pooled unamended pH was 5.49 ± 0.11 SD. |
| E3 | https://doi.org/10.1038/s41598-017-02278-y; Fig. 4c and accompanying Results pp. 3–4 | supports | In Fig. 4c, near-saturated and field-capacity urea-treated cores at −1/−10 kPa had approximately 175/75 µg nitrate-N per gram dry soil on day 21 (P &lt; 0.001). At day 35 the plotted means were about 430/335 and the contrast was nonsignificant. At day 63 the order reversed, about 220/375 µg nitrate-N per gram dry soil (P &lt; 0.01). Each plotted mean represents four destructively sampled cores with SE. These are extractable soil nitrate concentrations. |

## Limits And Additional Notes

- The soil came from one pasture. Separate repacked laboratory cores supplied each destructive visit.
- Extractable nitrate is a pool. The treatment does not measure a field nitrification or leaching rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T092344Z-moorepark-pasture-a-horizon-ph-and-nitrate
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil pH and nitrate reversals in the Moorepark pasture A horizon
started_at: '2026-12-18T09:22:18.191976Z'
finished_at: '2026-12-18T09:23:44.926374Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked both figures, dry-mass normalization,
    destructive core count and within-date tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In urea-treated pasture A-horizon cores, near-saturated soil had lower pH
  and more extractable nitrate than field-capacity soil on day 21. Both comparisons
  reversed by day 63.
source:
  git_revision: da7b4c2fe2ce42e89bc86186b01c39bf1bf57133
  state: git_commit
  inputs:
  - path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    sha256: 5a1e21c9929a7804eb6dadde4f9533c13454c84003f64e6596cee254bdb167e0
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
  - path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
    sha256: 1b32168076e6a8387cbf229f28cc8922c647c7c0530038f865114c890cdd960b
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
  - path: reviews/structured/20261217T224640Z-hainich-pasture-a-horizon-microbial-lipids-and-diversity/review.yaml
    sha256: 39a481f7aafd391521d0f15b49fe3ac4ddddad15bb78b4d99be942f81c2aa953
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Compare soil acidity and extractable nitrate at common nitrogen input
    over the controlled moisture time course.
  selection: Clough and colleagues sampled 5–20 cm of an A horizon in one County Cork
    dairy pasture. They compared repacked soil at −1 and −10 kPa with the same urea
    addition. Each visit used four separate cores per treatment for soil chemistry.
    The gas series used repeated measurements of the final batch. A flat-surface electrode
    measured soil pH. The nitrate results were normalized to dry soil mass.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ed11bccaa8
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-02278-y
  locator: Clough et al., Methods pp. 9–10 and Results pp. 3–4
  summary: Clough and colleagues sampled 5–20 cm of an A horizon in one County Cork
    dairy pasture. They compared repacked soil at −1 and −10 kPa with the same urea
    addition. Each visit used four separate cores per treatment for soil chemistry.
    The gas series used repeated measurements of the final batch. A flat-surface electrode
    measured soil pH. The nitrate results were normalized to dry soil mass.
  snapshot_sha256: 372cbc74ab4f2237f0ed7c2cb17aceafce22185f611d3ce61d7b33b22a122a56
  accessed_at: '2026-12-18T09:23:44.926374Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-02278-y
  locator: Fig. 2 and p. 3 Results, moisture pairs with urea
  summary: In Fig. 2, the urea-treated soil at −1/−10 kPa reached pH 8.57/8.78 on
    day 3. The moisture contrast was nonsignificant at that visit. Near-saturated
    soil was more acidic on days 21 (about 6.25/7.8) and 35 (about 5.35/6.65), P <
    0.001 at both visits. The order reversed on day 63 (about 6.2/5.7, P < 0.05).
    The symbols represent means of four cores with SE. The pooled unamended pH was
    5.49 ± 0.11 SD.
  snapshot_sha256: bfffe17e4c2b33f3745d2a0cf2f633b0a70e3d89dbc9009d9ee99dd0eb3f5b58
  accessed_at: '2026-12-18T09:23:44.926374Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-02278-y
  locator: Fig. 4c and accompanying Results pp. 3–4
  summary: In Fig. 4c, near-saturated and field-capacity urea-treated cores at −1/−10
    kPa had approximately 175/75 µg nitrate-N per gram dry soil on day 21 (P < 0.001).
    At day 35 the plotted means were about 430/335 and the contrast was nonsignificant.
    At day 63 the order reversed, about 220/375 µg nitrate-N per gram dry soil (P
    < 0.01). Each plotted mean represents four destructively sampled cores with SE.
    These are extractable soil nitrate concentrations.
  snapshot_sha256: 2fd213f6eaa6d64aa0b227c99aed08eb1d5564318efa2ce8a8984f18da59b3af
  accessed_at: '2026-12-18T09:23:44.926374Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moorepark-pasture-a-horizon-ph-and-nitrate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moorepark-pasture-a-horizon-ph-and-nitrate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moorepark-pasture-a-horizon-ph-and-nitrate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Timing and reversal of the moisture effect on pasture A-horizon pH and nitrate
  outcome: concern
  summary: In Fig. 2, the urea-treated soil at −1/−10 kPa reached pH 8.57/8.78 on
    day 3. The moisture contrast was nonsignificant at that visit. Near-saturated
    soil was more acidic on days 21 (about 6.25/7.8) and 35 (about 5.35/6.65), P <
    0.001 at both visits. The order reversed on day 63 (about 6.2/5.7, P < 0.05).
    The symbols represent means of four cores with SE. The pooled unamended pH was
    5.49 ± 0.11 SD. In Fig. 4c, near-saturated and field-capacity urea-treated cores
    at −1/−10 kPa had approximately 175/75 µg nitrate-N per gram dry soil on day 21
    (P < 0.001). At day 35 the plotted means were about 430/335 and the contrast was
    nonsignificant. At day 63 the order reversed, about 220/375 µg nitrate-N per gram
    dry soil (P < 0.01). Each plotted mean represents four destructively sampled cores
    with SE. These are extractable soil nitrate concentrations.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: moorepark-pasture-a-horizon-ph-and-nitrate
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Soil chemistry changes direction during the existing moisture experiment
  description: In urea-treated pasture A-horizon cores, near-saturated soil had lower
    pH and more extractable nitrate than field-capacity soil on day 21. Both comparisons
    reversed by day 63.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retain the three gas-study edges and add the two temporal responses
    in the sampled A-horizon soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check both moisture arms on days 21, 35 and 63, including the nonsignificant nitrate
    contrast.
  - Verify the dry-soil denominator, destructive replicate count and four-core SE.
  - Preserve the earlier gas evidence and both other studies on this A-horizon record.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The soil came from one pasture. Separate repacked laboratory cores supplied each
  destructive visit.
- Extractable nitrate is a pool. The treatment does not measure a field nitrification
  or leaching rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T224640Z-hainich-pasture-a-horizon-microbial-lipids-and-diversity
  relationship: Builds on the Hainich pasture A-horizon review while extending the
    previously documented Moorepark experiment.
```
