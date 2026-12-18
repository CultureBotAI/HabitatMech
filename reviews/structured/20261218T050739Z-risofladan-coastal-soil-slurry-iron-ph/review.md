# Review iron concentration and pH in the Risöfladan coastal soil experiment

- Review: 20261218T050739Z-risofladan-coastal-soil-slurry-iron-ph
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:04:50.001848Z
- Finished UTC: 2026-12-18T05:07:39.892293Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Table 1 and Figure 2a give mean ± SD initial and day-eight acid-extractable iron of 27.1 ± 2.7 and 39.1 ± 3.6 mM with enrichment, 21.9 ± 1.9 and 26.6 ± 3.5 mM without addition, and 18.6 ± 4.4 and 23.9 ± 3.4 mM with thymol. The Results report day-eight ANOVA P = 0.02. The starting concentrations differ. The paper gives no pairwise P values or baseline-adjusted test. Day-eight supernatant Fe means in the same order were 0.4 ± 0.0, 0.5 ± 0.3 and 0.1 ± 0.1 mM. The enriched soil showed an earlier pH decline in Figure 2b. Around day one the plotted means were approximately 3.8 with enrichment and 4.45 without addition. Both conditions reached the same mean pH at day eight (3.0 ± 0.1 and 3.0 ± 0.2, respectively). No point-specific significance test is reported for the plotted pH means.

## Scope And Provenance

First of the three coastal acid sulfate soil studies, restricted to Wu et al. experiments 3–5.

Selection: The GOLD coastal acid sulfate soil path identifies the soil material. Wu et al. used partially oxidized soil from 130 cm in the Risöfladan coastal field. The study of chemical measurements leaves the historic resolved broader-synonym finding unchanged.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6910ab462847201bf3c414dcd01292a8c0b7f652.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |

## Scientific And Domain Assessments

### Iron extraction, baseline values and early versus terminal pH in the same soil slurry treatments

graph: concern. Targets: habitatmech:GOLD.6d518b2c16.

Wu et al. compared three aerated laboratory treatments of partially oxidized material from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland. Table 1 experiments 3–5 and Figure 2 use the same eight-day series. Each arm began at measured pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table 1 caption gives an initial setting of 3. Means and SDs are from replicate reactors, with n = 2–5 across treatments. The individual reactor counts per arm are unspecified. The acid-extracted slurry contained dissolved iron and previously precipitated iron that the analytical extraction redissolved. The method excludes iron remaining in unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a mineral-specific dissolution rate, an exported field mass or the amount of iron present in solution alone. The enriched soil showed an earlier pH decline in Figure 2b. Around day one the plotted means were approximately 3.8 with enrichment and 4.45 without addition. Both conditions reached the same mean pH at day eight (3.0 ± 0.1 and 3.0 ± 0.2, respectively). No point-specific significance test is reported for the plotted pH means.

## Findings

### F1: Day-eight acid-extractable iron concentration is represented as mineral release and both chemical outcomes are typed as biological processes

minor / open / confirmed; issue key: risofladan-coastal-soil-slurry-iron-ph.

The digested slurry includes secondary solids and the starting concentrations already differed. The separate supernatant values show another ordering. The timing of the pH decline differs even though the untreated and enriched slurries reach the same endpoint.

## Recommended Actions And Acceptance Checks

### ACT1

Represent acid-extractable slurry iron and pH as measured parameters, preserving their observed time-specific treatment comparisons.

- Retain three existing edges and both independent coastal field studies.
- Verify all three treatment-specific day-zero/day-eight iron and pH pairs and distinguish slurry from supernatant.
- Tie the P value to the day-eight iron ANOVA and identify the earlier pH contrast.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1111/1574-6941.12084; Soil sampling and metal analyses | supports | Wu et al. compared three aerated laboratory treatments of partially oxidized material from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland. Table 1 experiments 3–5 and Figure 2 use the same eight-day series. Each arm began at measured pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table 1 caption gives an initial setting of 3. Means and SDs are from replicate reactors, with n = 2–5 across treatments. The individual reactor counts per arm are unspecified. The acid-extracted slurry contained dissolved iron and previously precipitated iron that the analytical extraction redissolved. The method excludes iron remaining in unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a mineral-specific dissolution rate, an exported field mass or the amount of iron present in solution alone. |
| E2 | DOI:10.1111/1574-6941.12084; Table 1, experiments 3–5; Results | supports | Table 1 and Figure 2a give mean ± SD initial and day-eight acid-extractable iron of 27.1 ± 2.7 and 39.1 ± 3.6 mM with enrichment, 21.9 ± 1.9 and 26.6 ± 3.5 mM without addition, and 18.6 ± 4.4 and 23.9 ± 3.4 mM with thymol. The Results report day-eight ANOVA P = 0.02. The starting concentrations differ. The paper gives no pairwise P values or baseline-adjusted test. Day-eight supernatant Fe means in the same order were 0.4 ± 0.0, 0.5 ± 0.3 and 0.1 ± 0.1 mM. Table 1 reports pH 4.2 ± 0.1 at both day zero and day eight with thymol, while the unenriched comparison declined from 4.2 ± 0.1 to 3.0 ± 0.2. The corresponding acid-extractable Fe in thymol-treated slurry increased from 18.6 ± 4.4 to 23.9 ± 3.4 mM. The pH result does not establish the source of that iron change or complete suppression of chemical oxidation. |
| E3 | DOI:10.1111/1574-6941.12084; Figure 2a–b, partially oxidized soil, days 0–8 | supports | The enriched soil showed an earlier pH decline in Figure 2b. Around day one the plotted means were approximately 3.8 with enrichment and 4.45 without addition. Both conditions reached the same mean pH at day eight (3.0 ± 0.1 and 3.0 ± 0.2, respectively). No point-specific significance test is reported for the plotted pH means. |

