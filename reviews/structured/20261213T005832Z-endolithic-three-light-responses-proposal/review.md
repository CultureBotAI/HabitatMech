# Halite and endolithic rock: separate measured light responses from inferred mechanisms

- Review: 20261213T005832Z-endolithic-three-light-responses-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T00:57:01.055442Z
- Finished UTC: 2026-12-13T00:58:32.600715Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The maintained endolithic-rock graph combines separate study systems and overstates genomic potential as expression and catalysis. Seven proposed graph placements separate four measured light-response experiments across three owners. A proposed GOLD exclusion removes a contextual parent from the halite material. The proposals remain unapplied, and overlap with the existing ENVO endolithic-environment identity remains unresolved.

## Scope And Provenance

Whole three maintained records, their native source context, complete proposed overlays and generated projections, and selected primary experimental evidence. The ENVO endolithic-environment record was read as identity context only.

Selection: Explicit batch of two ungraphed halite/evaporite owners and their existing endolithic-rock context parent, selected during soil-adjacent material curation.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600066 | data/habitats/terrestrial/halite.yaml | generated | halite |
| habitatmech:GOLD.bef31e166b | data/habitats/terrestrial/evaporite.yaml | generated | endolithic evaporite rock environment |
| habitatmech:GOLD.9de4a94da3 | data/habitats/terrestrial/rock_dwelling_endoliths.yaml | generated | endolithic rock environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record validation 1 | passed | True | ENVO:03600066 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-overlay-validation.log SHA256 62cd0910bff6fdabb4e27c1c808e0090cedead85854c704fd790f25b47a054bb. |
| Native overlay or strict record validation 2 | passed | True | ENVO:03600066 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-current-validation.log SHA256 f119046a92ccbb7b85d36237c797e99f873b5ab0ba400df0f8b319e124a5fe80. |
| Native overlay or strict record validation 3 | passed | True | habitatmech:GOLD.bef31e166b | Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-overlay-validation.log SHA256 8e309e286542fb8d732ca1f9ce7ddac9a19a67049b3d1d78d333f8e784365d14. |
| Native overlay or strict record validation 4 | passed | True | habitatmech:GOLD.bef31e166b | Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-current-validation.log SHA256 ab81b14f9eb6393d899bb19ce8e2201ed4cf9da971efc0c613d6b403be2fbc21. |
| Native overlay or strict record validation 5 | passed | True | habitatmech:GOLD.9de4a94da3 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-overlay-validation.log SHA256 ccd7a497c10e73121988d59d58170553a92d5a4fb42fb000863269c485777815. |
| Native overlay or strict record validation 6 | passed | True | habitatmech:GOLD.9de4a94da3 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-current-validation.log SHA256 de9939e27c4d01af69304ade600b845633a80383158c5cd0c55366d775ff3c26. |
| Native overlay or strict record validation 7 | passed | True | ENVO:03600066 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-projection-validation.log SHA256 781413ff0d15e8ef7fdc7e38e4cff20449395b56041aac0ab3fd3db3382beba8. |
| Native overlay or strict record validation 8 | passed | True | habitatmech:GOLD.bef31e166b | Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-projection-validation.log SHA256 b099a12d08ee30edbd8fc5e548151e7d927fd66f20497f9f1c92071b0d4690f7. |
| Native overlay or strict record validation 9 | passed | True | habitatmech:GOLD.9de4a94da3 | Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-projection-validation.log SHA256 cef4ba383a4871fd9367f9590b5b8370560fc3aa234c7308cbb64172f58c7584. |
| Maintained application and full acceptance | unavailable | True | ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3 | Frozen ed3 full QC remains active as session 14218 and excludes these private proposals. Actual application, native histories, canaries, full generation, rendering and fresh acceptance are outstanding. |

## Scientific And Domain Assessments

### Material and environmental-system scope

identity: supported. Targets: ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3.

