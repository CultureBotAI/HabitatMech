# Royal jelly: scoped optical-density assay and context-parent exclusions

- Review: 20261213T145800Z-royal-jelly-optical-assay-and-parents-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T14:20:39.468588Z
- Finished UTC: 2026-12-13T14:58:00.281849Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph represents a royal-jelly amendment and its measured culture optical-density response. Two exact GOLD context-parent exclusions retain the independent FOODON superclasses. Both findings remain open until application and acceptance; native SEEDED status is preserved.

## Scope And Provenance

One FOODON material record contributed by two GOLD paths and one bounded laboratory assay.

Selection: FOODON:03301033 in the expanded terrestrial graphless inventory, using the already inspected Xia et al. 2024 source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| FOODON:03301033 | data/habitats/terrestrial/royal_jelly.yaml | generated | royal jelly |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | FOODON:03301033 | Actual private-candidate check; log SHA-256 8589137bcac592185ce3b3658f0b37ffe19cf030704321aa0a5e74eaeaf5cba3. |
| overlay | passed | True | FOODON:03301033 | Actual private-candidate check; log SHA-256 a5ced445dc0ff6649eda4b88e14085d66e72f7e7533c7ea41f0898981f9fc3d3. |
| projection-strict | passed | True | FOODON:03301033 | Actual private-candidate check; log SHA-256 37d1c824a6fca13e66ec52627f947291f063fa940c583ce710f9fc8785271da8. |
| Actual application and complete acceptance | unavailable | True | FOODON:03301033 | No maintained royal-jelly application has occurred. Actual history/event, forced canary, whole-corpus generation, evidence/ontology/product checks and fresh full QC remain required. The currently running full gate belongs to the earlier 53-owner commit. |

## Scientific And Domain Assessments

### Material identity and existing mapping scope

identity: supported. Targets: FOODON:03301033.

Retain FOODON royal-jelly identity and both source attestations. A single material-assay example does not replace the habitat class or establish historical source membership. Retain SEEDED because complete ITEM review of both contributing source concepts is not established.

### One treatment contrast with an explicit optical endpoint

graph: supported. Targets: FOODON:03301033.

The private graph has one material-context edge and one experimental response edge. Its response predicate denotes lower stationary-phase OD600 measured by an optical assay, without substituting viable counts, biomass or death. Essential assay conditions and limits occur in the graph description and edge notes as well as node descriptions.

### Causal and replication limits

evidence: supported. Targets: FOODON:03301033.

The direct amendment comparison supports the optical response. Expression changes, predicted network connections and CRP/IHF hub status do not demonstrate mediation. Independent assay experiments do not establish independent jelly lots; no active protein accession or sequence exemplar is asserted.

### Containing and anatomical contexts as material parents

consistency: concern. Targets: FOODON:03301033.

The current insect-nest and pharyngeal-gland parents are not strictly broader material identities. Two exact source/path guards remove those contributions while retaining independent FOODON superclass edges.

### Source counts and acquisition state

provenance: supported. Targets: FOODON:03301033.

Raw GOLD paths and source units remain unchanged. Zero organism tallies do not demonstrate absence of microorganisms. The experimentally challenged strain is not introduced as a native resident. The validated source is locally durable and publication remains pending.

### Application and broader review outstanding

completeness: concern. Targets: FOODON:03301033.

The current maintained record still lacks the private graph and retains the two context parents. Canonical persistence, actual curation history, application and all final acceptance gates remain outstanding. No whole-corpus coverage credit is awarded.

## Findings

### F1: Supported optical assay graph remains private

minor / open / confirmed; issue key: royal-jelly-scoped-optical-assay-graph-missing.

The maintained royal-jelly record lacks the inspected, bounded material-treatment response graph.

### F2: Royal jelly inherits containing and anatomical context parents

major / open / confirmed; issue key: royal-jelly-gold-context-parents-not-material-superclasses.

The exact GOLD nest and gland contributions denote containment or origin, not strictly broader royal-jelly material classes.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed royal-jelly graph and two exact GOLD parent exclusions after the running batch is accepted.

