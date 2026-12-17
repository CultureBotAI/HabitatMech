# Peat microbial biomass after bog restoration at Bois-des-Bel

- Review: 20261217T205555Z-bois-des-bel-bog-peat-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T20:54:24.334695Z
- Finished UTC: 2026-12-17T20:55:55.108117Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial biomass carbon was highest in natural peat, intermediate in restored peat and lowest in cutover peat at both sampled layers. Biomass nitrogen followed that ordering in upper peat. At the water table, restored and cutover peat had statistically indistinguishable biomass nitrogen.

## Scope And Provenance

At Bois-des-Bel near Rivière-du-Loup, Québec, adjoining sections of a previously harvested Sphagnum bog supplied restored and unrestored cutover peat. The surrounding natural ombrotrophic peatland provided the reference. In June 2003 the investigators sampled six peat profiles per section at two randomly selected points within each of three stations.

Selection: GOLD 5621 records 31 organism assertions under Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Bog. The Québec peat samples independently document this soil material. The three prior studies concern Victor Bog surface-peat incubations, SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table and peat density.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 493cbce190ad2403f3bfd0a28812adbb87c69279.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |

## Scientific And Domain Assessments

### Prior restoration and peat microbial biomass C and N in two field layers

evidence: supported. Targets: habitatmech:GOLD.cdd860b392.

One 8-ha harvested area received ditch blocking, plant fragments, mulch and later phosphate addition. One 2-ha harvested section remained unrestored, and the surrounding natural bog retained its peat profile. The six peat profiles in each section are spatial subsamples of one restoration history. Microbial biomass C and N were estimated by fumigation–extraction on field-collected peat. Values are means ± standard errors per gram dry peat. Within-depth group letters follow the authors’ nonparametric pairwise comparisons at α = 0.05. The upper aerated peat was approximately 10–20 cm below the surface and below the litter in all three sections. Peat at the water table lay 30–40 cm below the surface in the natural and restored sections and 45–55 cm in the cutover section. Table 2 reports upper-peat microbial biomass C of 5.78 ± 0.26, 2.31 ± 0.22 and 1.37 ± 0.17 mg C/g dry peat in natural, restored and unrestored cutover peat, respectively. The three fumigation–extraction estimates have distinct comparison letters (a, b, c). At the local water table, microbial biomass C was 4.22 ± 0.26, 2.03 ± 0.26 and 0.96 ± 0.22 mg C/g dry peat in natural, restored and unrestored cutover sections, respectively (Table 2, groups a, b, c). In upper peat the corresponding microbial biomass N estimates were 242 ± 14, 160 ± 16 and 76 ± 14 µg N/g dry peat for natural, restored and unrestored cutover sections (Table 2, groups a, b, c). At the water table, natural, restored and unrestored cutover peat had microbial biomass N of 344 ± 16, 50 ± 18 and 59 ± 15 µg N/g dry peat, respectively. The natural section was higher than either harvested section. Restored and cutover estimates shared letter b (Table 2, groups a, b, b).

## Findings

### F1: The bog peat record lacks a field comparison of community biomass across restoration histories

minor / open / confirmed; issue key: bois-des-bel-bog-peat-microbial-biomass.

Microbial biomass carbon was highest in natural peat, intermediate in restored peat and lowest in cutover peat at both sampled layers. Biomass nitrogen followed that ordering in upper peat. At the water table, restored and cutover peat had statistically indistinguishable biomass nitrogen.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field comparison of microbial biomass in upper and water-table peat across the three Bois-des-Bel sections.

- Retain the three original graphs and the 31 GOLD organism assertions.
- Match all twelve section-by-depth biomass means and their standard errors to Table 2.
- Verify the lower nitrogen grouping, nested stations and material-dependent depth of the water table.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bog_peat_soil.yaml; GOLD 5621 and the three native graphs. | supports | GOLD 5621 records 31 organism assertions under Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Bog. The Québec peat samples independently document this soil material. The three prior studies concern Victor Bog surface-peat incubations, SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table and peat density. |
| E2 | DOI:10.1016/j.soilbio.2005.10.012; Andersen, Francez and Rochefort (2006), §§2.1–2.6 and 3.2, Table 2, pp. 1376–1380. | supports | At Bois-des-Bel near Rivière-du-Loup, Québec, adjoining sections of a previously harvested Sphagnum bog supplied restored and unrestored cutover peat. The surrounding natural ombrotrophic peatland provided the reference. In June 2003 the investigators sampled six peat profiles per section at two randomly selected points within each of three stations. Microbial biomass C and N were estimated by fumigation–extraction on field-collected peat. Values are means ± standard errors per gram dry peat. Within-depth group letters follow the authors’ nonparametric pairwise comparisons at α = 0.05. Microbial biomass carbon was highest in natural peat, intermediate in restored peat and lowest in cutover peat at both sampled layers. Biomass nitrogen followed that ordering in upper peat. At the water table, restored and cutover peat had statistically indistinguishable biomass nitrogen. |
| E3 | reviews/structured/20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall/review.yaml; Slave Lake rainfall, water table and peat density in an ombrotrophic bog. | supports | GOLD 5621 records 31 organism assertions under Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Bog. The Québec peat samples independently document this soil material. The three prior studies concern Victor Bog surface-peat incubations, SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table and peat density. |

