# Mangrove biome: maternal-cohort planting and soil bacterial composition

- Review: 20261213T043521Z-mangrove-maternal-cohort-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T04:25:37.617718Z
- Finished UTC: 2026-12-13T04:35:21.249473Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native mangrove identity and source metadata reproduce the committed inputs. A four-node proposal represents assigned Rhizophora maternal cohorts and the sampled soil bacterial community fingerprint. The reported omnibus response remains bounded by cohort proxies, selective plot recovery and sequential post-treatment adjustment. Maintained application and acceptance are pending.

## Scope And Provenance

Whole mangrove biome owner, exact native rows, Craig 2020 field comparison and separate graph projection.

Selection: Graphless mangrove biome with a primary field planting intervention measuring soil bacterial composition.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000181 | data/habitats/terrestrial/mangrove_biome.yaml | generated | mangrove biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000181 | Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-overlay-validation.log SHA256 16e0b30008f0b17a97385058593cda20e70a9312aff83a8fc5534009b2941e84. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000181 | Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-current-validation.log SHA256 31e35f175dfba9cff6f5e293c9bd592a29ed15db06e3b340ca00f97b49ac1e51. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000181 | Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-projection-validation.log SHA256 a38b72c0b632b5f63640cc7845894f2d6c7e3db5d0ccbb3b376ada9ba6549cdd. |
| Maintained full acceptance | unavailable | True | ENVO:01000181 | The live frozen-base QC excludes this private proposal. Maintained application requires reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Mangrove biome and sampled soil compartment

identity: supported. Targets: ENVO:01000181.

The experiment uses Rhizophora mangle in a tidal mangrove impoundment beside red-mangrove-dominated vegetation. Kew places Rhizophora in the Rhizophoraceae named in the native definition. Sandy soil is a biome compartment; fine sediment and permanent anoxia are not absolute definition requirements. The existing Avicennia study is not automatically extended across the definition family boundary.

### Maternal-cohort treatment and community fingerprint

graph: supported. Targets: ENVO:01000181.

Three cited edges connect biome to studied bulk soil, soil to planting comparison, and assigned single maternal cohort to bacterial community composition. The supported endpoint is an omnibus presence/absence T-RFLP fingerprint response, typed COMMUNITY. It does not establish individual pairwise differences, named bacterial taxa, activity or species-level richness.

### Experimental assignment and inferential limits

evidence: concern. Targets: ENVO:01000181.

Stratified random planting supports a bounded treatment interpretation, but only 24 identifiable monoculture plots were sampled after almost five years. Maternal cohorts are at-least-half-sibling proxies, not clones or verified genotypes. Post-treatment environmental covariates and remaining tree counts precede the nested cohort term in the sequential PERMANOVA. R2 is model-specific, and genetic, maternal-provisioning and inherited-microbe effects are not isolated. No complete-trial or raw-data reanalysis is claimed.

### Native identity, source units and taxon association

consistency: supported. Targets: ENVO:01000181.

The proposal preserves native definition, EXACT/SEEDED status, terrestrial biome parent, two PREGO synonyms and one taxon association at score 3 with annotated-genomes/isolates provenance. One TAXON and one direct assertion are not summed. The retained Marisediminitalea association is not made a causal mediator; current taxonomy and the original isolate sample were not comprehensively re-audited.

### Bounded enrichment and unmeasured mechanisms

completeness: concern. Targets: ENVO:01000181.

The maintained owner lacks this supported local example. The study does not isolate nitrogen mediation, root oxygen transport, exudates, litter or carbon/nutrient cycling. Diversity-treatment and richness tests do not justify positive effects. Mudflat comparisons do not establish a randomized tree-presence intervention. Canonical saving, maintained application and full acceptance remain pending.

## Findings

### F1: Supported maternal-cohort response is absent from the mangrove biome graph

minor / open / confirmed; issue key: envo-01000181-supported-maternal-cohort-response-missing.

