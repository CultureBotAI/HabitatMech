# Study setting of the marine-lake bottle oxygen experiment

- Review: 20261215T125829Z-marine-lake-experimental-evidence-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:56:47Z
- Finished UTC: 2026-12-15T12:58:29.125275Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Compared with the unamended bottles, the combined amendment increased oxygen consumption in dark bottles and lowered net oxygen production in light bottles. The original OTM bars have different Tukey-group letters for each selected comparison. The scoped evidence items currently use OTHER.

## Scope And Provenance

The setting and response evidence in one current graph.

Selection: One of two controlled environmental experiments selected by an audit of the frozen soil-priority cohort.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600041 | data/habitats/aquatic/marine_lake.yaml | generated | marine lake |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-strict | passed | True | ENVO:03600041 | Both complete baseline records pass. |
| marine_lake-baseline | passed | True | ENVO:03600041 | The current mechanism overlay validates. |
| marine_lake-candidate | passed | True | ENVO:03600041 | The proposed study-setting annotations validate. |
| projected-strict | passed | True | ENVO:03600041 | Both native projected records pass. Only the selected two of 3218 owner concepts change. |

## Scientific And Domain Assessments

### Field source and experimental material

provenance: supported. Targets: ENVO:03600041.

The goal’s frozen priority list includes this water body because the definition mentions tunnels or cracks in soil. The separate GOLD record is marine lake node 5341. Wilson, Abboud and Beman (2017), Methods and Table 1. Surface water from Ongeim’l Tketau, Palau, was enclosed in bottles and redeployed on an in-lake array at the collection depth. Amended and control bottles provided the experimental comparison. The separate GOLD record supplies the native habitat identity.

### Recorded measurement and comparator

evidence: supported. Targets: ENVO:03600041.

Compared with the unamended bottles, the combined amendment increased oxygen consumption in dark bottles and lowered net oxygen production in light bottles. The original OTM bars have different Tukey-group letters for each selected comparison.

### Study design on the selected edges

graph: concern. Targets: ENVO:03600041.

The study retained natural surface water in enclosed vessels deployed on an in-lake array. The native MESOCOSM type covers this controlled enclosure. The existing meadow-soil graph likewise uses MESOCOSM for natural material retained in enclosures under assigned conditions. The predicates describe the imposed experimental treatment and its measured outcome. The source supports this setting. MESOCOSM describes the experiment more specifically than OTHER.

## Findings

### F1: The generic evidence type obscures the experimental setting

minor / open / confirmed; issue key: marine-lake-experimental-evidence-design.

The source describes the experimental setting directly. The generic type leaves the controlled design unrepresented in the structured evidence.

## Recommended Actions And Acceptance Checks

### A1

Assign MESOCOSM to the experimental context and measured response.

- Keep all graph, node and edge identifiers, comparator, result direction and citations.
- Check the complete generated record against the source-checked proposal and its authentic appended event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/marine_lake.yaml; Complete generated record and each current graph evidence cell | supports | The evidence items use OTHER for a specifically documented experiment. Every current edge has SUPPORT. |
| E2 | https://doi.org/10.3389/fmars.2017.00012; Wilson, Abboud and Beman (2017), Methods pp. 3–5, nutrient additions and Table 1 | supports | Wilson, Abboud and Beman (2017), Methods and Table 1. Surface water from Ongeim’l Tketau, Palau, was enclosed in bottles and redeployed on an in-lake array at the collection depth. Amended and control bottles provided the experimental comparison. The separate GOLD record supplies the native habitat identity. |
| E3 | https://doi.org/10.3389/fmars.2017.00012; Results p. 9 and original Figure 6B–C p. 10, OTM rows | supports | Compared with the unamended bottles, the combined amendment increased oxygen consumption in dark bottles and lowered net oxygen production in light bottles. The original OTM bars have different Tukey-group letters for each selected comparison. |
| E4 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and SupportLevelEnum | supports | The evidence-source field records the study design behind the narrow claim. The findings below cover the existing experiment and measured endpoint. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F9 | context_only | A previous applied review resolved the original graph-addition finding. This assessment addresses the evidence classifications of the existing graph. |
| E6 | curation/causal_graphs/meadow_soil.yaml; Comparator for study design only | supports | The study retained natural surface water in enclosed vessels deployed on an in-lake array. The native MESOCOSM type covers this controlled enclosure. The existing meadow-soil graph likewise uses MESOCOSM for natural material retained in enclosures under assigned conditions. |
| E7 | data/raw/gold_ecosystem_paths.tsv; Exact GOLD source path in the generated record | supports | The goal’s frozen priority list includes this water body because the definition mentions tunnels or cracks in soil. The separate GOLD record is marine lake node 5341. |

