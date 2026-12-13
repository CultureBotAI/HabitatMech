# Temperate coniferous forest biome: whole-soil warming and measured lipid responses

- Review: 20261213T035700Z-temperate-coniferous-lipid-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T03:49:26.569370Z
- Finished UTC: 2026-12-13T03:57:00.304335Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native temperate coniferous forest identity, definition, three parents and PREGO metadata reproduce the committed inputs. A six-node proposal represents three separate lipid responses to the Blodgett whole-soil warming regimen: lower 30-90 cm PLFA concentration, lower 50-90 cm core-lipid brGDGT concentration and a lower profile-level anteiso/iso ratio. The full field contrast, depth-subset selection and proxy measurements remain explicit. Chloroform-fumigation biomass carbon showed no significant treatment effect. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole temperate coniferous forest biome owner, selected native inputs, original Blodgett warming evidence and separate graph projection.

Selection: A graphless coniferous biome with a regional field experiment and directly measured soil lipid responses.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000211 | data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml | generated | temperate coniferous forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000211 | Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-overlay-validation.log SHA256 45401ee802b01da2168c8e4bf77ea852450b4a0e115ab407c1e2af8407f56bf8. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000211 | Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-current-validation.log SHA256 f6054f4c3aff3c722ff021901c31ce6f8c437eefcc712563cf3a4b74ce49929a. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000211 | Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-projection-validation.log SHA256 c5b7386e49100e6fcfca892742af89da120c40bb5871e11857e5aa4477790696. |
| Maintained full acceptance | unavailable | True | ENVO:01000211 | The live frozen-base QC excludes this private proposal. Maintained application requires reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Temperate coniferous setting and sampled mineral soil

identity: supported. Targets: ENVO:01000211.

The Blodgett source names a coniferous forest dominated by pine, cedar and fir species, with Mediterranean climate, 12.5 C mean annual air temperature and 1660 mm annual rainfall. These support regional ecological classification. No author ENVO assignment, measured canopy light attenuation or patch-specific climax state is invented. The sampled mineral-soil profile remains a compartment rather than replacing biome identity.

### Three distinct measured lipid responses

graph: supported. Targets: ENVO:01000211.

Five cited edges connect the biome to sampled soil, that soil to the complete warming regimen, and the regimen to three separate ENVIRONMENTAL_PARAMETER endpoints. PLFA reduction is restricted to 30-90 cm, core-lipid brGDGT reduction to 50-90 cm, and anteiso/iso reduction to the profile model. No endpoint is a mediator of another. Biomarker concentration is not a direct cell count, protein or measured necromass turnover.

### Paired design and conditional depth analyses

evidence: concern. Targets: ENVO:01000211.

Three paired blocks and one April 2018 sampling occasion at one site support limited field-treatment evidence. Random assignment is not stated. Warming is +4 C at 20-100 cm and +2.6 C above 20 cm, with accompanying drying. Models include block, treatment, depth and interaction; subsets may follow interaction testing or visual inspection. Preserve this exploratory limitation and nonsignificant MBC and whole-profile brGDGT outcomes. No raw-data reanalysis or new multiplicity correction is claimed.

### Native hierarchy and association provenance

consistency: supported. Targets: ENVO:01000211.

Preserve definition, coniferous-forest-biome/temperate-forest/temperate-biome parents, two source-tagged related synonyms and SEEDED status. The 1755 TAXON units and 1795 direct assertions are distinct. All 25 ranked associations have environmental-sample evidence, score 4 and candidate pool 1755; they are not causal participants.

### Bounded enrichment and remaining work

completeness: concern. Targets: ENVO:01000211.

This is one field example, not a comprehensive account of coniferous microbial ecology. No sole temperature/drying/carbon mediator, adaptation mechanism, taxon-specific cause, respiration chain or global feedback is established. Reusing the experiment for another owner is not independent replication. Current taxonomy, original PREGO sample sites, maintained application, full QC and applied follow-up remain incomplete.

## Findings

### F1: Supported warming-associated lipid responses are absent from the temperate coniferous graph

minor / open / confirmed; issue key: envo-01000211-supported-warming-lipid-responses-missing.

