# Nitrogen addition, methane oxidation and the methane-oxidizing community in Lake Kevätön shore soil

- Review: 20261219T200409Z-kevaton-lakeshore-soil-nitrogen-and-methane-oxidation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:02:46.670216Z
- Finished UTC: 2026-12-19T20:04:09.580133Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field nitrogen addition altered the relative abundance of selected markers of methane oxidizers in lakeshore soil. Across three treated and three water-control plots, the authors detected no treatment effect on whole-soil methane oxidation potential at any of the three sampled depths or on net field methane flux.

## Scope And Provenance

Methods and Figure A1. Six 1.44 m² plots were established at random in one vegetated shore zone, 7–10 m from Lake Kevätön. Three received a total of 10 g N/m² during the 2007 growing season and three received the same volume of water. In June, July and August the investigators sampled soil profiles from the same plots at 0–2, 2–10 and 10–20 cm. The plots were the treatment units.

Selection: The source path is Environmental &gt; Terrestrial &gt; Soil &gt; Lakeshore. Siljanen et al. sampled soil profiles in a sedge-dominated wetland 7–10 m from the shore of Lake Kevätön in Finland. The field plots occupied one band of the shoreline.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 53f6eae87f7c012b38a851cd1392537cf2254441.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen addition, methane oxidation and the methane-oxidizing community in Lake Kevätön shore soil

evidence: supported. Targets: habitatmech:GOLD.64aa5bc441.

Field nitrogen addition altered the relative abundance of selected markers of methane oxidizers in lakeshore soil. Across three treated and three water-control plots, the authors detected no treatment effect on whole-soil methane oxidation potential at any of the three sampled depths or on net field methane flux. Figure 1. The fixed effect of field nitrogen addition on methane oxidation potential gave F = 0.105, 0.821 and 2.035 at depths of 0–2, 2–10 and 10–20 cm, respectively (P = 0.762, 0.416 and 0.227). At the middle sampling the treated/control means were approximately 0.66/0.56, 0.97/0.96 and 0.46/0.24 µg CH₄ cm⁻³ h⁻¹ in depth order. The assays measured potential oxidation in soil from the six field plots.

## Findings

### F1: The lakeshore soil record lacks the field nitrogen experiment on methane oxidation

minor / open / confirmed; issue key: kevaton-lakeshore-soil-nitrogen-and-methane-oxidation.

Field nitrogen addition altered the relative abundance of selected markers of methane oxidizers in lakeshore soil. Across three treated and three water-control plots, the authors detected no treatment effect on whole-soil methane oxidation potential at any of the three sampled depths or on net field methane flux.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field nitrogen contrast for soil nitrate, relative community markers, methane oxidation potential and net methane flux.

- Preserve the four previous graphs and history.
- Match the surface nitrate and functional marker observations to the assigned field contrast.
- Verify three soil assay tests against Figure 1 and the separate chamber contrast against Figure 2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/lakeshore_soil.yaml; Native definition and GOLD soil path | supports | The source path is Environmental &gt; Terrestrial &gt; Soil &gt; Lakeshore. Siljanen et al. sampled soil profiles in a sedge-dominated wetland 7–10 m from the shore of Lake Kevätön in Finland. The field plots occupied one band of the shoreline. |
| E2 | doi:10.3389/fmicb.2012.00039; Methods, field plots, sampling and statistical analysis, pp. 1–3; Fig. A1 | supports | Methods and Figure A1. Six 1.44 m² plots were established at random in one vegetated shore zone, 7–10 m from Lake Kevätön. Three received a total of 10 g N/m² during the 2007 growing season and three received the same volume of water. In June, July and August the investigators sampled soil profiles from the same plots at 0–2, 2–10 and 10–20 cm. The plots were the treatment units. |
| E3 | doi:10.3389/fmicb.2012.00039; Figs. 1–2 and Results, p. 3 | supports | Figure 1. The fixed effect of field nitrogen addition on methane oxidation potential gave F = 0.105, 0.821 and 2.035 at depths of 0–2, 2–10 and 10–20 cm, respectively (P = 0.762, 0.416 and 0.227). At the middle sampling the treated/control means were approximately 0.66/0.56, 0.97/0.96 and 0.46/0.24 µg CH₄ cm⁻³ h⁻¹ in depth order. The assays measured potential oxidation in soil from the six field plots. Figure 2. Net field methane flux was measured with chambers on the same plots. Approximate treated/control means were 9.9/7.1 before, 4.9/3.0 during and 1.6/1.3 mg CH₄ m⁻² h⁻¹ after nitrogen addition. Both groups declined over the season. The repeated-measures model gave F = 2.3, P = 0.204 for the nitrogen effect. These chamber measurements include processes contributing to net flux. |
| E4 | doi:10.3389/fmicb.2012.00039; Fig. 3A, Results pp. 3–4, and Fig. A2 | supports | Results and Figure 3A. When half the nitrogen had been applied, selected type II methane-oxidizer DNA markers had lower relative signals in 0–2 and 2–10 cm soil in the treated plots, and selected type I transcript markers had higher relative signals in 2–10 cm soil. The figure identifies individual marker contrasts at P &lt; 0.05. These relative measurements do not quantify absolute cells or supply a single whole-community treatment test. Results and Figure A2. During nitrogen addition, mean nitrate-N in the top 0–2 cm was about 6,000 ng/cm³ in the treated plots and 300 ng/cm³ in the controls. The reported treatment effect on topsoil nitrate was F = 12.792, P &lt; 0.005. The surface ammonium-N comparison gave P = 0.059. The appendix shows means and standard deviations for three plots per group. |
| E5 | reviews/structured/20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential/review.yaml; Previous Green Lake shoreline sulfur study | supports | The Green Lake study measured stored sulfur and potential acidity; it used other soil and an independent experiment. |

