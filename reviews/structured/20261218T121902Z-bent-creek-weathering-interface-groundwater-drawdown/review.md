# Review field drawdown and recovery in the saprolite–bedrock transition

- Review: 20261218T121902Z-bent-creek-weathering-interface-groundwater-drawdown
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:16:56.372402Z
- Finished UTC: 2026-12-18T12:19:02.811938Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During withdrawal in a forest weathering profile, transition-zone water levels fell 2.9–3.9 ft over 72 hours at three observation intervals. By 58 hours after withdrawal ceased, residual drawdowns at two of the intervals had decreased to approximately 0.1 and 0.6 ft.

## Scope And Provenance

The native GOLD record denotes the weathering transition between saprolite and its parent bedrock. Campbell identified this material in situ. Multiple observation intervals in the field transition supplied a water-level series during a single imposed withdrawal and the ensuing recovery. The geological classification does not identify the provenance of all groundwater sampled there.

Selection: The native GOLD record denotes the weathering transition between saprolite and its parent bedrock. Campbell identified this material in situ. Multiple observation intervals in the field transition supplied a water-level series during a single imposed withdrawal and the ensuing recovery. The geological classification does not identify the provenance of all groundwater sampled there.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bcc2d0c9faa5b9cf5acb362f3ac17ab8563a21b7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e69b79f3ef | data/habitats/terrestrial/saprolite_bedrock_interface.yaml | generated | saprolite-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e69b79f3ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e69b79f3ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e69b79f3ef | The native validation passed. |

## Scientific And Domain Assessments

### Water-level change in the forest weathering transition during and after withdrawal

graph: concern. Targets: habitatmech:GOLD.e69b79f3ef.

Campbell identified the saprolite–bedrock transition in cores from Bent Creek Experimental Forest. Partially weathered material retained parent-rock fabric and included interlayered saprolite and less weathered rock. During one 72-hour field test in October 2004, groundwater was withdrawn from an interval open to both saprolite and the transition. The P1I, P5I and P6I observations followed water levels in the transition zone. They represent separate locations within the same event. Table 12 reports drawdown relative to initial water levels. At 10 minutes the transition intervals P1I, P5I and P6I had 0.4, 0.7 and 1.2 ft of drawdown, respectively. At 72 hours their drawdowns were 3.1, 2.9 and 3.9 ft. At P5 the transition and saprolite tied at 2.1 ft at 10 hours. By 72 hours the P5 saprolite drawdown was 3.4 ft, exceeding the 2.9 ft in the transition. The Results describe greater transition drawdown through the first 10 hours, although the 10-hour row reports a tie. Figure 40 follows the same October trial through the end of the 72-hour withdrawal and the following 58-hour recovery. At the end of withdrawal, Table 12 gives 2.9 ft of drawdown in P5I and 3.9 ft in P6I. These established the starting water levels for the recovery observations. The separate field experiment illustrated in Figure 42 used a different withdrawal interval. Figure 40 gives residual drawdown relative to the pretest water level after withdrawal stopped. In the P5 transition-zone interval it decreased to approximately 2.0 ft after 10 minutes and 0.1 ft after 58 hours. In the P6 transition-zone interval it decreased to about 3.0 ft and 0.6 ft at those times. These are approximate values of the plotted markers. The report gives no uncertainty for these individual observation intervals.

## Findings

### F1: The native interface record lacks a field perturbation with a response measured within the weathering transition

minor / open / confirmed; issue key: bent-creek-weathering-interface-groundwater-drawdown.

The earlier studies describe a field weathering profile and an assay on a separate rock substrate. The Bent Creek field test measured water-level change and recovery within the transition itself.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed drawdown and recovery of water levels in the weathering transition.

- Identify the transition-zone observation intervals and document the mixed withdrawal interval.
- Verify numerical drawdowns at two times against the original field table.
- Verify recovery markers in Figure 40 separately from the later experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf; Sections on regolith and aquifer test, Figure 15 and Table 11 | supports | Campbell identified the saprolite–bedrock transition in cores from Bent Creek Experimental Forest. Partially weathered material retained parent-rock fabric and included interlayered saprolite and less weathered rock. During one 72-hour field test in October 2004, groundwater was withdrawn from an interval open to both saprolite and the transition. The P1I, P5I and P6I observations followed water levels in the transition zone. They represent separate locations within the same event. |
| E2 | https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf; Table 12, p. 68, compared with Results p. 62 | supports | Table 12 reports drawdown relative to initial water levels. At 10 minutes the transition intervals P1I, P5I and P6I had 0.4, 0.7 and 1.2 ft of drawdown, respectively. At 72 hours their drawdowns were 3.1, 2.9 and 3.9 ft. At P5 the transition and saprolite tied at 2.1 ft at 10 hours. By 72 hours the P5 saprolite drawdown was 3.4 ft, exceeding the 2.9 ft in the transition. The Results describe greater transition drawdown through the first 10 hours, although the 10-hour row reports a tie. |
| E3 | https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf; Table 12 and Figure 40, pp. 68–70 | supports | Figure 40 follows the same October trial through the end of the 72-hour withdrawal and the following 58-hour recovery. At the end of withdrawal, Table 12 gives 2.9 ft of drawdown in P5I and 3.9 ft in P6I. These established the starting water levels for the recovery observations. The separate field experiment illustrated in Figure 42 used a different withdrawal interval. |
| E4 | https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf; Figure 40, p. 70, transition-zone recovery markers | supports | Figure 40 gives residual drawdown relative to the pretest water level after withdrawal stopped. In the P5 transition-zone interval it decreased to approximately 2.0 ft after 10 minutes and 0.1 ft after 58 hours. In the P6 transition-zone interval it decreased to about 3.0 ft and 0.6 ft at those times. These are approximate values of the plotted markers. The report gives no uncertainty for these individual observation intervals. |

