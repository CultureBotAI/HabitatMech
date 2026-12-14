# Island: a sampled-peat temperature response and synonym scope

- Review: 20261213T102112Z-island-peat-temperature-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:59:33.526975Z
- Finished UTC: 2026-12-13T10:21:12.844597Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph describes one island peat incubation. One unique synonym scope is repaired privately; four source collisions remain. Application and full acceptance are pending. The exact official placename JSON has now been read and confirms the geographic context.

## Scope And Provenance

Whole island record, selected native inputs, one measured peat-component response and imported synonym scope.

Selection: ENVO:00000098 from the frozen expanded terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000098 | data/habitats/terrestrial/island.yaml | generated | island |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000098 | Actual exit zero; log SHA256 3518fddcf5188ab4de9bba77186870571a1c65964323923a314d3f8c881ccf75. |
| Native focused validation: current-strict | passed | True | ENVO:00000098 | Actual exit zero; log SHA256 6df0f17705b78c9c5fff768b5e5f07708b99bbb59fec9eff6e0ef2169f4eda98. |
| Native focused validation: projection-strict | passed | True | ENVO:00000098 | Actual exit zero; log SHA256 4aad16116d28b102c89357835dfadb26e8d94325f9fef43920bf98b05840a90f. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000098 | Private proposal only. Actual events/history, maintained canary, products and full acceptance are pending. The live QC covers the earlier committed batch. |

## Scientific And Domain Assessments

### Island identity and sampled peat

identity: supported. Targets: ENVO:00000098.

The island remains a landform under planetary landmass. Peat collected on Spitsbergen supplies one component example and does not redefine the owner as peatland. TERRESTRIAL is a coarse reporting category.

### Selected temperature contrast

graph: supported. Targets: ENVO:00000098.

One context edge locates the assay and one response edge describes the 10 versus 1 Celsius result. One field block and paired aliquots limit generality. The equal durations avoid comparing endpoint accumulation across different temperature-window durations.

### Source annotations and imported associations

provenance: concern. Targets: ENVO:00000098.

Hummock can be corrected through the current guard. Four further ENVO aliases overstate their scope alongside PREGO entries. All displayed taxa and the 70-assertion count remain intact; historical isolation contexts and current taxon nomenclature are unaudited.

### Application and residual collisions

completeness: concern. Targets: ENVO:00000098.

Focused private checks do not establish maintained acceptance or exhaustive island mechanism coverage. The graph and unique correction do not resolve the four remaining annotation collisions.

## Findings

### F1: Supported peat-component example is not maintained

minor / open / confirmed; issue key: envo-00000098-tveit2015-peat-assay-missing.

The current record lacks a graph. The private temperature response passed focused checks but awaits actual application and full acceptance.

### F2: Hummock has overstated exact scope

major / open / confirmed; issue key: envo-00000098-hummock-synonym-scope.

The inspected ENVO source assigns RELATED scope. One exact guarded row repairs this privately.

### F3: Four synonym repairs require preserving PREGO annotations

major / open / confirmed; issue key: envo-00000098-synonym-source-collisions.

Eyot, holm, isle and islet have exact ENVO scopes alongside related PREGO entries. The current guard cannot change only the ENVO scope while preserving both sources.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, save this proposal and apply the graph plus the single guarded annotation row.

- Refresh current source hashes and all finding heads; preserve proposal provenance and persist the native review before mutation.
- Append one actual graph event and two native histories. Append only the exact hummock row to the then-current table; never copy the private full table.
- Force and read the complete canary, regenerate without pruning, inspect full differences, and run causal, strict, evidence, ontology, corpus, product and full QC checks.
- Commit accepted work and save an applied follow-up before resolving F1/F2. Preserve identity, broader parent, source counts, all 25 displayed taxa and lifecycle; retain F3.

### R2

Review a source-preserving correction path for the four collision aliases.