## Limits And Additional Notes

- This follow-up compares peat communities in three sections of one bog after restoration. Restoration components, site history, depth and hydrology cannot be separated through these spatial samples. Table 2 also reports respiration-based biomass estimates with different between-section contrasts.
- Microbial biomass C and N were estimated by fumigation–extraction on field-collected peat. Values are means ± standard errors per gram dry peat. Within-depth group letters follow the authors’ nonparametric pairwise comparisons at α = 0.05.
- One 8-ha harvested area received ditch blocking, plant fragments, mulch and later phosphate addition. One 2-ha harvested section remained unrestored, and the surrounding natural bog retained its peat profile. The six peat profiles in each section are spatial subsamples of one restoration history.
- GOLD 5621 records 31 organism assertions under Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Bog. The Québec peat samples independently document this soil material. The three prior studies concern Victor Bog surface-peat incubations, SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table and peat density.
- The research group hosts an Elsevier journal PDF carrying an all-rights-reserved notice. The PDF, figure rendering and derived source readings are retained privately in the case directory.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T205555Z-bois-des-bel-bog-peat-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Peat microbial biomass after bog restoration at Bois-des-Bel
started_at: '2026-12-17T20:54:24.334695Z'
finished_at: '2026-12-17T20:55:55.108117Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two curators checked the original field site, sampling design
    and Table 2, including units, biomass assay, depths, comparison groups and nested
    field sampling.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial biomass carbon was highest in natural peat, intermediate in restored
  peat and lowest in cutover peat at both sampled layers. Biomass nitrogen followed
  that ordering in upper peat. At the water table, restored and cutover peat had statistically
  indistinguishable biomass nitrogen.
source:
  git_revision: 493cbce190ad2403f3bfd0a28812adbb87c69279
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: b4ddd430785cebf5edb3588d2c884702467bf197df0d623fede6495dd6b62bc3
    role: target
  - path: reviews/structured/20261215T162613Z-spruce-ombrotrophic-peat-dic-radiocarbon/review.yaml
    sha256: d64764139dc91c8db37087cd37b0632763a4dfbb1c936814e7c5719a7da7eb59
    role: context
  - path: reviews/structured/20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall/review.yaml
    sha256: dc67884e2d58ad7f2a5fc999c1be85a3e9fc57dd688684e42046478de89453e2
    role: context
