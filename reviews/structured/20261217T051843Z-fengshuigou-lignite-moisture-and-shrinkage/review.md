# Experimental moisture and volume changes in Fengshuigou lignite

- Review: 20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:16:40.412352Z
- Finished UTC: 2026-12-17T05:18:43.055624Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Group 4 began at about 25% moisture. After 48 hours of drying, the reported moisture contents were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3. In group 4, mean volume shrinkage was 3.5% in the slow-shrinkage phase of the moisture profile (phase 2) and 14.8% in the final stable phase (phase 4). Shrinkage is expressed relative to specimen volume before drying.

## Scope And Provenance

The experiment followed 18 specimens from one mine under three temperature and humidity combinations. Specimens 4-1, 4-2 and 4-3 were dried under the same conditions with zero, two and four faces covered in wax, respectively.

Selection: Lignite specimens came from the Fengshuigou mine in Inner Mongolia, China. The authors measured the rock after laboratory water saturation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000008 | data/habitats/terrestrial/lignite.yaml | generated | lignite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:2000008 | The native validation passed. |
| overlay | passed | True | ENVO:2000008 | The native validation passed. |
| strict | passed | True | ENVO:2000008 | The native validation passed. |

## Scientific And Domain Assessments

### Physical responses of lignite during drying

evidence: supported. Targets: ENVO:2000008.

The authors weighed the specimens repeatedly and estimated their volumes from scans. Each group 4 specimen had a different number of covered faces. The phase means summarize these same three specimens. The series measures physical changes during laboratory drying of previously saturated rock. The study gives no matched undried group, independent mine replication or per-stage uncertainty for the two reported group averages. The observations cannot assign the effects of covering individual faces independently of specimen differences.

## Findings

### F1: Physical water loss and volume shrinkage of saturated lignite lack an independent graph

minor / open / confirmed; issue key: fengshuigou-lignite-moisture-and-shrinkage.

The GOLD lignite leaf maps directly to the rock and has one biosample association. The maintained curation excludes peat soil as its parent. A separate existing study tested changes in powdered Colombian lignite in broth. Group 4 began at about 25% moisture. After 48 hours of drying, the reported moisture contents were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3. In group 4, mean volume shrinkage was 3.5% in the slow-shrinkage phase of the moisture profile (phase 2) and 14.8% in the final stable phase (phase 4). Shrinkage is expressed relative to specimen volume before drying.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured water loss and shrinkage of Fengshuigou lignite.

- Preserve the previous graph and the GOLD rock identity.
- Distinguish the three individual 48-hour readings from the two group phase means.
- Use direct specimen observations and delimit what is known about in-place rock.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD leaf 6466 | supports | The GOLD lignite leaf maps directly to the rock and has one biosample association. The maintained curation excludes peat soil as its parent. A separate existing study tested changes in powdered Colombian lignite in broth. |
| E2 | reviews/structured/20261211T205818Z-lignite-csb3-operational-responses/review.yaml; Earlier lignite incubation review | supports | The GOLD lignite leaf maps directly to the rock and has one biosample association. The maintained curation excludes peat soil as its parent. A separate existing study tested changes in powdered Colombian lignite in broth. |
| E3 | https://doi.org/10.1021/acsomega.1c05575; Sections 5.1–5.2 and Table 5 | supports | Lignite specimens came from the Fengshuigou mine in Inner Mongolia, China. The authors measured the rock after laboratory water saturation. The experiment followed 18 specimens from one mine under three temperature and humidity combinations. Specimens 4-1, 4-2 and 4-3 were dried under the same conditions with zero, two and four faces covered in wax, respectively. |
| E4 | https://doi.org/10.1021/acsomega.1c05575; Section 2.1 and Figure 1A, group 4 | supports | Group 4 began at about 25% moisture. After 48 hours of drying, the reported moisture contents were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3. |
| E5 | https://doi.org/10.1021/acsomega.1c05575; Sections 2.2–2.3, Equation 1 and Figures 2A and 3A | supports | In group 4, mean volume shrinkage was 3.5% in the slow-shrinkage phase of the moisture profile (phase 2) and 14.8% in the final stable phase (phase 4). Shrinkage is expressed relative to specimen volume before drying. The authors weighed the specimens repeatedly and estimated their volumes from scans. Each group 4 specimen had a different number of covered faces. The phase means summarize these same three specimens. |

## Limits And Additional Notes

- The series measures physical changes during laboratory drying of previously saturated rock. The study gives no matched undried group, independent mine replication or per-stage uncertainty for the two reported group averages. The observations cannot assign the effects of covering individual faces independently of specimen differences.
- The phase 2 value is a phase summary indexed by water content. Figure 3 does not identify it as a separately measured value at precisely 48 hours.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage
kind: record
repository: CultureBotAI/HabitatMech
title: Experimental moisture and volume changes in Fengshuigou lignite
started_at: '2026-12-17T05:16:40.412352Z'
finished_at: '2026-12-17T05:18:43.055624Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reading of the primary paper verified the three
    individual moisture values, their order against the wax-cover assignments in Table
    5, and both group means in the moisture-based phase comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Group 4 began at about 25% moisture. After 48 hours of drying, the reported
  moisture contents were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3.
  In group 4, mean volume shrinkage was 3.5% in the slow-shrinkage phase of the moisture
  profile (phase 2) and 14.8% in the final stable phase (phase 4). Shrinkage is expressed
  relative to specimen volume before drying.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/terrestrial/lignite.yaml
    sha256: 9b4ee5e6731931391aa4f14b5e22681243ffef5ea4b94c45ccf31fed672af493
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T205818Z-lignite-csb3-operational-responses/review.yaml
    sha256: 9653eb1ad83ead1fdec86f9c9a0d4bfcae7366a29cf174be743a8964b6650555
    role: context
