# Desert soil and greenhouse agricultural soil: scoped treatment graphs

- Review: 20261211T133552Z-desert-greenhouse-material-treatment-graphs
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T13:34:51Z
- Finished UTC: 2026-12-11T13:35:52Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two existing material identities are supported by exact native provenance and independently selected experimental sampling contexts. The private four-edge additions retain assay limits and clearly identify reused studies. Only the graph fields change in isolated native regeneration; maintained application remains pending.

## Scope And Provenance

Whole two current generated records, their native ownership and all eight proposed graph edges.

Selection: Two unrepresented material owners from the expanded soil queue whose exact sampled materials match already inspected primary experiments.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |
| habitatmech:GOLD.74d360dcf3 | data/habitats/terrestrial/agricultural_land__3f57770d.yaml | generated | greenhouse agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.e2cd238930 | Observed terminal exit 0; log SHA256 ad291e209ba3eff12151a304874e301acf3754c5a1167c43217179348442c99c |
| baseline-strict | passed | True | habitatmech:GOLD.e2cd238930 | Observed terminal exit 0; log SHA256 c89669a83d42123cb8e5cb0a255c23654de6a9ec663aae862677661327ae80fc |
| candidate-schema | passed | True | habitatmech:GOLD.74d360dcf3 | Observed terminal exit 0; log SHA256 52022dbff1fd610e1363f79882a0388867975addf1620b7136429e6d80811a4e |
| baseline-strict | passed | True | habitatmech:GOLD.74d360dcf3 | Observed terminal exit 0; log SHA256 95a4a4b050d592e2989d8ab62df0b99e0f6f4d9530eab822634d5e3bbb4a1c10 |
| Whole native corpus comparison | passed | True | habitatmech:GOLD.e2cd238930, habitatmech:GOLD.74d360dcf3 | Observed session 78636 terminal exit 0; only two target graph fields change. Complete generated projections read. |
| Applied quality gates | skipped | True | habitatmech:GOLD.e2cd238930, habitatmech:GOLD.74d360dcf3 | Private preparation only. Actual events, histories, canaries, full regeneration and applied quality gates remain pending. Baseline full QC has no terminal result. |

## Scientific And Domain Assessments

### Material context and parents

identity: supported. Targets: habitatmech:GOLD.e2cd238930, habitatmech:GOLD.74d360dcf3.

Retain both qualified soil identities and their broader native parents. The sampled gravelly desert soil and strawberry greenhouse soil fall within those material scopes. No ontology grounding or merge change is required.

### Source units and shared experiments

provenance: supported. Targets: habitatmech:GOLD.e2cd238930, habitatmech:GOLD.74d360dcf3.

Keep original path attestations and counts separate. Preserve the omitted greenhouse zero count and source-label exclusions. Reusing an experiment across compatible habitat owners does not create independent replication.

### Measured treatment responses

graph: supported. Targets: habitatmech:GOLD.e2cd238930, habitatmech:GOLD.74d360dcf3.

The graphs record intervention contrasts and tracer provenance, with direct measured endpoints. They do not infer taxon mediation, gene necessity, viable-cell abundance, universal ecosystem effects or complete biological pathways.

## Findings

### F1: Desert soil lacks the inspected treatment graph

minor / open / confirmed; issue key: desert__f8795d72-scoped-treatment-graph.

Add the four scoped edges from the reinspected primary experiment, with explicit material identity and shared-study provenance. Keep all existing native identity and source-observation fields.

### F2: Greenhouse agricultural soil lacks the inspected treatment graph

minor / open / confirmed; issue key: agricultural_land__3f57770d-scoped-treatment-graph.

Add the four scoped edges from the reinspected primary experiment, with explicit material identity and shared-study provenance. Keep all existing native identity and source-observation fields.

## Recommended Actions And Acceptance Checks

### A1

Apply the privately proved desert soil graph after reassessing the actual application base.

