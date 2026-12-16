# Bulk soil conductivity during experimental flooding of a Chesapeake Bay coastal forest

- Review: 20261216T005451Z-tempest-coastal-soil-field-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:49:45.030867Z
- Finished UTC: 2026-12-16T00:54:51.862504Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On June 22, 2022, soil conductivity rose during experimental flooding in two Maryland coastal forest plots. In archived measurements at 15 cm, the freshwater plot went from a pre-event mean of 82.24 to a maximum of 120.31 µS/cm. The brackish-water plot went from 49.23 to 1,916.50 µS/cm.

## Scope And Provenance

Bulk electrical conductivity of coastal forest soil under the first TEMPEST brackish-water flooding event and concurrent freshwater flooding.

Selection: A directly measured material property at a coastal upland site, grounded in a distinct whole-plot experiment with an author-deposited field time series.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b7fb94216a | data/habitats/terrestrial/coastal_soil.yaml | generated | coastal soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | habitatmech:GOLD.b7fb94216a | Current record passed native validation. |
| Proposed graph | passed | True | habitatmech:GOLD.b7fb94216a | Both study graphs passed the native overlay check. |
| Projected record | passed | True | habitatmech:GOLD.b7fb94216a | Strict record validation found zero errors. |
| Full native projection | passed | True | habitatmech:GOLD.b7fb94216a | Exactly one of 3,218 owner documents differs, retaining its original graph and historical events. All assigned paths agree. |
| Independent recomputation | passed | True | habitatmech:GOLD.b7fb94216a | Verified consecutive 15-minute timestamps, EC units and field values, the two pre-event means and in-event maxima against the deposited 15 cm field series. |

## Scientific And Domain Assessments

### Terrestrial soil at the monitoring depth

identity: supported. Targets: habitatmech:GOLD.b7fb94216a.

Buried sensors measured electrical conductivity in coastal upland fine sandy loams or sandy loams. The GOLD path names the material through its terrestrial soil parent; the experimental plots are independent of the source inventory.

### Early event and directly measured conductivity

evidence: supported. Targets: habitatmech:GOLD.b7fb94216a.

Each plot received one treatment. Comparable measurements bracket the nine-hour disturbance. The 15 cm sensor series is independent of the input water and well concentrations. The study had no independent plot replication within a treatment.

### New experiment and direct unit checks

completeness: supported. Targets: habitatmech:GOLD.b7fb94216a.

The earlier Hopple field transplant is preserved. The original authors report a strong conductivity response in both TEMPEST plots. Using the supplied field series with a 48-hour baseline yields approximately 46% and 3,793% increases. Preserve the directly verifiable electrical units and timings.

## Findings

### F1: Coastal soil lacks the measured TEMPEST flooding response

minor / open / confirmed; issue key: gold-b7fb94216a-tempest-bulk-soil-conductivity.

The existing graph describes carbon dioxide efflux after soil monoliths were moved. An independent whole-plot flooding event at the same research center directly measured bulk electrical conductivity in intact upland forest soil.

## Recommended Actions And Acceptance Checks

### ACT1

Append the studied flooding context and its two directly measured conductivity series as a second graph. Retain the monolith study and all previous history.

- Verify one plot per treatment, instrument placement, pre-event mean, two observed maxima, time window and EC units.
- Confirm that the forced canary reproduces the projected graph with its native event and that all prior graphs, source inputs and history retain their content.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coastal_soil.yaml; Native coastal soil owner, source path, and Hopple field transplant | supports | Two GOLD nodes share the Coastal area leaf under Terrestrial &gt; Soil. The curated definition denotes coastal soil as a material. Sandy loams in place at the Chesapeake Bay forest site fit that definition. The earlier Hopple graph concerns carbon dioxide efflux after relocation of field monoliths. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F3, coastal-soil-monolith-efflux-gap | supports | The Hopple completeness issue was resolved following application and remains resolved. Its single origin-destination pair is distinct from the later whole-plot flooding experiment. |
| E3 | https://doi.org/10.1371/journal.pone.0323584; Myers-Pigg et al. (2026), Methods and Figure 1, printed pp. 3–5 | supports | One 50 × 40 m upland coastal forest plot received brackish Rhode River estuary water, another municipal freshwater, and a third was unflooded. The June 22, 2022 event lasted nine hours. At 15 cm, the methods report sensors in five profile cells plus 31 additional cells per plot. These are measurements within one experimental plot per treatment. |
| E4 | https://doi.org/10.1371/journal.pone.0323584; Ecosystem-level analysis and Hydrologic responses, Figures 2 and 4; supplemental Figure S2 | supports | Both flooded plots showed increased soil electrical conductivity during the event, with a larger response in the brackish plot. Figure S2 distinguishes soil from well measurements. The paper reports approximate percentage increases of 40% and 2,700%, respectively. |
| E5 | https://doi.org/10.15485/2999515; ESS-DIVE, hydrological_teros.csv, depth = 15; ec_uscm, plot and datetime_est | supports | The 48-hour pre-flood mean was 82.24 µS/cm in the freshwater plot and 49.23 µS/cm in the brackish plot. In-event maxima were 120.31 µS/cm at 13:30 and 1,916.50 µS/cm at 14:15 EST. These two maxima are marked unfilled. The prior means include the archive’s short gap-filled intervals. |
| E6 | https://doi.org/10.15485/2999515; hydrological_teros_dd.csv and metadata for the deposition | supports | The authors define ec_uscm as soil electrical conductivity in µS/cm and report whether the observation was gap-filled. Each series contains 480 quarter-hour observations. Each pre-event window contains 192 observations ending at 05:15 EST. The deposit includes the 2022 event used in the paper. |

