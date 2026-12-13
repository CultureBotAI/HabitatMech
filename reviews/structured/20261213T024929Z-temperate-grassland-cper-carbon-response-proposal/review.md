# Temperate grassland biome: bounded CPER soil-carbon respiration response

- Review: 20261213T024929Z-temperate-grassland-cper-carbon-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T02:39:26.993543Z
- Finished UTC: 2026-12-13T02:49:29.159006Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native biome identity, hierarchy and PREGO metadata reproduce the committed inputs. A three-node proposal records one controlled CO2 treatment contrast and its isotope-estimated older-soil-carbon respiration endpoint. Primary evidence explicitly classifies other CPER soil samples in this biome; using that regional setting for the earlier experiment is a stated ecological inference. The proposal preserves this distinction and the measurement limitations. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole temperate grassland biome record, selected PREGO and ontology rows, primary regional classification and field experiment, and the complete native projection.

Selection: One remaining graphless terrestrial biome owner outside the original soil worklist and prior proposals.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000193 | data/habitats/terrestrial/temperate_grassland_biome.yaml | generated | temperate grassland biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000193 | Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-overlay-validation.log SHA256 846acfc3cedac653cd6265bd2fa9345b47d301bdecf0f4a9fc98bebd409b538b. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000193 | Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-current-validation.log SHA256 d364e3f0f8e86dcc1fef595eac6ad4aa87d34bd9571951a6dacf93bd6a068591. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000193 | Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-projection-validation.log SHA256 9dc6c2b4106fd97ee69ce472be49f80dafe9da0f6646afa908a40382b10bf0f1. |
| Maintained full acceptance | unavailable | True | ENVO:01000193 | The live frozen-base QC excludes this private proposal. Maintained application requires its own reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Biome setting and measured compartment

identity: supported. Targets: ENVO:01000193.

The owner remains the broad biome. Brumfield explicitly supplies this ENVO classification for CPER samples; Pendall independently places its experiment at CPER shortgrass steppe. The regional ecological inference is explicit. Different years, plots and reported coordinates remain distinct. Soil is the measured compartment, not a replacement habitat identity.

### Treatment and isotope-estimated response

graph: supported. Targets: ENVO:01000193.

The habitat-context edge cites both the field experiment and the separate primary biome classification. The CO2 treatment increases the 1999 estimate of older-carbon respiratory loss relative to ambient chambers. Types distinguish experimental factor from measured environmental parameter. All edges have inspected primary evidence.

### Inference and experiment limits

evidence: concern. Targets: ENVO:01000193.

Three chambers per level are the field replicates; repeated dates are not extra chambers. Random allocation is not specified in the inspected article. The isotope partition is not a complete heterotrophic/autotrophic separation; new rhizosphere carbon includes microbial respiration. The unchambered comparator and possible ambient-chamber substrate depletion limit extrapolation. No isolated moisture, substrate, nutrient or organism mediator is established.

### Source metadata and hierarchy

consistency: supported. Targets: ENVO:01000193.

Retain the three ontology parents and source synonyms. Preserve 2543 TAXON units separately from 2587 upstream direct assertions and 25 displayed associations. Missing labels for 36987 and 39946 remain truthful upstream blanks. No taxon is promoted into a causal actor, and no source-concept decision warrants REVIEWED status.

### Scoped enrichment and residual coverage

completeness: concern. Targets: ENVO:01000193.

The proposal addresses one supported soil response. The native definition remains absent and external taxonomy and original sampling-site support for all 25 associations have not been audited. Neither these gaps nor one graph establishes comprehensive biome coverage. Maintained application, history, full acceptance and applied follow-up remain necessary.

## Findings

### F1: A supported CPER soil-carbon response is absent from the biome graph

minor / open / confirmed; issue key: envo-01000193-supported-cper-soil-carbon-response-missing.

