# Drained mass of canned field peas and firmness of packaged green olives

- Review: 20261218T220659Z-packed-food-soil-grown-product-and-container-source
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T22:05:11.355511Z
- Finished UTC: 2026-12-18T22:06:59.913278Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seed maturity affected the drained mass of canned southern peas from one field. A separate packaging experiment compared fruit firmness and cover-brine pH across salt mixtures in one lot of Spanish-style green olives.

## Scope And Provenance

BacDive accession 1417 names canned peas without specifying the pea species. Stephens and Griffiths studied California Blackeye No. 5 southern peas harvested from the same one-acre planting on 13, 16 and 23 May 1955. They compared green immature and white mature seed fractions at matched initial fill masses after three months in cans. The six cans per cell came from the same harvest. The paper gives no field soil chemistry. BacDive accessions 130544 and 130545 describe spoiled packaged Spanish-style green olives. López-López and colleagues independently obtained one 20-kg lot of Spanish-style Manzanilla olives from a supplier in Huévar, Seville, from the 2018/19 season. They compared 14 salt-mixture packaging runs and a conventional control in glass containers after two months. The authors identify the supplier and season but give no individual orchard or soil analysis. They did not describe the experimental fruit as spoiled.

Selection: The packaging category has 47 frozen strain assertions. BacDive 1417 names canned peas, and 130544 and 130545 name packaged Spanish-style green olives. The crop and package experiments have independent provenance. Other members include meat, canning wastewater and bottling surfaces.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.2acf2810c5 | data/habitats/other/bottled_canned_packed_food.yaml | generated | Bottled,-canned,-packed-food |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.2acf2810c5 | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.2acf2810c5 | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.2acf2810c5 | The native validation passed. |

## Scientific And Domain Assessments

### Drained mass of canned field peas and firmness of packaged green olives

evidence: supported. Targets: habitatmech:BACDIVE.2acf2810c5.

Table 1 reports actual drained pea mass. At an initial 210 g per can, the green immature and white mature fractions yielded 224 and 246 g on 13 May, 240 and 267 g on 16 May, and 241 and 271 g on 23 May. At an initial 240 g the corresponding pairs were 268 and 284, 273 and 300, and 272 and 312 g. Each cell contains six cans. The paper gives no dispersion or significance test for these contrasts. The separate prediction from tenderometer readings has its own denominator. Table 3 gives shear force per gram of olive pulp, based on 20 pitted fruits per firmness mean. At the same nominal KCl level, calcium-containing runs 2 and 9 gave 19.14 ± 1.26 and 18.64 ± 0.09 N/g. Magnesium replaced the calcium in runs 3 and 8, which gave 15.89 ± 0.27 and 15.39 ± 0.16 N/g. The conventional control gave 15.96 ± 0.10 N/g (mean ± SE). The overall linear mixture test gave P = 0.0691. The paper supplies no pairwise test for these runs, and the fruit subsamples originated from one lot. The measured pH of the covering liquid was 3.46 ± 0.03 and 3.40 ± 0.01 in runs 2 and 9, and 3.89 ± 0.01 and 3.44 ± 0.02 in runs 3 and 8. The conventional control was 3.61 ± 0.05 (mean ± SE). The reported P = 0.0384 applies to the fitted linear mixture model across the assigned combinations. The pH values refer to the cover brine.

## Findings

### F1: The packaged-food record lacks experimental evidence for its attested canned pea and packaged olive materials

minor / open / confirmed; issue key: packed-food-soil-grown-product-and-container-source.

Seed maturity affected the drained mass of canned southern peas from one field. A separate packaging experiment compared fruit firmness and cover-brine pH across salt mixtures in one lot of Spanish-style green olives.

## Recommended Actions And Acceptance Checks

### ACT1

Add the first study graph for physically measured packaged plant foods.

