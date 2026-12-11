# Freshwater wetland soil: material identity and bounded nitrate assay — reconciled identities

- Review: 20261211T124001Z-freshwater-wetland-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:40:01Z
- Finished UTC: 2026-12-11T12:40:01Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current native freshwater-wetland-soil definition retains the source mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch annotation and wetland-area superclass are absent. The original one ORGANISM assertion and full source path remain intact. Add the inspected pH 6 nitrate-versus-water assay graph only, preserving the current definition, status, source observations and soil superclass.

## Scope And Provenance

Current complete records with every upstream identity delta inspected and previously reviewed graph science retained.

Selection: Explicit current owners in the proven thirty-record graph batch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fc35741739 | data/habitats/aquatic/soil__b5a2e0b1.yaml | generated | freshwater wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete joint native projection | passed | True | habitatmech:GOLD.fc35741739 | Observed terminal exit 0; these current owners change only in causal_graphs, with all non-graph fields preserved. |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.fc35741739 | Still running at the captured commit. Fresh applied candidate gates remain required. |

## Scientific And Domain Assessments

### Qualified soil material and area context

identity: supported. Targets: habitatmech:GOLD.fc35741739.

The current native freshwater-wetland-soil definition retains the source mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch annotation and wetland-area superclass are absent. The original one ORGANISM assertion and full source path remain intact.

### Nitrate pulse and assay N2O

graph: supported. Targets: habitatmech:GOLD.fc35741739.

The controlled pH 6 contrast supports detectable versus below-detection headspace N2O. Do not infer field emissions, an exclusive biological pathway, numerical effect size or an unreported significance test.

### Separate source counts and repeated experiment

provenance: supported. Targets: habitatmech:GOLD.fc35741739.

One ORGANISM assertion, 141 context BioSamples and 112 triad samples are different populations. This graph and the existing vernal-pool graph reuse the same experiment.

## Findings

### F1: NARROW comparison endpoint is ambiguous under the attestation contract

major / resolved / confirmed; issue key: habitatmech-gold.fc35741739-mapping-endpoint-contract.

The historical implicit ontology-parent comparison is no longer emitted on this source. Its explicit native material identity is UNGROUNDED, with the valid broader soil parent represented separately and original observations preserved. No SSSOM/KGX readiness or global endpoint-contract repair is claimed.

Disposition: The explicit material decision and native definition are present in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the captured current record. This resolves the exact local witness through current authoritative inputs, not the shared resolver/schema contract or every other witness of issue #1398. The broader branch quality gate remains running.

### F2: GOLD context does not justify a strict habitat superclass

major / resolved / confirmed; issue key: habitatmech-gold.fc35741739-gold-context-parent.

The current native freshwater-wetland-soil definition has soil as its sole broader parent; the wetland-area context is no longer asserted as a material superclass. The original source mint, wording, one ORGANISM count and full path are preserved.

Disposition: The explicit material decision and native definition are present in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the captured current record. This resolves the exact local witness through current authoritative inputs, not the shared resolver/schema contract or every other witness of issue #1398. The broader branch quality gate remains running.

### F4: The material lacks an inspected experimental graph example

major / open / confirmed; issue key: freshwater-wetland-soil-supported-assay-gap.

Under the active causal-curation goal, add the narrowly scoped pH 6 nitrate versus water assay response. Preserve imposed acetylene/anoxia, mixed substrates, below-detection controls, six-jar replication and the absence of a reported between-N-treatment significance test. Reuse of the vernal-pool experiment is not independent evidence.

## Recommended Actions And Acceptance Checks

### A1

Add the inspected pH 6 nitrate-versus-water assay graph only, preserving the current definition, status, source observations and soil superclass.

