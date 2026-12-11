# Palsa mineral soil: iron-assay evidence and citation audit

- Review: 20261211T012312Z-palsa-mineral-soil-iron-assay-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T01:23:12Z
- Finished UTC: 2026-12-11T01:23:12Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two private graphs contain four scoped edges for a chemical carbon-extraction assay and an iron-reduction enrichment assay using palsa mineral soil. Both inherited citation identifiers resolve to unrelated publications. Experimental replication, operational endpoints and the active-layer sampling limit remain explicit; field thaw causation and wider pathways remain unestablished.

## Scope And Provenance

Whole palsa mineral soil core record, native source routes, six graph-local candidate nodes and four edges.

Selection: Next soil-priority target lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 90a94e0a3d11b5df845cbfae7daa8f2aed2a2aa1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.d732aac660 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.d732aac660 | One private overlay with two graphs, six graph-local nodes and four edges validates. An initial invalid node type was corrected to the native CHEMICAL value before this assessment. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.d732aac660 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| Original selected figure inspection | passed | True | habitatmech:GOLD.d732aac660 | Original PDF Figures 2 and 4 and the article license were rendered and visually read. The main text and Methods were read through the primary article extraction; supplementary tables were unavailable. |

## Scientific And Domain Assessments

### Palsa mineral material and landform context

identity: supported. Targets: habitatmech:GOLD.d732aac660.

Retain the source mint, definition, soil parent, absent exact synonym, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers the sole source concept. REPLACE excludes the palsa landform as a broader material. The selected study samples the seasonally thawed mineral horizon below peat, not ice-rich frozen bottom material.

### Unrelated citation pair in two notes

evidence: concern. Targets: habitatmech:GOLD.d732aac660.

The stored PMID and DOI identify unrelated alloy and human-genetics publications. Replace only these two note occurrences with the inspected Patzner palsa-soil study; preserve all other table cells.

### Separate chemical extraction and enrichment endpoints

graph: supported. Targets: habitatmech:GOLD.d732aac660.

Two context edges and two assay-response edges preserve the distinct interventions. Chemical carbon release is blank- and control-corrected; enrichment positives are visual reduced-iron endpoints with uninoculated medium controls. The graphs do not connect the chemical assay directly to microbial field activity.

### Replication, numerical ambiguity and field mechanisms

completeness: unknown. Targets: habitatmech:GOLD.d732aac660.

Analytical duplicates and seven culture wells are not independent field sites. The main-text mineral-carbon percentage and concentration ranges require supplementary clarification, so no exact percentage is encoded. A sterile-soil-inoculum control was not reported. Mineral-horizon Fe-reducer abundance did not increase across thaw stages; the fen isolate and transition-zone images are excluded from target-specific mechanistic claims.

## Findings

### F1: Palsa mineral soil notes cite unrelated papers

major / open / confirmed; issue key: gold-d732aac660-unrelated-citation-pair.

Both maintained notes cite a PMID for surface-alloy spectroscopy and a DOI for a human-genetics paper. Neither supports the habitat definition, and the identifiers are not a matched bibliographic pair.

## Recommended Actions And Acceptance Checks

### A1

Apply the two scoped palsa-mineral assay graphs and replace the two selected citation notes with the verified Patzner study.

- Preserve unrelated cells and generated fields except mechanisms and derived curation history.
- Append native history and inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence, graph/history and site checks.
- Save an applied follow-up linked to this finding; do not claim whole-corpus completion or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil_core.yaml; Whole target; decision 1210, term 402, source-label exclusion 187, PATHS 2880, raw GOLD 1671 and native parent routes | supports | One GOLD source path denotes mineral soil below a palsa peat cap. REPLACE keeps soil as the broader material instead of the palsa frost-heave landform. Zero vocabulary organism counts remain omitted. Independent context records 23 BioSamples and one study, Gs0129143, with broad terrestrial biome, local palsa and medium permafrost triad assignments. These counts and triad roles do not supply a habitat identity or summed assertion count. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/24614055/; Exact Valency PubMed record | supports | The stored PMID identifies the Ge/Pt surface-alloy spectroscopy paper by Matsumoto and colleagues, with DOI 10.1088/0953-8984/26/13/135002, not a palsa-soil publication. |
| E3 | https://api.crossref.org/works/10.1038/nature13005; Exact DOI metadata | supports | The stored DOI identifies the human-transcription epistasis paper by Hemani and colleagues; its current Crossref title includes the retracted-article designation. It is unrelated to the habitat claim and does not match the stored PMID. |
| E4 | https://doi.org/10.1038/s41467-020-20102-6; Patzner et al. 2020; main text and Methods through MPN counts; original Figure 2b, Figure 4a/b and license on PDF pages 4, 6 and 11 | supports | The palsa mineral horizon yields positive control-corrected carbon in the chemical extraction and positive growth-dependent iron-reduction enrichment endpoints. The mineral-horizon Fe-reducer estimate does not increase across the thaw stages. Strong nanoscale Fe-C colocalization is shown only for the transition zone. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2448; OPEN-state issue body read back | supports | Issue 2448 records the two unrelated citation-note occurrences and a scoped replacement with the inspected Patzner study. |