- Retain ENVO and PREGO provenance when text/scope coincide; do not remove entries to satisfy the guard.
- Use meaningful regression checks, target canaries and complete native acceptance before disposing the residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/island.yaml; Complete maintained island record | supports | EXACT/SEEDED island landform with planetary-landmass parent, 70 PREGO TAXON assertions, 25 displayed taxa and five exact ENVO aliases. No graph or measured environmental-parameter instance is present. |
| E2 | .temp/soil-causal-20261210/island-tveit2015-private/native-rows.json; All 43 selected native rows | supports | PATHS, PREGO and ontology rows account for the identity, broader parent, annotation sources, 70-assertion pool and 25 displayed associations. Scores and ranks are not abundances or assay measurements. |
| E3 | https://doi.org/10.1073/pnas.1420797112; Original XML Methods and initial Results; original Figure 1A/B | supports | Uninhibited A/B tubes from peat block e compare 10 with 1 Celsius over equal 39-day periods after 171 days at 4 Celsius. Corrected methane production is greater at 10 Celsius; Figure 1 pixels were inspected. |
| E4 | .temp/soil-causal-20261210/island-tveit2015-source-reading.json; Selected source reading and geographic placement | supports | The original reading receipt records selected experimental details and the earlier indexed placename lead. The Challinor publisher abstract was read and places Broggerhalvoya on the island of Vestspitsbergen. E8 supplies the now-inspected official placename original. The article XML and figure remain local. |
| E5 | .temp/soil-causal-20261210/island-tveit2015-projection-proof.json; Complete private native corpus comparison | supports | Only this owner gains the graph, one synonym-scope repair and its derived annotation history. All 3217 unrelated complete concepts remain unchanged. No actual graph event or session history is claimed. |
| E6 | .temp/soil-causal-20261210/island-annotation-scope-assessment.json; Five ENVO aliases and native correction guard | supports | All five aliases are RELATED in the inspected ontology. Hummock uniquely matches the native guard; eyot, holm, isle and islet also have PREGO entries and must remain pending a source-preserving implementation. |
| E7 | https://purl.obolibrary.org/obo/envo.obo; Verified ENVO 2026-10-23 island and planetary-landmass stanzas | supports | The original supports the current label, definition and broader parent. Its typed RELATED alias scopes differ from the untyped imported exact scopes. |
| E8 | https://api.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d; Complete 806-byte official placename JSON; id, title, official status, description and geometry | supports | Knudsenheia is described as barren land north on Broggerhalvoya, Oscar II Land. Coordinates are 11.818662 E, 78.94008 N. This directly verifies the contextual link from the named sampling site to the peninsula; it does not establish experimental causality. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive island-mechanism coverage.
- The complete current record, all 43 selected native rows, candidate, projection and generated difference were read. The 70 upstream isolation contexts and present-day nomenclature were not independently revalidated.
- Selected original XML Methods and Results and original Figure 1A/B were read; supplementary figures, raw measurements and the full omics analysis were not independently assessed.
- One field block supplied the gradient. Two laboratory series do not provide independent field replication. No exact effect size, pairwise P value, universal threshold or field methane flux is claimed.
- The 171-day preincubation and anoxic slurry preparation constrain transfer to undisturbed environments. No causal microbial taxon, gene, protein or trophic mediator is inferred from the source associations.
- The complete official placename JSON was acquired through the public Norwegian Polar Institute API and read. The Challinor publisher abstract was read; its full geological paper was not acquired. Geography supports context only. A library registration attempt for the factual JSON exited 1 with a generic failure; no verified import or shared publication is claimed.
- The primary XML and publisher Figure 1 are validated local originals. The XML says freely available through the PNAS open access option without an explicit redistribution licence; neither file was registered or published.
- The ontology evidence is the verified cached 2026-10-23 release, not a newly fetched latest release. One guarded correction leaves four collisions open.
- Hidden/ignored-inclusive searches and exact target inspection found no prior island overlay or target review. A sea-ice review mentions island in a GOLD MIxS context row; it is not an island review.
- No canonical save, actual graph event/history, maintained mutation, commit or applied acceptance. Fixed53 remains unchanged.
- This is a private revision of an unsaved proposal. The earlier draft and reading receipt remain unchanged for audit; no prior canonical finding is resolved or superseded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T102112Z-island-peat-temperature-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Island: a sampled-peat temperature response and synonym scope'
started_at: '2026-12-13T09:59:33.526975Z'
finished_at: '2026-12-13T10:21:12.844597Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole maintained record,
    all 43 selected native rows, selected original XML Methods and Results, original
    Figure 1 pixels, geography evidence, typed ontology stanzas, candidate, projection
    and complete generated difference. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/island.yaml
    sha256: 716a7901f1006042d3c3ccc0f712af0dcb45b00bcd0b4494ae67a52b29f776e5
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
- target_id: ENVO:00000098
  path: data/habitats/terrestrial/island.yaml
  label: island
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/island.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
summary: A private three-node, two-edge graph describes one island peat incubation.
  One unique synonym scope is repaired privately; four source collisions remain. Application
  and full acceptance are pending. The exact official placename JSON has now been
  read and confirms the geographic context.