- Apply only the pinned candidate overlays; preserve every current non-graph field and complete source observations.
- Record 1 actual graph event and 1 append-only session history; preserve stable identifiers and earlier events.
- Inspect all complete forced canaries and retain every primary-source intervention, endpoint, statistical and access limitation.
- Run required applied schema, causal, ontology, evidence, history, reproduction, site and full quality gates, inspect the entire diff and save linked applied findings. Do not claim global resolution of the endpoint-contract issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/rebased-changed-target-reviews/freshwater-wetland-soil-current-records-and-delta.json; Complete current records and every change since the prior scientific reading | supports | The current native freshwater-wetland-soil definition retains the source mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch annotation and wetland-area superclass are absent. The original one ORGANISM assertion and full source path remain intact. Every changed non-graph field and current history contribution was inspected; previous graphs, taxa and parameters are unchanged. Original source observations at this commit: {"habitatmech:GOLD.fc35741739": [{"source": "GOLD", "source_id": "gold.ecosystem:5376", "source_label": "Soil", "source_path": "Environmental &gt; Aquatic &gt; Freshwater &gt; Wetlands &gt; Soil", "assertion_count": 1, "assertion_unit": "ORGANISM"}]}. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=freshwater%20wetland%20soil&amp;ontology=envo&amp;rows=100; Validated complete public OLS response; exact native soil, wetland-area and gleysol definitions and hierarchy | supports | The bounded ENVO query returns zero documents. A broader wetland-soil query via Tavily displays ten labels; gleysol requires gleyic morphology and the other displayed candidates are ecosystems or areas. This does not establish a globally exhaustive absence. Native ENVO:00001998 is the soil genus; ENVO:00000043 is a vegetated area and is not a material superclass. |
| E3 | https://doi.org/10.1111/j.1574-6941.2012.01397.x; Carrino-Kyker et al. 2012 PMID:22530997; original soil collection/design, potential-denitrification assay, selected Results and original Figure 3 | supports | Four flooded vernal-pool soils were premixed into replicated soil-sand-leaf microcosms. At pH 6, nitrate addition gives detectable acetylene-block headspace N2O on days 30/31, while water controls are below detection. Six jars per treatment are mixture replicates. Figure 3 P values compare pH within nitrate treatments, not nitrate versus water. Original Methods place the microcosm ion concentrations in the freshwater range. The example supports the proposed soil-material boundary and a bounded assay response, without field flux or microbial mediation. |
| E4 | reviews/structured/20261012T142054Z-soil__b5a2e0b1/review.yaml; Earlier prior-review reading: summary, assessments, complete findings/actions, selected source context and then-current resolver | supports | At the recorded earlier reading, two prior open findings identified the undeclared narrow-match endpoint and wetland-area context parent. The proposed native definition would remove this witness from the implicit narrow route and retain soil as genus. The current committed implementation is separately captured in E1; this historical observation does not assert a global contract repair or authorize issue closure. |
| E5 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Rebased graph-only component and complete thirty-record native projection | supports | Terminal exit 0 observed. For these current owners the proposed change affects only causal_graphs. All present source observations, definitions, parents, statuses, taxa, parameters and prior events remain exact. This scope needs 1 actual graph event and 1 session history. Earlier proposed identity rows and guards are obsolete after upstream reconciliation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed non-graph field was inspected; prior graph, taxon and parameter bytes and all captured raw input files remain unchanged. Original primary-source observations retain their actual acquisition times and hashes; upstream publication notes were not freshly re-reviewed.
- The whole current record and private graph were read, as were all captured current source/triad/study rows. Prior summary, assessments and complete findings/actions were inspected; the large prior ancestor-evidence dump was not wholly reread. Current native inputs supplied the assessment.
- The original 2012 PDF was reused locally and hash-verified. Soil collection, treatment, assay methods and selected Results were reread; original page 6 Figure 3 was visually inspected. This follow-up did not reread the whole bibliography or supplementary files. Earlier whole-main-text inspection remains contextual evidence.
- The paper reports random placement and rotation of jars. It does not state randomized treatment assignment in the selected methods. Soil was premixed, and the gas endpoint also reflects added sand and beech litter. No exclusive soil-organism mediation or isotope-resolved nitrate fate is asserted.
- OLS original acquisition 7693, exit 0 followed catalog 83632 returning {} and get 41065, exit 1. Ingest 29464, exit 2 durably stored the validated 243-byte response; Drive publication is pending. The broader Tavily extraction showed ten term labels but mangled IRIs and is discovery evidence, not an original JSON snapshot.
- Hidden-and-ignored-inclusive searches covered maintained records, exact tables and prior review/history/research surfaces. No exact identifier/path reference was found in tests with ignored files included; that bounded text search does not establish that no indirect regression could apply.
- The original 2012 PDF is licensed and remains private/unregistered as before. No new redistribution, paid access, source upload or user-permission request was made for it. All three explicitly local-only sources remain local.
- This is same-agent curation, not independent peer review. A laboratory example does not exhaust freshwater-wetland mechanisms or validate every source-associated organism.
- The current projection is private and the committed baseline full gate is running. No maintained graph application, actual event, session history, terminal full pass or completion credit is claimed. Compatible upstream identity work is preserved, not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags do not authorize restricted-source redistribution or branch publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T124001Z-freshwater-wetland-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Freshwater wetland soil: material identity and bounded nitrate assay — reconciled
  identities'
