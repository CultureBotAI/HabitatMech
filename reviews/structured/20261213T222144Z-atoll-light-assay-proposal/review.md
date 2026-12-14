# Atoll: a laboratory light response and imported synonym scopes

- Review: 20261213T222144Z-atoll-light-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T21:59:00Z
- Finished UTC: 2026-12-13T22:21:44.667688Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private proposal restores two imported synonym scopes and adds a laboratory light-versus-dark response in rehydrated Aldabra colonies. A third synonym correction cannot safely preserve both source annotations with the present native representation and remains unresolved.

## Scope And Provenance

One atoll owner, exact PREGO and ontology inputs, and one controlled laboratory contrast.

Selection: ENVO:00000166 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000166 | data/habitats/terrestrial/atoll.yaml | generated | atoll |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000166 | Focused validation passed; log SHA256 578d5c08bbabcc6bbafd3c9c97df71c61d8e454ace562877ed041825d62cf976. |
| current-strict | passed | True | ENVO:00000166 | Focused validation passed; log SHA256 b79322bde05bcaebd909b17afedcbfbbc5cef4cb3f121901af64587c5ad76823. |
| projection-strict | passed | True | ENVO:00000166 | Focused validation passed; log SHA256 c782619da5b500a3fb626357404aaff11a7dd4b51d48fa5db8a6ec9ac4f79c0e. |
| Complete-concept isolation | passed | True | ENVO:00000166 | All3217 other complete concepts unchanged. The colliding ENVO/PREGO synonym pair remains intact. |
| Applied quality gate | unavailable | True | ENVO:00000166 | Private proposal only; current full QC belongs to the preceding committed batch. |
| Applied ontology correspondence | unavailable | True | ENVO:00000166 | Private proposal only; current full QC belongs to the preceding committed batch. |

## Scientific And Domain Assessments

### Atoll identity and hierarchy

identity: supported. Targets: ENVO:00000166.

Canonical atoll identity and oceanic-island superclass remain intact.

### Imported synonym scopes

identity: concern. Targets: ENVO:00000166.

Two corrections are ready; REEF, ISLAND requires a provenance-preserving representation/correction approach before change.

### Laboratory light response

graph: supported. Targets: ENVO:00000166.

The controlled light/dark contrast supports the qualitative assay response, restricted to rehydrated Aldabra typeC colonies under stated laboratory conditions.

### Partial scientific review and unapplied proposal

completeness: concern. Targets: ENVO:00000166.

The maintained record remains graphless and one synonym problem remains. Existing PREGO taxa are preserved and were not independently re-audited as characteristic populations. No exhaustive mechanism coverage claim.

## Findings

### F1: Two imported synonyms have overly strong scopes

minor / open / confirmed; issue key: atoll-island-reef-synonym-scopes.

Restore island to BROAD and reef to RELATED using exact native correction rows.

### F2: A supported laboratory light response is absent

minor / open / confirmed; issue key: atoll-causal-graph-gap.

Add the scoped light-versus-dark acetylene-reduction example from Aldabra colonies.

### F3: A third synonym correction collides with another source annotation

minor / open / confirmed; issue key: atoll-reef-island-synonym-provenance-collision.

The ENVO REEF, ISLAND entry should be RELATED, but PREGO already has that text/type. The existing correction guard and one-source map cannot preserve both with a simple row. Retain both annotations until a supported provenance-preserving correction is available.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed light assay and two synonym corrections after preceding acceptance.

- Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
- Apply only the reviewed overlay and two exact correction rows; preserve the colliding synonym pair, identity, parent, source assertions, taxa and lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force and read the complete canary, regenerate corpus/site, inspect changes, and pass reproduction, ontology correspondence and fresh full QC.
- Save the applied scientific follow-up before resolving F1-F2. Retain F3 and all experimental limitations.

### R2

Resolve the third synonym scope with complete source preservation.

