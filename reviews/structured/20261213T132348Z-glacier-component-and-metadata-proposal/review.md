# Glacier: scoped culture response and metadata corrections

- Review: 20261213T132348Z-glacier-component-and-metadata-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T13:20:41.208747Z
- Finished UTC: 2026-12-13T13:23:48.213866Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private four-node graph places a glacier-derived culture experiment within its sampled surface context. Two guarded metadata corrections are also proposed. The graph and corrections remain unapplied; two rock-glacier aliases remain unresolved.

## Scope And Provenance

Glacier identity, contributing source records, hierarchy, synonyms and one sampled-component mechanism example.

Selection: ENVO:00000133 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000133 | data/habitats/terrestrial/glacier.yaml | generated | glacier |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:00000133 | Actual exit zero; retained log SHA256 74d95aef6f58a5b2a9d07c943f16fa1dbd0915b1c3fb8a281ef7e8e718dd4f6c. |
| Focused native validation: overlay | passed | True | ENVO:00000133 | Actual exit zero; retained log SHA256 9cdb43bc2ad5436d3516a3640fbd94536652e22f4f4952d6bc95a65edb006fb0. |
| Focused native validation: projection-strict | passed | True | ENVO:00000133 | Actual exit zero; retained log SHA256 4fca9405d2cb7885c1e55c3b3e11253314b419cfbdcbdf79cb52752b122ef5c5. |
| Maintained application and acceptance | unavailable | True | ENVO:00000133 | Private proposal only. Actual graph event and histories, forced canary, generated products, ontology checks and full QC remain outstanding. |

## Scientific And Domain Assessments

### Ice mass, surface deposit and laboratory culture

identity: supported. Targets: ENVO:00000133.

Keep glacier distinct from cryoconite deposit, glacial soil and the derived cultures. The graph explicitly links these contexts without merging record identities or identifying the publication samples with historic GOLD specimens.

### One response edge and two context edges

graph: supported. Targets: ENVO:00000133.

Mineral treatment is the manipulated factor; morphologically scored granule formation is the response. Context edges locate sampling and culture derivation. No independent EPS, gene, albedo, melting or nitrogen mechanism is established.

### Strictly broader parent relation

consistency: concern. Targets: ENVO:00000133.

The GOLD terrestrial-biome parent describes context rather than an ice-mass superclass. The guarded exclusion preserves the native mass-of-materials parent, source attestation and reviewed decisions.

### Imported synonym strengths

identity: concern. Targets: ENVO:00000133.

Glacial feature should be related rather than exact. RockGlacier and rock glacier each occur as exact ENVO and related PREGO aliases; the native guard rejects correction because it detects conflicting annotations. The proposed row changes only the unique glacial-feature alias.

### Counts and native review lifecycle

provenance: supported. Targets: ENVO:00000133.

Preserve all eight ranked TAXON associations, source scores and both ITEM reviews. Three GOLD vocabulary IDs are not three samples, and13 PREGO assertions are not13taxa. REVIEWED is an inherited input state, not completion of this scientific audit.

### Source-taxon roles and taxonomy

provenance: unknown. Targets: ENVO:00000133.

The eight source taxa retain their attributed names and scores. Their current taxonomy and original sampling/ecological roles were not revalidated; none is assigned as the experiment mediator.

### Repeated experiment and bounded original inspection

scope: supported. Targets: ENVO:00000133.

This repeats the same Wejnerowski2023 experiment across habitat contexts and adds zero independent studies. Raw data, supplements and broad environmental applicability remain unassessed. Definition sources were read on the web; artifact retrieval did not return originals.

### Application remains outstanding

completeness: concern. Targets: ENVO:00000133.

Private validation is not maintained graph coverage. Three proposed changes need native application and acceptance. The two conflicting rock-glacier aliases remain a separate unresolved finding.

## Findings

### F1: Supported component example is not maintained

minor / open / confirmed; issue key: glacier-scoped-cryoconite-graph-missing.

The four-node, three-edge candidate remains a private proposal.

### F2: GOLD context contributes a non-superclass parent

major / open / confirmed; issue key: glacier-gold-context-biome-parent.

The maintained ice-mass record includes terrestrial biome as a parent; the exact guarded exclusion remains unapplied.

### F3: Glacial feature is overstrong as an exact synonym

minor / open / confirmed; issue key: glacier-glacial-feature-exact-alias.

The unique imported alias covers features beyond glacier ice masses. A related-synonym correction is privately verified.

