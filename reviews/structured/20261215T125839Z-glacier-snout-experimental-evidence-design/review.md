# Study setting of the glacier-ice laboratory tracer assay

- Review: 20261215T125839Z-glacier-snout-experimental-evidence-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:56:47Z
- Finished UTC: 2026-12-15T12:58:39.164175Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The fraction of added acetate label recovered as carbon dioxide was higher in amended glacier-ice material than in the unamended comparator at the final measurement. Both preparations underwent the same temperature course. The scoped evidence items currently use OTHER.

## Scope And Provenance

The setting and response evidence in one current graph.

Selection: One of two controlled environmental experiments selected by an audit of the frozen soil-priority cohort.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001529 | data/habitats/terrestrial/glacier_snout.yaml | generated | glacier snout |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-strict | passed | True | ENVO:01001529 | Both complete baseline records pass. |
| glacier_snout-baseline | passed | True | ENVO:01001529 | The current mechanism overlay validates. |
| glacier_snout-candidate | passed | True | ENVO:01001529 | The proposed study-setting annotations validate. |
| projected-strict | passed | True | ENVO:01001529 | Both native projected records pass. Only the selected two of 3218 owner concepts change. |

## Scientific And Domain Assessments

### Field source and experimental material

provenance: supported. Targets: ENVO:01001529.

The frozen priority list includes glacier snout through GOLD node 7972 under the terrestrial soil branch. Skidmore and colleagues sampled ice from the terminus. Skidmore, Foght and Sharp (2000) distinguished terminus glacier ice collected in 1997 and held frozen from separately collected basal ice. The selected response came from a laboratory tracer assay on thawed glacier-ice material.

### Recorded measurement and comparator

evidence: supported. Targets: ENVO:01001529.

The fraction of added acetate label recovered as carbon dioxide was higher in amended glacier-ice material than in the unamended comparator at the final measurement. Both preparations underwent the same temperature course.

### Study design on the selected edges

graph: concern. Targets: ENVO:01001529.

The paper measured conversion of a labeled substrate in detached, prepared ice material. IN_VITRO identifies the controlled ex situ assay. The native Leptosol graph uses the same class for a soil-derived biochemical response. The predicates describe the imposed experimental treatment and its measured outcome. The source supports this setting. IN_VITRO describes the experiment more specifically than OTHER.

## Findings

### F1: The generic evidence type obscures the experimental setting

minor / open / confirmed; issue key: glacier-snout-experimental-evidence-design.

The source describes the experimental setting directly. The generic type leaves the controlled design unrepresented in the structured evidence.

## Recommended Actions And Acceptance Checks

### A1

Assign IN_VITRO to the experimental context and measured response.

- Keep all graph, node and edge identifiers, comparator, result direction and citations.
- Check the complete generated record against the source-checked proposal and its authentic appended event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/glacier_snout.yaml; Complete generated record and each current graph evidence cell | supports | The evidence items use OTHER for a specifically documented experiment. Every current edge has SUPPORT. |
| E2 | https://doi.org/10.1128/AEM.66.8.3214-3220.2000; Skidmore, Foght and Sharp (2000), Methods pp. 3215–3216, collection and later laboratory incubations | supports | Skidmore, Foght and Sharp (2000) distinguished terminus glacier ice collected in 1997 and held frozen from separately collected basal ice. The selected response came from a laboratory tracer assay on thawed glacier-ice material. |
| E3 | https://doi.org/10.1128/AEM.66.8.3214-3220.2000; Original Results pp. 3217–3218 and Figure 3, final open-square and open-circle points | supports | The fraction of added acetate label recovered as carbon dioxide was higher in amended glacier-ice material than in the unamended comparator at the final measurement. Both preparations underwent the same temperature course. |
| E4 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and SupportLevelEnum | supports | The evidence-source field records the study design behind the narrow claim. The findings below cover the existing experiment and measured endpoint. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F16 | context_only | A previous applied review resolved the original graph-addition finding. This assessment addresses the evidence classifications of the existing graph. |
| E6 | curation/causal_graphs/leptosol.yaml; Comparator for study design only | supports | The paper measured conversion of a labeled substrate in detached, prepared ice material. IN_VITRO identifies the controlled ex situ assay. The native Leptosol graph uses the same class for a soil-derived biochemical response. |
| E7 | data/raw/gold_ecosystem_paths.tsv; Exact GOLD source path in the generated record | supports | The frozen priority list includes glacier snout through GOLD node 7972 under the terrestrial soil branch. Skidmore and colleagues sampled ice from the terminus. |