The native owner is graphless. A private four-node, three-edge candidate represents a randomized planting comparison and its bounded soil community fingerprint response. Enrichment remains open until native application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped mangrove planting graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual agent identity and checks.
- Inspect native canary and complete generated diff; pass validation, reproduction, rendering and full QC.
- Preserve maternal-cohort proxy, sampled-plot selection, sequential-model limits and COMMUNITY endpoint.
- Save an assessed applied follow-up; private projection or graph presence alone does not resolve the finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mangrove_biome.yaml; Entire native mangrove biome | supports | EXACT/SEEDED, Rhizophoraceae-based definition, terrestrial biome parent, two PREGO related synonyms, one TAXON assertion and one Marisediminitalea aggregata association; no graph. |
| E2 | .temp/soil-causal-20261210/mangrove-biome-current-native-context.json; PATHS 792; PREGO 718 and taxa 8000; ontology 7030/7686; subclass 5836 | supports | Selected native rows reproduce the record. The one direct assertion is a separate unit from the one TAXON assertion. Hidden- and ignored-inclusive review searches have nine matching bundles; every target list was checked and none targets this owner. |
| E3 | https://doi.org/10.1002/ece3.6989; Craig et al. 2020, Methods 2.1-2.5, Results 3.1-3.2, original Tables 1-3 and Discussion | supports | The selected comparison uses 24 single-maternal-cohort plots, three per cohort. Table 2 reports the nested maternal-cohort composition term with pseudo-F 1.641, df 6, residual df 11, R2 0.345 and P=0.031. Neither mothers nor propagules were genotyped. |
| E4 | .temp/soil-causal-20261210/mangrove-biome-craig2020-source-reading.json; Whole-owner and primary-source reading; selected-source import verification | supports | Records habitat applicability, experimental units, sequential analysis, selective recovery, calendar inconsistency and excluded mechanisms. The selected CC BY XML is durably imported with publication pending; no shared availability is asserted. |
| E5 | .temp/soil-causal-20261210/mangrove-biome-craig2020-projection-proof.json; Native focused validation and complete concept comparison | supports | Only causal_graphs changes. The other 3217 complete concepts remain equal. Three focused native checks pass; no maintained curation event or session history has been written. |
| E6 | https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:30061148-2; Kew Plants of the World Online accepted name and family classification | supports | Accepted Rhizophora mangle L., family Rhizophoraceae, read directly in Kew classification. |
| E7 | https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:861125-1; Kew Plants of the World Online accepted name and family classification | supports | Accepted Avicennia germinans (L.) L., family Acanthaceae. The existing Craig 2021 incubation source is not automatically extended to a biome definition naming Rhizophoraceae. |

## Limits And Additional Notes

