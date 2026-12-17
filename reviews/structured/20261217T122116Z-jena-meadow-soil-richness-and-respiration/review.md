# Review soil microbial respiration and carbon across planted richness in the Jena meadow

- Review: 20261217T122116Z-jena-meadow-soil-richness-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:18:54.929576Z
- Finished UTC: 2026-12-17T12:21:16.896686Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Meadow soils sampled across the Jena planted-richness gradient showed greater basal oxygen consumption and higher respiration-derived microbial biomass C with increasing plant species richness. The observations came from fertilized and unfertilized halves of the same plots.

## Scope And Provenance

Check the field design and the after-collection respiration and biomass estimates from the meadow soils.

Selection: The generated meadow soil record is an exact ENVO concept for soil in a meadow. Two GOLD soil paths and a PREGO environmental-sample term attest this owner. Their units and counts are preserved. The Jena June 2008 samples were taken directly from mown meadow plots and composited across the soil, with visibly attached plant structures removed. No root-adhering or separately designated bulk fraction is assumed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2a7580d8a2da9cad924fb880b0fdf71958256998.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005761 | The native validation passed. |
| overlay | passed | True | ENVO:00005761 | The native validation passed. |
| strict | passed | True | ENVO:00005761 | The native validation passed. |

## Scientific And Domain Assessments

### Planted species richness and microbial respiration and biomass in Jena meadow topsoil

evidence: supported. Targets: ENVO:00005761.

The Jena Experiment established mown experimental hay-meadow communities on former arable land in the Saale floodplain in May 2002. Planted richness ranged from one to 60 species. Plots were mown twice a year and the cut material removed. Researchers sampled 40 plots in two of the four blocks in June 2008. Each plot had one unfertilized and one NPK-fertilized subplot. Eight 0–15 cm cores per subplot were pooled. Visible roots and soil animals were removed before the soil assays. The 80 soil composites represent two paired subplots in each of 40 planted plots. The arithmetic means below were calculated after reversing the base-10 transformation of each observation in S1 Dataset. The one-species and 16-species groups comprised eight and seven different plots. The whole-gradient tests in Table 1 used log planted richness and accounted for plot-level replication. Unfertilized subplots at one and 16 planted species averaged 1.801 and 1.955 µL O₂ per gram dry soil per hour in the postcollection basal respiration assay. The corresponding fertilized means were 1.085 and 1.485. Basal respiration was measured from oxygen consumption. Table 1 reports a positive richness effect across the full gradient (F₁,₃₂ = 12.0, P = 0.0015) and a richness-by-fertilizer interaction P = 0.1073. Microbial biomass C estimated from substrate-induced respiration in unfertilized soil averaged 609.4 and 729.1 µg C per gram dry soil at one and 16 planted species. In the corresponding fertilized subplots the means were 532.6 and 763.0. Table 1 gives a positive full-gradient richness effect (F₁,₃₂ = 8.21, P = 0.0073) and P = 0.1152 for richness by fertilizer. Richness effects on microbial biomass N and the biomass C:N ratio were nonsignificant (P = 0.122 and 0.8984). Fig. 1 displays individual subplot measurements on logarithmic axes and fitted regressions. Table 1 tests the full planted-richness gradient. It supplies no pairwise test for these two selected richness levels within either fertilizer group. Basal respiration is soil oxygen use during a laboratory measurement. The estimates of microbial biomass C use substrate-induced respiration. The distinct fumigation-based estimate was used for the C:N analysis. Co-varying plant composition, biomass and soil moisture limit interpretation of the pathway.

## Findings

### F1: Meadow soil lacks the Jena field planted-richness comparison and laboratory microbial endpoints

minor / open / confirmed; issue key: jena-meadow-soil-richness-and-respiration.

Meadow soils sampled across the Jena planted-richness gradient showed greater basal oxygen consumption and higher respiration-derived microbial biomass C with increasing plant species richness. The observations came from fertilized and unfertilized halves of the same plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add distinct edges for the field treatment, basal respiration and respiration-based microbial biomass C.

