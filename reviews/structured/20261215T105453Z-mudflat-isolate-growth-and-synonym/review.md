# Mudflat isolate growth in the Jones and Stadtman assay and the scope of the wetland synonym

- Review: 20261215T105453Z-mudflat-isolate-growth-and-synonym
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:52:41Z
- Finished UTC: 2026-12-15T10:54:53Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The San Francisco Bay mudflat supplied the original Methanococcus vannielii isolate. Figure 1 of Jones and Stadtman shows two conditional treatment effects on culture turbidity. The inspected ENVO release also supports correcting wetland to a broad synonym.

## Scope And Provenance

Culture isolate origin, Figure 1 treatment comparisons, native source associations and typed ontology synonym.

Selection: The named ENVO mudflat record, its one PREGO attestation, and the two scoped additions under review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000192 | data/habitats/other/mudflat.yaml | generated | mudflat |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:00000192 | Target validation passed. |
| Baseline strict record | passed | True | ENVO:00000192 | Target validation passed. |
| Revised mechanism overlay | passed | True | ENVO:00000192 | Target validation passed. |
| Projected strict record | passed | True | ENVO:00000192 | Target validation passed. |
| Complete native projection and current finding lookup | passed | True | ENVO:00000192 | The native generator changed only mudflat among 3,218 concepts. The native archive hashes reproduced for 2,795 pairs, and an ignored-inclusive check found no prior owner finding. |

## Scientific And Domain Assessments

### Habitat and recovered-stock scope

identity: supported. Targets: ENVO:00000192.

The selected culture originates from San Francisco Bay mudflat material. The 1977 culture is described as recovered original stock but is not designated SB in that report. Retain an ungrounded taxon-context node; the native PREGO SB association is not an experimental strain-identification shortcut.

### Controlled response versus provenance

graph: supported. Targets: ENVO:00000192.

Three edges encode origin and assay participation. Two response edges encode selenite addition at zero added tungstate and tungstate addition at fixed selenite. Neither contrast demonstrates formate-dehydrogenase mediation or field growth.

### Dose, fermentor conditions and response limits

quantity: supported. Targets: ENVO:00000192.

All three plotted treatments contained 10 micromolar molybdate. The two contrasts isolate added selenite and added tungstate in a selenite-supplemented culture. Final observed turbidity is higher in the tungstate series, which ends while still rising. The reported wet harvest yields lack a common specified sampling time. Figure 1 gives no sample size or uncertainty intervals.

### Restore typed annotation

nomenclature: concern. Targets: ENVO:00000192.

The exact wetland alias contradicts the primary BROAD annotation. The proposed correction is limited to this owner/source/text/expected-value combination; mud flat EXACT remains supported independently.

### Retained native fields and status

provenance: supported. Targets: ENVO:00000192.

Preserve the one PREGO attestation counting two TAXON associations, score 3, both ranked taxa and pool two, OTHER category, canonical definition and coastal-wetland parent. The generic definition and incoming lacustrine child show a wider ontology boundary requiring separate consideration; this coastal isolate fits the selected owner under either reading. One source lacks an ITEM decision, so SEEDED remains unchanged.

### Projection and remaining experimental scope

scope: supported. Targets: ENVO:00000192.

The projected record preserves all source associations and native statuses. The graph concerns growth of the recovered culture. Field growth, methane flux, enzyme mediation and an asymptotic treatment response remain unmeasured here.

## Findings

### F1: Controlled mudflat-isolate growth evidence awaits application

minor / open / confirmed; issue key: envo-00000192-bounded-causal-evidence-gap.

The graphless record can support a bounded five-node, five-edge culture example. Isolation and recovered-stock provenance are distinct from two conditional culture responses. Neither PREGO association nor the assay establishes a field effect.

### F2: Wetland is incorrectly emitted as an exact mudflat synonym

major / open / confirmed; issue key: envo-00000192-wetland-synonym-scope.

The frozen primary ENVO release explicitly marks wetland BROAD. The flattened source inventory loses that type and the generated record asserts exact equivalence. One guarded annotation correction restores the original scope without changing the source lexical form or habitat identity.

## Recommended Actions And Acceptance Checks

