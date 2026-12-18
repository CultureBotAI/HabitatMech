# Resolve the treatment assignment of methane carbon in Peera palsa peat

- Review: 20261218T023954Z-peera-palsa-peat-archived-methane-treatment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:29:13.760122Z
- Finished UTC: 2026-12-18T02:39:54.237330Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The previous graph withheld an absolute methane quantity after finding conflicting assignments in the paper. The deposit identifies the treatment for every vial and supplies a distinct final rate.

## Scope And Provenance

In 2022, three field cores at the intact Peera palsa in Finland supplied frozen peat from the upper 12 cm of the permafrost horizon (54–66 cm in Figure 5). Researchers pooled material from the three cores within the horizon before assigning laboratory vials to the two water treatments. Each arm comprised three vials at 20 °C. Repeated gas measurements spanned 384 days. The water addition changed both chemistry and microbial inputs.

Selection: The first of four studies on the GOLD palsa peat permafrost owner used the frozen organic horizon at Peera. The Vaisjeäggi, Skallovarri and Hudson Bay studies describe other places and samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3da5f4d1fd3ab77875f44c037b10d3f435803f45.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.78b905bd97 | data/habitats/terrestrial/peat_permafrost.yaml | generated | palsa peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |

## Scientific And Domain Assessments

### Cumulative and final-interval gas-carbon responses in thawed soil from a frozen peat horizon

graph: concern. Targets: habitatmech:GOLD.78b905bd97.

For the six intact-palsa permafrost vials, the archived interval rates yield 1,116 ± 161 µg CO₂–C per g dry soil with autoclaved tap water and 432 ± 12 with thermokarst pond water (means ± sample SD across three vials per arm). The 61% reduction reproduces the rounded 60% in Results §3.3. The authors report P = 0.02 for the cumulative CO₂ comparison. Figure 5 shows a lower permafrost CO₂ bar with pond water. Multiplying each archived methane rate by the days since the preceding row of that vial and summing to day 384 gives 1,677 ± 109 µg CH₄–C per g dry soil in controls (IDs 16–18) and 192 ± 39 in the pond-water vials (IDs 7–9), an 89% decrease. These are means ± sample SD for three laboratory vials per arm. The hatched bars in Figure 5 show the same ordering. Results §3.3 assigns the 192 ± 39 value to sterile water. The archived treatment flags and the independently reported CO₂–C:CH₄–C ratios (0.67 in controls, 2.29 with pond water) place that quantity in the pond-water arm.

## Findings

### F1: The archived vial series identifies which treatment yielded 192 µg methane carbon per gram

minor / open / confirmed; issue key: peera-palsa-peat-archived-methane-treatment.

The Results assign 192 ± 39 to the control but its magnitude and spread match pond-water vials 7–9. Headspace-derived quantities are typed as community processes in the earlier graph.

## Recommended Actions And Acceptance Checks

### ACT1

Correct the absolute methane attribution and carbon dioxide comparison in the two existing gas edges and cite the vial-resolved source data for each.

- Compare the six identified vial series with the original Figure 5.
- Attach the published data to each of the two corrected gas yields.
- Preserve the three other studies and the existing edge identities.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1029/2025JG008847; Methods §§2.2–2.5, Results §3.3, Figure 5 (permafrost) | supports | In 2022, three field cores at the intact Peera palsa in Finland supplied frozen peat from the upper 12 cm of the permafrost horizon (54–66 cm in Figure 5). Researchers pooled material from the three cores within the horizon before assigning laboratory vials to the two water treatments. Each arm comprised three vials at 20 °C. Repeated gas measurements spanned 384 days. The water addition changed both chemistry and microbial inputs. Multiplying each archived methane rate by the days since the preceding row of that vial and summing to day 384 gives 1,677 ± 109 µg CH₄–C per g dry soil in controls (IDs 16–18) and 192 ± 39 in the pond-water vials (IDs 7–9), an 89% decrease. These are means ± sample SD for three laboratory vials per arm. The hatched bars in Figure 5 show the same ordering. Results §3.3 assigns the 192 ± 39 value to sterile water. The archived treatment flags and the independently reported CO₂–C:CH₄–C ratios (0.67 in controls, 2.29 with pond water) place that quantity in the pond-water arm. |
| E2 | https://doi.org/10.1594/PANGAEA.972634; Intact Palsa; Permafrost; 20 °C, AN; samples 7–9 and 16–18, all dates through day 384 | supports | For the six intact-palsa permafrost vials, the archived interval rates yield 1,116 ± 161 µg CO₂–C per g dry soil with autoclaved tap water and 432 ± 12 with thermokarst pond water (means ± sample SD across three vials per arm). The 61% reduction reproduces the rounded 60% in Results §3.3. The authors report P = 0.02 for the cumulative CO₂ comparison. Figure 5 shows a lower permafrost CO₂ bar with pond water. The day-384 entries give the mean over the interval since day 326: 3.1735, 3.0947 and 3.1892 µg CH₄–C g⁻¹ dry soil d⁻¹ for control vials 16, 17 and 18, compared with 0.3817, 0.2518 and 0.2559 for pond-water vials 7, 8 and 9. Arm means ± sample SD were 3.1525 ± 0.0506 and 0.2965 ± 0.0738, respectively. This last-interval comparison is descriptive. |
| E3 | https://doi.org/10.5281/zenodo.15579211; Production Rate and Calculation of Cumulative Production sections, lines 644–724 | supports | The archive supplies rounded interval rates. All six initial day-3 rate entries are blank. Later blanks occur for carbon dioxide on days 84 or 96, and vial 7 has no day-292 row. The authors set production increments flagged below their blank-based change criterion to zero for the cumulative calculation. The sums here use reported rates and actual successive dates within each vial, with no interpolated readings. Each arm represents subsamples of one pooled field material. The data quantify gas production in thawed soil vials; a field emission rate or a microbial cause of the water-treatment difference requires separate evidence. |

