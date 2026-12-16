# Changes in hydrocarbon concentrations at two depths in a former creosote-treatment yard

- Review: 20261216T130659Z-creosote-soil-field-remediation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:05:27.372798Z
- Finished UTC: 2026-12-16T13:06:59.935987Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In heavily contaminated blocks at Somerharju, Finland, the average percentage change in polycyclic aromatic hydrocarbon concentration reversed direction with depth between 2011 and 2017. Total petroleum hydrocarbons declined at both sampled depths. The field trial had limited controls for attribution.

## Scope And Provenance

Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017 at Somerharju in southeastern Finland. Creosote had been used there to preserve railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3 summarizes the three heavily contaminated blocks at two sampling depths.

Selection: This ENVO habitat covers soils contaminated by creosote. The site history establishes the contaminant independently of the eight PREGO taxon assertions on the habitat record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002117 | The native validation passed. |
| overlay | passed | True | ENVO:00002117 | The native validation passed. |
| strict | passed | True | ENVO:00002117 | The native validation passed. |

## Scientific And Domain Assessments

### Concentration changes by depth in field soil at the former Somerharju creosote facility

evidence: supported. Targets: ENVO:00002117.

Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017 at Somerharju in southeastern Finland. Creosote had been used there to preserve railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3 summarizes the three heavily contaminated blocks at two sampling depths. Mean plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons went in opposite directions across depths. Concentrations decreased by 18% at 5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017 samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at 10–50 cm in blocks I–III. The site had no adequate unplanted comparison and lacked sufficient replication to estimate an aspen treatment effect. The 2011 baseline preceded planting by two years. Concentration changes alone cannot identify a removal pathway or a microbial agent.

## Findings

### F1: The Somerharju field resampling documents different hydrocarbon trends at the two depths

minor / open / confirmed; issue key: creosote-soil-field-remediation.

Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017 at Somerharju in southeastern Finland. Creosote had been used there to preserve railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3 summarizes the three heavily contaminated blocks at two sampling depths. Mean plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons went in opposite directions across depths. Concentrations decreased by 18% at 5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017 samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at 10–50 cm in blocks I–III. The site had no adequate unplanted comparison and lacked sufficient replication to estimate an aspen treatment effect. The 2011 baseline preceded planting by two years. Concentration changes alone cannot identify a removal pathway or a microbial agent.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison by sampling depth, with separate endpoints for polycyclic aromatic hydrocarbons and the C10–C40 petroleum fraction.

- Verify the former creosote treatment facility, the two sampling years and the three contaminated blocks in Figure 3.
- Check average percent changes by depth and contaminant fraction against Figure 3. Verify the design limits in the conclusion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creosote_contaminated_soil.yaml; Native identity and source attestation | supports | This ENVO habitat covers soils contaminated by creosote. The site history establishes the contaminant independently of the eight PREGO taxon assertions on the habitat record. |
| E2 | https://doi.org/10.1007/s11356-020-10453-4; Study site, experimental design, soil sampling and calculation of hydrocarbon removal. The plot tables give the sampling years. The conclusion specifies the design limits. | supports | Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017 at Somerharju in southeastern Finland. Creosote had been used there to preserve railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3 summarizes the three heavily contaminated blocks at two sampling depths. Five sampling points contributed to each plot composite. The authors extracted the hydrocarbons and measured concentrations by gas chromatography–mass spectrometry. |
| E3 | https://doi.org/10.1007/s11356-020-10453-4; Results, Total mean removal rate of PAH and TPH from blocks I to III, Figure 3A–B. Removal percentage is defined relative to each initial concentration. | supports | Mean plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons went in opposite directions across depths. Concentrations decreased by 18% at 5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017 samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at 10–50 cm in blocks I–III. |

## Limits And Additional Notes

- The site had no adequate unplanted comparison and lacked sufficient replication to estimate an aspen treatment effect. The 2011 baseline preceded planting by two years. Concentration changes alone cannot identify a removal pathway or a microbial agent.
- The percentages summarize paired concentration changes. They describe the three sampled blocks and do not give a contaminant mass balance or a time-normalized rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T130659Z-creosote-soil-field-remediation
kind: record
repository: CultureBotAI/HabitatMech
title: Changes in hydrocarbon concentrations at two depths in a former creosote-treatment
  yard
started_at: '2026-12-16T13:05:27.372798Z'
finished_at: '2026-12-16T13:06:59.935987Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original article’s sampling methods, concentration-change
    formula, Figure 3 text and explicit limits on controls and replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In heavily contaminated blocks at Somerharju, Finland, the average percentage
  change in polycyclic aromatic hydrocarbon concentration reversed direction with
  depth between 2011 and 2017. Total petroleum hydrocarbons declined at both sampled
  depths. The field trial had limited controls for attribution.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: 0ef69a4d40f06268eb63aaf3230f4c93651723bae9208412b1a173fdf4f703c2
    role: target
  - path: reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml
    sha256: 8d82c2e8340533e93fc715daf76c081b54129dff95a16e01247c7709d1315682
    role: context