scope:
  description: Whole island record, selected native inputs, one measured peat-component
    response and imported synonym scope.
  selection: ENVO:00000098 from the frozen expanded terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000098
  exclusions:
  - target: Historical PREGO isolation contexts, all islands and the source omics
      networks
    reason: The selected laboratory comparison uses one field peat block. Historical
      taxa are not experimentally assigned participants, and associations do not prove
      mediation.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/island-tveit2015-private/island.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000098
  summary: Actual exit zero; log SHA256 3518fddcf5188ab4de9bba77186870571a1c65964323923a314d3f8c881ccf75.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/island.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000098
  summary: Actual exit zero; log SHA256 6df0f17705b78c9c5fff768b5e5f07708b99bbb59fec9eff6e0ef2169f4eda98.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/island-tveit2015-private/projection-island.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000098
  summary: Actual exit zero; log SHA256 4aad16116d28b102c89357835dfadb26e8d94325f9fef43920bf98b05840a90f.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000098
  summary: Private proposal only. Actual events/history, maintained canary, products
    and full acceptance are pending. The live QC covers the earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/island.yaml
  locator: Complete maintained island record
  summary: EXACT/SEEDED island landform with planetary-landmass parent, 70 PREGO TAXON
    assertions, 25 displayed taxa and five exact ENVO aliases. No graph or measured
    environmental-parameter instance is present.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 716a7901f1006042d3c3ccc0f712af0dcb45b00bcd0b4494ae67a52b29f776e5
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/island-tveit2015-private/native-rows.json
  locator: All 43 selected native rows
  summary: PATHS, PREGO and ontology rows account for the identity, broader parent,
    annotation sources, 70-assertion pool and 25 displayed associations. Scores and
    ranks are not abundances or assay measurements.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 7795983e064e2d43ef51fc77e54cd5900150d8117ce4598780fabfd5924c8aca
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1420797112
  locator: Original XML Methods and initial Results; original Figure 1A/B
  summary: Uninhibited A/B tubes from peat block e compare 10 with 1 Celsius over
    equal 39-day periods after 171 days at 4 Celsius. Corrected methane production
    is greater at 10 Celsius; Figure 1 pixels were inspected.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 8e272be41810d8d32d55266498be18d7a95636ef3706ab37084c9c51f3d0b1a6
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/island-tveit2015-source-reading.json
  locator: Selected source reading and geographic placement
  summary: The original reading receipt records selected experimental details and
    the earlier indexed placename lead. The Challinor publisher abstract was read
    and places Broggerhalvoya on the island of Vestspitsbergen. E8 supplies the now-inspected
    official placename original. The article XML and figure remain local.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 4409786e4962afe66ca2f74abe476cfb979fc7fd731ce3a601faa63b09e40802
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/island-tveit2015-projection-proof.json
  locator: Complete private native corpus comparison
  summary: Only this owner gains the graph, one synonym-scope repair and its derived
    annotation history. All 3217 unrelated complete concepts remain unchanged. No
    actual graph event or session history is claimed.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 7da173d4a85bd7cff53c483c2d50a801d8f37644368a16ae23f11597594cafe1
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/island-annotation-scope-assessment.json
  locator: Five ENVO aliases and native correction guard
  summary: All five aliases are RELATED in the inspected ontology. Hummock uniquely
    matches the native guard; eyot, holm, isle and islet also have PREGO entries and
    must remain pending a source-preserving implementation.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: add310c913d0d29fa33fe73b5a62ad39a073c67bce57adb6bfbd8ae56a1dbba7
- evidence_id: E7
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified ENVO 2026-10-23 island and planetary-landmass stanzas
  summary: The original supports the current label, definition and broader parent.
    Its typed RELATED alias scopes differ from the untyped imported exact scopes.
  accessed_at: '2026-12-13T10:01:56.750327Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E8
  kind: primary_source
  reference: https://api.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d
  locator: Complete 806-byte official placename JSON; id, title, official status,
    description and geometry
  summary: Knudsenheia is described as barren land north on Broggerhalvoya, Oscar
    II Land. Coordinates are 11.818662 E, 78.94008 N. This directly verifies the contextual
    link from the named sampling site to the peninsula; it does not establish experimental
    causality.
  accessed_at: '2026-12-13T10:21:12.844597Z'
  support: supports
  snapshot_sha256: c119eda20c4b6caa414be568b1f56eda3cd491a9d2b45ca111c88088e13e95b2
assessments:
- assessment_id: A1
  area: identity
  topic: Island identity and sampled peat
  outcome: supported
  target_ids:
  - ENVO:00000098
  evidence_ids:
  - E1
  - E2
  - E4
  - E7
  - E8
  summary: The island remains a landform under planetary landmass. Peat collected
    on Spitsbergen supplies one component example and does not redefine the owner
    as peatland. TERRESTRIAL is a coarse reporting category.
- assessment_id: A2
  area: graph
  topic: Selected temperature contrast
  outcome: supported
  target_ids:
  - ENVO:00000098
  evidence_ids:
  - E3
  - E4
  - E5
  - E8
  summary: One context edge locates the assay and one response edge describes the
    10 versus 1 Celsius result. One field block and paired aliquots limit generality.
    The equal durations avoid comparing endpoint accumulation across different temperature-window
    durations.
