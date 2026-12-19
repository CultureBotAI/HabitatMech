# Twelve years of crop rotation and topsoil microbial biomass at Kellogg Biological Station

- Review: 20261219T044004Z-kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:38:20.816627Z
- Finished UTC: 2026-12-19T04:40:04.026321Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil microbial biomass C and N were higher after particular maize-based rotations than after continuous maize. Red-clover rotation soil also showed greater β-glucosidase activity. The full-panel catabolic evenness index varied by season and showed no detected rotation effect.

## Scope And Provenance

The field experiment at Kellogg Biological Station in Michigan is an agricultural ecosystem with annual grain crops, including maize grown in all compared plots in 2012. The PREGO taxon count describes the native record. The Michigan plots provide independent field evidence. Rotation treatments combine plant identity, crop sequence and inclusion of cover crops. Fumigation-extraction estimates whole microbial C and N pools. Substrate assays characterize potential activity and substrate-use evenness in collected soil. Individual microbial taxa were unmeasured.

Selection: The field experiment at Kellogg Biological Station in Michigan is an agricultural ecosystem with annual grain crops, including maize grown in all compared plots in 2012. The PREGO taxon count describes the native record. The Michigan plots provide independent field evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cccc185e906679467ebce29eaaea0e91b478d893.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000077 | data/habitats/terrestrial/agricultural_ecosystem.yaml | generated | agricultural ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000077 | The native validation passed. |
| overlay | passed | True | ENVO:00000077 | The native validation passed. |
| strict | passed | True | ENVO:00000077 | The native validation passed. |

## Scientific And Domain Assessments

### Twelve years of crop rotation and topsoil microbial biomass at Kellogg Biological Station

evidence: supported. Targets: ENVO:00000077.

McDaniel and Grandy, Methods pp. 584–586. Five cropping histories ranging from continuous maize to maize–soybean–wheat with clover and rye were sampled in a common maize year. All four blocks received the same tillage and no fertilizer. Three inter-row 0–10 cm cores per plot were pooled on each of three dates. Fig. 2 and §3.2. Across the three sampling dates the maize–soybean–wheat rotation with red clover had 112% higher microbial biomass C than continuous maize and 28% higher than maize–soybean (reported P = 0.023). The field-soil fumigation-extraction estimates spanned 60–1661 µg C per gram of soil across all observations. Rotation P = 0.008 and season-by-rotation P = 0.791. Fig. 2 and §3.2. Microbial biomass N was 57% higher in maize–soybean–wheat, 54% higher with added red clover, and 50% higher with added clover and rye than in continuous maize (reported P &lt; 0.037). Values ranged from 6 to 61 µg N per gram of soil. Rotation P = 0.005 and season-by-rotation P = 0.306. Fig. 2 gives means and standard errors for four plots. Fig. 2 and §3.2. More diverse rotation soils had a higher microbial biomass C:N ratio in summer. The authors detected no corresponding spring or autumn contrast. The season-by-rotation test gave P = 0.013 and the rotation main effect P = 0.193. These are ratios between the measured microbial pools. Table 2. For continuous maize versus maize–soybean–wheat with red clover, mean β-glucosidase activities were 94 ± 8 versus 148 ± 5 in spring, 100 ± 5 versus 146 ± 12 in summer and 111 ± 9 versus 138 ± 10 in autumn, nmol product per gram dry soil per hour (mean ± SE, four blocks). Rotation P = 0.017. Season and season-by-rotation gave P = 0.775 and 0.852. Table 4 and §2.2. The full set of 31 substrates gave no detected rotation effect on evenness of the soil respiration responses (P = 0.357), a season effect (P &lt; 0.001), and no interaction (P = 0.928). Rotations differed when the carboxylic-acid and remaining substrates were examined separately (P = 0.028 and 0.035). These indices describe the distribution of responses across carbon substrates.

## Findings

### F1: The agricultural ecosystem record lacks a direct field soil microbial biomass contrast

minor / open / confirmed; issue key: kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass.