### R1

Apply the assessed recovered-isolate graph through the exact maintained overlay.

- Refresh native source and finding bindings and save the assessed review canonically.
- Preserve the selected dose contrasts, growth proxy and original-stock provenance; do not add a genome accession or enzyme mediation.
- Append one actual ADD_CAUSAL_GRAPH event and one native graph history; force and inspect the canary, regenerate and pass required acceptance.

### R2

Append the one guarded wetland BROAD synonym correction.

- Append only mudflat-wetland-ontology-synonym-scope, expecting ENVO wetland EXACT_SYNONYM and replacing it with BROAD_SYNONYM.
- Preserve every other table row and synonym, append a separate native input history and inspect the regenerated annotation event.
- Do not claim the global typed-synonym extraction issue is resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/mudflat.yaml; Whole current record | supports | Mud-deposition wetland, OTHER, EXACT/SEEDED; PREGO contributes two TAXON associations at score 3. The record lacks a graph and emits wetland as an exact synonym. |
| E2 | .temp/soil-causal-20261210/mudflat-jones1977-c384/native-context.json; Eight logical source rows and exact source-concept lookup | supports | PATHS 507; ontology term 6776; hierarchy 4824, 4873, 4874; PREGO habitat 515 and taxa 4205 to 4206. One parent is outgoing; two child links are incoming. PREGO.5ea8b5f01d has no item decision in the ignored-inclusive source/curation TSV search. |
| E3 | https://doi.org/10.1128/jb.62.3.269-280.1951; Original isolation, page 270 | supports | Stadtman and Barker describe enrichment from black mud on the east shore of San Francisco Bay. This establishes the original material and isolate, not a field response. |
| E4 | https://doi.org/10.1074/jbc.X200005200; First-person account, page 49091 | supports | Stadtman identifies the collected material as San Francisco Bay mudflat soil and links the formate-enriched M. vannielii isolate to the 1951 study. The opening was read through the publisher PDF web extraction; native PDF acquisition returned HTTP 403. |
| E5 | https://doi.org/10.1128/jb.130.3.1404-1406.1977; All three original pages and Figure 1 pixels | supports | The authors recovered their original isolate from a frozen cell-paste stock. Figure 1 shows faster turbidity accumulation with selenite and a further increase with tungstate on a fixed selenite background. The tungstate series ends at a higher observed value while it is still rising. |
| E6 | .temp/mudflat-live/proof.json; Independent native projection of the revised overlay and the guarded synonym correction | supports | The projected graphs, one source-specific synonym and derived annotation history account for the entire change to the habitat record. All 3,217 other concepts reproduce. |
| E7 | .temp/mudflat-live/proposal/causal_graphs/mudflat.yaml; Checked second treatment-response edge, Figure 1 squares and triangles | supports | A second reader confirmed that the final tungstate points continue rising. The proposed edge records the higher last observed turbidity. The figure supports no stable final value for that treatment. |
| E8 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Inspected ENVO 2026-10-23 release, term ENVO:00000192 | supports | The primary OBO block marks wetland BROAD. It separately contains mud flat EXACT and RELATED, so the existing exact mud flat alias is retained. The original release is reused from its previously verified shared-library object. |
| E9 | .temp/mudflat-live/proof.json; 2,795 canonical pairs, native archive hash audit and ignored-inclusive lookup by identifier and both issue keys | supports | No existing finding targeted this owner in the inspected base. The two reviewed findings address its controlled culture example and its mistyped wetland synonym. |
| E10 | .temp/soil-causal-20261210/mudflat-jones1977-c384/primary-source-reading.json; Source access and complete original-page assessment | supports | Three scanned publisher pages were acquired from public PMC and visually read. Copyrighted images remain private; no upload attempt or source-specific user refusal is claimed. Library failures are not verified remote misses. |

## Limits And Additional Notes

