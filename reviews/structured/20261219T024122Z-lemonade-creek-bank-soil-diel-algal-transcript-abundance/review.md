# Diel changes in relative red algal transcript abundance in soil bordering Lemonade Creek

- Review: 20261219T024122Z-lemonade-creek-bank-soil-diel-algal-transcript-abundance
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:39:58.863226Z
- Finished UTC: 2026-12-19T02:41:22.048281Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A one-day field series in the surface algal layer of soil beside a Yellowstone thermal runoff channel showed greater relative accumulation of Cyanidioschyzon merolae nuclear transcripts at midday than sunrise. Galdieria yellowstonensis had a different daily pattern in the same soil. The measurements quantify relative RNA signals in a mixed community.

## Scope And Provenance

The authors explicitly sampled the upper approximately 0.5 cm of soil bordering Lemonade Creek, separately from the submerged rock biofilm and the endolithic habitat. The sampled layer was green with algae. This field setting is an independent instance of thermal spring runoff channel adjacent soil. One uncontrolled daylight-to-darkness sequence. Light exposure, temperature or other covariates were not independently assigned. Community and per-cell expression changes can both alter relative transcript abundances. These measurements cannot establish absolute cellular transcription or photosynthetic carbon flux.

Selection: The authors explicitly sampled the upper approximately 0.5 cm of soil bordering Lemonade Creek, separately from the submerged rock biofilm and the endolithic habitat. The sampled layer was green with algae. This field setting is an independent instance of thermal spring runoff channel adjacent soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base de8e6b7cd75d273e2c0ffc3d3f2c4aae5b24f17e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.245555f695 | data/habitats/aquatic/adjacent_soil.yaml | generated | thermal spring runoff channel adjacent soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |

## Scientific And Domain Assessments

### Diel changes in relative red algal transcript abundance in soil bordering Lemonade Creek

evidence: supported. Targets: habitatmech:GOLD.245555f695.

Supplementary Methods and Figure 1A. The authors sampled the upper approximately 0.5 cm of soil bordering the thermal runoff channel at Lemonade Creek. Soil temperature was 32 °C and soil pH was 2.1 during sampling. Submerged biofilm and endolithic material were sampled separately. Main and supplementary Methods. Four soil replicates were collected at each of 07:30, 12:50, 16:50 and 19:25 on 10 October 2021. The study followed one field day at one site. The Figure 2C/D caption describes four replicates for its expression series. Figure 2C and Results. Between 07:30 and 12:50, the authors reported significantly increased relative abundance for 93% of C. merolae nuclear genes in the bank-soil poly(A) RNA libraries (adjusted P &lt; 0.05). This is a fraction of genes classified in that comparison. The average normalized signal then dipped at 16:50 and rose at 19:25. Supplementary Table S2, row 3. In time order from sunrise to darkness the arithmetic mean sample shares mapping to the C. merolae nuclear reference were 34.74%, 62.13%, 56.60% and 62.62%, using the four soil libraries at each time. Percentages are relative within the community poly(A) libraries. These summaries use all tabulated samples; Figure 2A cites three replicates per time. Supplementary Table S2, row 6. At the same four times the mean sample shares mapping to the G. yellowstonensis nuclear reference were 30.55%, 20.66%, 17.85% and 19.92% across four soil libraries per time. Its relative representation was lowest at 16:50. The paper supplies no test of these four recalculated means. Figure S9 and Results on the targeted group of cell-cycle and metabolic transcripts. The clear day-versus-night patterns described for the submerged creek biofilm were not evident in the bank-soil samples. The authors distinguish this targeted comparison from the broader nuclear transcript signal and discuss changing community composition as a possible contributor.

## Findings

### F1: The retained soil metabolite graph lacks a direct microbial field response

minor / open / confirmed; issue key: lemonade-creek-bank-soil-diel-algal-transcript-abundance.

The existing metabolite features lack source-organism attribution. The same field collections have a separate taxonomically assigned RNA series which is not represented by the polar metabolite outcomes.

## Recommended Actions And Acceptance Checks

### ACT1

Add directly measured diel RNA observations in field bank soil.

