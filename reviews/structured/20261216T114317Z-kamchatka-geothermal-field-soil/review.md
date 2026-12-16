# Soil heating, mineral replacement and algal crusts in the Valley of Geysers

- Review: 20261216T114317Z-kamchatka-geothermal-field-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:41:31.799098Z
- Finished UTC: 2026-12-16T11:43:17.637725Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across a Kamchatka geothermal slope, soil at 15 cm reached 80–100 °C in the hot zone. Kaolinite replaced rock-forming minerals there, and an algal crust covered the clay-rich soil surface.

## Scope And Provenance

Semenkov and colleagues sampled 18 soil pits along a 30 m slope in the Valley of Geysers, Kamchatka. They divided the slope from its unheated margin to its steam-heated, acid-sulfate center into four zones. They collected 65 soil samples.

Selection: The frozen GOLD path names soil in a geothermal field. These pits sampled soil developed above steam-heated acid-sulfate fluids in a terrestrial hydrothermal field.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.df411b28d5 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml | generated | geothermal field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |

## Scientific And Domain Assessments

### Soil temperatures, mineral replacement and algal crust occurrence on a geothermal slope

evidence: supported. Targets: habitatmech:GOLD.df411b28d5.

Semenkov and colleagues sampled 18 soil pits along a 30 m slope in the Valley of Geysers, Kamchatka. They divided the slope from its unheated margin to its steam-heated, acid-sulfate center into four zones. They collected 65 soil samples. At a depth of 15 cm, the non-heated zone was below 25 °C and the hot central zone was 80–100 °C. Temperatures at 50 cm were below 30 °C and above 98 °C in the respective zones (Table 1). Kaolinite was the principal mineral in the 0–8 cm samples listed for the 80–100 °C zone (Table 2). Microscopy showed kaolinite aggregates preserving the shapes of rock-forming minerals they had replaced (Figure 2). The hot soil had a mottled crust of thermophilic algae on the surface of a clay-rich horizon (Zone IV description, Figure 1i). These are field comparisons across one slope. Hydrothermal water chemistry, temperature and substrate varied together. The study did not isolate the effect of temperature on the crust or date the mineral replacement.

## Findings

### F1: The Valley of Geysers survey documents heating and mineral alteration in geothermal field soil

minor / open / confirmed; issue key: kamchatka-geothermal-field-soil.

Semenkov and colleagues sampled 18 soil pits along a 30 m slope in the Valley of Geysers, Kamchatka. They divided the slope from its unheated margin to its steam-heated, acid-sulfate center into four zones. They collected 65 soil samples. At a depth of 15 cm, the non-heated zone was below 25 °C and the hot central zone was 80–100 °C. Temperatures at 50 cm were below 30 °C and above 98 °C in the respective zones (Table 1). Kaolinite was the principal mineral in the 0–8 cm samples listed for the 80–100 °C zone (Table 2). Microscopy showed kaolinite aggregates preserving the shapes of rock-forming minerals they had replaced (Figure 2). The hot soil had a mottled crust of thermophilic algae on the surface of a clay-rich horizon (Zone IV description, Figure 1i). These are field comparisons across one slope. Hydrothermal water chemistry, temperature and substrate varied together. The study did not isolate the effect of temperature on the crust or date the mineral replacement.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured thermal gradient, mineral replacement and surface algal crust from the Kamchatka geothermal soil sequence.

- Check depths and temperature bands against Table 1, preserving the field comparison between the outer and hot zones.
- Verify the mineral identification in the rows attributed to this study and the separate observation of a surface algal crust.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml; Native identity and source attestation | supports | The frozen GOLD path names soil in a geothermal field. These pits sampled soil developed above steam-heated acid-sulfate fluids in a terrestrial hydrothermal field. |
| E2 | https://doi.org/10.1038/s41598-021-90712-7; Methods, Field work, and Table 1, soil temperatures at 15 and 50 cm. | supports | The field team measured temperatures and described soils across four zones on a 30 m slope. |
| E3 | https://doi.org/10.1038/s41598-021-90712-7; Results and discussion, Zone IV, Figures 1i and 2, and Table 2, the first three rows for this study. | supports | The authors characterized minerals in the hot soils by microscopy and mineralogy and observed the algal crust at the surface. |

## Limits And Additional Notes

- These are field comparisons across one slope. Hydrothermal water chemistry, temperature and substrate varied together. The study did not isolate the effect of temperature on the crust or date the mineral replacement.
- The field site illustrates this habitat independently of the single organism counted under the frozen GOLD path. The prior New Zealand methane isotope experiment had different samples and measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T114317Z-kamchatka-geothermal-field-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Soil heating, mineral replacement and algal crusts in the Valley of Geysers
started_at: '2026-12-16T11:41:31.799098Z'
finished_at: '2026-12-16T11:43:17.637725Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the field methods, thermal-zone descriptions and the authors’
    own rows in the mineralogy table. Compared the site with the native soil definition
    and the earlier isotope study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across a Kamchatka geothermal slope, soil at 15 cm reached 80–100 °C in the
  hot zone. Kaolinite replaced rock-forming minerals there, and an algal crust covered
  the clay-rich soil surface.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
    sha256: 28ac2f22ccf85140b9f872a82f38a70ac54da86c8732127e247a4d2d5e827e88
    role: target
  - path: reviews/structured/20261210T204605Z-geothermal-soil-applied-isotope-and-citations/review.yaml
    sha256: b4a8bcbecbea703e89dd6ea7b788dad897017e13fafdb1b879b521da0c9966e5
    role: context