- Re-prove against the actual application base after the conservative thirty-owner batch.
- Append an actual ADD_CAUSAL_GRAPH event and an append-only native graph history.
- Run a forced canary, inspect the complete generated target and preserve all other native content.
- Retain shared-experiment provenance and limits on biological mediation.
- Pass the required causal, strict, evidence, history, reproduction, site and full-QC gates; save a linked applied assessment.

### A2

Apply the privately proved greenhouse agricultural soil graph after reassessing the actual application base.

- Re-prove against the actual application base after the conservative thirty-owner batch.
- Append an actual ADD_CAUSAL_GRAPH event and an append-only native graph history.
- Run a forced canary, inspect the complete generated target and preserve all other native content.
- Retain shared-experiment provenance and limits on biological mediation.
- Pass the required causal, strict, evidence, history, reproduction, site and full-QC gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; Whole desert-soil record, current decisions and definition, GOLD source rows, ontology genus and private generated projection | supports | Retain the minted desert-soil identity, ENVO:00001998 soil parent and two path attestations with separate 66- and 102-ORGANISM counts. The Unclassified source alias has already been merged. The 617-BioSample snapshot is a different observation and unit, not a replacement or additive count. |
| E2 | data/habitats/terrestrial/agricultural_land__3f57770d.yaml; Whole greenhouse-agricultural-soil record, current definition, GOLD path and ontology genus | supports | Retain minted agricultural greenhouse soil under ENVO:00005780 greenhouse soil. The zero frozen organism count is omitted by the generator; the later 17-BioSample observation is not substituted. The broad displaced Agricultural land source label remains provenance, not an exact synonym. |
| E3 | https://doi.org/10.1126/sciadv.adj1989; Krichels et al. 2023 original XML chloroform experiment Methods, corresponding Results and Figure 4 caption | supports | Eight site-D soil samples collected at 0-10 cm beneath separate shrubs were split into paired control and ten-day chloroform treatments. Both groups received labeled nitrate and water. The selected comparison reports 59% lower cumulative N2O after pretreatment, paired t=4.14, df=7, P=0.004; tracer nitrate nitrogen reached N2O in both groups within 25 minutes. These observations do not identify an exact microbial fraction, taxon or complete pathway. |
| E4 | https://doi.org/10.1126/sciadv.adj1989; Original Figure 4 visually reinspected, and original supplementary Table S1 page 4 visually reinspected | supports | Figure 4 supports the lower treated flux and similar tracer trajectories; exact absolute isotope values are not adopted because the plotted ordinate retains an asterisk. Table S1 identifies the Pinto Basin soil as gravelly sand, Thermic Typic Haplargids. This is a sampled desert-soil material, not a bare landform claim. |
| E5 | https://doi.org/10.3390/horticulturae8060476; Yan et al. 2022 original PDF Methods 2.1-2.6, Results 3.1-3.2 and visually reinspected Figure 1 | supports | The Suzhou soil was used for continuous strawberry production. Three plots per treatment compared combined molasses amendment, water saturation and film covering against unamended controls. Immediate measurements support higher KCl-extractable NH4-N and bacterial marker abundance, with lower fungal marker abundance. No random-allocation statement was identified. The graph does not adopt the inconsistent bacterial percentage, infer viable cells or assign predicted ecosystem functions. |
| E6 | src/habitatmech/seed.py; Whole-corpus isolated proof and complete generated projection inspection | supports | Both candidate overlays and baseline records pass schema checks. Across 3219 complete concepts, only the two target causal_graphs fields change; 3217 other concepts are identical. Both complete generated projections were read, preserving identity, counts, status and history. |

## Limits And Additional Notes

