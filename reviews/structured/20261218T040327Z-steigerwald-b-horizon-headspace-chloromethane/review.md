# Review measured residual headspace chloromethane in temperate forest B-horizon soil

- Review: 20261218T040327Z-steigerwald-b-horizon-headspace-chloromethane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:02:10.854248Z
- Finished UTC: 2026-12-18T04:03:27.492785Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 2d shows the residual percentage of the initial headspace chloromethane. The July soil without inhibitor was near 100% at the start, about 58% at 17 hours and about 27% at 28 hours. The late points are approximate readings from the plotted diamonds. At approximately 17 and 28 hours, the KCN-amended companion bottles retained about 99–100% of the initial headspace chloromethane, compared with approximately 58% and 27% in the bottles without inhibitor. The plotted squares and diamonds compare the two treatments at the same sampling times.

## Scope And Provenance

Chaignaud et al. sampled B-horizon soil on 12 July 2016 in the beech-dominated Steigerwald forest in southern Germany. They pooled soil from three field locations. Laboratory bottles of this material received chloromethane, and a parallel set received chloromethane plus KCN. Gas chromatography measured the chloromethane remaining in the headspace.

Selection: The second of four graphs on the temperate forest B horizon covers an experiment on pooled July 2016 subsoil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a3d5890b1e9d52e737602e8df615e92b404974ba.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.711a362a45 | data/habitats/terrestrial/b_horizon_subsoil.yaml | generated | temperate forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |

## Scientific And Domain Assessments

### Interpretation and direction of the Steigerwald subsoil headspace measurements

graph: concern. Targets: habitatmech:GOLD.711a362a45.

At approximately 17 and 28 hours, the KCN-amended companion bottles retained about 99–100% of the initial headspace chloromethane, compared with approximately 58% and 27% in the bottles without inhibitor. The plotted squares and diamonds compare the two treatments at the same sampling times. The three sampling locations contributed to one pool. The Methods refer both to duplicate bottles and to triplicate treatments and controls. The authors give no pairwise significance test or B-horizon determination of the reaction products. The Fig. 2 caption prints a fitted value of 2.72 for the B horizon without a unit.

## Findings

### F1: The Steigerwald graph assigns measured headspace disappearance to a community process

minor / open / confirmed; issue key: steigerwald-b-horizon-headspace-chloromethane.

The native graph links inhibitor treatment to reduced community consumption. Gas chromatography measured residual chloromethane in bottle headspace. The concentration trajectories support a comparison of the percentage remaining under the full treatment. They do not partition the responsible processes.

## Recommended Actions And Acceptance Checks

### ACT1

Represent residual headspace chloromethane as a measured environmental parameter and record the higher percentage remaining in the inhibitor treatment at the same sampling times.

- Record approximate values and the common initial headspace denominator at 17 and 28 hours.
- Separate the pooled July collection and repeated bottle observations from independent field replication.
- Preserve the three independent studies and native curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | PMID:29991765; Materials and methods, site description and first-order rate constants of chloromethane degradation | supports | Chaignaud et al. sampled B-horizon soil on 12 July 2016 in the beech-dominated Steigerwald forest in southern Germany. They pooled soil from three field locations. Laboratory bottles of this material received chloromethane, and a parallel set received chloromethane plus KCN. Gas chromatography measured the chloromethane remaining in the headspace. The three sampling locations contributed to one pool. The Methods refer both to duplicate bottles and to triplicate treatments and controls. The authors give no pairwise significance test or B-horizon determination of the reaction products. The Fig. 2 caption prints a fitted value of 2.72 for the B horizon without a unit. |
| E2 | PMID:29991765; Figure 2d, July 2016 B-horizon diamonds at approximately 17 and 28 hours | supports | Figure 2d shows the residual percentage of the initial headspace chloromethane. The July soil without inhibitor was near 100% at the start, about 58% at 17 hours and about 27% at 28 hours. The late points are approximate readings from the plotted diamonds. |
| E3 | PMID:29991765; Figure 2d, inhibitor-control squares versus July B-horizon diamonds | supports | At approximately 17 and 28 hours, the KCN-amended companion bottles retained about 99–100% of the initial headspace chloromethane, compared with approximately 58% and 27% in the bottles without inhibitor. The plotted squares and diamonds compare the two treatments at the same sampling times. |

## Limits And Additional Notes

- The three sampling locations contributed to one pool. The Methods refer both to duplicate bottles and to triplicate treatments and controls. The authors give no pairwise significance test or B-horizon determination of the reaction products. The Fig. 2 caption prints a fitted value of 2.72 for the B horizon without a unit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T040327Z-steigerwald-b-horizon-headspace-chloromethane
kind: record
repository: CultureBotAI/HabitatMech
title: Review measured residual headspace chloromethane in temperate forest B-horizon
  soil
started_at: '2026-12-18T04:02:10.854248Z'
finished_at: '2026-12-18T04:03:27.492785Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the published Methods and Figure 2d with the measured
    endpoint, paired plotted times and current native relationships.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 2d shows the residual percentage of the initial headspace chloromethane.
  The July soil without inhibitor was near 100% at the start, about 58% at 17 hours
  and about 27% at 28 hours. The late points are approximate readings from the plotted
  diamonds. At approximately 17 and 28 hours, the KCN-amended companion bottles retained
  about 99–100% of the initial headspace chloromethane, compared with approximately
  58% and 27% in the bottles without inhibitor. The plotted squares and diamonds compare
  the two treatments at the same sampling times.