- Refresh native inputs and finding heads and persist the reviewed native assessment against a retained Git base.
- Retain the 20 mg/mL versus zero-jelly contrast, measured OD600 endpoint, strain and assay conditions. Do not promote expression/network links to causal mediation.
- Exclude only the two exact GOLD source/path parent contributions. Preserve the two FOODON superclass edges, source attestations, synonym, identity, category and SEEDED status.
- Append one actual graph-curation event and three native session histories under royal_jelly: one CREATE for the overlay and one EDIT for each exact parent correction.
- Validate, force and read the whole canary, regenerate without pruning, inspect all changes and pass required corpus, evidence, ontology, product and full QC gates.
- Commit accepted changes and save an applied follow-up before resolving these findings. Do not relabel pending source publication as shared.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/royal_jelly.yaml; Complete current YAML | supports | Royal jelly is EXACT and SEEDED, with two GOLD attestations, one source synonym, two FOODON superclass contributions and two GOLD context-derived parents. There is no graph or characteristic-taxon assertion. |
| E2 | .temp/soil-causal-20261210/royal-jelly-xia2024-private/refreshed-context.json; Selected frozen source rows and current-byte reconciliation | supports | The two source paths denote royal-jelly material in nest and gland contexts. Only GOLD.ac03b0382d has an ITEM GROUND decision. Both frozen path rows have zero organism tallies; one separate BioSample and one study row occur for the nest path. Counts with different units are not summed. |
| E3 | https://www.nature.com/articles/s41598-024-70164-5; Complete main text, Figure1B and caption; Methods and Results | supports | The study exposes E. coli K-12 MG1655 LB cultures to a royal-jelly dilution series and records hourly OD600 over 12 hours at 37 C and 200 rpm. The selected 20 mg/mL arm has lower stationary-phase optical density than the zero-jelly arm. Three independent experiments are reported; no new magnitude is digitized. |
| E4 | data/raw/ontology_terms.tsv; FOODON:03301033, FOODON:00001177, FOODON:00001974 and BTO:0004849; subclass rows and complete parent records | supports | The canonical material label is royal jelly. The two FOODON superclasses are retained. Insect nest is a containing habitation and the gland is an anatomical origin context; neither is a broader material class. This does not independently endorse the gland record’s cross-organism grounding. |
| E5 | .temp/soil-causal-20261210/royal-jelly-xia2024-projection-proof.json; Whole private overlay, projection, generated delta and two appended exclusion rows | supports | Three native structural checks pass. Exactly one complete concept changes and 3217 remain unchanged. The changes are limited to causal graphs, two parent contributions and their generated projected history; identity, category, source attestations, synonym and SEEDED status are preserved. |
| E6 | .temp/soil-causal-20261210/royal-jelly-xia2024-source-reading.json; Original-source and selected figure reading limits | supports | Complete main text, tables and captions were read from the original PDF extraction. Original pages5,11,15 were visually inspected for Figures1/5, Table3 and license. Supplementary files and proteomic raw data were not inspected. CRP/IHF network interpretation is not promoted to causal mediation. |
| E7 | .temp/soil-causal-20261210/royal-jelly-xia2024-library-state-verified.json; Completed literature registration, exact object and receipt verification | supports | The preserved original PDF is a verified durable local import. The literature command exited2 with publication pending; no sharing success or automatic approval denial is inferred, and no retry is performed. The observed license is CC BY-NC-ND4.0. |
| E8 | .temp/soil-causal-20261210/royal-jelly-xia2024-proposal-reading.json; Hidden/ignored-inclusive native searches and complete proposal reading | supports | Exact-owner searches found no overlay or canonical review in the specified native directories. The complete current record, candidate, projection, raw generated diff, capture, two exclusion rows and two parent records were read. No wider literature or repository absence claim is made. |

## Limits And Additional Notes

