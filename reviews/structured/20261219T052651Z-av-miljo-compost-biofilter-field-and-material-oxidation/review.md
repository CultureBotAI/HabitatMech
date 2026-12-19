# Methane oxidation and compost respiration in the AV Miljø landfill gas biofilter

- Review: 20261219T052651Z-av-miljo-compost-biofilter-field-and-material-oxidation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:25:21.023048Z
- Finished UTC: 2026-12-19T05:26:51.976444Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The temperature assigned to a field compost composite changed its methane oxidation rate. Between 55 and 70 °C oxidation declined while respiration in separate portions continued to increase. Field gas balances estimated net removal across one pilot bed on nine dates.

## Scope And Provenance

Scheutz et al. identify the compost oxidation bed receiving landfill gas at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the finished bed are literature examples of ENVO:00002153. The one PREGO taxon assertion supplies the native source count. The study has no specimen link to that assertion or to the separate GOLD methane record. The controlled temperature result concerns the sampled compost. Field calculations integrate the full pilot bed and may include methane consumed below the compost. They omit landfill gas that bypassed the pilot. The authors provide no replicate landfill or cover, no Table 1 test statistic, and no within-condition replication for three methane assay temperatures.

Selection: Scheutz et al. identify the compost oxidation bed receiving landfill gas at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the finished bed are literature examples of ENVO:00002153. The one PREGO taxon assertion supplies the native source count. The study has no specimen link to that assertion or to the separate GOLD methane record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 43dc61a68f1174caed79ab798897553fc38dbcfc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002153 | data/habitats/engineered/compost_biofilter.yaml | generated | compost biofilter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002153 | The native validation passed. |
| overlay | passed | True | ENVO:00002153 | The native validation passed. |
| strict | passed | True | ENVO:00002153 | The native validation passed. |

## Scientific And Domain Assessments

### Methane oxidation and compost respiration in the AV Miljø landfill gas biofilter

evidence: supported. Targets: ENVO:00002153.

Scheutz et al., abstract and Section 2.1. The authors studied a compost biofilter receiving gas from the AV Miljø landfill. Its oxidation layer supplied the November 2012 and April 2013 composites. Both dates characterize one pilot bed. Section 2.1 and Table 1. The November composite combined five depths from 20 to 90 cm at one location. The eight laboratory temperature groups used portions of this composite. The methane assay used single portions at 4, 10 and 40 °C and duplicates at the other temperatures. Blank bottles contained no compost. Consequently the rates describe potential in this field sample. Table 1 and Section 3.1. Methane oxidation at 20, 30, 55 and 70 °C was 6.0 ± 0.5, 25 ± 1.5, 73 ± 4.6 and 2.0 ± 0.11 µg CH₄ per g dry compost per hour, respectively. The initial methane disappearance rates peaked at 55 °C among the eight temperatures tested. The authors describe a significant decline at 70 °C without a test statistic or definition of the tabulated ±. Table 1. In the separate respiration assay on the same composite, carbon dioxide production at 20, 30, 55 and 70 °C was 4.2 ± 0.30, 5.6 ± 0.19, 43 ± 1.1 and 73 ± 1.3 µg CO₂ per g dry compost per hour. The continued increase from 55 to 70 °C distinguishes compost respiration from the accompanying decline in methane oxidation. It also establishes a second source of carbon dioxide in the field balance. Table 3, two campaigns. The printed carbon-balance estimates span 56.3–100%, compared with the 84–100% range in the Results. Available tracer estimates span 97.4–98.9%. Point rates ranged from −0.06 to 39.91 and from 7.41 to 124.18 g CH₄ per m² per day, respectively. Two 100% entries followed a negative surface flux. The carbon method assumes vertical flow and omits compost respiration. Tracer estimates can include oxidation below the compost. Section 2.5 and Table 4. In nine campaigns, researchers combined measured inlet methane with interpolated surface emissions from 50 locations per campaign. The resulting removal ranged from 81% to above 99% of gas supplied to the pilot, or 7.6–18.3 g CH₄ per m² per day. In the 8 March 2013 row, 7,732 minus 332 equals 7,400 g methane-C/day, while the table prints 7,516. The 29 March 2014 inferred compost-respiration residual is −4,639 g C/day. Gas bypassing the pilot lies outside this balance.

## Findings

### F1: Temperature-dependent oxidation in compost and field estimates of methane removal are missing from the column-loading graph

minor / open / confirmed; issue key: av-miljo-compost-biofilter-field-and-material-oxidation.

The Frasi graph documents loading phases in a laboratory column packed with compost and sand from a different facility. Those phases give a measured fractional-removal response. Append the field compost temperature assays and source-bounded point and whole-bed methane-removal estimates.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field compost temperature assays and source-bounded point and whole-bed methane-removal estimates.

