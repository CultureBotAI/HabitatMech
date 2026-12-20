# Uptake and disappearance of bacterial particles in Villefranche nanoflagellate food vacuoles

- Review: 20261220T015924Z-villefranche-nanoflagellate-food-vacuole-label-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T01:57:36.764125Z
- Finished UTC: 2026-12-20T01:59:24.887487Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In mixed 3–5 µm flagellates from Villefranche Bay, labelled bacterial particles accumulated in food vacuoles and declined after the labelled share of prey was reduced. The time before the mean count levelled off ranged from 34 to 80 minutes across five laboratory series.

## Scope And Provenance

Assess the uptake and subsequent disappearance of visible bacterial particles inside a mixed assemblage of bacterivorous nanoflagellates.

Selection: The GOLD definition covers planktonic nanoflagellates 2–20 µm in size. The mixed 3–5 µm colorless flagellates from Point B surface seawater fall within that range. The three frozen GOLD nodes (7724, 7725, 7726) report zero organisms, studies and BioSamples at this exact path. The French study supplies an independent example. Its hosts have no demonstrated link to a GOLD specimen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d366a6d2a2 | data/habitats/host_associated/nanoflagellates.yaml | generated | nanoflagellate-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d366a6d2a2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d366a6d2a2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d366a6d2a2 | The native validation passed. |

## Scientific And Domain Assessments

### How did counts of labelled bacterial particles change inside nanoflagellate food vacuoles?

evidence: supported. Targets: habitatmech:GOLD.d366a6d2a2.

Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of 3–5 µm colorless flagellates originated in surface seawater at Point B, at the entrance to Villefranche Bay, France. Microscopy showed fluorescently labelled bacterial particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates at 16 °C. The investigators inspected 30–80 host cells per sampling time. Table 1, p. 1094, mixed 3–5 µm flagellate rows. During initial uptake, slopes were +0.023, +0.050 and +0.025 labelled bacterial particles per host cell per minute at 12, 16 and 19.5 °C. Two 20 °C series with different prey abundances gave +0.078 and +0.234. Both labelled and unlabelled prey abundances varied among series. Results, p. 1093, Fig. 2 and Table 1. After the labelled share of prey was reduced, count slopes corrected for continued uptake were −0.020, −0.060 and −0.030 labelled particles per host cell per minute at 12, 16 and 19.5 °C. The authors found no significant difference in magnitude between paired uptake and disappearance slopes. The assay could not distinguish loss of fluorescence from egestion. Table 1, p. 1094. The mean number of labelled particles per flagellate levelled off after 80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes in each of two 20 °C series. These elapsed times begin at tracer addition. Prey abundance also varied, limiting comparisons across temperatures.

## Findings

### F1: Food-vacuole counts track bacterial prey in a marine nanoflagellate assemblage

minor / open / confirmed; issue key: villefranche-nanoflagellate-food-vacuole-label-turnover.

Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of 3–5 µm colorless flagellates originated in surface seawater at Point B, at the entrance to Villefranche Bay, France. Microscopy showed fluorescently labelled bacterial particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates at 16 °C. The investigators inspected 30–80 host cells per sampling time. Table 1, p. 1094, mixed 3–5 µm flagellate rows. During initial uptake, slopes were +0.023, +0.050 and +0.025 labelled bacterial particles per host cell per minute at 12, 16 and 19.5 °C. Two 20 °C series with different prey abundances gave +0.078 and +0.234. Both labelled and unlabelled prey abundances varied among series. Results, p. 1093, Fig. 2 and Table 1. After the labelled share of prey was reduced, count slopes corrected for continued uptake were −0.020, −0.060 and −0.030 labelled particles per host cell per minute at 12, 16 and 19.5 °C. The authors found no significant difference in magnitude between paired uptake and disappearance slopes. The assay could not distinguish loss of fluorescence from egestion. Table 1, p. 1094. The mean number of labelled particles per flagellate levelled off after 80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes in each of two 20 °C series. These elapsed times begin at tracer addition. Prey abundance also varied, limiting comparisons across temperatures.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field origin, vacuolar localization, measured particle uptake and loss, and times to plateau in the mixed nanoflagellates.