## Limits And Additional Notes

- The study used three plots per arm at one lake in one growing season. Depths and dates are repeated or nested observations. The authors compared field nitrogen addition with the same volume of water. The water table changed naturally during the study.
- Oxidation potential is a soil assay per unit volume and time. Chamber measurements are net exchange per area and time. The absence of a detected effect in these plots does not establish equivalence across all lakeshores.
- The Results describe a seasonal increase in surface oxidation in both groups. Figure 1 shows an increase in the treated surface means and a slight decline in the controls. The graph retains the reported treatment tests and the directly plotted middle-date means.
- The marker results describe only responsive hybridization signals. The constrained correspondence analysis used selected responsive markers. No absolute cell count, whole-community effect size or mechanistic link to the chamber response was measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T200409Z-kevaton-lakeshore-soil-nitrogen-and-methane-oxidation
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition, methane oxidation and the methane-oxidizing community in
  Lake Kevätön shore soil
started_at: '2026-12-19T20:02:46.670216Z'
finished_at: '2026-12-19T20:04:09.580133Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the complete open publisher original and the registered
    field material. A separate reader checked the three depth-specific tests, the
    chamber result, and the plot and marker denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Field nitrogen addition altered the relative abundance of selected markers
  of methane oxidizers in lakeshore soil. Across three treated and three water-control
  plots, the authors detected no treatment effect on whole-soil methane oxidation
  potential at any of the three sampled depths or on net field methane flux.
