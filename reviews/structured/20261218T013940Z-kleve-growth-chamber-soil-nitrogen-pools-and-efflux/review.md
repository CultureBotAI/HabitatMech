# Review measured inorganic N, calculated organic N and area-normalized gas loss in Kleve pot soil

- Review: 20261218T013940Z-kleve-growth-chamber-soil-nitrogen-pools-and-efflux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:37:47.677060Z
- Finished UTC: 2026-12-18T01:39:40.226345Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The soil N edge joins assayed inorganic N and calculated organic N into one measurement. The gas endpoint records cumulative release but omits its N₂O–N convention, area denominator and sampling interval.

## Scope And Provenance

Intact 0–10 cm ryegrass sods and additional Ah-horizon soil from the same Lower Rhine field control plot were assembled in 28 growth-chamber pots, seven per fertilizer level. The four fertilizer treatments took place in those pots.

Selection: The Kleve pot study is the middle of three studies of plant growth chamber soil. Each pot held field-collected soil supporting ryegrass.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 459a460bc7613970c61bb78c393c8e5afbfcf689.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9844fc187 | data/habitats/engineered/soil__5aefc937.yaml | generated | plant growth chamber soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |

## Scientific And Domain Assessments

### Distinct soil nitrogen pools and cumulative surface efflux

graph: concern. Targets: habitatmech:GOLD.e9844fc187.

The authors measured nitrate, nitrite and ammonium in an extract and calculated extractable organic N by subtracting their sum from total extractable N. The highest-versus-control differences have separate estimates for each pool. The gas figure reports N₂O–N per unit soil area over 100 days.

## Findings

### F1: One soil endpoint combines an inorganic N measurement with an organic N residual

minor / open / confirmed; issue key: kleve-growth-chamber-soil-nitrogen-pools-and-efflux.

The edge labels both nitrogen pools as one outcome and describes both as measurements. The organic pool is derived by subtraction. Cumulative N₂O–N needs the reported area and time basis to relate it to the chamber flux observations.

## Recommended Actions And Acceptance Checks

### ACT1

Represent extractable inorganic N and calculated extractable organic N separately, and specify cumulative nitrous oxide nitrogen loss per soil area and time interval.

- Check Table 2 means, SDs and letters for all four fertilizer levels.
- Verify the inorganic components and organic residual in Methods §2.4 and the units and medians in Figure 4A.
- Preserve both neighboring studies, the experimental design and prior curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.3390/s17071483; Sections 2.1, 2.2 and 2.4, design, gas measurements and soil analysis | supports | Intact 0–10 cm ryegrass sods and additional Ah-horizon soil from the same Lower Rhine field control plot were assembled in 28 growth-chamber pots, seven per fertilizer level. The four fertilizer treatments took place in those pots. The organic N endpoint is calculated by subtraction. |
| E2 | https://doi.org/10.3390/s17071483; Table 2, p. 8, inorganic N and EON columns, and Results §3.3 | supports | Table 2 gives mean inorganic N concentrations of 8.9 ± 1.9, 10.0 ± 1.2, 9.6 ± 2.1 and 12.8 ± 3.1 µg N g⁻¹ soil under 0, 85, 170 and 340 kg applied N ha⁻¹, respectively (mean ± SD, seven pots per arm). Methods §2.4 identifies the measured constituents as nitrate, nitrite and ammonium. The four Tukey groups are b, ab, ab and a (P ≤ 0.05). The authors subtracted inorganic N from total extractable N in unfumigated soil extracts (Methods §2.4). Table 2 gives 22.8 ± 4.3, 25.8 ± 4.2, 25.6 ± 4.7 and 34.5 ± 9.4 µg N g⁻¹ soil under 0, 85, 170 and 340 kg applied N ha⁻¹, respectively (mean ± SD, seven pots per arm). The four Tukey groups are b, ab, ab and a (P ≤ 0.05). |
| E3 | https://doi.org/10.3390/s17071483; Figure 4A and adjacent Results, p. 7 | supports | Figure 4A gives approximate medians of 4.8, 4.8, 7.4 and 8.5 × 10³ µmol N₂O–N m⁻² per 100 days under 0, 85, 170 and 340 kg applied N ha⁻¹. Each of seven planted pots per treatment contributed a cumulative estimate from the 31 noon measurement occasions. Results §3.3 reports that the 340 treatment exceeded the control and 85 treatments. The 170 treatment had no reported significant pairwise difference. Short-lived emission peaks between measurements could affect the estimated totals. |

## Limits And Additional Notes

- One grassland plot supplied the sods and Ah soil. The experiment had seven separate pots per treatment in one growth chamber.
- Figure readings are approximate. The 31 noon chamber visits could miss short-lived gas emission peaks. The Table 2 caption says inorganic C, whereas its column heading, Methods and Results identify inorganic N.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T013940Z-kleve-growth-chamber-soil-nitrogen-pools-and-efflux
kind: record
repository: CultureBotAI/HabitatMech
title: Review measured inorganic N, calculated organic N and area-normalized gas loss
  in Kleve pot soil
started_at: '2026-12-18T01:37:47.677060Z'
finished_at: '2026-12-18T01:39:40.226345Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original Methods, Results, Table 2 and Figure 4A
    and checked the treatment groups and measurement units. A second reader independently
    checked the figure and the definition of the calculated organic N residual.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The soil N edge joins assayed inorganic N and calculated organic N into one
  measurement. The gas endpoint records cumulative release but omits its N₂O–N convention,
  area denominator and sampling interval.