Halite material and endolithic evaporite systems can both host the sampled salt community without being equivalent identities. The parent rock record also admits gypsum- and granite-derived cultures. These placements are examples within the named habitats, not universal habitat properties.

### Separate experiments and measured endpoints

graph: supported. Targets: ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3.

Each intervention and assay is an EXPERIMENTAL_FACTOR. Edge predicates name the measured response. Repeated habitat placements do not add replication. Spectrum, photon flux, preparation, culture identity and incubation duration remain study-specific.

### Unsupported bundled mechanism

evidence: concern. Targets: habitatmech:GOLD.9de4a94da3.

Presence, annotation and reference-family examples do not establish selection of a single consortium or coordinated expression and catalysis across unrelated studies. The replacement withdraws those links and their bundled protein node, while retaining the historical record of the four examples.

### GOLD context is not a broader mineral class

grounding: concern. Targets: ENVO:03600066.

An environmental system within rock is not a strictly broader material class of halite. The proposed exact source exclusion preserves the independently supported salt-mass parent.

### Existing ontology counterpart

identity: unknown. Targets: habitatmech:GOLD.9de4a94da3.

The overlap with ENVO:01000303 needs explicit reconciliation of source meaning, prior decisions and downstream effects. This proposal does not resolve whether the records should merge or whether a defensible scope distinction should be documented.

### Unapplied proposal and residual coverage

completeness: unknown. Targets: ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3.

Focused checks support the private projections. No applied acceptance, comprehensive habitat survey or corpus completion is claimed; the identity question remains open even after these graph changes.

## Findings

### F1: The endolithic-rock graph overstates mixed evidence as one active mechanism

major / open / confirmed; issue key: endolithic-rock-bundled-potential-as-active-mechanism.

Four existing edges combine distinct natural systems and laboratory cultures. Genomic potential is presented as expression and metabolic activity; presence/abundance is presented as experimental selection. Seven candidate placements replace the bundle with measured contrasts, but they remain unapplied.

### F2: Halite material has an environmental-system context parent

major / open / confirmed; issue key: halite-material-gold-context-parent-not-broader.

The source-derived parent is not a strictly broader material class. The native exclusion must use the minted GOLD source identifier and exact path, not the resolved ENVO child identifier.

### F3: The two salt owners lack supported light-response examples

minor / open / confirmed; issue key: halite-evaporite-measured-light-responses-unrepresented.

The inspected halite preparations support radiocarbon-incorporation and pigment-ratio contrasts for two material/environment placements. These are bounded enrichment opportunities; neither placement proves a universal microbial mechanism or independent replication.

### F4: The curated rock environment overlaps an existing ENVO identity

minor / open / confirmed; issue key: endolithic-rock-ontology-identity-overlap-unresolved.

The two native definitions, an exact synonym and the local-scale GOLD triad expose an unresolved correspondence with ENVO:01000303. This confirms a reconciliation task, not a demonstrated instruction to merge. Both identities and their distinct source annotations remain unchanged.

## Recommended Actions And Acceptance Checks

### R1

Apply the three reviewed overlays and exact GOLD parent exclusion after frozen-run acceptance and execution-base validation.

- Recheck full owner, input, candidate and source hashes and compose with earlier queued scopes.
- Append three actual overlay events and four native histories; allow the seeder to generate the parent-exclusion event.
- Validate overlays; inspect three forced canaries and complete generated diffs; run corpus reproduction, rendering, full QC and applicable ontology correspondence checks.
- Preserve all source counts, units, identities and mapping status; retain stable supported IDs and explicit withdrawal of the bundled nodes and edges.

### R2

Resolve the endolithic-rock/ENVO identity correspondence in a separate complete native identity review.