The maintained owner is graphless. The private three-node, two-edge proposal records the controlled CO2 contrast with its regional applicability and isotope-estimation limits. This goal-specific enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded CPER graph after preceding curation is accepted and the proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve status, hierarchy, synonym provenance, source units and taxa; retain regional inference and experiment/measurement limits.
- Save a scientifically assessed applied follow-up without claiming universal or comprehensive biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_grassland_biome.yaml; Entire generated record | supports | EXACT/SEEDED biome owner with three parents, ontology and PREGO synonyms, 2543 TAXON-unit attestation, 25 ranked taxon associations and one seed event; no graph or definition. |
| E2 | .temp/soil-causal-20261210/temperate-grassland-current-native-context.json; PATHS 794; PREGO habitat 23; taxa 8026-8050; ontology 7682/7698/9304/9324; subclass 5860-5862 | supports | All retained fields match the committed inputs. The two absent taxon labels are upstream blanks. The ontology definition is blank without label-only status. Exact owner decision/definition/correction rows and overlay are absent; hidden/ignored-inclusive review search returned exit 1. |
| E3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/; Brumfield et al. 2020, Methods Table 1, footnote and corresponding Results paragraph | supports | The authors explicitly classify the CPER NEON surface-soil samples as ENVO:01000193. These 2014 sequencing samples are separate from the earlier chamber experiment; the source establishes regional biome context, not the experimental response. |
| E4 | https://doi.org/10.1029/2001GB001821; Pendall et al. 2003, Methods 2.1-2.5, paragraph 30, Table 4, Discussion 4.2-4.3; original pages 8-9 | supports | Three elevated and three ambient CO2 chambers provide a field-treatment comparison. Table 4 reports higher estimated older-carbon respiratory loss under elevated CO2 in 1999. Isotope endmember assumptions, an unchambered comparator and possible chamber effects bound interpretation. |
| E5 | https://doi.org/10.1029/2001GB001821; Source applicability, measurement and limit assessment; original page images | supports | The assessment separates regional classification from plot identity, measured older-carbon loss from total heterotrophic flux, and the treatment contrast from proposed moisture or substrate mediators. It records the inherited climax-community definition without claiming climax status for manipulated patches. |
| E6 | .temp/soil-causal-20261210/temperate-grassland-cper-v2-projection-proof.json; Three native focused checks and all-concept comparison | supports | Overlay and strict current/projected validation pass. Only causal_graphs changes for this owner; all 3217 other complete native concepts are unchanged. No maintained event or session history exists for the proposal. |

## Limits And Additional Notes

- Same-agent review of one selected experiment and one classification source; no independent scientific review or exhaustive biome mechanism survey.
- The primary biome classification applies to separate 2014 NEON samples. Using the CPER regional setting for the older experiment is an ecological inference. Reported coordinates differ and are not silently corrected or equated. Manipulated patches are not asserted to have climax-succession status.
- Pendall methods, selected results and discussion were read, with original pages 8-9 inspected visually. Other PDF pages, section 3.2, raw data and the separately cited design article were not fully audited. Brumfield was read for classification and methods context, not its complete sequencing comparison.
- Three chambers per level; random allocation is not described in the inspected article. Old-carbon estimates depend on diffusion and isotope endmembers. Possible chamber effects and species phenology remain. No net carbon-stock loss or complete heterotrophic flux is inferred; modeled 2000 decomposition is not presented as observed.
- No moisture, priming, nitrogen, taxon, gene or enzyme causal mediator is inferred from correlations, model fitting, discussion or unexamined cited studies. The source taxon list remains an association list.
- No complete current taxonomy or original source-site audit was performed. Two raw taxon labels and the native ontology definition are blank. Grounding and hierarchy were checked against the committed ontology slice, not a new release.
- Both catalog lookups returned empty objects and PDF gets failed generically; this does not establish remote absence. The CC BY 4.0 classification XML and USDA-hosted copyrighted experiment PDF were validated locally. No successful shared publication is claimed; the copyrighted PDF is retained locally.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T024929Z-temperate-grassland-cper-carbon-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Temperate grassland biome: bounded CPER soil-carbon respiration response'
started_at: '2026-12-13T02:39:26.993543Z'
finished_at: '2026-12-13T02:49:29.159006Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the entire record, selected
    native rows, primary experiment and biome-classification evidence, original Tables
    3-4, and the complete private candidate and projection. No independent review.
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
  - path: data/habitats/terrestrial/temperate_grassland_biome.yaml
    sha256: ca2b41a485fd600f5b7192253b8a6e5fce016ed410921a41331b8fcdc058bc9d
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
- target_id: ENVO:01000193
  path: data/habitats/terrestrial/temperate_grassland_biome.yaml
  label: temperate grassland biome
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
    path: curation/causal_graphs/temperate_grassland_biome.yaml
    role: Proposed native causal overlay
