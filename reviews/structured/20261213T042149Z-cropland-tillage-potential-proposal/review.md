# Cropland biome: introduced tillage and potential soil nitrite oxidation

- Review: 20261213T042149Z-cropland-tillage-potential-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T04:18:59.335224Z
- Finished UTC: 2026-12-13T04:21:49.150012Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native cropland identity, definition, two parents and PREGO metadata reproduce the committed inputs. A four-node proposal represents the Boigneville NT-versus-NN intervention and lower potential nitrite oxidation in 0-5 cm soil at four post-intervention dates. Agricultural land use is explicit; regional biome and succession conditions remain contextual. The laboratory assay, four-plot design and limits of the reported statistical methods remain explicit. Maintained application and acceptance are pending.

## Scope And Provenance

Whole cropland biome owner, exact native rows, selected Attard field comparison and separate graph projection.

Selection: Graphless agricultural biome with a primary field intervention measuring a soil potential-activity response.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000245 | data/habitats/terrestrial/cropland_biome.yaml | generated | cropland biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000245 | Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-overlay-validation.log SHA256 b1ff4cef3ea7f317ec137450b7e1adf3ac8e72c7332fce2aa04dde25f4831b8f. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000245 | Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-current-validation.log SHA256 ab01791b3997da200c6d55c28ae93c441e7d20133be79f81127c7cda27ba6eb3. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000245 | Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-projection-validation.log SHA256 519185270e24c316df97313705b556979b35d770527fe3a737179cec4e488ca0. |
| Maintained full acceptance | unavailable | True | ENVO:01000245 | The live frozen-base QC excludes this private proposal. Maintained application requires reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Agricultural setting and soil compartment

identity: supported. Targets: ENVO:01000245.

The primary source describes crop-rotation plots with barley, pea and wheat, agricultural fertilizer and tillage management. The sampled Haplic Luvisol is a compartment of that setting. Native cropland-biome identity is preserved; the graph does not make a biome a soil subtype. The study does not independently measure climactic succession or the parent ecosystem settlement exclusion, so regional biome attribution remains a bounded ecological inference.

### Selected treatment and potential oxidation endpoint

graph: supported. Targets: ENVO:01000245.

Three cited edges connect cropland to the sampled soil, soil to the NT-versus-NN comparison and introduced tillage to lower PNO. Four post-intervention dates have distinct Figure 1 letters for NT and NN in the upper 5 cm. ENVIRONMENTAL_PARAMETER identifies a potential assay rate. Neither deeper-layer behavior nor a field nitrogen flux is inferred.

### Field replication and reported analysis

evidence: concern. Targets: ENVO:01000245.

Four former no-till plots were split into paired halves after 14 years. The source reports four replicates randomly distributed, without a separate description of random allocation of halves. Ten pooled cores and four repeat dates do not increase independent replication. Date-specific Fisher tests are reported, but no full paired/repeated-measures model formula is given. The experiment and figure support the selected direction, while uncertainty about the analytical specification remains explicit.

### Native metadata and source units

consistency: supported. Targets: ENVO:01000245.

Preserve EXACT/SEEDED, the exact climactic-succession definition, anthropogenic terrestrial biome and cropland ecosystem parents, three related synonyms, 1189 TAXON units and 25 associations at score 4. The 1198 direct assertions are a separate count and are not summed with taxa. Rank 18 has no label in the frozen source; no name is invented. None of these associations is made a causal mediator.

### Bounded mechanism example and pending acceptance

completeness: concern. Targets: ENVO:01000245.

This one-site intervention and ex-situ assay do not cover all cropland mechanisms. No taxon-abundance, competition, mineralization, moisture or carbon correlation is converted to a mediator edge. Original supplements, raw-data reanalysis, complete current taxonomy, original PREGO sample-site audit, maintained application and applied follow-up remain incomplete.

## Findings

### F1: Supported tillage response is absent from the cropland biome graph

minor / open / confirmed; issue key: envo-01000245-supported-tillage-potential-response-missing.

