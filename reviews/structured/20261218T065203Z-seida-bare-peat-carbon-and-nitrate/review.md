# Review cumulative carbon and the direction of extractable nitrate change in bare tundra peat

- Review: 20261218T065203Z-seida-bare-peat-carbon-and-nitrate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:50:30.084503Z
- Finished UTC: 2026-12-18T06:52:03.684796Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Headspace CO₂ production integrated over 23 weeks was normalized to the initial organic C in the soil. In Figure 2, the aerobic old-peat means are approximately 0.1, 0.2 and 0.6 mmol CO₂-C per g organic C at 4, 12 and 20 °C. The Results report 0.7% of the old peat organic C at 20 °C. Figure 2 uses µmol C per g organic C on the left axis and percent of total soil organic C on the right, with mean ± SD of four vessels. The paper reports a temperature response across treatments and supplies no pairwise P for these plotted means. Table 3 reports endpoint extractable nitrate of 8.36 ± 0.39, 9.65 ± 0.52 and 19.35 ± 1.50 µmol per g dry soil after 23 weeks at 4, 12 and 20 °C, respectively. These represent changes of −36.1%, −26.1% and +48.0% from the initial concentration, each marked P &lt; 0.001 against the starting soil. The error is SD for four vessels per temperature. The authors provide no pairwise P value between the three temperatures for this table.

## Scope And Provenance

At Seida near Vorkuta, Russia, the investigators sampled the 2–15 cm layer of old bare peat circles at three field locations within a 10,000 m² area. They homogenized the bulk material before allocating the aerobic incubations to 4, 12 and 20 °C, at 80% water-holding capacity for 23 weeks. Each temperature had four soil vessels and a soil-free control. The four vessels per temperature are laboratory replicates of the prepared material. The paper gives no map connecting vessels to the three field collections.

Selection: The GOLD source path is tundra bulk soil. The original describes homogenized soil from bare peat circles without living plant cover.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d0cb4eb0d8183616db25b641d73f21315159e52d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.660a97fe3c | data/habitats/terrestrial/bulk_soil__9c49c281.yaml | generated | tundra bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |

## Scientific And Domain Assessments

### Cumulative carbon dioxide and endpoint soil nitrate and ammonium in old bare tundra peat

graph: concern. Targets: habitatmech:GOLD.660a97fe3c.

For the same aerobic 4, 12 and 20 °C arms, Table 3 gives final extractable ammonium of 0.10 ± 0.03, 0.09 ± 0.01 and 0.17 ± 0.04 µmol per g dry soil (mean ± SD, four vessels per temperature). Starting from a small initial pool, the reported changes were +518%, +444% and +936%, with P &lt; 0.01, P &lt; 0.01 and P &lt; 0.001 in the respective initial-to-final tests. The concentrations are pool sizes measured on extracted dry-soil equivalents. Sampling was confined to old peat from one bare tundra habitat near Seida. The cumulative gas and extractable ion measurements use separate carbon and dry-soil denominators. The ion measurements integrate the net outcome of several processes over the incubation.

## Findings

### F1: The gas endpoint omits its initial-carbon denominator and the treatment edge omits the 12 °C group needed to interpret the nitrogen response

minor / open / confirmed; issue key: seida-bare-peat-carbon-and-nitrate.

The projected carbon outcome is an indirect estimate of a process. The published measurement is cumulative CO₂-C per gram of initial organic C. Extractable nitrate decreased at the two colder temperatures and increased at 20 °C relative to baseline. Final nitrogen concentrations have a dry-soil denominator and describe net pool changes.

## Recommended Actions And Acceptance Checks

### ACT1

Record the measured cumulative gas yield and both extractable soil nitrogen pools at three incubation temperatures. Identify the initial comparator, separate units and field and assay replication.

- Check the source material and the 4, 12 and 20 °C incubation arms.
- Check the figure normalization, Table 3 signs, values and significance comparator.
- Preserve both original sibling studies and prior curation events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1093/femsec/fiw140; Methods, Study site and soil sampling, Experimental setup and Statistical analyses | supports | At Seida near Vorkuta, Russia, the investigators sampled the 2–15 cm layer of old bare peat circles at three field locations within a 10,000 m² area. They homogenized the bulk material before allocating the aerobic incubations to 4, 12 and 20 °C, at 80% water-holding capacity for 23 weeks. Each temperature had four soil vessels and a soil-free control. The four vessels per temperature are laboratory replicates of the prepared material. The paper gives no map connecting vessels to the three field collections. |
| E2 | DOI:10.1093/femsec/fiw140; Figure 2, aerobic old peat, three black bars and paired y axes | supports | Headspace CO₂ production integrated over 23 weeks was normalized to the initial organic C in the soil. In Figure 2, the aerobic old-peat means are approximately 0.1, 0.2 and 0.6 mmol CO₂-C per g organic C at 4, 12 and 20 °C. The Results report 0.7% of the old peat organic C at 20 °C. Figure 2 uses µmol C per g organic C on the left axis and percent of total soil organic C on the right, with mean ± SD of four vessels. The paper reports a temperature response across treatments and supplies no pairwise P for these plotted means. |
| E3 | DOI:10.1093/femsec/fiw140; Table 3, aerobic old peat, nitrate concentrations, SD and initial-to-final change | supports | Table 3 reports endpoint extractable nitrate of 8.36 ± 0.39, 9.65 ± 0.52 and 19.35 ± 1.50 µmol per g dry soil after 23 weeks at 4, 12 and 20 °C, respectively. These represent changes of −36.1%, −26.1% and +48.0% from the initial concentration, each marked P &lt; 0.001 against the starting soil. The error is SD for four vessels per temperature. The authors provide no pairwise P value between the three temperatures for this table. |
| E4 | DOI:10.1093/femsec/fiw140; Table 3, aerobic old peat, ammonium concentrations, SD and initial-to-final change | supports | For the same aerobic 4, 12 and 20 °C arms, Table 3 gives final extractable ammonium of 0.10 ± 0.03, 0.09 ± 0.01 and 0.17 ± 0.04 µmol per g dry soil (mean ± SD, four vessels per temperature). Starting from a small initial pool, the reported changes were +518%, +444% and +936%, with P &lt; 0.01, P &lt; 0.01 and P &lt; 0.001 in the respective initial-to-final tests. The concentrations are pool sizes measured on extracted dry-soil equivalents. |