## Limits And Additional Notes

- Wu et al. compared three aerated laboratory treatments of partially oxidized material from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland. Table 1 experiments 3–5 and Figure 2 use the same eight-day series. Each arm began at measured pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table 1 caption gives an initial setting of 3. Means and SDs are from replicate reactors, with n = 2–5 across treatments. The individual reactor counts per arm are unspecified.
- The acid-extracted slurry contained dissolved iron and previously precipitated iron that the analytical extraction redissolved. The method excludes iron remaining in unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a mineral-specific dissolution rate, an exported field mass or the amount of iron present in solution alone.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T050739Z-risofladan-coastal-soil-slurry-iron-ph
kind: record
repository: CultureBotAI/HabitatMech
title: Review iron concentration and pH in the Risöfladan coastal soil experiment
started_at: '2026-12-18T05:04:50.001848Z'
finished_at: '2026-12-18T05:07:39.892293Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Cross-checked the original measured values and spreads for three
    arms and two visits in Table 1. Inspected Figure 2a–b, the analytical definition
    and source material, and independently verified the table and figure interpretation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Table 1 and Figure 2a give mean ± SD initial and day-eight acid-extractable
  iron of 27.1 ± 2.7 and 39.1 ± 3.6 mM with enrichment, 21.9 ± 1.9 and 26.6 ± 3.5
  mM without addition, and 18.6 ± 4.4 and 23.9 ± 3.4 mM with thymol. The Results report
  day-eight ANOVA P = 0.02. The starting concentrations differ. The paper gives no
  pairwise P values or baseline-adjusted test. Day-eight supernatant Fe means in the
  same order were 0.4 ± 0.0, 0.5 ± 0.3 and 0.1 ± 0.1 mM. The enriched soil showed
  an earlier pH decline in Figure 2b. Around day one the plotted means were approximately
  3.8 with enrichment and 4.45 without addition. Both conditions reached the same
  mean pH at day eight (3.0 ± 0.1 and 3.0 ± 0.2, respectively). No point-specific
  significance test is reported for the plotted pH means.