## Limits And Additional Notes

- The archive supplies rounded interval rates. All six initial day-3 rate entries are blank. Later blanks occur for carbon dioxide on days 84 or 96, and vial 7 has no day-292 row. The authors set production increments flagged below their blank-based change criterion to zero for the cumulative calculation. The sums here use reported rates and actual successive dates within each vial, with no interpolated readings. Each arm represents subsamples of one pooled field material. The data quantify gas production in thawed soil vials; a field emission rate or a microbial cause of the water-treatment difference requires separate evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T023954Z-peera-palsa-peat-archived-methane-treatment
kind: record
repository: CultureBotAI/HabitatMech
title: Resolve the treatment assignment of methane carbon in Peera palsa peat
started_at: '2026-12-18T02:29:13.760122Z'
finished_at: '2026-12-18T02:39:54.237330Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the treatment coding and measured interval dates in
    PANGAEA, the investigators’ treatment of missing intervals and Figure 5. An independent
    reader reproduced CO₂ and CH₄ values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The previous graph withheld an absolute methane quantity after finding conflicting
  assignments in the paper. The deposit identifies the treatment for every vial and
  supplies a distinct final rate.
source:
  git_revision: 3da5f4d1fd3ab77875f44c037b10d3f435803f45
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat_permafrost.yaml
    sha256: c08775c8b0378d17b2e281e9dd70daa1073b9e36f10c3195969bf5ecee2d977e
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
  - path: data/habitats/terrestrial/peat_permafrost.yaml
    sha256: 15a38fc6f9555354401b6ccea3f22fdbc1eda1a1c48aac8a44ebf178c211bdb2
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
  - path: reviews/structured/20261217T004315Z-palsa-field-snow/review.yaml
    sha256: 3f5f3b4047ec0b9d0a636cc09da750e7f09506c61ade5fdaef01e79729f3a24f
    role: context
  - path: reviews/structured/20261218T001255Z-hudson-bay-palsa-permafrost-peat-gas-production/review.yaml
    sha256: ad3349acb1d64befeaa10417d12d69c9f2f9154a06956644e3dc48565b7e0ed1
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.78b905bd97
  label: palsa peat permafrost
  path: data/habitats/terrestrial/peat_permafrost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
