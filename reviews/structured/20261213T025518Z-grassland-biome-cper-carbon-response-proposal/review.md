# Grassland biome: scoped CPER older-soil-carbon respiration response

- Review: 20261213T025518Z-grassland-biome-cper-carbon-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T02:51:39.317004Z
- Finished UTC: 2026-12-13T02:55:18.823638Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The grassland-biome definition, two broader parents and PREGO metadata reproduce the committed inputs. A separately owned three-node proposal reuses the inspected CPER experiment for one isotope-estimated older-soil-carbon respiration response. The regional setting follows a primary temperate-biome classification and the committed ontology subclass relation. This ecological and hierarchy inference does not equate samples, generalize across all grasslands or establish climax status for manipulated patches. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole grassland biome record, selected PREGO/ENVO rows and subclass relation, inspected CPER primary evidence, separate overlay and complete native projection.

Selection: A separate graphless terrestrial biome owner, broader than the previously assessed temperate grassland biome.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000177 | data/habitats/terrestrial/grassland_biome.yaml | generated | grassland biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000177 | Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-overlay-validation.log SHA256 6e3ad2df24d498db219b0a3ac4854d0576b84c69db3f79a02ecbcf6291fbda49. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000177 | Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-current-validation.log SHA256 dc283b13e708bb80899105dec33c2985320432e2adb7cbd18b3ea25bc98dd34a. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000177 | Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-projection-validation.log SHA256 055786ba73abb7d725d79111a6b7c019bee41e6630d1f7ccf0c14caeb867a510. |
| Maintained full acceptance | unavailable | True | ENVO:01000177 | The live frozen-base QC excludes this private proposal. Maintained application needs its own reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Broader biome identity and regional experiment setting

identity: supported. Targets: ENVO:01000177.

The native owner retains its climax-community definition and broader terrestrial-biome and grassland-ecosystem parents. The separate CPER samples explicitly classified in the narrower temperate biome support the broader regional setting through the verified subclass row. The experiment treats plots in this setting. It neither treats the whole biome nor equates soil material, all grasslands or source isolation sites with the owner.

### Treatment and isotope-estimated response

graph: supported. Targets: ENVO:01000177.

The habitat-context edge cites both the field experiment and the separate primary biome classification. The CO2 treatment increases the 1999 estimate of older-carbon respiratory loss relative to ambient chambers. Types distinguish experimental factor from measured environmental parameter. All edges have inspected primary evidence.

### Inference and experiment limits

evidence: concern. Targets: ENVO:01000177.

Three chambers per level are the field replicates; repeated dates are not extra chambers. Random allocation is not specified in the inspected article. The isotope partition is not a complete heterotrophic/autotrophic separation; new rhizosphere carbon includes microbial respiration. The unchambered comparator and possible ambient-chamber substrate depletion limit extrapolation. No isolated moisture, substrate, nutrient or organism mediator is established.

### Source metadata and hierarchy

consistency: supported. Targets: ENVO:01000177.

Retain the ENVO definition, two parents and PREGO related synonyms. The attestation uses 138 TAXON units; 138 direct assertions is a distinct source count despite numeric equality. Ranks 1-24 are genome/isolate-channel associations at score 4, while rank 25 uses environmental samples at score 1.25349. The missing label for 1298859 remains an upstream blank. No source decision warrants REVIEWED status and no taxon becomes a causal actor.

### Scoped enrichment and residual coverage

completeness: concern. Targets: ENVO:01000177.

One scoped soil response is proposed; it does not establish comprehensive grassland mechanisms. The native definition is present. External taxonomy and original sample-site support for the 25 associations remain unaudited, including one absent label. Maintained application, actual history, full acceptance and an applied follow-up remain necessary.

## Findings

### F1: A supported CPER soil-carbon response is absent from the grassland-biome graph

minor / open / confirmed; issue key: envo-01000177-supported-cper-soil-carbon-response-missing.

