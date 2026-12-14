# Anthropogenic terrestrial biome: managed-soil assay proposal

- Review: 20261213T125257Z-anthrome-managed-soil-potential-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T12:49:01.087264Z
- Finished UTC: 2026-12-13T12:52:57.847476Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A privately checked four-node, three-edge graph supplies one agricultural soil example within an anthropogenic terrestrial biome. The graph is unapplied and the rank-11 source taxon label remains missing. This reuses an existing experiment without adding independent replication.

## Scope And Provenance

Whole anthropogenic-terrestrial-biome record, native provenance and a selected managed surface-soil comparison.

Selection: ENVO:01000219 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000219 | data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml | generated | anthropogenic terrestrial biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:01000219 | Actual exit zero; log SHA256 ea2fa5b4dd245ade1f58d2cd23312f6642a2fe6cd554a29355c86ab818f1ec23. |
| Focused native validation: overlay | passed | True | ENVO:01000219 | Actual exit zero; log SHA256 c9b8223f58cba14ab4877a89b8e0ff2d07a2d8ca122e116272e29a3c2f63f46f. |
| Focused native validation: projection-strict | passed | True | ENVO:01000219 | Actual exit zero; log SHA256 2b54a8db7e0f4d014b61c6bbc0f01602c04476a21a60c5a931e5da34f14ec568. |
| Maintained application and full acceptance | unavailable | True | ENVO:01000219 | Private proposal only. Actual graph event/history, forced canary, regeneration, product checks and full QC remain outstanding. The earlier batch acceptance does not accept this proposal. |

## Scientific And Domain Assessments

### Anthropogenic biome and sampled soil component

identity: supported. Targets: ENVO:01000219.

Human-determined community structure defines the biome. The managed agricultural plot supplies a bounded setting and soil compartment; neither plot nor soil replaces the broader biome identity. Both native parents remain strictly broader.

### Source units, lexical strength and lifecycle

provenance: supported. Targets: ENVO:01000219.

Preserve 239 TAXON units, the separate 240 source direct assertions and 25 exported ranked associations with tied score 4. Ranks are source ordering, not calibrated ecological importance. ENVO exact synonyms and PREGO related lexical variants retain their strengths. Mapping remains SEEDED.

### Introduced-tillage contrast and measured potential

graph: supported. Targets: ENVO:01000219.

One causal response edge is separated from two context edges. Nitrite consumption under the stated assay is the measured response; field nitrogen flux and the biological mediator are not identified. Random distribution is reported, but separate half-plot allocation and a complete paired/repeated-measures model are not described.

### Reuse of one experiment across broader habitat contexts

scope: supported. Targets: ENVO:01000219.

This is the same experiment already represented in arable land and proposed for cropland biome. It adds one explicit component example for this owner, with zero additional independent experiments and no claim about all anthropogenic biomes.

### Missing source label and unverified association roles

provenance: concern. Targets: ENVO:01000219.

Rank 11 lacks a label in the record and source export. The sample roles behind the source associations were not established. No listed taxon is used as a graph mediator or asserted to be characteristic microbial residence.

### Private proposal awaits maintained application

completeness: concern. Targets: ENVO:01000219.

The graph remains absent from the maintained record. Focused checks do not establish full acceptance, an applied correction or exhaustive mechanism coverage.

## Findings

### F1: Supported managed-soil example is not maintained

minor / open / confirmed; issue key: envo-01000219-attard2010-managed-soil-graph-missing.

The current record lacks a graph. The privately validated bounded proposal awaits application and full acceptance.

### F2: Rank 11 source association lacks a scientific label

minor / open / confirmed; issue key: envo-01000219-prego-36987-missing-label-provenance.

NCBITaxon:36987 is unlabeled in the exported association and generated record. Current annotation guards cannot fill the absent value. Original sample role remains unverified; source attribution and score must be preserved.

## Recommended Actions And Acceptance Checks

### R1