- Verify that the field harvests and samples in cans are correctly identified.
- Check the can fill and drained mass, fruit shear, brine pH, and the sample size for each outcome.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/bottled_canned_packed_food.yaml; BacDive isolation-source category and count | supports | The archived category groups 47 strains under bottled, canned or packed foods. |
| E2 | https://bacdive.dsmz.de; Frozen 2025-08-21 archive, category and accessions 1417, 130544 and 130545 | supports | The packaging category has 47 frozen strain assertions. BacDive 1417 names canned peas, and 130544 and 130545 name packaged Spanish-style green olives. The crop and package experiments have independent provenance. Other members include meat, canning wastewater and bottling surfaces. |
| E3 | https://www.subplantsci.org/wp-content/uploads/2016/02/v17-1963.pdf#page=88; Stephens and Griffiths, pp. 158–161, field collection, sample classification and storage; Figs. 3–5, can counts | supports | BacDive accession 1417 names canned peas without specifying the pea species. Stephens and Griffiths studied California Blackeye No. 5 southern peas harvested from the same one-acre planting on 13, 16 and 23 May 1955. They compared green immature and white mature seed fractions at matched initial fill masses after three months in cans. The six cans per cell came from the same harvest. The paper gives no field soil chemistry. |
| E4 | https://www.subplantsci.org/wp-content/uploads/2016/02/v17-1963.pdf#page=88; Stephens and Griffiths, p. 163 Table 1, 100% green immature and 100% white mature rows; pp. 166–167 Figs. 3–5 and text | supports | Table 1 reports actual drained pea mass. At an initial 210 g per can, the green immature and white mature fractions yielded 224 and 246 g on 13 May, 240 and 267 g on 16 May, and 241 and 271 g on 23 May. At an initial 240 g the corresponding pairs were 268 and 284, 273 and 300, and 272 and 312 g. Each cell contains six cans. The paper gives no dispersion or significance test for these contrasts. The separate prediction from tenderometer readings has its own denominator. |
| E5 | https://doi.org/10.3390/foods12193561; López-López et al. §2.1, Table 1, repeated formulation points and conventional control | supports | BacDive accessions 130544 and 130545 describe spoiled packaged Spanish-style green olives. López-López and colleagues independently obtained one 20-kg lot of Spanish-style Manzanilla olives from a supplier in Huévar, Seville, from the 2018/19 season. They compared 14 salt-mixture packaging runs and a conventional control in glass containers after two months. The authors identify the supplier and season but give no individual orchard or soil analysis. They did not describe the experimental fruit as spoiled. |
| E6 | https://doi.org/10.3390/foods12193561; López-López et al. §2.2, Table 3 (Olives, firmness) and Equation 3 | supports | Table 3 gives shear force per gram of olive pulp, based on 20 pitted fruits per firmness mean. At the same nominal KCl level, calcium-containing runs 2 and 9 gave 19.14 ± 1.26 and 18.64 ± 0.09 N/g. Magnesium replaced the calcium in runs 3 and 8, which gave 15.89 ± 0.27 and 15.39 ± 0.16 N/g. The conventional control gave 15.96 ± 0.10 N/g (mean ± SE). The overall linear mixture test gave P = 0.0691. The paper supplies no pairwise test for these runs, and the fruit subsamples originated from one lot. |
| E7 | https://doi.org/10.3390/foods12193561; López-López et al. Table 3 (Brines, pH) and Equation 2 | supports | The measured pH of the covering liquid was 3.46 ± 0.03 and 3.40 ± 0.01 in runs 2 and 9, and 3.89 ± 0.01 and 3.44 ± 0.02 in runs 3 and 8. The conventional control was 3.61 ± 0.05 (mean ± SE). The reported P = 0.0384 applies to the fitted linear mixture model across the assigned combinations. The pH values refer to the cover brine. |

## Limits And Additional Notes

- The packaging category has 47 frozen strain assertions. BacDive 1417 names canned peas, and 130544 and 130545 name packaged Spanish-style green olives. The crop and package experiments have independent provenance. Other members include meat, canning wastewater and bottling surfaces.
- The three collections came from one acre. The frozen material description does not establish the pea species. At a 230-g fill on 16 May the separate field-run sample weighed 275 g in Table 1 and 276 g in the prose. Table 1 gives its pre-canning blanched tenderometer result as 85 and the prose gives 84.
- Twenty olives per firmness mean are subsamples of one supplier batch. The two statistical tests describe separate overall mixture fits. Neither orchard soil nor spoilage was tested.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T220659Z-packed-food-soil-grown-product-and-container-source
kind: record
repository: CultureBotAI/HabitatMech
title: Drained mass of canned field peas and firmness of packaged green olives
started_at: '2026-12-18T22:05:11.355511Z'
finished_at: '2026-12-18T22:06:59.913278Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the illustrated primary reports, frozen members, comparisons,
    package counts, tissue and liquid measurements, and observed versus predicted
    responses. Independent readers verified the printed six-can means and both olive
    mixture tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Seed maturity affected the drained mass of canned southern peas from one
  field. A separate packaging experiment compared fruit firmness and cover-brine pH
  across salt mixtures in one lot of Spanish-style green olives.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/bottled_canned_packed_food.yaml
    sha256: d7af79301a8cfc0cf48d2bc8abebe98530e997b60d7f7be6ab4c9273d232c467
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:BACDIVE.2acf2810c5
  label: Bottled,-canned,-packed-food
  path: data/habitats/other/bottled_canned_packed_food.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bottled_canned_packed_food.yaml
    role: Authoritative study graph
