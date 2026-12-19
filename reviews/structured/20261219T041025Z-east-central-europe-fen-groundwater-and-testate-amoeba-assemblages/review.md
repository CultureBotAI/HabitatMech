# Groundwater chemistry and testate-amoeba communities of calcareous spring fens

- Review: 20261219T041025Z-east-central-europe-fen-groundwater-and-testate-amoeba-assemblages
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:08:41.410780Z
- Finished UTC: 2026-12-19T04:10:25.963063Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface moss and waterlogged sediment in calcareous spring fens held different assemblages of testate amoebae. The authors related community composition to substrate and groundwater mineral chemistry. They found no clear species-richness trend along the regional poor-to-rich fen gradient.

## Scope And Provenance

Opravilová and Hájek sampled freshwater calcareous spring fens in the Western Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater. Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom sediment and surface moss formed separate microbial habitats in these fens. The sites are independent examples of the habitat in the native PREGO attestation. The field comparisons describe community composition along a mineral and vegetation gradient. Groundwater pH covaried with other environmental variables. The regional analysis included both acidic and alkaline waters. The number of taxa detected depends on the number of individuals counted.

Selection: Opravilová and Hájek sampled freshwater calcareous spring fens in the Western Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater. Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom sediment and surface moss formed separate microbial habitats in these fens. The sites are independent examples of the habitat in the native PREGO attestation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c645bf36af97ea33119851c49bcf2bd1a044f5f8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000232 | data/habitats/terrestrial/fen.yaml | generated | fen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000232 | The native validation passed. |
| overlay | passed | True | ENVO:00000232 | The native validation passed. |
| strict | passed | True | ENVO:00000232 | The native validation passed. |

## Scientific And Domain Assessments

### Groundwater chemistry and testate-amoeba communities of calcareous spring fens

evidence: supported. Targets: ENVO:00000232.

Opravilová and Hájek (2006), Methods and Appendix 1. Fourteen spring-fen sites comprised seven calcareous and seven Sphagnum sites. Mean groundwater pH at Hrnčiarky and Hrubý Mechnáč was 7.49 and 7.55, with calcium 173.35 and 79.91 mg/L. The authors monitored water in shallow pits near the spring or stream three times annually during 1999–2003. The calcareous sites exemplify the habitat definition. Šímová et al., Compiled-dataset.xlsx, sheets Compiled.inf, Compiled.env and Compiled.spe.abund. Sample IDs 1 and 2 at Hrnčiarky and ID 3 at Hrubý Mechnáč are surface moss from sites coded 1, calcareous fen. Groundwater pH entries are 7.4, 7.4 and 7.7. The samples have 23, 12 and 17 nonzero taxon columns among 2,071, 145 and 2,249 recorded individuals, respectively. Two samples share one site. These July 2002 observations also contributed to the 2006 paper. Opravilová and Hájek, Tables 1–2. Five sediment and nine bryophyte samples belong to the two calcareous groups. In sediment and moss respectively, Centropyxidae represented 41.32% and 11.44%, Difflugiidae 17.81% and 1.56%, and Euglyphidae 10.05% and 71.60% of reported family composition. Table 2 gives group percentages without standard errors or a pairwise test. Opravilová and Hájek, Table 3. Across 38 samples, after the first two plant-composition variables entered the forward-selected community model, adding sediment versus moss raised cumulative explained variance from 25% to 31%. Adding log calcium raised it to 36%, and sulfate to 39%. Predictors were retained at the 0.01 level in a permutation test. This model spans the complete geographic gradient. Šímová et al., Study sites, General data structure and multivariate results. The regional compilation comprised 264 moss samples from 114 sites. The full analysis retained 254 samples and 87 taxa and the minerotrophic subset 132 samples and 66 taxa. Groundwater pH was the main measured correlate of composition in both analyses. The minerotrophic analysis used pH above 5.5. Calcium, magnesium and conductivity covaried with pH. The authors report no alkaline-only test. Opravilová and Hájek, Results, pp. 196–197. The authors detected no clear species-richness trend along the poor-to-rich gradient, although assemblage composition changed. They report only a marginal association of richness with iron, give no pH correlation coefficient or significance value and describe no nonlinear trend. This result concerns the 14-site gradient.

