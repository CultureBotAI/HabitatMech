# Forest biome: inhibitor-sensitive chloromethane loss in Ah soil

- Review: 20261213T030731Z-forest-biome-chloromethane-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T03:03:57.601947Z
- Finished UTC: 2026-12-13T03:07:31.568931Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native identity, definition, two broader parents and PREGO metadata reproduce the committed inputs. A four-node proposal places the studied Steigerwald Ah soil compartment within a local temperate beech-forest setting. Nominal 20 mM KCN lowers measured headspace chloromethane loss in the July 2016 incubation. The result is a local controlled contrast with unresolved poison chemistry and replicate wording, not a biome-wide sink estimate or a taxon-specific pathway. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole forest biome record, exact native PREGO and ontology context, original compartment experiment, separate overlay and complete native projection.

Selection: A graphless forest-biome owner, broader than the separately assessed temperate broadleaf forest biome.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000174 | data/habitats/terrestrial/forest_biome.yaml | generated | forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000174 | Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-overlay-validation.log SHA256 ab68d0e39acff9850275cbbab9a05d71b8815c85d882e6f3108c73c4312c012b. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000174 | Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-current-validation.log SHA256 4acca17d1ba8a61f28fd810b117a0ca78f6d623aa3caf57c3c42cdb4649d9b50. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000174 | Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-projection-validation.log SHA256 90e8267cb2c05f9982b42505913d043ddaa64445f94e7c2e2d5f8abb10cc0a85. |
| Maintained full acceptance | unavailable | True | ENVO:01000174 | The live frozen-base QC excludes this private proposal. Maintained application needs its own reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Forest setting and distinct sampled soil compartment

identity: supported. Targets: ENVO:01000174.

The original explicitly describes temperate deciduous Steigerwald forest, dominated by beech with minor oak. Applying it to the broader forest biome is an ecological scope inference, consistent with the committed subclass chain through broadleaf forest biome. The paper does not assign the ENVO IDs. The Ah compartment remains distinct from biome identity. The native definition refers to climactic succession; no climax status is asserted for each sample patch.

### Full poison treatment and measured response

graph: supported. Targets: ENVO:01000174.

Three cited edges connect the biome to the sampled Ah compartment, that compartment to the nominal 20 mM KCN treatment, and treatment to decreased headspace chloromethane loss. Types distinguish a habitat compartment, experimental factor and environmental measurement. Figure 2C directly supports the qualitative controlled contrast.

### Replicate, chemistry and experiment limits

evidence: concern. Targets: ENVO:01000174.

Three locations per compartment were pooled, not independently treated. Methods say duplicate bottles then triplicate treatments and controls; no definitive n is chosen. Chemical effects of KCN are not separated. The assay measures chloromethane disappearance, not mineralization or an in situ atmospheric flux. No taxon, cmuA, methanol or enzyme mediator is borrowed from separate mixed-topsoil SIP results.

### Native definition, hierarchy and source units

consistency: supported. Targets: ENVO:01000174.

Preserve the ENVO definition, terrestrial-biome and forest-ecosystem parents, related source synonyms and SEEDED status. The attestation has 31 TAXON units; 31 direct assertions is a different source count. All 25 ranked genome/isolate associations have score 3 and labels, with candidate pool 31. The child classes are not added as parents, and no listed taxon becomes a causal actor.

### Scoped example and remaining audit

completeness: concern. Targets: ENVO:01000174.

One bounded soil experiment does not establish comprehensive biome mechanisms. External taxonomy and original sample-site support for the association list remain unaudited. Native review persistence, maintained application, actual event and history, full QC and an applied follow-up are still required.

## Findings

### F1: A supported Ah-soil chloromethane response is absent from the forest-biome graph

minor / open / confirmed; issue key: envo-01000174-supported-ah-chloromethane-response-missing.

