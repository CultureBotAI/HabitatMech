# Review the natural spring thaw series in Changbai temperate forest organic soil

- Review: 20261217T125658Z-changbai-forest-organic-horizon-spring-thaw
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:55:00.858678Z
- Finished UTC: 2026-12-17T12:56:58.896929Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Changbai O horizon, estimated microbial biomass phosphorus and potential β-glucosidase activity were highest on the first observed thaw date. The three sampling stages had no significant within-horizon difference in estimated microbial biomass nitrogen.

## Scope And Provenance

Review the measured spring stages and soil microbial biomass nutrient and enzyme activity comparisons in the organic horizon.

Selection: GOLD node 6006 identifies the O horizon in temperate forest soil. Its frozen classification carries no direct sample count. Sang and colleagues explicitly classified the upper 0–5 cm of soil as the O horizon in a mixed Korean pine and broadleaf forest in Changbai Mountain National Nature Reserve, northeastern China. They sampled it separately from the A horizon after removing surface litter and snow.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 955d0f6a9f4e52fdbbeb127ec69d9f02b1a642b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7c2bcf233e | data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml | generated | temperate forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |

## Scientific And Domain Assessments

### Spring thaw stages and measured microbial biomass nutrients and enzyme activity in Changbai forest organic soil

evidence: supported. Targets: habitatmech:GOLD.7c2bcf233e.

Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon soil on eight dates from March 12 to April 12, 2018. Six cores were combined by horizon within each plot at each collection. The unit for Table 2 is a composite from a field plot. The five plots were resampled in one forest over one spring. All plots experienced the same seasonal progression. Soil thermometers at 5 cm recorded six crossings from below to above 0 °C in the organic horizon. Figure 1 dates the frozen baseline, first observed thaw and last observed thaw to March 12, March 25 and April 12. Three intervening snowfall events and simultaneous changes in moisture and other soil conditions limit attribution to thaw frequency. The frozen baseline was an earlier visit; there was no simultaneous permanently frozen control. At the frozen baseline, first thaw and last observed thaw, estimated microbial biomass phosphorus was 86.6 ± 12.6, 127.5 ± 6.3 and 57.2 ± 5.5 mg P/kg soil, respectively. Different lowercase groups (b, a, c) identify each pair as significantly different at P &lt; 0.05. Table 2 gives means ± SE across five plot composites. The authors estimated this standing pool by fumigation-extraction of fresh soil. Potential β-glucosidase activity in the same three stages was 42.7 ± 9.9, 63.5 ± 4.6 and 30.8 ± 2.2 nmol product per g soil per hour (mean ± SE). The initial thaw differed from both other dates (b, a, b). Activity was measured fluorometrically on collected soil. It measures substrate hydrolysis under assay conditions and does not establish the rate of cellulose loss in the field or identify the source of the enzymes. Estimated microbial biomass nitrogen was 462.7 ± 60.7, 667.4 ± 85.1 and 467.9 ± 78.0 mg N/kg soil in the O horizon (mean ± SE). Table 2 assigns no within-horizon significance letters to these means. The separate freeze–thaw main effect across both horizons does not test this specific three-stage comparison.

## Findings

### F1: Temperate forest O-horizon record lacks the Changbai spring thaw measurements

minor / open / confirmed; issue key: changbai-forest-organic-horizon-spring-thaw.

In the Changbai O horizon, estimated microbial biomass phosphorus and potential β-glucosidase activity were highest on the first observed thaw date. The three sampling stages had no significant within-horizon difference in estimated microbial biomass nitrogen.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed Changbai spring stages and measured soil biomass phosphorus, β-glucosidase activity and biomass nitrogen.