## Limits And Additional Notes

- The reported percentage changes and the reconstructed percentage changes from the publicly deposited series differ. The archived R notebook consumes precomputed responses. It does not establish how those two journal percentages were calculated.
- The pre-event means include eight gap-filled observations in the freshwater plot and six in the brackish-water plot. The peak observation in each plot is marked unfilled.
- Bulk soil conductivity responds to both water content and ions. The result supplies neither an ion-specific dose response nor a measured salt concentration. A natural rain event followed the selected window.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T005451Z-tempest-coastal-soil-field-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Bulk soil conductivity during experimental flooding of a Chesapeake Bay coastal
  forest
started_at: '2026-12-16T00:49:45.030867Z'
finished_at: '2026-12-16T00:54:51.862504Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the journal article, original figures, data
    dictionary and authors’ plot-level archive, and independently calculated the pre-event
    means and flood-period maxima. A second reader verified the design and the percentage
    wording in the journal.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On June 22, 2022, soil conductivity rose during experimental flooding in
  two Maryland coastal forest plots. In archived measurements at 15 cm, the freshwater
  plot went from a pre-event mean of 82.24 to a maximum of 120.31 µS/cm. The brackish-water
  plot went from 49.23 to 1,916.50 µS/cm.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/coastal_soil.yaml
    sha256: b8592eb5767919b3bdc0ecff286b85ee80b56f48a8d096361aafaa9995b083e2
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
    sha256: 1754a436ca0969de7a6c0fde072c5f5206cfa4f22d0138d0b41111499e2afb67
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T171254Z-coastal-soil-monolith-efflux/review.yaml
    sha256: d621608fe32f46d319c38084aa87c23782523fd2542169972c256b0e32ca76a4
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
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
  description: Bulk electrical conductivity of coastal forest soil under the first
    TEMPEST brackish-water flooding event and concurrent freshwater flooding.
  selection: A directly measured material property at a coastal upland site, grounded
    in a distinct whole-plot experiment with an author-deposited field time series.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b7fb94216a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coastal_soil.yaml
  locator: Native coastal soil owner, source path, and Hopple field transplant
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: Two GOLD nodes share the Coastal area leaf under Terrestrial > Soil. The
    curated definition denotes coastal soil as a material. Sandy loams in place at
    the Chesapeake Bay forest site fit that definition. The earlier Hopple graph concerns
    carbon dioxide efflux after relocation of field monoliths.
  snapshot_sha256: 1754a436ca0969de7a6c0fde072c5f5206cfa4f22d0138d0b41111499e2afb67
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F3, coastal-soil-monolith-efflux-gap
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: The Hopple completeness issue was resolved following application and remains
    resolved. Its single origin-destination pair is distinct from the later whole-plot
    flooding experiment.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0323584
  locator: Myers-Pigg et al. (2026), Methods and Figure 1, printed pp. 3–5
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: One 50 × 40 m upland coastal forest plot received brackish Rhode River
    estuary water, another municipal freshwater, and a third was unflooded. The June
    22, 2022 event lasted nine hours. At 15 cm, the methods report sensors in five
    profile cells plus 31 additional cells per plot. These are measurements within
    one experimental plot per treatment.
  snapshot_sha256: b635c5a5c2e4adce5071711ed021d38a81ccd9173d8f285230bc36ae9929fc74
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0323584
  locator: Ecosystem-level analysis and Hydrologic responses, Figures 2 and 4; supplemental
    Figure S2
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: Both flooded plots showed increased soil electrical conductivity during
    the event, with a larger response in the brackish plot. Figure S2 distinguishes
    soil from well measurements. The paper reports approximate percentage increases
    of 40% and 2,700%, respectively.
  snapshot_sha256: b635c5a5c2e4adce5071711ed021d38a81ccd9173d8f285230bc36ae9929fc74
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.15485/2999515
  locator: ESS-DIVE, hydrological_teros.csv, depth = 15; ec_uscm, plot and datetime_est
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: The 48-hour pre-flood mean was 82.24 µS/cm in the freshwater plot and 49.23
    µS/cm in the brackish plot. In-event maxima were 120.31 µS/cm at 13:30 and 1,916.50
    µS/cm at 14:15 EST. These two maxima are marked unfilled. The prior means include
    the archive’s short gap-filled intervals.
  snapshot_sha256: 4bd9f28159fea0c83658fc6f5e13c3ef4a06388cffb7983e47b13bab1eb27432
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.15485/2999515
  locator: hydrological_teros_dd.csv and metadata for the deposition
  accessed_at: '2026-12-16T00:54:51.862504Z'
  support: supports
  summary: The authors define ec_uscm as soil electrical conductivity in µS/cm and
    report whether the observation was gap-filled. Each series contains 480 quarter-hour
    observations. Each pre-event window contains 192 observations ending at 05:15
    EST. The deposit includes the 2022 event used in the paper.
  snapshot_sha256: 26340f24ba1d4a77efa857379d660dafd845f1a6c158ad136622d00851c0c54b
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/terrestrial/coastal_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Current record passed native validation.
- check_id: C2
  name: Proposed graph
  command: just validate-causal .temp/tempest/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Both study graphs passed the native overlay check.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/tempest/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Strict record validation found zero errors.
