# Tropical grassland biome: incubation temperature and cumulative CO2 release

- Review: 20261213T050935Z-tropical-grassland-temperature-co2-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T05:04:33.200111Z
- Finished UTC: 2026-12-13T05:09:35.928331Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native tropical grassland identity and source metadata reproduce the committed inputs. A four-node proposal represents a bounded laboratory temperature comparison and cumulative released CO2. Assay scope, source discrepancies and limits on field generalization are retained. Maintained application and acceptance are pending.

## Scope And Provenance

Whole tropical grassland biome owner, exact native rows, Castaldi 2010 incubation comparison and separate graph projection.

Selection: Graphless tropical grassland biome with a primary temperature manipulation on sampled soil.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd8cad43b0d172280366445443c49695899b9e1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000192 | data/habitats/terrestrial/tropical_grassland_biome.yaml | generated | tropical grassland biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000192 | Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-overlay-validation.log SHA256 585096abca3ab6d135e46f3183ad7adeea3a99f1c03068ce87e3308ea60fe698. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000192 | Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-current-validation.log SHA256 b08f25288f46e07e376067e026a6abc4a728f93aa3f1417abc6b5a83fc67ff81. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000192 | Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-projection-validation.log SHA256 c650bfae49ccd9151d7e26527617c32c6330c25d0355c7b90878a466aaa5233b. |
| Maintained full acceptance | unavailable | True | ENVO:01000192 | The prior committed QC does not include this private proposal. Maintained application requires reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Whole biome and studied soil compartment

identity: supported. Targets: ENVO:01000192.

Native identity and hierarchy reproduce the frozen ontology. The source supports a tropical grassland setting and a sampled soil compartment, preserving their distinct scope. The experiment is not an independent demonstration of the climax-succession language inherited through the grassland-biome parent.

### Experimental condition and measured chemical endpoint

graph: supported. Targets: ENVO:01000192.

The proposed four-node graph separates the habitat, soil compartment, experimental temperature contrast and cumulative released carbon dioxide. The final node is CHEMICAL; it does not represent a cellular state, community composition, gene activity or a field flux.

### Treatment scope and source inconsistencies

evidence: concern. Targets: ENVO:01000192.

The selected endpoint is supported by primary Results and the original Figure 7B. Assay triplicates do not create independent field plots. The publication leaves the incubation campaign unclear and gives different gas-sampling schedules in Methods and Results. No exact integration algorithm or effect magnitude is reconstructed. The conflicting abstract-versus-Results N2O temperature claim is excluded.

### Source units and ranked taxon associations

consistency: supported. Targets: ENVO:01000192.

The proposal preserves all non-graph native fields, including the 1682-TAXON assertion, separate direct-assertion count, score 2.20346, environmental-samples channel, ranks and candidate-pool size. These counts are not summed. PREGO associations do not identify mediators of the selected experiment; comprehensive current taxonomy and original-sample provenance were not re-audited.

### Supported enrichment still unapplied

completeness: concern. Targets: ENVO:01000192.

The maintained owner lacks the bounded experimental example. The private proposal does not establish universal biome responses, a particular microbial pathway, or complete mechanism coverage. Native saving, curation application and final acceptance remain pending.

## Findings

### F1: Supported incubation-temperature response is missing from the tropical grassland graph

minor / open / confirmed; issue key: envo-01000192-supported-incubation-temperature-response-missing.

The graphless native owner lacks this evidence-backed local example. A private four-node, three-edge candidate is validated but unapplied.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed tropical grassland incubation graph after saving this assessment and accepting preceding curation.

- Recheck the actual execution-base owner, input hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual agent identity.
- Inspect forced canary and full generated diff; pass schema, evidence, reproduction, rendering and full QC.
- Preserve experimental scope, chemical endpoint and explicit source limitations.
- Save a scientific applied follow-up before resolving the finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_grassland_biome.yaml; Entire native tropical grassland biome | supports | EXACT/SEEDED, no definition, three broader ontology parents, three related synonyms, one 1682-TAXON PREGO assertion, and 25 ranked associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/tropical-grassland-biome-current-native-context.json; Data rows: PREGO habitats 47; taxa 8000-8024; PATHS 792; ontology 7675/7690/9292/9316; subclass 5856-5858 | supports | All selected rows were read. Native units, scores and ranks reproduce the record. No owner-specific decision, definition, parent exclusion, annotation correction, overlay or canonical review was found in the recorded ignored-inclusive search scope. |
| E3 | https://doi.org/10.5194/bg-7-3459-2010; Methods 2.1-2.7; Results 3.5; original Figure 7B; Discussion and Conclusions | supports | Primary experimental design and laboratory endpoint inspected, including the original figure. Evidence is confined to the reported incubation contrast; observational fire differences and unmeasured mediators are excluded. |
| E4 | .temp/soil-causal-20261210/tropical-grassland-castaldi2010-source-reading.json; Source reading, native context and verified local import | supports | Preserves preparation, assay units, original figure inspection, source discrepancies, inference limits and publication-pending status. No shared availability is claimed. |
| E5 | .temp/soil-causal-20261210/tropical-grassland-castaldi2010-projection-proof.json; Focused checks and full concept comparison | supports | Only causal_graphs changes in the private projection; 3217 other complete concepts remain equal. Three native focused checks pass. No maintained event or history has been written. |