- Inspect all contributing source concepts, the ENVO definition and prior decisions for both owners.
- Audit parent, overlay, identifier, redirect and downstream effects before proposing a merge or a narrower definition.
- Do not treat the triad, synonym or this graph replacement as sufficient grounds for identity equivalence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/endolithic-three-current-native-context-v2.json; Whole records and 32 exact native source rows | supports | Halite is EXACT/SEEDED with a salt-mass definition. Evaporite and endolithic rock are curated UNGROUNDED/REVIEWED environmental systems. GOLD organism counts are 1 and 88 respectively; evaporite has no positive assertion count. Separate biosample snapshots are not interchangeable with organism counts. Hidden/ignored-inclusive traversal found only the parent overlay and no prior exact-owner canonical reviews. |
| E2 | curation/causal_graphs/rock_dwelling_endoliths.yaml; Whole existing five-node, four-edge graph and four protein examples | supports | The graph combines light, UV and desiccation, a purported cross-study consortium, genes and three metabolic processes. Its selection, expression and catalysis edges exceed the distinct evidence types. Protein examples name reference strains, not the organisms or mixed cultures tested in these experiments. |
| E3 | https://doi.org/10.3389/fmicb.2015.01035; Original PDF pages 3-5; Figure 3A visually inspected | supports | Five illuminated and five dark saturated-brine suspensions from colonized halite were incubated for 72 h. Illuminated suspensions incorporated more radiocarbon. The graph preserves the assay endpoint, preparation and control-description discrepancy, without an absolute carbon-fixation rate. |
| E4 | https://doi.org/10.3390/microorganisms8111690; Publisher Methods 2.1-2.3 and 2.10; Results 3.1; Figure 2 caption; Table 1 | supports | Added UV-A increased the 48-hour scytonemin/chlorophyll-a ratio in ground colonized halite relative to white-light controls. The Methods and caption disagree on replicate count. The graph excludes gene-mediated photoprotection and the transcription fold change, whose printed time-zero Ct arithmetic is inconsistent. |
| E5 | https://doi.org/10.3390/microorganisms10061198; Publisher Methods; Results 3.2 and Figure 3 caption; sections 3.4-3.5 | supports | Gypsum-derived G-MTQ-3P2 cultures yielded detectable chlorophyll f under the far-red growth regime but not visible light. Photon flux also differed. The mixed-culture HPLC result is retained; genomic annotation and a qRT-PCR protocol with duplicated printed primer sequences are not treated as proven gene mediation. |
| E6 | https://doi.org/10.3389/fmicb.2022.933404; Original PDF pages 3-6, Table 1 and Figures 1-2 visually inspected; publisher Figure 3 caption | supports | Granite-derived CCMEE 010 acquired a far-red fluorescence feature after 14-day far-red growth, unlike its white-light condition and the other nine tested strains. The graph preserves this strain-specific spectral contrast without claiming a universal genus trait or gene-level causal experiment. |
| E7 | https://doi.org/10.1128/aem.02264-23; PMC Methods Genome annotation; Results Atmospheric chemosynthesis; Conclusions | supports | The Antarctic Chloroflexota study infers functions from 17 MAGs and explicitly labels all protein annotations putative. It does not report expression, hydrogen oxidation, metabolic-water formation or carbon fixation assays for those MAG organisms. Those inferred pathways cannot support the maintained experimentally stated mechanism. |
| E8 | curation/gold_parent_exclusions.tsv; Proposed exact row for minted source habitatmech:GOLD.23dbec47c2 | supports | The halite child is a sodium-chloride salt mass; its immediate GOLD context parent is an environmental system inside rock. The exclusion suppresses only that source contribution and preserves the ontology salt-mass parent, identity, source attestation and status. |
| E9 | data/habitats/other/endolithic_environment.yaml; Whole counterpart read for identity comparison; native ontology term ENVO:01000303 and GOLD local-scale triad | supports | The existing ENVO record defines an environment inside solid rock, overlapping the curated endolithic-rock definition and exact synonym. The GOLD triad supports examining this correspondence but is not itself an identity decision. No merge, reminting or parent retargeting is proposed here. |
| E10 | .temp/soil-causal-20261210/endolithic-three-projection-proof.json; Complete native composition and nine focused checks | supports | Three complete concepts change; all 3215 others are unchanged. Seven graphs contain 21 nodes and 14 edges from four experiments. The original parent graph ID and habitat node ID remain. Halite additionally loses the context parent and gains the deterministic projected exclusion event. No maintained event, history or application has occurred. |