- Private preparation only, separate from the conservative thirty-owner batch and its frozen 28-review save plan. No maintained input, actual event, history or scientific-completion credit.
- Same-agent assessment, not independent peer review.
- Whole maintained records and generated projections were read. The private context search also captured descendant desert-path rows; those descendants are context only and are not counted as target attestations.
- The selected primary experiment sections and figures were reinspected. Historical 2025/2026 definition-justification papers were not newly audited; native definitions and independently selected material-specific experiments support this bounded assessment.
- The source studies are already represented on other compatible habitat owners. All such contextualizations refer to the same experiments and must not be counted as independent evidence.
- Fumigation can alter chemistry as well as microbial activity. Tracer incorporation does not identify a complete pathway or an exact microbial source fraction.
- The greenhouse experiment combines several factors; only immediate responses are selected. DNA-marker qPCR does not establish viability or expression. Source percentage arithmetic is not used for effect magnitude.
- No target contains characteristic taxa or physicochemical parameter assertions that require invented filling; no protein-instance claim is selected.
- Originals are locally registered and staged copies match the persisted library objects by SHA256. New catalog lookups found the intended versions, but get attempts failed under the known transport issue. The first greenhouse get used the wrong fulltext kind; a corrected pdf-kind request also failed. No new acquisition or publication success is asserted.
- An exact-ID search of maintained overlays and structured reviews included hidden and ignored files and found no matching target. Broader private research was not claimed absent.
- Full baseline QC remains active. Maintained saving and application are deferred; this private draft must be reassessed against the later application base.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T133552Z-desert-greenhouse-material-treatment-graphs
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Desert soil and greenhouse agricultural soil: scoped treatment graphs'
started_at: '2026-12-11T13:34:51Z'
finished_at: '2026-12-11T13:35:52Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two existing material identities are supported by exact native provenance
  and independently selected experimental sampling contexts. The private four-edge
  additions retain assay limits and clearly identify reused studies. Only the graph
  fields change in isolated native regeneration; maintained application remains pending.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/desert_sand.yaml
    sha256: 38e26267d7c86e0252f2334e39ff784487f9561b611cd100ef29a08b149ecea6
    role: context
  - path: curation/causal_graphs/greenhouse_soil.yaml
    sha256: 82301d0d6c8190b67ba537d0b8c432b86222d5dec2bf1a33950dabd9f27baa97
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/agricultural_land__3f57770d.yaml
    sha256: 61ff9b71629abf22a4079f6653fe5546d0eb053e3bb4e90834c3659469e016b0
    role: target
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: 3fb5e3b8afaf446e37e70d56d3daaab537a27819c5791ca297adb11f4eb64615
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  label: desert soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Identity decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Proposed causal overlay
- target_id: habitatmech:GOLD.74d360dcf3
  path: data/habitats/terrestrial/agricultural_land__3f57770d.yaml
  label: greenhouse agricultural soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Identity decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Proposed causal overlay