## Limits And Additional Notes

- Same-agent assessment, without independent review or an exhaustive mechanism survey.
- Whole native record and all captured source rows read. Primary article text read through Conclusions; original page 9 and Figures 7-8 visually inspected. No raw-data reanalysis or systematic bibliography audit.
- Assay triplicates do not establish independent field treatment replication.
- The incubation sampling campaign is not specified unambiguously.
- Methods and Results list different gas-sampling schedules; no integration algorithm is reconstructed.
- Abstract and Results 3.5 disagree about warming and N2O; that claim is excluded.
- No universal warming response, long-term adaptation, or biome-wide flux is inferred.
- The source describes tropical grassland; the native parent definition includes climax succession, which the experiment does not independently establish.
- Native PREGO taxonomy and original environmental samples were not independently reconstructed; association metadata remains source-attributed.
- The original CC BY PDF is durably imported and hash-verified locally. Ingest exited 2 with publication-failed status; publication is pending and was not retried.
- Canonical saving, maintained curation, generated products, commit and final acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T050935Z-tropical-grassland-temperature-co2-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tropical grassland biome: incubation temperature and cumulative CO2 release'
started_at: '2026-12-13T05:04:33.200111Z'
finished_at: '2026-12-13T05:09:35.928331Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the whole owner, native inputs,
    primary Methods and Results, original Figures 7-8, candidate and complete native
    projection. No independent scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: cd8cad43b0d172280366445443c49695899b9e1e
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
  - path: data/habitats/terrestrial/tropical_grassland_biome.yaml
    sha256: ae041a7483dd7324b874aabaa92e2ef2691475cb474c9dead8a5ba8098cf5da9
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
- target_id: ENVO:01000192
  path: data/habitats/terrestrial/tropical_grassland_biome.yaml
  label: tropical grassland biome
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
    role: Exact ontology identity and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_grassland_biome.yaml
    role: Proposed native causal overlay
summary: The native tropical grassland identity and source metadata reproduce the
  committed inputs. A four-node proposal represents a bounded laboratory temperature
  comparison and cumulative released CO2. Assay scope, source discrepancies and limits
  on field generalization are retained. Maintained application and acceptance are
  pending.
scope:
  description: Whole tropical grassland biome owner, exact native rows, Castaldi 2010
    incubation comparison and separate graph projection.
  selection: Graphless tropical grassland biome with a primary temperature manipulation
    on sampled soil.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000192
  exclusions:
  - target: Other owners, comprehensive taxonomy and all tropical grassland mechanisms
    reason: One local incubation example does not establish universal biome responses
      or molecular mediation.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/tropical-grassland-castaldi2010-candidate/tropical_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000192
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-overlay-validation.log
    SHA256 585096abca3ab6d135e46f3183ad7adeea3a99f1c03068ce87e3308ea60fe698.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/tropical_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000192
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-current-validation.log
    SHA256 b08f25288f46e07e376067e026a6abc4a728f93aa3f1417abc6b5a83fc67ff81.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/tropical-grassland-castaldi2010-projection/tropical_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000192
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-grassland-castaldi2010-projection-validation.log
    SHA256 c650bfae49ccd9151d7e26527617c32c6330c25d0355c7b90878a466aaa5233b.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000192
  summary: The prior committed QC does not include this private proposal. Maintained
    application requires reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_grassland_biome.yaml
  locator: Entire native tropical grassland biome
  summary: EXACT/SEEDED, no definition, three broader ontology parents, three related
    synonyms, one 1682-TAXON PREGO assertion, and 25 ranked associations; no causal
    graph.
  accessed_at: '2026-12-13T05:09:35.928331Z'
  support: supports
  snapshot_sha256: ae041a7483dd7324b874aabaa92e2ef2691475cb474c9dead8a5ba8098cf5da9
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-grassland-biome-current-native-context.json
  locator: 'Data rows: PREGO habitats 47; taxa 8000-8024; PATHS 792; ontology 7675/7690/9292/9316;
    subclass 5856-5858'
  summary: All selected rows were read. Native units, scores and ranks reproduce the
    record. No owner-specific decision, definition, parent exclusion, annotation correction,
    overlay or canonical review was found in the recorded ignored-inclusive search
    scope.
  accessed_at: '2026-12-13T05:09:35.928331Z'
  support: supports
  snapshot_sha256: f6425cf381fa15cf97b5edbcb9ca61235f3e16127becb0be67d64e83126a9353
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-7-3459-2010
  locator: Methods 2.1-2.7; Results 3.5; original Figure 7B; Discussion and Conclusions
  summary: Primary experimental design and laboratory endpoint inspected, including
    the original figure. Evidence is confined to the reported incubation contrast;
    observational fire differences and unmeasured mediators are excluded.
  accessed_at: '2026-12-13T05:09:35.928331Z'
  support: supports
  snapshot_sha256: 8f7a163836cacb9c2580671f8d9eea53ca5da3388a3bb8a28901741c66be9567
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-grassland-castaldi2010-source-reading.json
  locator: Source reading, native context and verified local import
  summary: Preserves preparation, assay units, original figure inspection, source
    discrepancies, inference limits and publication-pending status. No shared availability
    is claimed.
  accessed_at: '2026-12-13T05:09:35.928331Z'
  support: supports
  snapshot_sha256: 636f6c66edd646e5039e4b49d5c8fe818fd95628017828675190097268442d55
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-grassland-castaldi2010-projection-proof.json
  locator: Focused checks and full concept comparison
  summary: Only causal_graphs changes in the private projection; 3217 other complete
    concepts remain equal. Three native focused checks pass. No maintained event or
    history has been written.
  accessed_at: '2026-12-13T05:09:35.928331Z'
  support: supports
  snapshot_sha256: 1b2b5027c9d99d5f926d0e911c56a87a2f50711728fce2890ffc99792135fcb8