- Retain both original source assertions in any supported correction.
- Do not weaken the unique-text guard or overwrite the PREGO source.
- Validate and scientifically review the separate remedy before resolving F3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/atoll.yaml; Complete maintained record | supports | EXACT/SEEDED atoll, oceanic-island superclass, three TAXON assertions and three ranked taxa. Graphless; all provenance and lifecycle fields are preserved. |
| E2 | .temp/soil-causal-20261210/atoll-charpy2005-private/exact-context.json; PATHS500; PREGO habitat457 and taxa4164-4166; ontology6750/6806; subclass4796 | supports | All exact captured rows read. Hidden/ignored-inclusive owner/mint text search in four native trees returned no matches. Parent oceanic island has no PATHS row; no global file absence claim. |
| E3 | https://doi.org/10.2216/i0031-8884-18-3-278.1; Materials and methods pp279-281; Results pp283-284; Figure4 first panel | supports | TypeC Nostoc commune colonies from IlePicard/Aldabra were dry-stored one year and rewetted for laboratory assays at32C. Figure4 shows higher cumulative chlorophyll-normalized ethylene production in light than dark after the initial lag. |
| E4 | https://etheses.durham.ac.uk/id/eprint/9528/; Potts1995 Desiccation tolerance; PDF pages83-92 reprint Whitton, Donaldson and Potts1979 | supports | The complete ten-page article was inspected in the institutional thesis original. The full350-page thesis is a distinct library object, not the DOI article. Source policy/title and final page also inspected. |
| E5 | .temp/soil-causal-20261210/atoll-whitton1979-source-reading.json; Original-source reading and limits | supports | The first Figure4 panel is the selected contrast; no field flux, exact rate, statistical significance, replication count or molecular mechanism is inferred. Historical colony identification is retained as source wording; no new taxon grounding. |
| E6 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original ENVO release2026-10-23, complete atoll and oceanic-island stanzas | supports | Island is BROAD; reef and REEF, ISLAND are RELATED. Oceanic island is the direct superclass. No raw ontology refresh. |
| E7 | .temp/soil-causal-20261210/atoll-annotation-preparation.json; Two exact native correction appends and retained source collision | supports | Island and reef can be corrected. REEF, ISLAND has ENVO EXACT and PREGO RELATED entries; the native unique-text guard rejects this correction, and the synonym map has only one source per text/type key. Preserve both sources pending a supported solution. |
| E8 | .temp/soil-causal-20261210/atoll-whitton1979-projection-proof.json; Complete current/projection/diff and focused validation | supports | One graph and two synonym changes only. Unrelated concepts, the remaining synonym collision and all source assertions/taxa are unchanged. No actual event/history or maintained mutation. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism coverage.
- One laboratory light/dark time course after a year of dry storage, rewetting in medium and incubation at32C. Figure4 supplies no error bars, explicit replicate count or test; usually3colonies per flask is not3independent replicates.
- Acetylene reduction is a proxy, not direct N2 fixation or field flux. No exact rate, nitrogenase-gene mechanism or pure-culture claim. The English colony comparison has different storage/temperature and is excluded.
- Historical source identification as typeC Nostoc commune is retained in prose only. No attribution to the three existing PREGO taxa, which were not independently re-audited in this partial review.
- Original assay Methods/Results and Figure4 pixels read. Rotated field Tables2/4, other thesis papers and raw data were not assessed. The whole thesis is retained unchanged as a separate source object.
- Durham repository permission allows unchanged fulltext for research, education or nonprofit purposes with citation and metadata link; author and embedded publisher copyright notices remain. This is not a CC or unrestricted-use claim. Thesis ingestion exit1. Verified durable import=False; verified publication=False. Original preserved; no retry. An exit1 generic failure does not establish whether any internal import step occurred.
- The REEF, ISLAND ENVO scope remains unresolved because its corrected key collides with PREGO RELATED. No guard bypass or provenance loss.
- No maintained edit, actual graph event, native history or canonical review save. Combined compatibility and fresh applied acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T222144Z-atoll-light-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Atoll: a laboratory light response and imported synonym scopes'
started_at: '2026-12-13T21:59:00Z'
finished_at: '2026-12-13T22:21:44.667688Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of the complete current record,
    exact source rows, original ontology stanzas, original article methods/results/Figure4,
    and complete private projection. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/atoll.yaml
    sha256: 3fc289b95398f694220cbd7073b61891ba829636f255812d971fe46aae73494d
    role: target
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
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000166
  path: data/habitats/terrestrial/atoll.yaml
  label: atoll
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll.yaml
    role: Maintained target input
summary: The private proposal restores two imported synonym scopes and adds a laboratory
  light-versus-dark response in rehydrated Aldabra colonies. A third synonym correction
  cannot safely preserve both source annotations with the present native representation
  and remains unresolved.