targets:
- target_id: ENVO:00002117
  label: creosote contaminated soil
  path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017
    at Somerharju in southeastern Finland. Creosote had been used there to preserve
    railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3
    summarizes the three heavily contaminated blocks at two sampling depths.
  selection: This ENVO habitat covers soils contaminated by creosote. The site history
    establishes the contaminant independently of the eight PREGO taxon assertions
    on the habitat record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002117
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: This ENVO habitat covers soils contaminated by creosote. The site history
    establishes the contaminant independently of the eight PREGO taxon assertions
    on the habitat record.
  snapshot_sha256: 0ef69a4d40f06268eb63aaf3230f4c93651723bae9208412b1a173fdf4f703c2
  accessed_at: '2026-12-16T13:06:59.935987Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-020-10453-4
  locator: Study site, experimental design, soil sampling and calculation of hydrocarbon
    removal. The plot tables give the sampling years. The conclusion specifies the
    design limits.
  summary: Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017
    at Somerharju in southeastern Finland. Creosote had been used there to preserve
    railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3
    summarizes the three heavily contaminated blocks at two sampling depths. Five
    sampling points contributed to each plot composite. The authors extracted the
    hydrocarbons and measured concentrations by gas chromatography–mass spectrometry.
  snapshot_sha256: 6657aab5eae2ba8d56290af8588cb7307b75436712deb26c4a66e74b3c6fba89
  accessed_at: '2026-12-16T13:06:59.935987Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-020-10453-4
  locator: Results, Total mean removal rate of PAH and TPH from blocks I to III, Figure
    3A–B. Removal percentage is defined relative to each initial concentration.
  summary: Mean plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons
    went in opposite directions across depths. Concentrations decreased by 18% at
    5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017
    samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both
    depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at
    10–50 cm in blocks I–III.
  snapshot_sha256: 6657aab5eae2ba8d56290af8588cb7307b75436712deb26c4a66e74b3c6fba89
  accessed_at: '2026-12-16T13:06:59.935987Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creosote_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/creosote-soil-field-remediation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/creosote-soil-field-remediation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/creosote-soil-field-remediation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Concentration changes by depth in field soil at the former Somerharju creosote
    facility
  outcome: supported
  summary: Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017
    at Somerharju in southeastern Finland. Creosote had been used there to preserve
    railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3
    summarizes the three heavily contaminated blocks at two sampling depths. Mean
    plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons
    went in opposite directions across depths. Concentrations decreased by 18% at
    5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017
    samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both
    depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at
    10–50 cm in blocks I–III. The site had no adequate unplanted comparison and lacked
    sufficient replication to estimate an aspen treatment effect. The 2011 baseline
    preceded planting by two years. Concentration changes alone cannot identify a
    removal pathway or a microbial agent.
  target_ids:
  - ENVO:00002117
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: creosote-soil-field-remediation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Somerharju field resampling documents different hydrocarbon trends at
    the two depths
  description: Salam et al. compared soil hydrocarbon concentrations in 2011 and 2017
    at Somerharju in southeastern Finland. Creosote had been used there to preserve
    railway sleepers from 1947 to 1958. The trial planted aspen in 2013. Figure 3
    summarizes the three heavily contaminated blocks at two sampling depths. Mean
    plot-level changes in the sum of 16 priority polycyclic aromatic hydrocarbons
    went in opposite directions across depths. Concentrations decreased by 18% at
    5–10 cm and increased by approximately 13% at 10–50 cm between the 2011 and 2017
    samples. The C10–C40 fraction of total petroleum hydrocarbons declined at both
    depths. Mean plot-level concentration decreases were 50% at 5–10 cm and 37% at
    10–50 cm in blocks I–III. The site had no adequate unplanted comparison and lacked
    sufficient replication to estimate an aspen treatment effect. The 2011 baseline
    preceded planting by two years. Concentration changes alone cannot identify a
    removal pathway or a microbial agent.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison by sampling depth, with separate endpoints
    for polycyclic aromatic hydrocarbons and the C10–C40 petroleum fraction.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the former creosote treatment facility, the two sampling years and the
    three contaminated blocks in Figure 3.
  - Check average percent changes by depth and contaminant fraction against Figure
    3. Verify the design limits in the conclusion.
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- The site had no adequate unplanted comparison and lacked sufficient replication
  to estimate an aspen treatment effect. The 2011 baseline preceded planting by two
  years. Concentration changes alone cannot identify a removal pathway or a microbial
  agent.
- The percentages summarize paired concentration changes. They describe the three
  sampled blocks and do not give a contaminant mass balance or a time-normalized rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T055710Z-historical-contamination-soil-followup
  relationship: The previous review covers the controlled Barcelona jar experiment.
    Somerharju contributes independently sampled field soil and a six-year comparison.
```