- Same-agent partial assessment; not independent review or exhaustive mechanism coverage.
- Only selected figure pixels were inspected; supplementary material and proteomic raw data were not. No exact optical-density effect size is adopted.
- The active graph supports a prepared-material assay. It does not establish killing, clinical efficacy, native-hive responses, all jelly lots or CRP/IHF mediation.
- The second source concept lacks a matching ITEM decision in the current decision table. Native SEEDED status remains appropriate; no scientific-status promotion is proposed.
- No new characteristic-taxon or protein-identity assertion is made. Fresh external FOODON/BTO resolution and the gland record’s own organism-scope correctness are outside this proposal.
- The original PDF is locally imported with pending publication. No new upload or sync retry occurs here; all prior user-designated local-only source decisions remain in force.
- The site renderer omits full node descriptions. Essential assay conditions and measurement limits are also present in graph descriptions and evidence notes, which do render.
- No canonical review save, actual graph event, session history, maintained application or final acceptance has occurred. Both findings remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T145800Z-royal-jelly-optical-assay-and-parents-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Royal jelly: scoped optical-density assay and context-parent exclusions'
started_at: '2026-12-13T14:20:39.468588Z'
finished_at: '2026-12-13T14:58:00.281849Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of the complete current and projected
    record, native source rows, parent records, original article and selected figure
    pages. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/pharyngeal_gland.yaml
    sha256: 8268984642fbc920cb5e3ef0efba3ed2c3af0bfdd0074bb13f366a15561b6faf
    role: context
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
    role: context
  - path: data/habitats/terrestrial/royal_jelly.yaml
    sha256: ca62ae2da6ff26c5d26b0e07aa95df448201d0a021f66c83acbc2006065caa28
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: FOODON:03301033
  path: data/habitats/terrestrial/royal_jelly.yaml
  label: royal jelly
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/royal_jelly.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Two exact GOLD containing/origin context exclusions
summary: One private graph represents a royal-jelly amendment and its measured culture
  optical-density response. Two exact GOLD context-parent exclusions retain the independent
  FOODON superclasses. Both findings remain open until application and acceptance;
  native SEEDED status is preserved.
scope:
  description: One FOODON material record contributed by two GOLD paths and one bounded
    laboratory assay.
  selection: FOODON:03301033 in the expanded terrestrial graphless inventory, using
    the already inspected Xia et al. 2024 source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - FOODON:03301033
  exclusions:
  - target: Native hive communities, historical GOLD specimens, all jelly lots and
      clinical use
    reason: The selected laboratory challenge assay does not establish these responses.
  - target: CRP/IHF, oxidative-stress and proteomic-network mediation
    reason: Inspected expression/network data do not isolate causal mediation through
      knockout or rescue.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/royal_jelly.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - FOODON:03301033
  summary: Actual private-candidate check; log SHA-256 8589137bcac592185ce3b3658f0b37ffe19cf030704321aa0a5e74eaeaf5cba3.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/royal-jelly-xia2024-private/royal_jelly.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - FOODON:03301033
  summary: Actual private-candidate check; log SHA-256 a5ced445dc0ff6649eda4b88e14085d66e72f7e7533c7ea41f0898981f9fc3d3.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/royal-jelly-xia2024-private/projection-royal_jelly.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - FOODON:03301033
  summary: Actual private-candidate check; log SHA-256 37d1c824a6fca13e66ec52627f947291f063fa940c583ce710f9fc8785271da8.
- check_id: C4
  name: Actual application and complete acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - FOODON:03301033
  summary: No maintained royal-jelly application has occurred. Actual history/event,
    forced canary, whole-corpus generation, evidence/ontology/product checks and fresh
    full QC remain required. The currently running full gate belongs to the earlier
    53-owner commit.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/royal_jelly.yaml
  locator: Complete current YAML
  summary: Royal jelly is EXACT and SEEDED, with two GOLD attestations, one source
    synonym, two FOODON superclass contributions and two GOLD context-derived parents.
    There is no graph or characteristic-taxon assertion.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: ca62ae2da6ff26c5d26b0e07aa95df448201d0a021f66c83acbc2006065caa28
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/royal-jelly-xia2024-private/refreshed-context.json
  locator: Selected frozen source rows and current-byte reconciliation
  summary: The two source paths denote royal-jelly material in nest and gland contexts.
    Only GOLD.ac03b0382d has an ITEM GROUND decision. Both frozen path rows have zero
    organism tallies; one separate BioSample and one study row occur for the nest
    path. Counts with different units are not summed.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: c441e8a92e1b879be0b0a5780beff2ee6a92e59aac6b1f946ec11eb23aaac5b2
