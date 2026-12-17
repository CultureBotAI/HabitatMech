# Adding mineral sediment to compost soil changed carbon dioxide release and tomato growth

- Review: 20261217T064540Z-new-york-compost-soil-sediment-amendment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:43:53.634518Z
- Finished UTC: 2026-12-17T06:45:40.115506Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding an equal volume of mineral sediment to constructed compost soil reduced carbon dioxide release per unit dry mass in three tomato-grown media. The treatment increased tomato dry biomass in Big Reuse compost but reduced it in Lower East Side Ecology Center compost.

## Scope And Provenance

Constructed soil made from four municipal composts from New York City, with and without equal volumes of excavated mineral sediment.

Selection: Garcia et al. identify the undiluted and blended compost growing media as constructed soils. Both treatments use the same compost source in each comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f92f63bed49bd9b4bfeabce2f86276964af63405.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005747 | The native validation passed. |
| overlay | passed | True | ENVO:00005747 | The native validation passed. |
| strict | passed | True | ENVO:00005747 | The native validation passed. |

## Scientific And Domain Assessments

### Sediment addition to constructed compost soil and its effects on carbon dioxide release and growth

evidence: supported. Targets: ENVO:00005747.

Garcia and colleagues grew plants in constructed soils from four New York City compost sources. They compared each undiluted compost with an equal-volume blend of that compost and excavated sediment. The randomized growth-chamber study used ten pots per combination of compost source, sediment treatment and crop, with 240 pots across tomato, pepper and kale. After the eight-week trial, the investigators measured carbon dioxide release in short laboratory incubations of growing media. For tomato-grown media, adding sediment reduced release per gram of dry medium for Big Reuse (P &lt; 0.0001), New York City Department of Sanitation (P = 0.001) and Lower East Side Ecology Center compost (P = 0.014). Three randomly selected samples per growing-medium combination were assayed. In Big Reuse compost, mixing in sediment raised tomato aboveground dry biomass by 98% relative to undiluted compost (P = 0.0004). Biomass was measured at the eight-week harvest. With Lower East Side Ecology Center compost, the same sediment treatment lowered tomato aboveground dry biomass by 29% (P = 0.0049). The interaction between compost source and mixing was significant for tomato biomass (P = 0.0002).

## Findings

### F1: Mineral sediment reduced postharvest carbon dioxide release in three tomato media and had opposite growth effects in two composts

minor / open / confirmed; issue key: new-york-compost-soil-sediment-amendment.

Garcia and colleagues grew plants in constructed soils from four New York City compost sources. They compared each undiluted compost with an equal-volume blend of that compost and excavated sediment. The randomized growth-chamber study used ten pots per combination of compost source, sediment treatment and crop, with 240 pots across tomato, pepper and kale. After the eight-week trial, the investigators measured carbon dioxide release in short laboratory incubations of growing media. For tomato-grown media, adding sediment reduced release per gram of dry medium for Big Reuse (P &lt; 0.0001), New York City Department of Sanitation (P = 0.001) and Lower East Side Ecology Center compost (P = 0.014). Three randomly selected samples per growing-medium combination were assayed. In Big Reuse compost, mixing in sediment raised tomato aboveground dry biomass by 98% relative to undiluted compost (P = 0.0004). Biomass was measured at the eight-week harvest. With Lower East Side Ecology Center compost, the same sediment treatment lowered tomato aboveground dry biomass by 29% (P = 0.0049). The interaction between compost source and mixing was significant for tomato biomass (P = 0.0002).

## Recommended Actions And Acceptance Checks

### ACT1

Capture the treatment and its source-dependent soil and plant responses.

