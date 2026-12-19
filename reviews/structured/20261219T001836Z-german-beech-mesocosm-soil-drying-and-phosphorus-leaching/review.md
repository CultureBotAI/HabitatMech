# Soil water potential and phosphorus leaching after drying and rewetting German beech forest soils

- Review: 20261219T001836Z-german-beech-mesocosm-soil-drying-and-phosphorus-leaching
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:17:36.031694Z
- Finished UTC: 2026-12-19T00:18:36.508637Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated drying and rewetting of field-collected soil mesocosms changed the water potential reached before irrigation and the time taken to rewet. Leachate phosphorus differed by source forest. The three watering regimes produced no detectable overall difference in the two phosphorus fractions across the three sites.

## Scope And Provenance

Matric potential, measured rewetting time and phosphorus concentration in drainage from field-derived mesocosm soils.

Selection: The native source denotes mesocosm soil. Its previous three studies leave the physical effect of drying and rewetting and the associated leachate phosphorus concentrations unrepresented.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9ed60db62a51aafc7ea7e68950c22e53b31424dd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3e86b794ef | data/habitats/engineered/soil__cbcc9126.yaml | generated | mesocosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |

## Scientific And Domain Assessments

### Soil water potential and phosphorus leaching after drying and rewetting German beech forest soils

evidence: supported. Targets: habitatmech:GOLD.3e86b794ef.

Gerhard and colleagues collected naturally structured topsoil columns from beech forests at Bad Brückenau, Vessertal and Lüss. Each mesocosm retained 15–24 cm of mineral topsoil and a naturally regenerated beech sapling. The investigators replaced its original organic layer after collection. This independent experiment supplies a measured example of mesocosm soil. Each of three forests supplied five mesocosms for each of three regimes. The same columns underwent four drying and rewetting cycles between July and September 2018. The three regimes were moderate drying with slow rewetting, intense drying with slow rewetting, and intense drying with fast rewetting. Each received 250 mL over 48 or 4 hours. These were repeated measures on 45 mesocosms. At the start of rewetting, mean log10 suction, expressed as log10 of the magnitude of matric potential in hPa, was 3.03, 4.15 and 4.17 at Bad Brückenau, 2.75, 4.28 and 3.97 at Vessertal, and 2.12, 3.12 and 3.00 at Lüss. Each series gives moderate drying with slow rewetting, intense drying with slow rewetting and intense drying with fast rewetting, pooling four cycles. These are means of sensor readings on a logarithmic scale. After intense drying, mean time for soil in the center of the columns to reach about −10 kPa was 30.67 versus 4.47 hours at Bad Brückenau, 30.11 versus 4.68 hours at Vessertal, and 15.39 versus 2.29 hours at Lüss, for slow versus fast water application. After moderate drying and slow rewetting the means were 15.02, 8.67 and 6.28 hours, respectively. These sensor-derived durations pooled repeated cycles. The workbook reports hours. The modeling table expresses the corresponding predictor in minutes. Across four cycles, mean total P in leachate was 27.44, 22.93 and 28.60 µg/L at Bad Brückenau, 36.67, 27.92 and 32.05 µg/L at Vessertal, and 51.35, 63.18 and 44.61 µg/L at Lüss. Values follow the moderate-dry/slow-rewet, intense-dry/slow-rewet and intense-dry/fast-rewet regimes. The highest mean at Lüss occurred in the same regime that gave the lowest means at the other two sites. The workbook gives group means without site-specific treatment tests. Across the three forests, the authors detected no significant regime difference in molybdate-reactive or molybdate-unreactive P concentrations. They measured total P in unfiltered leachate and reactive P in filtered leachate, then calculated unreactive P by subtraction. Low leachate volumes required pooling some samples within site and regime. Total P had 154 observations and the two fractions had 137, drawn from 45 repeatedly sampled mesocosms. Figure 2B reports separate between-site contrasts pooled across regimes.

## Findings

### F1: Forest-soil mesocosm drying and measured phosphorus concentrations lack primary coverage

minor / open / confirmed; issue key: german-beech-mesocosm-soil-drying-and-phosphorus-leaching.