After the frozen batch, refresh inputs and apply the bounded reviewed graph through the maintained overlay.

- Refresh owner hashes and all finding heads; preserve the canonical review and its verified Git base before application.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history; preserve all source counts, associations, identity and lifecycle.
- Validate the overlay, force and read the whole canary, regenerate without pruning, inspect complete record/site differences and run required strict, causal, evidence, ontology, corpus, product and full QC checks.
- Commit accepted work and save an applied follow-up before resolving F1; retain F2 and the shared-experiment limitation.

### R2

Resolve the missing source label only through a supported native provenance path.

- Verify the current taxonomy label against primary authority and examine the original sample association separately.
- Use an upstream source correction or explicitly validated native missing-value operation; do not bypass existing exact-source guards or insert a sentinel.
- Regenerate and inspect the complete owner, preserve the observational association and counts, and record an evidence-backed follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml; Complete maintained YAML | supports | EXACT/SEEDED anthrome, five synonyms at their source-defined strengths, two ontology parents, 239 TAXON units and 25 ranked source associations. Rank 11 NCBITaxon:36987 has no scientific label. There are no causal graphs or measured environmental parameters. |
| E2 | .temp/soil-causal-20261210/anthrome-attard2010-private/native-rows.json; All matched table rows, including 25 exported associations | supports | PREGO concept habitatmech:PREGO.14c28b2dd5 resolves to ENVO:01000219. Native ontology supplies terrestrial-biome and anthropised-ecosystem parents and places cropland biome beneath this owner. The 239-taxon candidate pool and 240 direct assertions are distinct quantities; the export contains 25 ranked rows. |
| E3 | https://doi.org/10.1111/j.1462-2920.2009.02070.x; Original Results p.316, site/design and assay pp.322-323, statistical tests p.324 | supports | The Boigneville crop rotation provides a human-managed terrestrial setting. Introducing tillage into former no-till halves reduced potential nitrite oxidation in surface soil relative to continued no-till halves. Four original plots, pooled cores and repeated dates retain their distinct sampling roles. |
| E4 | https://doi.org/10.1111/j.1462-2920.2009.02070.x; Original Figure 1, printed p.317; original assay units on p.322 | supports | Both Figure 1 panels and their symbols, letters and uncertainty bars were visually read. The selected upper-layer contrast is supported at four post-intervention dates. It is a potential assay, with no numerical effect size, deeper-layer generalization or inferred organism mediator adopted. |
| E5 | src/habitatmech/curate/record_annotation_corrections.py; load_record_annotation_corrections and apply_record_annotation_corrections | supports | The native input requires all fields, including expected label, to be nonempty and checks the exact source/current value. It cannot represent a missing-label fill. No synthetic sentinel or generated-record patch is proposed. |
| E6 | .temp/soil-causal-20261210/anthrome-attard2010-projection-proof.json; Whole private overlay and projection with complete generated diff | supports | Three focused validators passed. Only causal_graphs changes, while 3217 other complete concepts match. All original metadata and the missing taxon label remain. No actual event, session history or maintained mutation occurred. |

## Limits And Additional Notes