The maintained owner is graphless. The private three-node, two-edge proposal records the controlled CO2 contrast with its regional applicability and isotope-estimation limits. This goal-specific enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded CPER graph after preceding curation is accepted and the proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve the definition, two parents, related synonyms, status, TAXON units, distinct association scores and taxa; retain the regional and hierarchy inference and measurement limits.
- Save a scientifically assessed applied follow-up without claiming universal or comprehensive biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_biome.yaml; Entire generated record | supports | EXACT/SEEDED grassland biome with its ENVO definition, two parents, PREGO related synonyms, 138 TAXON-unit attestation, 25 ranked associations and one seed event; no causal graph. |
| E2 | .temp/soil-causal-20261210/grassland-biome-current-native-context.json; PATHS 789; PREGO habitat 168; taxa 7925-7949; ontology 7030/7682/7698/8700; subclass 5829-5830 and 5860 | supports | Definition, parents and association metadata match committed inputs. Taxon 1298859 has an upstream blank label. The temperate biome is a subclass of this owner; it is not a parent. Exact owner curation rows and overlay are absent; hidden/ignored-inclusive review search returned exit 1. |
| E3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/; Brumfield et al. 2020, Methods Table 1, footnote and corresponding Results paragraph | supports | The authors explicitly classify separate 2014 CPER NEON soil samples as temperate grassland biome ENVO:01000193. Its broader grassland-biome class is established by the committed ontology relation in E2. Neither this sequencing study nor the hierarchy establishes the experimental treatment response. |
| E4 | https://doi.org/10.1029/2001GB001821; Pendall et al. 2003, Methods 2.1-2.5, paragraph 30, Table 4, Discussion 4.2-4.3; original pages 8-9 | supports | Three elevated and three ambient CO2 chambers provide a field-treatment comparison. Table 4 reports higher estimated older-carbon respiratory loss under elevated CO2 in 1999. Isotope endmember assumptions, an unchambered comparator and possible chamber effects bound interpretation. |
| E5 | https://doi.org/10.1029/2001GB001821; Owner-specific regional and hierarchy assessment, reused primary experiment and original page images | supports | The source assessment documents the primary temperate-biome classification and committed broader-class relation. It retains separate plot identities and coordinates, the old-carbon endpoint, and isotope and chamber limits; it does not infer climax status for individual patches or isolated mediators. |
| E6 | .temp/soil-causal-20261210/grassland-biome-cper-projection-proof.json; Three native focused checks and all-concept comparison | supports | Overlay and strict current/projected validation pass. Only causal_graphs changes for this owner; all 3217 other complete native concepts are unchanged. No maintained event or session history exists for the proposal. |

## Limits And Additional Notes

- Same-agent review of one selected experiment and one classification source; no independent scientific review or exhaustive biome mechanism survey.
- The primary classification applies to separate 2014 CPER samples in temperate grassland biome. The committed ontology places that class within grassland biome. Using this regional setting for the earlier experiment is a stated ecological and hierarchy inference; plots, dates and reported coordinates remain distinct. Manipulated patches are not asserted to be at climax succession.
- Pendall methods, selected results and discussion were read, with original pages 8-9 inspected visually. Other PDF pages, section 3.2, raw data and the separately cited design article were not fully audited. Brumfield was read for classification and methods context, not its complete sequencing comparison.
- Three chambers per level; random allocation is not described in the inspected article. Old-carbon estimates depend on diffusion and isotope endmembers. Possible chamber effects and species phenology remain. No net carbon-stock loss or complete heterotrophic flux is inferred; modeled 2000 decomposition is not presented as observed.
- No moisture, priming, nitrogen, taxon, gene or enzyme causal mediator is inferred from correlations, model fitting, discussion or unexamined cited studies. The source taxon list remains an association list.
- No complete current taxonomy or original source-site audit was performed. Taxon 1298859 has a blank raw label. The ENVO definition is present and preserved. Identity and hierarchy were checked against the committed slice, not a new ontology release.
- Reuse validated local primary originals. Both earlier catalog queries returned empty objects and PDF gets failed generically. Brumfield registration with the corrected fulltext kind also failed, so no successful catalog import or shared publication is claimed. The USDA-hosted AGU-copyrighted Pendall PDF remains local without upload. No acquisition or publication retry was performed for this owner.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T025518Z-grassland-biome-cper-carbon-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Grassland biome: scoped CPER older-soil-carbon respiration response'
started_at: '2026-12-13T02:51:39.317004Z'
finished_at: '2026-12-13T02:55:18.823638Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of this entire owner, exact native
    rows, broader parents and temperate subclass, reused inspected primary sources
    and original tables, complete candidate and native projection. No independent
    review.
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
  - path: data/habitats/terrestrial/grassland_biome.yaml
    sha256: 82cf330b5e2a43036c1f8be96249f993cd2504756725c5b60c4215776645f2dd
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
- target_id: ENVO:01000177
  path: data/habitats/terrestrial/grassland_biome.yaml
  label: grassland biome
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
    path: curation/causal_graphs/grassland_biome.yaml
    role: Proposed native causal overlay
summary: The grassland-biome definition, two broader parents and PREGO metadata reproduce
  the committed inputs. A separately owned three-node proposal reuses the inspected
  CPER experiment for one isotope-estimated older-soil-carbon respiration response.
  The regional setting follows a primary temperate-biome classification and the committed
  ontology subclass relation. This ecological and hierarchy inference does not equate
  samples, generalize across all grasslands or establish climax status for manipulated
  patches. Maintained application and acceptance remain pending.