Repeated drying and rewetting of field-collected soil mesocosms changed the water potential reached before irrigation and the time taken to rewet. Leachate phosphorus differed by source forest. The three watering regimes produced no detectable overall difference in the two phosphorus fractions across the three sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add the German forest-soil mesocosm water-potential observations and the pooled phosphorus treatment test while retaining the three prior studies.

- Retain the three previous graphs and the two source nodes that share the native GOLD path.
- Bind the physical response, pooled concentrations and treatment test to their original measurements and sample units.
- Keep the workbook means separate from the pooled treatment test and the derived phosphorus fraction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__cbcc9126.yaml; Native mesocosm-soil label, GOLD path and earlier studies | supports | The owner is soil contained in an experimental mesocosm. Two GOLD node IDs share its path. |
| E2 | https://doi.org/10.3389/ffgc.2021.543037; Field sites, sampling and mesocosm conditioning, pp. 3–4 | supports | Gerhard and colleagues collected naturally structured topsoil columns from beech forests at Bad Brückenau, Vessertal and Lüss. Each mesocosm retained 15–24 cm of mineral topsoil and a naturally regenerated beech sapling. The investigators replaced its original organic layer after collection. This independent experiment supplies a measured example of mesocosm soil. |
| E3 | https://doi.org/10.3389/ffgc.2021.543037; Drying and Rewetting, p. 4, five replicate mesocosms per site and variant, four cycles | supports | Each of three forests supplied five mesocosms for each of three regimes. The same columns underwent four drying and rewetting cycles between July and September 2018. The three regimes were moderate drying with slow rewetting, intense drying with slow rewetting, and intense drying with fast rewetting. Each received 250 mL over 48 or 4 hours. These were repeated measures on 45 mesocosms. |
| E4 | https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1; Supplementary Table 1, SITES_allCycles C21:K21 and A22, starting matric potential on the log10(−hPa) scale | supports | At the start of rewetting, mean log10 suction, expressed as log10 of the magnitude of matric potential in hPa, was 3.03, 4.15 and 4.17 at Bad Brückenau, 2.75, 4.28 and 3.97 at Vessertal, and 2.12, 3.12 and 3.00 at Lüss. Each series gives moderate drying with slow rewetting, intense drying with slow rewetting and intense drying with fast rewetting, pooling four cycles. These are means of sensor readings on a logarithmic scale. |
| E5 | https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1; Supplementary Table 1, SITES_allCycles C24:K24 and A25, sensor-derived rewetting duration (hours), with Methods p. 4 and Table 2 providing the threshold and separate predictor units | supports | After intense drying, mean time for soil in the center of the columns to reach about −10 kPa was 30.67 versus 4.47 hours at Bad Brückenau, 30.11 versus 4.68 hours at Vessertal, and 15.39 versus 2.29 hours at Lüss, for slow versus fast water application. After moderate drying and slow rewetting the means were 15.02, 8.67 and 6.28 hours, respectively. These sensor-derived durations pooled repeated cycles. The workbook reports hours. The modeling table expresses the corresponding predictor in minutes. |
| E6 | https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1; Supplementary Table 1, SITES_allCycles C3:K3, mean total phosphorus (µg/L) by soil source and watering regime | supports | Across four cycles, mean total P in leachate was 27.44, 22.93 and 28.60 µg/L at Bad Brückenau, 36.67, 27.92 and 32.05 µg/L at Vessertal, and 51.35, 63.18 and 44.61 µg/L at Lüss. Values follow the moderate-dry/slow-rewet, intense-dry/slow-rewet and intense-dry/fast-rewet regimes. The highest mean at Lüss occurred in the same regime that gave the lowest means at the other two sites. The workbook gives group means without site-specific treatment tests. |
| E7 | https://doi.org/10.3389/ffgc.2021.543037; Sampling and Chemical Analysis pp. 4–5 and Figure 2A–B/Results p. 6, pooled treatment and site tests, total and reactive phosphorus and computed difference | supports | Across the three forests, the authors detected no significant regime difference in molybdate-reactive or molybdate-unreactive P concentrations. They measured total P in unfiltered leachate and reactive P in filtered leachate, then calculated unreactive P by subtraction. Low leachate volumes required pooling some samples within site and regime. Total P had 154 observations and the two fractions had 137, drawn from 45 repeatedly sampled mesocosms. Figure 2B reports separate between-site contrasts pooled across regimes. |