- Retain the earlier Harvard Forest and Woods Lake studies.
- Use the specified O horizon and the five plot composites at each visit.
- Distinguish the microbial nitrogen comparison from the pooled test across both horizons.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.7c2bcf233e; Native organic-horizon definition, GOLD source and existing studies. | supports | GOLD node 6006 identifies the O horizon in temperate forest soil. Its frozen classification carries no direct sample count. Sang and colleagues explicitly classified the upper 0–5 cm of soil as the O horizon in a mixed Korean pine and broadleaf forest in Changbai Mountain National Nature Reserve, northeastern China. They sampled it separately from the A horizon after removing surface litter and snow. |
| E2 | https://doi.org/10.1186/s13717-021-00337-x; Methods on site and sample collection, Figure 1 and its caption. | supports | Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon soil on eight dates from March 12 to April 12, 2018. Six cores were combined by horizon within each plot at each collection. The unit for Table 2 is a composite from a field plot. The five plots were resampled in one forest over one spring. All plots experienced the same seasonal progression. Soil thermometers at 5 cm recorded six crossings from below to above 0 °C in the organic horizon. Figure 1 dates the frozen baseline, first observed thaw and last observed thaw to March 12, March 25 and April 12. Three intervening snowfall events and simultaneous changes in moisture and other soil conditions limit attribution to thaw frequency. The frozen baseline was an earlier visit; there was no simultaneous permanently frozen control. |
| E3 | https://doi.org/10.1186/s13717-021-00337-x; Methods on biomass and enzyme assays and Table 2, O-horizon panel. | supports | At the frozen baseline, first thaw and last observed thaw, estimated microbial biomass phosphorus was 86.6 ± 12.6, 127.5 ± 6.3 and 57.2 ± 5.5 mg P/kg soil, respectively. Different lowercase groups (b, a, c) identify each pair as significantly different at P &lt; 0.05. Table 2 gives means ± SE across five plot composites. The authors estimated this standing pool by fumigation-extraction of fresh soil. Potential β-glucosidase activity in the same three stages was 42.7 ± 9.9, 63.5 ± 4.6 and 30.8 ± 2.2 nmol product per g soil per hour (mean ± SE). The initial thaw differed from both other dates (b, a, b). Activity was measured fluorometrically on collected soil. It measures substrate hydrolysis under assay conditions and does not establish the rate of cellulose loss in the field or identify the source of the enzymes. Estimated microbial biomass nitrogen was 462.7 ± 60.7, 667.4 ± 85.1 and 467.9 ± 78.0 mg N/kg soil in the O horizon (mean ± SE). Table 2 assigns no within-horizon significance letters to these means. The separate freeze–thaw main effect across both horizons does not test this specific three-stage comparison. |
| E4 | 20261216T131858Z-woods-lake-temperate-forest-organic-horizon; Previous organic-horizon field study and currently preserved graph. | supports | The earlier reviews examined source identity and a warming experiment at Harvard Forest, then watershed liming at Woods Lake. Their two graphs and preceding reviews remain independently applicable. Changbai adds a natural spring time series on the measured microbial nutrient pools and whole-soil enzyme activity. |

## Limits And Additional Notes

- Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon soil on eight dates from March 12 to April 12, 2018. Six cores were combined by horizon within each plot at each collection. The unit for Table 2 is a composite from a field plot. The five plots were resampled in one forest over one spring. All plots experienced the same seasonal progression.
- Soil thermometers at 5 cm recorded six crossings from below to above 0 °C in the organic horizon. Figure 1 dates the frozen baseline, first observed thaw and last observed thaw to March 12, March 25 and April 12. Three intervening snowfall events and simultaneous changes in moisture and other soil conditions limit attribution to thaw frequency. The frozen baseline was an earlier visit; there was no simultaneous permanently frozen control.
- Potential β-glucosidase activity in the same three stages was 42.7 ± 9.9, 63.5 ± 4.6 and 30.8 ± 2.2 nmol product per g soil per hour (mean ± SE). The initial thaw differed from both other dates (b, a, b). Activity was measured fluorometrically on collected soil. It measures substrate hydrolysis under assay conditions and does not establish the rate of cellulose loss in the field or identify the source of the enzymes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T125658Z-changbai-forest-organic-horizon-spring-thaw
kind: record
repository: CultureBotAI/HabitatMech
title: Review the natural spring thaw series in Changbai temperate forest organic
  soil
started_at: '2026-12-17T12:55:00.858678Z'
finished_at: '2026-12-17T12:56:58.896929Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the publisher original, matched its sampling dates to
    Figure 1, and checked all three O-horizon columns, units, uncertainty and grouping
    in Table 2. An independent reader checked the O-horizon dates, measures, sample
    grouping and separate cross-horizon test.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Changbai O horizon, estimated microbial biomass phosphorus and potential
  β-glucosidase activity were highest on the first observed thaw date. The three sampling
  stages had no significant within-horizon difference in estimated microbial biomass
  nitrogen.
source:
  git_revision: 955d0f6a9f4e52fdbbeb127ec69d9f02b1a642b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    sha256: b99b4f3fe013e155380d8e6392d2ce9c2e57d8f721755d3577d522da0ed744c1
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
  - path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
    sha256: 7c85befea4e45affc52a6d804c60f3850e2f8e3e340dc5913dc41a76c6d839e2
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
  - path: reviews/structured/20261211T033027Z-temperate-o-horizon-applied-warming/review.yaml
    sha256: 7b05016b2f2cdeceeefe36887ff830b77965f02fc75ee0c5143e10d5b3992713
    role: context
  - path: reviews/structured/20261216T131858Z-woods-lake-temperate-forest-organic-horizon/review.yaml
    sha256: 639817da6c55db1ec0e1ec8f4113f696e5ddf0b4dc516ba77263e195932fb608
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.7c2bcf233e
  label: temperate forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