The maintained owner is graphless. A private six-node, five-edge candidate preserves the complete field treatment and three separately measured lipid endpoints. The enrichment remains open until native application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped Blodgett lipid-response graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve native metadata and each endpoint depth/model scope, proxy identity, conditional analysis and counterevidence.
- Save a scientifically assessed applied follow-up without invented mediation, independent replication or universal biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED temperate coniferous forest biome, three parents, two PREGO synonyms, 1755 TAXON units and 25 ranked environmental-sample associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/temperate-coniferous-current-native-context.json; PATHS804; PREGO46 and taxa8249-8273; ontology7701/7716/9298/9324; subclass5898-5900 | supports | Native rows reproduce the owner and temperate/coniferous parent definitions. PREGO separately reports 1795 direct assertions. Labels are present but not externally taxonomy-verified. Hidden- and ignored-inclusive review search found no identifier, label or slug match. |
| E3 | https://doi.org/10.5194/soil-7-477-2021; Zosso et al. 2021, original pp. 479-484: Methods 2.1-2.3, Results 3.1-3.4, Figures 1-4 and selected Discussion 4.2 | supports | Three paired blocks compare warmed and control plots after 4.5 years. The three selected lipid outcomes have different depth/model scopes. Biomass carbon and whole-profile brGDGT comparisons are nonsignificant; the regimen also includes drying. |
| E4 | .temp/soil-causal-20261210/temperate-coniferous-zosso-source-reading.json; Owner-specific source assessment and cached-original verification | supports | Records original PDF/XML and durable-object hashes, visual figure reading, coniferous climate/vegetation context, exact lipid assays, exploratory subset selection, mixed-model scope and historical pending-publication receipts. |
| E5 | .temp/soil-causal-20261210/temperate-coniferous-zosso-projection-proof.json; Three focused native checks and all-concept comparison | supports | Only causal_graphs changes for this owner; 3217 other complete native concepts remain equal. Overlay and strict current/projected checks pass. No maintained event or session history has been written for this proposal. |

## Limits And Additional Notes

- Same-agent owner-specific assessment, not independent scientific review or an exhaustive warming-mechanism survey.
- Temperate coniferous classification is an ecological inference from regional climate and dominant vegetation. Canopy light attenuation and patch-specific climax state are not measured.
- Re-read original abstract, introduction, complete main Methods/Results and selected Discussion; visually inspected original Figures 1-4. No fresh complete appendix/supplement audit or raw-data reanalysis.
- One sampling occasion after 4.5 years in three paired blocks at one forest; random assignment is not stated. Repeated attachment of this experiment to different habitat records is not independent evidence.
- The complete field warming regimen includes accompanying drying and carbon/root changes, with different warming magnitudes above and below 20 cm. No isolated temperature, moisture or carbon mediator is established.
- Depth subsets were selected after interaction testing or visual inspection. Their significance is conditional and exploratory; no prespecified-test or new multiplicity-control claim is made. Figure error bars do not establish individual-bin significance.
- PLFA concentration is not a direct cell count. Core-lipid brGDGT concentration does not isolate necromass turnover, and its whole-profile comparison is not significant. Anteiso/iso ratio does not separate physiological adaptation from community change.
- Chloroform-fumigation biomass carbon has no significant treatment effect and was measured only at selected depths; the deepest value is below detection. The graph does not assert a universal biomass decline, downstream respiration mechanism, exact protein or global climate feedback.
- No complete current-taxonomy or original PREGO sample-site audit. Identity and hierarchy were checked against the committed ontology slice, not a new release.
- Reuse validated cached CC BY PDF/XML and byte-identical durable local objects. Historical literature receipts show pending publication; no retry or new shared-availability claim is made. The separate Hicks Pries respiration paper and its critique/response are not the basis for these lipid edges.
- Private proposal only. Canonical review persistence, maintained event/history and graph, generated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T035700Z-temperate-coniferous-lipid-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Temperate coniferous forest biome: whole-soil warming and measured lipid responses'
started_at: '2026-12-13T03:49:26.569370Z'
finished_at: '2026-12-13T03:57:00.304335Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the complete owner, native
    inputs, original field design, lipid methods and Results, visually inspected Figures
    1-4, complete candidate and native projection. No independent scientific review.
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
  - path: data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
    sha256: 4991f4528b9fba54b07a810da653ac29537feee385436b7c3fe3cd18f470417e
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
- target_id: ENVO:01000211
  path: data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
  label: temperate coniferous forest biome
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
    path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    role: Proposed native causal overlay
summary: 'The native temperate coniferous forest identity, definition, three parents
  and PREGO metadata reproduce the committed inputs. A six-node proposal represents
  three separate lipid responses to the Blodgett whole-soil warming regimen: lower
  30-90 cm PLFA concentration, lower 50-90 cm core-lipid brGDGT concentration and
  a lower profile-level anteiso/iso ratio. The full field contrast, depth-subset selection
  and proxy measurements remain explicit. Chloroform-fumigation biomass carbon showed
  no significant treatment effect. Maintained application and acceptance remain pending.'