scope:
  description: Whole grassland biome record, selected PREGO/ENVO rows and subclass
    relation, inspected CPER primary evidence, separate overlay and complete native
    projection.
  selection: A separate graphless terrestrial biome owner, broader than the previously
    assessed temperate grassland biome.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000177
  exclusions:
  - target: Other biome owners, complete taxonomic auditing and universal climate
      responses
    reason: A named-site experiment supplies one soil response. The source taxon associations
      do not establish actors in this experiment, and this review does not generalize
      the response across all biome sites.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/grassland-biome-cper-candidate/grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000177
  summary: Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-overlay-validation.log
    SHA256 6e3ad2df24d498db219b0a3ac4854d0576b84c69db3f79a02ecbcf6291fbda49.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000177
  summary: Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-current-validation.log
    SHA256 dc283b13e708bb80899105dec33c2985320432e2adb7cbd18b3ea25bc98dd34a.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/grassland-biome-cper-projection/grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000177
  summary: Actual exit 0; log .temp/soil-causal-20261210/grassland-biome-cper-projection-validation.log
    SHA256 055786ba73abb7d725d79111a6b7c019bee41e6630d1f7ccf0c14caeb867a510.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000177
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    needs its own reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED grassland biome with its ENVO definition, two parents, PREGO
    related synonyms, 138 TAXON-unit attestation, 25 ranked associations and one seed
    event; no causal graph.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: 82cf330b5e2a43036c1f8be96249f993cd2504756725c5b60c4215776645f2dd
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/grassland-biome-current-native-context.json
  locator: PATHS 789; PREGO habitat 168; taxa 7925-7949; ontology 7030/7682/7698/8700;
    subclass 5829-5830 and 5860
  summary: Definition, parents and association metadata match committed inputs. Taxon
    1298859 has an upstream blank label. The temperate biome is a subclass of this
    owner; it is not a parent. Exact owner curation rows and overlay are absent; hidden/ignored-inclusive
    review search returned exit 1.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: cea46a9ab1329ecfbf4763452b0f8fc4b5e96ed281296fbbde39bcfed432c029
- evidence_id: E3
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/
  locator: Brumfield et al. 2020, Methods Table 1, footnote and corresponding Results
    paragraph
  summary: The authors explicitly classify separate 2014 CPER NEON soil samples as
    temperate grassland biome ENVO:01000193. Its broader grassland-biome class is
    established by the committed ontology relation in E2. Neither this sequencing
    study nor the hierarchy establishes the experimental treatment response.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: 8b3b84b27b993f316e2057f16b8aeb75ddab9db5c704640cb7526736724cd2b0
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2001GB001821
  locator: Pendall et al. 2003, Methods 2.1-2.5, paragraph 30, Table 4, Discussion
    4.2-4.3; original pages 8-9
  summary: Three elevated and three ambient CO2 chambers provide a field-treatment
    comparison. Table 4 reports higher estimated older-carbon respiratory loss under
    elevated CO2 in 1999. Isotope endmember assumptions, an unchambered comparator
    and possible chamber effects bound interpretation.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: 0e91dfd96340f53a19713b887650b798d49db8d4ba0fea2510b25b83e678c20d
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2001GB001821
  locator: Owner-specific regional and hierarchy assessment, reused primary experiment
    and original page images
  summary: The source assessment documents the primary temperate-biome classification
    and committed broader-class relation. It retains separate plot identities and
    coordinates, the old-carbon endpoint, and isotope and chamber limits; it does
    not infer climax status for individual patches or isolated mediators.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: df208af909c57520551c5d04b8987a7f3099d1e4c421178b6045211f86f04d16
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/grassland-biome-cper-projection-proof.json
  locator: Three native focused checks and all-concept comparison
  summary: Overlay and strict current/projected validation pass. Only causal_graphs
    changes for this owner; all 3217 other complete native concepts are unchanged.
    No maintained event or session history exists for the proposal.
  accessed_at: '2026-12-13T02:55:18.823638Z'
  support: supports
  snapshot_sha256: cd0e1795b2de092afad62bbada1c22c1b7598046a7c712f4135faf46d9979db6
assessments:
- assessment_id: A1
  area: identity
  topic: Broader biome identity and regional experiment setting
  outcome: supported
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The native owner retains its climax-community definition and broader terrestrial-biome
    and grassland-ecosystem parents. The separate CPER samples explicitly classified
    in the narrower temperate biome support the broader regional setting through the
    verified subclass row. The experiment treats plots in this setting. It neither
    treats the whole biome nor equates soil material, all grasslands or source isolation
    sites with the owner.