### F4: Two rock-glacier exact aliases remain unresolved

minor / open / confirmed; issue key: glacier-rock-glacier-source-collisions.

Both aliases coexist with related PREGO rows. The existing correction guard rejects these proposed conversions without changing the concept. No guard bypass or fix is included.

## Recommended Actions And Acceptance Checks

### R1

After frozen53 acceptance, apply the reviewed graph and two guarded metadata rows.

- Refresh all owner hashes and finding heads; save the scientific review against its verified Git base before application.
- Append one actual ADD_CAUSAL_GRAPH event and three native histories using exact slug glacier: overlay CREATE, parent-exclusion EDIT and annotation-correction EDIT.
- Preserve source counts, taxa, definition, identity, native REVIEWED lifecycle, independent parent and unrelated aliases; retain all laboratory and shared-experiment limits.
- Validate overlays, force and read the whole canary, regenerate without pruning, inspect complete record/site differences, and run required evidence, ontology, product and full QC checks.
- Commit accepted work and save an applied follow-up before resolving F1-F3. Keep F4 open; this plan does not alter the source-collision guard.

### R2

Separately investigate source-specific correction semantics for both rock-glacier aliases.

- Reassess exact source rows and primary definitions, preserve the independent PREGO aliases, and demonstrate that a supported native correction cannot affect unrelated synonyms before changing any guard or data.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier.yaml; Complete maintained YAML | supports | EXACT/REVIEWED ice-mass identity, two parents, eight synonyms, GOLD vocabulary provenance and eight PREGO TAXON units. No causal graph or measured environmental parameters. |
| E2 | .temp/soil-causal-20261210/glacier-wejnerowski2023-native-context.json; All 36 selected rows across 14 native tables and exact archive target lists | supports | Two source concepts have ITEM review decisions. The ice-mass ontology parent is independent of the GOLD terrestrial-biome context parent. Three GOLD node IDs share the path, with zero frozen organism assertions. Eight PREGO taxa and 13 direct assertions are different quantities. Two triads mentioning glacier belong to other paths. |
| E3 | https://doi.org/10.1111/jpy.13372; Original Methods134-215, Results/Discussion/Conclusions217-329; original Figures1/3 | supports | Cryoconite from four Arctic glaciers supplied cultures. The mineral treatment increases modeled granule-formation probability relative to water alone under the reported culture conditions. This is a component-derived laboratory experiment. |
| E4 | .temp/soil-causal-20261210/glacier-wejnerowski2023-private/source-reading.json; Original PDF/text and figure hashes, primary limits and definition sources | supports | The original remains local by user instruction. Figure3 prose reverses panel letters; the granule plot is identified by its title and response axis. No effect size is digitized, and the same experiment appears in cryoconite proposals. |
| E5 | https://nsidc.org/learn/cryosphere-glossary/glacier; Complete short glacier definition | supports | Land-originating ice-mass identity supports distinguishing a glacier from a terrestrial biome. |
| E6 | https://www.usgs.gov/geology-and-ecology-of-national-parks/geology-cape-cod-national-seashore; Geologic History and glacial feature descriptions | supports | The feature descriptions include moraines and erratics. This supports the curatorial conclusion that glacial feature is broader in use than glacier, not an exact synonym. |
| E7 | https://nsidc.org/learn/cryosphere-glossary/rock-glacier; Complete short rock-glacier definition | supports | The described rock/fine-material feature with ice is not coextensive with all glacier ice masses; exact imported aliases need further correction. |
| E8 | .temp/soil-causal-20261210/glacier-wejnerowski2023-projection-proof.json; Whole private candidate, projection, diff, appended rows and source-collision diagnostics | supports | Three native checks passed; only graph/history, one GOLD parent contribution and one synonym type change. All3217 other concepts are identical. Existing guards reject both rock-glacier corrections before mutation. |
| E9 | .temp/soil-causal-20261210/glacier-definition-library/terminal.json; Three exact artifact-family list/get pairs | supports | Lists returned empty objects; gets ended1 with a generic refusal/failure message. No original definition-page file was returned. This does not prove global absence, a license restriction or an approval rejection. |

## Limits And Additional Notes