summary: The native biome identity, hierarchy and PREGO metadata reproduce the committed
  inputs. A three-node proposal records one controlled CO2 treatment contrast and
  its isotope-estimated older-soil-carbon respiration endpoint. Primary evidence explicitly
  classifies other CPER soil samples in this biome; using that regional setting for
  the earlier experiment is a stated ecological inference. The proposal preserves
  this distinction and the measurement limitations. Maintained application and acceptance
  remain pending.
scope:
  description: Whole temperate grassland biome record, selected PREGO and ontology
    rows, primary regional classification and field experiment, and the complete native
    projection.
  selection: One remaining graphless terrestrial biome owner outside the original
    soil worklist and prior proposals.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000193
  exclusions:
  - target: Other biome owners, complete taxonomic auditing and universal climate
      responses
    reason: A named-site experiment supplies one soil response. The source taxon associations
      do not establish actors in this experiment, and this review does not generalize
      the response across all biome sites.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/temperate-grassland-cper-v2-candidate/temperate_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000193
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-overlay-validation.log
    SHA256 846acfc3cedac653cd6265bd2fa9345b47d301bdecf0f4a9fc98bebd409b538b.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/temperate_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000193
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-current-validation.log
    SHA256 d364e3f0f8e86dcc1fef595eac6ad4aa87d34bd9571951a6dacf93bd6a068591.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/temperate-grassland-cper-v2-projection/temperate_grassland_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000193
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-grassland-cper-v2-projection-validation.log
    SHA256 9dc6c2b4106fd97ee69ce472be49f80dafe9da0f6646afa908a40382b10bf0f1.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000193
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    requires its own reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_grassland_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED biome owner with three parents, ontology and PREGO synonyms,
    2543 TAXON-unit attestation, 25 ranked taxon associations and one seed event;
    no graph or definition.
  accessed_at: '2026-12-13T02:49:29.159006Z'
  support: supports
  snapshot_sha256: ca2b41a485fd600f5b7192253b8a6e5fce016ed410921a41331b8fcdc058bc9d
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/temperate-grassland-current-native-context.json
  locator: PATHS 794; PREGO habitat 23; taxa 8026-8050; ontology 7682/7698/9304/9324;
    subclass 5860-5862
  summary: All retained fields match the committed inputs. The two absent taxon labels
    are upstream blanks. The ontology definition is blank without label-only status.
    Exact owner decision/definition/correction rows and overlay are absent; hidden/ignored-inclusive
    review search returned exit 1.
  accessed_at: '2026-12-13T02:49:29.159006Z'
  support: supports
  snapshot_sha256: 6338dbceed137efb2dfae6a49eb8c5fc6ab8c0d546c8ae13ca857fc28c6b8b7f
- evidence_id: E3
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/
  locator: Brumfield et al. 2020, Methods Table 1, footnote and corresponding Results
    paragraph
  summary: The authors explicitly classify the CPER NEON surface-soil samples as ENVO:01000193.
    These 2014 sequencing samples are separate from the earlier chamber experiment;
    the source establishes regional biome context, not the experimental response.
  accessed_at: '2026-12-13T02:49:29.159006Z'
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
  accessed_at: '2026-12-13T02:49:29.159006Z'
  support: supports
  snapshot_sha256: 0e91dfd96340f53a19713b887650b798d49db8d4ba0fea2510b25b83e678c20d
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2001GB001821
  locator: Source applicability, measurement and limit assessment; original page images
  summary: The assessment separates regional classification from plot identity, measured
    older-carbon loss from total heterotrophic flux, and the treatment contrast from
    proposed moisture or substrate mediators. It records the inherited climax-community
    definition without claiming climax status for manipulated patches.
  accessed_at: '2026-12-13T02:49:29.159006Z'
  support: supports
  snapshot_sha256: 5fbee7b77893e340553ee0b42a30a879095c665e3ca30f8b0216161a79b5c239
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/temperate-grassland-cper-v2-projection-proof.json
  locator: Three native focused checks and all-concept comparison
  summary: Overlay and strict current/projected validation pass. Only causal_graphs
    changes for this owner; all 3217 other complete native concepts are unchanged.
    No maintained event or session history exists for the proposal.
  accessed_at: '2026-12-13T02:49:29.159006Z'
  support: supports
  snapshot_sha256: 8418d2de76751ba111254a3d2318328ef39c1a4cc06177950ce1bf6f36b8e38b