scope:
  description: One atoll owner, exact PREGO and ontology inputs, and one controlled
    laboratory contrast.
  selection: ENVO:00000166 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000166
  exclusions:
  - target: Oceanic island, coral reef and other island owners
    reason: The atoll material is an experimental example for this owner; related
      habitat records remain distinct.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/atoll-charpy2005-private/atoll.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000166
  summary: Focused validation passed; log SHA256 578d5c08bbabcc6bbafd3c9c97df71c61d8e454ace562877ed041825d62cf976.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/atoll.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000166
  summary: Focused validation passed; log SHA256 b79322bde05bcaebd909b17afedcbfbbc5cef4cb3f121901af64587c5ad76823.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/atoll-charpy2005-private/projection-atoll.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000166
  summary: Focused validation passed; log SHA256 c782619da5b500a3fb626357404aaff11a7dd4b51d48fa5db8a6ec9ac4f79c0e.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_atoll_whitton1979.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000166
  summary: All3217 other complete concepts unchanged. The colliding ENVO/PREGO synonym
    pair remains intact.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000166
  summary: Private proposal only; current full QC belongs to the preceding committed
    batch.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000166
  summary: Private proposal only; current full QC belongs to the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/atoll.yaml
  locator: Complete maintained record
  summary: EXACT/SEEDED atoll, oceanic-island superclass, three TAXON assertions and
    three ranked taxa. Graphless; all provenance and lifecycle fields are preserved.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: 3fc289b95398f694220cbd7073b61891ba829636f255812d971fe46aae73494d
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/atoll-charpy2005-private/exact-context.json
  locator: PATHS500; PREGO habitat457 and taxa4164-4166; ontology6750/6806; subclass4796
  summary: All exact captured rows read. Hidden/ignored-inclusive owner/mint text
    search in four native trees returned no matches. Parent oceanic island has no
    PATHS row; no global file absence claim.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: 90cf148cdb1f16d082d7520502f27fa26897e258d971ea22cbc6b7bbdc8f8d00
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2216/i0031-8884-18-3-278.1
  locator: Materials and methods pp279-281; Results pp283-284; Figure4 first panel
  summary: TypeC Nostoc commune colonies from IlePicard/Aldabra were dry-stored one
    year and rewetted for laboratory assays at32C. Figure4 shows higher cumulative
    chlorophyll-normalized ethylene production in light than dark after the initial
    lag.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: a4305a4bcea41eb04858698e197423b941fc2d9c04ad3cf2ff80a8776fc3b60f
- evidence_id: E4
  kind: primary_source
  reference: https://etheses.durham.ac.uk/id/eprint/9528/
  locator: Potts1995 Desiccation tolerance; PDF pages83-92 reprint Whitton, Donaldson
    and Potts1979
  summary: The complete ten-page article was inspected in the institutional thesis
    original. The full350-page thesis is a distinct library object, not the DOI article.
    Source policy/title and final page also inspected.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: a4305a4bcea41eb04858698e197423b941fc2d9c04ad3cf2ff80a8776fc3b60f
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/atoll-whitton1979-source-reading.json
  locator: Original-source reading and limits
  summary: The first Figure4 panel is the selected contrast; no field flux, exact
    rate, statistical significance, replication count or molecular mechanism is inferred.
    Historical colony identification is retained as source wording; no new taxon grounding.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: d0b9f38b7378527e82fb1038f91a96497f832e51f04c5081ec779277cef0eb2a
- evidence_id: E6
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original ENVO release2026-10-23, complete atoll and oceanic-island stanzas
  summary: Island is BROAD; reef and REEF, ISLAND are RELATED. Oceanic island is the
    direct superclass. No raw ontology refresh.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/atoll-annotation-preparation.json
  locator: Two exact native correction appends and retained source collision
  summary: Island and reef can be corrected. REEF, ISLAND has ENVO EXACT and PREGO
    RELATED entries; the native unique-text guard rejects this correction, and the
    synonym map has only one source per text/type key. Preserve both sources pending
    a supported solution.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: 8befde1cfaaa4c7b208b81b261f5e556ee46ea304606773597d9ed7c40804feb
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/atoll-whitton1979-projection-proof.json
  locator: Complete current/projection/diff and focused validation
  summary: One graph and two synonym changes only. Unrelated concepts, the remaining
    synonym collision and all source assertions/taxa are unchanged. No actual event/history
    or maintained mutation.
  accessed_at: '2026-12-13T22:21:44.667688Z'
  support: supports
  snapshot_sha256: d26a1485a2f4773448a0e7dc78d029859b8b32772a2215b4789ac7aa23d69690
assessments:
- assessment_id: A1
  area: identity
  topic: Atoll identity and hierarchy
  outcome: supported
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Canonical atoll identity and oceanic-island superclass remain intact.
- assessment_id: A2
  area: identity
  topic: Imported synonym scopes
  outcome: concern
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E1
  - E6
  - E7
  summary: Two corrections are ready; REEF, ISLAND requires a provenance-preserving
    representation/correction approach before change.