- assessment_id: A2
  area: graph
  topic: Treatment and isotope-estimated response
  outcome: supported
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E6
  summary: The habitat-context edge cites both the field experiment and the separate
    primary biome classification. The CO2 treatment increases the 1999 estimate of
    older-carbon respiratory loss relative to ambient chambers. Types distinguish
    experimental factor from measured environmental parameter. All edges have inspected
    primary evidence.
- assessment_id: A3
  area: evidence
  topic: Inference and experiment limits
  outcome: concern
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three chambers per level are the field replicates; repeated dates are not
    extra chambers. Random allocation is not specified in the inspected article. The
    isotope partition is not a complete heterotrophic/autotrophic separation; new
    rhizosphere carbon includes microbial respiration. The unchambered comparator
    and possible ambient-chamber substrate depletion limit extrapolation. No isolated
    moisture, substrate, nutrient or organism mediator is established.
- assessment_id: A4
  area: consistency
  topic: Source metadata and hierarchy
  outcome: supported
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Retain the ENVO definition, two parents and PREGO related synonyms. The
    attestation uses 138 TAXON units; 138 direct assertions is a distinct source count
    despite numeric equality. Ranks 1-24 are genome/isolate-channel associations at
    score 4, while rank 25 uses environmental samples at score 1.25349. The missing
    label for 1298859 remains an upstream blank. No source decision warrants REVIEWED
    status and no taxon becomes a causal actor.
- assessment_id: A5
  area: completeness
  topic: Scoped enrichment and residual coverage
  outcome: concern
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: One scoped soil response is proposed; it does not establish comprehensive
    grassland mechanisms. The native definition is present. External taxonomy and
    original sample-site support for the 25 associations remain unaudited, including
    one absent label. Maintained application, actual history, full acceptance and
    an applied follow-up remain necessary.
findings:
- finding_id: F1
  issue_key: envo-01000177-supported-cper-soil-carbon-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported CPER soil-carbon response is absent from the grassland-biome
    graph
  description: The maintained owner is graphless. The private three-node, two-edge
    proposal records the controlled CO2 contrast with its regional applicability and
    isotope-estimation limits. This goal-specific enrichment remains open until maintained
    application and acceptance.
  target_ids:
  - ENVO:01000177
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One separately scoped causal enrichment. An upstream blank
    taxon label and incomplete external audit do not justify an invented annotation
    repair or broader biome claim.
actions:
- action_id: R1
  description: Apply the bounded CPER graph after preceding curation is accepted and
    the proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve the definition, two parents, related synonyms, status, TAXON units, distinct
    association scores and taxa; retain the regional and hierarchy inference and measurement
    limits.
  - Save a scientifically assessed applied follow-up without claiming universal or
    comprehensive biome coverage.
limitations:
- Same-agent review of one selected experiment and one classification source; no independent
  scientific review or exhaustive biome mechanism survey.
- The primary classification applies to separate 2014 CPER samples in temperate grassland
  biome. The committed ontology places that class within grassland biome. Using this
  regional setting for the earlier experiment is a stated ecological and hierarchy
  inference; plots, dates and reported coordinates remain distinct. Manipulated patches
  are not asserted to be at climax succession.
- Pendall methods, selected results and discussion were read, with original pages
  8-9 inspected visually. Other PDF pages, section 3.2, raw data and the separately
  cited design article were not fully audited. Brumfield was read for classification
  and methods context, not its complete sequencing comparison.
- Three chambers per level; random allocation is not described in the inspected article.
  Old-carbon estimates depend on diffusion and isotope endmembers. Possible chamber
  effects and species phenology remain. No net carbon-stock loss or complete heterotrophic
  flux is inferred; modeled 2000 decomposition is not presented as observed.
- No moisture, priming, nitrogen, taxon, gene or enzyme causal mediator is inferred
  from correlations, model fitting, discussion or unexamined cited studies. The source
  taxon list remains an association list.
- No complete current taxonomy or original source-site audit was performed. Taxon
  1298859 has a blank raw label. The ENVO definition is present and preserved. Identity
  and hierarchy were checked against the committed slice, not a new ontology release.
- Reuse validated local primary originals. Both earlier catalog queries returned empty
  objects and PDF gets failed generically. Brumfield registration with the corrected
  fulltext kind also failed, so no successful catalog import or shared publication
  is claimed. The USDA-hosted AGU-copyrighted Pendall PDF remains local without upload.
  No acquisition or publication retry was performed for this owner.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1029/2001GB001821
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/
```