## Limits And Additional Notes

- One trial included repeated observations in different parts of the same formation.
- The withdrawal interval included saprolite and the weathering transition. The measured head changes do not identify a unique groundwater source or flowpath.
- The P5 intervals tied at ten hours in the table. The recovery values are approximate plot readings.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T121902Z-bent-creek-weathering-interface-groundwater-drawdown
kind: record
repository: CultureBotAI/HabitatMech
title: Review field drawdown and recovery in the saprolite–bedrock transition
started_at: '2026-12-18T12:16:56.372402Z'
finished_at: '2026-12-18T12:19:02.811938Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the geological assignment, original water-level
    table and recovery markers. The comparison retains the field event count and the
    P5 tie.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During withdrawal in a forest weathering profile, transition-zone water levels
  fell 2.9–3.9 ft over 72 hours at three observation intervals. By 58 hours after
  withdrawal ceased, residual drawdowns at two of the intervals had decreased to approximately
  0.1 and 0.6 ft.
source:
  git_revision: bcc2d0c9faa5b9cf5acb362f3ac17ab8563a21b7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    sha256: d7562cb7401ceda695dbca1348df579c623c3e10174d005604d09bd5aa09e48e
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
  - path: data/habitats/terrestrial/saprolite_bedrock_interface.yaml
    sha256: f0afcae50695fbe5982a976aa17a73aa81ab3bbd5e4ae7fd4c53224e5bdce702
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
  - path: reviews/structured/20261218T072645Z-rio-icacos-bedrock-saprolite-mineral-weathering/review.yaml
    sha256: 55876e9f73d0d20415a54c17b37270d3389c0e12788fafb5e0036147aba667a8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e69b79f3ef
  label: saprolite-bedrock interface
  path: data/habitats/terrestrial/saprolite_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Authoritative study graph
