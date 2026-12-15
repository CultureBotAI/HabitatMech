# Peat lawn surface displacement after drawdown in a Québec string fen

- Review: 20261215T230320Z-quebec-fen-peat-lawn-subsidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:00:37.845681Z
- Finished UTC: 2026-12-15T23:03:20.428710Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the monitored lawns, the surface of the experimentally drawn-down pool fell 15 cm and that of the unmanipulated reference pool fell 2 cm from May 2002 to May 2004. The field comparison had one pool in each condition.

## Scope And Provenance

The two-year physical displacement of experimental and reference peat lawns after a single pool drawdown.

Selection: The original identifies the peat lawns as parts of a remnant string fen near Saint-Charles-de-Bellechasse. It measured the peat ground surface directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7aa9e7da9a | data/habitats/terrestrial/fen_peat_soil.yaml | generated | fen peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record | passed | True | habitatmech:GOLD.7aa9e7da9a | Native validation passed for the original fen peat material record. |
| Candidate overlay | passed | True | habitatmech:GOLD.7aa9e7da9a | The earlier laboratory and new field graph passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.7aa9e7da9a | The projected owner passed strict validation. |
| Full native projection | passed | True | habitatmech:GOLD.7aa9e7da9a | Among 3,218 records the only projected change was the appended field graph on this owner. Assigned paths and every existing event were preserved. |

## Scientific And Domain Assessments

### Fen peat lawn as sampled material

identity: supported. Targets: habitatmech:GOLD.7aa9e7da9a.

The ground surface followed at the monitoring pipes belonged to the peat lawn of a documented string fen. The GOLD pathway identifies the habitat and gives no specimen linkage to Québec.

### Site-specific intervention and direct physical displacement

graph: supported. Targets: habitatmech:GOLD.7aa9e7da9a.

The investigators deliberately drained one pool. The 15 cm and 2 cm values are changes over the same period at the experimental and reference lawns. The other transect positions supply no independent drainage replicates.

### An independent field comparison alongside the existing incubation

completeness: supported. Targets: habitatmech:GOLD.7aa9e7da9a.

The Québec intervention adds new physical evidence alongside the Victor Fen incubation. It does not change the resolved four-owner finding F28, the identity or the native definition.

## Findings

### F1: Missing field record of peat lawn subsidence after water-table drawdown

minor / open / confirmed; issue key: gold-7aa9e7da9a-quebec-fen-lawn-subsidence.

The native graph describes an incubation of surface peat from Victor Fen. An independent intervention on one Québec string-fen pool yielded a directly measured physical response and a contemporaneous unmanipulated lawn comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Québec fen field graph, its native event and a session history.

- Verify the 15 cm and 2 cm lawn values, the same observation interval, experimental drawdown date and Fig. 2 marker reference.
- Reproduce the projected study with the forced owner canary, retaining all previous record fields, the Victor Fen graph, its events and source rows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen_peat_soil.yaml; GOLD 5804, fen peat definition, parent and existing Preston et al. graph | supports | The native record is the peat soil of a fen and retains peat soil as its broader material. The existing Victor Fen study reports a separate laboratory incubation on homogenized surface peat. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F28, peat-soil-material-experimental-graph-gaps | supports | The four-owner proposal was resolved after the material-specific laboratory graphs were applied. The Preston study is explicitly shared with the broader mire peat soil as the same experiment. |
| E3 | https://doi.org/10.1002/hyp.6376; Whittington and Price (2006), Study site pp. 3590–3591 and Methods p. 3592 | supports | The remnant string fen near Saint-Charles-de-Bellechasse contains several pool systems with peat lawns. The researchers connected one pool to a peripheral canal on 11 June 2002, lowering its water surface by approximately 20 cm. One other pool was left unmanipulated. A third had been drained around 1994. |
| E4 | https://doi.org/10.1002/hyp.6376; Methods p. 3592 and Figure 2 p. 3593 | supports | Each pool system contained a transect with piezometers at the mat, lawn and ridge. The distance from the top of each pipe to the ground was read twice weekly. Arrows in the photograph identify where the pre-drainage ground surface lay against the experimental transect pipes. |
| E5 | https://doi.org/10.1002/hyp.6376; Results pp. 3592–3593, paragraph immediately preceding Figure 2 | supports | The experimental lawn surface subsided 15 cm from May 2002 to May 2004. The control lawn subsided 2 cm during the same period. The separately reported 1 cm is for the previously drained lawn. No variance or independent pool replication was reported for these values. |