- Figure 1 presents typical experiments without replicate counts, uncertainty estimates or a statistical test. Harvest yields do not specify a common harvest time.
- The 1977 report supplies no SB strain designation. The deposited type-strain identity and native PREGO association cannot establish an exact genome accession for a particular assay.
- The author’s retrospective identifies the source habitat. The fermentor experiment measures an isolate, and the paper supplies no equivalent field treatment.
- PMC’s scanned 1977 article pages were inspected locally. The 1951 isolation passage and the 2002 first-person account were read from publisher copies. The ENVO annotation applies to the inspected 2026-10-23 release.
- The broader ENVO hierarchy, the PREGO source mapping and the repository-wide flattening of synonym scopes are outside this record correction. Final scientific dispositions follow combined acceptance.
- Independent reinspection of the tungstate curve narrowed one evidence note before application. The current review binds the revised overlay and projected record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T105453Z-mudflat-isolate-growth-and-synonym
kind: record
repository: CultureBotAI/HabitatMech
title: Mudflat isolate growth in the Jones and Stadtman assay and the scope of the
  wetland synonym
started_at: '2026-12-15T10:52:41Z'
finished_at: '2026-12-15T10:54:53Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The applying curator independently examined all three original
    Jones and Stadtman pages, the original isolation account and the author’s recollection,
    and compared them with the candidate and ENVO term. A second reader independently
    checked the final tungstate points against Figure 1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: The San Francisco Bay mudflat supplied the original Methanococcus vannielii
  isolate. Figure 1 of Jones and Stadtman shows two conditional treatment effects
  on culture turbidity. The inspected ENVO release also supports correcting wetland
  to a broad synonym.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 1e3b4c9c7d6b0c399500d8a11c8c74593621a3a53b7a6e9b14b59869477457e3
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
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
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/mudflat.yaml
    sha256: 784dd76a90c9bb2b72999ea2bd2ce7a53e548863897ec5d67993f0f6bb6013a4
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000192
  path: data/habitats/other/mudflat.yaml
  label: mudflat
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mudflat.yaml
    role: Prospective exact-owner mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Contributing source-specific decisions; native status preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition policy; current ENVO definition and PREGO scope preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source-label policy
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat association count, score and lexical provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO ranked taxon associations and missing-label semantics
scope:
  description: Culture isolate origin, Figure 1 treatment comparisons, native source
    associations and typed ontology synonym.
  selection: The named ENVO mudflat record, its one PREGO attestation, and the two
    scoped additions under review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000192
  exclusions: []
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/other/mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000192
  summary: Target validation passed.
- check_id: C2
  name: Baseline strict record
  command: just validate-strict data/habitats/other/mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000192
  summary: Target validation passed.
- check_id: C3
  name: Revised mechanism overlay
  command: just validate-causal .temp/mudflat-live/proposal/causal_graphs/mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000192
  summary: Target validation passed.
- check_id: C4
  name: Projected strict record
  command: just validate-strict .temp/mudflat-live/proposal/mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000192
  summary: Target validation passed.
- check_id: C5
  name: Complete native projection and current finding lookup
  command: curate.py prepare
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000192
  summary: The native generator changed only mudflat among 3,218 concepts. The native
    archive hashes reproduced for 2,795 pairs, and an ignored-inclusive check found
    no prior owner finding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/mudflat.yaml
  locator: Whole current record
  summary: Mud-deposition wetland, OTHER, EXACT/SEEDED; PREGO contributes two TAXON
    associations at score 3. The record lacks a graph and emits wetland as an exact
    synonym.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 784dd76a90c9bb2b72999ea2bd2ce7a53e548863897ec5d67993f0f6bb6013a4
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/mudflat-jones1977-c384/native-context.json
  locator: Eight logical source rows and exact source-concept lookup
  summary: PATHS 507; ontology term 6776; hierarchy 4824, 4873, 4874; PREGO habitat
    515 and taxa 4205 to 4206. One parent is outgoing; two child links are incoming.
    PREGO.5ea8b5f01d has no item decision in the ignored-inclusive source/curation
    TSV search.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 7e6fadbac119d4bc6ae3fb30db84b05a04dbd18fae5fb989bcf6ca246d5a9ec4
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/jb.62.3.269-280.1951
  locator: Original isolation, page 270
  summary: Stadtman and Barker describe enrichment from black mud on the east shore
    of San Francisco Bay. This establishes the original material and isolate, not
    a field response.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.X200005200
  locator: First-person account, page 49091
  summary: Stadtman identifies the collected material as San Francisco Bay mudflat
    soil and links the formate-enriched M. vannielii isolate to the 1951 study. The
    opening was read through the publisher PDF web extraction; native PDF acquisition
    returned HTTP 403.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/jb.130.3.1404-1406.1977
  locator: All three original pages and Figure 1 pixels
  summary: The authors recovered their original isolate from a frozen cell-paste stock.
    Figure 1 shows faster turbidity accumulation with selenite and a further increase
    with tungstate on a fixed selenite background. The tungstate series ends at a
    higher observed value while it is still rising.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: dd740a5478161ac339f15ff31ea9b108d0584e11f029637eaf1c9d0bc8d45dd8