source:
  git_revision: 53f6eae87f7c012b38a851cd1392537cf2254441
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: e07906b41448aab9f887887c5ca35703885e028c83935116ca66ce3835d38298
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential/review.yaml
    sha256: 2b1d430f2394702f209104861d0e97235bdcb56c2628a500a4ebbe448f8323fa
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  label: lakeshore soil
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
scope:
  description: Methods and Figure A1. Six 1.44 m² plots were established at random
    in one vegetated shore zone, 7–10 m from Lake Kevätön. Three received a total
    of 10 g N/m² during the 2007 growing season and three received the same volume
    of water. In June, July and August the investigators sampled soil profiles from
    the same plots at 0–2, 2–10 and 10–20 cm. The plots were the treatment units.
  selection: The source path is Environmental > Terrestrial > Soil > Lakeshore. Siljanen
    et al. sampled soil profiles in a sedge-dominated wetland 7–10 m from the shore
    of Lake Kevätön in Finland. The field plots occupied one band of the shoreline.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/lakeshore_soil.yaml
  locator: Native definition and GOLD soil path
  summary: The source path is Environmental > Terrestrial > Soil > Lakeshore. Siljanen
    et al. sampled soil profiles in a sedge-dominated wetland 7–10 m from the shore
    of Lake Kevätön in Finland. The field plots occupied one band of the shoreline.
  snapshot_sha256: e07906b41448aab9f887887c5ca35703885e028c83935116ca66ce3835d38298
  accessed_at: '2026-12-19T20:04:09.580133Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.3389/fmicb.2012.00039
  locator: Methods, field plots, sampling and statistical analysis, pp. 1–3; Fig.
    A1
  summary: Methods and Figure A1. Six 1.44 m² plots were established at random in
    one vegetated shore zone, 7–10 m from Lake Kevätön. Three received a total of
    10 g N/m² during the 2007 growing season and three received the same volume of
    water. In June, July and August the investigators sampled soil profiles from the
    same plots at 0–2, 2–10 and 10–20 cm. The plots were the treatment units.
  snapshot_sha256: bb5fde29eaeba50820935de2d851417bce70c8c6aa7b8b79b29559cdb4fb6250
  accessed_at: '2026-12-19T20:04:09.580133Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.3389/fmicb.2012.00039
  locator: Figs. 1–2 and Results, p. 3
  summary: Figure 1. The fixed effect of field nitrogen addition on methane oxidation
    potential gave F = 0.105, 0.821 and 2.035 at depths of 0–2, 2–10 and 10–20 cm,
    respectively (P = 0.762, 0.416 and 0.227). At the middle sampling the treated/control
    means were approximately 0.66/0.56, 0.97/0.96 and 0.46/0.24 µg CH₄ cm⁻³ h⁻¹ in
    depth order. The assays measured potential oxidation in soil from the six field
    plots. Figure 2. Net field methane flux was measured with chambers on the same
    plots. Approximate treated/control means were 9.9/7.1 before, 4.9/3.0 during and
    1.6/1.3 mg CH₄ m⁻² h⁻¹ after nitrogen addition. Both groups declined over the
    season. The repeated-measures model gave F = 2.3, P = 0.204 for the nitrogen effect.
    These chamber measurements include processes contributing to net flux.
  snapshot_sha256: bb5fde29eaeba50820935de2d851417bce70c8c6aa7b8b79b29559cdb4fb6250
  accessed_at: '2026-12-19T20:04:09.580133Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.3389/fmicb.2012.00039
  locator: Fig. 3A, Results pp. 3–4, and Fig. A2
  summary: Results and Figure 3A. When half the nitrogen had been applied, selected
    type II methane-oxidizer DNA markers had lower relative signals in 0–2 and 2–10
    cm soil in the treated plots, and selected type I transcript markers had higher
    relative signals in 2–10 cm soil. The figure identifies individual marker contrasts
    at P < 0.05. These relative measurements do not quantify absolute cells or supply
    a single whole-community treatment test. Results and Figure A2. During nitrogen
    addition, mean nitrate-N in the top 0–2 cm was about 6,000 ng/cm³ in the treated
    plots and 300 ng/cm³ in the controls. The reported treatment effect on topsoil
    nitrate was F = 12.792, P < 0.005. The surface ammonium-N comparison gave P =
    0.059. The appendix shows means and standard deviations for three plots per group.
  snapshot_sha256: bb5fde29eaeba50820935de2d851417bce70c8c6aa7b8b79b29559cdb4fb6250
  accessed_at: '2026-12-19T20:04:09.580133Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential/review.yaml
  locator: Previous Green Lake shoreline sulfur study
  summary: The Green Lake study measured stored sulfur and potential acidity; it used
    other soil and an independent experiment.
  snapshot_sha256: 2b1d430f2394702f209104861d0e97235bdcb56c2628a500a4ebbe448f8323fa
  accessed_at: '2026-12-19T20:04:09.580133Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lakeshore_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kevaton-lakeshore-soil-nitrogen-and-methane-oxidation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kevaton-lakeshore-soil-nitrogen-and-methane-oxidation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kevaton-lakeshore-soil-nitrogen-and-methane-oxidation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen addition, methane oxidation and the methane-oxidizing community
    in Lake Kevätön shore soil
  outcome: supported
  summary: Field nitrogen addition altered the relative abundance of selected markers
    of methane oxidizers in lakeshore soil. Across three treated and three water-control
    plots, the authors detected no treatment effect on whole-soil methane oxidation
    potential at any of the three sampled depths or on net field methane flux. Figure
    1. The fixed effect of field nitrogen addition on methane oxidation potential
    gave F = 0.105, 0.821 and 2.035 at depths of 0–2, 2–10 and 10–20 cm, respectively
    (P = 0.762, 0.416 and 0.227). At the middle sampling the treated/control means
    were approximately 0.66/0.56, 0.97/0.96 and 0.46/0.24 µg CH₄ cm⁻³ h⁻¹ in depth
    order. The assays measured potential oxidation in soil from the six field plots.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kevaton-lakeshore-soil-nitrogen-and-methane-oxidation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lakeshore soil record lacks the field nitrogen experiment on methane
    oxidation
  description: Field nitrogen addition altered the relative abundance of selected
    markers of methane oxidizers in lakeshore soil. Across three treated and three
    water-control plots, the authors detected no treatment effect on whole-soil methane
    oxidation potential at any of the three sampled depths or on net field methane
    flux.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field nitrogen contrast for soil nitrate, relative community
    markers, methane oxidation potential and net methane flux.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four previous graphs and history.
  - Match the surface nitrate and functional marker observations to the assigned field
    contrast.
  - Verify three soil assay tests against Figure 1 and the separate chamber contrast
    against Figure 2.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
limitations:
- The study used three plots per arm at one lake in one growing season. Depths and
  dates are repeated or nested observations. The authors compared field nitrogen addition
  with the same volume of water. The water table changed naturally during the study.
- Oxidation potential is a soil assay per unit volume and time. Chamber measurements
  are net exchange per area and time. The absence of a detected effect in these plots
  does not establish equivalence across all lakeshores.
- The Results describe a seasonal increase in surface oxidation in both groups. Figure
  1 shows an increase in the treated surface means and a slight decline in the controls.
  The graph retains the reported treatment tests and the directly plotted middle-date
  means.
- The marker results describe only responsive hybridization signals. The constrained
  correspondence analysis used selected responsive markers. No absolute cell count,
  whole-community effect size or mechanistic link to the chamber response was measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential
  relationship: follows_up
```