- check_id: C4
  name: Full native projection
  command: python .temp/tempest/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Exactly one of 3,218 owner documents differs, retaining its original graph
    and historical events. All assigned paths agree.
- check_id: C5
  name: Independent recomputation
  command: python .temp/tempest/read_data.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Verified consecutive 15-minute timestamps, EC units and field values, the
    two pre-event means and in-event maxima against the deposited 15 cm field series.
assessments:
- assessment_id: A1
  area: identity
  topic: Terrestrial soil at the monitoring depth
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E3
  summary: Buried sensors measured electrical conductivity in coastal upland fine
    sandy loams or sandy loams. The GOLD path names the material through its terrestrial
    soil parent; the experimental plots are independent of the source inventory.
- assessment_id: A2
  area: evidence
  topic: Early event and directly measured conductivity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: Each plot received one treatment. Comparable measurements bracket the nine-hour
    disturbance. The 15 cm sensor series is independent of the input water and well
    concentrations. The study had no independent plot replication within a treatment.
- assessment_id: A3
  area: completeness
  topic: New experiment and direct unit checks
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: The earlier Hopple field transplant is preserved. The original authors
    report a strong conductivity response in both TEMPEST plots. Using the supplied
    field series with a 48-hour baseline yields approximately 46% and 3,793% increases.
    Preserve the directly verifiable electrical units and timings.
findings:
- finding_id: F1
  issue_key: gold-b7fb94216a-tempest-bulk-soil-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Coastal soil lacks the measured TEMPEST flooding response
  description: The existing graph describes carbon dioxide efflux after soil monoliths
    were moved. An independent whole-plot flooding event at the same research center
    directly measured bulk electrical conductivity in intact upland forest soil.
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
actions:
- action_id: ACT1
  description: Append the studied flooding context and its two directly measured conductivity
    series as a second graph. Retain the monolith study and all previous history.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Coastal soil causal graph overlay
  acceptance_checks:
  - Verify one plot per treatment, instrument placement, pre-event mean, two observed
    maxima, time window and EC units.
  - Confirm that the forced canary reproduces the projected graph with its native
    event and that all prior graphs, source inputs and history retain their content.
limitations:
- The reported percentage changes and the reconstructed percentage changes from the
  publicly deposited series differ. The archived R notebook consumes precomputed responses.
  It does not establish how those two journal percentages were calculated.
- The pre-event means include eight gap-filled observations in the freshwater plot
  and six in the brackish-water plot. The peak observation in each plot is marked
  unfilled.
- Bulk soil conductivity responds to both water content and ions. The result supplies
  neither an ion-specific dose response nor a measured salt concentration. A natural
  rain event followed the selected window.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T171254Z-coastal-soil-monolith-efflux
  relationship: Scientific proposal for the prior Hopple monolith study.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Prior applied follow-up for the preserved monolith graph.
```