## Limits And Additional Notes

- Same-agent review of selected primary studies. No independent peer review, raw-data reanalysis or whole-corpus scientific acceptance.
- Davila and Billi original PDFs were validated and the stated experimental pages visually inspected. Billi ingestion exited 2: durable local import, publication pending. Davila registration remains pending at draft preparation; neither is claimed shared.
- Orellana and Murray evidence was read from accessible publisher HTML. Their PDF requests returned HTTP 403 and were not bypassed; figures were not visually inspected and no numeric plot values were digitized.
- The Orellana replicate-count conflict, Table 1 Ct arithmetic discrepancy, Murray printed primer duplication, and Billi Figure 2 caption imprecision are retained. The proposals select endpoints that do not depend on reconstructing the problematic calculations.
- Williams protein assignments remain computational predictions. Reference-family UniProt examples are withdrawn from the unsupported bundle without claiming accession invalidity or fresh sequence verification.
- Definition citations, the counterpart ENVO mechanism and complete source-equivalence consequences were not fully audited here. The identity correspondence remains open.
- The graph and parent changes are private proposals. No canonical save, actual maintained curation event, native history, merge or release is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T005832Z-endolithic-three-light-responses-proposal
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Halite and endolithic rock: separate measured light responses from inferred
  mechanisms'
started_at: '2026-12-13T00:57:01.055442Z'
finished_at: '2026-12-13T00:58:32.600715Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent inspection of primary evidence, complete maintained
    records and private native projections; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    sha256: 8c75bde6b5e9c287c1131e777b6597fa12624b691ee99a74c53fd0450b2cdcd6
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/endolithic_environment.yaml
    sha256: 88fda1fe7e548e30ce936e3c6bb750740bd6cda0b233c58dbadb248562c52f7a
    role: context
  - path: data/habitats/terrestrial/evaporite.yaml
    sha256: 95b61a915273e513934e42a903a37cbc049e0730426bdf4453cf8936ed855d25
    role: target
  - path: data/habitats/terrestrial/halite.yaml
    sha256: b7703f7cc8a74432b8d60539beedaa9f9e021a57354d4aeff18c3738d9de0253
    role: target
  - path: data/habitats/terrestrial/rock_dwelling_endoliths.yaml
    sha256: b4bb6e6f68a1fba1892da3dac43252255e671e36a3d5647fc19a10c2345837cd
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:03600066
  path: data/habitats/terrestrial/halite.yaml
  label: halite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/halite.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: habitatmech:GOLD.bef31e166b
  path: data/habitats/terrestrial/evaporite.yaml
  label: endolithic evaporite rock environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/evaporite.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: habitatmech:GOLD.9de4a94da3
  path: data/habitats/terrestrial/rock_dwelling_endoliths.yaml
  label: endolithic rock environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
summary: The maintained endolithic-rock graph combines separate study systems and
  overstates genomic potential as expression and catalysis. Seven proposed graph placements
  separate four measured light-response experiments across three owners. A proposed
  GOLD exclusion removes a contextual parent from the halite material. The proposals
  remain unapplied, and overlap with the existing ENVO endolithic-environment identity
  remains unresolved.