## Limits And Additional Notes

- Separate same-agent adversarial scientific assessment, not independent peer review. The candidates remain private and do not yet increase maintained coverage.
- Selected Palsa A material was collected in July 2018 at Stordalen mire and processed within three to four days. The active-layer core was compacted during sampling, so plotted depths do not exactly reproduce in situ depths. Ice-rich bottom material was excluded. Other field cores and storage treatments are described in the paper but are not combined into independent replication of these selected assay edges.
- The chemical assay uses dried soil, a strong reductant and citrate at laboratory ionic strength. Duplicate extractions are analytical replicates. The measured carbon pool is operationally defined by citrate-blank and sodium-chloride/bicarbonate corrections; it is not a direct microbial decomposition flux, carbon residence time or field greenhouse-gas emission.
- The main text gives 18.7–20.1 percent of total organic carbon for the mineral horizon but lists one extracted-carbon concentration against two total-carbon concentrations. Without Supplementary Table 1, those numerical ranges are not independently reconciled. Figure 4a directly supports positive corrected carbon release in both mineral intervals; no numerical fraction is included in the candidate.
- Most-probable-number cultures used supplied acetate, lactate and ferrihydrite, seven wells per dilution, an uninoculated medium control and eight weeks of anoxic incubation at 20 degrees Celsius. Positive wells were scored visually for black reduced-iron minerals. This culture-defined estimate is not a total microbial abundance, named enzyme, in situ rate or proof excluding all abiotic carryover from the soil inoculum.
- The paper reports no difference in mineral-horizon Fe(III)-reducer abundance across palsa, bog and fen. Strong nanoscale Fe-C association is restricted to the transition zone, and the Cupriavidus-like isolate came from the fen. Neither finding is transferred to palsa mineral soil.
- The spatial thaw gradient is a space-for-time comparison, with hydrology, vegetation and chemistry changing together. It is not a randomized thaw manipulation. The selected assay graphs do not assert thaw-driven microbial carbon release or greenhouse-gas pathways.
- Main text, Results and Methods through MPN counts were read from the primary article extraction; original PDF identity, selected figures and license were inspected. Supplementary and peer-review files were not assessed. The publisher supplement host failed DNS resolution and the PMC supplement request returned an HTML browser challenge, preserved as HTML. No challenge was bypassed and no failed payload was treated as a PDF.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research trees found only frozen inventory/worklist entries for this exact target. No candidate DOI or graph-prefix match was found in the named maintained overlay/native-review/research trees. No palsa/mineral-soil-core parameter rows were found in the named parameter table. These bounded searches do not establish repository-wide or literature-wide absence.
- The shared DOI catalog returned an empty result and get failed through the configured transport. The original PDF was then obtained from Nature, validated and registered under its explicit CC BY 4.0 license. Its local object and receipt are verified durable with Drive publication pending, exit 2; it is not reported shared. The first public metadata import failed provenance validation because an MCP paper_id argument was placed in the HTTP-parameter field. Read-only inspection of the installed validator identified the allowed parameter names; the empty post-failure catalog confirmed no import. A correction describes the MCP acquisition without inventing HTTP request details and preserves the original response bytes. Both metadata imports remain unverified at this assessment.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit 90a94e0a3d11b5df845cbfae7daa8f2aed2a2aa1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T012312Z-palsa-mineral-soil-iron-assay-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Palsa mineral soil: iron-assay evidence and citation audit'
started_at: '2026-12-11T01:23:12Z'
finished_at: '2026-12-11T01:23:12Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Two private graphs contain four scoped edges for a chemical carbon-extraction
  assay and an iron-reduction enrichment assay using palsa mineral soil. Both inherited
  citation identifiers resolve to unrelated publications. Experimental replication,
  operational endpoints and the active-layer sampling limit remain explicit; field
  thaw causation and wider pathways remain unestablished.