## Findings

### F1: Calcareous groundwater-fed peatlands lack a direct microbial community comparison

minor / open / confirmed; issue key: east-central-europe-fen-groundwater-and-testate-amoeba-assemblages.

The prior graphs study water chemistry, raft material, methane and peat carbonate. Counts from sampled sediment and moss permit a direct comparison of microbial community composition within calcareous fens.

## Recommended Actions And Acceptance Checks

### ACT1

Add the calcareous spring-fen microbial assemblages, preserving field substrate, the measured groundwater and the species-richness result.

- Preserve the three preceding graphs and the frozen PREGO taxon assertion.
- Confirm groundwater pH from original site measurements, and pair actual counts by sample identifier.
- Keep ordination and richness findings within the field surveys and retain overlapping specimens.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000232; Record definition, PREGO attestation and three existing graphs. | supports | Opravilová and Hájek sampled freshwater calcareous spring fens in the Western Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater. Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom sediment and surface moss formed separate microbial habitats in these fens. The sites are independent examples of the habitat in the native PREGO attestation. |
| E2 | https://www.sci.muni.cz/botany/vz/pdf/Opravilova-Hajek2006_Acta-Protozool.pdf; Methods, Tables 1–3 and Appendix 1. | supports | Opravilová and Hájek (2006), Methods and Appendix 1. Fourteen spring-fen sites comprised seven calcareous and seven Sphagnum sites. Mean groundwater pH at Hrnčiarky and Hrubý Mechnáč was 7.49 and 7.55, with calcium 173.35 and 79.91 mg/L. The authors monitored water in shallow pits near the spring or stream three times annually during 1999–2003. The calcareous sites exemplify the habitat definition. Opravilová and Hájek, Tables 1–2. Five sediment and nine bryophyte samples belong to the two calcareous groups. In sediment and moss respectively, Centropyxidae represented 41.32% and 11.44%, Difflugiidae 17.81% and 1.56%, and Euglyphidae 10.05% and 71.60% of reported family composition. Table 2 gives group percentages without standard errors or a pairwise test. |
| E3 | DOI:10.5281/zenodo.6597295; Compiled.inf, Compiled.env and Compiled.spe.abund, IDs 1–3. | supports | Šímová et al., Compiled-dataset.xlsx, sheets Compiled.inf, Compiled.env and Compiled.spe.abund. Sample IDs 1 and 2 at Hrnčiarky and ID 3 at Hrubý Mechnáč are surface moss from sites coded 1, calcareous fen. Groundwater pH entries are 7.4, 7.4 and 7.7. The samples have 23, 12 and 17 nonzero taxon columns among 2,071, 145 and 2,249 recorded individuals, respectively. Two samples share one site. These July 2002 observations also contributed to the 2006 paper. |
| E4 | DOI:10.1016/j.palaeo.2022.111145; Author publication record, journal abstract, Study sites and General data structure. | supports | Šímová et al., Study sites, General data structure and multivariate results. The regional compilation comprised 264 moss samples from 114 sites. The full analysis retained 254 samples and 87 taxa and the minerotrophic subset 132 samples and 66 taxa. Groundwater pH was the main measured correlate of composition in both analyses. The minerotrophic analysis used pH above 5.5. Calcium, magnesium and conductivity covaried with pH. The authors report no alkaline-only test. |
| E5 | https://www.sci.muni.cz/botany/vz/pdf/Opravilova-Hajek2006_Acta-Protozool.pdf; Table 3 and Results. | supports | Opravilová and Hájek, Table 3. Across 38 samples, after the first two plant-composition variables entered the forward-selected community model, adding sediment versus moss raised cumulative explained variance from 25% to 31%. Adding log calcium raised it to 36%, and sulfate to 39%. Predictors were retained at the 0.01 level in a permutation test. This model spans the complete geographic gradient. Opravilová and Hájek, Results, pp. 196–197. The authors detected no clear species-richness trend along the poor-to-rich gradient, although assemblage composition changed. They report only a marginal association of richness with iron, give no pH correlation coefficient or significance value and describe no nonlinear trend. This result concerns the 14-site gradient. |
| E6 | reviews/structured/20261217T014330Z-minnesota-calcareous-fen-peat-carbonate/review.yaml; Previous soil profile and water chemistry assessment. | supports | The preceding Minnesota graph documents the soil carbonate profile. |