scope:
  description: Review the measured spring stages and soil microbial biomass nutrient
    and enzyme activity comparisons in the organic horizon.
  selection: GOLD node 6006 identifies the O horizon in temperate forest soil. Its
    frozen classification carries no direct sample count. Sang and colleagues explicitly
    classified the upper 0–5 cm of soil as the O horizon in a mixed Korean pine and
    broadleaf forest in Changbai Mountain National Nature Reserve, northeastern China.
    They sampled it separately from the A horizon after removing surface litter and
    snow.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7c2bcf233e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.7c2bcf233e
  locator: Native organic-horizon definition, GOLD source and existing studies.
  summary: GOLD node 6006 identifies the O horizon in temperate forest soil. Its frozen
    classification carries no direct sample count. Sang and colleagues explicitly
    classified the upper 0–5 cm of soil as the O horizon in a mixed Korean pine and
    broadleaf forest in Changbai Mountain National Nature Reserve, northeastern China.
    They sampled it separately from the A horizon after removing surface litter and
    snow.
  snapshot_sha256: 7c85befea4e45affc52a6d804c60f3850e2f8e3e340dc5913dc41a76c6d839e2
  accessed_at: '2026-12-17T12:56:58.896929Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1186/s13717-021-00337-x
  locator: Methods on site and sample collection, Figure 1 and its caption.
  summary: Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon
    soil on eight dates from March 12 to April 12, 2018. Six cores were combined by
    horizon within each plot at each collection. The unit for Table 2 is a composite
    from a field plot. The five plots were resampled in one forest over one spring.
    All plots experienced the same seasonal progression. Soil thermometers at 5 cm
    recorded six crossings from below to above 0 °C in the organic horizon. Figure
    1 dates the frozen baseline, first observed thaw and last observed thaw to March
    12, March 25 and April 12. Three intervening snowfall events and simultaneous
    changes in moisture and other soil conditions limit attribution to thaw frequency.
    The frozen baseline was an earlier visit; there was no simultaneous permanently
    frozen control.
  snapshot_sha256: 751f392c87229277ffa8e311863792b54adde894882bb367f572218356a8ca08
  accessed_at: '2026-12-17T12:56:58.896929Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1186/s13717-021-00337-x
  locator: Methods on biomass and enzyme assays and Table 2, O-horizon panel.
  summary: At the frozen baseline, first thaw and last observed thaw, estimated microbial
    biomass phosphorus was 86.6 ± 12.6, 127.5 ± 6.3 and 57.2 ± 5.5 mg P/kg soil, respectively.
    Different lowercase groups (b, a, c) identify each pair as significantly different
    at P < 0.05. Table 2 gives means ± SE across five plot composites. The authors
    estimated this standing pool by fumigation-extraction of fresh soil. Potential
    β-glucosidase activity in the same three stages was 42.7 ± 9.9, 63.5 ± 4.6 and
    30.8 ± 2.2 nmol product per g soil per hour (mean ± SE). The initial thaw differed
    from both other dates (b, a, b). Activity was measured fluorometrically on collected
    soil. It measures substrate hydrolysis under assay conditions and does not establish
    the rate of cellulose loss in the field or identify the source of the enzymes.
    Estimated microbial biomass nitrogen was 462.7 ± 60.7, 667.4 ± 85.1 and 467.9
    ± 78.0 mg N/kg soil in the O horizon (mean ± SE). Table 2 assigns no within-horizon
    significance letters to these means. The separate freeze–thaw main effect across
    both horizons does not test this specific three-stage comparison.
  snapshot_sha256: c5853c7f87f999d893e24b123d3d0bb9e219ff371636041fb6a89183c67c61fd
  accessed_at: '2026-12-17T12:56:58.896929Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T131858Z-woods-lake-temperate-forest-organic-horizon
  locator: Previous organic-horizon field study and currently preserved graph.
  summary: The earlier reviews examined source identity and a warming experiment at
    Harvard Forest, then watershed liming at Woods Lake. Their two graphs and preceding
    reviews remain independently applicable. Changbai adds a natural spring time series
    on the measured microbial nutrient pools and whole-soil enzyme activity.
  snapshot_sha256: 639817da6c55db1ec0e1ec8f4113f696e5ddf0b4dc516ba77263e195932fb608
  accessed_at: '2026-12-17T12:56:58.896929Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/changbai-forest-organic-horizon-spring-thaw/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/changbai-forest-organic-horizon-spring-thaw/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/changbai-forest-organic-horizon-spring-thaw/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Spring thaw stages and measured microbial biomass nutrients and enzyme activity
    in Changbai forest organic soil
  outcome: supported
  summary: Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon
    soil on eight dates from March 12 to April 12, 2018. Six cores were combined by
    horizon within each plot at each collection. The unit for Table 2 is a composite
    from a field plot. The five plots were resampled in one forest over one spring.
    All plots experienced the same seasonal progression. Soil thermometers at 5 cm
    recorded six crossings from below to above 0 °C in the organic horizon. Figure
    1 dates the frozen baseline, first observed thaw and last observed thaw to March
    12, March 25 and April 12. Three intervening snowfall events and simultaneous
    changes in moisture and other soil conditions limit attribution to thaw frequency.
    The frozen baseline was an earlier visit; there was no simultaneous permanently
    frozen control. At the frozen baseline, first thaw and last observed thaw, estimated
    microbial biomass phosphorus was 86.6 ± 12.6, 127.5 ± 6.3 and 57.2 ± 5.5 mg P/kg
    soil, respectively. Different lowercase groups (b, a, c) identify each pair as
    significantly different at P < 0.05. Table 2 gives means ± SE across five plot
    composites. The authors estimated this standing pool by fumigation-extraction
    of fresh soil. Potential β-glucosidase activity in the same three stages was 42.7
    ± 9.9, 63.5 ± 4.6 and 30.8 ± 2.2 nmol product per g soil per hour (mean ± SE).
    The initial thaw differed from both other dates (b, a, b). Activity was measured
    fluorometrically on collected soil. It measures substrate hydrolysis under assay
    conditions and does not establish the rate of cellulose loss in the field or identify
    the source of the enzymes. Estimated microbial biomass nitrogen was 462.7 ± 60.7,
    667.4 ± 85.1 and 467.9 ± 78.0 mg N/kg soil in the O horizon (mean ± SE). Table
    2 assigns no within-horizon significance letters to these means. The separate
    freeze–thaw main effect across both horizons does not test this specific three-stage
    comparison.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: changbai-forest-organic-horizon-spring-thaw
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Temperate forest O-horizon record lacks the Changbai spring thaw measurements
  description: In the Changbai O horizon, estimated microbial biomass phosphorus and
    potential β-glucosidase activity were highest on the first observed thaw date.
    The three sampling stages had no significant within-horizon difference in estimated
    microbial biomass nitrogen.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed Changbai spring stages and measured soil biomass phosphorus,
    β-glucosidase activity and biomass nitrogen.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the earlier Harvard Forest and Woods Lake studies.
  - Use the specified O horizon and the five plot composites at each visit.
  - Distinguish the microbial nitrogen comparison from the pooled test across both
    horizons.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