- Same-agent partial assessment; no independent peer review, exhaustive literature coverage or whole-biome experiment.
- Whole current record, candidate, projection, complete diff and native capture/selected rows were read. The 25 exported associations were inspected; the 239-taxon candidate pool was not reconstructed or individually taxonomically audited.
- Primary reading this pass covers selected Results, full site/design/sampling and potential assay, statistical-test paragraph, and original printed pages 317 and 322. Supplementary files, raw data and all molecular analyses were not re-audited.
- The source reports date-specific Fisher comparisons. No missing paired/repeated-measures specification, independent core replication or exact intervention effect size is invented.
- Laboratory potential nitrite consumption is not in-situ flux; microbial abundances and community structure do not prove mediation.
- The graph reuses the Boigneville experiment, adding zero independent replication beyond arable land and cropland.
- The validated licensed Attard original is reused locally and remains unregistered. No new acquisition, upload or shared availability is claimed.
- Hidden and ignored files were searched for identifier, minted source key and slug. Nineteen archive hits were incidental; no exact target review or maintained overlay was found in that bounded scope.
- Rank 11 label and original sample roles remain unresolved. Native correction guards were inspected and left unchanged.
- No canonical save, actual event/history, maintained mutation, commit or applied acceptance has occurred. This separate proposal does not enlarge frozen 53 or the existing later 21 queue.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T125257Z-anthrome-managed-soil-potential-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Anthropogenic terrestrial biome: managed-soil assay proposal'
started_at: '2026-12-13T12:49:01.087264Z'
finished_at: '2026-12-13T12:52:57.847476Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the full current record, all
    exported target rows, original selected primary text and two original pages, and
    complete private candidate/projection/diff. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 8793f10dd3a3e1d53f2039c989e20e4657995d59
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
  - path: data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml
    sha256: 21509e18727be048198aa37d2a9a3ae473c5beaa0e4bc07bf7aa225296eec738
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
- target_id: ENVO:01000219
  path: data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml
  label: anthropogenic terrestrial biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anthropogenic_terrestrial_biome.yaml
    role: Proposed authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Attributed source associations and missing rank-11 label
summary: A privately checked four-node, three-edge graph supplies one agricultural
  soil example within an anthropogenic terrestrial biome. The graph is unapplied and
  the rank-11 source taxon label remains missing. This reuses an existing experiment
  without adding independent replication.
scope:
  description: Whole anthropogenic-terrestrial-biome record, native provenance and
    a selected managed surface-soil comparison.
  selection: ENVO:01000219 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000219
  exclusions:
  - target: All anthromes, entire soil profiles and taxon-mediated mechanisms
    reason: One crop-rotation experiment does not establish these broader causal claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000219
  summary: Actual exit zero; log SHA256 ea2fa5b4dd245ade1f58d2cd23312f6642a2fe6cd554a29355c86ab818f1ec23.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/anthrome-attard2010-private/anthropogenic_terrestrial_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000219
  summary: Actual exit zero; log SHA256 c9b8223f58cba14ab4877a89b8e0ff2d07a2d8ca122e116272e29a3c2f63f46f.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/anthrome-attard2010-private/projection-anthropogenic-terrestrial-biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000219
  summary: Actual exit zero; log SHA256 2b54a8db7e0f4d014b61c6bbc0f01602c04476a21a60c5a931e5da34f14ec568.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000219
  summary: Private proposal only. Actual graph event/history, forced canary, regeneration,
    product checks and full QC remain outstanding. The earlier batch acceptance does
    not accept this proposal.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/anthropogenic_terrestrial_biome.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED anthrome, five synonyms at their source-defined strengths,
    two ontology parents, 239 TAXON units and 25 ranked source associations. Rank
    11 NCBITaxon:36987 has no scientific label. There are no causal graphs or measured
    environmental parameters.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: 21509e18727be048198aa37d2a9a3ae473c5beaa0e4bc07bf7aa225296eec738
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/anthrome-attard2010-private/native-rows.json
  locator: All matched table rows, including 25 exported associations
  summary: PREGO concept habitatmech:PREGO.14c28b2dd5 resolves to ENVO:01000219. Native
    ontology supplies terrestrial-biome and anthropised-ecosystem parents and places
    cropland biome beneath this owner. The 239-taxon candidate pool and 240 direct
    assertions are distinct quantities; the export contains 25 ranked rows.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: badb8badfd42e7143b5255dae051535243f70a8a7e1e482ec091dced9df66aaa
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.02070.x
  locator: Original Results p.316, site/design and assay pp.322-323, statistical tests
    p.324
  summary: The Boigneville crop rotation provides a human-managed terrestrial setting.
    Introducing tillage into former no-till halves reduced potential nitrite oxidation
    in surface soil relative to continued no-till halves. Four original plots, pooled
    cores and repeated dates retain their distinct sampling roles.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: f1daed7316722032f46b1d37ef44004d5d2f9e830e1192a2d838d923fb727326
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.02070.x
  locator: Original Figure 1, printed p.317; original assay units on p.322
  summary: Both Figure 1 panels and their symbols, letters and uncertainty bars were
    visually read. The selected upper-layer contrast is supported at four post-intervention
    dates. It is a potential assay, with no numerical effect size, deeper-layer generalization
    or inferred organism mediator adopted.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: 4545f4e208c550d976ebdf48f55458083fccde2cde7a521d09f2064d0e4459b3