- evidence_id: E3
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-024-70164-5
  locator: Complete main text, Figure1B and caption; Methods and Results
  summary: The study exposes E. coli K-12 MG1655 LB cultures to a royal-jelly dilution
    series and records hourly OD600 over 12 hours at 37 C and 200 rpm. The selected
    20 mg/mL arm has lower stationary-phase optical density than the zero-jelly arm.
    Three independent experiments are reported; no new magnitude is digitized.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: 256d4b53dcff2eaa5b06eb9fea39ba8ed0a8f2957e2406632c4915509f885430
- evidence_id: E4
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: FOODON:03301033, FOODON:00001177, FOODON:00001974 and BTO:0004849; subclass
    rows and complete parent records
  summary: The canonical material label is royal jelly. The two FOODON superclasses
    are retained. Insect nest is a containing habitation and the gland is an anatomical
    origin context; neither is a broader material class. This does not independently
    endorse the gland record’s cross-organism grounding.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/royal-jelly-xia2024-projection-proof.json
  locator: Whole private overlay, projection, generated delta and two appended exclusion
    rows
  summary: Three native structural checks pass. Exactly one complete concept changes
    and 3217 remain unchanged. The changes are limited to causal graphs, two parent
    contributions and their generated projected history; identity, category, source
    attestations, synonym and SEEDED status are preserved.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: a2283f3d5b094dd1d4759809b77e6b53904bd1c13f2fe1380c395c257af34ab1
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/royal-jelly-xia2024-source-reading.json
  locator: Original-source and selected figure reading limits
  summary: Complete main text, tables and captions were read from the original PDF
    extraction. Original pages5,11,15 were visually inspected for Figures1/5, Table3
    and license. Supplementary files and proteomic raw data were not inspected. CRP/IHF
    network interpretation is not promoted to causal mediation.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: bfefc372b6edecb8bce33b755b1671311a6d56cc4e6462832606e8e73e8b5634
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/royal-jelly-xia2024-library-state-verified.json
  locator: Completed literature registration, exact object and receipt verification
  summary: The preserved original PDF is a verified durable local import. The literature
    command exited2 with publication pending; no sharing success or automatic approval
    denial is inferred, and no retry is performed. The observed license is CC BY-NC-ND4.0.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: 8c36002c91e9a8a5736118d53899433a89355cac9c098d446dcd94acca30f272
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/royal-jelly-xia2024-proposal-reading.json
  locator: Hidden/ignored-inclusive native searches and complete proposal reading
  summary: Exact-owner searches found no overlay or canonical review in the specified
    native directories. The complete current record, candidate, projection, raw generated
    diff, capture, two exclusion rows and two parent records were read. No wider literature
    or repository absence claim is made.
  accessed_at: '2026-12-13T14:58:00.281849Z'
  support: supports
  snapshot_sha256: 95fd6c5a7d1fd4d85155d4c78eb440f1d70b9fb8f44775282315c6cb1bca5f8d
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and existing mapping scope
  outcome: supported
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Retain FOODON royal-jelly identity and both source attestations. A single
    material-assay example does not replace the habitat class or establish historical
    source membership. Retain SEEDED because complete ITEM review of both contributing
    source concepts is not established.
- assessment_id: A2
  area: graph
  topic: One treatment contrast with an explicit optical endpoint
  outcome: supported
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E3
  - E5
  - E6
  summary: The private graph has one material-context edge and one experimental response
    edge. Its response predicate denotes lower stationary-phase OD600 measured by
    an optical assay, without substituting viable counts, biomass or death. Essential
    assay conditions and limits occur in the graph description and edge notes as well
    as node descriptions.
- assessment_id: A3
  area: evidence
  topic: Causal and replication limits
  outcome: supported
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E3
  - E6
  - E7
  summary: The direct amendment comparison supports the optical response. Expression
    changes, predicted network connections and CRP/IHF hub status do not demonstrate
    mediation. Independent assay experiments do not establish independent jelly lots;
    no active protein accession or sequence exemplar is asserted.
- assessment_id: A4
  area: consistency
  topic: Containing and anatomical contexts as material parents
  outcome: concern
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The current insect-nest and pharyngeal-gland parents are not strictly broader
    material identities. Two exact source/path guards remove those contributions while
    retaining independent FOODON superclass edges.
