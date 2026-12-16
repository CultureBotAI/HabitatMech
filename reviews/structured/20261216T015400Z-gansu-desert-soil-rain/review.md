# Surface soil moisture and carbon dioxide efflux after a May rainfall pulse in Minqin County

- Review: 20261216T015400Z-gansu-desert-soil-rain
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:52:48.574231Z
- Finished UTC: 2026-12-16T01:54:00.542046Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On May 11, bare soil at 0–10 cm had about 3.7% gravimetric water content with 5.8 mm added rain and about 0.3% in the ambient control. On May 11, total CO₂ efflux from the bare soil surface was approximately 0.97 µmol CO₂ m⁻² s⁻¹ with 5.8 mm added rain and 0.16 µmol CO₂ m⁻² s⁻¹ in the ambient control.

## Scope And Provenance

Song et al. studied aeolian sandy soil between the Badain Jaran and Tengger deserts in Gansu, China. The selected field measurements come from bare southeast-facing dune slopes. Vegetated northwest-facing slopes were sampled separately. In 2009 the authors randomly assigned five levels of added rainfall to twenty 113 m² plots, four plots per level. This comparison uses the first monthly pulse, applied on May 10. One group received 5.8 mm in addition to ambient rainfall and the concurrent control received ambient rainfall alone.

Selection: The native desert soil material has two frozen GOLD attestations. The Unclassified &gt; Desert path accounts for 66 ORGANISM assertions and the Soil &gt; Desert path accounts for 102 ORGANISM assertions. The minted soil owner is distinct from ENVO desert landform and desert area. The Gansu plots are published study material with no demonstrated specimen-level link to the frozen organisms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### Field soil moisture and CO₂ efflux after a rainfall pulse

evidence: supported. Targets: habitatmech:GOLD.e2cd238930.

Gravimetric water content was measured on collected soil and efflux was measured at the field surface using a chamber. Figure 3a and 3e values are approximate readings of the plotted treatment means. The caption identifies the error bars as one standard error and specifies four replicates for efflux. Figure 3 shows the May 9 pre-addition observation, the May 10 treatment and the May 11 response. The natural rain on May 13 and May 27 followed the selected observations. Across the growing season the authors usually measured surface efflux in the morning.

## Findings

### F1: The desert soil record lacks a field rainfall comparison measuring surface moisture and CO₂ efflux

minor / open / confirmed; issue key: gansu-desert-soil-rain.

The Krichels et al. graph records a laboratory pretreatment and labeled-nitrate experiment on field-collected Pinto Basin soil. The prior graph-coverage finding F8 and the measured nitrous oxide node-type finding F16 were resolved in their respective applied reviews. Gansu supplies an independent experiment on soil in place.

## Recommended Actions And Acceptance Checks

### ACT1

Add the randomized Gansu field comparison of bare-soil moisture and surface CO₂ efflux after 5.8 mm added rainfall.

- Verify measured matrix, figures, dates, rainfall amounts, control, units and independent plot replication.
- Preserve both native GOLD paths, both old events and the complete Krichels graph. Check native projection, forced canary, closed and strict validation, and new history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; Native desert soil record, two source attestations and existing laboratory graph | supports | The native desert soil material has two frozen GOLD attestations. The Unclassified &gt; Desert path accounts for 66 ORGANISM assertions and the Soil &gt; Desert path accounts for 102 ORGANISM assertions. The minted soil owner is distinct from ENVO desert landform and desert area. The Gansu plots are published study material with no demonstrated specimen-level link to the frozen organisms. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F8, exact desert soil material | supports | The scoped Pinto Basin pretreatment finding was previously resolved. |
| E3 | reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml; F16, shared nitrous oxide node type | supports | The Krichels et al. graph records a laboratory pretreatment and labeled-nitrate experiment on field-collected Pinto Basin soil. The prior graph-coverage finding F8 and the measured nitrous oxide node-type finding F16 were resolved in their respective applied reviews. Gansu supplies an independent experiment on soil in place. |
| E4 | https://doi.org/10.1016/j.soilbio.2012.01.028; Pages 115–116, §§2.1–2.5, Fig. 1 and Table 1 | supports | Song et al. studied aeolian sandy soil between the Badain Jaran and Tengger deserts in Gansu, China. The selected field measurements come from bare southeast-facing dune slopes. Vegetated northwest-facing slopes were sampled separately. In 2009 the authors randomly assigned five levels of added rainfall to twenty 113 m² plots, four plots per level. This comparison uses the first monthly pulse, applied on May 10. One group received 5.8 mm in addition to ambient rainfall and the concurrent control received ambient rainfall alone. Gravimetric water content was measured on collected soil and efflux was measured at the field surface using a chamber. Figure 3a and 3e values are approximate readings of the plotted treatment means. The caption identifies the error bars as one standard error and specifies four replicates for efflux. |
| E5 | https://doi.org/10.1016/j.soilbio.2012.01.028; Figure 3a and 3e (printed page 118), May 2009 bare plots; §§3.2–3.3 | supports | On May 11, bare soil at 0–10 cm had about 3.7% gravimetric water content with 5.8 mm added rain and about 0.3% in the ambient control. On May 11, total CO₂ efflux from the bare soil surface was approximately 0.97 µmol CO₂ m⁻² s⁻¹ with 5.8 mm added rain and 0.16 µmol CO₂ m⁻² s⁻¹ in the ambient control. Figure 3 shows the May 9 pre-addition observation, the May 10 treatment and the May 11 response. The natural rain on May 13 and May 27 followed the selected observations. Across the growing season the authors usually measured surface efflux in the morning. |