scope:
  description: Whole two current generated records, their native ownership and all
    eight proposed graph edges.
  selection: Two unrepresented material owners from the expanded soil queue whose
    exact sampled materials match already inspected primary experiments.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  exclusions:
  - target: Comprehensive mechanisms for every desert or greenhouse agricultural soil
    reason: Selected experimental examples have explicit sampling and treatment scope;
      coverage does not imply universality.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Whole desert-soil record, current decisions and definition, GOLD source
    rows, ontology genus and private generated projection
  summary: Retain the minted desert-soil identity, ENVO:00001998 soil parent and two
    path attestations with separate 66- and 102-ORGANISM counts. The Unclassified
    source alias has already been merged. The 617-BioSample snapshot is a different
    observation and unit, not a replacement or additive count.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: c40b0a8e042d425cb1099a67f9ad65f59b32ffbcae88d4cb181c4d7433ee958d
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__3f57770d.yaml
  locator: Whole greenhouse-agricultural-soil record, current definition, GOLD path
    and ontology genus
  summary: Retain minted agricultural greenhouse soil under ENVO:00005780 greenhouse
    soil. The zero frozen organism count is omitted by the generator; the later 17-BioSample
    observation is not substituted. The broad displaced Agricultural land source label
    remains provenance, not an exact synonym.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: d64b68bf30ef8e4812f978c8c7d0753a74777e1309da9040047153db5edabd66
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.adj1989
  locator: Krichels et al. 2023 original XML chloroform experiment Methods, corresponding
    Results and Figure 4 caption
  summary: Eight site-D soil samples collected at 0-10 cm beneath separate shrubs
    were split into paired control and ten-day chloroform treatments. Both groups
    received labeled nitrate and water. The selected comparison reports 59% lower
    cumulative N2O after pretreatment, paired t=4.14, df=7, P=0.004; tracer nitrate
    nitrogen reached N2O in both groups within 25 minutes. These observations do not
    identify an exact microbial fraction, taxon or complete pathway.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: 76af19bc4538c80c52b68cf4706423ed145b498ca0de531a0a2bf7e519d85862
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.adj1989
  locator: Original Figure 4 visually reinspected, and original supplementary Table
    S1 page 4 visually reinspected
  summary: Figure 4 supports the lower treated flux and similar tracer trajectories;
    exact absolute isotope values are not adopted because the plotted ordinate retains
    an asterisk. Table S1 identifies the Pinto Basin soil as gravelly sand, Thermic
    Typic Haplargids. This is a sampled desert-soil material, not a bare landform
    claim.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: a0e81a7f1f08b00d51673aa608ae6419a10d03c7a4b4b6d12a2a4ef46c1fb1b5
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae8060476
  locator: Yan et al. 2022 original PDF Methods 2.1-2.6, Results 3.1-3.2 and visually
    reinspected Figure 1
  summary: The Suzhou soil was used for continuous strawberry production. Three plots
    per treatment compared combined molasses amendment, water saturation and film
    covering against unamended controls. Immediate measurements support higher KCl-extractable
    NH4-N and bacterial marker abundance, with lower fungal marker abundance. No random-allocation
    statement was identified. The graph does not adopt the inconsistent bacterial
    percentage, infer viable cells or assign predicted ecosystem functions.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: ce31fadc51e72b9ae9462f73c134b4e7b7632bcc1a57f3a43abd17944a6422d0
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Whole-corpus isolated proof and complete generated projection inspection
  summary: Both candidate overlays and baseline records pass schema checks. Across
    3219 complete concepts, only the two target causal_graphs fields change; 3217
    other concepts are identical. Both complete generated projections were read, preserving
    identity, counts, status and history.
  accessed_at: '2026-12-11T13:35:52Z'
  support: supports
  snapshot_sha256: 2d4f2518ea8331e8256fef8fad4e1bd3adbda4b3fa45811fe21622edc066dece
findings:
- finding_id: F1
  issue_key: desert__f8795d72-scoped-treatment-graph
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Desert soil lacks the inspected treatment graph
  description: Add the four scoped edges from the reinspected primary experiment,
    with explicit material identity and shared-study provenance. Keep all existing
    native identity and source-observation fields.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Native overlay to create
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Supported enrichment under the current soil graph goal; an
    absent graph is not a universal schema defect.
- finding_id: F2
  issue_key: agricultural_land__3f57770d-scoped-treatment-graph
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Greenhouse agricultural soil lacks the inspected treatment graph
  description: Add the four scoped edges from the reinspected primary experiment,
    with explicit material identity and shared-study provenance. Keep all existing
    native identity and source-observation fields.
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Native overlay to create
  evidence_ids:
  - E2
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Supported enrichment under the current soil graph goal; an
    absent graph is not a universal schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/desert_soil-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: Observed terminal exit 0; log SHA256 ad291e209ba3eff12151a304874e301acf3754c5a1167c43217179348442c99c
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/desert__f8795d72.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: Observed terminal exit 0; log SHA256 c89669a83d42123cb8e5cb0a255c23654de6a9ec663aae862677661327ae80fc
- check_id: C3
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/greenhouse_agricultural_soil-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  summary: Observed terminal exit 0; log SHA256 52022dbff1fd610e1363f79882a0388867975addf1620b7136429e6d80811a4e
- check_id: C4
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/agricultural_land__3f57770d.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  summary: Observed terminal exit 0; log SHA256 95a4a4b050d592e2989d8ab62df0b99e0f6f4d9530eab822634d5e3bbb4a1c10
- check_id: C5
  name: Whole native corpus comparison
  command: uv run python .temp/soil-causal-20261210/prove_desert_greenhouse_material_graphs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  summary: Observed session 78636 terminal exit 0; only two target graph fields change.
    Complete generated projections read.