- Check the native node IDs and counts against the studied host size and origin.
- Read the five nanoflagellate rows separately from the ciliate rows and Table 2 estimates.
- Check paired slopes, controls and sampling units against the Methods, Results and 16 °C series.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/nanoflagellates.yaml; Native identity and source attestation | supports | The GOLD definition covers planktonic nanoflagellates 2–20 µm in size. The mixed 3–5 µm colorless flagellates from Point B surface seawater fall within that range. The three frozen GOLD nodes (7724, 7725, 7726) report zero organisms, studies and BioSamples at this exact path. The French study supplies an independent example. Its hosts have no demonstrated link to a GOLD specimen. |
| E2 | https://doi.org/10.1128/AEM.54.5.1091-1095.1988; Methods pp. 1092–1093 and Fig. 2, origin, size and food-vacuole counts. | supports | Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of 3–5 µm colorless flagellates originated in surface seawater at Point B, at the entrance to Villefranche Bay, France. Microscopy showed fluorescently labelled bacterial particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates at 16 °C. The investigators inspected 30–80 host cells per sampling time. |
| E3 | https://doi.org/10.1128/AEM.54.5.1091-1095.1988; Table 1, first five rows, uptake column. | supports | Table 1, p. 1094, mixed 3–5 µm flagellate rows. During initial uptake, slopes were +0.023, +0.050 and +0.025 labelled bacterial particles per host cell per minute at 12, 16 and 19.5 °C. Two 20 °C series with different prey abundances gave +0.078 and +0.234. Both labelled and unlabelled prey abundances varied among series. |
| E4 | https://doi.org/10.1128/AEM.54.5.1091-1095.1988; Results p. 1093, Fig. 2 and Table 1, first three loss estimates. | supports | Results, p. 1093, Fig. 2 and Table 1. After the labelled share of prey was reduced, count slopes corrected for continued uptake were −0.020, −0.060 and −0.030 labelled particles per host cell per minute at 12, 16 and 19.5 °C. The authors found no significant difference in magnitude between paired uptake and disappearance slopes. The assay could not distinguish loss of fluorescence from egestion. |
| E5 | https://doi.org/10.1128/AEM.54.5.1091-1095.1988; Table 1, mixed flagellates, time-to-plateau column. | supports | Table 1, p. 1094. The mean number of labelled particles per flagellate levelled off after 80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes in each of two 20 °C series. These elapsed times begin at tracer addition. Prey abundance also varied, limiting comparisons across temperatures. |

## Limits And Additional Notes

- Five laboratory time courses came from a mixed assemblage from one bay station. Cells examined within a time point are subsamples. Species-specific effects and field-site variation were not measured.
- The assay measured visibility of bacterial particles inside the hosts. The authors could not distinguish loss of fluorescence from egestion. They inferred the processing interval from the plateau.
- Labelled and unlabelled prey abundance varied between time courses. Temperature and prey effects on uptake were not isolated. Community grazing and the temperature coefficient were calculated separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T015924Z-villefranche-nanoflagellate-food-vacuole-label-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Uptake and disappearance of bacterial particles in Villefranche nanoflagellate
  food vacuoles
started_at: '2026-12-20T01:57:36.764125Z'
finished_at: '2026-12-20T01:59:24.887487Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original p. 1092 Methods, Fig. 2 and Table 1 and verified
    all five nanoflagellate rows against an independent table reading. Matched host
    size and ecology to the native definition and checked frozen GOLD counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In mixed 3–5 µm flagellates from Villefranche Bay, labelled bacterial particles
  accumulated in food vacuoles and declined after the labelled share of prey was reduced.
  The time before the mean count levelled off ranged from 34 to 80 minutes across
  five laboratory series.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/nanoflagellates.yaml
    sha256: f3cfa00c480b11a1911a9d5ddf333541351fd222667a22c068209682c0711bc2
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
targets:
- target_id: habitatmech:GOLD.d366a6d2a2
  label: nanoflagellate-associated environment
  path: data/habitats/host_associated/nanoflagellates.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nanoflagellates.yaml
    role: Authoritative study graph