## Limits And Additional Notes

- One pool per drainage condition in one remnant fen. The multiple piezometers and repeated readings supplied measurements within each pool. The paper provides no uncertainty on the monitored lawn subsidence.
- No fraction of the 15 cm displacement is assigned to compression, oxidation or water loss. The separate ridge and mat observations and the older drainage site do not enter the selected comparison.
- Harvested and previously harvested peat fields bordered the remnant. The reference pool received no experimental drainage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T230320Z-quebec-fen-peat-lawn-subsidence
kind: record
repository: CultureBotAI/HabitatMech
title: Peat lawn surface displacement after drawdown in a Québec string fen
started_at: '2026-12-15T23:00:37.845681Z'
finished_at: '2026-12-15T23:03:20.428710Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original Study site, Methods and Results,
    inspected the pre-drainage level markers in Figure 2 and verified the three distinct
    pool histories. A second reader independently checked the period, control and
    experimental values and the intervention unit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the monitored lawns, the surface of the experimentally drawn-down pool
  fell 15 cm and that of the unmanipulated reference pool fell 2 cm from May 2002
  to May 2004. The field comparison had one pool in each condition.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/fen_peat_soil.yaml
    sha256: 1efb6de13d0c53de657963d5d213705ab83ce93d94188a0a5f1b259ab6777c32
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
  - path: data/habitats/terrestrial/fen_peat_soil.yaml
    sha256: 2a7e74faa8601ac39aa398e79fd5945dd12061bbfc22cbe863c8582587fca7c1
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T160525Z-peat-soil-material-perturbation-contexts/review.yaml
    sha256: 66a5bde7f26a4d5f3c0c8b9a64aff7d51711e2f5b8e71e4bff364eb7687fda90
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.7aa9e7da9a
  label: fen peat soil
  path: data/habitats/terrestrial/fen_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Fen peat soil causal graph overlay
scope:
  description: The two-year physical displacement of experimental and reference peat
    lawns after a single pool drawdown.
  selection: The original identifies the peat lawns as parts of a remnant string fen
    near Saint-Charles-de-Bellechasse. It measured the peat ground surface directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7aa9e7da9a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen_peat_soil.yaml
  locator: GOLD 5804, fen peat definition, parent and existing Preston et al. graph
  accessed_at: '2026-12-15T23:03:20.428710Z'
  support: supports
  summary: The native record is the peat soil of a fen and retains peat soil as its
    broader material. The existing Victor Fen study reports a separate laboratory
    incubation on homogenized surface peat.
  snapshot_sha256: 2a7e74faa8601ac39aa398e79fd5945dd12061bbfc22cbe863c8582587fca7c1
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F28, peat-soil-material-experimental-graph-gaps
  accessed_at: '2026-12-15T23:03:20.428710Z'
  support: supports
  summary: The four-owner proposal was resolved after the material-specific laboratory
    graphs were applied. The Preston study is explicitly shared with the broader mire
    peat soil as the same experiment.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.6376
  locator: Whittington and Price (2006), Study site pp. 3590–3591 and Methods p. 3592
  accessed_at: '2026-12-15T23:03:20.428710Z'
  support: supports
  summary: The remnant string fen near Saint-Charles-de-Bellechasse contains several
    pool systems with peat lawns. The researchers connected one pool to a peripheral
    canal on 11 June 2002, lowering its water surface by approximately 20 cm. One
    other pool was left unmanipulated. A third had been drained around 1994.
  snapshot_sha256: 5a0d636ac80765ee9aff8f61dfc689042e5f4ede21eeca7301c0cc525f2e28f9
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.6376
  locator: Methods p. 3592 and Figure 2 p. 3593
  accessed_at: '2026-12-15T23:03:20.428710Z'
  support: supports
  summary: Each pool system contained a transect with piezometers at the mat, lawn
    and ridge. The distance from the top of each pipe to the ground was read twice
    weekly. Arrows in the photograph identify where the pre-drainage ground surface
    lay against the experimental transect pipes.
  snapshot_sha256: 5a0d636ac80765ee9aff8f61dfc689042e5f4ede21eeca7301c0cc525f2e28f9
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.6376
  locator: Results pp. 3592–3593, paragraph immediately preceding Figure 2
  accessed_at: '2026-12-15T23:03:20.428710Z'
  support: supports
  summary: The experimental lawn surface subsided 15 cm from May 2002 to May 2004.
    The control lawn subsided 2 cm during the same period. The separately reported
    1 cm is for the previously drained lawn. No variance or independent pool replication
    was reported for these values.
  snapshot_sha256: 5a0d636ac80765ee9aff8f61dfc689042e5f4ede21eeca7301c0cc525f2e28f9