- assessment_id: A3
  area: graph
  topic: Laboratory light response
  outcome: supported
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E3
  - E4
  - E5
  - E8
  summary: The controlled light/dark contrast supports the qualitative assay response,
    restricted to rehydrated Aldabra typeC colonies under stated laboratory conditions.
- assessment_id: A4
  area: completeness
  topic: Partial scientific review and unapplied proposal
  outcome: concern
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E1
  - E5
  - E7
  - E8
  summary: The maintained record remains graphless and one synonym problem remains.
    Existing PREGO taxa are preserved and were not independently re-audited as characteristic
    populations. No exhaustive mechanism coverage claim.
findings:
- finding_id: F1
  issue_key: atoll-island-reef-synonym-scopes
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Two imported synonyms have overly strong scopes
  description: Restore island to BROAD and reef to RELATED using exact native correction
    rows.
  target_ids:
  - ENVO:00000166
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional graph concerns preserve
    canonical identity. F3 remains open; do not bypass the source-provenance guard
    or silently discard either source.
- finding_id: F2
  issue_key: atoll-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported laboratory light response is absent
  description: Add the scoped light-versus-dark acetylene-reduction example from Aldabra
    colonies.
  target_ids:
  - ENVO:00000166
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional graph concerns preserve
    canonical identity. F3 remains open; do not bypass the source-provenance guard
    or silently discard either source.
- finding_id: F3
  issue_key: atoll-reef-island-synonym-provenance-collision
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: A third synonym correction collides with another source annotation
  description: The ENVO REEF, ISLAND entry should be RELATED, but PREGO already has
    that text/type. The existing correction guard and one-source map cannot preserve
    both with a simple row. Retain both annotations until a supported provenance-preserving
    correction is available.
  target_ids:
  - ENVO:00000166
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional graph concerns preserve
    canonical identity. F3 remains open; do not bypass the source-provenance guard
    or silently discard either source.
actions:
- action_id: R1
  description: Apply the reviewed light assay and two synonym corrections after preceding
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation corrections and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
  - Apply only the reviewed overlay and two exact correction rows; preserve the colliding
    synonym pair, identity, parent, source assertions, taxa and lifecycle.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force and read the complete canary, regenerate corpus/site, inspect changes, and
    pass reproduction, ontology correspondence and fresh full QC.
  - Save the applied scientific follow-up before resolving F1-F2. Retain F3 and all
    experimental limitations.
- action_id: R2
  description: Resolve the third synonym scope with complete source preservation.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  acceptance_checks:
  - Retain both original source assertions in any supported correction.
  - Do not weaken the unique-text guard or overwrite the PREGO source.
  - Validate and scientifically review the separate remedy before resolving F3.
limitations:
- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism
  coverage.
- One laboratory light/dark time course after a year of dry storage, rewetting in
  medium and incubation at32C. Figure4 supplies no error bars, explicit replicate
  count or test; usually3colonies per flask is not3independent replicates.
- Acetylene reduction is a proxy, not direct N2 fixation or field flux. No exact rate,
  nitrogenase-gene mechanism or pure-culture claim. The English colony comparison
  has different storage/temperature and is excluded.
- Historical source identification as typeC Nostoc commune is retained in prose only.
  No attribution to the three existing PREGO taxa, which were not independently re-audited
  in this partial review.
- Original assay Methods/Results and Figure4 pixels read. Rotated field Tables2/4,
  other thesis papers and raw data were not assessed. The whole thesis is retained
  unchanged as a separate source object.
- Durham repository permission allows unchanged fulltext for research, education or
  nonprofit purposes with citation and metadata link; author and embedded publisher
  copyright notices remain. This is not a CC or unrestricted-use claim. Thesis ingestion
  exit1. Verified durable import=False; verified publication=False. Original preserved;
  no retry. An exit1 generic failure does not establish whether any internal import
  step occurred.
- The REEF, ISLAND ENVO scope remains unresolved because its corrected key collides
  with PREGO RELATED. No guard bypass or provenance loss.
- No maintained edit, actual graph event, native history or canonical review save.
  Combined compatibility and fresh applied acceptance remain required.
links:
- .temp/soil-causal-20261210/atoll-whitton1979-projection-proof.json
- .temp/soil-causal-20261210/atoll-whitton1979-projection-reading.json
- .temp/soil-causal-20261210/atoll-whitton1979-source-reading.json
- .temp/soil-causal-20261210/atoll-annotation-preparation.json
```