- Same-agent partial assessment; no independent peer review or exhaustive literature review.
- Whole current record, candidate, projection, generated diff, source capture,36 selected native rows and both proposed table rows were read. Hidden/ignored-inclusive archive search found no exact target review; incidental glacier-related targets were kept separate.
- The accepted manuscript Methods and Results/Discussion/Conclusions and original Figures1/3 were inspected. Raw data and supplements were not audited. No effect-size digitization, equivalence claim or independently tested EPS mediator is introduced.
- Stock-medium carryover and limits of microscopic purity checks remain explicit. Strain names do not supply verified active taxon or sequence identifiers.
- Eight source-taxon ecological roles and current taxonomic identities remain unassessed. Imported REVIEWED status does not make this review complete.
- The manuscript remains local by explicit user instruction. Exact definition-page library gets failed generically; no source-file upload or shared status is claimed.
- The original outer execution result was lost at compaction; completed proof and successful validator logs were recovered without rerunning or inventing a process exit.
- No canonical save, actual graph event, native session history, maintained mutation or applied acceptance has occurred. Rock-glacier aliases remain open after the proposed changes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T132348Z-glacier-component-and-metadata-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Glacier: scoped culture response and metadata corrections'
started_at: '2026-12-13T13:20:41.208747Z'
finished_at: '2026-12-13T13:23:48.213866Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete maintained record,
    selected native rows, primary evidence and whole private candidate/projection/diff.
    No independent peer review.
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
  - path: data/habitats/terrestrial/glacier.yaml
    sha256: 0aeee149906d70dbcae3b6c849e0b8e59dbfec08e8f5daeb1d831e145c8348ee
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
- target_id: ENVO:00000133
  path: data/habitats/terrestrial/glacier.yaml
  label: glacier
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Existing source-collision guard
summary: A private four-node graph places a glacier-derived culture experiment within
  its sampled surface context. Two guarded metadata corrections are also proposed.
  The graph and corrections remain unapplied; two rock-glacier aliases remain unresolved.
scope:
  description: Glacier identity, contributing source records, hierarchy, synonyms
    and one sampled-component mechanism example.
  selection: ENVO:00000133 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000133
  exclusions:
  - target: All glacier mechanisms, source-taxon ecological roles and current taxonomy
    reason: The selected experiment and frozen source rows do not establish these
      broader claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/glacier.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000133
  summary: Actual exit zero; retained log SHA256 74d95aef6f58a5b2a9d07c943f16fa1dbd0915b1c3fb8a281ef7e8e718dd4f6c.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/glacier-wejnerowski2023-private/glacier.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000133
  summary: Actual exit zero; retained log SHA256 9cdb43bc2ad5436d3516a3640fbd94536652e22f4f4952d6bc95a65edb006fb0.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/glacier-wejnerowski2023-private/projection-glacier.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000133
  summary: Actual exit zero; retained log SHA256 4fca9405d2cb7885c1e55c3b3e11253314b419cfbdcbdf79cb52752b122ef5c5.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000133
  summary: Private proposal only. Actual graph event and histories, forced canary,
    generated products, ontology checks and full QC remain outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier.yaml
  locator: Complete maintained YAML
  summary: EXACT/REVIEWED ice-mass identity, two parents, eight synonyms, GOLD vocabulary
    provenance and eight PREGO TAXON units. No causal graph or measured environmental
    parameters.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
  snapshot_sha256: 0aeee149906d70dbcae3b6c849e0b8e59dbfec08e8f5daeb1d831e145c8348ee
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/glacier-wejnerowski2023-native-context.json
  locator: All 36 selected rows across 14 native tables and exact archive target lists
  summary: Two source concepts have ITEM review decisions. The ice-mass ontology parent
    is independent of the GOLD terrestrial-biome context parent. Three GOLD node IDs
    share the path, with zero frozen organism assertions. Eight PREGO taxa and 13
    direct assertions are different quantities. Two triads mentioning glacier belong
    to other paths.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
  snapshot_sha256: 2086c902e8ece02c4ad98850a9cf892a0225350b8396a36d656ed7d008818d07
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/jpy.13372
  locator: Original Methods134-215, Results/Discussion/Conclusions217-329; original
    Figures1/3
  summary: Cryoconite from four Arctic glaciers supplied cultures. The mineral treatment
    increases modeled granule-formation probability relative to water alone under
    the reported culture conditions. This is a component-derived laboratory experiment.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/glacier-wejnerowski2023-private/source-reading.json
  locator: Original PDF/text and figure hashes, primary limits and definition sources
  summary: The original remains local by user instruction. Figure3 prose reverses
    panel letters; the granule plot is identified by its title and response axis.
    No effect size is digitized, and the same experiment appears in cryoconite proposals.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
  snapshot_sha256: 298260cf32c3a140a4578b6ad3a63456a4c9c32611066b9ad4c1d9d639055709