## Limits And Additional Notes

- The comparison concerns labeled-substrate conversion by prepared glacier-ice material. The original paper does not give independent field replication or a figure-specific error estimate for the selected endpoint. A temperature effect, total carbon flux and an organism-specific mechanism remain outside the claim. The two native edges are supported and no reserve hypothesis edge is present.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup F16.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T125839Z-glacier-snout-experimental-evidence-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study setting of the glacier-ice laboratory tracer assay
started_at: '2026-12-15T12:56:47Z'
finished_at: '2026-12-15T12:58:39.164175Z'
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
  - path: curation/causal_graphs/glacier_snout.yaml
    sha256: b47acd4ea5e4a577d2179c07a71eeaf178d49377cccb4550259556ef87871a67
    role: context
  - path: curation/causal_graphs/leptosol.yaml
    sha256: 0e1109d19fba1def1ccf1a595701d61068b81d3e13069163e2247e1dcb16f0f9
    role: context
  - path: data/habitats/terrestrial/glacier_snout.yaml
    sha256: be4ee588c7fd4b71a9caec7497d271861832aa60f17ba12f2ff8bcb8fa889eaf
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T032852Z-glacier-snout-ice-tracer-and-parent/review.yaml
    sha256: 706a528b3067e85ca0b5f192152ffda47d1329401fdf2c2a11905655d706d202
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01001529
  path: data/habitats/terrestrial/glacier_snout.yaml
  kind: generated
  label: glacier snout
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative mechanism overlay
summary: The fraction of added acetate label recovered as carbon dioxide was higher
  in amended glacier-ice material than in the unamended comparator at the final measurement.
  Both preparations underwent the same temperature course. The scoped evidence items
  currently use OTHER.
scope:
  description: The setting and response evidence in one current graph.
  selection: One of two controlled environmental experiments selected by an audit
    of the frozen soil-priority cohort.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001529
checks:
- check_id: C1
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/marine_lake.yaml data/habitats/terrestrial/glacier_snout.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: Both complete baseline records pass.
- check_id: C2
  name: glacier_snout-baseline
  command: just validate-causal curation/causal_graphs/glacier_snout.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: The current mechanism overlay validates.
- check_id: C3
  name: glacier_snout-candidate
  command: just validate-causal .temp/palau-glacier/glacier_snout.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: The proposed study-setting annotations validate.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/palau-glacier/marine_lake-record.yaml .temp/palau-glacier/glacier_snout-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: Both native projected records pass. Only the selected two of 3218 owner
    concepts change.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/glacier_snout.yaml
  locator: Complete generated record and each current graph evidence cell
  summary: The evidence items use OTHER for a specifically documented experiment.
    Every current edge has SUPPORT.
  support: supports
  accessed_at: '2026-12-15T12:58:39.156014Z'
  snapshot_sha256: b47acd4ea5e4a577d2179c07a71eeaf178d49377cccb4550259556ef87871a67
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.66.8.3214-3220.2000
  locator: Skidmore, Foght and Sharp (2000), Methods pp. 3215–3216, collection and
    later laboratory incubations
  summary: Skidmore, Foght and Sharp (2000) distinguished terminus glacier ice collected
    in 1997 and held frozen from separately collected basal ice. The selected response
    came from a laboratory tracer assay on thawed glacier-ice material.
  support: supports
  accessed_at: '2026-12-15T12:58:39.156350Z'
  snapshot_sha256: 4dfdee95e9a07beecdf67fc4d9c9d2404bb3dc526f351d9beb836cf123dfac3f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.66.8.3214-3220.2000
  locator: Original Results pp. 3217–3218 and Figure 3, final open-square and open-circle
    points
  summary: The fraction of added acetate label recovered as carbon dioxide was higher
    in amended glacier-ice material than in the unamended comparator at the final
    measurement. Both preparations underwent the same temperature course.
  support: supports
  accessed_at: '2026-12-15T12:58:39.157772Z'
  snapshot_sha256: 4dfdee95e9a07beecdf67fc4d9c9d2404bb3dc526f351d9beb836cf123dfac3f
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and SupportLevelEnum
  summary: The evidence-source field records the study design behind the narrow claim.
    The findings below cover the existing experiment and measured endpoint.
  support: supports
  accessed_at: '2026-12-15T12:58:39.159021Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F16
  summary: A previous applied review resolved the original graph-addition finding.
    This assessment addresses the evidence classifications of the existing graph.
  support: context_only
  accessed_at: '2026-12-15T12:58:39.159662Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/leptosol.yaml
  locator: Comparator for study design only
  summary: The paper measured conversion of a labeled substrate in detached, prepared
    ice material. IN_VITRO identifies the controlled ex situ assay. The native Leptosol
    graph uses the same class for a soil-derived biochemical response.
  support: supports
  accessed_at: '2026-12-15T12:58:39.160452Z'
  snapshot_sha256: 0e1109d19fba1def1ccf1a595701d61068b81d3e13069163e2247e1dcb16f0f9