The maintained owner is graphless. A private four-node, three-edge candidate preserves the NT-versus-NN field comparison and surface-soil potential nitrite oxidation endpoint. Enrichment remains open until native application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped cropland tillage graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual agent identity and checks.
- Inspect native canary and complete generated diff; pass validation, reproduction, rendering and full QC.
- Preserve native metadata, NT-versus-NN comparison, surface-soil potential assay and primary-source limits.
- Save an assessed applied follow-up; private projection or graph presence alone does not resolve the finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cropland_biome.yaml; Entire generated record | supports | EXACT/SEEDED cropland biome, native succession definition, two parents, three PREGO synonyms, 1189 TAXON units and 25 ranked environmental-sample associations; no graph. |
| E2 | .temp/soil-causal-20261210/cropland-biome-current-native-context.json; PATHS 809; PREGO 70 and taxa 8374-8398; ontology 7724/7750/8738; subclass 5953-5954 | supports | Native rows reproduce the owner and parents. PREGO separately records 1198 direct assertions. Hidden- and ignored-inclusive searches find a bark review using cropland as broad MIxS context, not reviewing this owner. Rank 18 lacks a source taxon label; no external-taxonomy completion is claimed. |
| E3 | https://doi.org/10.1111/j.1462-2920.2009.02070.x; Attard et al. 2010: Results p. 316, visual Figure 1 p. 317, design and PNO assay pp. 322-323, statistical tests p. 324 | supports | The split of four former no-till plots gives introduced-tillage NT and continued-no-till NN halves. Surface-soil PNO is lower for NT at each of four post-intervention dates. Original figure symbols and distinct letters corroborate the comparison; assay units are visually verified. |
| E4 | .temp/soil-causal-20261210/cropland-biome-attard-source-reading.json; Owner-specific source assessment and retained private access provenance | supports | Records the field design, assay conditions, treatment-specific comparison, source statistical limits and ecological applicability. This reuses the same experiment already represented in arable land; it is not independent replication. |
| E5 | .temp/soil-causal-20261210/cropland-biome-attard-projection-proof.json; Native focused checks and all-concept comparison | supports | Only causal_graphs changes; 3217 other complete concepts remain equal. Overlay and strict current/projected checks pass. No maintained event or session history has been written. |

## Limits And Additional Notes

- Same-agent scientific assessment; no independent review or exhaustive agricultural survey.
- This is the same Attard experiment represented in arable land, not independent replication.
- Agricultural crop management is explicit. The native climactic-succession definition and landscape settlement exclusion are not independently measured by the experiment. Ecological biome attribution remains contextual.
- Re-read original summary, selected Results, design, PNO assay and statistical paragraph; visually re-read printed pp. 317 and 322. Earlier whole-main-text inspection is retained. No new whole-paper, supplementary or raw-data analysis is claimed.
- Four former no-till plots were split; pooled soil cores and repeat dates are not independent plots. Random distribution is reported, but allocation of individual halves is not described separately. Date-specific Fisher tests lack a full paired/repeated-measures specification.
- The original image confirms 5 micrograms nitrite-N per gram dry soil, not 5 milligrams. Assays use 3 g dry-equivalent fresh soil, 30 mL solution, 28 C, 150 rpm and 30 hours. The potential rate is not in-situ nitrogen flux or an accession-specific protein function.
- No digitized magnitude, whole-profile response or historical NN-versus-TT fold change is substituted for the selected intervention contrast. Correlations with taxa and soil variables do not establish mediation.
- Current taxonomy and original PREGO sample sites were not comprehensively audited. The blank rank-18 source label remains unresolved without an invented taxon name.
- The validated licensed Wiley TDM original is reused privately. It remains local and unregistered; no new acquisition, publication or shared availability is claimed.
- Private proposal only. Canonical save, maintained event/history and graph, generated artifacts, commit and full acceptance are pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T042149Z-cropland-tillage-potential-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cropland biome: introduced tillage and potential soil nitrite oxidation'
started_at: '2026-12-13T04:18:59.335224Z'
finished_at: '2026-12-13T04:21:49.150012Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the whole owner, native inputs,
    original experimental design and assay, visual Figure 1, candidate and native
    projection. No independent scientific review.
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
  - path: data/habitats/terrestrial/cropland_biome.yaml
    sha256: 8cee8b1daa2f8a6a708b9ade6328664cac7db845a798c51583b7d70a765cd923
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
- target_id: ENVO:01000245
  path: data/habitats/terrestrial/cropland_biome.yaml
  label: cropland biome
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
    path: curation/causal_graphs/cropland_biome.yaml
    role: Proposed native causal overlay
summary: The native cropland identity, definition, two parents and PREGO metadata
  reproduce the committed inputs. A four-node proposal represents the Boigneville
  NT-versus-NN intervention and lower potential nitrite oxidation in 0-5 cm soil at
  four post-intervention dates. Agricultural land use is explicit; regional biome
  and succession conditions remain contextual. The laboratory assay, four-plot design
  and limits of the reported statistical methods remain explicit. Maintained application
  and acceptance are pending.