- Keep the biomass comparisons specific to the compost source, 50:50 volume treatment and tomato crop.
- Separate the postharvest short-incubation response per dry mass of growing medium from carbon flux of the crop or the field.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; Native identity and source attestation | supports | Garcia et al. identify the undiluted and blended compost growing media as constructed soils. Both treatments use the same compost source in each comparison. |
| E2 | https://doi.org/10.1093/jue/juad016; Abstract and main growth-chamber methods, four source composts and trial design | supports | Garcia and colleagues grew plants in constructed soils from four New York City compost sources. They compared each undiluted compost with an equal-volume blend of that compost and excavated sediment. The randomized growth-chamber study used ten pots per combination of compost source, sediment treatment and crop, with 240 pots across tomato, pepper and kale. |
| E3 | https://doi.org/10.1093/jue/juad016; Methods, postharvest CO₂ assay, and Results, Figure 1, tomato media | supports | After the eight-week trial, the investigators measured carbon dioxide release in short laboratory incubations of growing media. For tomato-grown media, adding sediment reduced release per gram of dry medium for Big Reuse (P &lt; 0.0001), New York City Department of Sanitation (P = 0.001) and Lower East Side Ecology Center compost (P = 0.014). Three randomly selected samples per growing-medium combination were assayed. |
| E4 | https://doi.org/10.1093/jue/juad016; Abstract and Results, Figure 3B, Big Reuse tomato biomass | supports | In Big Reuse compost, mixing in sediment raised tomato aboveground dry biomass by 98% relative to undiluted compost (P = 0.0004). Biomass was measured at the eight-week harvest. |
| E5 | https://doi.org/10.1093/jue/juad016; Abstract and Results, Figure 3B, Lower East Side tomato biomass | supports | With Lower East Side Ecology Center compost, the same sediment treatment lowered tomato aboveground dry biomass by 29% (P = 0.0049). The interaction between compost source and mixing was significant for tomato biomass (P = 0.0002). |

## Limits And Additional Notes

- Respiration was normalized to dry mass of the whole growing medium. Adding sediment changes the amount of compost per unit of total dry mass.
- The opposite tomato biomass responses apply to the named composts. The experiment did not measure long-term field carbon storage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T064540Z-new-york-compost-soil-sediment-amendment
kind: record
repository: CultureBotAI/HabitatMech
title: Adding mineral sediment to compost soil changed carbon dioxide release and
  tomato growth
started_at: '2026-12-17T06:43:53.634518Z'
finished_at: '2026-12-17T06:45:40.115506Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original publisher PDF online and checked the primary
    trial, eight-week harvest, postharvest carbon dioxide assay, compost-source interaction,
    Figures 1 and 3 and the percent contrasts in the abstract. The retained extraction
    records the source and measurement basis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding an equal volume of mineral sediment to constructed compost soil reduced
  carbon dioxide release per unit dry mass in three tomato-grown media. The treatment
  increased tomato dry biomass in Big Reuse compost but reduced it in Lower East Side
  Ecology Center compost.
source:
  git_revision: f92f63bed49bd9b4bfeabce2f86276964af63405
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 1f175499c12ca20716c7962ed949550282073cbb3433c188bda38617677922a6
    role: target
  - path: reviews/structured/20261215T213220Z-homecourt-compost-soil-horizon-ph/review.yaml
    sha256: 094fd9e0ad06bff3371522c7b0b90524df454547bec73593781caf543b45dc50
    role: context
targets:
- target_id: ENVO:00005747
  label: compost soil
  path: data/habitats/terrestrial/compost_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