## Limits And Additional Notes

- Sampling was confined to old peat from one bare tundra habitat near Seida. The cumulative gas and extractable ion measurements use separate carbon and dry-soil denominators. The ion measurements integrate the net outcome of several processes over the incubation.
- The narrow history holds the original North Slope review. Its principal-only closure concerns a separate study; its graph is byte-preserved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T065203Z-seida-bare-peat-carbon-and-nitrate
kind: record
repository: CultureBotAI/HabitatMech
title: Review cumulative carbon and the direction of extractable nitrate change in
  bare tundra peat
started_at: '2026-12-18T06:50:30.084503Z'
finished_at: '2026-12-18T06:52:03.684796Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the deposited original article and the original Figure
    2. Independently checked the old-peat aerobic Table 3 cells and their denominator.
    A second reader checked the carbon and nitrate values and the baseline tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Headspace CO₂ production integrated over 23 weeks was normalized to the initial
  organic C in the soil. In Figure 2, the aerobic old-peat means are approximately
  0.1, 0.2 and 0.6 mmol CO₂-C per g organic C at 4, 12 and 20 °C. The Results report
  0.7% of the old peat organic C at 20 °C. Figure 2 uses µmol C per g organic C on
  the left axis and percent of total soil organic C on the right, with mean ± SD of
  four vessels. The paper reports a temperature response across treatments and supplies
  no pairwise P for these plotted means. Table 3 reports endpoint extractable nitrate
  of 8.36 ± 0.39, 9.65 ± 0.52 and 19.35 ± 1.50 µmol per g dry soil after 23 weeks
  at 4, 12 and 20 °C, respectively. These represent changes of −36.1%, −26.1% and
  +48.0% from the initial concentration, each marked P < 0.001 against the starting
  soil. The error is SD for four vessels per temperature. The authors provide no pairwise
  P value between the three temperatures for this table.
source:
  git_revision: d0cb4eb0d8183616db25b641d73f21315159e52d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    sha256: 53426affa306550c5c69b4064d151cb316fe222f0730ea196f77fa1e7f4d529a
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
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: c5b4bfff476c540338d56b04f749079061b234b445d639409a806f5282e450f6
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
  - path: reviews/structured/20261211T185849Z-tundra-bulk-bare-peat-temperature/review.yaml
    sha256: 08b6af7124d2faa857f084715ffd3588a008604cb80097f7077ed5efcb80462a
    role: context
  - path: reviews/structured/20261218T041937Z-north-slope-soil-and-litter-carbon-normalization/review.yaml
    sha256: 0c4e593f3f597f30dd488fc9d7228dfd05d6f892f79ab221ad949cc7b129747c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.660a97fe3c
  label: tundra bulk soil
  path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