The existing Missouri tillage graph characterizes seedbed and soil erosion. The California experiment measures combined soil and root carbon dioxide. Add microbial biomass C and N, their seasonal stoichiometry, measured enzyme activity and the full-panel evenness result in the Michigan topsoil.

## Recommended Actions And Acceptance Checks

### ACT1

Add microbial biomass C and N, their seasonal stoichiometry, measured enzyme activity and the full-panel evenness result in the Michigan topsoil.

- Keep the two earlier graphs and 31 PREGO taxon assertions.
- Verify the biomass pool, treatment and actual field replication from Fig. 2.
- Retain the full-panel evenness null and distinguish it from the subset effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000077; Source attestations and preceding field comparisons. | supports | The field experiment at Kellogg Biological Station in Michigan is an agricultural ecosystem with annual grain crops, including maize grown in all compared plots in 2012. The PREGO taxon count describes the native record. The Michigan plots provide independent field evidence. |
| E2 | DOI:10.5194/soil-2-583-2016; Methods §§2–2.3, Fig. 2 microbial C and N and their ratio, Tables 2 and 4. | supports | Fig. 2 and §3.2. Across the three sampling dates the maize–soybean–wheat rotation with red clover had 112% higher microbial biomass C than continuous maize and 28% higher than maize–soybean (reported P = 0.023). The field-soil fumigation-extraction estimates spanned 60–1661 µg C per gram of soil across all observations. Rotation P = 0.008 and season-by-rotation P = 0.791. |
| E3 | DOI:10.5194/soil-2-583-2016; Publisher XML, soil microbial dynamics and Table 2. | supports | Fig. 2 and §3.2. Microbial biomass N was 57% higher in maize–soybean–wheat, 54% higher with added red clover, and 50% higher with added clover and rye than in continuous maize (reported P &lt; 0.037). Values ranged from 6 to 61 µg N per gram of soil. Rotation P = 0.005 and season-by-rotation P = 0.306. Fig. 2 gives means and standard errors for four plots. Table 2. For continuous maize versus maize–soybean–wheat with red clover, mean β-glucosidase activities were 94 ± 8 versus 148 ± 5 in spring, 100 ± 5 versus 146 ± 12 in summer and 111 ± 9 versus 138 ± 10 in autumn, nmol product per gram dry soil per hour (mean ± SE, four blocks). Rotation P = 0.017. Season and season-by-rotation gave P = 0.775 and 0.852. |
| E4 | reviews/structured/20261216T170356Z-kingdom-city-corn-tillage/review.yaml; Previous reviewed field experiment. | supports | The existing Missouri tillage graph characterizes seedbed and soil erosion. The California experiment measures combined soil and root carbon dioxide. |

## Limits And Additional Notes

- Five cropping histories were represented in four field blocks. The experiment began in 2000. Three inter-row 0–10 cm cores were homogenized for each plot in April, July and November 2012. Means use four plot composites per rotation and date. The time series follows the same plots through the maize year.
- Rotation treatments combine plant identity, crop sequence and inclusion of cover crops. Fumigation-extraction estimates whole microbial C and N pools. Substrate assays characterize potential activity and substrate-use evenness in collected soil. Individual microbial taxa were unmeasured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T044004Z-kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Twelve years of crop rotation and topsoil microbial biomass at Kellogg Biological
  Station
started_at: '2026-12-19T04:38:20.816627Z'
finished_at: '2026-12-19T04:40:04.026321Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked Fig. 2, field plot replication,
    biomass units, season interactions and the distinction from potential mineralization
    in Fig. 1. The publisher table was checked against the plot count, standard errors
    and separate season and rotation tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil microbial biomass C and N were higher after particular maize-based rotations
  than after continuous maize. Red-clover rotation soil also showed greater β-glucosidase
  activity. The full-panel catabolic evenness index varied by season and showed no
  detected rotation effect.