scope:
  description: Whole cropland biome owner, exact native rows, selected Attard field
    comparison and separate graph projection.
  selection: Graphless agricultural biome with a primary field intervention measuring
    a soil potential-activity response.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000245
  exclusions:
  - target: Other owners, comprehensive taxonomy and all agricultural mechanisms
    reason: One local management example does not establish universal cropland responses
      or molecular mediation.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/cropland-biome-attard-candidate/cropland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000245
  summary: Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-overlay-validation.log
    SHA256 b1ff4cef3ea7f317ec137450b7e1adf3ac8e72c7332fce2aa04dde25f4831b8f.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/cropland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000245
  summary: Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-current-validation.log
    SHA256 ab01791b3997da200c6d55c28ae93c441e7d20133be79f81127c7cda27ba6eb3.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/cropland-biome-attard-projection/cropland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000245
  summary: Actual exit 0; log .temp/soil-causal-20261210/cropland-biome-attard-projection-validation.log
    SHA256 519185270e24c316df97313705b556979b35d770527fe3a737179cec4e488ca0.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000245
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    requires reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cropland_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED cropland biome, native succession definition, two parents,
    three PREGO synonyms, 1189 TAXON units and 25 ranked environmental-sample associations;
    no graph.
  accessed_at: '2026-12-13T04:21:49.150012Z'
  support: supports
  snapshot_sha256: 8cee8b1daa2f8a6a708b9ade6328664cac7db845a798c51583b7d70a765cd923
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/cropland-biome-current-native-context.json
  locator: PATHS 809; PREGO 70 and taxa 8374-8398; ontology 7724/7750/8738; subclass
    5953-5954
  summary: Native rows reproduce the owner and parents. PREGO separately records 1198
    direct assertions. Hidden- and ignored-inclusive searches find a bark review using
    cropland as broad MIxS context, not reviewing this owner. Rank 18 lacks a source
    taxon label; no external-taxonomy completion is claimed.
  accessed_at: '2026-12-13T04:21:49.150012Z'
  support: supports
  snapshot_sha256: f3bfa84e7c645f9856f054d14fa59131e2525646a98753c56106b1ce783ecdaf
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.02070.x
  locator: 'Attard et al. 2010: Results p. 316, visual Figure 1 p. 317, design and
    PNO assay pp. 322-323, statistical tests p. 324'
  summary: The split of four former no-till plots gives introduced-tillage NT and
    continued-no-till NN halves. Surface-soil PNO is lower for NT at each of four
    post-intervention dates. Original figure symbols and distinct letters corroborate
    the comparison; assay units are visually verified.
  accessed_at: '2026-12-13T04:21:49.150012Z'
  support: supports
  snapshot_sha256: f1daed7316722032f46b1d37ef44004d5d2f9e830e1192a2d838d923fb727326
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/cropland-biome-attard-source-reading.json
  locator: Owner-specific source assessment and retained private access provenance
  summary: Records the field design, assay conditions, treatment-specific comparison,
    source statistical limits and ecological applicability. This reuses the same experiment
    already represented in arable land; it is not independent replication.
  accessed_at: '2026-12-13T04:21:49.150012Z'
  support: supports
  snapshot_sha256: b30937c4ee5e5f0cbc2c49263879de7d46c77fb5792ac6b4f185a33a9a5a8dd8
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/cropland-biome-attard-projection-proof.json
  locator: Native focused checks and all-concept comparison
  summary: Only causal_graphs changes; 3217 other complete concepts remain equal.
    Overlay and strict current/projected checks pass. No maintained event or session
    history has been written.
  accessed_at: '2026-12-13T04:21:49.150012Z'
  support: supports
  snapshot_sha256: e9b69a8f1c817fe5193c0c812e89a3ed6681f8ab697680a977de790f4f9453cd
assessments:
- assessment_id: A1
  area: identity
  topic: Agricultural setting and soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The primary source describes crop-rotation plots with barley, pea and wheat,
    agricultural fertilizer and tillage management. The sampled Haplic Luvisol is
    a compartment of that setting. Native cropland-biome identity is preserved; the
    graph does not make a biome a soil subtype. The study does not independently measure
    climactic succession or the parent ecosystem settlement exclusion, so regional
    biome attribution remains a bounded ecological inference.
