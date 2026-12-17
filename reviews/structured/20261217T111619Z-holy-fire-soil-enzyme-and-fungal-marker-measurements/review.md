# Classify chaparral soil catalytic activity and fungal marker quantification

- Review: 20261217T111619Z-holy-fire-soil-enzyme-and-fungal-marker-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:13:13.070319Z
- Finished UTC: 2026-12-17T11:16:19.150230Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The extracellular enzyme assay measured potential hydrolytic activity. The fungal abundance comparison quantified marker DNA per gram of soil by qPCR. The graph now identifies the molecular activity and the marker assay. The two comparisons retain the original field and time-point qualifications.

## Scope And Provenance

Natural wildfire and a four-year field comparison in southern California chaparral soil, with potential enzyme activity assayed on field samples.

Selection: The frozen GOLD path identifies soil under chaparral vegetation. Two upstream ecosystem nodes share the path, with no positive organism count in this record. The California field plots independently document the habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f154f7b6aaa157160c8828e48a226320cd2efacc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |

## Scientific And Domain Assessments

### Classify chaparral soil catalytic activity and fungal marker quantification

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

The extracellular enzyme assay measured potential hydrolytic activity. The fungal abundance comparison quantified marker DNA per gram of soil by qPCR. The graph now identifies the molecular activity and the marker assay. The two comparisons retain the original field and time-point qualifications.

## Findings

### F1: Classify chaparral soil catalytic activity and fungal marker quantification

minor / open / confirmed; issue key: holy-fire-soil-enzyme-and-fungal-marker-measurements.

The extracellular enzyme assay measured potential hydrolytic activity. The fungal abundance comparison quantified marker DNA per gram of soil by qPCR. The graph now identifies the molecular activity and the marker assay. The two comparisons retain the original field and time-point qualifications.

## Recommended Actions And Acceptance Checks

### ACT1

Classify chaparral soil catalytic activity and fungal marker quantification.

- Check the endpoint classifications against the original study and the native schema.
- Compare every citation and numerical observation with the prior native graph.
- Preserve the existing graph IDs, all adjacent graphs and every previous curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chaparral.yaml; Most recent study, measured endpoints | supports | The extracellular enzyme assay measured potential hydrolytic activity. The fungal abundance comparison quantified marker DNA per gram of soil by qPCR. The graph now identifies the molecular activity and the marker assay. The two comparisons retain the original field and time-point qualifications. |
| E2 | https://doi.org/10.1111/gcb.70404; Methods §§2.1–2.2; site, soil layer, plots and subplot selection | supports | Pulido Barriga and colleagues sampled the 0–10 cm soil beneath manzanita-dominated chaparral in Cleveland National Forest, California. They removed surface ash or leaf litter before taking the soil samples. The 2018 Holy Fire burned six of the nine study plots. Three nearby unburned plots provided a contemporary comparison. The team sampled 17 days and approximately one, three and four years after the fire. North and south subplots contributed 12 burned and six unburned observations at each census. |
| E3 | https://doi.org/10.1111/gcb.70404; Methods §2.4, Results §3.2 and Figure 3B and H | supports | Figure 3B shows mean potential β-glucosidase activity around 800 nmol per g soil per hour in unburned plots and around 50 at 17 days in burned plots. Across the series, all six hydrolytic enzyme activities were lower in burned soil (fire main effects P &lt; 0.01). The peroxidase assay had no detected fire effect (P = 0.61). |
| E4 | https://doi.org/10.1111/gcb.70404; Figure 3B, β-glucosidase means, and Figure 3H, peroxidase | supports | Figure 3B shows mean potential β-glucosidase activity around 800 nmol per g soil per hour in unburned plots and around 50 at 17 days in burned plots. Across the series, all six hydrolytic enzyme activities were lower in burned soil (fire main effects P &lt; 0.01). The peroxidase assay had no detected fire effect (P = 0.61). |
| E5 | https://doi.org/10.1111/gcb.70404; Results §3.4 and Figure 5B, fungal gene copy abundance | supports | At day 17, fungal gene-copy abundance averaged 1.55 × 10⁹ per g dry soil in unburned plots and 3.21 × 10⁷ in burned plots. At year four the respective means were 1.07 × 10⁹ and 2.04 × 10⁸. The fire-by-time interaction applies to the series (P &lt; 0.001). Figure 5B shows subplot means with one standard error. |
| E6 | https://doi.org/10.1111/gcb.70404; Figure 5B, dry soil denominator, observation-level dispersion and fire-by-time test | supports | At day 17, fungal gene-copy abundance averaged 1.55 × 10⁹ per g dry soil in unburned plots and 3.21 × 10⁷ in burned plots. At year four the respective means were 1.07 × 10⁹ and 2.04 × 10⁸. The fire-by-time interaction applies to the series (P &lt; 0.001). Figure 5B shows subplot means with one standard error. |