scope:
  description: Whole temperate coniferous forest biome owner, selected native inputs,
    original Blodgett warming evidence and separate graph projection.
  selection: A graphless coniferous biome with a regional field experiment and directly
    measured soil lipid responses.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000211
  exclusions:
  - target: Other records, exhaustive taxonomy and all warming mechanisms
    reason: This source supports one local field regimen and measured outcomes, not
      universal biome responses or a molecular mechanism.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/temperate-coniferous-zosso-candidate/temperate_coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000211
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-overlay-validation.log
    SHA256 45401ee802b01da2168c8e4bf77ea852450b4a0e115ab407c1e2af8407f56bf8.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000211
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-current-validation.log
    SHA256 f6054f4c3aff3c722ff021901c31ce6f8c437eefcc712563cf3a4b74ce49929a.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/temperate-coniferous-zosso-projection/temperate_coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000211
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-coniferous-zosso-projection-validation.log
    SHA256 c5b7386e49100e6fcfca892742af89da120c40bb5871e11857e5aa4477790696.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000211
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    requires reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED temperate coniferous forest biome, three parents, two PREGO
    synonyms, 1755 TAXON units and 25 ranked environmental-sample associations; no
    causal graph.
  accessed_at: '2026-12-13T03:57:00.304335Z'
  support: supports
  snapshot_sha256: 4991f4528b9fba54b07a810da653ac29537feee385436b7c3fe3cd18f470417e
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/temperate-coniferous-current-native-context.json
  locator: PATHS804; PREGO46 and taxa8249-8273; ontology7701/7716/9298/9324; subclass5898-5900
  summary: Native rows reproduce the owner and temperate/coniferous parent definitions.
    PREGO separately reports 1795 direct assertions. Labels are present but not externally
    taxonomy-verified. Hidden- and ignored-inclusive review search found no identifier,
    label or slug match.
  accessed_at: '2026-12-13T03:57:00.304335Z'
  support: supports
  snapshot_sha256: 702e948b780a90317a3d2e348ff2a4410cea513a17c5cfdc16485cca75368b76
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-477-2021
  locator: 'Zosso et al. 2021, original pp. 479-484: Methods 2.1-2.3, Results 3.1-3.4,
    Figures 1-4 and selected Discussion 4.2'
  summary: Three paired blocks compare warmed and control plots after 4.5 years. The
    three selected lipid outcomes have different depth/model scopes. Biomass carbon
    and whole-profile brGDGT comparisons are nonsignificant; the regimen also includes
    drying.
  accessed_at: '2026-12-13T03:57:00.304335Z'
  support: supports
  snapshot_sha256: ad940f8a73da7e32ff60c77b46bb54eda5b2b1122e3eef6c607818580a2e4b0f
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/temperate-coniferous-zosso-source-reading.json
  locator: Owner-specific source assessment and cached-original verification
  summary: Records original PDF/XML and durable-object hashes, visual figure reading,
    coniferous climate/vegetation context, exact lipid assays, exploratory subset
    selection, mixed-model scope and historical pending-publication receipts.
  accessed_at: '2026-12-13T03:57:00.304335Z'
  support: supports
  snapshot_sha256: 6ff456792f82b7a7abc7528608e314735c0e8336ec5e2049ef71803a5304627b
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/temperate-coniferous-zosso-projection-proof.json
  locator: Three focused native checks and all-concept comparison
  summary: Only causal_graphs changes for this owner; 3217 other complete native concepts
    remain equal. Overlay and strict current/projected checks pass. No maintained
    event or session history has been written for this proposal.
  accessed_at: '2026-12-13T03:57:00.304335Z'
  support: supports
  snapshot_sha256: e7b98cfb6325f2b4de5e250ecbd949b2b6094236616769b3ad59d87c6ff99cad
assessments:
- assessment_id: A1
  area: identity
  topic: Temperate coniferous setting and sampled mineral soil
  outcome: supported
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The Blodgett source names a coniferous forest dominated by pine, cedar
    and fir species, with Mediterranean climate, 12.5 C mean annual air temperature
    and 1660 mm annual rainfall. These support regional ecological classification.
    No author ENVO assignment, measured canopy light attenuation or patch-specific
    climax state is invented. The sampled mineral-soil profile remains a compartment
    rather than replacing biome identity.
- assessment_id: A2
  area: graph
  topic: Three distinct measured lipid responses
  outcome: supported
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Five cited edges connect the biome to sampled soil, that soil to the complete
    warming regimen, and the regimen to three separate ENVIRONMENTAL_PARAMETER endpoints.
    PLFA reduction is restricted to 30-90 cm, core-lipid brGDGT reduction to 50-90
    cm, and anteiso/iso reduction to the profile model. No endpoint is a mediator
    of another. Biomarker concentration is not a direct cell count, protein or measured
    necromass turnover.