started_at: '2026-12-11T12:40:01Z'
finished_at: '2026-12-11T12:40:01Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent record, source and original experiment assessment;
    independently checked against selected overlapping curation inputs, not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The current native freshwater-wetland-soil definition retains the source
  mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch annotation
  and wetland-area superclass are absent. The original one ORGANISM assertion and
  full source path remain intact. Add the inspected pH 6 nitrate-versus-water assay
  graph only, preserving the current definition, status, source observations and soil
  superclass.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/vernal_pools.yaml
    sha256: 371f60bce8dd3b0ba05a23629cb66ee151b5c5632c3c3b0baf98f78e1a679d7d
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
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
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
  - path: data/habitats/aquatic/soil__b5a2e0b1.yaml
    sha256: fb80134af4c398be574789574ea3a01ff59b9e3903bf787fb0765f9a27e1d506
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: reviews/structured/20261012T142054Z-soil__b5a2e0b1/review.yaml
    sha256: 86f03e07a6de5b81de5d4904f8cd8aef11773476563c4972f8ecb7bc3299b06c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.fc35741739
  path: data/habitats/aquatic/soil__b5a2e0b1.yaml
  label: freshwater wetland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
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
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fc35741739
  exclusions:
  - target: Unrelated upstream records and publication notes
    reason: Their complete scientific content was not freshly reviewed. The current
      graph intervention preserves compatible upstream curation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-changed-target-reviews/freshwater-wetland-soil-current-records-and-delta.json
  locator: Complete current records and every change since the prior scientific reading
  summary: 'The current native freshwater-wetland-soil definition retains the source
    mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch
    annotation and wetland-area superclass are absent. The original one ORGANISM assertion
    and full source path remain intact. Every changed non-graph field and current
    history contribution was inspected; previous graphs, taxa and parameters are unchanged.
    Original source observations at this commit: {"habitatmech:GOLD.fc35741739": [{"source":
    "GOLD", "source_id": "gold.ecosystem:5376", "source_label": "Soil", "source_path":
    "Environmental > Aquatic > Freshwater > Wetlands > Soil", "assertion_count": 1,
    "assertion_unit": "ORGANISM"}]}.'
  accessed_at: '2026-12-11T12:40:01Z'
  support: supports
  snapshot_sha256: 9f1dd35864e4df906537408fa8b308b1382940c78a3522156b35e105392cd065
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=freshwater%20wetland%20soil&ontology=envo&rows=100
  locator: Validated complete public OLS response; exact native soil, wetland-area
    and gleysol definitions and hierarchy
  summary: The bounded ENVO query returns zero documents. A broader wetland-soil query
    via Tavily displays ten labels; gleysol requires gleyic morphology and the other
    displayed candidates are ecosystems or areas. This does not establish a globally
    exhaustive absence. Native ENVO:00001998 is the soil genus; ENVO:00000043 is a
    vegetated area and is not a material superclass.
  accessed_at: '2026-12-11T07:45:25Z'
  support: supports
  snapshot_sha256: c4cfacca0f55d1c70d5fc2a40bdd47f4282fe05b1bd4bcb48dd0754615548f87
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01397.x
  locator: Carrino-Kyker et al. 2012 PMID:22530997; original soil collection/design,
    potential-denitrification assay, selected Results and original Figure 3
  summary: Four flooded vernal-pool soils were premixed into replicated soil-sand-leaf
    microcosms. At pH 6, nitrate addition gives detectable acetylene-block headspace
    N2O on days 30/31, while water controls are below detection. Six jars per treatment
    are mixture replicates. Figure 3 P values compare pH within nitrate treatments,
    not nitrate versus water. Original Methods place the microcosm ion concentrations
    in the freshwater range. The example supports the proposed soil-material boundary
    and a bounded assay response, without field flux or microbial mediation.
  accessed_at: '2026-12-11T07:45:25Z'
  support: supports
  snapshot_sha256: f325783dea9a53006aa9c47178f040f801483626b951b112213a04ebd1c394b8
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261012T142054Z-soil__b5a2e0b1/review.yaml
  locator: 'Earlier prior-review reading: summary, assessments, complete findings/actions,
    selected source context and then-current resolver'
  summary: At the recorded earlier reading, two prior open findings identified the
    undeclared narrow-match endpoint and wetland-area context parent. The proposed
    native definition would remove this witness from the implicit narrow route and
    retain soil as genus. The current committed implementation is separately captured
    in E1; this historical observation does not assert a global contract repair or
    authorize issue closure.
  accessed_at: '2026-12-11T07:45:25Z'
  support: supports
  snapshot_sha256: 86f03e07a6de5b81de5d4904f8cd8aef11773476563c4972f8ecb7bc3299b06c
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Rebased graph-only component and complete thirty-record native projection
  summary: Terminal exit 0 observed. For these current owners the proposed change
    affects only causal_graphs. All present source observations, definitions, parents,
    statuses, taxa, parameters and prior events remain exact. This scope needs 1 actual
    graph event and 1 session history. Earlier proposed identity rows and guards are
    obsolete after upstream reconciliation.
  accessed_at: '2026-12-11T12:40:01Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