## Limits And Additional Notes

- The six burned and three unburned plots were observed following one fire. All comparison plots and three burned plots occupied Friant soils. The other three burned plots occupied Cieneba soils. No prefire measurements established a paired baseline.
- The measurements assess potential activity in sampled soil and total fungal marker copies per gram. They do not quantify field cellulose turnover, fungal biomass, or the fungal share of measured enzyme activity.
- The study reports the subset of earlier community sampling corresponding to north and south soil-carbon subplots. Repeated visits and nested subplots share plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111619Z-holy-fire-soil-enzyme-and-fungal-marker-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Classify chaparral soil catalytic activity and fungal marker quantification
started_at: '2026-12-17T11:13:13.070319Z'
finished_at: '2026-12-17T11:16:19.150230Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the reported measurements, their field design and
    the definitions of the native graph node types.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The extracellular enzyme assay measured potential hydrolytic activity. The
  fungal abundance comparison quantified marker DNA per gram of soil by qPCR. The
  graph now identifies the molecular activity and the marker assay. The two comparisons
  retain the original field and time-point qualifications.
source:
  git_revision: f154f7b6aaa157160c8828e48a226320cd2efacc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: b7677aa4b6f6de7f3be35774d1e5082bcea112ccfe9fbffb098631ede6913ae0
    role: target
  - path: reviews/structured/20261217T104630Z-holy-fire-chaparral-soil-community/review.yaml
    sha256: bfcb5e07df79c9cc0b720beb7b7af5c8bed0b904a79f48771ab4dffe62d88a96
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.0d8c6b3ef1
  label: chaparral soil
  path: data/habitats/terrestrial/chaparral.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