- Preserve the four time points, library denominators and gene fraction.
- Keep one-day field association and heatmap, bar plot and table sample counts distinct.
- Retain the earlier field metabolite graph, source identity and prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.245555f695; Native thermal-runoff bank soil. | supports | The authors explicitly sampled the upper approximately 0.5 cm of soil bordering Lemonade Creek, separately from the submerged rock biofilm and the endolithic habitat. The sampled layer was green with algae. This field setting is an independent instance of thermal spring runoff channel adjacent soil. |
| E2 | DOI:10.1093/ismeco/ycae151; Original Results, Metatranscriptomics, Fig. 2A–D and Discussion. | supports | A one-day field series in the surface algal layer of soil beside a Yellowstone thermal runoff channel showed greater relative accumulation of Cyanidioschyzon merolae nuclear transcripts at midday than sunrise. Galdieria yellowstonensis had a different daily pattern in the same soil. The measurements quantify relative RNA signals in a mixed community. |
| E3 | DOI:10.1093/ismeco/ycae151; Table S2, MAG rows 3 and 6, soil sample columns P:AE. | supports | Supplementary Table S2, row 3. In time order from sunrise to darkness the arithmetic mean sample shares mapping to the C. merolae nuclear reference were 34.74%, 62.13%, 56.60% and 62.62%, using the four soil libraries at each time. Percentages are relative within the community poly(A) libraries. These summaries use all tabulated samples; Figure 2A cites three replicates per time. Supplementary Table S2, row 6. At the same four times the mean sample shares mapping to the G. yellowstonensis nuclear reference were 30.55%, 20.66%, 17.85% and 19.92% across four soil libraries per time. Its relative representation was lowest at 16:50. The paper supplies no test of these four recalculated means. |
| E4 | DOI:10.1093/ismeco/ycae151; Supplementary sample acquisition Methods and Fig. S9. | supports | Four field collections at each of four times on 10 October 2021 at one thermal runoff. Sampling began at 07:30, 12:50, 16:50 and 19:25. The supplementary soil libraries tabulate four replicates per time. The Fig. 2C/D heatmaps and average traces cite four replicates, while the Fig. 2A/B composition bars cite three. Soil temperature and pH were reported stable at 32 °C and 2.1. |
| E5 | reviews/structured/20261217T073311Z-lemonade-creek-runoff-bank-soil-diel/review.yaml; Prior assessment of the same original field collection. | supports | The earlier graph retained community metabolite abundances. The present graph concerns algal RNA. Both describe the same field day. |

## Limits And Additional Notes

- One uncontrolled daylight-to-darkness sequence. Light exposure, temperature or other covariates were not independently assigned. Community and per-cell expression changes can both alter relative transcript abundances. These measurements cannot establish absolute cellular transcription or photosynthetic carbon flux.
- Four field collections at each of four times on 10 October 2021 at one thermal runoff. Sampling began at 07:30, 12:50, 16:50 and 19:25. The supplementary soil libraries tabulate four replicates per time. The Fig. 2C/D heatmaps and average traces cite four replicates, while the Fig. 2A/B composition bars cite three. Soil temperature and pH were reported stable at 32 °C and 2.1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T024122Z-lemonade-creek-bank-soil-diel-algal-transcript-abundance
kind: record
repository: CultureBotAI/HabitatMech
title: Diel changes in relative red algal transcript abundance in soil bordering Lemonade
  Creek
started_at: '2026-12-19T02:39:58.863226Z'
finished_at: '2026-12-19T02:41:22.048281Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently verified the original nuclear-gene
    contrast and the four field time means from the MAG columns in Table S2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A one-day field series in the surface algal layer of soil beside a Yellowstone
  thermal runoff channel showed greater relative accumulation of Cyanidioschyzon merolae
  nuclear transcripts at midday than sunrise. Galdieria yellowstonensis had a different
  daily pattern in the same soil. The measurements quantify relative RNA signals in
  a mixed community.