assessments:
- assessment_id: A1
  area: identity
  topic: Biome setting and measured compartment
  outcome: supported
  target_ids:
  - ENVO:01000193
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The owner remains the broad biome. Brumfield explicitly supplies this ENVO
    classification for CPER samples; Pendall independently places its experiment at
    CPER shortgrass steppe. The regional ecological inference is explicit. Different
    years, plots and reported coordinates remain distinct. Soil is the measured compartment,
    not a replacement habitat identity.
- assessment_id: A2
  area: graph
  topic: Treatment and isotope-estimated response
  outcome: supported
  target_ids:
  - ENVO:01000193
  evidence_ids:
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
  - ENVO:01000193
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
  - ENVO:01000193
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Retain the three ontology parents and source synonyms. Preserve 2543 TAXON
    units separately from 2587 upstream direct assertions and 25 displayed associations.
    Missing labels for 36987 and 39946 remain truthful upstream blanks. No taxon is
    promoted into a causal actor, and no source-concept decision warrants REVIEWED
    status.
- assessment_id: A5
  area: completeness
  topic: Scoped enrichment and residual coverage
  outcome: concern
  target_ids:
  - ENVO:01000193
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The proposal addresses one supported soil response. The native definition
    remains absent and external taxonomy and original sampling-site support for all
    25 associations have not been audited. Neither these gaps nor one graph establishes
    comprehensive biome coverage. Maintained application, history, full acceptance
    and applied follow-up remain necessary.
findings:
- finding_id: F1
  issue_key: envo-01000193-supported-cper-soil-carbon-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported CPER soil-carbon response is absent from the biome graph
  description: The maintained owner is graphless. The private three-node, two-edge
    proposal records the controlled CO2 contrast with its regional applicability and
    isotope-estimation limits. This goal-specific enrichment remains open until maintained
    application and acceptance.
  target_ids:
  - ENVO:01000193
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
    path: curation/causal_graphs/temperate_grassland_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded causal enrichment; upstream blanks and incomplete
    external taxonomy do not justify inventing a definition, taxon label or annotation
    repair.
actions:
- action_id: R1
  description: Apply the bounded CPER graph after preceding curation is accepted and
    the proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000193
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_grassland_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve status, hierarchy, synonym provenance, source units and taxa; retain
    regional inference and experiment/measurement limits.
  - Save a scientifically assessed applied follow-up without claiming universal or
    comprehensive biome coverage.
limitations:
- Same-agent review of one selected experiment and one classification source; no independent
  scientific review or exhaustive biome mechanism survey.
- The primary biome classification applies to separate 2014 NEON samples. Using the
  CPER regional setting for the older experiment is an ecological inference. Reported
  coordinates differ and are not silently corrected or equated. Manipulated patches
  are not asserted to have climax-succession status.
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
- No complete current taxonomy or original source-site audit was performed. Two raw
  taxon labels and the native ontology definition are blank. Grounding and hierarchy
  were checked against the committed ontology slice, not a new release.
- Both catalog lookups returned empty objects and PDF gets failed generically; this
  does not establish remote absence. The CC BY 4.0 classification XML and USDA-hosted
  copyrighted experiment PDF were validated locally. No successful shared publication
  is claimed; the copyrighted PDF is retained locally.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1029/2001GB001821
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7018008/
```