- assessment_id: A3
  area: evidence
  topic: Paired design and conditional depth analyses
  outcome: concern
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E3
  - E4
  summary: Three paired blocks and one April 2018 sampling occasion at one site support
    limited field-treatment evidence. Random assignment is not stated. Warming is
    +4 C at 20-100 cm and +2.6 C above 20 cm, with accompanying drying. Models include
    block, treatment, depth and interaction; subsets may follow interaction testing
    or visual inspection. Preserve this exploratory limitation and nonsignificant
    MBC and whole-profile brGDGT outcomes. No raw-data reanalysis or new multiplicity
    correction is claimed.
- assessment_id: A4
  area: consistency
  topic: Native hierarchy and association provenance
  outcome: supported
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve definition, coniferous-forest-biome/temperate-forest/temperate-biome
    parents, two source-tagged related synonyms and SEEDED status. The 1755 TAXON
    units and 1795 direct assertions are distinct. All 25 ranked associations have
    environmental-sample evidence, score 4 and candidate pool 1755; they are not causal
    participants.
- assessment_id: A5
  area: completeness
  topic: Bounded enrichment and remaining work
  outcome: concern
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: This is one field example, not a comprehensive account of coniferous microbial
    ecology. No sole temperature/drying/carbon mediator, adaptation mechanism, taxon-specific
    cause, respiration chain or global feedback is established. Reusing the experiment
    for another owner is not independent replication. Current taxonomy, original PREGO
    sample sites, maintained application, full QC and applied follow-up remain incomplete.
findings:
- finding_id: F1
  issue_key: envo-01000211-supported-warming-lipid-responses-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported warming-associated lipid responses are absent from the temperate
    coniferous graph
  description: The maintained owner is graphless. A private six-node, five-edge candidate
    preserves the complete field treatment and three separately measured lipid endpoints.
    The enrichment remains open until native application and acceptance.
  target_ids:
  - ENVO:01000211
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Biomarker interpretations and
    native taxon associations do not justify speculative molecular mediators or taxonomic
    repairs.
actions:
- action_id: R1
  description: Apply the scoped Blodgett lipid-response graph after preceding curation
    is accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000211
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve native metadata and each endpoint depth/model scope, proxy identity,
    conditional analysis and counterevidence.
  - Save a scientifically assessed applied follow-up without invented mediation, independent
    replication or universal biome coverage.
limitations:
- Same-agent owner-specific assessment, not independent scientific review or an exhaustive
  warming-mechanism survey.
- Temperate coniferous classification is an ecological inference from regional climate
  and dominant vegetation. Canopy light attenuation and patch-specific climax state
  are not measured.
- Re-read original abstract, introduction, complete main Methods/Results and selected
  Discussion; visually inspected original Figures 1-4. No fresh complete appendix/supplement
  audit or raw-data reanalysis.
- One sampling occasion after 4.5 years in three paired blocks at one forest; random
  assignment is not stated. Repeated attachment of this experiment to different habitat
  records is not independent evidence.
- The complete field warming regimen includes accompanying drying and carbon/root
  changes, with different warming magnitudes above and below 20 cm. No isolated temperature,
  moisture or carbon mediator is established.
- Depth subsets were selected after interaction testing or visual inspection. Their
  significance is conditional and exploratory; no prespecified-test or new multiplicity-control
  claim is made. Figure error bars do not establish individual-bin significance.
- PLFA concentration is not a direct cell count. Core-lipid brGDGT concentration does
  not isolate necromass turnover, and its whole-profile comparison is not significant.
  Anteiso/iso ratio does not separate physiological adaptation from community change.
- Chloroform-fumigation biomass carbon has no significant treatment effect and was
  measured only at selected depths; the deepest value is below detection. The graph
  does not assert a universal biomass decline, downstream respiration mechanism, exact
  protein or global climate feedback.
- No complete current-taxonomy or original PREGO sample-site audit. Identity and hierarchy
  were checked against the committed ontology slice, not a new release.
- Reuse validated cached CC BY PDF/XML and byte-identical durable local objects. Historical
  literature receipts show pending publication; no retry or new shared-availability
  claim is made. The separate Hicks Pries respiration paper and its critique/response
  are not the basis for these lipid edges.
- Private proposal only. Canonical review persistence, maintained event/history and
  graph, generated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.5194/soil-7-477-2021
```