- Same-agent scientific assessment; no independent review or exhaustive mangrove-mechanism survey.
- Read the native record, every selected native row and all nine matching review target lists. Read primary title, abstract, Introduction, complete Methods, Results and Tables 1-3, and Discussion. Original figure images, supplement S1 and raw data were not inspected; no visual NMDS or figure-derived claim is made.
- Neither mothers nor propagules were genotyped. The treatment is assigned maternal cohort, encompassing potential genetic and other maternal effects; individual causal mechanisms are not separated.
- Only visible-tag plots were sampled after almost five years. The selected comparison has 24 monoculture plots, three per cohort; six pooled soil cores, duplicate PCRs and fragment bins are not extra field replicates. No pre-planting bacterial baseline or full intention-to-treat analysis is available.
- Sequential adjustment includes post-treatment environmental measures and remaining tree counts before origin site and nested cohort. The R2 and P value describe the reported fitted model, not an isolated genetic causal fraction. Non-significant group dispersion is not proof of identical variance.
- Methods calls June 2016 one month before soil sampling, but the sampling section explicitly says August 2016. Preserve the named August sampling month and retain this source inconsistency rather than inventing a correction.
- T-RFLP presence/absence profiles do not identify named bacteria or measure absolute abundance, metabolism or species-level richness. The soil is bulk soil among prop roots, not a rhizosphere-only sample.
- No positive diversity-treatment effect, nitrogen mediation, root-exudate/oxygen mechanism, field carbon storage or nutrient-cycling response is inferred. Mudflat controls were outside the randomized planted comparisons.
- The native Marisediminitalea association remains source-attributed. Whole current taxonomy and original-isolate provenance were not comprehensively re-audited.
- The selected original CC BY XML was validated and durably imported. Ingest exited 2 with publication-failed status; local bytes and receipt were verified. Publication is pending and was not retried.
- Private proposal only. Canonical save, maintained event/history and graph, generated artifacts, commit and full acceptance are pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T043521Z-mangrove-maternal-cohort-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mangrove biome: maternal-cohort planting and soil bacterial composition'
started_at: '2026-12-13T04:25:37.617718Z'
finished_at: '2026-12-13T04:35:21.249473Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the whole owner, native inputs,
    original experimental design and Tables 1-3, candidate and native projection.
    No independent scientific review.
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
  - path: data/habitats/terrestrial/mangrove_biome.yaml
    sha256: 2bfd4e57d55dc2a46370c854e8cfd45dcf529609798e5c01730659f699f3f2d6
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
- target_id: ENVO:01000181
  path: data/habitats/terrestrial/mangrove_biome.yaml
  label: mangrove biome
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
    path: curation/causal_graphs/mangrove_biome.yaml
    role: Proposed native causal overlay
summary: The native mangrove identity and source metadata reproduce the committed
  inputs. A four-node proposal represents assigned Rhizophora maternal cohorts and
  the sampled soil bacterial community fingerprint. The reported omnibus response
  remains bounded by cohort proxies, selective plot recovery and sequential post-treatment
  adjustment. Maintained application and acceptance are pending.
scope:
  description: Whole mangrove biome owner, exact native rows, Craig 2020 field comparison
    and separate graph projection.
  selection: Graphless mangrove biome with a primary field planting intervention measuring
    soil bacterial composition.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000181
  exclusions:
  - target: Other owners, comprehensive taxonomy and all mangrove mechanisms
    reason: One local planting example does not establish universal mangrove responses
      or molecular mediation.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/mangrove-biome-craig2020-candidate/mangrove_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000181
  summary: Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-overlay-validation.log
    SHA256 16e0b30008f0b17a97385058593cda20e70a9312aff83a8fc5534009b2941e84.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/mangrove_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000181
  summary: Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-current-validation.log
    SHA256 31e35f175dfba9cff6f5e293c9bd592a29ed15db06e3b340ca00f97b49ac1e51.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/mangrove-biome-craig2020-projection/mangrove_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000181
  summary: Actual exit 0; log .temp/soil-causal-20261210/mangrove-biome-craig2020-projection-validation.log
    SHA256 a38b72c0b632b5f63640cc7845894f2d6c7e3db5d0ccbb3b376ada9ba6549cdd.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000181
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    requires reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mangrove_biome.yaml
  locator: Entire native mangrove biome
  summary: EXACT/SEEDED, Rhizophoraceae-based definition, terrestrial biome parent,
    two PREGO related synonyms, one TAXON assertion and one Marisediminitalea aggregata
    association; no graph.
  accessed_at: '2026-12-13T04:35:21.249473Z'
  support: supports
  snapshot_sha256: 2bfd4e57d55dc2a46370c854e8cfd45dcf529609798e5c01730659f699f3f2d6
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/mangrove-biome-current-native-context.json
  locator: PATHS 792; PREGO 718 and taxa 8000; ontology 7030/7686; subclass 5836
  summary: Selected native rows reproduce the record. The one direct assertion is
    a separate unit from the one TAXON assertion. Hidden- and ignored-inclusive review
    searches have nine matching bundles; every target list was checked and none targets
    this owner.
  accessed_at: '2026-12-13T04:35:21.249473Z'
  support: supports
  snapshot_sha256: 34198cd0e177ee67c21603b926e5338a2c2f0050865dae7446541356458f5bdd
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.6989
  locator: Craig et al. 2020, Methods 2.1-2.5, Results 3.1-3.2, original Tables 1-3
    and Discussion
  summary: The selected comparison uses 24 single-maternal-cohort plots, three per
    cohort. Table 2 reports the nested maternal-cohort composition term with pseudo-F
    1.641, df 6, residual df 11, R2 0.345 and P=0.031. Neither mothers nor propagules
    were genotyped.
  accessed_at: '2026-12-13T04:35:21.249473Z'
  support: supports
  snapshot_sha256: 50409f645bdef3ac1836cb1282faf0000b51de868b4fd7525f07ecbe677d30e7
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/mangrove-biome-craig2020-source-reading.json
  locator: Whole-owner and primary-source reading; selected-source import verification
  summary: Records habitat applicability, experimental units, sequential analysis,
    selective recovery, calendar inconsistency and excluded mechanisms. The selected
    CC BY XML is durably imported with publication pending; no shared availability
    is asserted.
  accessed_at: '2026-12-13T04:35:21.249473Z'
  support: supports
  snapshot_sha256: ea5811a11653671b9661db113df46bc8f996ca5e931275a271e3b38737fa63f4
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/mangrove-biome-craig2020-projection-proof.json
  locator: Native focused validation and complete concept comparison
  summary: Only causal_graphs changes. The other 3217 complete concepts remain equal.
    Three focused native checks pass; no maintained curation event or session history
    has been written.
  accessed_at: '2026-12-13T04:35:21.249473Z'
  support: supports
  snapshot_sha256: d78325cfc842aae9aaf9d63f2f281138efcd9ddca3218664dd1b6df477482247