assessments:
- assessment_id: A1
  area: identity
  topic: Whole biome and studied soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Native identity and hierarchy reproduce the frozen ontology. The source
    supports a tropical grassland setting and a sampled soil compartment, preserving
    their distinct scope. The experiment is not an independent demonstration of the
    climax-succession language inherited through the grassland-biome parent.
- assessment_id: A2
  area: graph
  topic: Experimental condition and measured chemical endpoint
  outcome: supported
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The proposed four-node graph separates the habitat, soil compartment, experimental
    temperature contrast and cumulative released carbon dioxide. The final node is
    CHEMICAL; it does not represent a cellular state, community composition, gene
    activity or a field flux.
- assessment_id: A3
  area: evidence
  topic: Treatment scope and source inconsistencies
  outcome: concern
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E3
  - E4
  summary: The selected endpoint is supported by primary Results and the original
    Figure 7B. Assay triplicates do not create independent field plots. The publication
    leaves the incubation campaign unclear and gives different gas-sampling schedules
    in Methods and Results. No exact integration algorithm or effect magnitude is
    reconstructed. The conflicting abstract-versus-Results N2O temperature claim is
    excluded.
- assessment_id: A4
  area: consistency
  topic: Source units and ranked taxon associations
  outcome: supported
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The proposal preserves all non-graph native fields, including the 1682-TAXON
    assertion, separate direct-assertion count, score 2.20346, environmental-samples
    channel, ranks and candidate-pool size. These counts are not summed. PREGO associations
    do not identify mediators of the selected experiment; comprehensive current taxonomy
    and original-sample provenance were not re-audited.
- assessment_id: A5
  area: completeness
  topic: Supported enrichment still unapplied
  outcome: concern
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: The maintained owner lacks the bounded experimental example. The private
    proposal does not establish universal biome responses, a particular microbial
    pathway, or complete mechanism coverage. Native saving, curation application and
    final acceptance remain pending.
findings:
- finding_id: F1
  issue_key: envo-01000192-supported-incubation-temperature-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported incubation-temperature response is missing from the tropical grassland
    graph
  description: The graphless native owner lacks this evidence-backed local example.
    A private four-node, three-edge candidate is validated but unapplied.
  target_ids:
  - ENVO:01000192
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_grassland_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment, without promoting general biome coverage
    or an unmeasured molecular mechanism.
actions:
- action_id: R1
  description: Apply the reviewed tropical grassland incubation graph after saving
    this assessment and accepting preceding curation.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_grassland_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal overlay, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the actual execution-base owner, input hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual
    agent identity.
  - Inspect forced canary and full generated diff; pass schema, evidence, reproduction,
    rendering and full QC.
  - Preserve experimental scope, chemical endpoint and explicit source limitations.
  - Save a scientific applied follow-up before resolving the finding.
limitations:
- Same-agent assessment, without independent review or an exhaustive mechanism survey.
- Whole native record and all captured source rows read. Primary article text read
  through Conclusions; original page 9 and Figures 7-8 visually inspected. No raw-data
  reanalysis or systematic bibliography audit.
- Assay triplicates do not establish independent field treatment replication.
- The incubation sampling campaign is not specified unambiguously.
- Methods and Results list different gas-sampling schedules; no integration algorithm
  is reconstructed.
- Abstract and Results 3.5 disagree about warming and N2O; that claim is excluded.
- No universal warming response, long-term adaptation, or biome-wide flux is inferred.
- The source describes tropical grassland; the native parent definition includes climax
  succession, which the experiment does not independently establish.
- Native PREGO taxonomy and original environmental samples were not independently
  reconstructed; association metadata remains source-attributed.
- The original CC BY PDF is durably imported and hash-verified locally. Ingest exited
  2 with publication-failed status; publication is pending and was not retried.
- Canonical saving, maintained curation, generated products, commit and final acceptance
  remain pending.
links:
- https://doi.org/10.5194/bg-7-3459-2010
```