- evidence_id: E5
  kind: record_content
  reference: src/habitatmech/curate/record_annotation_corrections.py
  locator: load_record_annotation_corrections and apply_record_annotation_corrections
  summary: The native input requires all fields, including expected label, to be nonempty
    and checks the exact source/current value. It cannot represent a missing-label
    fill. No synthetic sentinel or generated-record patch is proposed.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/anthrome-attard2010-projection-proof.json
  locator: Whole private overlay and projection with complete generated diff
  summary: Three focused validators passed. Only causal_graphs changes, while 3217
    other complete concepts match. All original metadata and the missing taxon label
    remain. No actual event, session history or maintained mutation occurred.
  accessed_at: '2026-12-13T12:52:57.847476Z'
  support: supports
  snapshot_sha256: d63fdd0c050eaa964b52d8d2c5590a840dedbe2d19f7a825798a4938c80dba9f
assessments:
- assessment_id: A1
  area: identity
  topic: Anthropogenic biome and sampled soil component
  outcome: supported
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Human-determined community structure defines the biome. The managed agricultural
    plot supplies a bounded setting and soil compartment; neither plot nor soil replaces
    the broader biome identity. Both native parents remain strictly broader.
- assessment_id: A2
  area: provenance
  topic: Source units, lexical strength and lifecycle
  outcome: supported
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve 239 TAXON units, the separate 240 source direct assertions and
    25 exported ranked associations with tied score 4. Ranks are source ordering,
    not calibrated ecological importance. ENVO exact synonyms and PREGO related lexical
    variants retain their strengths. Mapping remains SEEDED.
- assessment_id: A3
  area: graph
  topic: Introduced-tillage contrast and measured potential
  outcome: supported
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E3
  - E4
  - E6
  summary: One causal response edge is separated from two context edges. Nitrite consumption
    under the stated assay is the measured response; field nitrogen flux and the biological
    mediator are not identified. Random distribution is reported, but separate half-plot
    allocation and a complete paired/repeated-measures model are not described.
- assessment_id: A4
  area: scope
  topic: Reuse of one experiment across broader habitat contexts
  outcome: supported
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  summary: This is the same experiment already represented in arable land and proposed
    for cropland biome. It adds one explicit component example for this owner, with
    zero additional independent experiments and no claim about all anthropogenic biomes.
- assessment_id: A5
  area: provenance
  topic: Missing source label and unverified association roles
  outcome: concern
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Rank 11 lacks a label in the record and source export. The sample roles
    behind the source associations were not established. No listed taxon is used as
    a graph mediator or asserted to be characteristic microbial residence.
- assessment_id: A6
  area: completeness
  topic: Private proposal awaits maintained application
  outcome: concern
  target_ids:
  - ENVO:01000219
  evidence_ids:
  - E6
  summary: The graph remains absent from the maintained record. Focused checks do
    not establish full acceptance, an applied correction or exhaustive mechanism coverage.
findings:
- finding_id: F1
  issue_key: envo-01000219-attard2010-managed-soil-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported managed-soil example is not maintained
  description: The current record lacks a graph. The privately validated bounded proposal
    awaits application and full acceptance.
  target_ids:
  - ENVO:01000219
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anthropogenic_terrestrial_biome.yaml
    role: Proposed authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing component example, not a universal mechanism
    across anthromes.
