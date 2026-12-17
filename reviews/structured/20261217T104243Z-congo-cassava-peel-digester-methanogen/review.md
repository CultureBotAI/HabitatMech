# Dissolved inorganic carbon and methane production by a cassava-peel digester isolate

- Review: 20261217T104243Z-congo-cassava-peel-digester-methanogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:40:09.256451Z
- Finished UTC: 2026-12-17T10:42:43.829136Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A cassava-peel digester in Congo yielded Methanobacterium congolense strain CT. In a later experiment, the deposited strain grew faster and produced methane faster per cell at 4.13 mM dissolved inorganic carbon than at 0.44 mM.

## Scope And Provenance

One cassava-peel digester in Congo and a subsequent culture study of its deposited archaeal isolate.

Selection: This BacDive habitat record has 89 strain-source assertions and lists Methanobacterium congolense among its characteristic taxa. The original species description documents the source digester and the strain deposit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.0180300130 | data/habitats/other/anaerobic_digestor.yaml | generated | anaerobic digester |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.0180300130 | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.0180300130 | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.0180300130 | The native validation passed. |

## Scientific And Domain Assessments

### Digester isolate provenance and inorganic-carbon effects on methane production and growth

evidence: supported. Targets: habitatmech:BACDIVE.0180300130.

Cuzin and colleagues isolated Methanobacterium congolense strain CT from a cassava-peel digester in Congo and deposited the type strain as DSM 7095. Chen and colleagues used the deposited type strain DSM 7095 to measure its responses to dissolved inorganic carbon in batch culture. The maximum measured methane production rate was 0.26 fmol per cell per day at 0.44 mM equilibrium dissolved inorganic carbon and 43.94 at 4.13 mM. The reported growth rates at 0.44 and 4.13 mM equilibrium dissolved inorganic carbon were less than 0.02 and 0.47 per day, respectively.

## Findings

### F1: Two primary studies connect an anaerobic-digester isolate to measured methanogenesis in culture

minor / open / confirmed; issue key: congo-cassava-peel-digester-methanogen.

Cuzin and colleagues isolated Methanobacterium congolense strain CT from a cassava-peel digester in Congo and deposited the type strain as DSM 7095. Chen and colleagues used the deposited type strain DSM 7095 to measure its responses to dissolved inorganic carbon in batch culture. The maximum measured methane production rate was 0.26 fmol per cell per day at 0.44 mM equilibrium dissolved inorganic carbon and 43.94 at 4.13 mM. The reported growth rates at 0.44 and 4.13 mM equilibrium dissolved inorganic carbon were less than 0.02 and 0.47 per day, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Document the source digester and quantify the strain-level responses at the two stated batch conditions.

- Match CT to DSM 7095 in both original publications.
- Check the Table 1 columns, units and DIC contrasts.
- Confirm the regenerated record distinguishes the digester from the experimental cultures.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/anaerobic_digestor.yaml; Native identity and source attestation | supports | This BacDive habitat record has 89 strain-source assertions and lists Methanobacterium congolense among its characteristic taxa. The original species description documents the source digester and the strain deposit. |
| E2 | https://doi.org/10.1099/00207713-51-2-489; Cuzin et al., abstract, origin and type strain | supports | Cuzin and colleagues isolated Methanobacterium congolense strain CT from a cassava-peel digester in Congo and deposited the type strain as DSM 7095. |
| E3 | https://doi.org/10.3389/fbioe.2019.00034; Materials and Methods, Strains and Culture Medium | supports | Chen and colleagues used the deposited type strain DSM 7095 to measure its responses to dissolved inorganic carbon in batch culture. |
| E4 | https://doi.org/10.3389/fbioe.2019.00034; Table 1, equilibrium DIC and maximum methane production rate | supports | The maximum measured methane production rate was 0.26 fmol per cell per day at 0.44 mM equilibrium dissolved inorganic carbon and 43.94 at 4.13 mM. |
| E5 | https://doi.org/10.3389/fbioe.2019.00034; Table 1, equilibrium DIC and growth rate | supports | The reported growth rates at 0.44 and 4.13 mM equilibrium dissolved inorganic carbon were less than 0.02 and 0.47 per day, respectively. |

## Limits And Additional Notes

- The original digester supplied the isolate. The experiment used the deposited strain.
- The numerical comparison describes two conditions. The response across the entire tested range was nonmonotonic.
- The authors measured culture rates per cell. Whole-digester methane flux and responses of other strains were outside the study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T104243Z-congo-cassava-peel-digester-methanogen
kind: record
repository: CultureBotAI/HabitatMech
title: Dissolved inorganic carbon and methane production by a cassava-peel digester
  isolate
started_at: '2026-12-17T10:40:09.256451Z'
finished_at: '2026-12-17T10:42:43.829136Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Matched the strain name and DSM deposit across the two publications
    and checked both Table 1 rows against the original article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A cassava-peel digester in Congo yielded Methanobacterium congolense strain
  CT. In a later experiment, the deposited strain grew faster and produced methane
  faster per cell at 4.13 mM dissolved inorganic carbon than at 0.44 mM.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/anaerobic_digestor.yaml
    sha256: 6b800b8858c545806bf29ca01c260907320256b40df625a8ede9877e192f7fc7
    role: target