- assessment_id: A3
  area: provenance
  topic: Source annotations and imported associations
  outcome: concern
  target_ids:
  - ENVO:00000098
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: Hummock can be corrected through the current guard. Four further ENVO aliases
    overstate their scope alongside PREGO entries. All displayed taxa and the 70-assertion
    count remain intact; historical isolation contexts and current taxon nomenclature
    are unaudited.
- assessment_id: A4
  area: completeness
  topic: Application and residual collisions
  outcome: concern
  target_ids:
  - ENVO:00000098
  evidence_ids:
  - E5
  - E6
  summary: Focused private checks do not establish maintained acceptance or exhaustive
    island mechanism coverage. The graph and unique correction do not resolve the
    four remaining annotation collisions.
findings:
- finding_id: F1
  issue_key: envo-00000098-tveit2015-peat-assay-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported peat-component example is not maintained
  description: The current record lacks a graph. The private temperature response
    passed focused checks but awaits actual application and full acceptance.
  target_ids:
  - ENVO:00000098
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/island.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or independent field replication is inferred.
- finding_id: F2
  issue_key: envo-00000098-hummock-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Hummock has overstated exact scope
  description: The inspected ENVO source assigns RELATED scope. One exact guarded
    row repairs this privately.
  target_ids:
  - ENVO:00000098
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or independent field replication is inferred.
- finding_id: F3
  issue_key: envo-00000098-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Four synonym repairs require preserving PREGO annotations
  description: Eyot, holm, isle and islet have exact ENVO scopes alongside related
    PREGO entries. The current guard cannot change only the ENVO scope while preserving
    both sources.
  target_ids:
  - ENVO:00000098
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or independent field replication is inferred.
actions:
- action_id: R1
  description: After fixed53 acceptance, save this proposal and apply the graph plus
    the single guarded annotation row.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000098
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/island.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Native overlay loader, annotation hook, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current source hashes and all finding heads; preserve proposal provenance
    and persist the native review before mutation.
  - Append one actual graph event and two native histories. Append only the exact
    hummock row to the then-current table; never copy the private full table.
  - Force and read the complete canary, regenerate without pruning, inspect full differences,
    and run causal, strict, evidence, ontology, corpus, product and full QC checks.
  - Commit accepted work and save an applied follow-up before resolving F1/F2. Preserve
    identity, broader parent, source counts, all 25 displayed taxa and lifecycle;
    retain F3.
- action_id: R2
  description: Review a source-preserving correction path for the four collision aliases.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000098
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Retain ENVO and PREGO provenance when text/scope coincide; do not remove entries
    to satisfy the guard.
  - Use meaningful regression checks, target canaries and complete native acceptance
    before disposing the residual finding.
limitations:
- Same-agent partial review, not independent peer review or exhaustive island-mechanism
  coverage.
- The complete current record, all 43 selected native rows, candidate, projection
  and generated difference were read. The 70 upstream isolation contexts and present-day
  nomenclature were not independently revalidated.
- Selected original XML Methods and Results and original Figure 1A/B were read; supplementary
  figures, raw measurements and the full omics analysis were not independently assessed.
- One field block supplied the gradient. Two laboratory series do not provide independent
  field replication. No exact effect size, pairwise P value, universal threshold or
  field methane flux is claimed.
- The 171-day preincubation and anoxic slurry preparation constrain transfer to undisturbed
  environments. No causal microbial taxon, gene, protein or trophic mediator is inferred
  from the source associations.
- The complete official placename JSON was acquired through the public Norwegian Polar
  Institute API and read. The Challinor publisher abstract was read; its full geological
  paper was not acquired. Geography supports context only. A library registration
  attempt for the factual JSON exited 1 with a generic failure; no verified import
  or shared publication is claimed.
- The primary XML and publisher Figure 1 are validated local originals. The XML says
  freely available through the PNAS open access option without an explicit redistribution
  licence; neither file was registered or published.
- The ontology evidence is the verified cached 2026-10-23 release, not a newly fetched
  latest release. One guarded correction leaves four collisions open.
- Hidden/ignored-inclusive searches and exact target inspection found no prior island
  overlay or target review. A sea-ice review mentions island in a GOLD MIxS context
  row; it is not an island review.
- No canonical save, actual graph event/history, maintained mutation, commit or applied
  acceptance. Fixed53 remains unchanged.
- This is a private revision of an unsaved proposal. The earlier draft and reading
  receipt remain unchanged for audit; no prior canonical finding is resolved or superseded.
links:
- https://doi.org/10.1073/pnas.1420797112
- https://data.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d
- https://doi.org/10.1017/S0016756800048913
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/island-tveit2015-projection-proof.json
- .temp/soil-causal-20261210/island-tveit2015-source-reading.json
- .temp/soil-causal-20261210/island-annotation-scope-assessment.json
- https://api.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d
- .temp/soil-causal-20261210/island-knudsenheia-npdc-original-validation.json
```
