# Review soil water and signed methane exchange under riparian grey alder at Agali

- Review: 20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:30:33.075555Z
- Finished UTC: 2026-12-18T01:31:51.601459Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing methane endpoint names emission even when the measured soil surface was taking up methane. Both response labels also encode the direction already asserted by their edges.

## Scope And Provenance

One 40 × 40 m plot in a riparian grey alder stand at Agali, Estonia, received water from 8–21 August 2017. A 20 × 20 m plot across a natural dyke served as the control.

Selection: The second of three native studies of the GOLD riparian tree stand soil owner. The sampled material was soil beneath grey alder beside the Kalli River.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66c1ef793e067c9906745aaed890705d3d312c8f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.aa6bf27e0e | data/habitats/terrestrial/trees_stand.yaml | generated | riparian tree stand soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |

## Scientific And Domain Assessments

### Direction and timing of two surface soil responses

graph: concern. Targets: habitatmech:GOLD.aa6bf27e0e.

Surface soil water content diverged during flooding. The methane measurements were signed fluxes, with a negative pretreatment median and the largest positive median in the post-flood period. The soil chamber means and the medians plotted in Figure 4a summarize the same field response differently.

## Findings

### F1: The methane edge obscures soil uptake and the timing of emission, and both measured variables have directional names

minor / open / confirmed; issue key: agali-riparian-alder-soil-water-and-methane-flux.

A soil methane measurement may have either sign. The former endpoint presents it as higher emission, which does not represent the negative measurements. The water-content edge also lacks the measured depth and values. The between-plot comparison during flooding and within-plot pre-to-post comparison have different estimates.

## Recommended Actions And Acceptance Checks

### ACT1

Name the measured soil water content and net methane flux, and identify when their values changed at Agali.

- Verify Figure 1b noon water content, depth, physical units and period-specific between-plot differences.
- Read the signed medians and quartiles in Figure 4a separately from the reported flooded-plot means and their standard errors.
- Preserve the other three Agali edges, both independent studies on this owner and all prior curation events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1038/s41598-020-60058-7; Field study design, soil measurements, mixed-effects analysis and Results | supports | One 40 × 40 m plot in a riparian grey alder stand at Agali, Estonia, received water from 8–21 August 2017. A 20 × 20 m plot across a natural dyke served as the control. The within-plot pre-to-post means were −0.2 ± 1.7 and 12.8 ± 2.1 µg CH₄ m⁻² h⁻¹. |
| E2 | https://doi.org/10.1038/s41598-020-60058-7; Figure 1b, individual noon water-content boxes in each study period | supports | Figure 1b gives daily noon medians and interquartile ranges for 0–10 cm soil. On the last plotted date before flooding, the flooded and control plots measured about 0.35 and 0.42 m³/m³, respectively. On the first plotted flood date they measured about 0.57 and 0.40, and on the last about 0.63 and 0.48. Across dates the plots had comparable water content before flooding. The flooded plot was wetter during flooding (P &lt; 0.001) and afterward (P &lt; 0.05). Rain also raised water content in the control at the start of the post-flood period. |
| E3 | https://doi.org/10.1038/s41598-020-60058-7; Figure 4a, ground-chamber methane flux and within-period letters | supports | Ground chambers measured net methane exchange under grey alder at nine positions in the flooded plot and four in the control plot. Figure 4a medians before, during and after flooding were approximately −3.2, +0.7 and +8.9 µg CH₄ m⁻² h⁻¹ in the flooded plot and −1.9, −2.9 and −1.9 in the control. The flooded plot’s interquartile range included both uptake and emission during flooding and lay above zero afterward. The plots differed during and after flooding (P &lt; 0.05). The reported flooded-plot means changed from −0.2 ± 1.7 before flooding to 12.8 ± 2.1 µg CH₄ m⁻² h⁻¹ after flooding (mean ± SE, P &lt; 0.001). Repeated observations from these two plots supplied the comparisons. |

## Limits And Additional Notes

- Only one plot was flooded and one served as control. Repeated chambers and dates describe those plots.
- Figure readings are approximate. Field measurements of net exchange combine methane production and consumption. The chamber measurements do not partition those processes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil water and signed methane exchange under riparian grey alder at
  Agali
started_at: '2026-12-18T01:30:33.075555Z'
finished_at: '2026-12-18T01:31:51.601459Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original field methods, statistical tests and
    printed means with the median lines and units in the two publisher figures. Another
    reader independently checked both panels.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing methane endpoint names emission even when the measured soil
  surface was taking up methane. Both response labels also encode the direction already
  asserted by their edges.
