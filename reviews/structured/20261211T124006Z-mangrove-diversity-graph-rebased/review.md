# Mangrove soil graphs: community-diversity representation correction — reconciled identities

- Review: 20261211T124006Z-mangrove-diversity-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:40:06Z
- Finished UTC: 2026-12-11T12:40:06Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The marine intertidal source now has a qualified native soil definition, remains distinct from ENVO:02000138, and retains that broader material parent. Its current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch annotation. All 50 ORGANISM assertions, both existing experimental graphs and their prior events remain unchanged. Repair only the diversity-node representation in the two existing mangrove graphs. Preserve current identities, definitions, all non-graph fields, every graph/edge ID, evidence and previous events.

## Scope And Provenance

Current complete records with every upstream identity delta inspected and previously reviewed graph science retained.

Selection: Explicit current owners in the proven thirty-record graph batch.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.abc3a7c55b | data/habitats/aquatic/mangrove_soil.yaml | generated | marine intertidal mangrove soil |
| ENVO:02000138 | data/habitats/terrestrial/mangrove_biome_soil.yaml | generated | mangrove biome soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete joint native projection | passed | True | habitatmech:GOLD.abc3a7c55b, ENVO:02000138 | Observed terminal exit 0; these current owners change only in causal_graphs, with all non-graph fields preserved. |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.abc3a7c55b, ENVO:02000138 | Still running at the captured commit. Fresh applied candidate gates remain required. |

## Scientific And Domain Assessments

### Biological assemblage versus diversity statistic

graph: concern. Targets: habitatmech:GOLD.abc3a7c55b, ENVO:02000138.

The indices summarize the same community and require distinct response predicates, not physicochemical node types or duplicated assemblages.

### Treatment contrast and original scope

evidence: supported. Targets: habitatmech:GOLD.abc3a7c55b, ENVO:02000138.

N-factor diversity responses, replication and factorial scope remain supported. No abundance decline, serial diversity-to-biomass mechanism, taxon mediation or field extrapolation is added.

### Native record boundaries and prior findings

identity: supported. Targets: habitatmech:GOLD.abc3a7c55b, ENVO:02000138.

The marine intertidal source now has a qualified native soil definition, remains distinct from ENVO:02000138, and retains that broader material parent. Its current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch annotation. All 50 ORGANISM assertions, both existing experimental graphs and their prior events remain unchanged.

## Findings

### F1: A source setting or material is emitted as a strict superclass

major / resolved / confirmed; issue key: habitatmech-gold.abc3a7c55b-context-parent.

Historical finding: GOLD.abc3a7c55b retains the mangrove-soil source and 50 ORGANISM assertions. Mangrove-biome soil ENVO:02000138 is a supported broader material; the intertidal region is context, not a material genus. Preserve the independently justified soil parent. Unsupported GOLD contributions: habitatmech:GOLD.115edc36f8.

Disposition: The predecessor correction remains present in the exact guarded exclusion row and generated record: only the broader mangrove-soil material parent remains. No new parent edit is proposed.

### F2: Narrow comparison uses an undeclared ontology endpoint

major / resolved / confirmed; issue key: habitatmech-gold.abc3a7c55b-mapping-endpoint.

The historical implicit ontology-parent comparison is no longer emitted on this source. Its explicit native material identity is UNGROUNDED, with the valid broader soil parent represented separately and original observations preserved. No SSSOM/KGX readiness or global endpoint-contract repair is claimed.

Disposition: The explicit material decision and native definition are present in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the captured current record. This resolves the exact local witness through current authoritative inputs, not the shared resolver/schema contract or every other witness of issue #1398. The broader branch quality gate remains running.

### F3: Community diversity indices are modeled as physicochemical habitat parameters

major / open / confirmed; issue key: mangrove-craig-community-diversity-node-types.

Replace the two index-valued nodes in each graph with one explicitly sampled bacterial COMMUNITY. Retain the two stable response edges and express decreases_Shannon_diversity_of and decreases_Simpson_diversity_of toward that assemblage. Retain graph IDs, evidence, treatment scope, unchanged habitat/factor/biomass nodes and prior events. The new community node needs a distinct ID because it denotes an assemblage rather than either former index.