- evidence_id: E6
  kind: primary_source
  reference: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:30061148-2
  locator: Kew Plants of the World Online accepted name and family classification
  summary: Accepted Rhizophora mangle L., family Rhizophoraceae, read directly in
    Kew classification.
  accessed_at: '2026-12-13T04:33:08.808536Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:861125-1
  locator: Kew Plants of the World Online accepted name and family classification
  summary: Accepted Avicennia germinans (L.) L., family Acanthaceae. The existing
    Craig 2021 incubation source is not automatically extended to a biome definition
    naming Rhizophoraceae.
  accessed_at: '2026-12-13T04:33:08.808536Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Mangrove biome and sampled soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  summary: The experiment uses Rhizophora mangle in a tidal mangrove impoundment beside
    red-mangrove-dominated vegetation. Kew places Rhizophora in the Rhizophoraceae
    named in the native definition. Sandy soil is a biome compartment; fine sediment
    and permanent anoxia are not absolute definition requirements. The existing Avicennia
    study is not automatically extended across the definition family boundary.
- assessment_id: A2
  area: graph
  topic: Maternal-cohort treatment and community fingerprint
  outcome: supported
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three cited edges connect biome to studied bulk soil, soil to planting
    comparison, and assigned single maternal cohort to bacterial community composition.
    The supported endpoint is an omnibus presence/absence T-RFLP fingerprint response,
    typed COMMUNITY. It does not establish individual pairwise differences, named
    bacterial taxa, activity or species-level richness.
- assessment_id: A3
  area: evidence
  topic: Experimental assignment and inferential limits
  outcome: concern
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E3
  - E4
  summary: Stratified random planting supports a bounded treatment interpretation,
    but only 24 identifiable monoculture plots were sampled after almost five years.
    Maternal cohorts are at-least-half-sibling proxies, not clones or verified genotypes.
    Post-treatment environmental covariates and remaining tree counts precede the
    nested cohort term in the sequential PERMANOVA. R2 is model-specific, and genetic,
    maternal-provisioning and inherited-microbe effects are not isolated. No complete-trial
    or raw-data reanalysis is claimed.