The maintained owner is graphless. A private four-node, three-edge proposal records the local KCN contrast with its compartment and measurement limits. This enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped Ah-compartment graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve native identity, definition, two parents, related synonyms, status, TAXON units and associations; retain sampling, poison-chemistry and measurement limits.
- Save a scientifically assessed applied follow-up without claiming universal or comprehensive biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED owner with an ENVO definition, two parents, related synonyms, 31 TAXON units and 25 ranked genome/isolate associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/forest-biome-current-native-context.json; PATHS 788; PREGO habitat 262; taxa 7900-7924; ontology 7030/7679/7702/7707/8737; owner subclass 5825-5826 and child chain 5883/5870 | supports | All selected rows reproduce the owner metadata and two-step temperate-broadleaf to forest-biome subclass chain. No owner overlay or curation rows were found. Broad substring search found unrelated mentions; exact-target inspection of 2606 review files, including ignored files, found no review of this owner. |
| E3 | https://doi.org/10.1038/s41396-018-0228-4; Chaignaud et al. 2018: sampling and compartment Methods, compartment Results, original PDF page 6 Figure 2C | supports | Temperate beech-dominated Steigerwald is the sampled forest setting. In the July 2016 Ah assay, the KCN control shows no comparable chloromethane loss to untreated bottles. Distinguish this compartment assay from the activated mixed-topsoil SIP experiment. |
| E4 | .temp/soil-causal-20261210/forest-biome-chaignaud-source-reading.json; Source, assay and applicability assessment with original-file and image hashes | supports | Documents the exact sample compartment, pooled sampling, duplicate/triplicate inconsistency, full KCN treatment and measured endpoint. The original file with an XML suffix is byte-identical PDF content; local catalog publication remains pending. |
| E5 | .temp/soil-causal-20261210/forest-biome-chaignaud-projection-proof.json; Three native focused checks and all-concept comparison | supports | Only causal_graphs changes for this owner; all 3217 other complete native concepts remain equal. The native overlay and strict current/projected validation checks pass. No maintained event or session history exists for this proposal. |

## Limits And Additional Notes

- Same-agent review of one selected primary experiment; no independent scientific review or exhaustive biome mechanism survey.
- The paper supplies a temperate beech-dominated forest example. Broader biome scope follows an ecological and ontology inference; the authors do not assign ENVO IDs. It does not establish climax succession in each sampled patch or a uniform response across all forests.
- Selected original Methods and Results were read and original Figure 2C was inspected visually. Remaining discussion, supplementary material and raw data were not audited for this proposal.
- The three sampling locations were pooled. Duplicate versus triplicate wording remains unresolved. Do not assign an exact replicate n, unreported P value, unresolved rate constant or incubation temperature borrowed from SIP.
- The complete KCN chemical treatment suppresses measured headspace loss. Biological consumption is consistent with this result, but chemical effects are not separately resolved. No Ah-specific mineralization, methanol stimulation, gene, enzyme or taxon mediator or field sink flux is inferred.
- No complete external taxonomy or original source-site audit was performed. All 25 listed labels are present in the committed source, which does not independently establish their current correctness. Identity and parents were checked against the committed ontology slice, not a new release.
- The validated original PDF and local catalog object are identical. The original download path has an XML suffix but contains the same PDF bytes; it is not an XML source. The durable catalog import remains publication-pending. No upload retry or new acquisition was performed.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T030731Z-forest-biome-chloromethane-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forest biome: inhibitor-sensitive chloromethane loss in Ah soil'
started_at: '2026-12-13T03:03:57.601947Z'
finished_at: '2026-12-13T03:07:31.568931Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the whole current owner, exact
    native rows, primary compartment methods and Results, original Figure 2C, complete
    candidate, projection and generated difference. No independent review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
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
  - path: data/habitats/terrestrial/forest_biome.yaml
    sha256: f3e92916dbace2560cc7f988f462a2da7a98080db20477a4912ba121e5deeb2f
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000174
  path: data/habitats/terrestrial/forest_biome.yaml
  label: forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_biome.yaml
    role: Proposed native causal overlay
summary: The native identity, definition, two broader parents and PREGO metadata reproduce
  the committed inputs. A four-node proposal places the studied Steigerwald Ah soil
  compartment within a local temperate beech-forest setting. Nominal 20 mM KCN lowers
  measured headspace chloromethane loss in the July 2016 incubation. The result is
  a local controlled contrast with unresolved poison chemistry and replicate wording,
  not a biome-wide sink estimate or a taxon-specific pathway. Maintained application
  and acceptance remain pending.