- assessment_id: A2
  area: graph
  topic: Selected treatment and potential oxidation endpoint
  outcome: supported
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three cited edges connect cropland to the sampled soil, soil to the NT-versus-NN
    comparison and introduced tillage to lower PNO. Four post-intervention dates have
    distinct Figure 1 letters for NT and NN in the upper 5 cm. ENVIRONMENTAL_PARAMETER
    identifies a potential assay rate. Neither deeper-layer behavior nor a field nitrogen
    flux is inferred.
- assessment_id: A3
  area: evidence
  topic: Field replication and reported analysis
  outcome: concern
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E3
  - E4
  summary: Four former no-till plots were split into paired halves after 14 years.
    The source reports four replicates randomly distributed, without a separate description
    of random allocation of halves. Ten pooled cores and four repeat dates do not
    increase independent replication. Date-specific Fisher tests are reported, but
    no full paired/repeated-measures model formula is given. The experiment and figure
    support the selected direction, while uncertainty about the analytical specification
    remains explicit.
- assessment_id: A4
  area: consistency
  topic: Native metadata and source units
  outcome: supported
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve EXACT/SEEDED, the exact climactic-succession definition, anthropogenic
    terrestrial biome and cropland ecosystem parents, three related synonyms, 1189
    TAXON units and 25 associations at score 4. The 1198 direct assertions are a separate
    count and are not summed with taxa. Rank 18 has no label in the frozen source;
    no name is invented. None of these associations is made a causal mediator.
- assessment_id: A5
  area: completeness
  topic: Bounded mechanism example and pending acceptance
  outcome: concern
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: This one-site intervention and ex-situ assay do not cover all cropland
    mechanisms. No taxon-abundance, competition, mineralization, moisture or carbon
    correlation is converted to a mediator edge. Original supplements, raw-data reanalysis,
    complete current taxonomy, original PREGO sample-site audit, maintained application
    and applied follow-up remain incomplete.
findings:
- finding_id: F1
  issue_key: envo-01000245-supported-tillage-potential-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported tillage response is absent from the cropland biome graph
  description: The maintained owner is graphless. A private four-node, three-edge
    candidate preserves the NT-versus-NN field comparison and surface-soil potential
    nitrite oxidation endpoint. Enrichment remains open until native application and
    acceptance.
  target_ids:
  - ENVO:01000245
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cropland_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment with explicit biome and assay limits;
    molecular mediation and unrelated taxonomic repairs are not supported by this
    assessment.
actions:
- action_id: R1
  description: Apply the scoped cropland tillage graph after preceding curation is
    accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000245
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cropland_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual
    agent identity and checks.
  - Inspect native canary and complete generated diff; pass validation, reproduction,
    rendering and full QC.
  - Preserve native metadata, NT-versus-NN comparison, surface-soil potential assay
    and primary-source limits.
  - Save an assessed applied follow-up; private projection or graph presence alone
    does not resolve the finding.
limitations:
- Same-agent scientific assessment; no independent review or exhaustive agricultural
  survey.
- This is the same Attard experiment represented in arable land, not independent replication.
- Agricultural crop management is explicit. The native climactic-succession definition
  and landscape settlement exclusion are not independently measured by the experiment.
  Ecological biome attribution remains contextual.
- Re-read original summary, selected Results, design, PNO assay and statistical paragraph;
  visually re-read printed pp. 317 and 322. Earlier whole-main-text inspection is
  retained. No new whole-paper, supplementary or raw-data analysis is claimed.
- Four former no-till plots were split; pooled soil cores and repeat dates are not
  independent plots. Random distribution is reported, but allocation of individual
  halves is not described separately. Date-specific Fisher tests lack a full paired/repeated-measures
  specification.
- The original image confirms 5 micrograms nitrite-N per gram dry soil, not 5 milligrams.
  Assays use 3 g dry-equivalent fresh soil, 30 mL solution, 28 C, 150 rpm and 30 hours.
  The potential rate is not in-situ nitrogen flux or an accession-specific protein
  function.
- No digitized magnitude, whole-profile response or historical NN-versus-TT fold change
  is substituted for the selected intervention contrast. Correlations with taxa and
  soil variables do not establish mediation.
- Current taxonomy and original PREGO sample sites were not comprehensively audited.
  The blank rank-18 source label remains unresolved without an invented taxon name.
- The validated licensed Wiley TDM original is reused privately. It remains local
  and unregistered; no new acquisition, publication or shared availability is claimed.
- Private proposal only. Canonical save, maintained event/history and graph, generated
  artifacts, commit and full acceptance are pending.
links:
- https://doi.org/10.1111/j.1462-2920.2009.02070.x
```