- evidence_id: E6
  kind: validation
  reference: .temp/mudflat-live/proof.json
  locator: Independent native projection of the revised overlay and the guarded synonym
    correction
  summary: The projected graphs, one source-specific synonym and derived annotation
    history account for the entire change to the habitat record. All 3,217 other concepts
    reproduce.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 3ca9559d9877631f300d32f74feaa737e53ae3ae45678952f0f227d23a43eebe
- evidence_id: E7
  kind: validation
  reference: .temp/mudflat-live/proposal/causal_graphs/mudflat.yaml
  locator: Checked second treatment-response edge, Figure 1 squares and triangles
  summary: A second reader confirmed that the final tungstate points continue rising.
    The proposed edge records the higher last observed turbidity. The figure supports
    no stable final value for that treatment.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 6ff228d046c683b2ab599d0ad71dfcf390cb10ae9fa1e54d9820159f03925084
- evidence_id: E8
  kind: authority
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Inspected ENVO 2026-10-23 release, term ENVO:00000192
  summary: The primary OBO block marks wetland BROAD. It separately contains mud flat
    EXACT and RELATED, so the existing exact mud flat alias is retained. The original
    release is reused from its previously verified shared-library object.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E9
  kind: validation
  reference: .temp/mudflat-live/proof.json
  locator: 2,795 canonical pairs, native archive hash audit and ignored-inclusive
    lookup by identifier and both issue keys
  summary: No existing finding targeted this owner in the inspected base. The two
    reviewed findings address its controlled culture example and its mistyped wetland
    synonym.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 3ca9559d9877631f300d32f74feaa737e53ae3ae45678952f0f227d23a43eebe
- evidence_id: E10
  kind: record_content
  reference: .temp/soil-causal-20261210/mudflat-jones1977-c384/primary-source-reading.json
  locator: Source access and complete original-page assessment
  summary: Three scanned publisher pages were acquired from public PMC and visually
    read. Copyrighted images remain private; no upload attempt or source-specific
    user refusal is claimed. Library failures are not verified remote misses.
  accessed_at: '2026-12-15T10:54:53Z'
  support: supports
  snapshot_sha256: 6a7584204aa04e6c774b196931661bbc1616001a264fa1ec92dec24a44b45963
findings:
- finding_id: F1
  issue_key: envo-00000192-bounded-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Controlled mudflat-isolate growth evidence awaits application
  description: The graphless record can support a bounded five-node, five-edge culture
    example. Isolation and recovered-stock provenance are distinct from two conditional
    culture responses. Neither PREGO association nor the assay establishes a field
    effect.
  target_ids:
  - ENVO:00000192
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mudflat.yaml
    role: Prospective exact-owner mechanism overlay
- finding_id: F2
  issue_key: envo-00000192-wetland-synonym-scope
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: Wetland is incorrectly emitted as an exact mudflat synonym
  description: The frozen primary ENVO release explicitly marks wetland BROAD. The
    flattened source inventory loses that type and the generated record asserts exact
    equivalence. One guarded annotation correction restores the original scope without
    changing the source lexical form or habitat identity.
  target_ids:
  - ENVO:00000192
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact record/source/text synonym-scope correction
actions:
- action_id: R1
  description: Apply the assessed recovered-isolate graph through the exact maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mudflat.yaml
    role: Prospective exact-owner mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Refresh native source and finding bindings and save the assessed review canonically.
  - Preserve the selected dose contrasts, growth proxy and original-stock provenance;
    do not add a genome accession or enzyme mediation.
  - Append one actual ADD_CAUSAL_GRAPH event and one native graph history; force and
    inspect the canary, regenerate and pass required acceptance.