source:
  git_revision: 6910ab462847201bf3c414dcd01292a8c0b7f652
  state: git_commit
  inputs:
  - path: curation/causal_graphs/acid_sulfate_soil.yaml
    sha256: c43912a555ade20078af0ee0039e4880ba4b4b2be2da6d5c89a4767bd62500eb
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: b206eb9ea16903bc0d188fed452fb9a8d86ab476b33828dcff9d05daef429eb4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T173302Z-east-trinity-coastal-soil-acidity/review.yaml
    sha256: 2c38eecb7c81cee19dde628ce0f08ec19143b2365b901aff72e66de97fd246e6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  label: coastal acid sulfate soil
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
scope:
  description: First of the three coastal acid sulfate soil studies, restricted to
    Wu et al. experiments 3–5.
  selection: The GOLD coastal acid sulfate soil path identifies the soil material.
    Wu et al. used partially oxidized soil from 130 cm in the Risöfladan coastal field.
    The study of chemical measurements leaves the historic resolved broader-synonym
    finding unchanged.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1111/1574-6941.12084
  locator: Soil sampling and metal analyses
  summary: Wu et al. compared three aerated laboratory treatments of partially oxidized
    material from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland.
    Table 1 experiments 3–5 and Figure 2 use the same eight-day series. Each arm began
    at measured pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table
    1 caption gives an initial setting of 3. Means and SDs are from replicate reactors,
    with n = 2–5 across treatments. The individual reactor counts per arm are unspecified.
    The acid-extracted slurry contained dissolved iron and previously precipitated
    iron that the analytical extraction redissolved. The method excludes iron remaining
    in unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a
    mineral-specific dissolution rate, an exported field mass or the amount of iron
    present in solution alone.
  snapshot_sha256: 92ce8050bdfa23cf9d76d037378446c74e998e56c91fe20bc33afd0329cb692e
  accessed_at: '2026-12-18T05:07:39.892293Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/1574-6941.12084
  locator: Table 1, experiments 3–5; Results
  summary: Table 1 and Figure 2a give mean ± SD initial and day-eight acid-extractable
    iron of 27.1 ± 2.7 and 39.1 ± 3.6 mM with enrichment, 21.9 ± 1.9 and 26.6 ± 3.5
    mM without addition, and 18.6 ± 4.4 and 23.9 ± 3.4 mM with thymol. The Results
    report day-eight ANOVA P = 0.02. The starting concentrations differ. The paper
    gives no pairwise P values or baseline-adjusted test. Day-eight supernatant Fe
    means in the same order were 0.4 ± 0.0, 0.5 ± 0.3 and 0.1 ± 0.1 mM. Table 1 reports
    pH 4.2 ± 0.1 at both day zero and day eight with thymol, while the unenriched
    comparison declined from 4.2 ± 0.1 to 3.0 ± 0.2. The corresponding acid-extractable
    Fe in thymol-treated slurry increased from 18.6 ± 4.4 to 23.9 ± 3.4 mM. The pH
    result does not establish the source of that iron change or complete suppression
    of chemical oxidation.
  snapshot_sha256: 92ce8050bdfa23cf9d76d037378446c74e998e56c91fe20bc33afd0329cb692e
  accessed_at: '2026-12-18T05:07:39.892293Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/1574-6941.12084
  locator: Figure 2a–b, partially oxidized soil, days 0–8
  summary: The enriched soil showed an earlier pH decline in Figure 2b. Around day
    one the plotted means were approximately 3.8 with enrichment and 4.45 without
    addition. Both conditions reached the same mean pH at day eight (3.0 ± 0.1 and
    3.0 ± 0.2, respectively). No point-specific significance test is reported for
    the plotted pH means.
  snapshot_sha256: 965f1373e19d37faa6751e681dcb85d5a1ddfe14223846b7f8dff5e198e4df28
  accessed_at: '2026-12-18T05:07:39.892293Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/acid_sulfate_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/risofladan-coastal-soil-slurry-iron-ph/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/risofladan-coastal-soil-slurry-iron-ph/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/risofladan-coastal-soil-slurry-iron-ph/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Iron extraction, baseline values and early versus terminal pH in the same
    soil slurry treatments
  outcome: concern
  summary: Wu et al. compared three aerated laboratory treatments of partially oxidized
    material from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland.
    Table 1 experiments 3–5 and Figure 2 use the same eight-day series. Each arm began
    at measured pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table
    1 caption gives an initial setting of 3. Means and SDs are from replicate reactors,
    with n = 2–5 across treatments. The individual reactor counts per arm are unspecified.
    The acid-extracted slurry contained dissolved iron and previously precipitated
    iron that the analytical extraction redissolved. The method excludes iron remaining
    in unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a
    mineral-specific dissolution rate, an exported field mass or the amount of iron
    present in solution alone. The enriched soil showed an earlier pH decline in Figure
    2b. Around day one the plotted means were approximately 3.8 with enrichment and
    4.45 without addition. Both conditions reached the same mean pH at day eight (3.0
    ± 0.1 and 3.0 ± 0.2, respectively). No point-specific significance test is reported
    for the plotted pH means.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: risofladan-coastal-soil-slurry-iron-ph
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Day-eight acid-extractable iron concentration is represented as mineral release
    and both chemical outcomes are typed as biological processes
  description: The digested slurry includes secondary solids and the starting concentrations
    already differed. The separate supernatant values show another ordering. The timing
    of the pH decline differs even though the untreated and enriched slurries reach
    the same endpoint.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent acid-extractable slurry iron and pH as measured parameters,
    preserving their observed time-specific treatment comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain three existing edges and both independent coastal field studies.
  - Verify all three treatment-specific day-zero/day-eight iron and pH pairs and distinguish
    slurry from supernatant.
  - Tie the P value to the day-eight iron ANOVA and identify the earlier pH contrast.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
limitations:
- Wu et al. compared three aerated laboratory treatments of partially oxidized material
  from 130 cm at the Risöfladan coastal acid sulfate soil field, Finland. Table 1
  experiments 3–5 and Figure 2 use the same eight-day series. Each arm began at measured
  pH 4.2 ± 0.1. Figure 2 and the Methods give 4.2, although the Table 1 caption gives
  an initial setting of 3. Means and SDs are from replicate reactors, with n = 2–5
  across treatments. The individual reactor counts per arm are unspecified.
- The acid-extracted slurry contained dissolved iron and previously precipitated iron
  that the analytical extraction redissolved. The method excludes iron remaining in
  unoxidized pyrite. Table 1 reports concentrations in mM. It does not give a mineral-specific
  dissolution rate, an exported field mass or the amount of iron present in solution
  alone.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T173302Z-east-trinity-coastal-soil-acidity
  relationship: Preserves the separate East Trinity field study while revising only
    the Risöfladan laboratory chemistry.
```