scope:
  description: In 2022, three field cores at the intact Peera palsa in Finland supplied
    frozen peat from the upper 12 cm of the permafrost horizon (54–66 cm in Figure
    5). Researchers pooled material from the three cores within the horizon before
    assigning laboratory vials to the two water treatments. Each arm comprised three
    vials at 20 °C. Repeated gas measurements spanned 384 days. The water addition
    changed both chemistry and microbial inputs.
  selection: The first of four studies on the GOLD palsa peat permafrost owner used
    the frozen organic horizon at Peera. The Vaisjeäggi, Skallovarri and Hudson Bay
    studies describe other places and samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.78b905bd97
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1029/2025JG008847
  locator: Methods §§2.2–2.5, Results §3.3, Figure 5 (permafrost)
  summary: In 2022, three field cores at the intact Peera palsa in Finland supplied
    frozen peat from the upper 12 cm of the permafrost horizon (54–66 cm in Figure
    5). Researchers pooled material from the three cores within the horizon before
    assigning laboratory vials to the two water treatments. Each arm comprised three
    vials at 20 °C. Repeated gas measurements spanned 384 days. The water addition
    changed both chemistry and microbial inputs. Multiplying each archived methane
    rate by the days since the preceding row of that vial and summing to day 384 gives
    1,677 ± 109 µg CH₄–C per g dry soil in controls (IDs 16–18) and 192 ± 39 in the
    pond-water vials (IDs 7–9), an 89% decrease. These are means ± sample SD for three
    laboratory vials per arm. The hatched bars in Figure 5 show the same ordering.
    Results §3.3 assigns the 192 ± 39 value to sterile water. The archived treatment
    flags and the independently reported CO₂–C:CH₄–C ratios (0.67 in controls, 2.29
    with pond water) place that quantity in the pond-water arm.
  snapshot_sha256: 5fbc7c3882a98802106221f6c0d06f025891eeb675733d8e79ad3f79f78c8dee
  accessed_at: '2026-12-18T02:39:54.237330Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.972634
  locator: Intact Palsa; Permafrost; 20 °C, AN; samples 7–9 and 16–18, all dates through
    day 384
  summary: 'For the six intact-palsa permafrost vials, the archived interval rates
    yield 1,116 ± 161 µg CO₂–C per g dry soil with autoclaved tap water and 432 ±
    12 with thermokarst pond water (means ± sample SD across three vials per arm).
    The 61% reduction reproduces the rounded 60% in Results §3.3. The authors report
    P = 0.02 for the cumulative CO₂ comparison. Figure 5 shows a lower permafrost
    CO₂ bar with pond water. The day-384 entries give the mean over the interval since
    day 326: 3.1735, 3.0947 and 3.1892 µg CH₄–C g⁻¹ dry soil d⁻¹ for control vials
    16, 17 and 18, compared with 0.3817, 0.2518 and 0.2559 for pond-water vials 7,
    8 and 9. Arm means ± sample SD were 3.1525 ± 0.0506 and 0.2965 ± 0.0738, respectively.
    This last-interval comparison is descriptive.'
  snapshot_sha256: 9cd091dbd101e5dfc72131d34efba7ab078eefe5b4ae2418750f0f41831e29e1
  accessed_at: '2026-12-18T02:39:54.237330Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.15579211
  locator: Production Rate and Calculation of Cumulative Production sections, lines
    644–724
  summary: The archive supplies rounded interval rates. All six initial day-3 rate
    entries are blank. Later blanks occur for carbon dioxide on days 84 or 96, and
    vial 7 has no day-292 row. The authors set production increments flagged below
    their blank-based change criterion to zero for the cumulative calculation. The
    sums here use reported rates and actual successive dates within each vial, with
    no interpolated readings. Each arm represents subsamples of one pooled field material.
    The data quantify gas production in thawed soil vials; a field emission rate or
    a microbial cause of the water-treatment difference requires separate evidence.
  snapshot_sha256: 1ab209bc01182b7a62aad2909bfe5fdaef5d3a40f24ad06fbc3259c07a56de4d
  accessed_at: '2026-12-18T02:39:54.237330Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/peera-palsa-peat-archived-methane-treatment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/peera-palsa-peat-archived-methane-treatment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/peera-palsa-peat-archived-methane-treatment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Cumulative and final-interval gas-carbon responses in thawed soil from a
    frozen peat horizon
  outcome: concern
  summary: For the six intact-palsa permafrost vials, the archived interval rates
    yield 1,116 ± 161 µg CO₂–C per g dry soil with autoclaved tap water and 432 ±
    12 with thermokarst pond water (means ± sample SD across three vials per arm).
    The 61% reduction reproduces the rounded 60% in Results §3.3. The authors report
    P = 0.02 for the cumulative CO₂ comparison. Figure 5 shows a lower permafrost
    CO₂ bar with pond water. Multiplying each archived methane rate by the days since
    the preceding row of that vial and summing to day 384 gives 1,677 ± 109 µg CH₄–C
    per g dry soil in controls (IDs 16–18) and 192 ± 39 in the pond-water vials (IDs
    7–9), an 89% decrease. These are means ± sample SD for three laboratory vials
    per arm. The hatched bars in Figure 5 show the same ordering. Results §3.3 assigns
    the 192 ± 39 value to sterile water. The archived treatment flags and the independently
    reported CO₂–C:CH₄–C ratios (0.67 in controls, 2.29 with pond water) place that
    quantity in the pond-water arm.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: peera-palsa-peat-archived-methane-treatment
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The archived vial series identifies which treatment yielded 192 µg methane
    carbon per gram
  description: The Results assign 192 ± 39 to the control but its magnitude and spread
    match pond-water vials 7–9. Headspace-derived quantities are typed as community
    processes in the earlier graph.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Correct the absolute methane attribution and carbon dioxide comparison
    in the two existing gas edges and cite the vial-resolved source data for each.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the six identified vial series with the original Figure 5.
  - Attach the published data to each of the two corrected gas yields.
  - Preserve the three other studies and the existing edge identities.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
limitations:
- The archive supplies rounded interval rates. All six initial day-3 rate entries
  are blank. Later blanks occur for carbon dioxide on days 84 or 96, and vial 7 has
  no day-292 row. The authors set production increments flagged below their blank-based
  change criterion to zero for the cumulative calculation. The sums here use reported
  rates and actual successive dates within each vial, with no interpolated readings.
  Each arm represents subsamples of one pooled field material. The data quantify gas
  production in thawed soil vials; a field emission rate or a microbial cause of the
  water-treatment difference requires separate evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T004315Z-palsa-field-snow
  relationship: The earlier Skallovarri research concerns a separate palsa on the
    same soil owner.
```
