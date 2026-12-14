# Cave wall: material hierarchy, synonym scope and a culture composition response

- Review: 20261213T205413Z-cave-wall-mineral-composition-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T20:42:50Z
- Finished UTC: 2026-12-13T20:54:13.254521Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current record treats a cave as a superclass of its wall and bare Wall as an exact synonym. A private proposal corrects both inputs and adds the measured carbonate-composition contrast between two media inoculated with a wall-derived isolate. Counts, canonical identity and lifecycle are preserved.

## Scope And Provenance

One ENVO cave-wall owner and its exact GOLD source path; a bounded culture experiment.

Selection: ENVO:00002144 from the graphless terrestrial ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002144 | data/habitats/terrestrial/cave_wall.yaml | generated | cave wall |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | ENVO:00002144 | Actual focused validation; log SHA256 394a62fbd8e0e977bff140e0682989ea510a9fda6eab26a353bb3f44d8e84efb. |
| projection-strict | passed | True | ENVO:00002144 | Actual focused validation; log SHA256 0b588f1cf360eaa549d94f2cab758af3414aaddbeadad608a91cc010ddeb9b1c. |
| Overlay schema validation | passed | True | ENVO:00002144 | Session87898 exited0 with No issues found; original result retained in source-reading receipt. |
| Whole-corpus projection isolation | passed | True | ENVO:00002144 | Only this complete concept changes; all3217 others remain unchanged. |
| Applied quality gate | unavailable | True | ENVO:00002144 | Private proposal only. The running full QC covers the preceding committed batch; fresh applied acceptance is still required. |
| Applied ontology correspondence | unavailable | True | ENVO:00002144 | Private proposal only. The running full QC covers the preceding committed batch; fresh applied acceptance is still required. |

## Scientific And Domain Assessments

### Wall material versus cave context

identity: concern. Targets: ENVO:00002144.

Exclude only the GOLD cave parent; retain the three ontology superclasses. Bare Wall has broader scope than cave wall.

### Culture carbonate-composition response

graph: supported. Targets: ENVO:00002144.

The endpoint comparison supports higher measured magnesium content under the supplemented medium. Magnesium and sulfate effects are not separated. Biological replication and significance are unresolved.

### Source and lifecycle boundaries

provenance: supported. Targets: ENVO:00002144.

Preserve EXACT/SEEDED status, both ORGANISM assertions, canonical label and definition. The experimental isolate is an example from this habitat type, not a newly asserted GOLD member.

### Unapplied proposal

completeness: concern. Targets: ENVO:00002144.

The maintained record remains graphless until accepted application. This is partial mechanism coverage and same-agent review.

## Findings

### F1: Cave is not a superclass of its wall

major / open / confirmed; issue key: cave-wall-cave-context-parent.

Remove the exact GOLD context contribution while preserving independent ontology parents.

### F2: Bare Wall is broader than cave wall

minor / open / confirmed; issue key: cave-wall-wall-synonym-scope.

Correct only the unique GOLD synonym type and preserve its source label.

### F3: A supported culture composition response is absent

minor / open / confirmed; issue key: cave-wall-causal-graph-gap.

Add the bounded wall-isolate graph with the assay and replication limits intact.

## Recommended Actions And Acceptance Checks

### R1

Apply the graph and two input corrections after preceding-batch acceptance.