- check_id: C6
  name: Applied quality gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  summary: Private preparation only. Actual events, histories, canaries, full regeneration
    and applied quality gates remain pending. Baseline full QC has no terminal result.
assessments:
- assessment_id: A1
  area: identity
  topic: Material context and parents
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Retain both qualified soil identities and their broader native parents.
    The sampled gravelly desert soil and strawberry greenhouse soil fall within those
    material scopes. No ontology grounding or merge change is required.
- assessment_id: A2
  area: provenance
  topic: Source units and shared experiments
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Keep original path attestations and counts separate. Preserve the omitted
    greenhouse zero count and source-label exclusions. Reusing an experiment across
    compatible habitat owners does not create independent replication.
- assessment_id: A3
  area: graph
  topic: Measured treatment responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2cd238930
  - habitatmech:GOLD.74d360dcf3
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: The graphs record intervention contrasts and tracer provenance, with direct
    measured endpoints. They do not infer taxon mediation, gene necessity, viable-cell
    abundance, universal ecosystem effects or complete biological pathways.
actions:
- action_id: A1
  description: Apply the privately proved desert soil graph after reassessing the
    actual application base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Native causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove against the actual application base after the conservative thirty-owner
    batch.
  - Append an actual ADD_CAUSAL_GRAPH event and an append-only native graph history.
  - Run a forced canary, inspect the complete generated target and preserve all other
    native content.
  - Retain shared-experiment provenance and limits on biological mediation.
  - Pass the required causal, strict, evidence, history, reproduction, site and full-QC
    gates; save a linked applied assessment.
- action_id: A2
  description: Apply the privately proved greenhouse agricultural soil graph after
    reassessing the actual application base.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Native causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove against the actual application base after the conservative thirty-owner
    batch.
  - Append an actual ADD_CAUSAL_GRAPH event and an append-only native graph history.
  - Run a forced canary, inspect the complete generated target and preserve all other
    native content.
  - Retain shared-experiment provenance and limits on biological mediation.
  - Pass the required causal, strict, evidence, history, reproduction, site and full-QC
    gates; save a linked applied assessment.
limitations:
- Private preparation only, separate from the conservative thirty-owner batch and
  its frozen 28-review save plan. No maintained input, actual event, history or scientific-completion
  credit.
- Same-agent assessment, not independent peer review.
- Whole maintained records and generated projections were read. The private context
  search also captured descendant desert-path rows; those descendants are context
  only and are not counted as target attestations.
- The selected primary experiment sections and figures were reinspected. Historical
  2025/2026 definition-justification papers were not newly audited; native definitions
  and independently selected material-specific experiments support this bounded assessment.
- The source studies are already represented on other compatible habitat owners. All
  such contextualizations refer to the same experiments and must not be counted as
  independent evidence.
- Fumigation can alter chemistry as well as microbial activity. Tracer incorporation
  does not identify a complete pathway or an exact microbial source fraction.
- The greenhouse experiment combines several factors; only immediate responses are
  selected. DNA-marker qPCR does not establish viability or expression. Source percentage
  arithmetic is not used for effect magnitude.
- No target contains characteristic taxa or physicochemical parameter assertions that
  require invented filling; no protein-instance claim is selected.
- Originals are locally registered and staged copies match the persisted library objects
  by SHA256. New catalog lookups found the intended versions, but get attempts failed
  under the known transport issue. The first greenhouse get used the wrong fulltext
  kind; a corrected pdf-kind request also failed. No new acquisition or publication
  success is asserted.
- An exact-ID search of maintained overlays and structured reviews included hidden
  and ignored files and found no matching target. Broader private research was not
  claimed absent.
- Full baseline QC remains active. Maintained saving and application are deferred;
  this private draft must be reassessed against the later application base.
links:
- https://doi.org/10.1126/sciadv.adj1989
- https://doi.org/10.3390/horticulturae8060476
```