scope:
  description: The native GOLD record denotes the weathering transition between saprolite
    and its parent bedrock. Campbell identified this material in situ. Multiple observation
    intervals in the field transition supplied a water-level series during a single
    imposed withdrawal and the ensuing recovery. The geological classification does
    not identify the provenance of all groundwater sampled there.
  selection: The native GOLD record denotes the weathering transition between saprolite
    and its parent bedrock. Campbell identified this material in situ. Multiple observation
    intervals in the field transition supplied a water-level series during a single
    imposed withdrawal and the ensuing recovery. The geological classification does
    not identify the provenance of all groundwater sampled there.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e69b79f3ef
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf
  locator: Sections on regolith and aquifer test, Figure 15 and Table 11
  summary: Campbell identified the saprolite–bedrock transition in cores from Bent
    Creek Experimental Forest. Partially weathered material retained parent-rock fabric
    and included interlayered saprolite and less weathered rock. During one 72-hour
    field test in October 2004, groundwater was withdrawn from an interval open to
    both saprolite and the transition. The P1I, P5I and P6I observations followed
    water levels in the transition zone. They represent separate locations within
    the same event.
  snapshot_sha256: 6fa0cf023b92a334e0e29bc16007b37cb861c8921b461559657a30efb6af0a32
  accessed_at: '2026-12-18T12:19:02.811938Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf
  locator: Table 12, p. 68, compared with Results p. 62
  summary: Table 12 reports drawdown relative to initial water levels. At 10 minutes
    the transition intervals P1I, P5I and P6I had 0.4, 0.7 and 1.2 ft of drawdown,
    respectively. At 72 hours their drawdowns were 3.1, 2.9 and 3.9 ft. At P5 the
    transition and saprolite tied at 2.1 ft at 10 hours. By 72 hours the P5 saprolite
    drawdown was 3.4 ft, exceeding the 2.9 ft in the transition. The Results describe
    greater transition drawdown through the first 10 hours, although the 10-hour row
    reports a tie.
  snapshot_sha256: 6fa0cf023b92a334e0e29bc16007b37cb861c8921b461559657a30efb6af0a32
  accessed_at: '2026-12-18T12:19:02.811938Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf
  locator: Table 12 and Figure 40, pp. 68–70
  summary: Figure 40 follows the same October trial through the end of the 72-hour
    withdrawal and the following 58-hour recovery. At the end of withdrawal, Table
    12 gives 2.9 ft of drawdown in P5I and 3.9 ft in P6I. These established the starting
    water levels for the recovery observations. The separate field experiment illustrated
    in Figure 42 used a different withdrawal interval.
  snapshot_sha256: 6fa0cf023b92a334e0e29bc16007b37cb861c8921b461559657a30efb6af0a32
  accessed_at: '2026-12-18T12:19:02.811938Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.ncwater.org/Reports_and_Publications/GWMS_Reports/Quality/Hydrogeology_and_Water_Quality_at_Bent_Creek_Research_Station%2C_Buncombe_County%2C_North_Carolina%2C_2002_-_2009.pdf
  locator: Figure 40, p. 70, transition-zone recovery markers
  summary: Figure 40 gives residual drawdown relative to the pretest water level after
    withdrawal stopped. In the P5 transition-zone interval it decreased to approximately
    2.0 ft after 10 minutes and 0.1 ft after 58 hours. In the P6 transition-zone interval
    it decreased to about 3.0 ft and 0.6 ft at those times. These are approximate
    values of the plotted markers. The report gives no uncertainty for these individual
    observation intervals.
  snapshot_sha256: 6fa0cf023b92a334e0e29bc16007b37cb861c8921b461559657a30efb6af0a32
  accessed_at: '2026-12-18T12:19:02.811938Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saprolite_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bent-creek-weathering-interface-groundwater-drawdown/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bent-creek-weathering-interface-groundwater-drawdown/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bent-creek-weathering-interface-groundwater-drawdown/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Water-level change in the forest weathering transition during and after withdrawal
  outcome: concern
  summary: Campbell identified the saprolite–bedrock transition in cores from Bent
    Creek Experimental Forest. Partially weathered material retained parent-rock fabric
    and included interlayered saprolite and less weathered rock. During one 72-hour
    field test in October 2004, groundwater was withdrawn from an interval open to
    both saprolite and the transition. The P1I, P5I and P6I observations followed
    water levels in the transition zone. They represent separate locations within
    the same event. Table 12 reports drawdown relative to initial water levels. At
    10 minutes the transition intervals P1I, P5I and P6I had 0.4, 0.7 and 1.2 ft of
    drawdown, respectively. At 72 hours their drawdowns were 3.1, 2.9 and 3.9 ft.
    At P5 the transition and saprolite tied at 2.1 ft at 10 hours. By 72 hours the
    P5 saprolite drawdown was 3.4 ft, exceeding the 2.9 ft in the transition. The
    Results describe greater transition drawdown through the first 10 hours, although
    the 10-hour row reports a tie. Figure 40 follows the same October trial through
    the end of the 72-hour withdrawal and the following 58-hour recovery. At the end
    of withdrawal, Table 12 gives 2.9 ft of drawdown in P5I and 3.9 ft in P6I. These
    established the starting water levels for the recovery observations. The separate
    field experiment illustrated in Figure 42 used a different withdrawal interval.
    Figure 40 gives residual drawdown relative to the pretest water level after withdrawal
    stopped. In the P5 transition-zone interval it decreased to approximately 2.0
    ft after 10 minutes and 0.1 ft after 58 hours. In the P6 transition-zone interval
    it decreased to about 3.0 ft and 0.6 ft at those times. These are approximate
    values of the plotted markers. The report gives no uncertainty for these individual
    observation intervals.
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bent-creek-weathering-interface-groundwater-drawdown
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The native interface record lacks a field perturbation with a response measured
    within the weathering transition
  description: The earlier studies describe a field weathering profile and an assay
    on a separate rock substrate. The Bent Creek field test measured water-level change
    and recovery within the transition itself.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed drawdown and recovery of water levels in the weathering
    transition.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the transition-zone observation intervals and document the mixed withdrawal
    interval.
  - Verify numerical drawdowns at two times against the original field table.
  - Verify recovery markers in Figure 40 separately from the later experiment.
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Authoritative study graph
limitations:
- One trial included repeated observations in different parts of the same formation.
- The withdrawal interval included saprolite and the weathering transition. The measured
  head changes do not identify a unique groundwater source or flowpath.
- The P5 intervals tied at ten hours in the table. The recovery values are approximate
  plot readings.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T072645Z-rio-icacos-bedrock-saprolite-mineral-weathering
  relationship: follows_up
```