- finding_id: F2
  issue_key: envo-01000219-prego-36987-missing-label-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Rank 11 source association lacks a scientific label
  description: NCBITaxon:36987 is unlabeled in the exported association and generated
    record. Current annotation guards cannot fill the absent value. Original sample
    role remains unverified; source attribution and score must be preserved.
  target_ids:
  - ENVO:01000219
  field_paths:
  - characteristic_taxa[10].taxon_label
  evidence_ids:
  - E1
  - E2
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Attributed source associations and missing rank-11 label
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Native correction guard currently requires a nonempty expected label
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Missing label is observed directly; ecological interpretation
    remains unassessed rather than judged false.
actions:
- action_id: R1
  description: After the frozen batch, refresh inputs and apply the bounded reviewed
    graph through the maintained overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000219
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anthropogenic_terrestrial_biome.yaml
    role: Proposed authoritative causal overlay
  generator: Native causal loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh owner hashes and all finding heads; preserve the canonical review and
    its verified Git base before application.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history; preserve
    all source counts, associations, identity and lifecycle.
  - Validate the overlay, force and read the whole canary, regenerate without pruning,
    inspect complete record/site differences and run required strict, causal, evidence,
    ontology, corpus, product and full QC checks.
  - Commit accepted work and save an applied follow-up before resolving F1; retain
    F2 and the shared-experiment limitation.
- action_id: R2
  description: Resolve the missing source label only through a supported native provenance
    path.
  finding_ids:
  - F2
  target_ids:
  - ENVO:01000219
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Attributed source associations and missing rank-11 label
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Native correction guard currently requires a nonempty expected label
  acceptance_checks:
  - Verify the current taxonomy label against primary authority and examine the original
    sample association separately.
  - Use an upstream source correction or explicitly validated native missing-value
    operation; do not bypass existing exact-source guards or insert a sentinel.
  - Regenerate and inspect the complete owner, preserve the observational association
    and counts, and record an evidence-backed follow-up.
limitations:
- Same-agent partial assessment; no independent peer review, exhaustive literature
  coverage or whole-biome experiment.
- Whole current record, candidate, projection, complete diff and native capture/selected
  rows were read. The 25 exported associations were inspected; the 239-taxon candidate
  pool was not reconstructed or individually taxonomically audited.
- Primary reading this pass covers selected Results, full site/design/sampling and
  potential assay, statistical-test paragraph, and original printed pages 317 and
  322. Supplementary files, raw data and all molecular analyses were not re-audited.
- The source reports date-specific Fisher comparisons. No missing paired/repeated-measures
  specification, independent core replication or exact intervention effect size is
  invented.
- Laboratory potential nitrite consumption is not in-situ flux; microbial abundances
  and community structure do not prove mediation.
- The graph reuses the Boigneville experiment, adding zero independent replication
  beyond arable land and cropland.
- The validated licensed Attard original is reused locally and remains unregistered.
  No new acquisition, upload or shared availability is claimed.
- Hidden and ignored files were searched for identifier, minted source key and slug.
  Nineteen archive hits were incidental; no exact target review or maintained overlay
  was found in that bounded scope.
- Rank 11 label and original sample roles remain unresolved. Native correction guards
  were inspected and left unchanged.
- No canonical save, actual event/history, maintained mutation, commit or applied
  acceptance has occurred. This separate proposal does not enlarge frozen 53 or the
  existing later 21 queue.
links:
- https://doi.org/10.1111/j.1462-2920.2009.02070.x
- .temp/soil-causal-20261210/anthrome-attard2010-projection-proof.json
- .temp/soil-causal-20261210/anthrome-attard2010-proposal-reading.json
- reviews/structured/20261213T042149Z-cropland-tillage-potential-proposal/review.yaml
```