- Preserve the Frasi graph, reviewed label and PREGO source.
- Separate temperature-dependent methane disappearance from the non-methane respiration assay on one field composite.
- Verify both tabulated field balance ranges and the March discrepancies, including the pilot-only denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002153; Source attestations and preceding field comparisons. | supports | Scheutz et al. identify the compost oxidation bed receiving landfill gas at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the finished bed are literature examples of ENVO:00002153. The one PREGO taxon assertion supplies the native source count. The study has no specimen link to that assertion or to the separate GOLD methane record. |
| E2 | DOI:10.1016/j.wasman.2017.01.012; Section 2.1, Section 3.1 and Table 1, November composite laboratory assays. | supports | Table 1 and Section 3.1. Methane oxidation at 20, 30, 55 and 70 °C was 6.0 ± 0.5, 25 ± 1.5, 73 ± 4.6 and 2.0 ± 0.11 µg CH₄ per g dry compost per hour, respectively. The initial methane disappearance rates peaked at 55 °C among the eight temperatures tested. The authors describe a significant decline at 70 °C without a test statistic or definition of the tabulated ±. Table 1. In the separate respiration assay on the same composite, carbon dioxide production at 20, 30, 55 and 70 °C was 4.2 ± 0.30, 5.6 ± 0.19, 43 ± 1.1 and 73 ± 1.3 µg CO₂ per g dry compost per hour. The continued increase from 55 to 70 °C distinguishes compost respiration from the accompanying decline in methane oxidation. It also establishes a second source of carbon dioxide in the field balance. |
| E3 | DOI:10.1016/j.wasman.2017.01.012; Sections 2.3–2.5 and 3.3–3.4, Tables 3–4. Field balances and denominator. | supports | Table 3, two campaigns. The printed carbon-balance estimates span 56.3–100%, compared with the 84–100% range in the Results. Available tracer estimates span 97.4–98.9%. Point rates ranged from −0.06 to 39.91 and from 7.41 to 124.18 g CH₄ per m² per day, respectively. Two 100% entries followed a negative surface flux. The carbon method assumes vertical flow and omits compost respiration. Tracer estimates can include oxidation below the compost. Section 2.5 and Table 4. In nine campaigns, researchers combined measured inlet methane with interpolated surface emissions from 50 locations per campaign. The resulting removal ranged from 81% to above 99% of gas supplied to the pilot, or 7.6–18.3 g CH₄ per m² per day. In the 8 March 2013 row, 7,732 minus 332 equals 7,400 g methane-C/day, while the table prints 7,516. The 29 March 2014 inferred compost-respiration residual is −4,639 g C/day. Gas bypassing the pilot lies outside this balance. |
| E4 | reviews/structured/20261215T130944Z-compost-biofilter-methane-loading/review.yaml; Previous reviewed field experiment. | supports | The Frasi graph documents loading phases in a laboratory column packed with compost and sand from a different facility. Those phases give a measured fractional-removal response. |

## Limits And Additional Notes

- One field biofilter supplied the study. A November 2012 sample combined compost from five depths at one location. Laboratory repeats used portions of that composite. Nine field campaigns measured incoming methane and spatially sampled surface emissions from January 2013 to March 2014.
- The controlled temperature result concerns the sampled compost. Field calculations integrate the full pilot bed and may include methane consumed below the compost. They omit landfill gas that bypassed the pilot. The authors provide no replicate landfill or cover, no Table 1 test statistic, and no within-condition replication for three methane assay temperatures.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T052651Z-av-miljo-compost-biofilter-field-and-material-oxidation
kind: record
repository: CultureBotAI/HabitatMech
title: Methane oxidation and compost respiration in the AV Miljø landfill gas biofilter
started_at: '2026-12-19T05:25:21.023048Z'
finished_at: '2026-12-19T05:26:51.976444Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked Table 1, Table 3 and Table 4 against the
    author-deposited accepted paper and compared the reported efficiencies and the
    March balance discrepancies with the table entries. The source identity and prior
    Frasi graph were checked independently of the separate GOLD methane record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The temperature assigned to a field compost composite changed its methane
  oxidation rate. Between 55 and 70 °C oxidation declined while respiration in separate
  portions continued to increase. Field gas balances estimated net removal across
  one pilot bed on nine dates.