- assessment_id: A4
  area: consistency
  topic: Native identity, source units and taxon association
  outcome: supported
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The proposal preserves native definition, EXACT/SEEDED status, terrestrial
    biome parent, two PREGO synonyms and one taxon association at score 3 with annotated-genomes/isolates
    provenance. One TAXON and one direct assertion are not summed. The retained Marisediminitalea
    association is not made a causal mediator; current taxonomy and the original isolate
    sample were not comprehensively re-audited.
- assessment_id: A5
  area: completeness
  topic: Bounded enrichment and unmeasured mechanisms
  outcome: concern
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: The maintained owner lacks this supported local example. The study does
    not isolate nitrogen mediation, root oxygen transport, exudates, litter or carbon/nutrient
    cycling. Diversity-treatment and richness tests do not justify positive effects.
    Mudflat comparisons do not establish a randomized tree-presence intervention.
    Canonical saving, maintained application and full acceptance remain pending.
findings:
- finding_id: F1
  issue_key: envo-01000181-supported-maternal-cohort-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported maternal-cohort response is absent from the mangrove biome graph
  description: The native owner is graphless. A private four-node, three-edge candidate
    represents a randomized planting comparison and its bounded soil community fingerprint
    response. Enrichment remains open until native application and acceptance.
  target_ids:
  - ENVO:01000181
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment; no isolated genetic, molecular or
    biogeochemical mechanism is established.
actions:
- action_id: R1
  description: Apply the scoped mangrove planting graph after preceding curation is
    accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with actual
    agent identity and checks.
  - Inspect native canary and complete generated diff; pass validation, reproduction,
    rendering and full QC.
  - Preserve maternal-cohort proxy, sampled-plot selection, sequential-model limits
    and COMMUNITY endpoint.
  - Save an assessed applied follow-up; private projection or graph presence alone
    does not resolve the finding.
limitations:
- Same-agent scientific assessment; no independent review or exhaustive mangrove-mechanism
  survey.
- Read the native record, every selected native row and all nine matching review target
  lists. Read primary title, abstract, Introduction, complete Methods, Results and
  Tables 1-3, and Discussion. Original figure images, supplement S1 and raw data were
  not inspected; no visual NMDS or figure-derived claim is made.
- Neither mothers nor propagules were genotyped. The treatment is assigned maternal
  cohort, encompassing potential genetic and other maternal effects; individual causal
  mechanisms are not separated.
- Only visible-tag plots were sampled after almost five years. The selected comparison
  has 24 monoculture plots, three per cohort; six pooled soil cores, duplicate PCRs
  and fragment bins are not extra field replicates. No pre-planting bacterial baseline
  or full intention-to-treat analysis is available.
- Sequential adjustment includes post-treatment environmental measures and remaining
  tree counts before origin site and nested cohort. The R2 and P value describe the
  reported fitted model, not an isolated genetic causal fraction. Non-significant
  group dispersion is not proof of identical variance.
- Methods calls June 2016 one month before soil sampling, but the sampling section
  explicitly says August 2016. Preserve the named August sampling month and retain
  this source inconsistency rather than inventing a correction.
- T-RFLP presence/absence profiles do not identify named bacteria or measure absolute
  abundance, metabolism or species-level richness. The soil is bulk soil among prop
  roots, not a rhizosphere-only sample.
- No positive diversity-treatment effect, nitrogen mediation, root-exudate/oxygen
  mechanism, field carbon storage or nutrient-cycling response is inferred. Mudflat
  controls were outside the randomized planted comparisons.
- The native Marisediminitalea association remains source-attributed. Whole current
  taxonomy and original-isolate provenance were not comprehensively re-audited.
- The selected original CC BY XML was validated and durably imported. Ingest exited
  2 with publication-failed status; local bytes and receipt were verified. Publication
  is pending and was not retried.
- Private proposal only. Canonical save, maintained event/history and graph, generated
  artifacts, commit and full acceptance are pending.
links:
- https://doi.org/10.1002/ece3.6989
```