## Recommended Actions And Acceptance Checks

### A1

Repair only the diversity-node representation in the two existing mangrove graphs. Preserve current identities, definitions, all non-graph fields, every graph/edge ID, evidence and previous events.

- Apply only the pinned candidate overlays; preserve every current non-graph field and complete source observations.
- Record 2 actual graph events and 2 append-only session histories; preserve stable identifiers and earlier events.
- Inspect all complete forced canaries and retain every primary-source intervention, endpoint, statistical and access limitation.
- Run required applied schema, causal, ontology, evidence, history, reproduction, site and full quality gates, inspect the entire diff and save linked applied findings. Do not claim global resolution of the endpoint-contract issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/rebased-changed-target-reviews/mangrove-diversity-current-records-and-delta.json; Complete current records and every change since the prior scientific reading | supports | The marine intertidal source now has a qualified native soil definition, remains distinct from ENVO:02000138, and retains that broader material parent. Its current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch annotation. All 50 ORGANISM assertions, both existing experimental graphs and their prior events remain unchanged. Every changed non-graph field and current history contribution was inspected; previous graphs, taxa and parameters are unchanged. Original source observations at this commit: {"habitatmech:GOLD.abc3a7c55b": [{"source": "GOLD", "source_id": "gold.ecosystem:5422", "source_label": "Mangrove soil", "source_path": "Environmental &gt; Aquatic &gt; Marine &gt; Intertidal zone &gt; Mangrove soil", "assertion_count": 50, "assertion_unit": "ORGANISM"}], "ENVO:02000138": [{"source": "GOLD", "source_id": "gold.ecosystem:5799", "source_label": "Mangrove soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Mangrove soil", "mapping_predicate": "skos:closeMatch", "assertion_count": 18, "assertion_unit": "ORGANISM", "notes": "2 GOLD ecosystem node ids share this path; first shown. See data/raw/gold_ecosystem_paths.tsv."}]}. |
| E2 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, ENVIRONMENTAL_PARAMETER, COMMUNITY, STATE and QUALITY descriptions | supports | ENVIRONMENTAL_PARAMETER explicitly denotes a physicochemical habitat axis. COMMUNITY denotes the microbial assemblage; neither a diversity index nor a separate microbial process is that assemblage. STATE and QUALITY are explicitly cellular and do not supply a generic community-diversity node type. A sampled COMMUNITY plus a specific diversity-change predicate expresses the inspected result using the existing schema. |
| E3 | https://doi.org/10.1016/j.soilbio.2020.108076; Craig et al. 2021 original PDF: Methods 2.1-2.2 and 2.4-2.6, Results 3.2-3.3, Table 3 and Figure 5; original pages 5 and 7 visually rechecked | supports | The randomized nutrient-by-oxygen experiment supports decreased Shannon and Simpson diversity with N addition in both oxygen settings. Both indices use the same DNA-based bacterial 16S rRNA V4 dataset from three jars per combination, rarefied to 11993 reads. Table 3 N main effects are F(1,16)=90.55 and 45.26 respectively, both P&lt;0.001, with nonsignificant N interactions. These are two diversity summaries of one sampled assemblage, not physicochemical gradients or independent experiments. The condition-specific biomass-carbon response and its five-jar assay replication are retained. |
| E4 | reviews/structured/20261210T183356Z-mangrove-soil-applied-nitrogen-graphs/review.yaml; Earlier predecessor findings F1/F2 and then-current schema, resolver and issue 1398 observation | supports | At the recorded earlier reading, the context-parent correction remained present, while the minted source still carried narrowMatch under the source-to-record attestation contract. Issue 1398 was open at that reading. The later current material decision and removed annotation are captured separately in E1; repairing this local witness does not establish a global contract fix or authorize issue closure. |
| E5 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Rebased graph-only component and complete thirty-record native projection | supports | Terminal exit 0 observed. For these current owners the proposed change affects only causal_graphs. All present source observations, definitions, parents, statuses, taxa, parameters and prior events remain exact. This scope needs 2 actual graph events and 2 session histories. Earlier proposed identity rows and guards are obsolete after upstream reconciliation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed non-graph field was inspected; prior graph, taxon and parameter bytes and all captured raw input files remain unchanged. Original primary-source observations retain their actual acquisition times and hashes; upstream publication notes were not freshly re-reviewed.
- Both original overlays and generated records were read in full. Original Methods 2.1-2.2 and 2.4-2.6, Results 3.2-3.3 and selected figures/tables were rechecked; pages 5 and 7 were visually inspected. This turn did not reread the complete article bibliography or supplements. Earlier original-source inspection remains contextual evidence.
- The same single-site homogenized collection supplies both record examples. Diversity uses three jars per treatment combination; biomass uses five. Shannon and Simpson remain correlated summaries. No additional replication or mechanistic mediation is claimed.
- The literature catalog returned the exact registered Craig PDF hash. Both the initial pinned get (63953) and escalated cache retrieval (96865) exited 1 with a generic refused-or-failed result; no retrieval success is claimed. Status (91342 exit 0) reports a healthy local cache and a failed latest Drive sync attempt. The existing original and stored hash-named object were independently verified byte-for-byte. The original acquisition records durable import with pending Drive publication. No new download, reimport or publication occurred.
- A bounded current exact-DOI web search showed no article-specific correction or retraction notice; this is not exhaustive. CBORG Tavily read the publisher metadata and abstract, which agree with the original identity but do not substitute for original methods and results.
- No new source file is acquired or uploaded for this correction. All three user-directed local-only source choices remain in force.
- The correction replaces index identities with explicitly named community identities rather than silently reusing an index ID for a different entity. Graph IDs and every edge ID remain stable.
- This same-agent review corrects an error in the earlier curation and does not imply independent review or complete scientific coverage.
- The current projection is private and the committed baseline full gate is running. No maintained graph application, actual event, session history, terminal full pass or completion credit is claimed. Compatible upstream identity work is preserved, not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags do not authorize restricted-source redistribution or branch publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T124006Z-mangrove-diversity-graph-rebased
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Mangrove soil graphs: community-diversity representation correction — reconciled
  identities'