- Preserve the two existing graphs, the source materials and the previous finding.
- Retain both fertilizer subplots, the eight-core samples, the plot counts at each selected richness and the full-gradient denominator.
- Confirm the Table 1 statistics and S1-derived means for the selected responses.
- Distinguish bulk-assay effects from unmeasured pathways and field gas flux.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005761; Native exact label, both GOLD paths and PREGO attestation. | supports | The generated meadow soil record is an exact ENVO concept for soil in a meadow. Two GOLD soil paths and a PREGO environmental-sample term attest this owner. Their units and counts are preserved. The Jena June 2008 samples were taken directly from mown meadow plots and composited across the soil, with visibly attached plant structures removed. No root-adhering or separately designated bulk fraction is assumed. |
| E2 | https://doi.org/10.1371/journal.pone.0125678; Methods, field design and soil sampling, June 2008. | supports | The Jena Experiment established mown experimental hay-meadow communities on former arable land in the Saale floodplain in May 2002. Planted richness ranged from one to 60 species. Plots were mown twice a year and the cut material removed. Researchers sampled 40 plots in two of the four blocks in June 2008. Each plot had one unfertilized and one NPK-fertilized subplot. Eight 0–15 cm cores per subplot were pooled. Visible roots and soil animals were removed before the soil assays. The 80 soil composites represent two paired subplots in each of 40 planted plots. The arithmetic means below were calculated after reversing the base-10 transformation of each observation in S1 Dataset. The one-species and 16-species groups comprised eight and seven different plots. The whole-gradient tests in Table 1 used log planted richness and accounted for plot-level replication. |
| E3 | https://doi.org/10.1371/journal.pone.0125678; Table 1 and Fig. 1A–B; S1 Dataset logBR and logMBCSIR, one- and 16-species sets. | supports | Unfertilized subplots at one and 16 planted species averaged 1.801 and 1.955 µL O₂ per gram dry soil per hour in the postcollection basal respiration assay. The corresponding fertilized means were 1.085 and 1.485. Basal respiration was measured from oxygen consumption. Table 1 reports a positive richness effect across the full gradient (F₁,₃₂ = 12.0, P = 0.0015) and a richness-by-fertilizer interaction P = 0.1073. Microbial biomass C estimated from substrate-induced respiration in unfertilized soil averaged 609.4 and 729.1 µg C per gram dry soil at one and 16 planted species. In the corresponding fertilized subplots the means were 532.6 and 763.0. Table 1 gives a positive full-gradient richness effect (F₁,₃₂ = 8.21, P = 0.0073) and P = 0.1152 for richness by fertilizer. Richness effects on microbial biomass N and the biomass C:N ratio were nonsignificant (P = 0.122 and 0.8984). Fig. 1 displays individual subplot measurements on logarithmic axes and fitted regressions. Table 1 tests the full planted-richness gradient. It supplies no pairwise test for these two selected richness levels within either fertilizer group. Basal respiration is soil oxygen use during a laboratory measurement. The estimates of microbial biomass C use substrate-induced respiration. The distinct fumigation-based estimate was used for the C:N analysis. Co-varying plant composition, biomass and soil moisture limit interpretation of the pathway. |
| E4 | 20261215T163334Z-park-grass-meadow-soil-liming; Park Grass chalk addition and acidity. | supports | The earlier Park Grass study assessed the effect of chalk on acidity. The saved meadow soil graph for drought reports different soil-carbon pools. Jena tests a field plant-richness gradient and measures the response of the sampled soil community. |

## Limits And Additional Notes

- The 80 soil composites represent two paired subplots in each of 40 planted plots. The arithmetic means below were calculated after reversing the base-10 transformation of each observation in S1 Dataset. The one-species and 16-species groups comprised eight and seven different plots. The whole-gradient tests in Table 1 used log planted richness and accounted for plot-level replication.
- Fig. 1 displays individual subplot measurements on logarithmic axes and fitted regressions. Table 1 tests the full planted-richness gradient. It supplies no pairwise test for these two selected richness levels within either fertilizer group. Basal respiration is soil oxygen use during a laboratory measurement. The estimates of microbial biomass C use substrate-induced respiration. The distinct fumigation-based estimate was used for the C:N analysis. Co-varying plant composition, biomass and soil moisture limit interpretation of the pathway.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T122116Z-jena-meadow-soil-richness-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil microbial respiration and carbon across planted richness in the
  Jena meadow
started_at: '2026-12-17T12:18:54.929576Z'
finished_at: '2026-12-17T12:21:16.896686Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original Table 1, Figure 1, the split-plot analysis,
    soil collection and the S1 workbook. I verified that the workbook has one fertilized
    and one comparison row for each of the forty plot identities, then reversed the
    base-10 response transforms before averaging.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Meadow soils sampled across the Jena planted-richness gradient showed greater
  basal oxygen consumption and higher respiration-derived microbial biomass C with
  increasing plant species richness. The observations came from fertilized and unfertilized
  halves of the same plots.