- evidence_id: E5
  kind: primary_source
  reference: https://nsidc.org/learn/cryosphere-glossary/glacier
  locator: Complete short glacier definition
  summary: Land-originating ice-mass identity supports distinguishing a glacier from
    a terrestrial biome.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.usgs.gov/geology-and-ecology-of-national-parks/geology-cape-cod-national-seashore
  locator: Geologic History and glacial feature descriptions
  summary: The feature descriptions include moraines and erratics. This supports the
    curatorial conclusion that glacial feature is broader in use than glacier, not
    an exact synonym.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://nsidc.org/learn/cryosphere-glossary/rock-glacier
  locator: Complete short rock-glacier definition
  summary: The described rock/fine-material feature with ice is not coextensive with
    all glacier ice masses; exact imported aliases need further correction.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/glacier-wejnerowski2023-projection-proof.json
  locator: Whole private candidate, projection, diff, appended rows and source-collision
    diagnostics
  summary: Three native checks passed; only graph/history, one GOLD parent contribution
    and one synonym type change. All3217 other concepts are identical. Existing guards
    reject both rock-glacier corrections before mutation.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
  snapshot_sha256: 6b35f821c15116aa98f2271748ac1d43bfe209b76abeb57a2ce40a807c8e2512
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/glacier-definition-library/terminal.json
  locator: Three exact artifact-family list/get pairs
  summary: Lists returned empty objects; gets ended1 with a generic refusal/failure
    message. No original definition-page file was returned. This does not prove global
    absence, a license restriction or an approval rejection.
  accessed_at: '2026-12-13T13:23:48.213866Z'
  support: supports
  snapshot_sha256: 964200abd4a814c63d3a2461251f7d0c6d4306fef2aeda4a0f06615a930f8834
assessments:
- assessment_id: A1
  area: identity
  topic: Ice mass, surface deposit and laboratory culture
  outcome: supported
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Keep glacier distinct from cryoconite deposit, glacial soil and the derived
    cultures. The graph explicitly links these contexts without merging record identities
    or identifying the publication samples with historic GOLD specimens.
- assessment_id: A2
  area: graph
  topic: One response edge and two context edges
  outcome: supported
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E3
  - E4
  - E8
  summary: Mineral treatment is the manipulated factor; morphologically scored granule
    formation is the response. Context edges locate sampling and culture derivation.
    No independent EPS, gene, albedo, melting or nitrogen mechanism is established.
- assessment_id: A3
  area: consistency
  topic: Strictly broader parent relation
  outcome: concern
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  - E5
  - E8
  summary: The GOLD terrestrial-biome parent describes context rather than an ice-mass
    superclass. The guarded exclusion preserves the native mass-of-materials parent,
    source attestation and reviewed decisions.
- assessment_id: A4
  area: identity
  topic: Imported synonym strengths
  outcome: concern
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E6
  - E7
  - E8
  summary: Glacial feature should be related rather than exact. RockGlacier and rock
    glacier each occur as exact ENVO and related PREGO aliases; the native guard rejects
    correction because it detects conflicting annotations. The proposed row changes
    only the unique glacial-feature alias.
- assessment_id: A5
  area: provenance
  topic: Counts and native review lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  - E8
  summary: Preserve all eight ranked TAXON associations, source scores and both ITEM
    reviews. Three GOLD vocabulary IDs are not three samples, and13 PREGO assertions
    are not13taxa. REVIEWED is an inherited input state, not completion of this scientific
    audit.
- assessment_id: A6
  area: provenance
  topic: Source-taxon roles and taxonomy
  outcome: unknown
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  summary: The eight source taxa retain their attributed names and scores. Their current
    taxonomy and original sampling/ecological roles were not revalidated; none is
    assigned as the experiment mediator.
- assessment_id: A7
  area: scope
  topic: Repeated experiment and bounded original inspection
  outcome: supported
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E3
  - E4
  - E9
  summary: This repeats the same Wejnerowski2023 experiment across habitat contexts
    and adds zero independent studies. Raw data, supplements and broad environmental
    applicability remain unassessed. Definition sources were read on the web; artifact
    retrieval did not return originals.