limitations:
- Five plots, each 3 × 3 m and spaced more than 5 m apart, provided organic-horizon
  soil on eight dates from March 12 to April 12, 2018. Six cores were combined by
  horizon within each plot at each collection. The unit for Table 2 is a composite
  from a field plot. The five plots were resampled in one forest over one spring.
  All plots experienced the same seasonal progression.
- Soil thermometers at 5 cm recorded six crossings from below to above 0 °C in the
  organic horizon. Figure 1 dates the frozen baseline, first observed thaw and last
  observed thaw to March 12, March 25 and April 12. Three intervening snowfall events
  and simultaneous changes in moisture and other soil conditions limit attribution
  to thaw frequency. The frozen baseline was an earlier visit; there was no simultaneous
  permanently frozen control.
- Potential β-glucosidase activity in the same three stages was 42.7 ± 9.9, 63.5 ±
  4.6 and 30.8 ± 2.2 nmol product per g soil per hour (mean ± SE). The initial thaw
  differed from both other dates (b, a, b). Activity was measured fluorometrically
  on collected soil. It measures substrate hydrolysis under assay conditions and does
  not establish the rate of cellulose loss in the field or identify the source of
  the enzymes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T131858Z-woods-lake-temperate-forest-organic-horizon
  relationship: The earlier reviews examined source identity and a warming experiment
    at Harvard Forest, then watershed liming at Woods Lake. Their two graphs and preceding
    reviews remain independently applicable. Changbai adds a natural spring time series
    on the measured microbial nutrient pools and whole-soil enzyme activity.
```