started_at: '2026-12-11T12:40:06Z'
finished_at: '2026-12-11T12:40:06Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up that identifies and corrects an earlier
    modeling error; whole-record and original-evidence reinspection is not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The marine intertidal source now has a qualified native soil definition,
  remains distinct from ENVO:02000138, and retains that broader material parent. Its
  current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch annotation.
  All 50 ORGANISM assertions, both existing experimental graphs and their prior events
  remain unchanged. Repair only the diversity-node representation in the two existing
  mangrove graphs. Preserve current identities, definitions, all non-graph fields,
  every graph/edge ID, evidence and previous events.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mangrove_biome_soil.yaml
    sha256: 59bc682fdb1bc7a3c8d61d99b61120786c247e19b8acbdebcfe4bbcb3f5d8fef
    role: context
  - path: curation/causal_graphs/mangrove_soil.yaml
    sha256: a849c5ebe71f87c7756635447efb5cba39d576b3bc0d61a53290a59e5c002f9d
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/aquatic/mangrove_soil.yaml
    sha256: 00efd2109ac6626e6d4e36976cf320f224c99fbf7e94512f978391750b3f9e90
    role: target
  - path: data/habitats/terrestrial/mangrove_biome_soil.yaml
    sha256: ee45045a48da09fc856e30a7d500ba99fe3a311f0815761e86a3e291e91215e0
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T182714Z-mangrove-soil-nitrogen-causal-audit/review.yaml
    sha256: 56bdb6d7f79ed5d4e63fd86696d7e79e74d883221348782ae68cf315d8548b13
    role: context
  - path: reviews/structured/20261210T183356Z-mangrove-soil-applied-nitrogen-graphs/review.yaml
    sha256: 9397cdfbb17e7149480d1511958390f5ca5427f31d79273d9d1b967163d7f4e3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.abc3a7c55b
  path: data/habitats/aquatic/mangrove_soil.yaml
  label: marine intertidal mangrove soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Experimental graph addition or scoped correction
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current upstream source identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Current native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Existing guarded context exclusions
- target_id: ENVO:02000138
  path: data/habitats/terrestrial/mangrove_biome_soil.yaml
  label: mangrove biome soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Experimental graph addition or scoped correction
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current upstream source identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Current native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Existing guarded context exclusions
scope:
  description: Current complete records with every upstream identity delta inspected
    and previously reviewed graph science retained.
  selection: Explicit current owners in the proven thirty-record graph batch.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  exclusions:
  - target: Unrelated upstream records and publication notes
    reason: Their complete scientific content was not freshly reviewed. The current
      graph intervention preserves compatible upstream curation.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.abc3a7c55b-context-parent
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: A source setting or material is emitted as a strict superclass
  description: 'Historical finding: GOLD.abc3a7c55b retains the mangrove-soil source
    and 50 ORGANISM assertions. Mangrove-biome soil ENVO:02000138 is a supported broader
    material; the intertidal region is context, not a material genus. Preserve the
    independently justified soil parent. Unsupported GOLD contributions: habitatmech:GOLD.115edc36f8.'
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path and expected-parent guards
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, identity, scope or comparison-contract
    concern.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1269
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T183356Z-mangrove-soil-applied-nitrogen-graphs
    finding_id: F1
  disposition_reason: 'The predecessor correction remains present in the exact guarded
    exclusion row and generated record: only the broader mangrove-soil material parent
    remains. No new parent edit is proposed.'