## Limits And Additional Notes

- This example covers one sampled lake and an enclosed treatment. The study does not isolate an individual nutrient effect, and reduced net oxygen production does not establish inhibition of photosynthesis. The scoped graph contains three supported edges with no reserve hypothesis edge.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup F9.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T125829Z-marine-lake-experimental-evidence-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study setting of the marine-lake bottle oxygen experiment
started_at: '2026-12-15T12:56:47Z'
finished_at: '2026-12-15T12:58:29.125275Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the experiment and existing graph with
    the retained original methods, result and figure or table, and prepared the candidate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/marine_lake.yaml
    sha256: 1524d71fb984b2a4125c19fdcca4aa773fac5cbaac5489f2da7e7a36a0f29354
    role: context
  - path: curation/causal_graphs/meadow_soil.yaml
    sha256: 51302430275aa8e2c38115aa250338ddf8bd4569425ba61af487e8b24388f287
    role: context
  - path: data/habitats/aquatic/marine_lake.yaml
    sha256: b4758b598bd855c8060ff2dc917758b1334ccc73b3521fe1b9ad7d2c88c796ef
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T015153Z-marine-lake-nutrient-oxygen-response/review.yaml
    sha256: 24a9f4ab1fab0ad3199d85e07aaebe618abdfe779a67ef01a4e3634479d4cf2a
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03600041
  path: data/habitats/aquatic/marine_lake.yaml
  kind: generated
  label: marine lake
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Authoritative mechanism overlay
summary: Compared with the unamended bottles, the combined amendment increased oxygen
  consumption in dark bottles and lowered net oxygen production in light bottles.
  The original OTM bars have different Tukey-group letters for each selected comparison.
  The scoped evidence items currently use OTHER.
scope:
  description: The setting and response evidence in one current graph.
  selection: One of two controlled environmental experiments selected by an audit
    of the frozen soil-priority cohort.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600041
checks:
- check_id: C1
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/marine_lake.yaml data/habitats/terrestrial/glacier_snout.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: Both complete baseline records pass.
- check_id: C2
  name: marine_lake-baseline
  command: just validate-causal curation/causal_graphs/marine_lake.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: The current mechanism overlay validates.
- check_id: C3
  name: marine_lake-candidate
  command: just validate-causal .temp/palau-glacier/marine_lake.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: The proposed study-setting annotations validate.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/palau-glacier/marine_lake-record.yaml .temp/palau-glacier/glacier_snout-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: Both native projected records pass. Only the selected two of 3218 owner
    concepts change.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/marine_lake.yaml
  locator: Complete generated record and each current graph evidence cell
  summary: The evidence items use OTHER for a specifically documented experiment.
    Every current edge has SUPPORT.
  support: supports
  accessed_at: '2026-12-15T12:58:29.077191Z'
  snapshot_sha256: 1524d71fb984b2a4125c19fdcca4aa773fac5cbaac5489f2da7e7a36a0f29354
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2017.00012
  locator: Wilson, Abboud and Beman (2017), Methods pp. 3–5, nutrient additions and
    Table 1
  summary: Wilson, Abboud and Beman (2017), Methods and Table 1. Surface water from
    Ongeim’l Tketau, Palau, was enclosed in bottles and redeployed on an in-lake array
    at the collection depth. Amended and control bottles provided the experimental
    comparison. The separate GOLD record supplies the native habitat identity.
  support: supports
  accessed_at: '2026-12-15T12:58:29.077570Z'
  snapshot_sha256: 32c1afb4b4f2579c1c4ab83fe349a088fcba7874ef9c3d7f61f137a2c9513451
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2017.00012
  locator: Results p. 9 and original Figure 6B–C p. 10, OTM rows
  summary: Compared with the unamended bottles, the combined amendment increased oxygen
    consumption in dark bottles and lowered net oxygen production in light bottles.
    The original OTM bars have different Tukey-group letters for each selected comparison.
  support: supports
  accessed_at: '2026-12-15T12:58:29.099952Z'
  snapshot_sha256: 32c1afb4b4f2579c1c4ab83fe349a088fcba7874ef9c3d7f61f137a2c9513451
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and SupportLevelEnum
  summary: The evidence-source field records the study design behind the narrow claim.
    The findings below cover the existing experiment and measured endpoint.
  support: supports
  accessed_at: '2026-12-15T12:58:29.119795Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F9
  summary: A previous applied review resolved the original graph-addition finding.
    This assessment addresses the evidence classifications of the existing graph.
  support: context_only
  accessed_at: '2026-12-15T12:58:29.120294Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/meadow_soil.yaml
  locator: Comparator for study design only
  summary: The study retained natural surface water in enclosed vessels deployed on
    an in-lake array. The native MESOCOSM type covers this controlled enclosure. The
    existing meadow-soil graph likewise uses MESOCOSM for natural material retained
    in enclosures under assigned conditions.
  support: supports
  accessed_at: '2026-12-15T12:58:29.121147Z'
  snapshot_sha256: 51302430275aa8e2c38115aa250338ddf8bd4569425ba61af487e8b24388f287
