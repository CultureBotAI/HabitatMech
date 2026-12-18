# Review weekly nitrate accumulation in ammonium-amended meadow aggregates

- Review: 20261218T045536Z-haibei-meadow-aggregate-ammonium-and-weekly-nitrate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:49:45.988337Z
- Finished UTC: 2026-12-18T04:55:36.392739Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing edge covers the fourth week. The same soil and amendment produced significant decreases in weeks one and two, an overlapping comparison in week three, and an increase in week four.

## Scope And Provenance

Assess the treatment effect over all four weekly intervals in the original 2–4 mm alpine meadow soil fractions.

Selection: Three locations supplied the replicates within one 50 × 50 m alpine meadow in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one soil replicate per treatment for the 28-day laboratory incubation. The study calculated the net rate from consecutive extractable nitrate-N concentrations divided by seven days.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2bac5dd44ae01792ed5214833bef04bd474cee38.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0ecf3c076e | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml | generated | meadow bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |

## Scientific And Domain Assessments

### Timing and direction of the measured response to ammonium chloride

graph: concern. Targets: habitatmech:GOLD.0ecf3c076e.

On the high-dose panels, Figure 2B and 2D give different uppercase groups (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during days 14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments within a size class using Tukey tests at P &lt; 0.05. Lowercase letters compare aggregate sizes. Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and 9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101 versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus 0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate d⁻¹ (arithmetic mean ± SE, three replicates).

## Findings

### F1: The fourth-week nitrate edge omits the significant earlier reversal in the same soil and treatment

minor / open / confirmed; issue key: haibei-meadow-aggregate-ammonium-and-weekly-nitrate.

Three locations supplied the replicates within one 50 × 50 m alpine meadow in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one soil replicate per treatment for the 28-day laboratory incubation. The study calculated the net rate from consecutive extractable nitrate-N concentrations divided by seven days. On the high-dose panels, Figure 2B and 2D give different uppercase groups (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during days 14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments within a size class using Tukey tests at P &lt; 0.05. Lowercase letters compare aggregate sizes. Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and 9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101 versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus 0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate d⁻¹ (arithmetic mean ± SE, three replicates).

## Recommended Actions And Acceptance Checks

### ACT1

Record the four measured weekly rates and their tested directions in the existing soil aggregate graph.

- Recalculate mean and standard error in the four matched aggregate columns using the three field-derived laboratory replicates.
- Check each within-week letter pair against the original panels and verify the inferred unit.
- Preserve the existing graph, both edge identifiers, other soil studies and all previous history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.7717/peerj.8230; Soil sampling, N addition, Data calculations and Figure 2 caption | supports | Three locations supplied the replicates within one 50 × 50 m alpine meadow in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one soil replicate per treatment for the 28-day laboratory incubation. The study calculated the net rate from consecutive extractable nitrate-N concentrations divided by seven days. |
| E2 | https://doi.org/10.7717/peerj.8230/fig-2; Figure 2B, D, F, H; 2–4 mm aggregates, 10 mg N per kg | supports | On the high-dose panels, Figure 2B and 2D give different uppercase groups (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during days 14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments within a size class using Tukey tests at P &lt; 0.05. Lowercase letters compare aggregate sizes. |
| E3 | https://doi.org/10.7717/peerj.8230/supp-2; Supplemental Information 2, columns B/H/N/T, rows 3–5 and 9–11 | supports | Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and 9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101 versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus 0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate d⁻¹ (arithmetic mean ± SE, three replicates). |

## Limits And Additional Notes

- One meadow and one 2–4 mm size fraction. The three field collections supplied the three treatment replicates. The same treatment was observed across successive weekly intervals.
- The salt comparison contrasts 10 mg N kg⁻¹ as ammonium chloride with no N addition. It does not resolve separate roles for ammonium and chloride.
- The reported rates follow a net extractable nitrate pool in laboratory aggregates. A bulk-soil contribution was calculated separately by weighting the week-four rate by aggregate mass fraction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T045536Z-haibei-meadow-aggregate-ammonium-and-weekly-nitrate
kind: record
repository: CultureBotAI/HabitatMech
title: Review weekly nitrate accumulation in ammonium-amended meadow aggregates
started_at: '2026-12-18T04:49:45.988337Z'
finished_at: '2026-12-18T04:55:36.392739Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers checked the plotted means, test letters,
    sampling unit and soil material. The curator separately reduced the 24 numerical
    entries in the original supplement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing edge covers the fourth week. The same soil and amendment produced
  significant decreases in weeks one and two, an overlapping comparison in week three,
  and an increase in week four.
source:
  git_revision: 2bac5dd44ae01792ed5214833bef04bd474cee38
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    sha256: def20bebccd517265b9b61da82f6c8b2db86105e9cd24772a77ebe60252b7ccf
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
  - path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
    sha256: 44b39879ed12584f78ecf99ffe54a017ae901e531317c4f3639dd3201adfff2a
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
  - path: reviews/structured/20261217T151138Z-haibei-meadow-bulk-soil-profile-warming/review.yaml
    sha256: 31b73288139e4c64daedb563c6adbaced758cba747c99623cebd82e3c2ed083b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.0ecf3c076e
  label: meadow bulk soil
  path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
scope:
  description: Assess the treatment effect over all four weekly intervals in the original
    2–4 mm alpine meadow soil fractions.
  selection: Three locations supplied the replicates within one 50 × 50 m alpine meadow
    in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one soil replicate
    per treatment for the 28-day laboratory incubation. The study calculated the net
    rate from consecutive extractable nitrate-N concentrations divided by seven days.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0ecf3c076e
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.8230
  locator: Soil sampling, N addition, Data calculations and Figure 2 caption
  summary: Three locations supplied the replicates within one 50 × 50 m alpine meadow
    in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one soil replicate
    per treatment for the 28-day laboratory incubation. The study calculated the net
    rate from consecutive extractable nitrate-N concentrations divided by seven days.
  snapshot_sha256: e7a4079c45a74dcd7c5020cb202b2c37dbadaa2bb286172575405d077d8119a8
  accessed_at: '2026-12-18T04:55:36.392739Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.8230/fig-2
  locator: Figure 2B, D, F, H; 2–4 mm aggregates, 10 mg N per kg
  summary: On the high-dose panels, Figure 2B and 2D give different uppercase groups
    (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during days
    14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments
    within a size class using Tukey tests at P < 0.05. Lowercase letters compare aggregate
    sizes.
  snapshot_sha256: cd1895d4b0ff75679c28a1ccaf9a14762eb91728570cbf0ec6bde805b2f6d888
  accessed_at: '2026-12-18T04:55:36.392739Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.8230/supp-2
  locator: Supplemental Information 2, columns B/H/N/T, rows 3–5 and 9–11
  summary: Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and
    9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101
    versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus
    0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate
    d⁻¹ (arithmetic mean ± SE, three replicates).
  snapshot_sha256: f3fc69184cc1792d50dadb30e9f109d737ac4592432a731844114ffbb5f2660c
  accessed_at: '2026-12-18T04:55:36.392739Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/haibei-meadow-aggregate-ammonium-and-weekly-nitrate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/haibei-meadow-aggregate-ammonium-and-weekly-nitrate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/haibei-meadow-aggregate-ammonium-and-weekly-nitrate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Timing and direction of the measured response to ammonium chloride
  outcome: concern
  summary: On the high-dose panels, Figure 2B and 2D give different uppercase groups
    (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during days
    14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments
    within a size class using Tukey tests at P < 0.05. Lowercase letters compare aggregate
    sizes. Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and
    9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101
    versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus
    0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate
    d⁻¹ (arithmetic mean ± SE, three replicates).
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: haibei-meadow-aggregate-ammonium-and-weekly-nitrate
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The fourth-week nitrate edge omits the significant earlier reversal in the
    same soil and treatment
  description: Three locations supplied the replicates within one 50 × 50 m alpine
    meadow in Qinghai, sampled at 0–15 cm in June 2017. Each location supplied one
    soil replicate per treatment for the 28-day laboratory incubation. The study calculated
    the net rate from consecutive extractable nitrate-N concentrations divided by
    seven days. On the high-dose panels, Figure 2B and 2D give different uppercase
    groups (control A, ammonium B) during days 0–7 and 7–14. Panel F gives A/A during
    days 14–21, and panel H gives B/A during days 21–28. Letters compare the N treatments
    within a size class using Tukey tests at P < 0.05. Lowercase letters compare aggregate
    sizes. Supplemental Information 2, 2–4 mm columns B, H, N and T, rows 3–5 and
    9–11. The four weekly control versus ammonium chloride rates were 1.041 ± 0.101
    versus 0.696 ± 0.048, 0.809 ± 0.082 versus 0.240 ± 0.158, 0.531 ± 0.025 versus
    0.620 ± 0.073, and 0.498 ± 0.030 versus 0.751 ± 0.091 mg nitrate-N kg⁻¹ aggregate
    d⁻¹ (arithmetic mean ± SE, three replicates).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the four measured weekly rates and their tested directions in
    the existing soil aggregate graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate mean and standard error in the four matched aggregate columns using
    the three field-derived laboratory replicates.
  - Check each within-week letter pair against the original panels and verify the
    inferred unit.
  - Preserve the existing graph, both edge identifiers, other soil studies and all
    previous history.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
limitations:
- One meadow and one 2–4 mm size fraction. The three field collections supplied the
  three treatment replicates. The same treatment was observed across successive weekly
  intervals.
- The salt comparison contrasts 10 mg N kg⁻¹ as ammonium chloride with no N addition.
  It does not resolve separate roles for ammonium and chloride.
- The reported rates follow a net extractable nitrate pool in laboratory aggregates.
  A bulk-soil contribution was calculated separately by weighting the week-four rate
  by aggregate mass fraction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T151138Z-haibei-meadow-bulk-soil-profile-warming
  relationship: Preserves the independent Haibei profile warming study in the same
    meadow bulk-soil record.
```