source:
  git_revision: 2a7580d8a2da9cad924fb880b0fdf71958256998
  state: git_commit
  inputs:
  - path: curation/causal_graphs/meadow_soil.yaml
    sha256: 7b4b048b2fed71524c4aefa9847abe919e8f0df4959a79008435c28e78653f81
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: 5551cb84c8ee5b196b5a5c2d799d3687107870bd5c395a903ba6791a07ca8ec5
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T163334Z-park-grass-meadow-soil-liming/review.yaml
    sha256: d717c93cd3f081a6620a598780d47bbfce8d98a1efbf2e839c662a718dd71a8f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005761
  label: meadow soil
  path: data/habitats/terrestrial/meadow_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
scope:
  description: Check the field design and the after-collection respiration and biomass
    estimates from the meadow soils.
  selection: The generated meadow soil record is an exact ENVO concept for soil in
    a meadow. Two GOLD soil paths and a PREGO environmental-sample term attest this
    owner. Their units and counts are preserved. The Jena June 2008 samples were taken
    directly from mown meadow plots and composited across the soil, with visibly attached
    plant structures removed. No root-adhering or separately designated bulk fraction
    is assumed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005761
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005761
  locator: Native exact label, both GOLD paths and PREGO attestation.
  summary: The generated meadow soil record is an exact ENVO concept for soil in a
    meadow. Two GOLD soil paths and a PREGO environmental-sample term attest this
    owner. Their units and counts are preserved. The Jena June 2008 samples were taken
    directly from mown meadow plots and composited across the soil, with visibly attached
    plant structures removed. No root-adhering or separately designated bulk fraction
    is assumed.
  snapshot_sha256: 5551cb84c8ee5b196b5a5c2d799d3687107870bd5c395a903ba6791a07ca8ec5
  accessed_at: '2026-12-17T12:21:16.896686Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0125678
  locator: Methods, field design and soil sampling, June 2008.
  summary: The Jena Experiment established mown experimental hay-meadow communities
    on former arable land in the Saale floodplain in May 2002. Planted richness ranged
    from one to 60 species. Plots were mown twice a year and the cut material removed.
    Researchers sampled 40 plots in two of the four blocks in June 2008. Each plot
    had one unfertilized and one NPK-fertilized subplot. Eight 0–15 cm cores per subplot
    were pooled. Visible roots and soil animals were removed before the soil assays.
    The 80 soil composites represent two paired subplots in each of 40 planted plots.
    The arithmetic means below were calculated after reversing the base-10 transformation
    of each observation in S1 Dataset. The one-species and 16-species groups comprised
    eight and seven different plots. The whole-gradient tests in Table 1 used log
    planted richness and accounted for plot-level replication.
  snapshot_sha256: 7f314ea1a060d3065c06ba067b6768ca0ce91c64cde45e6aefd0b68f0a99aa89
  accessed_at: '2026-12-17T12:21:16.896686Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0125678
  locator: Table 1 and Fig. 1A–B; S1 Dataset logBR and logMBCSIR, one- and 16-species
    sets.
  summary: Unfertilized subplots at one and 16 planted species averaged 1.801 and
    1.955 µL O₂ per gram dry soil per hour in the postcollection basal respiration
    assay. The corresponding fertilized means were 1.085 and 1.485. Basal respiration
    was measured from oxygen consumption. Table 1 reports a positive richness effect
    across the full gradient (F₁,₃₂ = 12.0, P = 0.0015) and a richness-by-fertilizer
    interaction P = 0.1073. Microbial biomass C estimated from substrate-induced respiration
    in unfertilized soil averaged 609.4 and 729.1 µg C per gram dry soil at one and
    16 planted species. In the corresponding fertilized subplots the means were 532.6
    and 763.0. Table 1 gives a positive full-gradient richness effect (F₁,₃₂ = 8.21,
    P = 0.0073) and P = 0.1152 for richness by fertilizer. Richness effects on microbial
    biomass N and the biomass C:N ratio were nonsignificant (P = 0.122 and 0.8984).
    Fig. 1 displays individual subplot measurements on logarithmic axes and fitted
    regressions. Table 1 tests the full planted-richness gradient. It supplies no
    pairwise test for these two selected richness levels within either fertilizer
    group. Basal respiration is soil oxygen use during a laboratory measurement. The
    estimates of microbial biomass C use substrate-induced respiration. The distinct
    fumigation-based estimate was used for the C:N analysis. Co-varying plant composition,
    biomass and soil moisture limit interpretation of the pathway.
  snapshot_sha256: c14dd925759ac8b227eb656da99a5b9e6249c4dff416a967c8f28f706e8aa3bf
  accessed_at: '2026-12-17T12:21:16.896686Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T163334Z-park-grass-meadow-soil-liming
  locator: Park Grass chalk addition and acidity.
  summary: The earlier Park Grass study assessed the effect of chalk on acidity. The
    saved meadow soil graph for drought reports different soil-carbon pools. Jena
    tests a field plant-richness gradient and measures the response of the sampled
    soil community.
  snapshot_sha256: d717c93cd3f081a6620a598780d47bbfce8d98a1efbf2e839c662a718dd71a8f
  accessed_at: '2026-12-17T12:21:16.896686Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jena-meadow-soil-richness-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jena-meadow-soil-richness-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jena-meadow-soil-richness-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Planted species richness and microbial respiration and biomass in Jena meadow
    topsoil
  outcome: supported
  summary: The Jena Experiment established mown experimental hay-meadow communities
    on former arable land in the Saale floodplain in May 2002. Planted richness ranged
    from one to 60 species. Plots were mown twice a year and the cut material removed.
    Researchers sampled 40 plots in two of the four blocks in June 2008. Each plot
    had one unfertilized and one NPK-fertilized subplot. Eight 0–15 cm cores per subplot
    were pooled. Visible roots and soil animals were removed before the soil assays.
    The 80 soil composites represent two paired subplots in each of 40 planted plots.
    The arithmetic means below were calculated after reversing the base-10 transformation
    of each observation in S1 Dataset. The one-species and 16-species groups comprised
    eight and seven different plots. The whole-gradient tests in Table 1 used log
    planted richness and accounted for plot-level replication. Unfertilized subplots
    at one and 16 planted species averaged 1.801 and 1.955 µL O₂ per gram dry soil
    per hour in the postcollection basal respiration assay. The corresponding fertilized
    means were 1.085 and 1.485. Basal respiration was measured from oxygen consumption.
    Table 1 reports a positive richness effect across the full gradient (F₁,₃₂ = 12.0,
    P = 0.0015) and a richness-by-fertilizer interaction P = 0.1073. Microbial biomass
    C estimated from substrate-induced respiration in unfertilized soil averaged 609.4
    and 729.1 µg C per gram dry soil at one and 16 planted species. In the corresponding
    fertilized subplots the means were 532.6 and 763.0. Table 1 gives a positive full-gradient
    richness effect (F₁,₃₂ = 8.21, P = 0.0073) and P = 0.1152 for richness by fertilizer.
    Richness effects on microbial biomass N and the biomass C:N ratio were nonsignificant
    (P = 0.122 and 0.8984). Fig. 1 displays individual subplot measurements on logarithmic
    axes and fitted regressions. Table 1 tests the full planted-richness gradient.
    It supplies no pairwise test for these two selected richness levels within either
    fertilizer group. Basal respiration is soil oxygen use during a laboratory measurement.
    The estimates of microbial biomass C use substrate-induced respiration. The distinct
    fumigation-based estimate was used for the C:N analysis. Co-varying plant composition,
    biomass and soil moisture limit interpretation of the pathway.
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: jena-meadow-soil-richness-and-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Meadow soil lacks the Jena field planted-richness comparison and laboratory
    microbial endpoints
  description: Meadow soils sampled across the Jena planted-richness gradient showed
    greater basal oxygen consumption and higher respiration-derived microbial biomass
    C with increasing plant species richness. The observations came from fertilized
    and unfertilized halves of the same plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005761
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add distinct edges for the field treatment, basal respiration and respiration-based
    microbial biomass C.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two existing graphs, the source materials and the previous finding.
  - Retain both fertilizer subplots, the eight-core samples, the plot counts at each
    selected richness and the full-gradient denominator.
  - Confirm the Table 1 statistics and S1-derived means for the selected responses.
  - Distinguish bulk-assay effects from unmeasured pathways and field gas flux.
  target_ids:
  - ENVO:00005761
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
limitations:
- The 80 soil composites represent two paired subplots in each of 40 planted plots.
  The arithmetic means below were calculated after reversing the base-10 transformation
  of each observation in S1 Dataset. The one-species and 16-species groups comprised
  eight and seven different plots. The whole-gradient tests in Table 1 used log planted
  richness and accounted for plot-level replication.
- Fig. 1 displays individual subplot measurements on logarithmic axes and fitted regressions.
  Table 1 tests the full planted-richness gradient. It supplies no pairwise test for
  these two selected richness levels within either fertilizer group. Basal respiration
  is soil oxygen use during a laboratory measurement. The estimates of microbial biomass
  C use substrate-induced respiration. The distinct fumigation-based estimate was
  used for the C:N analysis. Co-varying plant composition, biomass and soil moisture
  limit interpretation of the pathway.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T163334Z-park-grass-meadow-soil-liming
  relationship: The earlier Park Grass study assessed the effect of chalk on acidity.
    The saved meadow soil graph for drought reports different soil-carbon pools. Jena
    tests a field plant-richness gradient and measures the response of the sampled
    soil community.
```