source:
  git_revision: 90a94e0a3d11b5df845cbfae7daa8f2aed2a2aa1
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 068d674252287a4e7075582c5f5c63f4c2ab7f9f1a85e84c62c768b56a95e052
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: f48f5fd973d1b02b4d3c27a75587a5b159576de7087695e3f0e78bafbe6f4fee
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: 38e4b4452556936b668c2c3326fcdfbb1e4deef295bac69de0212437abb384f4
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  label: palsa mineral soil core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole palsa mineral soil core record, native source routes, six graph-local
    candidate nodes and four edges.
  selection: Next soil-priority target lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
  exclusions:
  - target: Organic and transition horizons, fen isolate, field thaw and greenhouse-gas
      pathways
    reason: The selected graphs concern assays of palsa mineral material. The spatial
      thaw gradient, transition-zone images and fen isolate do not establish those
      mechanisms for this target.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/mineral_soil_core.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/palsa-mineral-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: One private overlay with two graphs, six graph-local nodes and four edges
    validates. An initial invalid node type was corrected to the native CHEMICAL value
    before this assessment.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C4
  name: Original selected figure inspection
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: Original PDF Figures 2 and 4 and the article license were rendered and
    visually read. The main text and Methods were read through the primary article
    extraction; supplementary tables were unavailable.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil_core.yaml
  locator: Whole target; decision 1210, term 402, source-label exclusion 187, PATHS
    2880, raw GOLD 1671 and native parent routes
  summary: One GOLD source path denotes mineral soil below a palsa peat cap. REPLACE
    keeps soil as the broader material instead of the palsa frost-heave landform.
    Zero vocabulary organism counts remain omitted. Independent context records 23
    BioSamples and one study, Gs0129143, with broad terrestrial biome, local palsa
    and medium permafrost triad assignments. These counts and triad roles do not supply
    a habitat identity or summed assertion count.
  accessed_at: '2026-12-11T01:23:12Z'
  support: supports
  snapshot_sha256: 1c83016a1ff4a93d747c36017c31e5856cb8ba00359f4003a6496fd730bd0e1b
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/24614055/
  locator: Exact Valency PubMed record
  summary: The stored PMID identifies the Ge/Pt surface-alloy spectroscopy paper by
    Matsumoto and colleagues, with DOI 10.1088/0953-8984/26/13/135002, not a palsa-soil
    publication.
  accessed_at: '2026-12-11T01:23:12Z'
  support: supports
  snapshot_sha256: 14393c0633c9f54e66922d00531c3418cf16582bc798e11a35d3cfaf56eb5a7e
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1038/nature13005
  locator: Exact DOI metadata
  summary: The stored DOI identifies the human-transcription epistasis paper by Hemani
    and colleagues; its current Crossref title includes the retracted-article designation.
    It is unrelated to the habitat claim and does not match the stored PMID.
  accessed_at: '2026-12-11T01:23:12Z'
  support: supports
  snapshot_sha256: ba10a3efcea50560fd72275b0f15e64def9a581b7e8044094fd43bd5d97f2954
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Patzner et al. 2020; main text and Methods through MPN counts; original
    Figure 2b, Figure 4a/b and license on PDF pages 4, 6 and 11
  summary: The palsa mineral horizon yields positive control-corrected carbon in the
    chemical extraction and positive growth-dependent iron-reduction enrichment endpoints.
    The mineral-horizon Fe-reducer estimate does not increase across the thaw stages.
    Strong nanoscale Fe-C colocalization is shown only for the transition zone.
  accessed_at: '2026-12-11T01:23:12Z'
  support: supports
  snapshot_sha256: 0f34e7262ecdd141447116b64039500572111792bc7a1df262136d4ce09faf43
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2448
  locator: OPEN-state issue body read back
  summary: Issue 2448 records the two unrelated citation-note occurrences and a scoped
    replacement with the inspected Patzner study.
  accessed_at: '2026-12-11T01:23:12Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Palsa mineral material and landform context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E4
  summary: Retain the source mint, definition, soil parent, absent exact synonym,
    source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers
    the sole source concept. REPLACE excludes the palsa landform as a broader material.
    The selected study samples the seasonally thawed mineral horizon below peat, not
    ice-rich frozen bottom material.
- assessment_id: A2
  area: evidence
  topic: Unrelated citation pair in two notes
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The stored PMID and DOI identify unrelated alloy and human-genetics publications.
    Replace only these two note occurrences with the inspected Patzner palsa-soil
    study; preserve all other table cells.
- assessment_id: A3
  area: graph
  topic: Separate chemical extraction and enrichment endpoints
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E4
  summary: Two context edges and two assay-response edges preserve the distinct interventions.
    Chemical carbon release is blank- and control-corrected; enrichment positives
    are visual reduced-iron endpoints with uninoculated medium controls. The graphs
    do not connect the chemical assay directly to microbial field activity.
- assessment_id: A4
  area: completeness
  topic: Replication, numerical ambiguity and field mechanisms
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E4
  summary: Analytical duplicates and seven culture wells are not independent field
    sites. The main-text mineral-carbon percentage and concentration ranges require
    supplementary clarification, so no exact percentage is encoded. A sterile-soil-inoculum
    control was not reported. Mineral-horizon Fe-reducer abundance did not increase
    across thaw stages; the fen isolate and transition-zone images are excluded from
    target-specific mechanistic claims.