source:
  git_revision: 459a460bc7613970c61bb78c393c8e5afbfcf689
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil__5aefc937.yaml
    sha256: 6d25fbb96371bedfc7d115645485c34c2da6f95f940e47690a88596b597ad213
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/soil__5aefc937.yaml
    sha256: 85037dd9ceccdaf7d1013e096bbeeff64c386fb42016b632e4e5d69cea780194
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T111839Z-kleve-grassland-measurement-types/review.yaml
    sha256: 7c6fea7919bcb184e50b55c41119bf54e06d2de7e01c134f915ecbcc57d236c4
    role: context
  - path: reviews/structured/20261217T142002Z-holcus-rumex-growth-chamber-soil-drought/review.yaml
    sha256: 309d02868e7bef4ca96c7fcd1d28da1adb519c2b5d41e312332912966255fd8b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e9844fc187
  label: plant growth chamber soil
  path: data/habitats/engineered/soil__5aefc937.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
scope:
  description: Intact 0–10 cm ryegrass sods and additional Ah-horizon soil from the
    same Lower Rhine field control plot were assembled in 28 growth-chamber pots,
    seven per fertilizer level. The four fertilizer treatments took place in those
    pots.
  selection: The Kleve pot study is the middle of three studies of plant growth chamber
    soil. Each pot held field-collected soil supporting ryegrass.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9844fc187
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.3390/s17071483
  locator: Sections 2.1, 2.2 and 2.4, design, gas measurements and soil analysis
  summary: Intact 0–10 cm ryegrass sods and additional Ah-horizon soil from the same
    Lower Rhine field control plot were assembled in 28 growth-chamber pots, seven
    per fertilizer level. The four fertilizer treatments took place in those pots.
    The organic N endpoint is calculated by subtraction.
  snapshot_sha256: 19afb5f34ae03bce745b2615fc058d13e77cdfc3837c730132a4167eaecbaa43
  accessed_at: '2026-12-18T01:39:40.226345Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/s17071483
  locator: Table 2, p. 8, inorganic N and EON columns, and Results §3.3
  summary: Table 2 gives mean inorganic N concentrations of 8.9 ± 1.9, 10.0 ± 1.2,
    9.6 ± 2.1 and 12.8 ± 3.1 µg N g⁻¹ soil under 0, 85, 170 and 340 kg applied N ha⁻¹,
    respectively (mean ± SD, seven pots per arm). Methods §2.4 identifies the measured
    constituents as nitrate, nitrite and ammonium. The four Tukey groups are b, ab,
    ab and a (P ≤ 0.05). The authors subtracted inorganic N from total extractable
    N in unfumigated soil extracts (Methods §2.4). Table 2 gives 22.8 ± 4.3, 25.8
    ± 4.2, 25.6 ± 4.7 and 34.5 ± 9.4 µg N g⁻¹ soil under 0, 85, 170 and 340 kg applied
    N ha⁻¹, respectively (mean ± SD, seven pots per arm). The four Tukey groups are
    b, ab, ab and a (P ≤ 0.05).
  snapshot_sha256: 6da39ae766512761b561cb7919e8bc938baaef820d63b983f9b9635a3e1c11a7
  accessed_at: '2026-12-18T01:39:40.226345Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/s17071483
  locator: Figure 4A and adjacent Results, p. 7
  summary: Figure 4A gives approximate medians of 4.8, 4.8, 7.4 and 8.5 × 10³ µmol
    N₂O–N m⁻² per 100 days under 0, 85, 170 and 340 kg applied N ha⁻¹. Each of seven
    planted pots per treatment contributed a cumulative estimate from the 31 noon
    measurement occasions. Results §3.3 reports that the 340 treatment exceeded the
    control and 85 treatments. The 170 treatment had no reported significant pairwise
    difference. Short-lived emission peaks between measurements could affect the estimated
    totals.
  snapshot_sha256: 37968c19217193c2268b54bea995de21f55029e31506a99a82a2b7a011583fcf
  accessed_at: '2026-12-18T01:39:40.226345Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5aefc937.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kleve-growth-chamber-soil-nitrogen-pools-and-efflux/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kleve-growth-chamber-soil-nitrogen-pools-and-efflux/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kleve-growth-chamber-soil-nitrogen-pools-and-efflux/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Distinct soil nitrogen pools and cumulative surface efflux
  outcome: concern
  summary: The authors measured nitrate, nitrite and ammonium in an extract and calculated
    extractable organic N by subtracting their sum from total extractable N. The highest-versus-control
    differences have separate estimates for each pool. The gas figure reports N₂O–N
    per unit soil area over 100 days.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: kleve-growth-chamber-soil-nitrogen-pools-and-efflux
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: One soil endpoint combines an inorganic N measurement with an organic N residual
  description: The edge labels both nitrogen pools as one outcome and describes both
    as measurements. The organic pool is derived by subtraction. Cumulative N₂O–N
    needs the reported area and time basis to relate it to the chamber flux observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent extractable inorganic N and calculated extractable organic
    N separately, and specify cumulative nitrous oxide nitrogen loss per soil area
    and time interval.
  finding_ids:
  - F1
  acceptance_checks:
  - Check Table 2 means, SDs and letters for all four fertilizer levels.
  - Verify the inorganic components and organic residual in Methods §2.4 and the units
    and medians in Figure 4A.
  - Preserve both neighboring studies, the experimental design and prior curation
    history.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
limitations:
- One grassland plot supplied the sods and Ah soil. The experiment had seven separate
  pots per treatment in one growth chamber.
- Figure readings are approximate. The 31 noon chamber visits could miss short-lived
  gas emission peaks. The Table 2 caption says inorganic C, whereas its column heading,
  Methods and Results identify inorganic N.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T111839Z-kleve-grassland-measurement-types
  relationship: Keeps the prior soil-parameter classification and separates the measured
    and calculated nitrogen pools.
```