checks:
- check_id: C1
  name: Existing record
  command: just validate data/habitats/terrestrial/fen_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: Native validation passed for the original fen peat material record.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/quebecfen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The earlier laboratory and new field graph passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/quebecfen/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The projected owner passed strict validation.
- check_id: C4
  name: Full native projection
  command: python .temp/quebecfen/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: Among 3,218 records the only projected change was the appended field graph
    on this owner. Assigned paths and every existing event were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Fen peat lawn as sampled material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The ground surface followed at the monitoring pipes belonged to the peat
    lawn of a documented string fen. The GOLD pathway identifies the habitat and gives
    no specimen linkage to Québec.
- assessment_id: A2
  area: graph
  topic: Site-specific intervention and direct physical displacement
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The investigators deliberately drained one pool. The 15 cm and 2 cm values
    are changes over the same period at the experimental and reference lawns. The
    other transect positions supply no independent drainage replicates.
- assessment_id: A3
  area: completeness
  topic: An independent field comparison alongside the existing incubation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The Québec intervention adds new physical evidence alongside the Victor
    Fen incubation. It does not change the resolved four-owner finding F28, the identity
    or the native definition.
findings:
- finding_id: F1
  issue_key: gold-7aa9e7da9a-quebec-fen-lawn-subsidence
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Missing field record of peat lawn subsidence after water-table drawdown
  description: The native graph describes an incubation of surface peat from Victor
    Fen. An independent intervention on one Québec string-fen pool yielded a directly
    measured physical response and a contemporaneous unmanipulated lawn comparison.
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Fen peat soil causal graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the Québec fen field graph, its native event and a session history.
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Fen peat soil causal graph overlay
  acceptance_checks:
  - Verify the 15 cm and 2 cm lawn values, the same observation interval, experimental
    drawdown date and Fig. 2 marker reference.
  - Reproduce the projected study with the forced owner canary, retaining all previous
    record fields, the Victor Fen graph, its events and source rows.
limitations:
- One pool per drainage condition in one remnant fen. The multiple piezometers and
  repeated readings supplied measurements within each pool. The paper provides no
  uncertainty on the monitored lawn subsidence.
- No fraction of the 15 cm displacement is assigned to compression, oxidation or water
  loss. The separate ridge and mat observations and the older drainage site do not
  enter the selected comparison.
- Harvested and previously harvested peat fields bordered the remnant. The reference
  pool received no experimental drainage.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T160525Z-peat-soil-material-perturbation-contexts
  relationship: Original four-material peat-graph review including the Victor Fen
    study.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Application follow-up with the resolved four-owner finding F28.
```