source:
  git_revision: 66c1ef793e067c9906745aaed890705d3d312c8f
  state: git_commit
  inputs:
  - path: curation/causal_graphs/trees_stand.yaml
    sha256: 002b1f2c1b890a160bf9133fb204be7abaf7247ebc99b94bde5f410bb4cc400f
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/trees_stand.yaml
    sha256: e34de9af77f7bdb301eabe006a4219e96b3918115adadfa5402b2be74de92960
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T050353Z-agali-riparian-forest-flood/review.yaml
    sha256: cb76cafc5c4b7e368b218729513eadb22c18086821017f4905e8c467d3caac37
    role: context
  - path: reviews/structured/20261217T095259Z-rutgers-pinelands-riparian-soil-methane/review.yaml
    sha256: 92a9f222ef0c153ac74284635eafa103cd7cf4ab40ed1d2b2178a72eabfae841
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.aa6bf27e0e
  label: riparian tree stand soil
  path: data/habitats/terrestrial/trees_stand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
scope:
  description: One 40 × 40 m plot in a riparian grey alder stand at Agali, Estonia,
    received water from 8–21 August 2017. A 20 × 20 m plot across a natural dyke served
    as the control.
  selection: The second of three native studies of the GOLD riparian tree stand soil
    owner. The sampled material was soil beneath grey alder beside the Kalli River.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.aa6bf27e0e
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60058-7
  locator: Field study design, soil measurements, mixed-effects analysis and Results
  summary: One 40 × 40 m plot in a riparian grey alder stand at Agali, Estonia, received
    water from 8–21 August 2017. A 20 × 20 m plot across a natural dyke served as
    the control. The within-plot pre-to-post means were −0.2 ± 1.7 and 12.8 ± 2.1
    µg CH₄ m⁻² h⁻¹.
  snapshot_sha256: f2a8dbaa7d1aefe262b42c6432201d16814aa5d36015ca20fc169ad0f4fb58de
  accessed_at: '2026-12-18T01:31:51.601459Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60058-7
  locator: Figure 1b, individual noon water-content boxes in each study period
  summary: Figure 1b gives daily noon medians and interquartile ranges for 0–10 cm
    soil. On the last plotted date before flooding, the flooded and control plots
    measured about 0.35 and 0.42 m³/m³, respectively. On the first plotted flood date
    they measured about 0.57 and 0.40, and on the last about 0.63 and 0.48. Across
    dates the plots had comparable water content before flooding. The flooded plot
    was wetter during flooding (P < 0.001) and afterward (P < 0.05). Rain also raised
    water content in the control at the start of the post-flood period.
  snapshot_sha256: a00767283dd48cc489228f5430ab05e8df745b1913849b8764c7a48b31544078
  accessed_at: '2026-12-18T01:31:51.601459Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60058-7
  locator: Figure 4a, ground-chamber methane flux and within-period letters
  summary: Ground chambers measured net methane exchange under grey alder at nine
    positions in the flooded plot and four in the control plot. Figure 4a medians
    before, during and after flooding were approximately −3.2, +0.7 and +8.9 µg CH₄
    m⁻² h⁻¹ in the flooded plot and −1.9, −2.9 and −1.9 in the control. The flooded
    plot’s interquartile range included both uptake and emission during flooding and
    lay above zero afterward. The plots differed during and after flooding (P < 0.05).
    The reported flooded-plot means changed from −0.2 ± 1.7 before flooding to 12.8
    ± 2.1 µg CH₄ m⁻² h⁻¹ after flooding (mean ± SE, P < 0.001). Repeated observations
    from these two plots supplied the comparisons.
  snapshot_sha256: dae6b9abbe3c6ad3dd7ced106ec7db4f3b3141363ecfe2a35214ac6b4ad37368
  accessed_at: '2026-12-18T01:31:51.601459Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/trees_stand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/agali-riparian-alder-soil-water-and-methane-flux/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/agali-riparian-alder-soil-water-and-methane-flux/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/agali-riparian-alder-soil-water-and-methane-flux/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Direction and timing of two surface soil responses
  outcome: concern
  summary: Surface soil water content diverged during flooding. The methane measurements
    were signed fluxes, with a negative pretreatment median and the largest positive
    median in the post-flood period. The soil chamber means and the medians plotted
    in Figure 4a summarize the same field response differently.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: agali-riparian-alder-soil-water-and-methane-flux
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The methane edge obscures soil uptake and the timing of emission, and both
    measured variables have directional names
  description: A soil methane measurement may have either sign. The former endpoint
    presents it as higher emission, which does not represent the negative measurements.
    The water-content edge also lacks the measured depth and values. The between-plot
    comparison during flooding and within-plot pre-to-post comparison have different
    estimates.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Name the measured soil water content and net methane flux, and identify
    when their values changed at Agali.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify Figure 1b noon water content, depth, physical units and period-specific
    between-plot differences.
  - Read the signed medians and quartiles in Figure 4a separately from the reported
    flooded-plot means and their standard errors.
  - Preserve the other three Agali edges, both independent studies on this owner and
    all prior curation events.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
limitations:
- Only one plot was flooded and one served as control. Repeated chambers and dates
  describe those plots.
- Figure readings are approximate. Field measurements of net exchange combine methane
  production and consumption. The chamber measurements do not partition those processes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050353Z-agali-riparian-forest-flood
  relationship: Revisits the measured soil-water and methane responses in the original
    Agali field graph.
```