findings:
- finding_id: F1
  issue_key: habitatmech-gold.fc35741739-mapping-endpoint-contract
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: NARROW comparison endpoint is ambiguous under the attestation contract
  description: The historical implicit ontology-parent comparison is no longer emitted
    on this source. Its explicit native material identity is UNGROUNDED, with the
    valid broader soil parent represented separately and original observations preserved.
    No SSSOM/KGX readiness or global endpoint-contract repair is claimed.
  target_ids:
  - habitatmech:GOLD.fc35741739
  field_paths:
  - source_attestations.mapping_predicate
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Explicit ITEM material identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition with a strictly broader soil genus
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Severity records the original defect; this bounded resolved
    disposition follows direct inspection of the current committed inputs and generated
    output while preserving predecessor lineage.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1398
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T142054Z-soil__b5a2e0b1
    finding_id: F1
  disposition_reason: 'The explicit material decision and native definition are present
    in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the
    captured current record. This resolves the exact local witness through current
    authoritative inputs, not the shared resolver/schema contract or every other witness
    of issue #1398. The broader branch quality gate remains running.'
- finding_id: F2
  issue_key: habitatmech-gold.fc35741739-gold-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: GOLD context does not justify a strict habitat superclass
  description: The current native freshwater-wetland-soil definition has soil as its
    sole broader parent; the wetland-area context is no longer asserted as a material
    superclass. The original source mint, wording, one ORGANISM count and full path
    are preserved.
  target_ids:
  - habitatmech:GOLD.fc35741739
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition with a strictly broader soil genus
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Severity records the original defect; this bounded resolved
    disposition follows direct inspection of the current committed inputs and generated
    output while preserving predecessor lineage.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1480
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T142054Z-soil__b5a2e0b1
    finding_id: F2
  disposition_reason: 'The explicit material decision and native definition are present
    in local reconciliation commit ec297e7f807713e672e2390c2e968330d4659740 and the
    captured current record. This resolves the exact local witness through current
    authoritative inputs, not the shared resolver/schema contract or every other witness
    of issue #1398. The broader branch quality gate remains running.'
- finding_id: F4
  issue_key: freshwater-wetland-soil-supported-assay-gap
  category: completeness
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The material lacks an inspected experimental graph example
  description: Under the active causal-curation goal, add the narrowly scoped pH 6
    nitrate versus water assay response. Preserve imposed acetylene/anoxia, mixed
    substrates, below-detection controls, six-jar replication and the absence of a
    reported between-N-treatment significance test. Reuse of the vernal-pool experiment
    is not independent evidence.
  target_ids:
  - habitatmech:GOLD.fc35741739
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Scoped vernal-pool assay example
  evidence_ids:
  - E1
  - E3
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A material-identity or evidence-completeness concern within
    the active curation goal; graph presence is not claimed to be a universal schema
    requirement.
