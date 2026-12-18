# Intermittent flooding, soil redox and porewater arsenic in Stuttgart rice plots

- Review: 20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T17:57:04.241213Z
- Finished UTC: 2026-12-18T17:58:47.980461Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Intermittently flooded plots had higher soil redox potentials and lower porewater arsenic than continuously flooded plots. The solid-soil extract showed no consistent flooding response in summed inorganic arsenic during the 2007 season.

## Scope And Provenance

Effects of assigned field flooding on soil redox and water and solid arsenic fractions.

Selection: The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart, Arkansas is a measured example of contaminated paddy soil. Adjacent unamended plots provide an internal comparison. GOLD 5612 supplies the habitat classification and has no reported frozen assertion count. The Arkansas experiment is independent of the four previously recorded studies or assays.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 29bd48ef99c33ab32ea9e3cb157613310344482c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8dbd5ff857 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml | generated | contaminated paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |

## Scientific And Domain Assessments

### Measured redox, porewater arsenic and the solid-soil extract under controlled flooding.

evidence: supported. Targets: habitatmech:GOLD.8dbd5ff857.

At one Stuttgart, Arkansas research farm, a Crowley silt loam had received an arsenical herbicide in alternate years for more than 20 years. The adjacent comparator area had a different treatment history. The contaminated area supplies the example for this habitat. Chapter III describes four randomized replicate plots for each flooding-by-soil-history combination. Continuous flooding and repeated drying and reflooding were compared within each soil history in 2007 and 2008. The two histories occupied adjacent areas. Soil and plant subsamples were nested within plots. Table S4 reports bulk-soil redox potential of −56 mV under continuous flooding and +31 mV under intermittent flooding in the previously amended area. The corresponding values in the unamended area were −77 and +23 mV. Within each soil history, the flooding treatments carry distinct lowercase LSD letters at P &lt; 0.05. The table gives no uncertainty intervals. Table S4 reports rhizosphere redox potential of +8 and +54 mV under continuous and intermittent flooding in previously amended plots, and −13 and +39 mV in unamended plots. The flooding contrasts have distinct lowercase groups at P &lt; 0.05. Uppercase groups were the same for the two soil histories within a flooding regime. In the 2008 day-120 samples, porewater arsenite was 23.2 ± 2.1 versus 5.0 ± 1.6 µg As/L in the previously amended soil, continuous versus intermittent flooding. The corresponding means in unamended soil were 14.1 ± 1.3 and 2.1 ± 0.2 µg As/L (mean ± SE). Chapter III, Fig. 3.3 and section 3.4.2 report a significant flooding contrast. The detailed sampling section places the porewater cores between plants at 0–6 cm. The journal reports 86% lower total porewater arsenic concentration under intermittent flooding than under continuous flooding. The published supplement describes porewater from 8.5-cm-diameter rooting-zone cores. This percentage covers all measured arsenic species in water and is reported for the flooding comparison overall. Chapter III, Fig. 3.1 and section 3.4.1 report extractable inorganic arsenic of 14.7–17.3 mg/kg in previously amended solid soil and 4.9–5.3 mg/kg in unamended soil during 2007. The authors found no consistent difference between flooding regimes in this sum of inorganic species. Air drying before extraction could oxidize arsenite.

## Findings

### F1: The prior field gradient does not compare assigned flooding regimes

minor / open / confirmed; issue key: stuttgart-paddy-soil-flooding-and-porewater-arsenic.

The Sreenagar transect describes soil arsenic across space and season. The Arkansas field plots provide an independent comparison with direct measurements of bulk and rhizosphere redox, porewater arsenic and solid-soil extracts.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Stuttgart field comparison of flooding regimes, soil redox, porewater arsenic and the extractable solid fraction.