source:
  git_revision: a3d5890b1e9d52e737602e8df615e92b404974ba
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: d775360eca9e12694b7c67be05d594b34605f0578ef4e818f75b6de6e247cda6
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
  - path: data/habitats/terrestrial/b_horizon_subsoil.yaml
    sha256: d6b1f90ba4c02bca613cfd3133b781ef1ebc1976030e95764efa787717c0935e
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
  - path: reviews/structured/20261217T180602Z-bavarian-bw1-soil-dark-carbon-fixation/review.yaml
    sha256: 30230fae12ee0cad2a48e2ae9add6e677dd39de63acc59e02edbd3a6b3624bfa
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.711a362a45
  label: temperate forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
scope:
  description: Chaignaud et al. sampled B-horizon soil on 12 July 2016 in the beech-dominated
    Steigerwald forest in southern Germany. They pooled soil from three field locations.
    Laboratory bottles of this material received chloromethane, and a parallel set
    received chloromethane plus KCN. Gas chromatography measured the chloromethane
    remaining in the headspace.
  selection: The second of four graphs on the temperate forest B horizon covers an
    experiment on pooled July 2016 subsoil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.711a362a45
evidence:
- evidence_id: E1
  kind: primary_source
  reference: PMID:29991765
  locator: Materials and methods, site description and first-order rate constants
    of chloromethane degradation
  summary: Chaignaud et al. sampled B-horizon soil on 12 July 2016 in the beech-dominated
    Steigerwald forest in southern Germany. They pooled soil from three field locations.
    Laboratory bottles of this material received chloromethane, and a parallel set
    received chloromethane plus KCN. Gas chromatography measured the chloromethane
    remaining in the headspace. The three sampling locations contributed to one pool.
    The Methods refer both to duplicate bottles and to triplicate treatments and controls.
    The authors give no pairwise significance test or B-horizon determination of the
    reaction products. The Fig. 2 caption prints a fitted value of 2.72 for the B
    horizon without a unit.
  snapshot_sha256: 66deb74956aac28fc0e3768c4c5aebb53f58b9175f111a2bdb443d4f2803ae95
  accessed_at: '2026-12-18T04:03:27.492785Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:29991765
  locator: Figure 2d, July 2016 B-horizon diamonds at approximately 17 and 28 hours
  summary: Figure 2d shows the residual percentage of the initial headspace chloromethane.
    The July soil without inhibitor was near 100% at the start, about 58% at 17 hours
    and about 27% at 28 hours. The late points are approximate readings from the plotted
    diamonds.
  snapshot_sha256: c5cc5de14b3ee4162ba4ca29e0a0002455552b9009d81fa70d7c9f729cdadd00
  accessed_at: '2026-12-18T04:03:27.492785Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:29991765
  locator: Figure 2d, inhibitor-control squares versus July B-horizon diamonds
  summary: At approximately 17 and 28 hours, the KCN-amended companion bottles retained
    about 99–100% of the initial headspace chloromethane, compared with approximately
    58% and 27% in the bottles without inhibitor. The plotted squares and diamonds
    compare the two treatments at the same sampling times.
  snapshot_sha256: c5cc5de14b3ee4162ba4ca29e0a0002455552b9009d81fa70d7c9f729cdadd00
  accessed_at: '2026-12-18T04:03:27.492785Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-steigerwald-b-horizon/.temp/steigerwald-b-horizon-headspace-chloromethane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-steigerwald-b-horizon/.temp/steigerwald-b-horizon-headspace-chloromethane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-steigerwald-b-horizon/.temp/steigerwald-b-horizon-headspace-chloromethane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Interpretation and direction of the Steigerwald subsoil headspace measurements
  outcome: concern
  summary: At approximately 17 and 28 hours, the KCN-amended companion bottles retained
    about 99–100% of the initial headspace chloromethane, compared with approximately
    58% and 27% in the bottles without inhibitor. The plotted squares and diamonds
    compare the two treatments at the same sampling times. The three sampling locations
    contributed to one pool. The Methods refer both to duplicate bottles and to triplicate
    treatments and controls. The authors give no pairwise significance test or B-horizon
    determination of the reaction products. The Fig. 2 caption prints a fitted value
    of 2.72 for the B horizon without a unit.
  target_ids:
  - habitatmech:GOLD.711a362a45
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: steigerwald-b-horizon-headspace-chloromethane
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The Steigerwald graph assigns measured headspace disappearance to a community
    process
  description: The native graph links inhibitor treatment to reduced community consumption.
    Gas chromatography measured residual chloromethane in bottle headspace. The concentration
    trajectories support a comparison of the percentage remaining under the full treatment.
    They do not partition the responsible processes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent residual headspace chloromethane as a measured environmental
    parameter and record the higher percentage remaining in the inhibitor treatment
    at the same sampling times.
  finding_ids:
  - F1
  acceptance_checks:
  - Record approximate values and the common initial headspace denominator at 17 and
    28 hours.
  - Separate the pooled July collection and repeated bottle observations from independent
    field replication.
  - Preserve the three independent studies and native curation history.
  target_ids:
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
limitations:
- The three sampling locations contributed to one pool. The Methods refer both to
  duplicate bottles and to triplicate treatments and controls. The authors give no
  pairwise significance test or B-horizon determination of the reaction products.
  The Fig. 2 caption prints a fitted value of 2.72 for the B horizon without a unit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T180602Z-bavarian-bw1-soil-dark-carbon-fixation
  relationship: Preserves the separate Bavarian Bw1 carbon-fixation experiment and
    other pre-existing B-horizon studies.
```