- assessment_id: A8
  area: completeness
  topic: Application remains outstanding
  outcome: concern
  target_ids:
  - ENVO:00000133
  evidence_ids:
  - E1
  - E8
  summary: Private validation is not maintained graph coverage. Three proposed changes
    need native application and acceptance. The two conflicting rock-glacier aliases
    remain a separate unresolved finding.
findings:
- finding_id: F1
  issue_key: glacier-scoped-cryoconite-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported component example is not maintained
  description: The four-node, three-edge candidate remains a private proposal.
  target_ids:
  - ENVO:00000133
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Separate assessed defects retain their scope and severity;
    private proposals do not resolve maintained findings.
- finding_id: F2
  issue_key: glacier-gold-context-biome-parent
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: GOLD context contributes a non-superclass parent
  description: The maintained ice-mass record includes terrestrial biome as a parent;
    the exact guarded exclusion remains unapplied.
  target_ids:
  - ENVO:00000133
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E5
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Separate assessed defects retain their scope and severity;
    private proposals do not resolve maintained findings.
- finding_id: F3
  issue_key: glacier-glacial-feature-exact-alias
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Glacial feature is overstrong as an exact synonym
  description: The unique imported alias covers features beyond glacier ice masses.
    A related-synonym correction is privately verified.
  target_ids:
  - ENVO:00000133
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Separate assessed defects retain their scope and severity;
    private proposals do not resolve maintained findings.
- finding_id: F4
  issue_key: glacier-rock-glacier-source-collisions
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Two rock-glacier exact aliases remain unresolved
  description: Both aliases coexist with related PREGO rows. The existing correction
    guard rejects these proposed conversions without changing the concept. No guard
    bypass or fix is included.
  target_ids:
  - ENVO:00000133
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Existing source-collision guard
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Separate assessed defects retain their scope and severity;
    private proposals do not resolve maintained findings.
actions:
- action_id: R1
  description: After frozen53 acceptance, apply the reviewed graph and two guarded
    metadata rows.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym correction
  generator: Native overlay/table loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh all owner hashes and finding heads; save the scientific review against
    its verified Git base before application.
  - 'Append one actual ADD_CAUSAL_GRAPH event and three native histories using exact
    slug glacier: overlay CREATE, parent-exclusion EDIT and annotation-correction
    EDIT.'
  - Preserve source counts, taxa, definition, identity, native REVIEWED lifecycle,
    independent parent and unrelated aliases; retain all laboratory and shared-experiment
    limits.
  - Validate overlays, force and read the whole canary, regenerate without pruning,
    inspect complete record/site differences, and run required evidence, ontology,
    product and full QC checks.
  - Commit accepted work and save an applied follow-up before resolving F1-F3. Keep
    F4 open; this plan does not alter the source-collision guard.
- action_id: R2
  description: Separately investigate source-specific correction semantics for both
    rock-glacier aliases.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Existing source-collision guard
  acceptance_checks:
  - Reassess exact source rows and primary definitions, preserve the independent PREGO
    aliases, and demonstrate that a supported native correction cannot affect unrelated
    synonyms before changing any guard or data.
limitations:
- Same-agent partial assessment; no independent peer review or exhaustive literature
  review.
- Whole current record, candidate, projection, generated diff, source capture,36 selected
  native rows and both proposed table rows were read. Hidden/ignored-inclusive archive
  search found no exact target review; incidental glacier-related targets were kept
  separate.
- The accepted manuscript Methods and Results/Discussion/Conclusions and original
  Figures1/3 were inspected. Raw data and supplements were not audited. No effect-size
  digitization, equivalence claim or independently tested EPS mediator is introduced.
- Stock-medium carryover and limits of microscopic purity checks remain explicit.
  Strain names do not supply verified active taxon or sequence identifiers.
- Eight source-taxon ecological roles and current taxonomic identities remain unassessed.
  Imported REVIEWED status does not make this review complete.
- The manuscript remains local by explicit user instruction. Exact definition-page
  library gets failed generically; no source-file upload or shared status is claimed.
- The original outer execution result was lost at compaction; completed proof and
  successful validator logs were recovered without rerunning or inventing a process
  exit.
- No canonical save, actual graph event, native session history, maintained mutation
  or applied acceptance has occurred. Rock-glacier aliases remain open after the proposed
  changes.
links:
- https://doi.org/10.1111/jpy.13372
- .temp/soil-causal-20261210/glacier-wejnerowski2023-projection-proof.json
- .temp/soil-causal-20261210/glacier-wejnerowski2023-proposal-reading.json
```