scope:
  description: Whole three maintained records, their native source context, complete
    proposed overlays and generated projections, and selected primary experimental
    evidence. The ENVO endolithic-environment record was read as identity context
    only.
  selection: Explicit batch of two ungraphed halite/evaporite owners and their existing
    endolithic-rock context parent, selected during soil-adjacent material curation.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  exclusions:
  - target: ENVO:01000303 mechanism graph and source completeness
    reason: Counterpart read for identity overlap; its distinct citations and graph
      require a separate complete assessment.
  - target: Other rock and soil owners
    reason: No scientific completion is inferred for the broader corpus.
checks:
- check_id: C1
  name: Native overlay or strict record validation 1
  command: just validate-causal .temp/soil-causal-20261210/endolithic-three-candidates/halite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600066
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-overlay-validation.log
    SHA256 62cd0910bff6fdabb4e27c1c808e0090cedead85854c704fd790f25b47a054bb.
- check_id: C2
  name: Native overlay or strict record validation 2
  command: just validate-strict data/habitats/terrestrial/halite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600066
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-current-validation.log
    SHA256 f119046a92ccbb7b85d36237c797e99f873b5ab0ba400df0f8b319e124a5fe80.
- check_id: C3
  name: Native overlay or strict record validation 3
  command: just validate-causal .temp/soil-causal-20261210/endolithic-three-candidates/evaporite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bef31e166b
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-overlay-validation.log
    SHA256 8e309e286542fb8d732ca1f9ce7ddac9a19a67049b3d1d78d333f8e784365d14.
- check_id: C4
  name: Native overlay or strict record validation 4
  command: just validate-strict data/habitats/terrestrial/evaporite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bef31e166b
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-current-validation.log
    SHA256 ab81b14f9eb6393d899bb19ce8e2201ed4cf9da971efc0c613d6b403be2fbc21.
- check_id: C5
  name: Native overlay or strict record validation 5
  command: just validate-causal .temp/soil-causal-20261210/endolithic-three-candidates/rock_dwelling_endoliths.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-overlay-validation.log
    SHA256 ccd7a497c10e73121988d59d58170553a92d5a4fb42fb000863269c485777815.
- check_id: C6
  name: Native overlay or strict record validation 6
  command: just validate-strict data/habitats/terrestrial/rock_dwelling_endoliths.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-current-validation.log
    SHA256 de9939e27c4d01af69304ade600b845633a80383158c5cd0c55366d775ff3c26.
- check_id: C7
  name: Native overlay or strict record validation 7
  command: just validate-strict .temp/soil-causal-20261210/endolithic-three-projections/halite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600066
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-halite-projection-validation.log
    SHA256 781413ff0d15e8ef7fdc7e38e4cff20449395b56041aac0ab3fd3db3382beba8.
- check_id: C8
  name: Native overlay or strict record validation 8
  command: just validate-strict .temp/soil-causal-20261210/endolithic-three-projections/evaporite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bef31e166b
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-evaporite-projection-validation.log
    SHA256 b099a12d08ee30edbd8fc5e548151e7d927fd66f20497f9f1c92071b0d4690f7.
- check_id: C9
  name: Native overlay or strict record validation 9
  command: just validate-strict .temp/soil-causal-20261210/endolithic-three-projections/rock_dwelling_endoliths.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  summary: Observed zero exit; log .temp/soil-causal-20261210/endolithic-rock_dwelling_endoliths-projection-validation.log
    SHA256 cef4ba383a4871fd9367f9590b5b8370560fc3aa234c7308cbb64172f58c7584.