- Preserve the previous four graphs and history.
- Verify Table S4 values and the within-history statistical letters.
- Retain both original porewater sampling descriptions, years, units, solid-soil result and site replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.8dbd5ff857; Frozen GOLD 5612, contaminated paddy field/soil. | supports | The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart, Arkansas is a measured example of contaminated paddy soil. Adjacent unamended plots provide an internal comparison. GOLD 5612 supplies the habitat classification and has no reported frozen assertion count. The Arkansas experiment is independent of the four previously recorded studies or assays. |
| E2 | DOI:10.1021/es2012403.s001; Pp. S2 and S9, Table S4 and its statistics footnote. | supports | Table S4 reports bulk-soil redox potential of −56 mV under continuous flooding and +31 mV under intermittent flooding in the previously amended area. The corresponding values in the unamended area were −77 and +23 mV. Within each soil history, the flooding treatments carry distinct lowercase LSD letters at P &lt; 0.05. The table gives no uncertainty intervals. Table S4 reports rhizosphere redox potential of +8 and +54 mV under continuous and intermittent flooding in previously amended plots, and −13 and +39 mV in unamended plots. The flooding contrasts have distinct lowercase groups at P &lt; 0.05. Uppercase groups were the same for the two soil histories within a flooding regime. |
| E3 | https://oaktrust.library.tamu.edu/bitstream/handle/1969.1/ETD-TAMU-2010-12-8620/SOMENAHALLY-DISSERTATION.pdf?sequence=2; Author repository Chapter III field design, Figs. 3.1 and 3.3; locally retained curator factual readback. | supports | In the 2008 day-120 samples, porewater arsenite was 23.2 ± 2.1 versus 5.0 ± 1.6 µg As/L in the previously amended soil, continuous versus intermittent flooding. The corresponding means in unamended soil were 14.1 ± 1.3 and 2.1 ± 0.2 µg As/L (mean ± SE). Chapter III, Fig. 3.3 and section 3.4.2 report a significant flooding contrast. The detailed sampling section places the porewater cores between plants at 0–6 cm. Chapter III, Fig. 3.1 and section 3.4.1 report extractable inorganic arsenic of 14.7–17.3 mg/kg in previously amended solid soil and 4.9–5.3 mg/kg in unamended soil during 2007. The authors found no consistent difference between flooding regimes in this sum of inorganic species. Air drying before extraction could oxidize arsenite. |
| E4 | DOI:10.1021/es2012403; Published original summary; Europe PMC field abstractText, PMID 21870848. | supports | The journal reports 86% lower total porewater arsenic concentration under intermittent flooding than under continuous flooding. The published supplement describes porewater from 8.5-cm-diameter rooting-zone cores. This percentage covers all measured arsenic species in water and is reported for the flooding comparison overall. |
| E5 | reviews/structured/20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle/review.yaml; Earlier Sreenagar transect and seasonal soil observations. | supports | The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart, Arkansas is a measured example of contaminated paddy soil. Adjacent unamended plots provide an internal comparison. GOLD 5612 supplies the habitat classification and has no reported frozen assertion count. The Arkansas experiment is independent of the four previously recorded studies or assays. |

## Limits And Additional Notes

- The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart, Arkansas is a measured example of contaminated paddy soil. Adjacent unamended plots provide an internal comparison. GOLD 5612 supplies the habitat classification and has no reported frozen assertion count. The Arkansas experiment is independent of the four previously recorded studies or assays.
- The two soil histories occupied adjacent areas of one research farm. Water management was assigned within those histories. The dissertation describes porewater from 0–6 cm between-plant cores. The journal supplement describes rooting-zone cores and its own redox measurements distinguish root-adhering soil from bulk soil. These accounts describe the same field research and are not independent replications.
- The ACS supplement was retained locally. The dissertation was read in the author repository. The numerical extract and notes were written by the curator.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic
kind: record
repository: CultureBotAI/HabitatMech
title: Intermittent flooding, soil redox and porewater arsenic in Stuttgart rice plots
started_at: '2026-12-18T17:57:04.241213Z'
finished_at: '2026-12-18T17:58:47.980461Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original ACS supplement, article abstract and author
    dissertation. An independent reader checked the dissertation stratification, sampling
    unit and porewater compartment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Intermittently flooded plots had higher soil redox potentials and lower porewater
  arsenic than continuously flooded plots. The solid-soil extract showed no consistent
  flooding response in summed inorganic arsenic during the 2007 season.
source:
  git_revision: 29bd48ef99c33ab32ea9e3cb157613310344482c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
    sha256: 82534af5b7bb1e54afcdbaf025958dd196d15b01ac72f1cc4d0d7d97f400ec59
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle/review.yaml
    sha256: d4f259d7ef21c98b4129d2ed7b924cb54b90bf96fe7ea133a8c59b0b1645a2c3
    role: context