checks:
- check_id: C1
  name: Complete joint native projection
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: Observed terminal exit 0; these current owners change only in causal_graphs,
    with all non-graph fields preserved.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: Still running at the captured commit. Fresh applied candidate gates remain
    required.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified soil material and area context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E1
  - E5
  summary: The current native freshwater-wetland-soil definition retains the source
    mint under soil alone. It is ITEM-reviewed and UNGROUNDED; the old narrowMatch
    annotation and wetland-area superclass are absent. The original one ORGANISM assertion
    and full source path remain intact.
- assessment_id: A2
  area: graph
  topic: Nitrate pulse and assay N2O
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E3
  - E5
  summary: The controlled pH 6 contrast supports detectable versus below-detection
    headspace N2O. Do not infer field emissions, an exclusive biological pathway,
    numerical effect size or an unreported significance test.
- assessment_id: A3
  area: provenance
  topic: Separate source counts and repeated experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E1
  - E3
  - E5
  summary: One ORGANISM assertion, 141 context BioSamples and 112 triad samples are
    different populations. This graph and the existing vernal-pool graph reuse the
    same experiment.
actions:
- action_id: A1
  description: Add the inspected pH 6 nitrate-versus-water assay graph only, preserving
    the current definition, status, source observations and soil superclass.
  finding_ids:
  - F4
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Apply only the pinned candidate overlays; preserve every current non-graph field
    and complete source observations.
  - Record 1 actual graph event and 1 append-only session history; preserve stable
    identifiers and earlier events.
  - Inspect all complete forced canaries and retain every primary-source intervention,
    endpoint, statistical and access limitation.
  - Run required applied schema, causal, ontology, evidence, history, reproduction,
    site and full quality gates, inspect the entire diff and save linked applied findings.
    Do not claim global resolution of the endpoint-contract issue.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed
  non-graph field was inspected; prior graph, taxon and parameter bytes and all captured
  raw input files remain unchanged. Original primary-source observations retain their
  actual acquisition times and hashes; upstream publication notes were not freshly
  re-reviewed.
- The whole current record and private graph were read, as were all captured current
  source/triad/study rows. Prior summary, assessments and complete findings/actions
  were inspected; the large prior ancestor-evidence dump was not wholly reread. Current
  native inputs supplied the assessment.
- The original 2012 PDF was reused locally and hash-verified. Soil collection, treatment,
  assay methods and selected Results were reread; original page 6 Figure 3 was visually
  inspected. This follow-up did not reread the whole bibliography or supplementary
  files. Earlier whole-main-text inspection remains contextual evidence.
- The paper reports random placement and rotation of jars. It does not state randomized
  treatment assignment in the selected methods. Soil was premixed, and the gas endpoint
  also reflects added sand and beech litter. No exclusive soil-organism mediation
  or isotope-resolved nitrate fate is asserted.
- OLS original acquisition 7693, exit 0 followed catalog 83632 returning {} and get
  41065, exit 1. Ingest 29464, exit 2 durably stored the validated 243-byte response;
  Drive publication is pending. The broader Tavily extraction showed ten term labels
  but mangled IRIs and is discovery evidence, not an original JSON snapshot.
- Hidden-and-ignored-inclusive searches covered maintained records, exact tables and
  prior review/history/research surfaces. No exact identifier/path reference was found
  in tests with ignored files included; that bounded text search does not establish
  that no indirect regression could apply.
- The original 2012 PDF is licensed and remains private/unregistered as before. No
  new redistribution, paid access, source upload or user-permission request was made
  for it. All three explicitly local-only sources remain local.
- This is same-agent curation, not independent peer review. A laboratory example does
  not exhaust freshwater-wetland mechanisms or validate every source-associated organism.
- The current projection is private and the committed baseline full gate is running.
  No maintained graph application, actual event, session history, terminal full pass
  or completion credit is claimed. Compatible upstream identity work is preserved,
  not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags
  do not authorize restricted-source redistribution or branch publication.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T142054Z-soil__b5a2e0b1
  relationship: Carries both open findings and proposes a record-specific material
    correction with a new scoped graph
links:
- https://doi.org/10.1111/j.1574-6941.2012.01397.x
- https://github.com/CultureBotAI/HabitatMech/issues/1398
- https://github.com/CultureBotAI/HabitatMech/issues/1480
```