## Limits And Additional Notes

- The 2006 study monitored 14 sites in 1999–2003 and collected 29 moss and nine sediment samples in July 2002. Five sediment and nine moss samples fell in the calcareous groups. Its repeated water measurements and its multiple biological samples within a site have different denominators. The regional study reused the 29 moss samples and included additional sites.
- The field comparisons describe community composition along a mineral and vegetation gradient. Groundwater pH covaried with other environmental variables. The regional analysis included both acidic and alkaline waters. The number of taxa detected depends on the number of individuals counted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041025Z-east-central-europe-fen-groundwater-and-testate-amoeba-assemblages
kind: record
repository: CultureBotAI/HabitatMech
title: Groundwater chemistry and testate-amoeba communities of calcareous spring fens
started_at: '2026-12-19T04:08:41.410780Z'
finished_at: '2026-12-19T04:10:25.963063Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second reader verified the 2006 site and substrate design,
    original ordination and richness result. The deposited 2022 counts were independently
    joined to site, sample and water chemistry by identifier.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface moss and waterlogged sediment in calcareous spring fens held different
  assemblages of testate amoebae. The authors related community composition to substrate
  and groundwater mineral chemistry. They found no clear species-richness trend along
  the regional poor-to-rich fen gradient.
source:
  git_revision: c645bf36af97ea33119851c49bcf2bd1a044f5f8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/fen.yaml
    sha256: 4a9394df55acdb88732aae546f3c45b83f7bd61450fe8f294d8151946474aca9
    role: target
  - path: reviews/structured/20261217T014330Z-minnesota-calcareous-fen-peat-carbonate/review.yaml
    sha256: 5c448da9a23c6e606690986a87be7452f97562b1b636c734b89b5fd58a6512ee
    role: context
targets:
- target_id: ENVO:00000232
  label: fen
  path: data/habitats/terrestrial/fen.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