findings:
- finding_id: F1
  issue_key: gold-d732aac660-unrelated-citation-pair
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Palsa mineral soil notes cite unrelated papers
  description: Both maintained notes cite a PMID for surface-alloy spectroscopy and
    a DOI for a human-genetics paper. Neither supports the habitat definition, and
    the identifiers are not a matched bibliographic pair.
  target_ids:
  - habitatmech:GOLD.d732aac660
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact palsa-mineral notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact palsa-mineral definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2448
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: Exact positive registry matches establish unrelated subjects
    and mismatched publication identities.
actions:
- action_id: A1
  description: Apply the two scoped palsa-mineral assay graphs and replace the two
    selected citation notes with the verified Patzner study.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact palsa-mineral notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact palsa-mineral definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields except mechanisms and derived curation
    history.
  - Append native history and inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, reproduction, ontology, evidence, graph/history
    and site checks.
  - Save an applied follow-up linked to this finding; do not claim whole-corpus completion
    or publication.
limitations:
- Separate same-agent adversarial scientific assessment, not independent peer review.
  The candidates remain private and do not yet increase maintained coverage.
- Selected Palsa A material was collected in July 2018 at Stordalen mire and processed
  within three to four days. The active-layer core was compacted during sampling,
  so plotted depths do not exactly reproduce in situ depths. Ice-rich bottom material
  was excluded. Other field cores and storage treatments are described in the paper
  but are not combined into independent replication of these selected assay edges.
- The chemical assay uses dried soil, a strong reductant and citrate at laboratory
  ionic strength. Duplicate extractions are analytical replicates. The measured carbon
  pool is operationally defined by citrate-blank and sodium-chloride/bicarbonate corrections;
  it is not a direct microbial decomposition flux, carbon residence time or field
  greenhouse-gas emission.
- The main text gives 18.7–20.1 percent of total organic carbon for the mineral horizon
  but lists one extracted-carbon concentration against two total-carbon concentrations.
  Without Supplementary Table 1, those numerical ranges are not independently reconciled.
  Figure 4a directly supports positive corrected carbon release in both mineral intervals;
  no numerical fraction is included in the candidate.
- Most-probable-number cultures used supplied acetate, lactate and ferrihydrite, seven
  wells per dilution, an uninoculated medium control and eight weeks of anoxic incubation
  at 20 degrees Celsius. Positive wells were scored visually for black reduced-iron
  minerals. This culture-defined estimate is not a total microbial abundance, named
  enzyme, in situ rate or proof excluding all abiotic carryover from the soil inoculum.
- The paper reports no difference in mineral-horizon Fe(III)-reducer abundance across
  palsa, bog and fen. Strong nanoscale Fe-C association is restricted to the transition
  zone, and the Cupriavidus-like isolate came from the fen. Neither finding is transferred
  to palsa mineral soil.
- The spatial thaw gradient is a space-for-time comparison, with hydrology, vegetation
  and chemistry changing together. It is not a randomized thaw manipulation. The selected
  assay graphs do not assert thaw-driven microbial carbon release or greenhouse-gas
  pathways.
- Main text, Results and Methods through MPN counts were read from the primary article
  extraction; original PDF identity, selected figures and license were inspected.
  Supplementary and peer-review files were not assessed. The publisher supplement
  host failed DNS resolution and the PMC supplement request returned an HTML browser
  challenge, preserved as HTML. No challenge was bypassed and no failed payload was
  treated as a PDF.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research
  trees found only frozen inventory/worklist entries for this exact target. No candidate
  DOI or graph-prefix match was found in the named maintained overlay/native-review/research
  trees. No palsa/mineral-soil-core parameter rows were found in the named parameter
  table. These bounded searches do not establish repository-wide or literature-wide
  absence.
- The shared DOI catalog returned an empty result and get failed through the configured
  transport. The original PDF was then obtained from Nature, validated and registered
  under its explicit CC BY 4.0 license. Its local object and receipt are verified
  durable with Drive publication pending, exit 2; it is not reported shared. The first
  public metadata import failed provenance validation because an MCP paper_id argument
  was placed in the HTTP-parameter field. Read-only inspection of the installed validator
  identified the allowed parameter names; the empty post-failure catalog confirmed
  no import. A correction describes the MCP acquisition without inventing HTTP request
  details and preserves the original response bytes. Both metadata imports remain
  unverified at this assessment.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit 90a94e0a3d11b5df845cbfae7daa8f2aed2a2aa1.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2448
- https://doi.org/10.1038/s41467-020-20102-6
- https://pubmed.ncbi.nlm.nih.gov/24614055/
- https://api.crossref.org/works/10.1038/nature13005
```