- assessment_id: A5
  area: provenance
  topic: Source counts and acquisition state
  outcome: supported
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E1
  - E2
  - E5
  - E7
  summary: Raw GOLD paths and source units remain unchanged. Zero organism tallies
    do not demonstrate absence of microorganisms. The experimentally challenged strain
    is not introduced as a native resident. The validated source is locally durable
    and publication remains pending.
- assessment_id: A6
  area: completeness
  topic: Application and broader review outstanding
  outcome: concern
  target_ids:
  - FOODON:03301033
  evidence_ids:
  - E5
  - E8
  summary: The current maintained record still lacks the private graph and retains
    the two context parents. Canonical persistence, actual curation history, application
    and all final acceptance gates remain outstanding. No whole-corpus coverage credit
    is awarded.
findings:
- finding_id: F1
  issue_key: royal-jelly-scoped-optical-assay-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported optical assay graph remains private
  description: The maintained royal-jelly record lacks the inspected, bounded material-treatment
    response graph.
  target_ids:
  - FOODON:03301033
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/royal_jelly.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The proposed bounded graph is a completeness improvement;
    incorrect superclass relationships are major consistency defects. Private proposals
    do not resolve maintained findings.
- finding_id: F2
  issue_key: royal-jelly-gold-context-parents-not-material-superclasses
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Royal jelly inherits containing and anatomical context parents
  description: The exact GOLD nest and gland contributions denote containment or origin,
    not strictly broader royal-jelly material classes.
  target_ids:
  - FOODON:03301033
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Two exact GOLD containing/origin context exclusions
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The proposed bounded graph is a completeness improvement;
    incorrect superclass relationships are major consistency defects. Private proposals
    do not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the reviewed royal-jelly graph and two exact GOLD parent exclusions
    after the running batch is accepted.
  finding_ids:
  - F1
  - F2
  target_ids:
  - FOODON:03301033
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/royal_jelly.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Two exact GOLD containing/origin context exclusions
  generator: Native causal-overlay/parent loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh native inputs and finding heads and persist the reviewed native assessment
    against a retained Git base.
  - Retain the 20 mg/mL versus zero-jelly contrast, measured OD600 endpoint, strain
    and assay conditions. Do not promote expression/network links to causal mediation.
  - Exclude only the two exact GOLD source/path parent contributions. Preserve the
    two FOODON superclass edges, source attestations, synonym, identity, category
    and SEEDED status.
  - 'Append one actual graph-curation event and three native session histories under
    royal_jelly: one CREATE for the overlay and one EDIT for each exact parent correction.'
  - Validate, force and read the whole canary, regenerate without pruning, inspect
    all changes and pass required corpus, evidence, ontology, product and full QC
    gates.
  - Commit accepted changes and save an applied follow-up before resolving these findings.
    Do not relabel pending source publication as shared.
limitations:
- Same-agent partial assessment; not independent review or exhaustive mechanism coverage.
- Only selected figure pixels were inspected; supplementary material and proteomic
  raw data were not. No exact optical-density effect size is adopted.
- The active graph supports a prepared-material assay. It does not establish killing,
  clinical efficacy, native-hive responses, all jelly lots or CRP/IHF mediation.
- The second source concept lacks a matching ITEM decision in the current decision
  table. Native SEEDED status remains appropriate; no scientific-status promotion
  is proposed.
- No new characteristic-taxon or protein-identity assertion is made. Fresh external
  FOODON/BTO resolution and the gland record’s own organism-scope correctness are
  outside this proposal.
- The original PDF is locally imported with pending publication. No new upload or
  sync retry occurs here; all prior user-designated local-only source decisions remain
  in force.
- The site renderer omits full node descriptions. Essential assay conditions and measurement
  limits are also present in graph descriptions and evidence notes, which do render.
- No canonical review save, actual graph event, session history, maintained application
  or final acceptance has occurred. Both findings remain open.
links:
- https://www.nature.com/articles/s41598-024-70164-5
- .temp/soil-causal-20261210/royal-jelly-xia2024-projection-proof.json
- .temp/soil-causal-20261210/royal-jelly-xia2024-proposal-reading.json
```
