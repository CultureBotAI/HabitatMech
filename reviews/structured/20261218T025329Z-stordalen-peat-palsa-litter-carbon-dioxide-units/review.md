# Review the carbon dioxide units in the peat–palsa litter experiment

- Review: 20261218T025329Z-stordalen-peat-palsa-litter-carbon-dioxide-units
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:49:27.337247Z
- Finished UTC: 2026-12-18T02:53:29.555193Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 2025 paper credits its original headspace measurements to Hough. Its numerical trajectories match a whole-jar plot. The dissertation reports the soil-mass-normalized response separately.

## Scope And Provenance

Researchers homogenized the upper 5 cm of active-layer peat collected at Stordalen Mire, Sweden, and compared laboratory jars containing ground Eriophorum vaginatum litter and peat with unamended peat. The jars replicate the laboratory treatment within the field-derived peat.

Selection: The single original litter-addition experiment on Stordalen palsa peat occurs under two different GOLD paths. This correction applies to Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Palsa.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 11d32314f6928193f00973ae0ad6706aef45d061.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |

## Scientific And Domain Assessments

### Mass-normalized carbon dioxide production after litter addition

graph: concern. Targets: habitatmech:GOLD.4ea90c256b.

Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel labels its axis µg C per g soil per day, while the original Fig. 3a labels the quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram data. Hough (2020), Appendix 3 Fig. 2a (p. 119). Approximate mean total CO₂–C in palsa jars with unlabeled litter versus peat alone was 2,200 versus 800 at day 1, 380 versus 150 at day 10, and 330 versus 120 at day 40, in µg CO₂–C per g soil per day. Error bars show SD across jars remaining at each visit. The cumulative comparison in Fig. 2c uses only jars retained through day 40.

## Findings

### F1: The reported per-gram gas endpoint needs the original soil-mass comparison

minor / open / confirmed; issue key: stordalen-peat-palsa-litter-carbon-dioxide-units.

Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel labels its axis µg C per g soil per day, while the original Fig. 3a labels the quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram data. Hough (2020), Appendix 3 p. 104, gives nine jars initially per treatment, with three removed on each of days 7, 18 and 40. The plotted gas visits were days 1, 3, 5 and then roughly every five days through day 40. Ayala-Ortiz et al. (2025) describe two jars per treatment/time for destructive harvesting (18 total). The related Hough et al. (2022) Methods describe three-day spacing after day 5. The numbers belong to their respective analyses.

## Recommended Actions And Acceptance Checks

### ACT1

Correct the soil-mass basis of the palsa peat gas response, identify the litter and control data and classify the measured total gas rate as a quantitative environmental endpoint.

- Check the per-gram and whole-jar original figure axes, the treatment assignment, and remaining jar denominator.
- Retain the same ecological study and earlier records.
- Verify the same three study graphs, existing edge identifiers and predicates, and the untouched Finnish field and Stordalen methane studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://hdl.handle.net/10150/641681; Appendix 3 pp. 104, 119–120; Figs. 2a and 3a, Palsa column | supports | Hough (2020), Appendix 3 Fig. 2a (p. 119). Approximate mean total CO₂–C in palsa jars with unlabeled litter versus peat alone was 2,200 versus 800 at day 1, 380 versus 150 at day 10, and 330 versus 120 at day 40, in µg CO₂–C per g soil per day. Error bars show SD across jars remaining at each visit. The cumulative comparison in Fig. 2c uses only jars retained through day 40. Hough (2020), Appendix 3 p. 104, gives nine jars initially per treatment, with three removed on each of days 7, 18 and 40. The plotted gas visits were days 1, 3, 5 and then roughly every five days through day 40. Ayala-Ortiz et al. (2025) describe two jars per treatment/time for destructive harvesting (18 total). The related Hough et al. (2022) Methods describe three-day spacing after day 5. The numbers belong to their respective analyses. |
| E2 | https://doi.org/10.3389/fmolb.2025.1621357; §§2.3, 3.2; Fig. 3B caption and gas reuse statement | supports | Researchers homogenized the upper 5 cm of active-layer peat collected at Stordalen Mire, Sweden, and compared laboratory jars containing ground Eriophorum vaginatum litter and peat with unamended peat. The jars replicate the laboratory treatment within the field-derived peat. Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel labels its axis µg C per g soil per day, while the original Fig. 3a labels the quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram data. |
| E3 | https://doi.org/10.3389/fmolb.2025.1621357; Fig. 3B, vertical scale, legend and sample times | supports | Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel labels its axis µg C per g soil per day, while the original Fig. 3a labels the quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram data. |