scope:
  description: Whole forest biome record, exact native PREGO and ontology context,
    original compartment experiment, separate overlay and complete native projection.
  selection: A graphless forest-biome owner, broader than the separately assessed
    temperate broadleaf forest biome.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000174
  exclusions:
  - target: Other forest owners, complete taxonomy and universal biome mechanisms
    reason: This review covers one owner and a selected compartment experiment. Existing
      source associations do not identify causal actors. No complete taxonomic or
      original source-site audit is claimed.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/forest-biome-chaignaud-candidate/forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000174
  summary: Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-overlay-validation.log
    SHA256 ab68d0e39acff9850275cbbab9a05d71b8815c85d882e6f3108c73c4312c012b.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000174
  summary: Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-current-validation.log
    SHA256 4acca17d1ba8a61f28fd810b117a0ca78f6d623aa3caf57c3c42cdb4649d9b50.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/forest-biome-chaignaud-projection/forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000174
  summary: Actual exit 0; log .temp/soil-causal-20261210/forest-biome-chaignaud-projection-validation.log
    SHA256 90e8267cb2c05f9982b42505913d043ddaa64445f94e7c2e2d5f8abb10cc0a85.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000174
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    needs its own reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED owner with an ENVO definition, two parents, related synonyms,
    31 TAXON units and 25 ranked genome/isolate associations; no causal graph.
  accessed_at: '2026-12-13T03:07:31.568931Z'
  support: supports
  snapshot_sha256: f3e92916dbace2560cc7f988f462a2da7a98080db20477a4912ba121e5deeb2f
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/forest-biome-current-native-context.json
  locator: PATHS 788; PREGO habitat 262; taxa 7900-7924; ontology 7030/7679/7702/7707/8737;
    owner subclass 5825-5826 and child chain 5883/5870
  summary: All selected rows reproduce the owner metadata and two-step temperate-broadleaf
    to forest-biome subclass chain. No owner overlay or curation rows were found.
    Broad substring search found unrelated mentions; exact-target inspection of 2606
    review files, including ignored files, found no review of this owner.
  accessed_at: '2026-12-13T03:07:31.568931Z'
  support: supports
  snapshot_sha256: ab23ad11f9b47764ffe32dab331a3e1033784cddfd1949b06560cf64f6e37346
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0228-4
  locator: 'Chaignaud et al. 2018: sampling and compartment Methods, compartment Results,
    original PDF page 6 Figure 2C'
  summary: Temperate beech-dominated Steigerwald is the sampled forest setting. In
    the July 2016 Ah assay, the KCN control shows no comparable chloromethane loss
    to untreated bottles. Distinguish this compartment assay from the activated mixed-topsoil
    SIP experiment.
  accessed_at: '2026-12-13T03:07:31.568931Z'
  support: supports
  snapshot_sha256: 66deb74956aac28fc0e3768c4c5aebb53f58b9175f111a2bdb443d4f2803ae95
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/forest-biome-chaignaud-source-reading.json
  locator: Source, assay and applicability assessment with original-file and image
    hashes
  summary: Documents the exact sample compartment, pooled sampling, duplicate/triplicate
    inconsistency, full KCN treatment and measured endpoint. The original file with
    an XML suffix is byte-identical PDF content; local catalog publication remains
    pending.
  accessed_at: '2026-12-13T03:07:31.568931Z'
  support: supports
  snapshot_sha256: 100a91a4db730d204a19faf8ddf000ac1396fbaed964f8e6137a99abc07dcc17
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/forest-biome-chaignaud-projection-proof.json
  locator: Three native focused checks and all-concept comparison
  summary: Only causal_graphs changes for this owner; all 3217 other complete native
    concepts remain equal. The native overlay and strict current/projected validation
    checks pass. No maintained event or session history exists for this proposal.
  accessed_at: '2026-12-13T03:07:31.568931Z'
  support: supports
  snapshot_sha256: dfd2f861b282c842bfb8b36f9296d1c7cda92ff6d16ee6b8594749cc827061f6
assessments:
- assessment_id: A1
  area: identity
  topic: Forest setting and distinct sampled soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The original explicitly describes temperate deciduous Steigerwald forest,
    dominated by beech with minor oak. Applying it to the broader forest biome is
    an ecological scope inference, consistent with the committed subclass chain through
    broadleaf forest biome. The paper does not assign the ENVO IDs. The Ah compartment
    remains distinct from biome identity. The native definition refers to climactic
    succession; no climax status is asserted for each sample patch.