scope:
  description: At Seida near Vorkuta, Russia, the investigators sampled the 2–15 cm
    layer of old bare peat circles at three field locations within a 10,000 m² area.
    They homogenized the bulk material before allocating the aerobic incubations to
    4, 12 and 20 °C, at 80% water-holding capacity for 23 weeks. Each temperature
    had four soil vessels and a soil-free control. The four vessels per temperature
    are laboratory replicates of the prepared material. The paper gives no map connecting
    vessels to the three field collections.
  selection: The GOLD source path is tundra bulk soil. The original describes homogenized
    soil from bare peat circles without living plant cover.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.660a97fe3c
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1093/femsec/fiw140
  locator: Methods, Study site and soil sampling, Experimental setup and Statistical
    analyses
  summary: At Seida near Vorkuta, Russia, the investigators sampled the 2–15 cm layer
    of old bare peat circles at three field locations within a 10,000 m² area. They
    homogenized the bulk material before allocating the aerobic incubations to 4,
    12 and 20 °C, at 80% water-holding capacity for 23 weeks. Each temperature had
    four soil vessels and a soil-free control. The four vessels per temperature are
    laboratory replicates of the prepared material. The paper gives no map connecting
    vessels to the three field collections.
  snapshot_sha256: 13569bf17a78df9d997d211e3b66d012a5f9c89953446c7fd4956d98e08980c5
  accessed_at: '2026-12-18T06:52:03.684796Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1093/femsec/fiw140
  locator: Figure 2, aerobic old peat, three black bars and paired y axes
  summary: Headspace CO₂ production integrated over 23 weeks was normalized to the
    initial organic C in the soil. In Figure 2, the aerobic old-peat means are approximately
    0.1, 0.2 and 0.6 mmol CO₂-C per g organic C at 4, 12 and 20 °C. The Results report
    0.7% of the old peat organic C at 20 °C. Figure 2 uses µmol C per g organic C
    on the left axis and percent of total soil organic C on the right, with mean ±
    SD of four vessels. The paper reports a temperature response across treatments
    and supplies no pairwise P for these plotted means.
  snapshot_sha256: 5a2bc12980d98558089d8ce27ccf5e3b3f1e110029e1b50cc3f67013f6e58712
  accessed_at: '2026-12-18T06:52:03.684796Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1093/femsec/fiw140
  locator: Table 3, aerobic old peat, nitrate concentrations, SD and initial-to-final
    change
  summary: Table 3 reports endpoint extractable nitrate of 8.36 ± 0.39, 9.65 ± 0.52
    and 19.35 ± 1.50 µmol per g dry soil after 23 weeks at 4, 12 and 20 °C, respectively.
    These represent changes of −36.1%, −26.1% and +48.0% from the initial concentration,
    each marked P < 0.001 against the starting soil. The error is SD for four vessels
    per temperature. The authors provide no pairwise P value between the three temperatures
    for this table.
  snapshot_sha256: 13569bf17a78df9d997d211e3b66d012a5f9c89953446c7fd4956d98e08980c5
  accessed_at: '2026-12-18T06:52:03.684796Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1093/femsec/fiw140
  locator: Table 3, aerobic old peat, ammonium concentrations, SD and initial-to-final
    change
  summary: For the same aerobic 4, 12 and 20 °C arms, Table 3 gives final extractable
    ammonium of 0.10 ± 0.03, 0.09 ± 0.01 and 0.17 ± 0.04 µmol per g dry soil (mean
    ± SD, four vessels per temperature). Starting from a small initial pool, the reported
    changes were +518%, +444% and +936%, with P < 0.01, P < 0.01 and P < 0.001 in
    the respective initial-to-final tests. The concentrations are pool sizes measured
    on extracted dry-soil equivalents.
  snapshot_sha256: 13569bf17a78df9d997d211e3b66d012a5f9c89953446c7fd4956d98e08980c5
  accessed_at: '2026-12-18T06:52:03.684796Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/seida-bare-peat-carbon-and-nitrate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/seida-bare-peat-carbon-and-nitrate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/seida-bare-peat-carbon-and-nitrate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Cumulative carbon dioxide and endpoint soil nitrate and ammonium in old bare
    tundra peat
  outcome: concern
  summary: For the same aerobic 4, 12 and 20 °C arms, Table 3 gives final extractable
    ammonium of 0.10 ± 0.03, 0.09 ± 0.01 and 0.17 ± 0.04 µmol per g dry soil (mean
    ± SD, four vessels per temperature). Starting from a small initial pool, the reported
    changes were +518%, +444% and +936%, with P < 0.01, P < 0.01 and P < 0.001 in
    the respective initial-to-final tests. The concentrations are pool sizes measured
    on extracted dry-soil equivalents. Sampling was confined to old peat from one
    bare tundra habitat near Seida. The cumulative gas and extractable ion measurements
    use separate carbon and dry-soil denominators. The ion measurements integrate
    the net outcome of several processes over the incubation.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: seida-bare-peat-carbon-and-nitrate
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The gas endpoint omits its initial-carbon denominator and the treatment edge
    omits the 12 °C group needed to interpret the nitrogen response
  description: The projected carbon outcome is an indirect estimate of a process.
    The published measurement is cumulative CO₂-C per gram of initial organic C. Extractable
    nitrate decreased at the two colder temperatures and increased at 20 °C relative
    to baseline. Final nitrogen concentrations have a dry-soil denominator and describe
    net pool changes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the measured cumulative gas yield and both extractable soil
    nitrogen pools at three incubation temperatures. Identify the initial comparator,
    separate units and field and assay replication.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the source material and the 4, 12 and 20 °C incubation arms.
  - Check the figure normalization, Table 3 signs, values and significance comparator.
  - Preserve both original sibling studies and prior curation events.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
limitations:
- Sampling was confined to old peat from one bare tundra habitat near Seida. The cumulative
  gas and extractable ion measurements use separate carbon and dry-soil denominators.
  The ion measurements integrate the net outcome of several processes over the incubation.
- The narrow history holds the original North Slope review. Its principal-only closure
  concerns a separate study; its graph is byte-preserved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T185849Z-tundra-bulk-bare-peat-temperature
  relationship: Checks the missing carbon denominator and extractable-ion measurements
    in the same selected peat and experiment.
```