- Wait for preceding-batch full QC acceptance; refresh source hashes and native finding heads.
- Apply only the reviewed overlay and exact two append rows, keeping all other input bytes and status/count fields.
- Append one real ADD_CAUSAL_GRAPH event and three native histories: overlay CREATE, parent-row EDIT and annotation-row EDIT.
- Validate, force and read the complete canary, regenerate corpus and site, inspect complete diffs, and pass reproduction, product correspondence and fresh full QC.
- Save the applied scientific follow-up before resolving F1-F3. Preserve nonmonotonic intermediate values, measurement-method differences and all source/replication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cave_wall.yaml; Complete current record and exact native context | supports | ENVO cave-wall identity, two ORGANISM assertions, three true ontology parents plus a GOLD cave-context parent, and the broad source label Wall. Exact source item is GOLD.c698546979; no existing target graph. |
| E2 | .temp/soil-causal-20261210/cave-wall-lange2024-private/exact-context.json; Exact source row811, PATHS647, ontology definitions and three subclass rows; hidden/ignored-inclusive native search | supports | The cave is an open chamber; its wall is a surface-layer part. Frozen ontology subclasses do not include cave. Retain all independent subclasses and source units. |
| E3 | https://doi.org/10.1038/s41598-024-53131-y; Original JATS Sec3, Sec7, Sec10, Sec13 and Sec14 | supports | OAR-202 originates from aragonite-coated cave wall. The selected contrast holds culture strain, temperature and other reported medium ingredients constant while adding magnesium sulfate. It measures recovered-carbonate composition. |
| E4 | https://doi.org/10.1038/s41598-024-53131-y; Original supplementary S4 merged OAR-202 row, S5/S7 target rows and complete S10-S11 | supports | The highest-supplement versus baseline mean EDS magnesium values are10.4 versus1.3mol%. Two high-supplement and three baseline measurements are reported; these do not establish independent culture replication. Other medium concentrations are fixed. |
| E5 | https://doi.org/10.1038/s41598-024-53131-y; Complete original Figure6 visually inspected | supports | Intermediate EDS measurements are nonmonotonic, the B4M0.25 mean differs from S10, and EDS values differ from unit-cell estimates. Only the bounded endpoint contrast is selected. |
| E6 | .temp/soil-causal-20261210/cave-wall-lange2024-source-reading.json; Bounded source reading and rejected inferences | supports | No field rate, increased total precipitation, temperature-only response, EPS mediator or exact GOLD-member identity is claimed. Closest-relative sequence is not an OAR-202 sequence accession. |
| E7 | .temp/soil-causal-20261210/cave-wall-lange2024-projection-proof.json; Exact two-row projection and focused checks | supports | One three-node/two-edge graph, one context-parent exclusion and one synonym-scope correction affect only this owner. Complete projection and diff were read. |
| E8 | .temp/soil-causal-20261210/cave-lange2024-article-ingest-terminal.json; Actual article registration terminal | supports | The CC-BY-4.0 XML was imported durably with exit2; publication is pending. Supplement and Figure6 registration are separate and still running at last observation; no shared claim. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent peer review or exhaustive mechanism coverage.
- The response concerns one isolated strain in supplied culture medium, not the intact wall community, every cave or a particular GOLD organism.
- Magnesium sulfate supplementation changes both ions. The selected endpoint is composition, not total precipitation or growth. No exclusive EPS or protein mediator is established.
- Instrumental measurements are not independent biological replicates. No significance test, raw diffraction reanalysis or whole supplement image audit was performed.
- The intermediate EDS values are nonmonotonic and one displayed mean differs between figure and supplement. No monotonic quantitative response is selected.
- Temperature experiments have different packaging/duration descriptions, and the negative-control wording is ambiguous; neither comparison supports the selected edge.
- The primary article is durably imported with publication pending. Component registrations are still running at last observation; preserve their later receipts. User-designated local-only sources remain local.
- No maintained edits, graph events, session histories or canonical save have occurred. Combined compatibility and fresh applied acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T205413Z-cave-wall-mineral-composition-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cave wall: material hierarchy, synonym scope and a culture composition response'
started_at: '2026-12-13T20:42:50Z'
finished_at: '2026-12-13T20:54:13.254521Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of the complete record and native
    projection, exact source rows, original primary Methods and Results, Figure6 pixels
    and selected supplementary tables. No independent peer review.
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
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cave_wall.yaml
    sha256: 95c9508c63304e508c15501c6a6a26de4ef33be698b35a119961470bb911a89d
    role: target
  - path: data/habitats/terrestrial/wall_surface.yaml
    sha256: a32c1fd1abbffcd582348f0b4a0a5ff99605e23bdac24a863b67ad0184e2263d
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
- target_id: ENVO:00002144
  path: data/habitats/terrestrial/cave_wall.yaml
  label: cave wall
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_wall.yaml
    role: Maintained target input
summary: The current record treats a cave as a superclass of its wall and bare Wall
  as an exact synonym. A private proposal corrects both inputs and adds the measured
  carbonate-composition contrast between two media inoculated with a wall-derived
  isolate. Counts, canonical identity and lifecycle are preserved.
scope:
  description: One ENVO cave-wall owner and its exact GOLD source path; a bounded
    culture experiment.
  selection: ENVO:00002144 from the graphless terrestrial ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002144
  exclusions:
  - target: Separate minted wall-surface, cave-spicule, whole-cave and biofilm records
    reason: They have distinct identities and are not changed or scientifically resolved
      by this review.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/cave_wall.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002144
  summary: Actual focused validation; log SHA256 394a62fbd8e0e977bff140e0682989ea510a9fda6eab26a353bb3f44d8e84efb.