## Limits And Additional Notes

- Three field sites supplied natural soil columns. Four cycles were performed on each mesocosm. The design had five columns per site and treatment, and omitted the moderate-dry/fast-rewet combination.
- The treatment means combine repeated cycles. Small leachate volumes sometimes required pooling. The study reports neither an independent field replication of each site identity nor a per-site significance test for the workbook means.
- The character of unreactive P is an interpretation of an operationally defined difference. Soil-solution concentrations do not directly measure phosphorus export from a field catchment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T001836Z-german-beech-mesocosm-soil-drying-and-phosphorus-leaching
kind: record
repository: CultureBotAI/HabitatMech
title: Soil water potential and phosphorus leaching after drying and rewetting German
  beech forest soils
started_at: '2026-12-19T00:17:36.031694Z'
finished_at: '2026-12-19T00:18:36.508637Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the primary article with the named cells in the authors’
    original workbook and verified sample pooling, experimental units and test scope.
    A second reader independently checked the phosphorus fractions and pooled contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Repeated drying and rewetting of field-collected soil mesocosms changed the
  water potential reached before irrigation and the time taken to rewet. Leachate
  phosphorus differed by source forest. The three watering regimes produced no detectable
  overall difference in the two phosphorus fractions across the three sites.
source:
  git_revision: 9ed60db62a51aafc7ea7e68950c22e53b31424dd
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__cbcc9126.yaml
    sha256: 16683ca5559fe72f1fbe3b25d783ce2e7fe2a24476190bac245bf557e175cdfa
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: reviews/structured/20261217T041553Z-swiss-jura-grassland-mesocosm-soil-carbon/review.yaml
    sha256: f48db60f7562abcc762d785de7c1e8d5c3adf7936a94034b5cc95f35a58957d4
    role: context
targets:
- target_id: habitatmech:GOLD.3e86b794ef
  label: mesocosm soil
  path: data/habitats/engineered/soil__cbcc9126.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