targets:
- target_id: habitatmech:BACDIVE.0180300130
  label: anaerobic digester
  path: data/habitats/other/anaerobic_digestor.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anaerobic_digestor.yaml
    role: Authoritative study graph
scope:
  description: One cassava-peel digester in Congo and a subsequent culture study of
    its deposited archaeal isolate.
  selection: This BacDive habitat record has 89 strain-source assertions and lists
    Methanobacterium congolense among its characteristic taxa. The original species
    description documents the source digester and the strain deposit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.0180300130
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/anaerobic_digestor.yaml
  locator: Native identity and source attestation
  summary: This BacDive habitat record has 89 strain-source assertions and lists Methanobacterium
    congolense among its characteristic taxa. The original species description documents
    the source digester and the strain deposit.
  snapshot_sha256: 6b800b8858c545806bf29ca01c260907320256b40df625a8ede9877e192f7fc7
  accessed_at: '2026-12-17T10:42:43.829136Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1099/00207713-51-2-489
  locator: Cuzin et al., abstract, origin and type strain
  summary: Cuzin and colleagues isolated Methanobacterium congolense strain CT from
    a cassava-peel digester in Congo and deposited the type strain as DSM 7095.
  snapshot_sha256: c83b38bcc61161801e2efdb21d53e8077d88c4e8d9fa5ba583d2dafee9f963f0
  accessed_at: '2026-12-17T10:42:43.829136Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2019.00034
  locator: Materials and Methods, Strains and Culture Medium
  summary: Chen and colleagues used the deposited type strain DSM 7095 to measure
    its responses to dissolved inorganic carbon in batch culture.
  snapshot_sha256: ba5f2791f6cd17d82be4c99e4744aefe94da866044443e08d592725624007f6c
  accessed_at: '2026-12-17T10:42:43.829136Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2019.00034
  locator: Table 1, equilibrium DIC and maximum methane production rate
  summary: The maximum measured methane production rate was 0.26 fmol per cell per
    day at 0.44 mM equilibrium dissolved inorganic carbon and 43.94 at 4.13 mM.
  snapshot_sha256: ba5f2791f6cd17d82be4c99e4744aefe94da866044443e08d592725624007f6c
  accessed_at: '2026-12-17T10:42:43.829136Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2019.00034
  locator: Table 1, equilibrium DIC and growth rate
  summary: The reported growth rates at 0.44 and 4.13 mM equilibrium dissolved inorganic
    carbon were less than 0.02 and 0.47 per day, respectively.
  snapshot_sha256: ba5f2791f6cd17d82be4c99e4744aefe94da866044443e08d592725624007f6c
  accessed_at: '2026-12-17T10:42:43.829136Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/anaerobic_digestor.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0180300130
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/congo-cassava-peel-digester-methanogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0180300130
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/congo-cassava-peel-digester-methanogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/congo-cassava-peel-digester-methanogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.0180300130
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Digester isolate provenance and inorganic-carbon effects on methane production
    and growth
  outcome: supported
  summary: Cuzin and colleagues isolated Methanobacterium congolense strain CT from
    a cassava-peel digester in Congo and deposited the type strain as DSM 7095. Chen
    and colleagues used the deposited type strain DSM 7095 to measure its responses
    to dissolved inorganic carbon in batch culture. The maximum measured methane production
    rate was 0.26 fmol per cell per day at 0.44 mM equilibrium dissolved inorganic
    carbon and 43.94 at 4.13 mM. The reported growth rates at 0.44 and 4.13 mM equilibrium
    dissolved inorganic carbon were less than 0.02 and 0.47 per day, respectively.
  target_ids:
  - habitatmech:BACDIVE.0180300130
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: congo-cassava-peel-digester-methanogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two primary studies connect an anaerobic-digester isolate to measured methanogenesis
    in culture
  description: Cuzin and colleagues isolated Methanobacterium congolense strain CT
    from a cassava-peel digester in Congo and deposited the type strain as DSM 7095.
    Chen and colleagues used the deposited type strain DSM 7095 to measure its responses
    to dissolved inorganic carbon in batch culture. The maximum measured methane production
    rate was 0.26 fmol per cell per day at 0.44 mM equilibrium dissolved inorganic
    carbon and 43.94 at 4.13 mM. The reported growth rates at 0.44 and 4.13 mM equilibrium
    dissolved inorganic carbon were less than 0.02 and 0.47 per day, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:BACDIVE.0180300130
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anaerobic_digestor.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Document the source digester and quantify the strain-level responses
    at the two stated batch conditions.
  finding_ids:
  - F1
  acceptance_checks:
  - Match CT to DSM 7095 in both original publications.
  - Check the Table 1 columns, units and DIC contrasts.
  - Confirm the regenerated record distinguishes the digester from the experimental
    cultures.
  target_ids:
  - habitatmech:BACDIVE.0180300130
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anaerobic_digestor.yaml
    role: Authoritative study graph
limitations:
- The original digester supplied the isolate. The experiment used the deposited strain.
- The numerical comparison describes two conditions. The response across the entire
  tested range was nonmonotonic.
- The authors measured culture rates per cell. Whole-digester methane flux and responses
  of other strains were outside the study.
related_reviews: []
```