targets:
- target_id: ENVO:2000008
  label: lignite
  path: data/habitats/terrestrial/lignite.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
scope:
  description: The experiment followed 18 specimens from one mine under three temperature
    and humidity combinations. Specimens 4-1, 4-2 and 4-3 were dried under the same
    conditions with zero, two and four faces covered in wax, respectively.
  selection: Lignite specimens came from the Fengshuigou mine in Inner Mongolia, China.
    The authors measured the rock after laboratory water saturation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000008
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD leaf 6466
  summary: The GOLD lignite leaf maps directly to the rock and has one biosample association.
    The maintained curation excludes peat soil as its parent. A separate existing
    study tested changes in powdered Colombian lignite in broth.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T05:18:43.055624Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261211T205818Z-lignite-csb3-operational-responses/review.yaml
  locator: Earlier lignite incubation review
  summary: The GOLD lignite leaf maps directly to the rock and has one biosample association.
    The maintained curation excludes peat soil as its parent. A separate existing
    study tested changes in powdered Colombian lignite in broth.
  snapshot_sha256: 9653eb1ad83ead1fdec86f9c9a0d4bfcae7366a29cf174be743a8964b6650555
  accessed_at: '2026-12-17T05:18:43.055624Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1021/acsomega.1c05575
  locator: Sections 5.1–5.2 and Table 5
  summary: Lignite specimens came from the Fengshuigou mine in Inner Mongolia, China.
    The authors measured the rock after laboratory water saturation. The experiment
    followed 18 specimens from one mine under three temperature and humidity combinations.
    Specimens 4-1, 4-2 and 4-3 were dried under the same conditions with zero, two
    and four faces covered in wax, respectively.
  snapshot_sha256: 623089b49cd1dca1890c5cad4aad681b20ca39e87e894ed8bf34e1d9b6932ff4
  accessed_at: '2026-12-17T05:18:43.055624Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1021/acsomega.1c05575
  locator: Section 2.1 and Figure 1A, group 4
  summary: Group 4 began at about 25% moisture. After 48 hours of drying, the reported
    moisture contents were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3.
  snapshot_sha256: 623089b49cd1dca1890c5cad4aad681b20ca39e87e894ed8bf34e1d9b6932ff4
  accessed_at: '2026-12-17T05:18:43.055624Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1021/acsomega.1c05575
  locator: Sections 2.2–2.3, Equation 1 and Figures 2A and 3A
  summary: In group 4, mean volume shrinkage was 3.5% in the slow-shrinkage phase
    of the moisture profile (phase 2) and 14.8% in the final stable phase (phase 4).
    Shrinkage is expressed relative to specimen volume before drying. The authors
    weighed the specimens repeatedly and estimated their volumes from scans. Each
    group 4 specimen had a different number of covered faces. The phase means summarize
    these same three specimens.
  snapshot_sha256: 623089b49cd1dca1890c5cad4aad681b20ca39e87e894ed8bf34e1d9b6932ff4
  accessed_at: '2026-12-17T05:18:43.055624Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lignite.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fengshuigou-lignite-moisture-and-shrinkage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fengshuigou-lignite-moisture-and-shrinkage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fengshuigou-lignite-moisture-and-shrinkage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical responses of lignite during drying
  outcome: supported
  summary: The authors weighed the specimens repeatedly and estimated their volumes
    from scans. Each group 4 specimen had a different number of covered faces. The
    phase means summarize these same three specimens. The series measures physical
    changes during laboratory drying of previously saturated rock. The study gives
    no matched undried group, independent mine replication or per-stage uncertainty
    for the two reported group averages. The observations cannot assign the effects
    of covering individual faces independently of specimen differences.
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: fengshuigou-lignite-moisture-and-shrinkage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Physical water loss and volume shrinkage of saturated lignite lack an independent
    graph
  description: The GOLD lignite leaf maps directly to the rock and has one biosample
    association. The maintained curation excludes peat soil as its parent. A separate
    existing study tested changes in powdered Colombian lignite in broth. Group 4
    began at about 25% moisture. After 48 hours of drying, the reported moisture contents
    were 15.5% for specimen 4-1, 16.5% for 4-2 and 16.3% for 4-3. In group 4, mean
    volume shrinkage was 3.5% in the slow-shrinkage phase of the moisture profile
    (phase 2) and 14.8% in the final stable phase (phase 4). Shrinkage is expressed
    relative to specimen volume before drying.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured water loss and shrinkage of Fengshuigou lignite.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous graph and the GOLD rock identity.
  - Distinguish the three individual 48-hour readings from the two group phase means.
  - Use direct specimen observations and delimit what is known about in-place rock.
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
limitations:
- The series measures physical changes during laboratory drying of previously saturated
  rock. The study gives no matched undried group, independent mine replication or
  per-stage uncertainty for the two reported group averages. The observations cannot
  assign the effects of covering individual faces independently of specimen differences.
- The phase 2 value is a phase summary indexed by water content. Figure 3 does not
  identify it as a separately measured value at precisely 48 hours.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T205818Z-lignite-csb3-operational-responses
  relationship: follows_up
```