scope:
  description: Matric potential, measured rewetting time and phosphorus concentration
    in drainage from field-derived mesocosm soils.
  selection: The native source denotes mesocosm soil. Its previous three studies leave
    the physical effect of drying and rewetting and the associated leachate phosphorus
    concentrations unrepresented.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3e86b794ef
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__cbcc9126.yaml
  locator: Native mesocosm-soil label, GOLD path and earlier studies
  summary: The owner is soil contained in an experimental mesocosm. Two GOLD node
    IDs share its path.
  snapshot_sha256: 16683ca5559fe72f1fbe3b25d783ce2e7fe2a24476190bac245bf557e175cdfa
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2021.543037
  locator: Field sites, sampling and mesocosm conditioning, pp. 3–4
  summary: Gerhard and colleagues collected naturally structured topsoil columns from
    beech forests at Bad Brückenau, Vessertal and Lüss. Each mesocosm retained 15–24
    cm of mineral topsoil and a naturally regenerated beech sapling. The investigators
    replaced its original organic layer after collection. This independent experiment
    supplies a measured example of mesocosm soil.
  snapshot_sha256: 49cc3790d523a6019b072a700b254a8b1c28f46dfe04d895acc723a55c133348
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2021.543037
  locator: Drying and Rewetting, p. 4, five replicate mesocosms per site and variant,
    four cycles
  summary: Each of three forests supplied five mesocosms for each of three regimes.
    The same columns underwent four drying and rewetting cycles between July and September
    2018. The three regimes were moderate drying with slow rewetting, intense drying
    with slow rewetting, and intense drying with fast rewetting. Each received 250
    mL over 48 or 4 hours. These were repeated measures on 45 mesocosms.
  snapshot_sha256: 49cc3790d523a6019b072a700b254a8b1c28f46dfe04d895acc723a55c133348
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1
  locator: Supplementary Table 1, SITES_allCycles C21:K21 and A22, starting matric
    potential on the log10(−hPa) scale
  summary: At the start of rewetting, mean log10 suction, expressed as log10 of the
    magnitude of matric potential in hPa, was 3.03, 4.15 and 4.17 at Bad Brückenau,
    2.75, 4.28 and 3.97 at Vessertal, and 2.12, 3.12 and 3.00 at Lüss. Each series
    gives moderate drying with slow rewetting, intense drying with slow rewetting
    and intense drying with fast rewetting, pooling four cycles. These are means of
    sensor readings on a logarithmic scale.
  snapshot_sha256: ab1a2ecfbd829cb852b3dd311257e6942f765371c2fb27c55b1a98a9f26ebd56
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1
  locator: Supplementary Table 1, SITES_allCycles C24:K24 and A25, sensor-derived
    rewetting duration (hours), with Methods p. 4 and Table 2 providing the threshold
    and separate predictor units
  summary: After intense drying, mean time for soil in the center of the columns to
    reach about −10 kPa was 30.67 versus 4.47 hours at Bad Brückenau, 30.11 versus
    4.68 hours at Vessertal, and 15.39 versus 2.29 hours at Lüss, for slow versus
    fast water application. After moderate drying and slow rewetting the means were
    15.02, 8.67 and 6.28 hours, respectively. These sensor-derived durations pooled
    repeated cycles. The workbook reports hours. The modeling table expresses the
    corresponding predictor in minutes.
  snapshot_sha256: ab1a2ecfbd829cb852b3dd311257e6942f765371c2fb27c55b1a98a9f26ebd56
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://frontiersin.figshare.com/articles/dataset/Data_Sheet_1_Phosphorus_Leaching_From_Naturally_Structured_Forest_Soils_Is_More_Affected_by_Soil_Properties_Than_by_Drying_and_Rewetting_xlsx/14584824/1
  locator: Supplementary Table 1, SITES_allCycles C3:K3, mean total phosphorus (µg/L)
    by soil source and watering regime
  summary: Across four cycles, mean total P in leachate was 27.44, 22.93 and 28.60
    µg/L at Bad Brückenau, 36.67, 27.92 and 32.05 µg/L at Vessertal, and 51.35, 63.18
    and 44.61 µg/L at Lüss. Values follow the moderate-dry/slow-rewet, intense-dry/slow-rewet
    and intense-dry/fast-rewet regimes. The highest mean at Lüss occurred in the same
    regime that gave the lowest means at the other two sites. The workbook gives group
    means without site-specific treatment tests.
  snapshot_sha256: ab1a2ecfbd829cb852b3dd311257e6942f765371c2fb27c55b1a98a9f26ebd56
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2021.543037
  locator: Sampling and Chemical Analysis pp. 4–5 and Figure 2A–B/Results p. 6, pooled
    treatment and site tests, total and reactive phosphorus and computed difference
  summary: Across the three forests, the authors detected no significant regime difference
    in molybdate-reactive or molybdate-unreactive P concentrations. They measured
    total P in unfiltered leachate and reactive P in filtered leachate, then calculated
    unreactive P by subtraction. Low leachate volumes required pooling some samples
    within site and regime. Total P had 154 observations and the two fractions had
    137, drawn from 45 repeatedly sampled mesocosms. Figure 2B reports separate between-site
    contrasts pooled across regimes.
  snapshot_sha256: 49cc3790d523a6019b072a700b254a8b1c28f46dfe04d895acc723a55c133348
  accessed_at: '2026-12-19T00:18:36.508637Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__cbcc9126.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/german-beech-mesocosm-soil-drying-and-phosphorus-leaching/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/german-beech-mesocosm-soil-drying-and-phosphorus-leaching/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/german-beech-mesocosm-soil-drying-and-phosphorus-leaching/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water potential and phosphorus leaching after drying and rewetting German
    beech forest soils
  outcome: supported
  summary: Gerhard and colleagues collected naturally structured topsoil columns from
    beech forests at Bad Brückenau, Vessertal and Lüss. Each mesocosm retained 15–24
    cm of mineral topsoil and a naturally regenerated beech sapling. The investigators
    replaced its original organic layer after collection. This independent experiment
    supplies a measured example of mesocosm soil. Each of three forests supplied five
    mesocosms for each of three regimes. The same columns underwent four drying and
    rewetting cycles between July and September 2018. The three regimes were moderate
    drying with slow rewetting, intense drying with slow rewetting, and intense drying
    with fast rewetting. Each received 250 mL over 48 or 4 hours. These were repeated
    measures on 45 mesocosms. At the start of rewetting, mean log10 suction, expressed
    as log10 of the magnitude of matric potential in hPa, was 3.03, 4.15 and 4.17
    at Bad Brückenau, 2.75, 4.28 and 3.97 at Vessertal, and 2.12, 3.12 and 3.00 at
    Lüss. Each series gives moderate drying with slow rewetting, intense drying with
    slow rewetting and intense drying with fast rewetting, pooling four cycles. These
    are means of sensor readings on a logarithmic scale. After intense drying, mean
    time for soil in the center of the columns to reach about −10 kPa was 30.67 versus
    4.47 hours at Bad Brückenau, 30.11 versus 4.68 hours at Vessertal, and 15.39 versus
    2.29 hours at Lüss, for slow versus fast water application. After moderate drying
    and slow rewetting the means were 15.02, 8.67 and 6.28 hours, respectively. These
    sensor-derived durations pooled repeated cycles. The workbook reports hours. The
    modeling table expresses the corresponding predictor in minutes. Across four cycles,
    mean total P in leachate was 27.44, 22.93 and 28.60 µg/L at Bad Brückenau, 36.67,
    27.92 and 32.05 µg/L at Vessertal, and 51.35, 63.18 and 44.61 µg/L at Lüss. Values
    follow the moderate-dry/slow-rewet, intense-dry/slow-rewet and intense-dry/fast-rewet
    regimes. The highest mean at Lüss occurred in the same regime that gave the lowest
    means at the other two sites. The workbook gives group means without site-specific
    treatment tests. Across the three forests, the authors detected no significant
    regime difference in molybdate-reactive or molybdate-unreactive P concentrations.
    They measured total P in unfiltered leachate and reactive P in filtered leachate,
    then calculated unreactive P by subtraction. Low leachate volumes required pooling
    some samples within site and regime. Total P had 154 observations and the two
    fractions had 137, drawn from 45 repeatedly sampled mesocosms. Figure 2B reports
    separate between-site contrasts pooled across regimes.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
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
  issue_key: german-beech-mesocosm-soil-drying-and-phosphorus-leaching
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Forest-soil mesocosm drying and measured phosphorus concentrations lack primary
    coverage
  description: Repeated drying and rewetting of field-collected soil mesocosms changed
    the water potential reached before irrigation and the time taken to rewet. Leachate
    phosphorus differed by source forest. The three watering regimes produced no detectable
    overall difference in the two phosphorus fractions across the three sites.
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
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the German forest-soil mesocosm water-potential observations and
    the pooled phosphorus treatment test while retaining the three prior studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the three previous graphs and the two source nodes that share the native
    GOLD path.
  - Bind the physical response, pooled concentrations and treatment test to their
    original measurements and sample units.
  - Keep the workbook means separate from the pooled treatment test and the derived
    phosphorus fraction.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
limitations:
- Three field sites supplied natural soil columns. Four cycles were performed on each
  mesocosm. The design had five columns per site and treatment, and omitted the moderate-dry/fast-rewet
  combination.
- The treatment means combine repeated cycles. Small leachate volumes sometimes required
  pooling. The study reports neither an independent field replication of each site
  identity nor a per-site significance test for the workbook means.
- The character of unreactive P is an interpretation of an operationally defined difference.
  Soil-solution concentrations do not directly measure phosphorus export from a field
  catchment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T041553Z-swiss-jura-grassland-mesocosm-soil-carbon
  relationship: follows_up
```