- check_id: C10
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  summary: Frozen ed3 full QC remains active as session 14218 and excludes these private
    proposals. Actual application, native histories, canaries, full generation, rendering
    and fresh acceptance are outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/endolithic-three-current-native-context-v2.json
  locator: Whole records and 32 exact native source rows
  summary: Halite is EXACT/SEEDED with a salt-mass definition. Evaporite and endolithic
    rock are curated UNGROUNDED/REVIEWED environmental systems. GOLD organism counts
    are 1 and 88 respectively; evaporite has no positive assertion count. Separate
    biosample snapshots are not interchangeable with organism counts. Hidden/ignored-inclusive
    traversal found only the parent overlay and no prior exact-owner canonical reviews.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 45c065d13f560f0a5427f623b488035022ac911cb1da87f05a83a7a1626cfe58
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/rock_dwelling_endoliths.yaml
  locator: Whole existing five-node, four-edge graph and four protein examples
  summary: The graph combines light, UV and desiccation, a purported cross-study consortium,
    genes and three metabolic processes. Its selection, expression and catalysis edges
    exceed the distinct evidence types. Protein examples name reference strains, not
    the organisms or mixed cultures tested in these experiments.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 8c75bde6b5e9c287c1131e777b6597fa12624b691ee99a74c53fd0450b2cdcd6
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2015.01035
  locator: Original PDF pages 3-5; Figure 3A visually inspected
  summary: Five illuminated and five dark saturated-brine suspensions from colonized
    halite were incubated for 72 h. Illuminated suspensions incorporated more radiocarbon.
    The graph preserves the assay endpoint, preparation and control-description discrepancy,
    without an absolute carbon-fixation rate.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 47eae7d48e4f3a8eac1f93f91c9f090eb551ade00dc841ca441e06aa3118237d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms8111690
  locator: Publisher Methods 2.1-2.3 and 2.10; Results 3.1; Figure 2 caption; Table
    1
  summary: Added UV-A increased the 48-hour scytonemin/chlorophyll-a ratio in ground
    colonized halite relative to white-light controls. The Methods and caption disagree
    on replicate count. The graph excludes gene-mediated photoprotection and the transcription
    fold change, whose printed time-zero Ct arithmetic is inconsistent.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms10061198
  locator: Publisher Methods; Results 3.2 and Figure 3 caption; sections 3.4-3.5
  summary: Gypsum-derived G-MTQ-3P2 cultures yielded detectable chlorophyll f under
    the far-red growth regime but not visible light. Photon flux also differed. The
    mixed-culture HPLC result is retained; genomic annotation and a qRT-PCR protocol
    with duplicated printed primer sequences are not treated as proven gene mediation.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2022.933404
  locator: Original PDF pages 3-6, Table 1 and Figures 1-2 visually inspected; publisher
    Figure 3 caption
  summary: Granite-derived CCMEE 010 acquired a far-red fluorescence feature after
    14-day far-red growth, unlike its white-light condition and the other nine tested
    strains. The graph preserves this strain-specific spectral contrast without claiming
    a universal genus trait or gene-level causal experiment.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: da9df62b6a3a7665375d4c6024ac0a5daaf1c31c96ae2969e54b4009f164f6ed
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1128/aem.02264-23
  locator: PMC Methods Genome annotation; Results Atmospheric chemosynthesis; Conclusions
  summary: The Antarctic Chloroflexota study infers functions from 17 MAGs and explicitly
    labels all protein annotations putative. It does not report expression, hydrogen
    oxidation, metabolic-water formation or carbon fixation assays for those MAG organisms.
    Those inferred pathways cannot support the maintained experimentally stated mechanism.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: curation/gold_parent_exclusions.tsv
  locator: Proposed exact row for minted source habitatmech:GOLD.23dbec47c2
  summary: The halite child is a sodium-chloride salt mass; its immediate GOLD context
    parent is an environmental system inside rock. The exclusion suppresses only that
    source contribution and preserves the ontology salt-mass parent, identity, source
    attestation and status.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 730b45aab00686507c27c5ac65ab421a03f53d4d4c19d4c526a001b1eb7c920d
- evidence_id: E9
  kind: record_content
  reference: data/habitats/other/endolithic_environment.yaml
  locator: Whole counterpart read for identity comparison; native ontology term ENVO:01000303
    and GOLD local-scale triad
  summary: The existing ENVO record defines an environment inside solid rock, overlapping
    the curated endolithic-rock definition and exact synonym. The GOLD triad supports
    examining this correspondence but is not itself an identity decision. No merge,
    reminting or parent retargeting is proposed here.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 88fda1fe7e548e30ce936e3c6bb750740bd6cda0b233c58dbadb248562c52f7a