scope:
  description: Constructed soil made from four municipal composts from New York City,
    with and without equal volumes of excavated mineral sediment.
  selection: Garcia et al. identify the undiluted and blended compost growing media
    as constructed soils. Both treatments use the same compost source in each comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml
  locator: Native identity and source attestation
  summary: Garcia et al. identify the undiluted and blended compost growing media
    as constructed soils. Both treatments use the same compost source in each comparison.
  snapshot_sha256: 1f175499c12ca20716c7962ed949550282073cbb3433c188bda38617677922a6
  accessed_at: '2026-12-17T06:45:40.115506Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/jue/juad016
  locator: Abstract and main growth-chamber methods, four source composts and trial
    design
  summary: Garcia and colleagues grew plants in constructed soils from four New York
    City compost sources. They compared each undiluted compost with an equal-volume
    blend of that compost and excavated sediment. The randomized growth-chamber study
    used ten pots per combination of compost source, sediment treatment and crop,
    with 240 pots across tomato, pepper and kale.
  snapshot_sha256: 78c5bed3e41eaa2b437b8e8d15fe24bef680747f3211fb264e2e0fce20dbe704
  accessed_at: '2026-12-17T06:45:40.115506Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/jue/juad016
  locator: Methods, postharvest CO₂ assay, and Results, Figure 1, tomato media
  summary: After the eight-week trial, the investigators measured carbon dioxide release
    in short laboratory incubations of growing media. For tomato-grown media, adding
    sediment reduced release per gram of dry medium for Big Reuse (P < 0.0001), New
    York City Department of Sanitation (P = 0.001) and Lower East Side Ecology Center
    compost (P = 0.014). Three randomly selected samples per growing-medium combination
    were assayed.
  snapshot_sha256: 78c5bed3e41eaa2b437b8e8d15fe24bef680747f3211fb264e2e0fce20dbe704
  accessed_at: '2026-12-17T06:45:40.115506Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/jue/juad016
  locator: Abstract and Results, Figure 3B, Big Reuse tomato biomass
  summary: In Big Reuse compost, mixing in sediment raised tomato aboveground dry
    biomass by 98% relative to undiluted compost (P = 0.0004). Biomass was measured
    at the eight-week harvest.
  snapshot_sha256: 78c5bed3e41eaa2b437b8e8d15fe24bef680747f3211fb264e2e0fce20dbe704
  accessed_at: '2026-12-17T06:45:40.115506Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/jue/juad016
  locator: Abstract and Results, Figure 3B, Lower East Side tomato biomass
  summary: With Lower East Side Ecology Center compost, the same sediment treatment
    lowered tomato aboveground dry biomass by 29% (P = 0.0049). The interaction between
    compost source and mixing was significant for tomato biomass (P = 0.0002).
  snapshot_sha256: 78c5bed3e41eaa2b437b8e8d15fe24bef680747f3211fb264e2e0fce20dbe704
  accessed_at: '2026-12-17T06:45:40.115506Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/compost_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/new-york-compost-soil-sediment-amendment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/new-york-compost-soil-sediment-amendment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/new-york-compost-soil-sediment-amendment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Sediment addition to constructed compost soil and its effects on carbon dioxide
    release and growth
  outcome: supported
  summary: Garcia and colleagues grew plants in constructed soils from four New York
    City compost sources. They compared each undiluted compost with an equal-volume
    blend of that compost and excavated sediment. The randomized growth-chamber study
    used ten pots per combination of compost source, sediment treatment and crop,
    with 240 pots across tomato, pepper and kale. After the eight-week trial, the
    investigators measured carbon dioxide release in short laboratory incubations
    of growing media. For tomato-grown media, adding sediment reduced release per
    gram of dry medium for Big Reuse (P < 0.0001), New York City Department of Sanitation
    (P = 0.001) and Lower East Side Ecology Center compost (P = 0.014). Three randomly
    selected samples per growing-medium combination were assayed. In Big Reuse compost,
    mixing in sediment raised tomato aboveground dry biomass by 98% relative to undiluted
    compost (P = 0.0004). Biomass was measured at the eight-week harvest. With Lower
    East Side Ecology Center compost, the same sediment treatment lowered tomato aboveground
    dry biomass by 29% (P = 0.0049). The interaction between compost source and mixing
    was significant for tomato biomass (P = 0.0002).
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: new-york-compost-soil-sediment-amendment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mineral sediment reduced postharvest carbon dioxide release in three tomato
    media and had opposite growth effects in two composts
  description: Garcia and colleagues grew plants in constructed soils from four New
    York City compost sources. They compared each undiluted compost with an equal-volume
    blend of that compost and excavated sediment. The randomized growth-chamber study
    used ten pots per combination of compost source, sediment treatment and crop,
    with 240 pots across tomato, pepper and kale. After the eight-week trial, the
    investigators measured carbon dioxide release in short laboratory incubations
    of growing media. For tomato-grown media, adding sediment reduced release per
    gram of dry medium for Big Reuse (P < 0.0001), New York City Department of Sanitation
    (P = 0.001) and Lower East Side Ecology Center compost (P = 0.014). Three randomly
    selected samples per growing-medium combination were assayed. In Big Reuse compost,
    mixing in sediment raised tomato aboveground dry biomass by 98% relative to undiluted
    compost (P = 0.0004). Biomass was measured at the eight-week harvest. With Lower
    East Side Ecology Center compost, the same sediment treatment lowered tomato aboveground
    dry biomass by 29% (P = 0.0049). The interaction between compost source and mixing
    was significant for tomato biomass (P = 0.0002).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Capture the treatment and its source-dependent soil and plant responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the biomass comparisons specific to the compost source, 50:50 volume treatment
    and tomato crop.
  - Separate the postharvest short-incubation response per dry mass of growing medium
    from carbon flux of the crop or the field.
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
limitations:
- Respiration was normalized to dry mass of the whole growing medium. Adding sediment
  changes the amount of compost per unit of total dry mass.
- The opposite tomato biomass responses apply to the named composts. The experiment
  did not measure long-term field carbon storage.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T213220Z-homecourt-compost-soil-horizon-ph
  relationship: The Homécourt graph describes field pH in developing compost-derived
    soils. This randomized trial measures consequences of adding mineral sediment
    to compost soil.
```