- check_id: C2
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/cave-wall-lange2024-private/projection-cave_wall.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002144
  summary: Actual focused validation; log SHA256 0b588f1cf360eaa549d94f2cab758af3414aaddbeadad608a91cc010ddeb9b1c.
- check_id: C3
  name: Overlay schema validation
  command: just validate-causal .temp/soil-causal-20261210/cave-wall-lange2024-private/cave_wall.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002144
  summary: Session87898 exited0 with No issues found; original result retained in
    source-reading receipt.
- check_id: C4
  name: Whole-corpus projection isolation
  command: uv run python .temp/soil-causal-20261210/project_cave_wall_lange2024.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002144
  summary: Only this complete concept changes; all3217 others remain unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002144
  summary: Private proposal only. The running full QC covers the preceding committed
    batch; fresh applied acceptance is still required.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002144
  summary: Private proposal only. The running full QC covers the preceding committed
    batch; fresh applied acceptance is still required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cave_wall.yaml
  locator: Complete current record and exact native context
  summary: ENVO cave-wall identity, two ORGANISM assertions, three true ontology parents
    plus a GOLD cave-context parent, and the broad source label Wall. Exact source
    item is GOLD.c698546979; no existing target graph.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: 95c9508c63304e508c15501c6a6a26de4ef33be698b35a119961470bb911a89d
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-wall-lange2024-private/exact-context.json
  locator: Exact source row811, PATHS647, ontology definitions and three subclass
    rows; hidden/ignored-inclusive native search
  summary: The cave is an open chamber; its wall is a surface-layer part. Frozen ontology
    subclasses do not include cave. Retain all independent subclasses and source units.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: a070d72061ffcc85f03fcdf4819055997df715b90832ddcecac58ec5534b0d29
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-024-53131-y
  locator: Original JATS Sec3, Sec7, Sec10, Sec13 and Sec14
  summary: OAR-202 originates from aragonite-coated cave wall. The selected contrast
    holds culture strain, temperature and other reported medium ingredients constant
    while adding magnesium sulfate. It measures recovered-carbonate composition.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: e5a54aae2b49eef50c6f3799b5829064a1489ef25e991888d05d6571d21235a9
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-024-53131-y
  locator: Original supplementary S4 merged OAR-202 row, S5/S7 target rows and complete
    S10-S11
  summary: The highest-supplement versus baseline mean EDS magnesium values are10.4
    versus1.3mol%. Two high-supplement and three baseline measurements are reported;
    these do not establish independent culture replication. Other medium concentrations
    are fixed.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: 009b40b5cdb3845472fd7a779f9448a1da2ad6d4045dd15e264a1165f0755d74
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-024-53131-y
  locator: Complete original Figure6 visually inspected
  summary: Intermediate EDS measurements are nonmonotonic, the B4M0.25 mean differs
    from S10, and EDS values differ from unit-cell estimates. Only the bounded endpoint
    contrast is selected.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: 9965fc92f49f0a756ba3afc591cbcf9bb3a1f261e2f01e5f72b72f0f0bfe7e99
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-wall-lange2024-source-reading.json
  locator: Bounded source reading and rejected inferences
  summary: No field rate, increased total precipitation, temperature-only response,
    EPS mediator or exact GOLD-member identity is claimed. Closest-relative sequence
    is not an OAR-202 sequence accession.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: 670b0c87ee72f23c016774b25ae0ddb60ac4befe0562efd67bd7ca21dc1df7b3
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/cave-wall-lange2024-projection-proof.json
  locator: Exact two-row projection and focused checks
  summary: One three-node/two-edge graph, one context-parent exclusion and one synonym-scope
    correction affect only this owner. Complete projection and diff were read.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: f44e5f4d77d8677b48acc07a79ead907d15329c3f71698f3737c57efb8426dbb
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-lange2024-article-ingest-terminal.json
  locator: Actual article registration terminal
  summary: The CC-BY-4.0 XML was imported durably with exit2; publication is pending.
    Supplement and Figure6 registration are separate and still running at last observation;
    no shared claim.
  accessed_at: '2026-12-13T20:54:13.254521Z'
  support: supports
  snapshot_sha256: ff49490f6029a78f54b5bdd4c009eb304f738e3c0f4f2b5c3318f3a3e4c3203f
assessments:
- assessment_id: A1
  area: identity
  topic: Wall material versus cave context
  outcome: concern
  target_ids:
  - ENVO:00002144
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Exclude only the GOLD cave parent; retain the three ontology superclasses.
    Bare Wall has broader scope than cave wall.