## Limits And Additional Notes

- The observed endpoint is total headspace-derived CO₂ production. Peat-derived and litter-derived quantities were separately estimated by isotopic partitioning. Field gas flux and specific biological pathways remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T025329Z-stordalen-peat-palsa-litter-carbon-dioxide-units
kind: record
repository: CultureBotAI/HabitatMech
title: Review the carbon dioxide units in the peat–palsa litter experiment
started_at: '2026-12-18T02:49:27.337247Z'
finished_at: '2026-12-18T02:53:29.555193Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original soil-mass and vessel-scale values on
    matching dates. An independent reader checked the figure units, quantities and
    jar counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The 2025 paper credits its original headspace measurements to Hough. Its
  numerical trajectories match a whole-jar plot. The dissertation reports the soil-mass-normalized
  response separately.
source:
  git_revision: 11d32314f6928193f00973ae0ad6706aef45d061
  state: git_commit
  inputs:
  - path: curation/causal_graphs/palsa__47f5bccc.yaml
    sha256: 6987942b7765be0a695bb451685e9728f5f46e45bd12d49fa6f41db4945222ec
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
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: 6164719166723fb40a5200d23c22aa9f6700f42d7a44dabed450920758a1cb7c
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
  - path: reviews/structured/20261217T113848Z-stordalen-palsa-peat-methane-oxidation/review.yaml
    sha256: ae1d640dd285eff7321ee8bf4781d0ce02909121748dd07cedd01e29c7267860
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  label: peat palsa soil
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
scope:
  description: Researchers homogenized the upper 5 cm of active-layer peat collected
    at Stordalen Mire, Sweden, and compared laboratory jars containing ground Eriophorum
    vaginatum litter and peat with unamended peat. The jars replicate the laboratory
    treatment within the field-derived peat.
  selection: The single original litter-addition experiment on Stordalen palsa peat
    occurs under two different GOLD paths. This correction applies to Environmental
    > Terrestrial > Soil > Peat > Palsa.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://hdl.handle.net/10150/641681
  locator: Appendix 3 pp. 104, 119–120; Figs. 2a and 3a, Palsa column
  summary: Hough (2020), Appendix 3 Fig. 2a (p. 119). Approximate mean total CO₂–C
    in palsa jars with unlabeled litter versus peat alone was 2,200 versus 800 at
    day 1, 380 versus 150 at day 10, and 330 versus 120 at day 40, in µg CO₂–C per
    g soil per day. Error bars show SD across jars remaining at each visit. The cumulative
    comparison in Fig. 2c uses only jars retained through day 40. Hough (2020), Appendix
    3 p. 104, gives nine jars initially per treatment, with three removed on each
    of days 7, 18 and 40. The plotted gas visits were days 1, 3, 5 and then roughly
    every five days through day 40. Ayala-Ortiz et al. (2025) describe two jars per
    treatment/time for destructive harvesting (18 total). The related Hough et al.
    (2022) Methods describe three-day spacing after day 5. The numbers belong to their
    respective analyses.
  snapshot_sha256: 808ea744cf834c6f0e276b570de8a4e62ba0751c9e8363cca7e6e1c7f8a2b3f9
  accessed_at: '2026-12-18T02:53:29.555193Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmolb.2025.1621357
  locator: §§2.3, 3.2; Fig. 3B caption and gas reuse statement
  summary: Researchers homogenized the upper 5 cm of active-layer peat collected at
    Stordalen Mire, Sweden, and compared laboratory jars containing ground Eriophorum
    vaginatum litter and peat with unamended peat. The jars replicate the laboratory
    treatment within the field-derived peat. Ayala-Ortiz et al. Fig. 3B credits Hough
    (2020) and shows three palsa trajectories matching the magnitudes in the dissertation’s
    Appendix 3 Fig. 3a, including day-one litter treatments near 6,300–6,700 and the
    control near 2,600. The 2025 panel labels its axis µg C per g soil per day, while
    the original Fig. 3a labels the quantity µg per incubation per day. Hough Fig.
    2a separately provides the per-gram data.
  snapshot_sha256: ada688bdb90d9f3e4183f95ece5c106d0a3b2a5b63781f07770098e3e3546008
  accessed_at: '2026-12-18T02:53:29.555193Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmolb.2025.1621357
  locator: Fig. 3B, vertical scale, legend and sample times
  summary: Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories
    matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one
    litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel
    labels its axis µg C per g soil per day, while the original Fig. 3a labels the
    quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram
    data.
  snapshot_sha256: e2ad1c3d9f3f157fe22f70e5b721abaf439ee2f9da3b90d911724bd3c77a1aaf
  accessed_at: '2026-12-18T02:53:29.555193Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa__47f5bccc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stordalen-peat-palsa-litter-carbon-dioxide-units/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stordalen-peat-palsa-litter-carbon-dioxide-units/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stordalen-peat-palsa-litter-carbon-dioxide-units/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Mass-normalized carbon dioxide production after litter addition
  outcome: concern
  summary: Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa trajectories
    matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a, including day-one
    litter treatments near 6,300–6,700 and the control near 2,600. The 2025 panel
    labels its axis µg C per g soil per day, while the original Fig. 3a labels the
    quantity µg per incubation per day. Hough Fig. 2a separately provides the per-gram
    data. Hough (2020), Appendix 3 Fig. 2a (p. 119). Approximate mean total CO₂–C
    in palsa jars with unlabeled litter versus peat alone was 2,200 versus 800 at
    day 1, 380 versus 150 at day 10, and 330 versus 120 at day 40, in µg CO₂–C per
    g soil per day. Error bars show SD across jars remaining at each visit. The cumulative
    comparison in Fig. 2c uses only jars retained through day 40.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: stordalen-peat-palsa-litter-carbon-dioxide-units
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The reported per-gram gas endpoint needs the original soil-mass comparison
  description: Ayala-Ortiz et al. Fig. 3B credits Hough (2020) and shows three palsa
    trajectories matching the magnitudes in the dissertation’s Appendix 3 Fig. 3a,
    including day-one litter treatments near 6,300–6,700 and the control near 2,600.
    The 2025 panel labels its axis µg C per g soil per day, while the original Fig.
    3a labels the quantity µg per incubation per day. Hough Fig. 2a separately provides
    the per-gram data. Hough (2020), Appendix 3 p. 104, gives nine jars initially
    per treatment, with three removed on each of days 7, 18 and 40. The plotted gas
    visits were days 1, 3, 5 and then roughly every five days through day 40. Ayala-Ortiz
    et al. (2025) describe two jars per treatment/time for destructive harvesting
    (18 total). The related Hough et al. (2022) Methods describe three-day spacing
    after day 5. The numbers belong to their respective analyses.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Correct the soil-mass basis of the palsa peat gas response, identify
    the litter and control data and classify the measured total gas rate as a quantitative
    environmental endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the per-gram and whole-jar original figure axes, the treatment assignment,
    and remaining jar denominator.
  - Retain the same ecological study and earlier records.
  - Verify the same three study graphs, existing edge identifiers and predicates,
    and the untouched Finnish field and Stordalen methane studies.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
limitations:
- The observed endpoint is total headspace-derived CO₂ production. Peat-derived and
  litter-derived quantities were separately estimated by isotopic partitioning. Field
  gas flux and specific biological pathways remain unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T113848Z-stordalen-palsa-peat-methane-oxidation
  relationship: Preserves the independently reviewed Stordalen methane oxidation study
    and the Finnish palsa snow-fence study.
```