scope:
  description: Natural wildfire and a four-year field comparison in southern California
    chaparral soil, with potential enzyme activity assayed on field samples.
  selection: The frozen GOLD path identifies soil under chaparral vegetation. Two
    upstream ecosystem nodes share the path, with no positive organism count in this
    record. The California field plots independently document the habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chaparral.yaml
  locator: Most recent study, measured endpoints
  summary: The extracellular enzyme assay measured potential hydrolytic activity.
    The fungal abundance comparison quantified marker DNA per gram of soil by qPCR.
    The graph now identifies the molecular activity and the marker assay. The two
    comparisons retain the original field and time-point qualifications.
  snapshot_sha256: b7677aa4b6f6de7f3be35774d1e5082bcea112ccfe9fbffb098631ede6913ae0
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.70404
  locator: Methods §§2.1–2.2; site, soil layer, plots and subplot selection
  summary: Pulido Barriga and colleagues sampled the 0–10 cm soil beneath manzanita-dominated
    chaparral in Cleveland National Forest, California. They removed surface ash or
    leaf litter before taking the soil samples. The 2018 Holy Fire burned six of the
    nine study plots. Three nearby unburned plots provided a contemporary comparison.
    The team sampled 17 days and approximately one, three and four years after the
    fire. North and south subplots contributed 12 burned and six unburned observations
    at each census.
  snapshot_sha256: 1a9be00d0979fa5bf76cb489b7e498478c7ba96f776a4050281511422ece9db8
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.70404
  locator: Methods §2.4, Results §3.2 and Figure 3B and H
  summary: Figure 3B shows mean potential β-glucosidase activity around 800 nmol per
    g soil per hour in unburned plots and around 50 at 17 days in burned plots. Across
    the series, all six hydrolytic enzyme activities were lower in burned soil (fire
    main effects P < 0.01). The peroxidase assay had no detected fire effect (P =
    0.61).
  snapshot_sha256: 1a9be00d0979fa5bf76cb489b7e498478c7ba96f776a4050281511422ece9db8
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.70404
  locator: Figure 3B, β-glucosidase means, and Figure 3H, peroxidase
  summary: Figure 3B shows mean potential β-glucosidase activity around 800 nmol per
    g soil per hour in unburned plots and around 50 at 17 days in burned plots. Across
    the series, all six hydrolytic enzyme activities were lower in burned soil (fire
    main effects P < 0.01). The peroxidase assay had no detected fire effect (P =
    0.61).
  snapshot_sha256: c0d03cc693fba2f8c003395f1498d67d609d7abeae584b87176e46c5eafa8e9e
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.70404
  locator: Results §3.4 and Figure 5B, fungal gene copy abundance
  summary: At day 17, fungal gene-copy abundance averaged 1.55 × 10⁹ per g dry soil
    in unburned plots and 3.21 × 10⁷ in burned plots. At year four the respective
    means were 1.07 × 10⁹ and 2.04 × 10⁸. The fire-by-time interaction applies to
    the series (P < 0.001). Figure 5B shows subplot means with one standard error.
  snapshot_sha256: 1a9be00d0979fa5bf76cb489b7e498478c7ba96f776a4050281511422ece9db8
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.70404
  locator: Figure 5B, dry soil denominator, observation-level dispersion and fire-by-time
    test
  summary: At day 17, fungal gene-copy abundance averaged 1.55 × 10⁹ per g dry soil
    in unburned plots and 3.21 × 10⁷ in burned plots. At year four the respective
    means were 1.07 × 10⁹ and 2.04 × 10⁸. The fire-by-time interaction applies to
    the series (P < 0.001). Figure 5B shows subplot means with one standard error.
  snapshot_sha256: 66a16e8b5951027bc05c25551197cbc37d92c0536a13700db3b26184312f66c5
  accessed_at: '2026-12-17T11:16:19.150230Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/chaparral.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/holy-fire-soil-enzyme-and-fungal-marker-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/holy-fire-soil-enzyme-and-fungal-marker-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/holy-fire-soil-enzyme-and-fungal-marker-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Classify chaparral soil catalytic activity and fungal marker quantification
  outcome: supported
  summary: The extracellular enzyme assay measured potential hydrolytic activity.
    The fungal abundance comparison quantified marker DNA per gram of soil by qPCR.
    The graph now identifies the molecular activity and the marker assay. The two
    comparisons retain the original field and time-point qualifications.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: holy-fire-soil-enzyme-and-fungal-marker-measurements
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify chaparral soil catalytic activity and fungal marker quantification
  description: The extracellular enzyme assay measured potential hydrolytic activity.
    The fungal abundance comparison quantified marker DNA per gram of soil by qPCR.
    The graph now identifies the molecular activity and the marker assay. The two
    comparisons retain the original field and time-point qualifications.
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
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify chaparral soil catalytic activity and fungal marker quantification.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the endpoint classifications against the original study and the native schema.
  - Compare every citation and numerical observation with the prior native graph.
  - Preserve the existing graph IDs, all adjacent graphs and every previous curation
    event.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
limitations:
- The six burned and three unburned plots were observed following one fire. All comparison
  plots and three burned plots occupied Friant soils. The other three burned plots
  occupied Cieneba soils. No prefire measurements established a paired baseline.
- The measurements assess potential activity in sampled soil and total fungal marker
  copies per gram. They do not quantify field cellulose turnover, fungal biomass,
  or the fungal share of measured enzyme activity.
- The study reports the subset of earlier community sampling corresponding to north
  and south soil-carbon subplots. Repeated visits and nested subplots share plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T104630Z-holy-fire-chaparral-soil-community
  relationship: follows_up
```