source:
  git_revision: cccc185e906679467ebce29eaaea0e91b478d893
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_ecosystem.yaml
    sha256: 120bb190084f27e5c8bf573c654c70323184dfe8e86f38dfcaf32834c2afe15f
    role: target
  - path: reviews/structured/20261216T170356Z-kingdom-city-corn-tillage/review.yaml
    sha256: 36de5d580a89114d2f1944a7e36ff475cb9d83a1ee788fea364f33cfad68a73d
    role: context
targets:
- target_id: ENVO:00000077
  label: agricultural ecosystem
  path: data/habitats/terrestrial/agricultural_ecosystem.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
scope:
  description: The field experiment at Kellogg Biological Station in Michigan is an
    agricultural ecosystem with annual grain crops, including maize grown in all compared
    plots in 2012. The PREGO taxon count describes the native record. The Michigan
    plots provide independent field evidence. Rotation treatments combine plant identity,
    crop sequence and inclusion of cover crops. Fumigation-extraction estimates whole
    microbial C and N pools. Substrate assays characterize potential activity and
    substrate-use evenness in collected soil. Individual microbial taxa were unmeasured.
  selection: The field experiment at Kellogg Biological Station in Michigan is an
    agricultural ecosystem with annual grain crops, including maize grown in all compared
    plots in 2012. The PREGO taxon count describes the native record. The Michigan
    plots provide independent field evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000077
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000077
  locator: Source attestations and preceding field comparisons.
  summary: The field experiment at Kellogg Biological Station in Michigan is an agricultural
    ecosystem with annual grain crops, including maize grown in all compared plots
    in 2012. The PREGO taxon count describes the native record. The Michigan plots
    provide independent field evidence.
  snapshot_sha256: 120bb190084f27e5c8bf573c654c70323184dfe8e86f38dfcaf32834c2afe15f
  accessed_at: '2026-12-19T04:40:04.026321Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/soil-2-583-2016
  locator: Methods §§2–2.3, Fig. 2 microbial C and N and their ratio, Tables 2 and
    4.
  summary: Fig. 2 and §3.2. Across the three sampling dates the maize–soybean–wheat
    rotation with red clover had 112% higher microbial biomass C than continuous maize
    and 28% higher than maize–soybean (reported P = 0.023). The field-soil fumigation-extraction
    estimates spanned 60–1661 µg C per gram of soil across all observations. Rotation
    P = 0.008 and season-by-rotation P = 0.791.
  snapshot_sha256: c712ba2aa3e60db949897be97c17c7ab8fc5b01b0ea4833668f73149b47dba22
  accessed_at: '2026-12-19T04:40:04.026321Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5194/soil-2-583-2016
  locator: Publisher XML, soil microbial dynamics and Table 2.
  summary: Fig. 2 and §3.2. Microbial biomass N was 57% higher in maize–soybean–wheat,
    54% higher with added red clover, and 50% higher with added clover and rye than
    in continuous maize (reported P < 0.037). Values ranged from 6 to 61 µg N per
    gram of soil. Rotation P = 0.005 and season-by-rotation P = 0.306. Fig. 2 gives
    means and standard errors for four plots. Table 2. For continuous maize versus
    maize–soybean–wheat with red clover, mean β-glucosidase activities were 94 ± 8
    versus 148 ± 5 in spring, 100 ± 5 versus 146 ± 12 in summer and 111 ± 9 versus
    138 ± 10 in autumn, nmol product per gram dry soil per hour (mean ± SE, four blocks).
    Rotation P = 0.017. Season and season-by-rotation gave P = 0.775 and 0.852.
  snapshot_sha256: b21fed2cc9bc155f75948092e6433d5870817fa1e9fbee25f996c04d9aff3d91
  accessed_at: '2026-12-19T04:40:04.026321Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261216T170356Z-kingdom-city-corn-tillage/review.yaml
  locator: Previous reviewed field experiment.
  summary: The existing Missouri tillage graph characterizes seedbed and soil erosion.
    The California experiment measures combined soil and root carbon dioxide.
  snapshot_sha256: 36de5d580a89114d2f1944a7e36ff475cb9d83a1ee788fea364f33cfad68a73d
  accessed_at: '2026-12-19T04:40:04.026321Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Twelve years of crop rotation and topsoil microbial biomass at Kellogg Biological
    Station
  outcome: supported
  summary: McDaniel and Grandy, Methods pp. 584–586. Five cropping histories ranging
    from continuous maize to maize–soybean–wheat with clover and rye were sampled
    in a common maize year. All four blocks received the same tillage and no fertilizer.
    Three inter-row 0–10 cm cores per plot were pooled on each of three dates. Fig.
    2 and §3.2. Across the three sampling dates the maize–soybean–wheat rotation with
    red clover had 112% higher microbial biomass C than continuous maize and 28% higher
    than maize–soybean (reported P = 0.023). The field-soil fumigation-extraction
    estimates spanned 60–1661 µg C per gram of soil across all observations. Rotation
    P = 0.008 and season-by-rotation P = 0.791. Fig. 2 and §3.2. Microbial biomass
    N was 57% higher in maize–soybean–wheat, 54% higher with added red clover, and
    50% higher with added clover and rye than in continuous maize (reported P < 0.037).
    Values ranged from 6 to 61 µg N per gram of soil. Rotation P = 0.005 and season-by-rotation
    P = 0.306. Fig. 2 gives means and standard errors for four plots. Fig. 2 and §3.2.
    More diverse rotation soils had a higher microbial biomass C:N ratio in summer.
    The authors detected no corresponding spring or autumn contrast. The season-by-rotation
    test gave P = 0.013 and the rotation main effect P = 0.193. These are ratios between
    the measured microbial pools. Table 2. For continuous maize versus maize–soybean–wheat
    with red clover, mean β-glucosidase activities were 94 ± 8 versus 148 ± 5 in spring,
    100 ± 5 versus 146 ± 12 in summer and 111 ± 9 versus 138 ± 10 in autumn, nmol
    product per gram dry soil per hour (mean ± SE, four blocks). Rotation P = 0.017.
    Season and season-by-rotation gave P = 0.775 and 0.852. Table 4 and §2.2. The
    full set of 31 substrates gave no detected rotation effect on evenness of the
    soil respiration responses (P = 0.357), a season effect (P < 0.001), and no interaction
    (P = 0.928). Rotations differed when the carboxylic-acid and remaining substrates
    were examined separately (P = 0.028 and 0.035). These indices describe the distribution
    of responses across carbon substrates.
  target_ids:
  - ENVO:00000077
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kellogg-crop-rotation-and-agroecosystem-soil-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The agricultural ecosystem record lacks a direct field soil microbial biomass
    contrast
  description: The existing Missouri tillage graph characterizes seedbed and soil
    erosion. The California experiment measures combined soil and root carbon dioxide.
    Add microbial biomass C and N, their seasonal stoichiometry, measured enzyme activity
    and the full-panel evenness result in the Michigan topsoil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add microbial biomass C and N, their seasonal stoichiometry, measured
    enzyme activity and the full-panel evenness result in the Michigan topsoil.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the two earlier graphs and 31 PREGO taxon assertions.
  - Verify the biomass pool, treatment and actual field replication from Fig. 2.
  - Retain the full-panel evenness null and distinguish it from the subset effects.
  target_ids:
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
limitations:
- Five cropping histories were represented in four field blocks. The experiment began
  in 2000. Three inter-row 0–10 cm cores were homogenized for each plot in April,
  July and November 2012. Means use four plot composites per rotation and date. The
  time series follows the same plots through the maize year.
- Rotation treatments combine plant identity, crop sequence and inclusion of cover
  crops. Fumigation-extraction estimates whole microbial C and N pools. Substrate
  assays characterize potential activity and substrate-use evenness in collected soil.
  Individual microbial taxa were unmeasured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T170356Z-kingdom-city-corn-tillage
  relationship: The existing Missouri tillage graph characterizes seedbed and soil
    erosion. The California experiment measures combined soil and root carbon dioxide.
```