- evidence_id: E10
  kind: validation
  reference: .temp/soil-causal-20261210/endolithic-three-projection-proof.json
  locator: Complete native composition and nine focused checks
  summary: Three complete concepts change; all 3215 others are unchanged. Seven graphs
    contain 21 nodes and 14 edges from four experiments. The original parent graph
    ID and habitat node ID remain. Halite additionally loses the context parent and
    gains the deterministic projected exclusion event. No maintained event, history
    or application has occurred.
  accessed_at: '2026-12-13T00:58:32.600715Z'
  support: supports
  snapshot_sha256: 401b4755be932a6d4bf071ad01affbb0e82eaf90bada2b702c31098d15a17041
assessments:
- assessment_id: A1
  area: identity
  topic: Material and environmental-system scope
  outcome: supported
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E8
  summary: Halite material and endolithic evaporite systems can both host the sampled
    salt community without being equivalent identities. The parent rock record also
    admits gypsum- and granite-derived cultures. These placements are examples within
    the named habitats, not universal habitat properties.
- assessment_id: A2
  area: graph
  topic: Separate experiments and measured endpoints
  outcome: supported
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E10
  summary: Each intervention and assay is an EXPERIMENTAL_FACTOR. Edge predicates
    name the measured response. Repeated habitat placements do not add replication.
    Spectrum, photon flux, preparation, culture identity and incubation duration remain
    study-specific.
- assessment_id: A3
  area: evidence
  topic: Unsupported bundled mechanism
  outcome: concern
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E2
  - E4
  - E5
  - E6
  - E7
  summary: Presence, annotation and reference-family examples do not establish selection
    of a single consortium or coordinated expression and catalysis across unrelated
    studies. The replacement withdraws those links and their bundled protein node,
    while retaining the historical record of the four examples.
- assessment_id: A4
  area: grounding
  topic: GOLD context is not a broader mineral class
  outcome: concern
  target_ids:
  - ENVO:03600066
  evidence_ids:
  - E1
  - E8
  summary: An environmental system within rock is not a strictly broader material
    class of halite. The proposed exact source exclusion preserves the independently
    supported salt-mass parent.
- assessment_id: A5
  area: identity
  topic: Existing ontology counterpart
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E1
  - E9
  summary: The overlap with ENVO:01000303 needs explicit reconciliation of source
    meaning, prior decisions and downstream effects. This proposal does not resolve
    whether the records should merge or whether a defensible scope distinction should
    be documented.
- assessment_id: A6
  area: completeness
  topic: Unapplied proposal and residual coverage
  outcome: unknown
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E1
  - E9
  - E10
  summary: Focused checks support the private projections. No applied acceptance,
    comprehensive habitat survey or corpus completion is claimed; the identity question
    remains open even after these graph changes.