- finding_id: F2
  issue_key: habitatmech-gold.abc3a7c55b-mapping-endpoint
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Narrow comparison uses an undeclared ontology endpoint
  description: The historical implicit ontology-parent comparison is no longer emitted
    on this source. Its explicit native material identity is UNGROUNDED, with the
    valid broader soil parent represented separately and original observations preserved.
    No SSSOM/KGX readiness or global endpoint-contract repair is claimed.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  field_paths:
  - source_attestations
  - grounding_status
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Explicit mapping endpoints
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Attestation comparison contract
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Severity records the original defect; this bounded resolved
    disposition follows direct inspection of the current committed inputs and generated
    output while preserving predecessor lineage.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1398
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T183356Z-mangrove-soil-applied-nitrogen-graphs
    finding_id: F2
  disposition_reason: 'The explicit material decision and native definition are present
    in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the
    captured current record. This resolves the exact local witness through current
    authoritative inputs, not the shared resolver/schema contract or every other witness
    of issue #1398. The broader branch quality gate remains running.'
- finding_id: F3
  issue_key: mangrove-craig-community-diversity-node-types
  category: graph
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Community diversity indices are modeled as physicochemical habitat parameters
  description: Replace the two index-valued nodes in each graph with one explicitly
    sampled bacterial COMMUNITY. Retain the two stable response edges and express
    decreases_Shannon_diversity_of and decreases_Simpson_diversity_of toward that
    assemblage. Retain graph IDs, evidence, treatment scope, unchanged habitat/factor/biomass
    nodes and prior events. The new community node needs a distinct ID because it
    denotes an assemblage rather than either former index.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  field_paths:
  - causal_graphs.nodes
  - causal_graphs.edges
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Existing graph diversity-node and predicate correction
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Existing graph diversity-node and predicate correction
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  rule_id: 'src/habitatmech/schema/habitatmech.yaml: CausalNodeTypeEnum'
  normalization_reason: The measured treatment responses are supported, but machine-readable
    node categories misstate their biological meaning. Correct representation without
    adding or broadening the experiment.
actions:
- action_id: A1
  description: Repair only the diversity-node representation in the two existing mangrove
    graphs. Preserve current identities, definitions, all non-graph fields, every
    graph/edge ID, evidence and previous events.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Apply only the pinned candidate overlays; preserve every current non-graph field
    and complete source observations.
  - Record 2 actual graph events and 2 append-only session histories; preserve stable
    identifiers and earlier events.
  - Inspect all complete forced canaries and retain every primary-source intervention,
    endpoint, statistical and access limitation.
  - Run required applied schema, causal, ontology, evidence, history, reproduction,
    site and full quality gates, inspect the entire diff and save linked applied findings.
    Do not claim global resolution of the endpoint-contract issue.