scope:
  description: BacDive accession 1417 names canned peas without specifying the pea
    species. Stephens and Griffiths studied California Blackeye No. 5 southern peas
    harvested from the same one-acre planting on 13, 16 and 23 May 1955. They compared
    green immature and white mature seed fractions at matched initial fill masses
    after three months in cans. The six cans per cell came from the same harvest.
    The paper gives no field soil chemistry. BacDive accessions 130544 and 130545
    describe spoiled packaged Spanish-style green olives. López-López and colleagues
    independently obtained one 20-kg lot of Spanish-style Manzanilla olives from a
    supplier in Huévar, Seville, from the 2018/19 season. They compared 14 salt-mixture
    packaging runs and a conventional control in glass containers after two months.
    The authors identify the supplier and season but give no individual orchard or
    soil analysis. They did not describe the experimental fruit as spoiled.
  selection: The packaging category has 47 frozen strain assertions. BacDive 1417
    names canned peas, and 130544 and 130545 name packaged Spanish-style green olives.
    The crop and package experiments have independent provenance. Other members include
    meat, canning wastewater and bottling surfaces.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.2acf2810c5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/bottled_canned_packed_food.yaml
  locator: BacDive isolation-source category and count
  summary: The archived category groups 47 strains under bottled, canned or packed
    foods.
  snapshot_sha256: d7af79301a8cfc0cf48d2bc8abebe98530e997b60d7f7be6ab4c9273d232c467
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://bacdive.dsmz.de
  locator: Frozen 2025-08-21 archive, category and accessions 1417, 130544 and 130545
  summary: The packaging category has 47 frozen strain assertions. BacDive 1417 names
    canned peas, and 130544 and 130545 name packaged Spanish-style green olives. The
    crop and package experiments have independent provenance. Other members include
    meat, canning wastewater and bottling surfaces.
  snapshot_sha256: 81d93528c30b228a05cae416c2073475a5db47f0bc904d35fbb86d1cd4e75f85
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.subplantsci.org/wp-content/uploads/2016/02/v17-1963.pdf#page=88
  locator: Stephens and Griffiths, pp. 158–161, field collection, sample classification
    and storage; Figs. 3–5, can counts
  summary: BacDive accession 1417 names canned peas without specifying the pea species.
    Stephens and Griffiths studied California Blackeye No. 5 southern peas harvested
    from the same one-acre planting on 13, 16 and 23 May 1955. They compared green
    immature and white mature seed fractions at matched initial fill masses after
    three months in cans. The six cans per cell came from the same harvest. The paper
    gives no field soil chemistry.
  snapshot_sha256: 4d78321543fba761ec65c284e4950287a7623f0d2701fee3ecbfc3e29c268e57
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.subplantsci.org/wp-content/uploads/2016/02/v17-1963.pdf#page=88
  locator: Stephens and Griffiths, p. 163 Table 1, 100% green immature and 100% white
    mature rows; pp. 166–167 Figs. 3–5 and text
  summary: Table 1 reports actual drained pea mass. At an initial 210 g per can, the
    green immature and white mature fractions yielded 224 and 246 g on 13 May, 240
    and 267 g on 16 May, and 241 and 271 g on 23 May. At an initial 240 g the corresponding
    pairs were 268 and 284, 273 and 300, and 272 and 312 g. Each cell contains six
    cans. The paper gives no dispersion or significance test for these contrasts.
    The separate prediction from tenderometer readings has its own denominator.
  snapshot_sha256: 4d78321543fba761ec65c284e4950287a7623f0d2701fee3ecbfc3e29c268e57
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/foods12193561
  locator: López-López et al. §2.1, Table 1, repeated formulation points and conventional
    control
  summary: BacDive accessions 130544 and 130545 describe spoiled packaged Spanish-style
    green olives. López-López and colleagues independently obtained one 20-kg lot
    of Spanish-style Manzanilla olives from a supplier in Huévar, Seville, from the
    2018/19 season. They compared 14 salt-mixture packaging runs and a conventional
    control in glass containers after two months. The authors identify the supplier
    and season but give no individual orchard or soil analysis. They did not describe
    the experimental fruit as spoiled.
  snapshot_sha256: cd7729ffcdc2fb5fadd5041c6a258c01d5b183527337e123257c2c1bb5d582a0
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/foods12193561
  locator: López-López et al. §2.2, Table 3 (Olives, firmness) and Equation 3
  summary: Table 3 gives shear force per gram of olive pulp, based on 20 pitted fruits
    per firmness mean. At the same nominal KCl level, calcium-containing runs 2 and
    9 gave 19.14 ± 1.26 and 18.64 ± 0.09 N/g. Magnesium replaced the calcium in runs
    3 and 8, which gave 15.89 ± 0.27 and 15.39 ± 0.16 N/g. The conventional control
    gave 15.96 ± 0.10 N/g (mean ± SE). The overall linear mixture test gave P = 0.0691.
    The paper supplies no pairwise test for these runs, and the fruit subsamples originated
    from one lot.
  snapshot_sha256: cd7729ffcdc2fb5fadd5041c6a258c01d5b183527337e123257c2c1bb5d582a0
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3390/foods12193561
  locator: López-López et al. Table 3 (Brines, pH) and Equation 2
  summary: The measured pH of the covering liquid was 3.46 ± 0.03 and 3.40 ± 0.01
    in runs 2 and 9, and 3.89 ± 0.01 and 3.44 ± 0.02 in runs 3 and 8. The conventional
    control was 3.61 ± 0.05 (mean ± SE). The reported P = 0.0384 applies to the fitted
    linear mixture model across the assigned combinations. The pH values refer to
    the cover brine.
  snapshot_sha256: cd7729ffcdc2fb5fadd5041c6a258c01d5b183527337e123257c2c1bb5d582a0
  accessed_at: '2026-12-18T22:06:59.913278Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/bottled_canned_packed_food.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/packed-food-soil-grown-product-and-container-source/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/packed-food-soil-grown-product-and-container-source/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/packed-food-soil-grown-product-and-container-source/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Drained mass of canned field peas and firmness of packaged green olives
  outcome: supported
  summary: Table 1 reports actual drained pea mass. At an initial 210 g per can, the
    green immature and white mature fractions yielded 224 and 246 g on 13 May, 240
    and 267 g on 16 May, and 241 and 271 g on 23 May. At an initial 240 g the corresponding
    pairs were 268 and 284, 273 and 300, and 272 and 312 g. Each cell contains six
    cans. The paper gives no dispersion or significance test for these contrasts.
    The separate prediction from tenderometer readings has its own denominator. Table
    3 gives shear force per gram of olive pulp, based on 20 pitted fruits per firmness
    mean. At the same nominal KCl level, calcium-containing runs 2 and 9 gave 19.14
    ± 1.26 and 18.64 ± 0.09 N/g. Magnesium replaced the calcium in runs 3 and 8, which
    gave 15.89 ± 0.27 and 15.39 ± 0.16 N/g. The conventional control gave 15.96 ±
    0.10 N/g (mean ± SE). The overall linear mixture test gave P = 0.0691. The paper
    supplies no pairwise test for these runs, and the fruit subsamples originated
    from one lot. The measured pH of the covering liquid was 3.46 ± 0.03 and 3.40
    ± 0.01 in runs 2 and 9, and 3.89 ± 0.01 and 3.44 ± 0.02 in runs 3 and 8. The conventional
    control was 3.61 ± 0.05 (mean ± SE). The reported P = 0.0384 applies to the fitted
    linear mixture model across the assigned combinations. The pH values refer to
    the cover brine.
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: packed-food-soil-grown-product-and-container-source
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The packaged-food record lacks experimental evidence for its attested canned
    pea and packaged olive materials
  description: Seed maturity affected the drained mass of canned southern peas from
    one field. A separate packaging experiment compared fruit firmness and cover-brine
    pH across salt mixtures in one lot of Spanish-style green olives.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bottled_canned_packed_food.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the first study graph for physically measured packaged plant foods.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that the field harvests and samples in cans are correctly identified.
  - Check the can fill and drained mass, fruit shear, brine pH, and the sample size
    for each outcome.
  target_ids:
  - habitatmech:BACDIVE.2acf2810c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bottled_canned_packed_food.yaml
    role: Authoritative study graph
limitations:
- The packaging category has 47 frozen strain assertions. BacDive 1417 names canned
  peas, and 130544 and 130545 name packaged Spanish-style green olives. The crop and
  package experiments have independent provenance. Other members include meat, canning
  wastewater and bottling surfaces.
- The three collections came from one acre. The frozen material description does not
  establish the pea species. At a 230-g fill on 16 May the separate field-run sample
  weighed 275 g in Table 1 and 276 g in the prose. Table 1 gives its pre-canning blanched
  tenderometer result as 85 and the prose gives 84.
- Twenty olives per firmness mean are subsamples of one supplier batch. The two statistical
  tests describe separate overall mixture fits. Neither orchard soil nor spoilage
  was tested.
related_reviews: []
```