- assessment_id: A2
  area: graph
  topic: Culture carbonate-composition response
  outcome: supported
  target_ids:
  - ENVO:00002144
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E7
  summary: The endpoint comparison supports higher measured magnesium content under
    the supplemented medium. Magnesium and sulfate effects are not separated. Biological
    replication and significance are unresolved.
- assessment_id: A3
  area: provenance
  topic: Source and lifecycle boundaries
  outcome: supported
  target_ids:
  - ENVO:00002144
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  summary: Preserve EXACT/SEEDED status, both ORGANISM assertions, canonical label
    and definition. The experimental isolate is an example from this habitat type,
    not a newly asserted GOLD member.
- assessment_id: A4
  area: completeness
  topic: Unapplied proposal
  outcome: concern
  target_ids:
  - ENVO:00002144
  evidence_ids:
  - E6
  - E7
  - E8
  summary: The maintained record remains graphless until accepted application. This
    is partial mechanism coverage and same-agent review.
findings:
- finding_id: F1
  issue_key: cave-wall-cave-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Cave is not a superclass of its wall
  description: Remove the exact GOLD context contribution while preserving independent
    ontology parents.
  target_ids:
  - ENVO:00002144
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: The false superclass is a major semantic error. The one broader
    alias annotation and missing optional graph are minor; canonical identity and
    source counts remain intact. Findings stay open until accepted application.
- finding_id: F2
  issue_key: cave-wall-wall-synonym-scope
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Bare Wall is broader than cave wall
  description: Correct only the unique GOLD synonym type and preserve its source label.
  target_ids:
  - ENVO:00002144
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: The false superclass is a major semantic error. The one broader
    alias annotation and missing optional graph are minor; canonical identity and
    source counts remain intact. Findings stay open until accepted application.
- finding_id: F3
  issue_key: cave-wall-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported culture composition response is absent
  description: Add the bounded wall-isolate graph with the assay and replication limits
    intact.
  target_ids:
  - ENVO:00002144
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
    path: curation/causal_graphs/cave_wall.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: The false superclass is a major semantic error. The one broader
    alias annotation and missing optional graph are minor; canonical identity and
    source counts remain intact. Findings stay open until accepted application.
actions:
- action_id: R1
  description: Apply the graph and two input corrections after preceding-batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00002144
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_wall.yaml
    role: Maintained target input
  generator: Native causal overlay, source-parent exclusion, annotation correction
    and validated seeder
  acceptance_checks:
  - Wait for preceding-batch full QC acceptance; refresh source hashes and native
    finding heads.
  - Apply only the reviewed overlay and exact two append rows, keeping all other input
    bytes and status/count fields.
  - 'Append one real ADD_CAUSAL_GRAPH event and three native histories: overlay CREATE,
    parent-row EDIT and annotation-row EDIT.'
  - Validate, force and read the complete canary, regenerate corpus and site, inspect
    complete diffs, and pass reproduction, product correspondence and fresh full QC.
  - Save the applied scientific follow-up before resolving F1-F3. Preserve nonmonotonic
    intermediate values, measurement-method differences and all source/replication
    limits.
limitations:
- Same-agent partial scientific review, not independent peer review or exhaustive
  mechanism coverage.
- The response concerns one isolated strain in supplied culture medium, not the intact
  wall community, every cave or a particular GOLD organism.
- Magnesium sulfate supplementation changes both ions. The selected endpoint is composition,
  not total precipitation or growth. No exclusive EPS or protein mediator is established.
- Instrumental measurements are not independent biological replicates. No significance
  test, raw diffraction reanalysis or whole supplement image audit was performed.
- The intermediate EDS values are nonmonotonic and one displayed mean differs between
  figure and supplement. No monotonic quantitative response is selected.
- Temperature experiments have different packaging/duration descriptions, and the
  negative-control wording is ambiguous; neither comparison supports the selected
  edge.
- The primary article is durably imported with publication pending. Component registrations
  are still running at last observation; preserve their later receipts. User-designated
  local-only sources remain local.
- No maintained edits, graph events, session histories or canonical save have occurred.
  Combined compatibility and fresh applied acceptance remain pending.
links:
- .temp/soil-causal-20261210/cave-wall-lange2024-projection-proof.json
- .temp/soil-causal-20261210/cave-wall-lange2024-projection-reading.json
- .temp/soil-causal-20261210/cave-wall-lange2024-source-reading.json
```