targets:
- target_id: habitatmech:GOLD.df411b28d5
  label: geothermal field soil
  path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
scope:
  description: Semenkov and colleagues sampled 18 soil pits along a 30 m slope in
    the Valley of Geysers, Kamchatka. They divided the slope from its unheated margin
    to its steam-heated, acid-sulfate center into four zones. They collected 65 soil
    samples.
  selection: The frozen GOLD path names soil in a geothermal field. These pits sampled
    soil developed above steam-heated acid-sulfate fluids in a terrestrial hydrothermal
    field.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.df411b28d5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  locator: Native identity and source attestation
  summary: The frozen GOLD path names soil in a geothermal field. These pits sampled
    soil developed above steam-heated acid-sulfate fluids in a terrestrial hydrothermal
    field.
  snapshot_sha256: 28ac2f22ccf85140b9f872a82f38a70ac54da86c8732127e247a4d2d5e827e88
  accessed_at: '2026-12-16T11:43:17.637725Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-90712-7
  locator: Methods, Field work, and Table 1, soil temperatures at 15 and 50 cm.
  summary: The field team measured temperatures and described soils across four zones
    on a 30 m slope.
  snapshot_sha256: b36c26c0fa705cd73bfef5d00043d9d8ab1e94dc8cc045fde42d98417415b6db
  accessed_at: '2026-12-16T11:43:17.637725Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-90712-7
  locator: Results and discussion, Zone IV, Figures 1i and 2, and Table 2, the first
    three rows for this study.
  summary: The authors characterized minerals in the hot soils by microscopy and mineralogy
    and observed the algal crust at the surface.
  snapshot_sha256: b36c26c0fa705cd73bfef5d00043d9d8ab1e94dc8cc045fde42d98417415b6db
  accessed_at: '2026-12-16T11:43:17.637725Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/kamchatka-geothermal-field-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/kamchatka-geothermal-field-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/kamchatka-geothermal-field-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil temperatures, mineral replacement and algal crust occurrence on a geothermal
    slope
  outcome: supported
  summary: Semenkov and colleagues sampled 18 soil pits along a 30 m slope in the
    Valley of Geysers, Kamchatka. They divided the slope from its unheated margin
    to its steam-heated, acid-sulfate center into four zones. They collected 65 soil
    samples. At a depth of 15 cm, the non-heated zone was below 25 °C and the hot
    central zone was 80–100 °C. Temperatures at 50 cm were below 30 °C and above 98
    °C in the respective zones (Table 1). Kaolinite was the principal mineral in the
    0–8 cm samples listed for the 80–100 °C zone (Table 2). Microscopy showed kaolinite
    aggregates preserving the shapes of rock-forming minerals they had replaced (Figure
    2). The hot soil had a mottled crust of thermophilic algae on the surface of a
    clay-rich horizon (Zone IV description, Figure 1i). These are field comparisons
    across one slope. Hydrothermal water chemistry, temperature and substrate varied
    together. The study did not isolate the effect of temperature on the crust or
    date the mineral replacement.
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: kamchatka-geothermal-field-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Valley of Geysers survey documents heating and mineral alteration in
    geothermal field soil
  description: Semenkov and colleagues sampled 18 soil pits along a 30 m slope in
    the Valley of Geysers, Kamchatka. They divided the slope from its unheated margin
    to its steam-heated, acid-sulfate center into four zones. They collected 65 soil
    samples. At a depth of 15 cm, the non-heated zone was below 25 °C and the hot
    central zone was 80–100 °C. Temperatures at 50 cm were below 30 °C and above 98
    °C in the respective zones (Table 1). Kaolinite was the principal mineral in the
    0–8 cm samples listed for the 80–100 °C zone (Table 2). Microscopy showed kaolinite
    aggregates preserving the shapes of rock-forming minerals they had replaced (Figure
    2). The hot soil had a mottled crust of thermophilic algae on the surface of a
    clay-rich horizon (Zone IV description, Figure 1i). These are field comparisons
    across one slope. Hydrothermal water chemistry, temperature and substrate varied
    together. The study did not isolate the effect of temperature on the crust or
    date the mineral replacement.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.df411b28d5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured thermal gradient, mineral replacement and surface
    algal crust from the Kamchatka geothermal soil sequence.
  finding_ids:
  - F1
  acceptance_checks:
  - Check depths and temperature bands against Table 1, preserving the field comparison
    between the outer and hot zones.
  - Verify the mineral identification in the rows attributed to this study and the
    separate observation of a surface algal crust.
  target_ids:
  - habitatmech:GOLD.df411b28d5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
limitations:
- These are field comparisons across one slope. Hydrothermal water chemistry, temperature
  and substrate varied together. The study did not isolate the effect of temperature
  on the crust or date the mineral replacement.
- The field site illustrates this habitat independently of the single organism counted
  under the frozen GOLD path. The prior New Zealand methane isotope experiment had
  different samples and measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T204605Z-geothermal-soil-applied-isotope-and-citations
  relationship: The earlier review verified the New Zealand isotope experiment and
    repaired historical notes. The Kamchatka sequence contributes an independent field
    comparison.
```