scope:
  description: Opravilová and Hájek sampled freshwater calcareous spring fens in the
    Western Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater.
    Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom
    sediment and surface moss formed separate microbial habitats in these fens. The
    sites are independent examples of the habitat in the native PREGO attestation.
    The field comparisons describe community composition along a mineral and vegetation
    gradient. Groundwater pH covaried with other environmental variables. The regional
    analysis included both acidic and alkaline waters. The number of taxa detected
    depends on the number of individuals counted.
  selection: Opravilová and Hájek sampled freshwater calcareous spring fens in the
    Western Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater.
    Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom
    sediment and surface moss formed separate microbial habitats in these fens. The
    sites are independent examples of the habitat in the native PREGO attestation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000232
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000232
  locator: Record definition, PREGO attestation and three existing graphs.
  summary: Opravilová and Hájek sampled freshwater calcareous spring fens in the Western
    Carpathians. Local aquifers supply calcium–magnesium–bicarbonate groundwater.
    Shallow pits at Hrnčiarky and Hrubý Mechnáč had mean groundwater pH above 7. Bottom
    sediment and surface moss formed separate microbial habitats in these fens. The
    sites are independent examples of the habitat in the native PREGO attestation.
  snapshot_sha256: 4a9394df55acdb88732aae546f3c45b83f7bd61450fe8f294d8151946474aca9
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.sci.muni.cz/botany/vz/pdf/Opravilova-Hajek2006_Acta-Protozool.pdf
  locator: Methods, Tables 1–3 and Appendix 1.
  summary: Opravilová and Hájek (2006), Methods and Appendix 1. Fourteen spring-fen
    sites comprised seven calcareous and seven Sphagnum sites. Mean groundwater pH
    at Hrnčiarky and Hrubý Mechnáč was 7.49 and 7.55, with calcium 173.35 and 79.91
    mg/L. The authors monitored water in shallow pits near the spring or stream three
    times annually during 1999–2003. The calcareous sites exemplify the habitat definition.
    Opravilová and Hájek, Tables 1–2. Five sediment and nine bryophyte samples belong
    to the two calcareous groups. In sediment and moss respectively, Centropyxidae
    represented 41.32% and 11.44%, Difflugiidae 17.81% and 1.56%, and Euglyphidae
    10.05% and 71.60% of reported family composition. Table 2 gives group percentages
    without standard errors or a pairwise test.
  snapshot_sha256: d9d0616f764ad08bba783c9f3377d42a18a40d2bc50f3206c52479592c2b83d9
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5281/zenodo.6597295
  locator: Compiled.inf, Compiled.env and Compiled.spe.abund, IDs 1–3.
  summary: Šímová et al., Compiled-dataset.xlsx, sheets Compiled.inf, Compiled.env
    and Compiled.spe.abund. Sample IDs 1 and 2 at Hrnčiarky and ID 3 at Hrubý Mechnáč
    are surface moss from sites coded 1, calcareous fen. Groundwater pH entries are
    7.4, 7.4 and 7.7. The samples have 23, 12 and 17 nonzero taxon columns among 2,071,
    145 and 2,249 recorded individuals, respectively. Two samples share one site.
    These July 2002 observations also contributed to the 2006 paper.
  snapshot_sha256: 94317412802fa2f6a287ca4566ea2fd950ae33db3fd956e91a79582691de80a1
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.palaeo.2022.111145
  locator: Author publication record, journal abstract, Study sites and General data
    structure.
  summary: Šímová et al., Study sites, General data structure and multivariate results.
    The regional compilation comprised 264 moss samples from 114 sites. The full analysis
    retained 254 samples and 87 taxa and the minerotrophic subset 132 samples and
    66 taxa. Groundwater pH was the main measured correlate of composition in both
    analyses. The minerotrophic analysis used pH above 5.5. Calcium, magnesium and
    conductivity covaried with pH. The authors report no alkaline-only test.
  snapshot_sha256: 5246ffbdcdbb637d69ae3f3dc9d5a4a8cb93efb5691eca9e7ea0afbf11dab391
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.sci.muni.cz/botany/vz/pdf/Opravilova-Hajek2006_Acta-Protozool.pdf
  locator: Table 3 and Results.
  summary: Opravilová and Hájek, Table 3. Across 38 samples, after the first two plant-composition
    variables entered the forward-selected community model, adding sediment versus
    moss raised cumulative explained variance from 25% to 31%. Adding log calcium
    raised it to 36%, and sulfate to 39%. Predictors were retained at the 0.01 level
    in a permutation test. This model spans the complete geographic gradient. Opravilová
    and Hájek, Results, pp. 196–197. The authors detected no clear species-richness
    trend along the poor-to-rich gradient, although assemblage composition changed.
    They report only a marginal association of richness with iron, give no pH correlation
    coefficient or significance value and describe no nonlinear trend. This result
    concerns the 14-site gradient.
  snapshot_sha256: 0af8e00314db9c25d8a471ad61467e85c4e0e7820699facd2943fe3c1dfdfe5e
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261217T014330Z-minnesota-calcareous-fen-peat-carbonate/review.yaml
  locator: Previous soil profile and water chemistry assessment.
  summary: The preceding Minnesota graph documents the soil carbonate profile.
  snapshot_sha256: 5c448da9a23c6e606690986a87be7452f97562b1b636c734b89b5fd58a6512ee
  accessed_at: '2026-12-19T04:10:25.963063Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/fen.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-central-europe-fen-groundwater-and-testate-amoeba-assemblages/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-central-europe-fen-groundwater-and-testate-amoeba-assemblages/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-central-europe-fen-groundwater-and-testate-amoeba-assemblages/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Groundwater chemistry and testate-amoeba communities of calcareous spring
    fens
  outcome: supported
  summary: Opravilová and Hájek (2006), Methods and Appendix 1. Fourteen spring-fen
    sites comprised seven calcareous and seven Sphagnum sites. Mean groundwater pH
    at Hrnčiarky and Hrubý Mechnáč was 7.49 and 7.55, with calcium 173.35 and 79.91
    mg/L. The authors monitored water in shallow pits near the spring or stream three
    times annually during 1999–2003. The calcareous sites exemplify the habitat definition.
    Šímová et al., Compiled-dataset.xlsx, sheets Compiled.inf, Compiled.env and Compiled.spe.abund.
    Sample IDs 1 and 2 at Hrnčiarky and ID 3 at Hrubý Mechnáč are surface moss from
    sites coded 1, calcareous fen. Groundwater pH entries are 7.4, 7.4 and 7.7. The
    samples have 23, 12 and 17 nonzero taxon columns among 2,071, 145 and 2,249 recorded
    individuals, respectively. Two samples share one site. These July 2002 observations
    also contributed to the 2006 paper. Opravilová and Hájek, Tables 1–2. Five sediment
    and nine bryophyte samples belong to the two calcareous groups. In sediment and
    moss respectively, Centropyxidae represented 41.32% and 11.44%, Difflugiidae 17.81%
    and 1.56%, and Euglyphidae 10.05% and 71.60% of reported family composition. Table
    2 gives group percentages without standard errors or a pairwise test. Opravilová
    and Hájek, Table 3. Across 38 samples, after the first two plant-composition variables
    entered the forward-selected community model, adding sediment versus moss raised
    cumulative explained variance from 25% to 31%. Adding log calcium raised it to
    36%, and sulfate to 39%. Predictors were retained at the 0.01 level in a permutation
    test. This model spans the complete geographic gradient. Šímová et al., Study
    sites, General data structure and multivariate results. The regional compilation
    comprised 264 moss samples from 114 sites. The full analysis retained 254 samples
    and 87 taxa and the minerotrophic subset 132 samples and 66 taxa. Groundwater
    pH was the main measured correlate of composition in both analyses. The minerotrophic
    analysis used pH above 5.5. Calcium, magnesium and conductivity covaried with
    pH. The authors report no alkaline-only test. Opravilová and Hájek, Results, pp.
    196–197. The authors detected no clear species-richness trend along the poor-to-rich
    gradient, although assemblage composition changed. They report only a marginal
    association of richness with iron, give no pH correlation coefficient or significance
    value and describe no nonlinear trend. This result concerns the 14-site gradient.
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: east-central-europe-fen-groundwater-and-testate-amoeba-assemblages
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Calcareous groundwater-fed peatlands lack a direct microbial community comparison
  description: The prior graphs study water chemistry, raft material, methane and
    peat carbonate. Counts from sampled sediment and moss permit a direct comparison
    of microbial community composition within calcareous fens.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the calcareous spring-fen microbial assemblages, preserving field
    substrate, the measured groundwater and the species-richness result.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three preceding graphs and the frozen PREGO taxon assertion.
  - Confirm groundwater pH from original site measurements, and pair actual counts
    by sample identifier.
  - Keep ordination and richness findings within the field surveys and retain overlapping
    specimens.
  target_ids:
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
limitations:
- The 2006 study monitored 14 sites in 1999–2003 and collected 29 moss and nine sediment
  samples in July 2002. Five sediment and nine moss samples fell in the calcareous
  groups. Its repeated water measurements and its multiple biological samples within
  a site have different denominators. The regional study reused the 29 moss samples
  and included additional sites.
- The field comparisons describe community composition along a mineral and vegetation
  gradient. Groundwater pH covaried with other environmental variables. The regional
  analysis included both acidic and alkaline waters. The number of taxa detected depends
  on the number of individuals counted.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T014330Z-minnesota-calcareous-fen-peat-carbonate
  relationship: The Minnesota study measured calcareous wetland carbonate profiles.
    This Western Carpathian field dataset sampled living habitat components and counted
    their testate-amoeba assemblages.
```