- assessment_id: A2
  area: graph
  topic: Full poison treatment and measured response
  outcome: supported
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three cited edges connect the biome to the sampled Ah compartment, that
    compartment to the nominal 20 mM KCN treatment, and treatment to decreased headspace
    chloromethane loss. Types distinguish a habitat compartment, experimental factor
    and environmental measurement. Figure 2C directly supports the qualitative controlled
    contrast.
- assessment_id: A3
  area: evidence
  topic: Replicate, chemistry and experiment limits
  outcome: concern
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E3
  - E4
  summary: Three locations per compartment were pooled, not independently treated.
    Methods say duplicate bottles then triplicate treatments and controls; no definitive
    n is chosen. Chemical effects of KCN are not separated. The assay measures chloromethane
    disappearance, not mineralization or an in situ atmospheric flux. No taxon, cmuA,
    methanol or enzyme mediator is borrowed from separate mixed-topsoil SIP results.
- assessment_id: A4
  area: consistency
  topic: Native definition, hierarchy and source units
  outcome: supported
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve the ENVO definition, terrestrial-biome and forest-ecosystem parents,
    related source synonyms and SEEDED status. The attestation has 31 TAXON units;
    31 direct assertions is a different source count. All 25 ranked genome/isolate
    associations have score 3 and labels, with candidate pool 31. The child classes
    are not added as parents, and no listed taxon becomes a causal actor.
- assessment_id: A5
  area: completeness
  topic: Scoped example and remaining audit
  outcome: concern
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: One bounded soil experiment does not establish comprehensive biome mechanisms.
    External taxonomy and original sample-site support for the association list remain
    unaudited. Native review persistence, maintained application, actual event and
    history, full QC and an applied follow-up are still required.
findings:
- finding_id: F1
  issue_key: envo-01000174-supported-ah-chloromethane-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported Ah-soil chloromethane response is absent from the forest-biome
    graph
  description: The maintained owner is graphless. A private four-node, three-edge
    proposal records the local KCN contrast with its compartment and measurement limits.
    This enrichment remains open until maintained application and acceptance.
  target_ids:
  - ENVO:01000174
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. The source taxon list and incomplete
    external audit do not justify a taxon-specific pathway or universal biome claim.
actions:
- action_id: R1
  description: Apply the scoped Ah-compartment graph after preceding curation is accepted
    and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000174
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve native identity, definition, two parents, related synonyms, status, TAXON
    units and associations; retain sampling, poison-chemistry and measurement limits.
  - Save a scientifically assessed applied follow-up without claiming universal or
    comprehensive biome coverage.
limitations:
- Same-agent review of one selected primary experiment; no independent scientific
  review or exhaustive biome mechanism survey.
- The paper supplies a temperate beech-dominated forest example. Broader biome scope
  follows an ecological and ontology inference; the authors do not assign ENVO IDs.
  It does not establish climax succession in each sampled patch or a uniform response
  across all forests.
- Selected original Methods and Results were read and original Figure 2C was inspected
  visually. Remaining discussion, supplementary material and raw data were not audited
  for this proposal.
- The three sampling locations were pooled. Duplicate versus triplicate wording remains
  unresolved. Do not assign an exact replicate n, unreported P value, unresolved rate
  constant or incubation temperature borrowed from SIP.
- The complete KCN chemical treatment suppresses measured headspace loss. Biological
  consumption is consistent with this result, but chemical effects are not separately
  resolved. No Ah-specific mineralization, methanol stimulation, gene, enzyme or taxon
  mediator or field sink flux is inferred.
- No complete external taxonomy or original source-site audit was performed. All 25
  listed labels are present in the committed source, which does not independently
  establish their current correctness. Identity and parents were checked against the
  committed ontology slice, not a new release.
- The validated original PDF and local catalog object are identical. The original
  download path has an XML suffix but contains the same PDF bytes; it is not an XML
  source. The durable catalog import remains publication-pending. No upload retry
  or new acquisition was performed.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1038/s41396-018-0228-4
```