source:
  git_revision: 43dc61a68f1174caed79ab798897553fc38dbcfc
  state: git_commit
  inputs:
  - path: data/habitats/engineered/compost_biofilter.yaml
    sha256: da8ed2105e896c392d32b05f7037af5ab3dcc3ec6dcb2049aadf57846b4b83bc
    role: target
  - path: reviews/structured/20261215T130944Z-compost-biofilter-methane-loading/review.yaml
    sha256: cc6ead0012faecb8ca2ff5d5ceebb6172ed0a6d83c0a94812615dab0279cfc31
    role: context
targets:
- target_id: ENVO:00002153
  label: compost biofilter
  path: data/habitats/engineered/compost_biofilter.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative study graph
scope:
  description: Scheutz et al. identify the compost oxidation bed receiving landfill
    gas at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the
    finished bed are literature examples of ENVO:00002153. The one PREGO taxon assertion
    supplies the native source count. The study has no specimen link to that assertion
    or to the separate GOLD methane record. The controlled temperature result concerns
    the sampled compost. Field calculations integrate the full pilot bed and may include
    methane consumed below the compost. They omit landfill gas that bypassed the pilot.
    The authors provide no replicate landfill or cover, no Table 1 test statistic,
    and no within-condition replication for three methane assay temperatures.
  selection: Scheutz et al. identify the compost oxidation bed receiving landfill
    gas at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the
    finished bed are literature examples of ENVO:00002153. The one PREGO taxon assertion
    supplies the native source count. The study has no specimen link to that assertion
    or to the separate GOLD methane record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002153
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002153
  locator: Source attestations and preceding field comparisons.
  summary: Scheutz et al. identify the compost oxidation bed receiving landfill gas
    at AV Miljø, Denmark, as a pilot biocover and biofilter. Its compost and the finished
    bed are literature examples of ENVO:00002153. The one PREGO taxon assertion supplies
    the native source count. The study has no specimen link to that assertion or to
    the separate GOLD methane record.
  snapshot_sha256: da8ed2105e896c392d32b05f7037af5ab3dcc3ec6dcb2049aadf57846b4b83bc
  accessed_at: '2026-12-19T05:26:51.976444Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.wasman.2017.01.012
  locator: Section 2.1, Section 3.1 and Table 1, November composite laboratory assays.
  summary: Table 1 and Section 3.1. Methane oxidation at 20, 30, 55 and 70 °C was
    6.0 ± 0.5, 25 ± 1.5, 73 ± 4.6 and 2.0 ± 0.11 µg CH₄ per g dry compost per hour,
    respectively. The initial methane disappearance rates peaked at 55 °C among the
    eight temperatures tested. The authors describe a significant decline at 70 °C
    without a test statistic or definition of the tabulated ±. Table 1. In the separate
    respiration assay on the same composite, carbon dioxide production at 20, 30,
    55 and 70 °C was 4.2 ± 0.30, 5.6 ± 0.19, 43 ± 1.1 and 73 ± 1.3 µg CO₂ per g dry
    compost per hour. The continued increase from 55 to 70 °C distinguishes compost
    respiration from the accompanying decline in methane oxidation. It also establishes
    a second source of carbon dioxide in the field balance.
  snapshot_sha256: 802b2ecd0cd4bc737845aeff7cef5f62aa3fe831078b7921362e536fcbc1ab12
  accessed_at: '2026-12-19T05:26:51.976444Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.wasman.2017.01.012
  locator: Sections 2.3–2.5 and 3.3–3.4, Tables 3–4. Field balances and denominator.
  summary: Table 3, two campaigns. The printed carbon-balance estimates span 56.3–100%,
    compared with the 84–100% range in the Results. Available tracer estimates span
    97.4–98.9%. Point rates ranged from −0.06 to 39.91 and from 7.41 to 124.18 g CH₄
    per m² per day, respectively. Two 100% entries followed a negative surface flux.
    The carbon method assumes vertical flow and omits compost respiration. Tracer
    estimates can include oxidation below the compost. Section 2.5 and Table 4. In
    nine campaigns, researchers combined measured inlet methane with interpolated
    surface emissions from 50 locations per campaign. The resulting removal ranged
    from 81% to above 99% of gas supplied to the pilot, or 7.6–18.3 g CH₄ per m² per
    day. In the 8 March 2013 row, 7,732 minus 332 equals 7,400 g methane-C/day, while
    the table prints 7,516. The 29 March 2014 inferred compost-respiration residual
    is −4,639 g C/day. Gas bypassing the pilot lies outside this balance.
  snapshot_sha256: 802b2ecd0cd4bc737845aeff7cef5f62aa3fe831078b7921362e536fcbc1ab12
  accessed_at: '2026-12-19T05:26:51.976444Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261215T130944Z-compost-biofilter-methane-loading/review.yaml
  locator: Previous reviewed field experiment.
  summary: The Frasi graph documents loading phases in a laboratory column packed
    with compost and sand from a different facility. Those phases give a measured
    fractional-removal response.
  snapshot_sha256: cc6ead0012faecb8ca2ff5d5ceebb6172ed0a6d83c0a94812615dab0279cfc31
  accessed_at: '2026-12-19T05:26:51.976444Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/compost_biofilter.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/av-miljo-compost-biofilter-field-and-material-oxidation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/av-miljo-compost-biofilter-field-and-material-oxidation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/av-miljo-compost-biofilter-field-and-material-oxidation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane oxidation and compost respiration in the AV Miljø landfill gas biofilter
  outcome: supported
  summary: Scheutz et al., abstract and Section 2.1. The authors studied a compost
    biofilter receiving gas from the AV Miljø landfill. Its oxidation layer supplied
    the November 2012 and April 2013 composites. Both dates characterize one pilot
    bed. Section 2.1 and Table 1. The November composite combined five depths from
    20 to 90 cm at one location. The eight laboratory temperature groups used portions
    of this composite. The methane assay used single portions at 4, 10 and 40 °C and
    duplicates at the other temperatures. Blank bottles contained no compost. Consequently
    the rates describe potential in this field sample. Table 1 and Section 3.1. Methane
    oxidation at 20, 30, 55 and 70 °C was 6.0 ± 0.5, 25 ± 1.5, 73 ± 4.6 and 2.0 ±
    0.11 µg CH₄ per g dry compost per hour, respectively. The initial methane disappearance
    rates peaked at 55 °C among the eight temperatures tested. The authors describe
    a significant decline at 70 °C without a test statistic or definition of the tabulated
    ±. Table 1. In the separate respiration assay on the same composite, carbon dioxide
    production at 20, 30, 55 and 70 °C was 4.2 ± 0.30, 5.6 ± 0.19, 43 ± 1.1 and 73
    ± 1.3 µg CO₂ per g dry compost per hour. The continued increase from 55 to 70
    °C distinguishes compost respiration from the accompanying decline in methane
    oxidation. It also establishes a second source of carbon dioxide in the field
    balance. Table 3, two campaigns. The printed carbon-balance estimates span 56.3–100%,
    compared with the 84–100% range in the Results. Available tracer estimates span
    97.4–98.9%. Point rates ranged from −0.06 to 39.91 and from 7.41 to 124.18 g CH₄
    per m² per day, respectively. Two 100% entries followed a negative surface flux.
    The carbon method assumes vertical flow and omits compost respiration. Tracer
    estimates can include oxidation below the compost. Section 2.5 and Table 4. In
    nine campaigns, researchers combined measured inlet methane with interpolated
    surface emissions from 50 locations per campaign. The resulting removal ranged
    from 81% to above 99% of gas supplied to the pilot, or 7.6–18.3 g CH₄ per m² per
    day. In the 8 March 2013 row, 7,732 minus 332 equals 7,400 g methane-C/day, while
    the table prints 7,516. The 29 March 2014 inferred compost-respiration residual
    is −4,639 g C/day. Gas bypassing the pilot lies outside this balance.
  target_ids:
  - ENVO:00002153
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: av-miljo-compost-biofilter-field-and-material-oxidation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Temperature-dependent oxidation in compost and field estimates of methane
    removal are missing from the column-loading graph
  description: The Frasi graph documents loading phases in a laboratory column packed
    with compost and sand from a different facility. Those phases give a measured
    fractional-removal response. Append the field compost temperature assays and source-bounded
    point and whole-bed methane-removal estimates.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002153
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field compost temperature assays and source-bounded point
    and whole-bed methane-removal estimates.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Frasi graph, reviewed label and PREGO source.
  - Separate temperature-dependent methane disappearance from the non-methane respiration
    assay on one field composite.
  - Verify both tabulated field balance ranges and the March discrepancies, including
    the pilot-only denominator.
  target_ids:
  - ENVO:00002153
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative study graph
limitations:
- One field biofilter supplied the study. A November 2012 sample combined compost
  from five depths at one location. Laboratory repeats used portions of that composite.
  Nine field campaigns measured incoming methane and spatially sampled surface emissions
  from January 2013 to March 2014.
- The controlled temperature result concerns the sampled compost. Field calculations
  integrate the full pilot bed and may include methane consumed below the compost.
  They omit landfill gas that bypassed the pilot. The authors provide no replicate
  landfill or cover, no Table 1 test statistic, and no within-condition replication
  for three methane assay temperatures.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T130944Z-compost-biofilter-methane-loading
  relationship: The Frasi graph documents loading phases in a laboratory column packed
    with compost and sand from a different facility. Those phases give a measured
    fractional-removal response.
```