- evidence_id: E7
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact GOLD source path in the generated record
  summary: The goal’s frozen priority list includes this water body because the definition
    mentions tunnels or cracks in soil. The separate GOLD record is marine lake node
    5341.
  support: supports
  accessed_at: '2026-12-15T12:58:29.121433Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
assessments:
- assessment_id: A1
  area: provenance
  topic: Field source and experimental material
  outcome: supported
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E1
  - E2
  - E7
  summary: The goal’s frozen priority list includes this water body because the definition
    mentions tunnels or cracks in soil. The separate GOLD record is marine lake node
    5341. Wilson, Abboud and Beman (2017), Methods and Table 1. Surface water from
    Ongeim’l Tketau, Palau, was enclosed in bottles and redeployed on an in-lake array
    at the collection depth. Amended and control bottles provided the experimental
    comparison. The separate GOLD record supplies the native habitat identity.
- assessment_id: A2
  area: evidence
  topic: Recorded measurement and comparator
  outcome: supported
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E2
  - E3
  summary: Compared with the unamended bottles, the combined amendment increased oxygen
    consumption in dark bottles and lowered net oxygen production in light bottles.
    The original OTM bars have different Tukey-group letters for each selected comparison.
- assessment_id: A3
  area: graph
  topic: Study design on the selected edges
  outcome: concern
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: The study retained natural surface water in enclosed vessels deployed on
    an in-lake array. The native MESOCOSM type covers this controlled enclosure. The
    existing meadow-soil graph likewise uses MESOCOSM for natural material retained
    in enclosures under assigned conditions. The predicates describe the imposed experimental
    treatment and its measured outcome. The source supports this setting. MESOCOSM
    describes the experiment more specifically than OTHER.
findings:
- finding_id: F1
  issue_key: marine-lake-experimental-evidence-design
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The generic evidence type obscures the experimental setting
  description: The source describes the experimental setting directly. The generic
    type leaves the controlled design unrepresented in the structured evidence.
  target_ids:
  - ENVO:03600041
  field_paths:
  - causal_graphs[0].edges[0].evidence[0].evidence_source
  - causal_graphs[0].edges[1].evidence[0].evidence_source
  - causal_graphs[0].edges[2].evidence[0].evidence_source
  - causal_graphs[0].edges[0].evidence[0].notes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Assign MESOCOSM to the experimental context and measured response.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03600041
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all graph, node and edge identifiers, comparator, result direction and citations.
  - Check the complete generated record against the source-checked proposal and its
    authentic appended event.
limitations:
- This example covers one sampled lake and an enclosed treatment. The study does not
  isolate an individual nutrient effect, and reduced net oxygen production does not
  establish inhibition of photosynthesis. The scoped graph contains three supported
  edges with no reserve hypothesis edge.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup
  F9.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T015153Z-marine-lake-nutrient-oxygen-response
  relationship: Previously assessed the graph addition for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Previously assessed the graph addition for this owner.
```