- evidence_id: E7
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact GOLD source path in the generated record
  summary: The frozen priority list includes glacier snout through GOLD node 7972
    under the terrestrial soil branch. Skidmore and colleagues sampled ice from the
    terminus.
  support: supports
  accessed_at: '2026-12-15T12:58:39.160670Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
assessments:
- assessment_id: A1
  area: provenance
  topic: Field source and experimental material
  outcome: supported
  target_ids:
  - ENVO:01001529
  evidence_ids:
  - E1
  - E2
  - E7
  summary: The frozen priority list includes glacier snout through GOLD node 7972
    under the terrestrial soil branch. Skidmore and colleagues sampled ice from the
    terminus. Skidmore, Foght and Sharp (2000) distinguished terminus glacier ice
    collected in 1997 and held frozen from separately collected basal ice. The selected
    response came from a laboratory tracer assay on thawed glacier-ice material.
- assessment_id: A2
  area: evidence
  topic: Recorded measurement and comparator
  outcome: supported
  target_ids:
  - ENVO:01001529
  evidence_ids:
  - E2
  - E3
  summary: The fraction of added acetate label recovered as carbon dioxide was higher
    in amended glacier-ice material than in the unamended comparator at the final
    measurement. Both preparations underwent the same temperature course.
- assessment_id: A3
  area: graph
  topic: Study design on the selected edges
  outcome: concern
  target_ids:
  - ENVO:01001529
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: The paper measured conversion of a labeled substrate in detached, prepared
    ice material. IN_VITRO identifies the controlled ex situ assay. The native Leptosol
    graph uses the same class for a soil-derived biochemical response. The predicates
    describe the imposed experimental treatment and its measured outcome. The source
    supports this setting. IN_VITRO describes the experiment more specifically than
    OTHER.
findings:
- finding_id: F1
  issue_key: glacier-snout-experimental-evidence-design
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The generic evidence type obscures the experimental setting
  description: The source describes the experimental setting directly. The generic
    type leaves the controlled design unrepresented in the structured evidence.
  target_ids:
  - ENVO:01001529
  field_paths:
  - causal_graphs[0].edges[0].evidence[0].evidence_source
  - causal_graphs[0].edges[1].evidence[0].evidence_source
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Assign IN_VITRO to the experimental context and measured response.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01001529
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all graph, node and edge identifiers, comparator, result direction and citations.
  - Check the complete generated record against the source-checked proposal and its
    authentic appended event.
limitations:
- The comparison concerns labeled-substrate conversion by prepared glacier-ice material.
  The original paper does not give independent field replication or a figure-specific
  error estimate for the selected endpoint. A temperature effect, total carbon flux
  and an organism-specific mechanism remain outside the claim. The two native edges
  are supported and no reserve hypothesis edge is present.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup
  F16.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T032852Z-glacier-snout-ice-tracer-and-parent
  relationship: Previously assessed the graph addition for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Previously assessed the graph addition for this owner.
```