- action_id: R2
  description: Append the one guarded wetland BROAD synonym correction.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact record/source/text synonym-scope correction
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append only mudflat-wetland-ontology-synonym-scope, expecting ENVO wetland EXACT_SYNONYM
    and replacing it with BROAD_SYNONYM.
  - Preserve every other table row and synonym, append a separate native input history
    and inspect the regenerated annotation event.
  - Do not claim the global typed-synonym extraction issue is resolved.
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat and recovered-stock scope
  outcome: supported
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The selected culture originates from San Francisco Bay mudflat material.
    The 1977 culture is described as recovered original stock but is not designated
    SB in that report. Retain an ungrounded taxon-context node; the native PREGO SB
    association is not an experimental strain-identification shortcut.
- assessment_id: A2
  area: graph
  topic: Controlled response versus provenance
  outcome: supported
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three edges encode origin and assay participation. Two response edges encode
    selenite addition at zero added tungstate and tungstate addition at fixed selenite.
    Neither contrast demonstrates formate-dehydrogenase mediation or field growth.
- assessment_id: A3
  area: quantity
  topic: Dose, fermentor conditions and response limits
  outcome: supported
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E5
  - E7
  - E10
  summary: All three plotted treatments contained 10 micromolar molybdate. The two
    contrasts isolate added selenite and added tungstate in a selenite-supplemented
    culture. Final observed turbidity is higher in the tungstate series, which ends
    while still rising. The reported wet harvest yields lack a common specified sampling
    time. Figure 1 gives no sample size or uncertainty intervals.
- assessment_id: A4
  area: nomenclature
  topic: Restore typed annotation
  outcome: concern
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E1
  - E6
  - E8
  summary: The exact wetland alias contradicts the primary BROAD annotation. The proposed
    correction is limited to this owner/source/text/expected-value combination; mud
    flat EXACT remains supported independently.
- assessment_id: A5
  area: provenance
  topic: Retained native fields and status
  outcome: supported
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve the one PREGO attestation counting two TAXON associations, score
    3, both ranked taxa and pool two, OTHER category, canonical definition and coastal-wetland
    parent. The generic definition and incoming lacustrine child show a wider ontology
    boundary requiring separate consideration; this coastal isolate fits the selected
    owner under either reading. One source lacks an ITEM decision, so SEEDED remains
    unchanged.
- assessment_id: A6
  area: scope
  topic: Projection and remaining experimental scope
  outcome: supported
  target_ids:
  - ENVO:00000192
  evidence_ids:
  - E5
  - E6
  - E7
  summary: The projected record preserves all source associations and native statuses.
    The graph concerns growth of the recovered culture. Field growth, methane flux,
    enzyme mediation and an asymptotic treatment response remain unmeasured here.
limitations:
- Figure 1 presents typical experiments without replicate counts, uncertainty estimates
  or a statistical test. Harvest yields do not specify a common harvest time.
- The 1977 report supplies no SB strain designation. The deposited type-strain identity
  and native PREGO association cannot establish an exact genome accession for a particular
  assay.
- The author’s retrospective identifies the source habitat. The fermentor experiment
  measures an isolate, and the paper supplies no equivalent field treatment.
- PMC’s scanned 1977 article pages were inspected locally. The 1951 isolation passage
  and the 2002 first-person account were read from publisher copies. The ENVO annotation
  applies to the inspected 2026-10-23 release.
- The broader ENVO hierarchy, the PREGO source mapping and the repository-wide flattening
  of synonym scopes are outside this record correction. Final scientific dispositions
  follow combined acceptance.
links:
- https://doi.org/10.1128/jb.130.3.1404-1406.1977
- https://doi.org/10.1128/jb.62.3.269-280.1951
- https://doi.org/10.1074/jbc.X200005200
notes:
- Independent reinspection of the tungstate curve narrowed one evidence note before
  application. The current review binds the revised overlay and projected record.
```