findings:
- finding_id: F1
  issue_key: endolithic-rock-bundled-potential-as-active-mechanism
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The endolithic-rock graph overstates mixed evidence as one active mechanism
  description: Four existing edges combine distinct natural systems and laboratory
    cultures. Genomic potential is presented as expression and metabolic activity;
    presence/abundance is presented as experimental selection. Seven candidate placements
    replace the bundle with measured contrasts, but they remain unapplied.
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    role: Native causal overlay for endolithic rock environment
  evidence_ids:
  - E2
  - E4
  - E5
  - E6
  - E7
  - E10
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
- finding_id: F2
  issue_key: halite-material-gold-context-parent-not-broader
  category: grounding
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Halite material has an environmental-system context parent
  description: The source-derived parent is not a strictly broader material class.
    The native exclusion must use the minted GOLD source identifier and exact path,
    not the resolved ENVO child identifier.
  target_ids:
  - ENVO:03600066
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context parent exclusion
  evidence_ids:
  - E1
  - E8
  - E10
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
- finding_id: F3
  issue_key: halite-evaporite-measured-light-responses-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The two salt owners lack supported light-response examples
  description: The inspected halite preparations support radiocarbon-incorporation
    and pigment-ratio contrasts for two material/environment placements. These are
    bounded enrichment opportunities; neither placement proves a universal microbial
    mechanism or independent replication.
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/halite.yaml
    role: Native causal overlay for halite
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/evaporite.yaml
    role: Native causal overlay for endolithic evaporite rock environment
  evidence_ids:
  - E1
  - E3
  - E4
  - E10
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
- finding_id: F4
  issue_key: endolithic-rock-ontology-identity-overlap-unresolved
  category: identity
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The curated rock environment overlaps an existing ENVO identity
  description: The two native definitions, an exact synonym and the local-scale GOLD
    triad expose an unresolved correspondence with ENVO:01000303. This confirms a
    reconciliation task, not a demonstrated instruction to merge. Both identities
    and their distinct source annotations remain unchanged.
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  field_paths:
  - identifier
  - definition
  - synonyms
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-item grounding decision
  evidence_ids:
  - E1
  - E9
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
actions:
- action_id: R1
  description: Apply the three reviewed overlays and exact GOLD parent exclusion after
    frozen-run acceptance and execution-base validation.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/halite.yaml
    role: Native causal overlay for halite
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/evaporite.yaml
    role: Native causal overlay for endolithic evaporite rock environment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    role: Native causal overlay for endolithic rock environment
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context parent exclusion
  generator: Native overlay and parent-exclusion loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck full owner, input, candidate and source hashes and compose with earlier
    queued scopes.
  - Append three actual overlay events and four native histories; allow the seeder
    to generate the parent-exclusion event.
  - Validate overlays; inspect three forced canaries and complete generated diffs;
    run corpus reproduction, rendering, full QC and applicable ontology correspondence
    checks.
  - Preserve all source counts, units, identities and mapping status; retain stable
    supported IDs and explicit withdrawal of the bundled nodes and edges.
- action_id: R2
  description: Resolve the endolithic-rock/ENVO identity correspondence in a separate
    complete native identity review.
  finding_ids:
  - F4
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-item grounding decision
  acceptance_checks:
  - Inspect all contributing source concepts, the ENVO definition and prior decisions
    for both owners.
  - Audit parent, overlay, identifier, redirect and downstream effects before proposing
    a merge or a narrower definition.
  - Do not treat the triad, synonym or this graph replacement as sufficient grounds
    for identity equivalence.
limitations:
- Same-agent review of selected primary studies. No independent peer review, raw-data
  reanalysis or whole-corpus scientific acceptance.
- 'Davila and Billi original PDFs were validated and the stated experimental pages
  visually inspected. Billi ingestion exited 2: durable local import, publication
  pending. Davila registration remains pending at draft preparation; neither is claimed
  shared.'
- Orellana and Murray evidence was read from accessible publisher HTML. Their PDF
  requests returned HTTP 403 and were not bypassed; figures were not visually inspected
  and no numeric plot values were digitized.
- The Orellana replicate-count conflict, Table 1 Ct arithmetic discrepancy, Murray
  printed primer duplication, and Billi Figure 2 caption imprecision are retained.
  The proposals select endpoints that do not depend on reconstructing the problematic
  calculations.
- Williams protein assignments remain computational predictions. Reference-family
  UniProt examples are withdrawn from the unsupported bundle without claiming accession
  invalidity or fresh sequence verification.
- Definition citations, the counterpart ENVO mechanism and complete source-equivalence
  consequences were not fully audited here. The identity correspondence remains open.
- The graph and parent changes are private proposals. No canonical save, actual maintained
  curation event, native history, merge or release is claimed.
```