## Limits And Additional Notes

- The selected contrast covers one date, dose and bare surface at one study site. The study gives no pairwise significance test for these May 11 readings. Total soil CO₂ efflux integrates contributions at the surface; the experiment does not partition microbial, root or abiotic sources.
- The native desert soil material has two frozen GOLD attestations. The Unclassified &gt; Desert path accounts for 66 ORGANISM assertions and the Soil &gt; Desert path accounts for 102 ORGANISM assertions. The minted soil owner is distinct from ENVO desert landform and desert area. The Gansu plots are published study material with no demonstrated specimen-level link to the frozen organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T015400Z-gansu-desert-soil-rain
kind: record
repository: CultureBotAI/HabitatMech
title: Surface soil moisture and carbon dioxide efflux after a May rainfall pulse
  in Minqin County
started_at: '2026-12-16T01:52:48.574231Z'
finished_at: '2026-12-16T01:54:00.542046Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original Methods and the treatment,
    control and natural-rain symbols in Figure 3a and 3e. A second reader independently
    checked the first post-addition values and units in the original figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On May 11, bare soil at 0–10 cm had about 3.7% gravimetric water content
  with 5.8 mm added rain and about 0.3% in the ambient control. On May 11, total CO₂
  efflux from the bare soil surface was approximately 0.97 µmol CO₂ m⁻² s⁻¹ with 5.8
  mm added rain and 0.16 µmol CO₂ m⁻² s⁻¹ in the ambient control.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: da072e5bf6afd486449af1ee3a0fa2a443dd27b3b85cc569aac1a50ea0676b8d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: Song et al. studied aeolian sandy soil between the Badain Jaran and
    Tengger deserts in Gansu, China. The selected field measurements come from bare
    southeast-facing dune slopes. Vegetated northwest-facing slopes were sampled separately.
    In 2009 the authors randomly assigned five levels of added rainfall to twenty
    113 m² plots, four plots per level. This comparison uses the first monthly pulse,
    applied on May 10. One group received 5.8 mm in addition to ambient rainfall and
    the concurrent control received ambient rainfall alone.
  selection: The native desert soil material has two frozen GOLD attestations. The
    Unclassified > Desert path accounts for 66 ORGANISM assertions and the Soil >
    Desert path accounts for 102 ORGANISM assertions. The minted soil owner is distinct
    from ENVO desert landform and desert area. The Gansu plots are published study
    material with no demonstrated specimen-level link to the frozen organisms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Native desert soil record, two source attestations and existing laboratory
    graph
  summary: The native desert soil material has two frozen GOLD attestations. The Unclassified
    > Desert path accounts for 66 ORGANISM assertions and the Soil > Desert path accounts
    for 102 ORGANISM assertions. The minted soil owner is distinct from ENVO desert
    landform and desert area. The Gansu plots are published study material with no
    demonstrated specimen-level link to the frozen organisms.
  snapshot_sha256: da072e5bf6afd486449af1ee3a0fa2a443dd27b3b85cc569aac1a50ea0676b8d
  accessed_at: '2026-12-16T01:54:00.542046Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F8, exact desert soil material
  summary: The scoped Pinto Basin pretreatment finding was previously resolved.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T01:54:00.542046Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
  locator: F16, shared nitrous oxide node type
  summary: The Krichels et al. graph records a laboratory pretreatment and labeled-nitrate
    experiment on field-collected Pinto Basin soil. The prior graph-coverage finding
    F8 and the measured nitrous oxide node-type finding F16 were resolved in their
    respective applied reviews. Gansu supplies an independent experiment on soil in
    place.
  snapshot_sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
  accessed_at: '2026-12-16T01:54:00.542046Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.01.028
  locator: Pages 115–116, §§2.1–2.5, Fig. 1 and Table 1
  summary: Song et al. studied aeolian sandy soil between the Badain Jaran and Tengger
    deserts in Gansu, China. The selected field measurements come from bare southeast-facing
    dune slopes. Vegetated northwest-facing slopes were sampled separately. In 2009
    the authors randomly assigned five levels of added rainfall to twenty 113 m² plots,
    four plots per level. This comparison uses the first monthly pulse, applied on
    May 10. One group received 5.8 mm in addition to ambient rainfall and the concurrent
    control received ambient rainfall alone. Gravimetric water content was measured
    on collected soil and efflux was measured at the field surface using a chamber.
    Figure 3a and 3e values are approximate readings of the plotted treatment means.
    The caption identifies the error bars as one standard error and specifies four
    replicates for efflux.
  snapshot_sha256: b253bd8a4aad11bdcd3027d99a70aa2548b8ae35936f541f1351668e8cdd5e33
  accessed_at: '2026-12-16T01:54:00.542046Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.01.028
  locator: Figure 3a and 3e (printed page 118), May 2009 bare plots; §§3.2–3.3
  summary: On May 11, bare soil at 0–10 cm had about 3.7% gravimetric water content
    with 5.8 mm added rain and about 0.3% in the ambient control. On May 11, total
    CO₂ efflux from the bare soil surface was approximately 0.97 µmol CO₂ m⁻² s⁻¹
    with 5.8 mm added rain and 0.16 µmol CO₂ m⁻² s⁻¹ in the ambient control. Figure
    3 shows the May 9 pre-addition observation, the May 10 treatment and the May 11
    response. The natural rain on May 13 and May 27 followed the selected observations.
    Across the growing season the authors usually measured surface efflux in the morning.
  snapshot_sha256: b253bd8a4aad11bdcd3027d99a70aa2548b8ae35936f541f1351668e8cdd5e33
  accessed_at: '2026-12-16T01:54:00.542046Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/gansu-desert-soil-rain/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/gansu-desert-soil-rain/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/gansu-desert-soil-rain/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field soil moisture and CO₂ efflux after a rainfall pulse
  outcome: supported
  summary: Gravimetric water content was measured on collected soil and efflux was
    measured at the field surface using a chamber. Figure 3a and 3e values are approximate
    readings of the plotted treatment means. The caption identifies the error bars
    as one standard error and specifies four replicates for efflux. Figure 3 shows
    the May 9 pre-addition observation, the May 10 treatment and the May 11 response.
    The natural rain on May 13 and May 27 followed the selected observations. Across
    the growing season the authors usually measured surface efflux in the morning.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: gansu-desert-soil-rain
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The desert soil record lacks a field rainfall comparison measuring surface
    moisture and CO₂ efflux
  description: The Krichels et al. graph records a laboratory pretreatment and labeled-nitrate
    experiment on field-collected Pinto Basin soil. The prior graph-coverage finding
    F8 and the measured nitrous oxide node-type finding F16 were resolved in their
    respective applied reviews. Gansu supplies an independent experiment on soil in
    place.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the randomized Gansu field comparison of bare-soil moisture and
    surface CO₂ efflux after 5.8 mm added rainfall.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify measured matrix, figures, dates, rainfall amounts, control, units and independent
    plot replication.
  - Preserve both native GOLD paths, both old events and the complete Krichels graph.
    Check native projection, forced canary, closed and strict validation, and new
    history.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- The selected contrast covers one date, dose and bare surface at one study site.
  The study gives no pairwise significance test for these May 11 readings. Total soil
  CO₂ efflux integrates contributions at the surface; the experiment does not partition
  microbial, root or abiotic sources.
- The native desert soil material has two frozen GOLD attestations. The Unclassified
  > Desert path accounts for 66 ORGANISM assertions and the Soil > Desert path accounts
  for 102 ORGANISM assertions. The minted soil owner is distinct from ENVO desert
  landform and desert area. The Gansu plots are published study material with no demonstrated
  specimen-level link to the frozen organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: The Krichels et al. graph records a laboratory pretreatment and labeled-nitrate
    experiment on field-collected Pinto Basin soil. The prior graph-coverage finding
    F8 and the measured nitrous oxide node-type finding F16 were resolved in their
    respective applied reviews. Gansu supplies an independent experiment on soil in
    place.
```