source:
  git_revision: de8e6b7cd75d273e2c0ffc3d3f2c4aae5b24f17e
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/adjacent_soil.yaml
    sha256: dea5e7b581ce344734eedc9e0aa6eaab4692072258e2bd2c5823921860e96bde
    role: target
  - path: reviews/structured/20261217T073311Z-lemonade-creek-runoff-bank-soil-diel/review.yaml
    sha256: 7e72808075e3762373fcaa632e3b62d954850560442fe7e06937da7561c4bbae
    role: context
targets:
- target_id: habitatmech:GOLD.245555f695
  label: thermal spring runoff channel adjacent soil
  path: data/habitats/aquatic/adjacent_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
scope:
  description: The authors explicitly sampled the upper approximately 0.5 cm of soil
    bordering Lemonade Creek, separately from the submerged rock biofilm and the endolithic
    habitat. The sampled layer was green with algae. This field setting is an independent
    instance of thermal spring runoff channel adjacent soil. One uncontrolled daylight-to-darkness
    sequence. Light exposure, temperature or other covariates were not independently
    assigned. Community and per-cell expression changes can both alter relative transcript
    abundances. These measurements cannot establish absolute cellular transcription
    or photosynthetic carbon flux.
  selection: The authors explicitly sampled the upper approximately 0.5 cm of soil
    bordering Lemonade Creek, separately from the submerged rock biofilm and the endolithic
    habitat. The sampled layer was green with algae. This field setting is an independent
    instance of thermal spring runoff channel adjacent soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.245555f695
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.245555f695
  locator: Native thermal-runoff bank soil.
  summary: The authors explicitly sampled the upper approximately 0.5 cm of soil bordering
    Lemonade Creek, separately from the submerged rock biofilm and the endolithic
    habitat. The sampled layer was green with algae. This field setting is an independent
    instance of thermal spring runoff channel adjacent soil.
  snapshot_sha256: dea5e7b581ce344734eedc9e0aa6eaab4692072258e2bd2c5823921860e96bde
  accessed_at: '2026-12-19T02:41:22.048281Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1093/ismeco/ycae151
  locator: Original Results, Metatranscriptomics, Fig. 2A–D and Discussion.
  summary: A one-day field series in the surface algal layer of soil beside a Yellowstone
    thermal runoff channel showed greater relative accumulation of Cyanidioschyzon
    merolae nuclear transcripts at midday than sunrise. Galdieria yellowstonensis
    had a different daily pattern in the same soil. The measurements quantify relative
    RNA signals in a mixed community.
  snapshot_sha256: 8bb69714e2d065d1034c9fe4e46bf3b699622eb5851fdb3b609707a7f74817c5
  accessed_at: '2026-12-19T02:41:22.048281Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1093/ismeco/ycae151
  locator: Table S2, MAG rows 3 and 6, soil sample columns P:AE.
  summary: Supplementary Table S2, row 3. In time order from sunrise to darkness the
    arithmetic mean sample shares mapping to the C. merolae nuclear reference were
    34.74%, 62.13%, 56.60% and 62.62%, using the four soil libraries at each time.
    Percentages are relative within the community poly(A) libraries. These summaries
    use all tabulated samples; Figure 2A cites three replicates per time. Supplementary
    Table S2, row 6. At the same four times the mean sample shares mapping to the
    G. yellowstonensis nuclear reference were 30.55%, 20.66%, 17.85% and 19.92% across
    four soil libraries per time. Its relative representation was lowest at 16:50.
    The paper supplies no test of these four recalculated means.
  snapshot_sha256: 5855464519dc6e1d028ede9e7296d280eb5eb3efb4ce21c0f315126f459cf162
  accessed_at: '2026-12-19T02:41:22.048281Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1093/ismeco/ycae151
  locator: Supplementary sample acquisition Methods and Fig. S9.
  summary: Four field collections at each of four times on 10 October 2021 at one
    thermal runoff. Sampling began at 07:30, 12:50, 16:50 and 19:25. The supplementary
    soil libraries tabulate four replicates per time. The Fig. 2C/D heatmaps and average
    traces cite four replicates, while the Fig. 2A/B composition bars cite three.
    Soil temperature and pH were reported stable at 32 °C and 2.1.
  snapshot_sha256: 560a7747b8f7720f47d7281d21db4c0460b84f039b0092502aa2155fdadbe58d
  accessed_at: '2026-12-19T02:41:22.048281Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261217T073311Z-lemonade-creek-runoff-bank-soil-diel/review.yaml
  locator: Prior assessment of the same original field collection.
  summary: The earlier graph retained community metabolite abundances. The present
    graph concerns algal RNA. Both describe the same field day.
  snapshot_sha256: 7e72808075e3762373fcaa632e3b62d954850560442fe7e06937da7561c4bbae
  accessed_at: '2026-12-19T02:41:22.048281Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/lemonade-creek-bank-soil-diel-algal-transcript-abundance/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/lemonade-creek-bank-soil-diel-algal-transcript-abundance/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/lemonade-creek-bank-soil-diel-algal-transcript-abundance/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Diel changes in relative red algal transcript abundance in soil bordering
    Lemonade Creek
  outcome: supported
  summary: Supplementary Methods and Figure 1A. The authors sampled the upper approximately
    0.5 cm of soil bordering the thermal runoff channel at Lemonade Creek. Soil temperature
    was 32 °C and soil pH was 2.1 during sampling. Submerged biofilm and endolithic
    material were sampled separately. Main and supplementary Methods. Four soil replicates
    were collected at each of 07:30, 12:50, 16:50 and 19:25 on 10 October 2021. The
    study followed one field day at one site. The Figure 2C/D caption describes four
    replicates for its expression series. Figure 2C and Results. Between 07:30 and
    12:50, the authors reported significantly increased relative abundance for 93%
    of C. merolae nuclear genes in the bank-soil poly(A) RNA libraries (adjusted P
    < 0.05). This is a fraction of genes classified in that comparison. The average
    normalized signal then dipped at 16:50 and rose at 19:25. Supplementary Table
    S2, row 3. In time order from sunrise to darkness the arithmetic mean sample shares
    mapping to the C. merolae nuclear reference were 34.74%, 62.13%, 56.60% and 62.62%,
    using the four soil libraries at each time. Percentages are relative within the
    community poly(A) libraries. These summaries use all tabulated samples; Figure
    2A cites three replicates per time. Supplementary Table S2, row 6. At the same
    four times the mean sample shares mapping to the G. yellowstonensis nuclear reference
    were 30.55%, 20.66%, 17.85% and 19.92% across four soil libraries per time. Its
    relative representation was lowest at 16:50. The paper supplies no test of these
    four recalculated means. Figure S9 and Results on the targeted group of cell-cycle
    and metabolic transcripts. The clear day-versus-night patterns described for the
    submerged creek biofilm were not evident in the bank-soil samples. The authors
    distinguish this targeted comparison from the broader nuclear transcript signal
    and discuss changing community composition as a possible contributor.
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: lemonade-creek-bank-soil-diel-algal-transcript-abundance
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The retained soil metabolite graph lacks a direct microbial field response
  description: The existing metabolite features lack source-organism attribution.
    The same field collections have a separate taxonomically assigned RNA series which
    is not represented by the polar metabolite outcomes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add directly measured diel RNA observations in field bank soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four time points, library denominators and gene fraction.
  - Keep one-day field association and heatmap, bar plot and table sample counts distinct.
  - Retain the earlier field metabolite graph, source identity and prior history.
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
limitations:
- One uncontrolled daylight-to-darkness sequence. Light exposure, temperature or other
  covariates were not independently assigned. Community and per-cell expression changes
  can both alter relative transcript abundances. These measurements cannot establish
  absolute cellular transcription or photosynthetic carbon flux.
- Four field collections at each of four times on 10 October 2021 at one thermal runoff.
  Sampling began at 07:30, 12:50, 16:50 and 19:25. The supplementary soil libraries
  tabulate four replicates per time. The Fig. 2C/D heatmaps and average traces cite
  four replicates, while the Fig. 2A/B composition bars cite three. Soil temperature
  and pH were reported stable at 32 °C and 2.1.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T073311Z-lemonade-creek-runoff-bank-soil-diel
  relationship: The same field collection previously contributed polar metabolite
    measurements. The present native addition covers the separate community RNA analyses.
```
