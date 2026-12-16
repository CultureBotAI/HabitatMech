# Independent check of TEMPEST pump timing and the soil conductivity baseline

- Review: 20261216T010555Z-tempest-flood-window-independent-readback
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:05:55.989215Z
- Finished UTC: 2026-12-16T01:05:55.989215Z
- Reviewer: codex-gpt-6 (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The archived electrical conductivities and both maxima reproduce. One baseline timestamp fell after the fresh and brackish pumps started. The pump log supports a narrow timing correction.

## Scope And Provenance

Two new graph edges for the June 2022 field event in coastal Maryland forest soil, with prior Hopple content and unrelated history checked for preservation.

Selection: The coastal soil field record and its own open TEMPEST support finding at exact local commit 34926c9c681fc70dc50b467a201e721250dfd4f7.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 34926c9c681fc70dc50b467a201e721250dfd4f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b7fb94216a | data/habitats/terrestrial/coastal_soil.yaml | generated | coastal soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Source data and both clocks | passed | True | habitatmech:GOLD.b7fb94216a | Recalculated three plot series and the two separate pump intervals directly from deposited data and the supplementary log. Each treatment peak was identical under both definitions; its baseline changed slightly. |
| History and source preservation | passed | True | habitatmech:GOLD.b7fb94216a | Traced all canonical findings including ignored paths. The earlier field-monolith finding remains resolved. The timing review follows only the TEMPEST support finding. |
| Record and overlay scope | passed | True | habitatmech:GOLD.b7fb94216a | Validated the record and corrected candidate. The native candidate reproduced all path assignments and 3,217 unaffected records. |

## Scientific And Domain Assessments

### Bulk soil conductivity at 15 cm

evidence: supported. Targets: habitatmech:GOLD.b7fb94216a.

All four reported absolute values reproduce from the deposited series. The larger rise in the brackish-water plot is a within-event field observation at one site. Both maxima appear within the analytical and physical flooding intervals.

### Baseline wording and pump runtime

completeness: concern. Targets: habitatmech:GOLD.b7fb94216a.

The applied graph represents the nine-hour analysis bin as the physical flood and labels the baseline as fully before flooding. The pump log identifies a small but concrete overlap with water application.

## Findings

### F1: Timing of the TEMPEST coastal-soil conductivity comparison

minor / open / confirmed; issue key: gold-b7fb94216a-tempest-bulk-soil-conductivity.

The water application began before the common disturbance bin in each plot. Specify the analysis window and the pump timing while retaining the directly supported measurements and their units.

## Recommended Actions And Acceptance Checks

### ACT1

Revise the two TEMPEST node descriptions and the two response evidence notes to identify the analytical bin and actual pumping intervals. Preserve graph identity, the prior Hopple result and history.

- Check Table S1 against the bin definition and reproduce each baseline and maximum.
- Require unchanged prior graph and event bytes, a native correction event, one history and one exact forced canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coastal_soil.yaml; Source hierarchy, graphs, histories and targets at 34926c9c681fc70dc50b467a201e721250dfd4f7 | supports | The GOLD coastal soil source denotes the material bordering the sea. The Maryland example sampled upland forest soil at 15 cm. The earlier Hopple graph concerns an unpartitioned carbon dioxide flux after soil-monolith relocation at Muddy Creek. |
| E2 | reviews/structured/20261216T005451Z-tempest-coastal-soil-field-conductivity/review.yaml; 20261216T005451Z-tempest-coastal-soil-field-conductivity/F1 | supports | The target-specific predecessor requests a supported in-place conductivity comparison with timing, baseline, peak, plot replication and prior-event retention accounted for. |
| E3 | https://doi.org/10.1371/journal.pone.0323584; Site description and Flood manipulation, pp. 4–5; Ecosystem-level analysis and Statistics, p. 7; Results, Figures 2 and 4. | supports | At the Maryland site, freshwater, brackish estuary water and an unflooded comparison each occupied one 2,000 m² plot. Thirty-six positions per plot included a 15 cm sensor. After outlier screening and short-gap interpolation, the authors aggregated sensors at each timestamp within each plot. The published bins designate 05:30–14:30 EST on June 22 as the disturbance. |
| E4 | https://doi.org/10.1371/journal.pone.0323584.s001; Original water-application log, Table S1, TEMPEST I row, June 22, 2022. | supports | Table S1 uses EDT. The freshwater pump supplied 262,992 L from 06:07 to 16:00 EDT. The brackish-water pump supplied 266,832 L from 06:05 to 15:38 EDT. The common analysis window began at 06:30 EDT and ended at 15:30 EDT. The 05:15 EST sample in the preceding interval was recorded after both pumps started. |
| E5 | https://doi.org/10.15485/2999515; ESS-DIVE hydrological_teros.csv, datetime_est, ec_uscm, depth = 15 and filled; June 20–22, 2022. | supports | Each 48-hour baseline comprised 192 successive 15-minute plot values. Freshwater had 8 filled entries, mean 82.24384625 µS/cm and a maximum of 120.3055 at 13:30 EST within the analysis window. Brackish water had 6 filled entries, mean 49.229885625 and maximum 1,916.5 at 14:15 EST. Both peak rows are unfilled. The corresponding unflooded series had a baseline of 105.63068 and maximum of 102.9428 µS/cm. |
| E6 | https://doi.org/10.15485/2999515; hydrological_teros_dd.csv, column descriptions; archive version ess-dive-f085af8a9f0bc47-20260514T175008753. | supports | The archive labels its timestamps EST, depth in centimeters and soil electrical conductivity in µS/cm. A flag identifies a gap-filled estimate. These are plot-level readings. They do not describe nutrient concentration or individual probe uncertainty. |
| E7 | https://doi.org/10.1371/journal.pone.0323584.s003; Supplementary Figure S2, top panel. | supports | The plotted 15 cm soil series rises to roughly 1,900 µS/cm in the brackish plot, with a much smaller increase in the freshwater plot; groundwater occupies a separate panel. Reconstructed plot increases are approximately 46.3% and 3,793%, while the Results reports about 40% and 2,700%. Using the actual pump windows yields 46.2% and 3,792.4%. |

## Limits And Additional Notes

- The experiment had one plot for each treatment and one unflooded plot. Grid positions and times are within-plot observations. The conductivity sensor responds to water content and dissolved ions.
- The two published percentage changes cannot be reproduced exactly with the deposited 15 cm series and stated baseline. Absolute conductivity and the event-associated direction are supported. The archive’s plot aggregates do not allow reconstruction of individual probe uncertainty.
- Hopple’s earlier field comparison and its resolved scientific finding are preserved. The present disposition is limited to TEMPEST.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T010555Z-tempest-flood-window-independent-readback
kind: record
repository: CultureBotAI/HabitatMech
title: Independent check of TEMPEST pump timing and the soil conductivity baseline
started_at: '2026-12-16T01:05:55.989215Z'
finished_at: '2026-12-16T01:05:55.989215Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: independent
  independence_basis: Independently inspected the original paper, its pump log, the
    15 cm plot archive and native source. Recomputed the values for both time definitions.
    The original graph and proposal were prepared by another worker.
skill: .claude/skills/review-yaml-record/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The archived electrical conductivities and both maxima reproduce. One baseline
  timestamp fell after the fresh and brackish pumps started. The pump log supports
  a narrow timing correction.
source:
  git_revision: 34926c9c681fc70dc50b467a201e721250dfd4f7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/coastal_soil.yaml
    sha256: d33b3b48069db8ccdc668d511e5261d85c984bbcdee366e0b32242f8eb8ea01a
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/coastal_soil.yaml
    sha256: 629f8f566a9ad9cd81c3afbc5df59ba5b80bda9a3e8becb4733d18877a9d3b32
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: history/other/coastal_soil/2026-12-16T005819Z-codex-gpt-6-72ac9e.yaml
    sha256: bbb180c74f31d8e619da4fe7b0b2e96268decb6732c1fe0cf4ead95be068b8d4
    role: context
  - path: reviews/structured/20261211T171254Z-coastal-soil-monolith-efflux/review.yaml
    sha256: d621608fe32f46d319c38084aa87c23782523fd2542169972c256b0e32ca76a4
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261216T005451Z-tempest-coastal-soil-field-conductivity/review.yaml
    sha256: 1b30374d41d5e7124790c16d20928b1711b6841da9eed27c95c18e09770b6bba
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b7fb94216a
  label: coastal soil
  path: data/habitats/terrestrial/coastal_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Coastal soil causal graph overlay
scope:
  description: Two new graph edges for the June 2022 field event in coastal Maryland
    forest soil, with prior Hopple content and unrelated history checked for preservation.
  selection: The coastal soil field record and its own open TEMPEST support finding
    at exact local commit 34926c9c681fc70dc50b467a201e721250dfd4f7.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b7fb94216a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coastal_soil.yaml
  locator: Source hierarchy, graphs, histories and targets at 34926c9c681fc70dc50b467a201e721250dfd4f7
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: The GOLD coastal soil source denotes the material bordering the sea. The
    Maryland example sampled upland forest soil at 15 cm. The earlier Hopple graph
    concerns an unpartitioned carbon dioxide flux after soil-monolith relocation at
    Muddy Creek.
  snapshot_sha256: 629f8f566a9ad9cd81c3afbc5df59ba5b80bda9a3e8becb4733d18877a9d3b32
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261216T005451Z-tempest-coastal-soil-field-conductivity/review.yaml
  locator: 20261216T005451Z-tempest-coastal-soil-field-conductivity/F1
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: The target-specific predecessor requests a supported in-place conductivity
    comparison with timing, baseline, peak, plot replication and prior-event retention
    accounted for.
  snapshot_sha256: 1b30374d41d5e7124790c16d20928b1711b6841da9eed27c95c18e09770b6bba
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0323584
  locator: Site description and Flood manipulation, pp. 4–5; Ecosystem-level analysis
    and Statistics, p. 7; Results, Figures 2 and 4.
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: At the Maryland site, freshwater, brackish estuary water and an unflooded
    comparison each occupied one 2,000 m² plot. Thirty-six positions per plot included
    a 15 cm sensor. After outlier screening and short-gap interpolation, the authors
    aggregated sensors at each timestamp within each plot. The published bins designate
    05:30–14:30 EST on June 22 as the disturbance.
  snapshot_sha256: b635c5a5c2e4adce5071711ed021d38a81ccd9173d8f285230bc36ae9929fc74
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0323584.s001
  locator: Original water-application log, Table S1, TEMPEST I row, June 22, 2022.
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: Table S1 uses EDT. The freshwater pump supplied 262,992 L from 06:07 to
    16:00 EDT. The brackish-water pump supplied 266,832 L from 06:05 to 15:38 EDT.
    The common analysis window began at 06:30 EDT and ended at 15:30 EDT. The 05:15
    EST sample in the preceding interval was recorded after both pumps started.
  snapshot_sha256: 7b33f34028174bf4be6391615bfc0617056b495c3110d75a99c9a05ef7f2eaab
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.15485/2999515
  locator: ESS-DIVE hydrological_teros.csv, datetime_est, ec_uscm, depth = 15 and
    filled; June 20–22, 2022.
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: Each 48-hour baseline comprised 192 successive 15-minute plot values. Freshwater
    had 8 filled entries, mean 82.24384625 µS/cm and a maximum of 120.3055 at 13:30
    EST within the analysis window. Brackish water had 6 filled entries, mean 49.229885625
    and maximum 1,916.5 at 14:15 EST. Both peak rows are unfilled. The corresponding
    unflooded series had a baseline of 105.63068 and maximum of 102.9428 µS/cm.
  snapshot_sha256: 4bd9f28159fea0c83658fc6f5e13c3ef4a06388cffb7983e47b13bab1eb27432
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.15485/2999515
  locator: hydrological_teros_dd.csv, column descriptions; archive version ess-dive-f085af8a9f0bc47-20260514T175008753.
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: The archive labels its timestamps EST, depth in centimeters and soil electrical
    conductivity in µS/cm. A flag identifies a gap-filled estimate. These are plot-level
    readings. They do not describe nutrient concentration or individual probe uncertainty.
  snapshot_sha256: 26340f24ba1d4a77efa857379d660dafd845f1a6c158ad136622d00851c0c54b
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0323584.s003
  locator: Supplementary Figure S2, top panel.
  support: supports
  accessed_at: '2026-12-16T01:05:55.989215Z'
  summary: The plotted 15 cm soil series rises to roughly 1,900 µS/cm in the brackish
    plot, with a much smaller increase in the freshwater plot; groundwater occupies
    a separate panel. Reconstructed plot increases are approximately 46.3% and 3,793%,
    while the Results reports about 40% and 2,700%. Using the actual pump windows
    yields 46.2% and 3,792.4%.
  snapshot_sha256: 3873b873d420955078c95d1f7494817f26238749230808b4b6276d971da992af
checks:
- check_id: C1
  name: Source data and both clocks
  command: python recalculate.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Recalculated three plot series and the two separate pump intervals directly
    from deposited data and the supplementary log. Each treatment peak was identical
    under both definitions; its baseline changed slightly.
- check_id: C2
  name: History and source preservation
  command: python heads.py; compare source and overlay blobs
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Traced all canonical findings including ignored paths. The earlier field-monolith
    finding remains resolved. The timing review follows only the TEMPEST support finding.
- check_id: C3
  name: Record and overlay scope
  command: just validate; just validate-causal; just validate-strict; native corpus
    comparison
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Validated the record and corrected candidate. The native candidate reproduced
    all path assignments and 3,217 unaffected records.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk soil conductivity at 15 cm
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  - E7
  summary: All four reported absolute values reproduce from the deposited series.
    The larger rise in the brackish-water plot is a within-event field observation
    at one site. Both maxima appear within the analytical and physical flooding intervals.
- assessment_id: A2
  area: completeness
  topic: Baseline wording and pump runtime
  outcome: concern
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: The applied graph represents the nine-hour analysis bin as the physical
    flood and labels the baseline as fully before flooding. The pump log identifies
    a small but concrete overlap with water application.
findings:
- finding_id: F1
  issue_key: gold-b7fb94216a-tempest-bulk-soil-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Timing of the TEMPEST coastal-soil conductivity comparison
  description: The water application began before the common disturbance bin in each
    plot. Specify the analysis window and the pump timing while retaining the directly
    supported measurements and their units.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Coastal soil causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261216T005451Z-tempest-coastal-soil-field-conductivity
    finding_id: F1
actions:
- action_id: ACT1
  description: Revise the two TEMPEST node descriptions and the two response evidence
    notes to identify the analytical bin and actual pumping intervals. Preserve graph
    identity, the prior Hopple result and history.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Coastal soil causal graph overlay
  acceptance_checks:
  - Check Table S1 against the bin definition and reproduce each baseline and maximum.
  - Require unchanged prior graph and event bytes, a native correction event, one
    history and one exact forced canary.
limitations:
- The experiment had one plot for each treatment and one unflooded plot. Grid positions
  and times are within-plot observations. The conductivity sensor responds to water
  content and dissolved ions.
- The two published percentage changes cannot be reproduced exactly with the deposited
  15 cm series and stated baseline. Absolute conductivity and the event-associated
  direction are supported. The archive’s plot aggregates do not allow reconstruction
  of individual probe uncertainty.
- Hopple’s earlier field comparison and its resolved scientific finding are preserved.
  The present disposition is limited to TEMPEST.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T005451Z-tempest-coastal-soil-field-conductivity
  relationship: Exact scoped TEMPEST predecessor.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Separate previous coastal monolith disposition; its head remains unchanged.
```