checks:
- check_id: C1
  name: Complete joint native projection
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  summary: Observed terminal exit 0; these current owners change only in causal_graphs,
    with all non-graph fields preserved.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  summary: Still running at the captured commit. Fresh applied candidate gates remain
    required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-changed-target-reviews/mangrove-diversity-current-records-and-delta.json
  locator: Complete current records and every change since the prior scientific reading
  summary: 'The marine intertidal source now has a qualified native soil definition,
    remains distinct from ENVO:02000138, and retains that broader material parent.
    Its current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch
    annotation. All 50 ORGANISM assertions, both existing experimental graphs and
    their prior events remain unchanged. Every changed non-graph field and current
    history contribution was inspected; previous graphs, taxa and parameters are unchanged.
    Original source observations at this commit: {"habitatmech:GOLD.abc3a7c55b": [{"source":
    "GOLD", "source_id": "gold.ecosystem:5422", "source_label": "Mangrove soil", "source_path":
    "Environmental > Aquatic > Marine > Intertidal zone > Mangrove soil", "assertion_count":
    50, "assertion_unit": "ORGANISM"}], "ENVO:02000138": [{"source": "GOLD", "source_id":
    "gold.ecosystem:5799", "source_label": "Mangrove soil", "source_path": "Environmental
    > Terrestrial > Soil > Mangrove soil", "mapping_predicate": "skos:closeMatch",
    "assertion_count": 18, "assertion_unit": "ORGANISM", "notes": "2 GOLD ecosystem
    node ids share this path; first shown. See data/raw/gold_ecosystem_paths.tsv."}]}.'
  accessed_at: '2026-12-11T12:40:06Z'
  support: supports
  snapshot_sha256: 00dc83b4581c8c868e44a2e02f1605b86b73a41cf76071b060d80acab056a7b0
- evidence_id: E2
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, ENVIRONMENTAL_PARAMETER, COMMUNITY, STATE and QUALITY
    descriptions
  summary: ENVIRONMENTAL_PARAMETER explicitly denotes a physicochemical habitat axis.
    COMMUNITY denotes the microbial assemblage; neither a diversity index nor a separate
    microbial process is that assemblage. STATE and QUALITY are explicitly cellular
    and do not supply a generic community-diversity node type. A sampled COMMUNITY
    plus a specific diversity-change predicate expresses the inspected result using
    the existing schema.
  accessed_at: '2026-12-11T07:37:13Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2020.108076
  locator: 'Craig et al. 2021 original PDF: Methods 2.1-2.2 and 2.4-2.6, Results 3.2-3.3,
    Table 3 and Figure 5; original pages 5 and 7 visually rechecked'
  summary: The randomized nutrient-by-oxygen experiment supports decreased Shannon
    and Simpson diversity with N addition in both oxygen settings. Both indices use
    the same DNA-based bacterial 16S rRNA V4 dataset from three jars per combination,
    rarefied to 11993 reads. Table 3 N main effects are F(1,16)=90.55 and 45.26 respectively,
    both P<0.001, with nonsignificant N interactions. These are two diversity summaries
    of one sampled assemblage, not physicochemical gradients or independent experiments.
    The condition-specific biomass-carbon response and its five-jar assay replication
    are retained.
  accessed_at: '2026-12-11T07:37:13Z'
  support: supports
  snapshot_sha256: 73947f6de5211c52c16b8d6b4e37cd06d2e4f5da28a1a3cd95cf49a39947a310
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261210T183356Z-mangrove-soil-applied-nitrogen-graphs/review.yaml
  locator: Earlier predecessor findings F1/F2 and then-current schema, resolver and
    issue 1398 observation
  summary: At the recorded earlier reading, the context-parent correction remained
    present, while the minted source still carried narrowMatch under the source-to-record
    attestation contract. Issue 1398 was open at that reading. The later current material
    decision and removed annotation are captured separately in E1; repairing this
    local witness does not establish a global contract fix or authorize issue closure.
  accessed_at: '2026-12-11T07:37:13Z'
  support: supports
  snapshot_sha256: 9397cdfbb17e7149480d1511958390f5ca5427f31d79273d9d1b967163d7f4e3
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Rebased graph-only component and complete thirty-record native projection
  summary: Terminal exit 0 observed. For these current owners the proposed change
    affects only causal_graphs. All present source observations, definitions, parents,
    statuses, taxa, parameters and prior events remain exact. This scope needs 2 actual
    graph events and 2 session histories. Earlier proposed identity rows and guards
    are obsolete after upstream reconciliation.
  accessed_at: '2026-12-11T12:40:06Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
assessments:
- assessment_id: A1
  area: graph
  topic: Biological assemblage versus diversity statistic
  outcome: concern
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The indices summarize the same community and require distinct response
    predicates, not physicochemical node types or duplicated assemblages.
- assessment_id: A2
  area: evidence
  topic: Treatment contrast and original scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  evidence_ids:
  - E3
  summary: N-factor diversity responses, replication and factorial scope remain supported.
    No abundance decline, serial diversity-to-biomass mechanism, taxon mediation or
    field extrapolation is added.
- assessment_id: A3
  area: identity
  topic: Native record boundaries and prior findings
  outcome: supported
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  - ENVO:02000138
  evidence_ids:
  - E1
  - E5
  summary: The marine intertidal source now has a qualified native soil definition,
    remains distinct from ENVO:02000138, and retains that broader material parent.
    Its current status is UNGROUNDED and ITEM-reviewed with no implicit narrowMatch
    annotation. All 50 ORGANISM assertions, both existing experimental graphs and
    their prior events remain unchanged.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed
  non-graph field was inspected; prior graph, taxon and parameter bytes and all captured
  raw input files remain unchanged. Original primary-source observations retain their
  actual acquisition times and hashes; upstream publication notes were not freshly
  re-reviewed.
- Both original overlays and generated records were read in full. Original Methods
  2.1-2.2 and 2.4-2.6, Results 3.2-3.3 and selected figures/tables were rechecked;
  pages 5 and 7 were visually inspected. This turn did not reread the complete article
  bibliography or supplements. Earlier original-source inspection remains contextual
  evidence.
- The same single-site homogenized collection supplies both record examples. Diversity
  uses three jars per treatment combination; biomass uses five. Shannon and Simpson
  remain correlated summaries. No additional replication or mechanistic mediation
  is claimed.
- The literature catalog returned the exact registered Craig PDF hash. Both the initial
  pinned get (63953) and escalated cache retrieval (96865) exited 1 with a generic
  refused-or-failed result; no retrieval success is claimed. Status (91342 exit 0)
  reports a healthy local cache and a failed latest Drive sync attempt. The existing
  original and stored hash-named object were independently verified byte-for-byte.
  The original acquisition records durable import with pending Drive publication.
  No new download, reimport or publication occurred.
- A bounded current exact-DOI web search showed no article-specific correction or
  retraction notice; this is not exhaustive. CBORG Tavily read the publisher metadata
  and abstract, which agree with the original identity but do not substitute for original
  methods and results.
- No new source file is acquired or uploaded for this correction. All three user-directed
  local-only source choices remain in force.
- The correction replaces index identities with explicitly named community identities
  rather than silently reusing an index ID for a different entity. Graph IDs and every
  edge ID remain stable.
- This same-agent review corrects an error in the earlier curation and does not imply
  independent review or complete scientific coverage.
- The current projection is private and the committed baseline full gate is running.
  No maintained graph application, actual event, session history, terminal full pass
  or completion credit is claimed. Compatible upstream identity work is preserved,
  not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags
  do not authorize restricted-source redistribution or branch publication.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T183356Z-mangrove-soil-applied-nitrogen-graphs
  relationship: Carries historical findings and adds the newly identified node-type
    correction
links:
- https://doi.org/10.1016/j.soilbio.2020.108076
- https://github.com/CultureBotAI/HabitatMech/issues/1398
```