scope:
  description: Assess the uptake and subsequent disappearance of visible bacterial
    particles inside a mixed assemblage of bacterivorous nanoflagellates.
  selection: The GOLD definition covers planktonic nanoflagellates 2–20 µm in size.
    The mixed 3–5 µm colorless flagellates from Point B surface seawater fall within
    that range. The three frozen GOLD nodes (7724, 7725, 7726) report zero organisms,
    studies and BioSamples at this exact path. The French study supplies an independent
    example. Its hosts have no demonstrated link to a GOLD specimen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d366a6d2a2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/nanoflagellates.yaml
  locator: Native identity and source attestation
  summary: The GOLD definition covers planktonic nanoflagellates 2–20 µm in size.
    The mixed 3–5 µm colorless flagellates from Point B surface seawater fall within
    that range. The three frozen GOLD nodes (7724, 7725, 7726) report zero organisms,
    studies and BioSamples at this exact path. The French study supplies an independent
    example. Its hosts have no demonstrated link to a GOLD specimen.
  snapshot_sha256: f3cfa00c480b11a1911a9d5ddf333541351fd222667a22c068209682c0711bc2
  accessed_at: '2026-12-20T01:59:24.887487Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.54.5.1091-1095.1988
  locator: Methods pp. 1092–1093 and Fig. 2, origin, size and food-vacuole counts.
  summary: Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of 3–5
    µm colorless flagellates originated in surface seawater at Point B, at the entrance
    to Villefranche Bay, France. Microscopy showed fluorescently labelled bacterial
    particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates at
    16 °C. The investigators inspected 30–80 host cells per sampling time.
  snapshot_sha256: 5eadea615e95ff139091faa4226211d9906b4731e719846e24f719b9476f00f5
  accessed_at: '2026-12-20T01:59:24.887487Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.54.5.1091-1095.1988
  locator: Table 1, first five rows, uptake column.
  summary: Table 1, p. 1094, mixed 3–5 µm flagellate rows. During initial uptake,
    slopes were +0.023, +0.050 and +0.025 labelled bacterial particles per host cell
    per minute at 12, 16 and 19.5 °C. Two 20 °C series with different prey abundances
    gave +0.078 and +0.234. Both labelled and unlabelled prey abundances varied among
    series.
  snapshot_sha256: 5eadea615e95ff139091faa4226211d9906b4731e719846e24f719b9476f00f5
  accessed_at: '2026-12-20T01:59:24.887487Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.54.5.1091-1095.1988
  locator: Results p. 1093, Fig. 2 and Table 1, first three loss estimates.
  summary: Results, p. 1093, Fig. 2 and Table 1. After the labelled share of prey
    was reduced, count slopes corrected for continued uptake were −0.020, −0.060 and
    −0.030 labelled particles per host cell per minute at 12, 16 and 19.5 °C. The
    authors found no significant difference in magnitude between paired uptake and
    disappearance slopes. The assay could not distinguish loss of fluorescence from
    egestion.
  snapshot_sha256: 5eadea615e95ff139091faa4226211d9906b4731e719846e24f719b9476f00f5
  accessed_at: '2026-12-20T01:59:24.887487Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.54.5.1091-1095.1988
  locator: Table 1, mixed flagellates, time-to-plateau column.
  summary: Table 1, p. 1094. The mean number of labelled particles per flagellate
    levelled off after 80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes
    in each of two 20 °C series. These elapsed times begin at tracer addition. Prey
    abundance also varied, limiting comparisons across temperatures.
  snapshot_sha256: 5eadea615e95ff139091faa4226211d9906b4731e719846e24f719b9476f00f5
  accessed_at: '2026-12-20T01:59:24.887487Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/nanoflagellates.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/villefranche-nanoflagellate-food-vacuole-label-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/villefranche-nanoflagellate-food-vacuole-label-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/villefranche-nanoflagellate-food-vacuole-label-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did counts of labelled bacterial particles change inside nanoflagellate
    food vacuoles?
  outcome: supported
  summary: Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of 3–5
    µm colorless flagellates originated in surface seawater at Point B, at the entrance
    to Villefranche Bay, France. Microscopy showed fluorescently labelled bacterial
    particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates at
    16 °C. The investigators inspected 30–80 host cells per sampling time. Table 1,
    p. 1094, mixed 3–5 µm flagellate rows. During initial uptake, slopes were +0.023,
    +0.050 and +0.025 labelled bacterial particles per host cell per minute at 12,
    16 and 19.5 °C. Two 20 °C series with different prey abundances gave +0.078 and
    +0.234. Both labelled and unlabelled prey abundances varied among series. Results,
    p. 1093, Fig. 2 and Table 1. After the labelled share of prey was reduced, count
    slopes corrected for continued uptake were −0.020, −0.060 and −0.030 labelled
    particles per host cell per minute at 12, 16 and 19.5 °C. The authors found no
    significant difference in magnitude between paired uptake and disappearance slopes.
    The assay could not distinguish loss of fluorescence from egestion. Table 1, p.
    1094. The mean number of labelled particles per flagellate levelled off after
    80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes in each of two
    20 °C series. These elapsed times begin at tracer addition. Prey abundance also
    varied, limiting comparisons across temperatures.
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: villefranche-nanoflagellate-food-vacuole-label-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Food-vacuole counts track bacterial prey in a marine nanoflagellate assemblage
  description: Methods, p. 1092, Results and Fig. 2, p. 1093. A mixed assemblage of
    3–5 µm colorless flagellates originated in surface seawater at Point B, at the
    entrance to Villefranche Bay, France. Microscopy showed fluorescently labelled
    bacterial particles in protozoan food vacuoles. Fig. 2 follows the mixed flagellates
    at 16 °C. The investigators inspected 30–80 host cells per sampling time. Table
    1, p. 1094, mixed 3–5 µm flagellate rows. During initial uptake, slopes were +0.023,
    +0.050 and +0.025 labelled bacterial particles per host cell per minute at 12,
    16 and 19.5 °C. Two 20 °C series with different prey abundances gave +0.078 and
    +0.234. Both labelled and unlabelled prey abundances varied among series. Results,
    p. 1093, Fig. 2 and Table 1. After the labelled share of prey was reduced, count
    slopes corrected for continued uptake were −0.020, −0.060 and −0.030 labelled
    particles per host cell per minute at 12, 16 and 19.5 °C. The authors found no
    significant difference in magnitude between paired uptake and disappearance slopes.
    The assay could not distinguish loss of fluorescence from egestion. Table 1, p.
    1094. The mean number of labelled particles per flagellate levelled off after
    80, 55 and 38 minutes at 12, 16 and 19.5 °C and after 34 minutes in each of two
    20 °C series. These elapsed times begin at tracer addition. Prey abundance also
    varied, limiting comparisons across temperatures.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nanoflagellates.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field origin, vacuolar localization, measured particle uptake
    and loss, and times to plateau in the mixed nanoflagellates.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the native node IDs and counts against the studied host size and origin.
  - Read the five nanoflagellate rows separately from the ciliate rows and Table 2
    estimates.
  - Check paired slopes, controls and sampling units against the Methods, Results
    and 16 °C series.
  target_ids:
  - habitatmech:GOLD.d366a6d2a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nanoflagellates.yaml
    role: Authoritative study graph
limitations:
- Five laboratory time courses came from a mixed assemblage from one bay station.
  Cells examined within a time point are subsamples. Species-specific effects and
  field-site variation were not measured.
- The assay measured visibility of bacterial particles inside the hosts. The authors
  could not distinguish loss of fluorescence from egestion. They inferred the processing
  interval from the plateau.
- Labelled and unlabelled prey abundance varied between time courses. Temperature
  and prey effects on uptake were not isolated. Community grazing and the temperature
  coefficient were calculated separately.
related_reviews: []
```