targets:
- target_id: habitatmech:GOLD.8dbd5ff857
  label: contaminated paddy field soil
  path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Effects of assigned field flooding on soil redox and water and solid
    arsenic fractions.
  selection: The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart,
    Arkansas is a measured example of contaminated paddy soil. Adjacent unamended
    plots provide an internal comparison. GOLD 5612 supplies the habitat classification
    and has no reported frozen assertion count. The Arkansas experiment is independent
    of the four previously recorded studies or assays.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8dbd5ff857
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.8dbd5ff857
  locator: Frozen GOLD 5612, contaminated paddy field/soil.
  summary: The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart,
    Arkansas is a measured example of contaminated paddy soil. Adjacent unamended
    plots provide an internal comparison. GOLD 5612 supplies the habitat classification
    and has no reported frozen assertion count. The Arkansas experiment is independent
    of the four previously recorded studies or assays.
  snapshot_sha256: 82534af5b7bb1e54afcdbaf025958dd196d15b01ac72f1cc4d0d7d97f400ec59
  accessed_at: '2026-12-18T17:58:47.980461Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1021/es2012403.s001
  locator: Pp. S2 and S9, Table S4 and its statistics footnote.
  summary: Table S4 reports bulk-soil redox potential of −56 mV under continuous flooding
    and +31 mV under intermittent flooding in the previously amended area. The corresponding
    values in the unamended area were −77 and +23 mV. Within each soil history, the
    flooding treatments carry distinct lowercase LSD letters at P < 0.05. The table
    gives no uncertainty intervals. Table S4 reports rhizosphere redox potential of
    +8 and +54 mV under continuous and intermittent flooding in previously amended
    plots, and −13 and +39 mV in unamended plots. The flooding contrasts have distinct
    lowercase groups at P < 0.05. Uppercase groups were the same for the two soil
    histories within a flooding regime.
  snapshot_sha256: 96f633786ad344ff1235d844ff5c1c12d65914b63a469b4f2e90d0b7807b1ed8
  accessed_at: '2026-12-18T17:58:47.980461Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://oaktrust.library.tamu.edu/bitstream/handle/1969.1/ETD-TAMU-2010-12-8620/SOMENAHALLY-DISSERTATION.pdf?sequence=2
  locator: Author repository Chapter III field design, Figs. 3.1 and 3.3; locally
    retained curator factual readback.
  summary: In the 2008 day-120 samples, porewater arsenite was 23.2 ± 2.1 versus 5.0
    ± 1.6 µg As/L in the previously amended soil, continuous versus intermittent flooding.
    The corresponding means in unamended soil were 14.1 ± 1.3 and 2.1 ± 0.2 µg As/L
    (mean ± SE). Chapter III, Fig. 3.3 and section 3.4.2 report a significant flooding
    contrast. The detailed sampling section places the porewater cores between plants
    at 0–6 cm. Chapter III, Fig. 3.1 and section 3.4.1 report extractable inorganic
    arsenic of 14.7–17.3 mg/kg in previously amended solid soil and 4.9–5.3 mg/kg
    in unamended soil during 2007. The authors found no consistent difference between
    flooding regimes in this sum of inorganic species. Air drying before extraction
    could oxidize arsenite.
  snapshot_sha256: e6642e169e404bbd557ad80793da3265c967541fb66d219bd5e331be64be52a2
  accessed_at: '2026-12-18T17:58:47.980461Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1021/es2012403
  locator: Published original summary; Europe PMC field abstractText, PMID 21870848.
  summary: The journal reports 86% lower total porewater arsenic concentration under
    intermittent flooding than under continuous flooding. The published supplement
    describes porewater from 8.5-cm-diameter rooting-zone cores. This percentage covers
    all measured arsenic species in water and is reported for the flooding comparison
    overall.
  snapshot_sha256: b48955d96021e3946eed64c890932ec1d4c9edbab074cf6c9048744a9d7d510a
  accessed_at: '2026-12-18T17:58:47.980461Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle/review.yaml
  locator: Earlier Sreenagar transect and seasonal soil observations.
  summary: The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart,
    Arkansas is a measured example of contaminated paddy soil. Adjacent unamended
    plots provide an internal comparison. GOLD 5612 supplies the habitat classification
    and has no reported frozen assertion count. The Arkansas experiment is independent
    of the four previously recorded studies or assays.
  snapshot_sha256: d4f259d7ef21c98b4129d2ed7b924cb54b90bf96fe7ea133a8c59b0b1645a2c3
  accessed_at: '2026-12-18T17:58:47.980461Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/stuttgart-paddy-soil-flooding-and-porewater-arsenic/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/stuttgart-paddy-soil-flooding-and-porewater-arsenic/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/stuttgart-paddy-soil-flooding-and-porewater-arsenic/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured redox, porewater arsenic and the solid-soil extract under controlled
    flooding.
  outcome: supported
  summary: At one Stuttgart, Arkansas research farm, a Crowley silt loam had received
    an arsenical herbicide in alternate years for more than 20 years. The adjacent
    comparator area had a different treatment history. The contaminated area supplies
    the example for this habitat. Chapter III describes four randomized replicate
    plots for each flooding-by-soil-history combination. Continuous flooding and repeated
    drying and reflooding were compared within each soil history in 2007 and 2008.
    The two histories occupied adjacent areas. Soil and plant subsamples were nested
    within plots. Table S4 reports bulk-soil redox potential of −56 mV under continuous
    flooding and +31 mV under intermittent flooding in the previously amended area.
    The corresponding values in the unamended area were −77 and +23 mV. Within each
    soil history, the flooding treatments carry distinct lowercase LSD letters at
    P < 0.05. The table gives no uncertainty intervals. Table S4 reports rhizosphere
    redox potential of +8 and +54 mV under continuous and intermittent flooding in
    previously amended plots, and −13 and +39 mV in unamended plots. The flooding
    contrasts have distinct lowercase groups at P < 0.05. Uppercase groups were the
    same for the two soil histories within a flooding regime. In the 2008 day-120
    samples, porewater arsenite was 23.2 ± 2.1 versus 5.0 ± 1.6 µg As/L in the previously
    amended soil, continuous versus intermittent flooding. The corresponding means
    in unamended soil were 14.1 ± 1.3 and 2.1 ± 0.2 µg As/L (mean ± SE). Chapter III,
    Fig. 3.3 and section 3.4.2 report a significant flooding contrast. The detailed
    sampling section places the porewater cores between plants at 0–6 cm. The journal
    reports 86% lower total porewater arsenic concentration under intermittent flooding
    than under continuous flooding. The published supplement describes porewater from
    8.5-cm-diameter rooting-zone cores. This percentage covers all measured arsenic
    species in water and is reported for the flooding comparison overall. Chapter
    III, Fig. 3.1 and section 3.4.1 report extractable inorganic arsenic of 14.7–17.3
    mg/kg in previously amended solid soil and 4.9–5.3 mg/kg in unamended soil during
    2007. The authors found no consistent difference between flooding regimes in this
    sum of inorganic species. Air drying before extraction could oxidize arsenite.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: stuttgart-paddy-soil-flooding-and-porewater-arsenic
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The prior field gradient does not compare assigned flooding regimes
  description: The Sreenagar transect describes soil arsenic across space and season.
    The Arkansas field plots provide an independent comparison with direct measurements
    of bulk and rhizosphere redox, porewater arsenic and solid-soil extracts.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Stuttgart field comparison of flooding regimes, soil redox,
    porewater arsenic and the extractable solid fraction.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous four graphs and history.
  - Verify Table S4 values and the within-history statistical letters.
  - Retain both original porewater sampling descriptions, years, units, solid-soil
    result and site replication.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- The previously arsenical-herbicide-amended Crowley silt loam at Stuttgart, Arkansas
  is a measured example of contaminated paddy soil. Adjacent unamended plots provide
  an internal comparison. GOLD 5612 supplies the habitat classification and has no
  reported frozen assertion count. The Arkansas experiment is independent of the four
  previously recorded studies or assays.
- The two soil histories occupied adjacent areas of one research farm. Water management
  was assigned within those histories. The dissertation describes porewater from 0–6
  cm between-plant cores. The journal supplement describes rooting-zone cores and
  its own redox measurements distinguish root-adhering soil from bulk soil. These
  accounts describe the same field research and are not independent replications.
- The ACS supplement was retained locally. The dissertation was read in the author
  repository. The numerical extract and notes were written by the curator.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle
  relationship: The independent Arkansas flooding comparison complements the observational
    Sreenagar transect.
```