targets:
- target_id: habitatmech:GOLD.cdd860b392
  label: bog peat soil
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: At Bois-des-Bel near Rivière-du-Loup, Québec, adjoining sections of
    a previously harvested Sphagnum bog supplied restored and unrestored cutover peat.
    The surrounding natural ombrotrophic peatland provided the reference. In June
    2003 the investigators sampled six peat profiles per section at two randomly selected
    points within each of three stations.
  selection: GOLD 5621 records 31 organism assertions under Environmental > Terrestrial
    > Soil > Peat > Bog. The Québec peat samples independently document this soil
    material. The three prior studies concern Victor Bog surface-peat incubations,
    SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table
    and peat density.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdd860b392
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bog_peat_soil.yaml
  locator: GOLD 5621 and the three native graphs.
  summary: GOLD 5621 records 31 organism assertions under Environmental > Terrestrial
    > Soil > Peat > Bog. The Québec peat samples independently document this soil
    material. The three prior studies concern Victor Bog surface-peat incubations,
    SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table
    and peat density.
  snapshot_sha256: b4ddd430785cebf5edb3588d2c884702467bf197df0d623fede6495dd6b62bc3
  accessed_at: '2026-12-17T20:55:55.108117Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2005.10.012
  locator: Andersen, Francez and Rochefort (2006), §§2.1–2.6 and 3.2, Table 2, pp.
    1376–1380.
  summary: At Bois-des-Bel near Rivière-du-Loup, Québec, adjoining sections of a previously
    harvested Sphagnum bog supplied restored and unrestored cutover peat. The surrounding
    natural ombrotrophic peatland provided the reference. In June 2003 the investigators
    sampled six peat profiles per section at two randomly selected points within each
    of three stations. Microbial biomass C and N were estimated by fumigation–extraction
    on field-collected peat. Values are means ± standard errors per gram dry peat.
    Within-depth group letters follow the authors’ nonparametric pairwise comparisons
    at α = 0.05. Microbial biomass carbon was highest in natural peat, intermediate
    in restored peat and lowest in cutover peat at both sampled layers. Biomass nitrogen
    followed that ordering in upper peat. At the water table, restored and cutover
    peat had statistically indistinguishable biomass nitrogen.
  snapshot_sha256: bb80a244a04300cd2c898db73b32506d8a7988a745218c15b61bbbf396fe676d
  accessed_at: '2026-12-17T20:55:55.108117Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall/review.yaml
  locator: Slave Lake rainfall, water table and peat density in an ombrotrophic bog.
  summary: GOLD 5621 records 31 organism assertions under Environmental > Terrestrial
    > Soil > Peat > Bog. The Québec peat samples independently document this soil
    material. The three prior studies concern Victor Bog surface-peat incubations,
    SPRUCE warming and porewater radiocarbon, and Slave Lake rainfall, water table
    and peat density.
  snapshot_sha256: dc67884e2d58ad7f2a5fc999c1be85a3e9fc57dd688684e42046478de89453e2
  accessed_at: '2026-12-17T20:55:55.108117Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bog_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bois-des-bel-bog-peat-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bois-des-bel-bog-peat-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bois-des-bel-bog-peat-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Prior restoration and peat microbial biomass C and N in two field layers
  outcome: supported
  summary: One 8-ha harvested area received ditch blocking, plant fragments, mulch
    and later phosphate addition. One 2-ha harvested section remained unrestored,
    and the surrounding natural bog retained its peat profile. The six peat profiles
    in each section are spatial subsamples of one restoration history. Microbial biomass
    C and N were estimated by fumigation–extraction on field-collected peat. Values
    are means ± standard errors per gram dry peat. Within-depth group letters follow
    the authors’ nonparametric pairwise comparisons at α = 0.05. The upper aerated
    peat was approximately 10–20 cm below the surface and below the litter in all
    three sections. Peat at the water table lay 30–40 cm below the surface in the
    natural and restored sections and 45–55 cm in the cutover section. Table 2 reports
    upper-peat microbial biomass C of 5.78 ± 0.26, 2.31 ± 0.22 and 1.37 ± 0.17 mg
    C/g dry peat in natural, restored and unrestored cutover peat, respectively. The
    three fumigation–extraction estimates have distinct comparison letters (a, b,
    c). At the local water table, microbial biomass C was 4.22 ± 0.26, 2.03 ± 0.26
    and 0.96 ± 0.22 mg C/g dry peat in natural, restored and unrestored cutover sections,
    respectively (Table 2, groups a, b, c). In upper peat the corresponding microbial
    biomass N estimates were 242 ± 14, 160 ± 16 and 76 ± 14 µg N/g dry peat for natural,
    restored and unrestored cutover sections (Table 2, groups a, b, c). At the water
    table, natural, restored and unrestored cutover peat had microbial biomass N of
    344 ± 16, 50 ± 18 and 59 ± 15 µg N/g dry peat, respectively. The natural section
    was higher than either harvested section. Restored and cutover estimates shared
    letter b (Table 2, groups a, b, b).
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: bois-des-bel-bog-peat-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bog peat record lacks a field comparison of community biomass across
    restoration histories
  description: Microbial biomass carbon was highest in natural peat, intermediate
    in restored peat and lowest in cutover peat at both sampled layers. Biomass nitrogen
    followed that ordering in upper peat. At the water table, restored and cutover
    peat had statistically indistinguishable biomass nitrogen.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field comparison of microbial biomass in upper and water-table
    peat across the three Bois-des-Bel sections.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the three original graphs and the 31 GOLD organism assertions.
  - Match all twelve section-by-depth biomass means and their standard errors to Table
    2.
  - Verify the lower nitrogen grouping, nested stations and material-dependent depth
    of the water table.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
limitations:
- This follow-up compares peat communities in three sections of one bog after restoration.
  Restoration components, site history, depth and hydrology cannot be separated through
  these spatial samples. Table 2 also reports respiration-based biomass estimates
  with different between-section contrasts.
- Microbial biomass C and N were estimated by fumigation–extraction on field-collected
  peat. Values are means ± standard errors per gram dry peat. Within-depth group letters
  follow the authors’ nonparametric pairwise comparisons at α = 0.05.
- One 8-ha harvested area received ditch blocking, plant fragments, mulch and later
  phosphate addition. One 2-ha harvested section remained unrestored, and the surrounding
  natural bog retained its peat profile. The six peat profiles in each section are
  spatial subsamples of one restoration history.
- GOLD 5621 records 31 organism assertions under Environmental > Terrestrial > Soil
  > Peat > Bog. The Québec peat samples independently document this soil material.
  The three prior studies concern Victor Bog surface-peat incubations, SPRUCE warming
  and porewater radiocarbon, and Slave Lake rainfall, water table and peat density.
- The research group hosts an Elsevier journal PDF carrying an all-rights-reserved
  notice. The PDF, figure rendering and derived source readings are retained privately
  in the case directory.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall
  relationship: Continues the bog peat soil review with an independent post-restoration
    comparison while retaining the three previous studies.
```
