# Oak savanna soil: glucose response, wetting chemistry and citation audit

- Review: 20261211T005218Z-oak-savanna-soil-assay-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T00:50:50Z
- Finished UTC: 2026-12-11T00:52:18Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two private graphs contain four scoped edges for glucose-solution response and a wetting-associated decline in the measured trehalose fraction. Exact two-cell citation defects are confirmed. Experimental units, temporal comparisons and chemical-pool normalization remain explicit; carbon pathways, broader mechanisms and publication QC remain unresolved.

## Scope And Provenance

Whole oak savanna soil record, exact source routes and all six candidate nodes/four edges.

Selection: Next soil-priority record lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd5116b5ab50b905bfa0aaf9da0b16dc717a00a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.65d0d2b2f2 | data/habitats/terrestrial/oak_savanna.yaml | generated | oak savanna soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.65d0d2b2f2 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.65d0d2b2f2 | One private overlay with two graphs, six nodes and four edges validates. An initial draft used an unsupported evidence-source enum and omitted the required history key; both were corrected before this final pass. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.65d0d2b2f2 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Oak-associated savanna soil and distinct context units

identity: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

Retain source mint, native definition, soil parent, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The single ITEM decision covers the contributing path. The frozen vocabulary has two GOLD nodes and zero organism assertions; side-table BioSample counts and broad/local/medium triad roles remain separate. Savanna soil is a broader candidate, not an exact substitute for the oak-specific material. No taxon or parameter assertion is fabricated from experimental site descriptions.

### Two unrelated citation-note references

evidence: concern. Targets: habitatmech:GOLD.65d0d2b2f2.

The PMID and DOI identify different nanoparticle and biofilm studies. Replace only the two oak-savanna notes with the verified Curiel Yuste soil-incubation paper; preserve the eight other citation-bearing notes for separate review.

### Glucose-solution response at high-temperature assay steps

graph: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

One context edge and one increases edge retain five treated cores, 140-day warm incubation, complete solution addition, and the 30/40 degree response in original Figure 4. They do not assign a response at every temperature or establish glucose-specific respiration, native-carbon priming or a taxon-specific mechanism.

### Relative trehalose pool after a wetting protocol

graph: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

One context edge and one decreases edge retain the 37 paired surface-soil profiles and the relative chemical endpoint. Seventy-four observations are not seventy-four independent soils. The adjusted mixed-model coefficient is a percentage-point change, not a percentage loss of total microbial biomass or proof of osmolyte consumption.

### Unresolved pathways, controls and generalization

completeness: unknown. Targets: habitatmech:GOLD.65d0d2b2f2.

The selected interventions support bounded laboratory responses. Water-vehicle effects, temporal order, field rainfall equivalence, direct trehalose turnover and specific enzymes remain unresolved. A mechanistic diagram in the single-microcosm modeling study is not direct evidence for each biochemical edge.

## Findings

### F1: Oak savanna soil notes cite unrelated nanoparticle and biofilm studies

major / open / confirmed; issue key: gold-65d0d2b2f2-unrelated-citation-pair.

The two selected notes pair a nanoparticle SERS PMID with a multispecies-biofilm DOI. They identify different publications and do not support the oak savanna soil definition.

## Recommended Actions And Acceptance Checks

### A1

Apply the four-edge oak-savanna overlay and replace the two selected citation-note cells with the inspected soil-incubation study.

- Preserve unrelated cells and generated fields except mechanisms and derived curation history.
- Append native history and inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence, graph/history and site checks.
- Save an applied follow-up with the predecessor finding; do not claim complete coverage or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oak_savanna.yaml; Whole target; decision 627, term 313, source-label exclusion 141, PATHS 2023 and raw GOLD 1666; native parent routes and side tables | supports | One resolved source path denotes oak savanna soil. Keep its soil parent, definition, omitted zero organism assertion count and absent exact synonym. Separate BioSample row 902 and triad rows 1058–1060 report two samples from one study; study row 1234 associates Gs0120350 with five paths. These are different units, not interchangeable assertion counts. No matching parameter rows were found in the ignored-inclusive named-table search. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/27528554/; Whole exact Valency/PubMed response | supports | The PMID identifies a nanoparticle SERS pesticide-detection study, with actual DOI 10.1088/0957-4484/27/38/384001. It does not identify the separately cited biofilm paper or establish oak savanna soil. |
| E3 | https://www.nature.com/articles/ismej2016107; Publisher abstract and bibliographic identity only | supports | The separately stored DOI identifies the Hansen et al. Xanthomonas retroflexus multispecies-biofilm gene-expression paper. Full scientific review of this paper was not performed. |
| E4 | https://doi.org/10.1007/s10533-009-9381-1; Complete main text and captions; original Figure 4 on printed page 134 and license on page 136 visually inspected | supports | Five intact warm-incubated cores received a glucose solution at day 140. The original before-and-after curves show higher CO2 efflux at the 30 and 40 degree assay steps. The whole solution, sequential cycles and one-site scope are retained; no water-only comparator or carbon-source tracer is reported. |
| E5 | https://doi.org/10.1007/s10533-020-00645-y; Accepted manuscript main text, tables and captions; original Table 3 page 39 and Figure 4a page 44 visually inspected; identity matched to publisher and OSTI 1603240 | supports | Thirty-seven surface-soil profiles from annual-grass/scattered-oak landscapes provide paired dry/wet chemical measurements. The mixed model estimates a decline of 8.22 percentage points in trehalose carbon as a share of chloroform-flush carbon, with adjusted p below 0.01. This does not trace the carbon into respiration or isolate trehalase. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2446; Exact OPEN-state issue body verified | supports | Issue 2446 records the two oak-savanna citation-note defects. Related issue 2399 concerns four other forest-soil records and a wider citation signal; its scientific findings were not automatically transferred to this target. |
| E7 | https://doi.org/10.1016/j.soilbio.2020.107753; Accepted manuscript main text and captions; original respiration figure on printed page 32 visually inspected; identity matched to OSTI 1642357 | supports | The single McLaughlin microcosm provides an informative time course and explicit model alternatives, but carbon-source partitioning is not directly traced. Its one continuous respiration trace is not replicated by triplicate extraction subsamples. It is not selected as an additional graph. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review. The candidates remain private and do not yet increase maintained coverage.
- Curiel Yuste 2010 is one site. Ten sublocations supplied adjacent warm, cold and analytical cores; five warm-incubated cores received the glucose solution. Repeated temperature cycles are not independent experimental units. No matched water-only addition control is described, so the selected effect is the whole solution addition in sequential cycles.
- The selected glucose response is restricted to the observed 30 and 40 degree assay steps. Fitted Q10 and basal rates are not independent chemical measurements; modeled labile-carbon depletion and hypothesized acclimation are not encoded as mechanisms. Soil CO2 was not isotope-partitioned into glucose, native carbon or individual biological sources.
- Slessarev et al. 2020 samples 37 profiles at seven sites with scattered oaks and annual grasses. The selected chemistry is only from 0–10 cm surface soil; subsoil and rock-contact samples are outside this graph. The analysis accounts for paired samples and site/rock-type grouping.
- The wetting study sieved soil, performed an initial ten-day incubation, dried it for six weeks, then rewetted. The dry-phase baseline was measured after three weeks of dry-down and the wet sample eight days after wetting. There is no contemporaneous continuously dry control. The before-and-after protocol response does not isolate water from elapsed time or reproduce intact field rainfall.
- Trehalose is expressed relative to chloroform-flush carbon, without scaling this operational pool to total microbial biomass. A lower proportion does not establish an absolute intracellular concentration, consumption flux or trehalase activity. The original Figure 4 legend and Methods/Table 3 specify eight days, while one caption sentence says seven; this inconsistency is retained as a limitation.
- The separate Slessarev and Schimel single-microcosm study directly observes a respiration pulse but infers carbon-source contributions through models. Its extraction replicates do not replicate the continuous trace. It was inspected but is not an extra selected graph or direct pathway proof.
- Selected primary main texts, tables and captions were read, with original selected figure/table inspection. Supplements and raw data were not reanalyzed; cited bibliographies were not comprehensively assessed. Other Barnard, Placella and wetting leads were only previews or partial sources and do not support these graph edges.
- Citation-defect checks establish bibliographic identity only. Eight other notes remain outside this repair. Related issue 2399 was read as a scope/deduplication check, not reused as a whole-record review of this target.
- Ignored-inclusive bounded searches found no existing target overlay or native/legacy target review in the named maintained/review/research trees. Searches of the named parameter table found no oak/savanna matches. These bounded results do not establish literature-wide or repository-wide absence.
- The shared DOI lists were empty and get attempts failed through the configured Drive transport. A read-only diagnosis found a configured 600-second transfer deadline; no credentials, library configuration or provider pins were changed. Failures are not evidence that a publication does not exist.
- The Curiel Yuste original PDF and publisher explicitly grant CC BY-NC 2.0. Its library import is verified durable with Drive publication pending, exit 2. Both Slessarev accepted manuscripts remain private because no redistribution license was established. Selected public OSTI and Valency metadata are undergoing library registration; no pending item is reported shared.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit dd5116b5ab50b905bfa0aaf9da0b16dc717a00a1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T005218Z-oak-savanna-soil-assay-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oak savanna soil: glucose response, wetting chemistry and citation audit'
started_at: '2026-12-11T00:50:50Z'
finished_at: '2026-12-11T00:52:18Z'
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
summary: Two private graphs contain four scoped edges for glucose-solution response
  and a wetting-associated decline in the measured trehalose fraction. Exact two-cell
  citation defects are confirmed. Experimental units, temporal comparisons and chemical-pool
  normalization remain explicit; carbon pathways, broader mechanisms and publication
  QC remain unresolved.
source:
  git_revision: dd5116b5ab50b905bfa0aaf9da0b16dc717a00a1
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 98cb82f860ab73f08c553bcde1577df4af957b9e9d5e7073fcceb7e1a6bcea02
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: 88818559bfeb8450d65e894bd6caa656d978b4033f1f84f4b67a9acd22583191
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/oak_savanna.yaml
    sha256: a6e4978994b6689904a406f285520837a298bac3d49345432343faee5a160d91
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
- target_id: habitatmech:GOLD.65d0d2b2f2
  path: data/habitats/terrestrial/oak_savanna.yaml
  label: oak savanna soil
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
    path: curation/causal_graphs/oak_savanna.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole oak savanna soil record, exact source routes and all six candidate
    nodes/four edges.
  selection: Next soil-priority record lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  exclusions:
  - target: Other citation-bearing habitats and modeled carbon-source pathways
    reason: Other owners need their own record assessments. Correlations and model
      fits do not directly trace carbon into respiration.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/oak_savanna.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/oak-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: One private overlay with two graphs, six nodes and four edges validates.
    An initial draft used an unsupported evidence-source enum and omitted the required
    history key; both were corrected before this final pass.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oak_savanna.yaml
  locator: Whole target; decision 627, term 313, source-label exclusion 141, PATHS
    2023 and raw GOLD 1666; native parent routes and side tables
  summary: One resolved source path denotes oak savanna soil. Keep its soil parent,
    definition, omitted zero organism assertion count and absent exact synonym. Separate
    BioSample row 902 and triad rows 1058–1060 report two samples from one study;
    study row 1234 associates Gs0120350 with five paths. These are different units,
    not interchangeable assertion counts. No matching parameter rows were found in
    the ignored-inclusive named-table search.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: d968e28f3db5c9b1d770eda04077694f2c753c75a46357d252bbe4604670c801
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27528554/
  locator: Whole exact Valency/PubMed response
  summary: The PMID identifies a nanoparticle SERS pesticide-detection study, with
    actual DOI 10.1088/0957-4484/27/38/384001. It does not identify the separately
    cited biofilm paper or establish oak savanna soil.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: 6f4e492b4c0580aecf631fdc2ab38c540e82ea8417f31fed05d034e321568e3b
- evidence_id: E3
  kind: primary_source
  reference: https://www.nature.com/articles/ismej2016107
  locator: Publisher abstract and bibliographic identity only
  summary: The separately stored DOI identifies the Hansen et al. Xanthomonas retroflexus
    multispecies-biofilm gene-expression paper. Full scientific review of this paper
    was not performed.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: d3b6402d947e095b6cb97c1c74ed2d2f684cbe5caba3a33ec5d38b559462acab
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-009-9381-1
  locator: Complete main text and captions; original Figure 4 on printed page 134
    and license on page 136 visually inspected
  summary: Five intact warm-incubated cores received a glucose solution at day 140.
    The original before-and-after curves show higher CO2 efflux at the 30 and 40 degree
    assay steps. The whole solution, sequential cycles and one-site scope are retained;
    no water-only comparator or carbon-source tracer is reported.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: eef846158a9075acd90121f0855b151a9fa43d09b9d2b0c2535077113df1a553
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-020-00645-y
  locator: Accepted manuscript main text, tables and captions; original Table 3 page
    39 and Figure 4a page 44 visually inspected; identity matched to publisher and
    OSTI 1603240
  summary: Thirty-seven surface-soil profiles from annual-grass/scattered-oak landscapes
    provide paired dry/wet chemical measurements. The mixed model estimates a decline
    of 8.22 percentage points in trehalose carbon as a share of chloroform-flush carbon,
    with adjusted p below 0.01. This does not trace the carbon into respiration or
    isolate trehalase.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: a26c75bdbb4274ab0937e2099bdf15f58c8a932d429544c51ad8166893ae842b
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2446
  locator: Exact OPEN-state issue body verified
  summary: Issue 2446 records the two oak-savanna citation-note defects. Related issue
    2399 concerns four other forest-soil records and a wider citation signal; its
    scientific findings were not automatically transferred to this target.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2020.107753
  locator: Accepted manuscript main text and captions; original respiration figure
    on printed page 32 visually inspected; identity matched to OSTI 1642357
  summary: The single McLaughlin microcosm provides an informative time course and
    explicit model alternatives, but carbon-source partitioning is not directly traced.
    Its one continuous respiration trace is not replicated by triplicate extraction
    subsamples. It is not selected as an additional graph.
  accessed_at: '2026-12-11T00:52:18Z'
  support: supports
  snapshot_sha256: 2ed504ffc8f9fb8a59ea01eb2b65c6cb1f18e1d7450a6d112c947c76ac7895dd
assessments:
- assessment_id: A1
  area: identity
  topic: Oak-associated savanna soil and distinct context units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Retain source mint, native definition, soil parent, source-label exclusion
    and UNGROUNDED/REVIEWED lifecycle. The single ITEM decision covers the contributing
    path. The frozen vocabulary has two GOLD nodes and zero organism assertions; side-table
    BioSample counts and broad/local/medium triad roles remain separate. Savanna soil
    is a broader candidate, not an exact substitute for the oak-specific material.
    No taxon or parameter assertion is fabricated from experimental site descriptions.
- assessment_id: A2
  area: evidence
  topic: Two unrelated citation-note references
  outcome: concern
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The PMID and DOI identify different nanoparticle and biofilm studies. Replace
    only the two oak-savanna notes with the verified Curiel Yuste soil-incubation
    paper; preserve the eight other citation-bearing notes for separate review.
- assessment_id: A3
  area: graph
  topic: Glucose-solution response at high-temperature assay steps
  outcome: supported
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E4
  summary: One context edge and one increases edge retain five treated cores, 140-day
    warm incubation, complete solution addition, and the 30/40 degree response in
    original Figure 4. They do not assign a response at every temperature or establish
    glucose-specific respiration, native-carbon priming or a taxon-specific mechanism.
- assessment_id: A4
  area: graph
  topic: Relative trehalose pool after a wetting protocol
  outcome: supported
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E5
  summary: One context edge and one decreases edge retain the 37 paired surface-soil
    profiles and the relative chemical endpoint. Seventy-four observations are not
    seventy-four independent soils. The adjusted mixed-model coefficient is a percentage-point
    change, not a percentage loss of total microbial biomass or proof of osmolyte
    consumption.
- assessment_id: A5
  area: completeness
  topic: Unresolved pathways, controls and generalization
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E4
  - E5
  - E7
  summary: The selected interventions support bounded laboratory responses. Water-vehicle
    effects, temporal order, field rainfall equivalence, direct trehalose turnover
    and specific enzymes remain unresolved. A mechanistic diagram in the single-microcosm
    modeling study is not direct evidence for each biochemical edge.
findings:
- finding_id: F1
  issue_key: gold-65d0d2b2f2-unrelated-citation-pair
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Oak savanna soil notes cite unrelated nanoparticle and biofilm studies
  description: The two selected notes pair a nanoparticle SERS PMID with a multispecies-biofilm
    DOI. They identify different publications and do not support the oak savanna soil
    definition.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact oak-savanna notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact oak-savanna definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2446
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: The exact PMID metadata and publisher DOI identity were checked
    independently.
actions:
- action_id: A1
  description: Apply the four-edge oak-savanna overlay and replace the two selected
    citation-note cells with the inspected soil-incubation study.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact oak-savanna notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact oak-savanna definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields except mechanisms and derived curation
    history.
  - Append native history and inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, reproduction, ontology, evidence, graph/history
    and site checks.
  - Save an applied follow-up with the predecessor finding; do not claim complete
    coverage or publication.
limitations:
- Separate same-agent adversarial assessment, not independent peer review. The candidates
  remain private and do not yet increase maintained coverage.
- Curiel Yuste 2010 is one site. Ten sublocations supplied adjacent warm, cold and
  analytical cores; five warm-incubated cores received the glucose solution. Repeated
  temperature cycles are not independent experimental units. No matched water-only
  addition control is described, so the selected effect is the whole solution addition
  in sequential cycles.
- The selected glucose response is restricted to the observed 30 and 40 degree assay
  steps. Fitted Q10 and basal rates are not independent chemical measurements; modeled
  labile-carbon depletion and hypothesized acclimation are not encoded as mechanisms.
  Soil CO2 was not isotope-partitioned into glucose, native carbon or individual biological
  sources.
- Slessarev et al. 2020 samples 37 profiles at seven sites with scattered oaks and
  annual grasses. The selected chemistry is only from 0–10 cm surface soil; subsoil
  and rock-contact samples are outside this graph. The analysis accounts for paired
  samples and site/rock-type grouping.
- The wetting study sieved soil, performed an initial ten-day incubation, dried it
  for six weeks, then rewetted. The dry-phase baseline was measured after three weeks
  of dry-down and the wet sample eight days after wetting. There is no contemporaneous
  continuously dry control. The before-and-after protocol response does not isolate
  water from elapsed time or reproduce intact field rainfall.
- Trehalose is expressed relative to chloroform-flush carbon, without scaling this
  operational pool to total microbial biomass. A lower proportion does not establish
  an absolute intracellular concentration, consumption flux or trehalase activity.
  The original Figure 4 legend and Methods/Table 3 specify eight days, while one caption
  sentence says seven; this inconsistency is retained as a limitation.
- The separate Slessarev and Schimel single-microcosm study directly observes a respiration
  pulse but infers carbon-source contributions through models. Its extraction replicates
  do not replicate the continuous trace. It was inspected but is not an extra selected
  graph or direct pathway proof.
- Selected primary main texts, tables and captions were read, with original selected
  figure/table inspection. Supplements and raw data were not reanalyzed; cited bibliographies
  were not comprehensively assessed. Other Barnard, Placella and wetting leads were
  only previews or partial sources and do not support these graph edges.
- Citation-defect checks establish bibliographic identity only. Eight other notes
  remain outside this repair. Related issue 2399 was read as a scope/deduplication
  check, not reused as a whole-record review of this target.
- Ignored-inclusive bounded searches found no existing target overlay or native/legacy
  target review in the named maintained/review/research trees. Searches of the named
  parameter table found no oak/savanna matches. These bounded results do not establish
  literature-wide or repository-wide absence.
- The shared DOI lists were empty and get attempts failed through the configured Drive
  transport. A read-only diagnosis found a configured 600-second transfer deadline;
  no credentials, library configuration or provider pins were changed. Failures are
  not evidence that a publication does not exist.
- The Curiel Yuste original PDF and publisher explicitly grant CC BY-NC 2.0. Its library
  import is verified durable with Drive publication pending, exit 2. Both Slessarev
  accepted manuscripts remain private because no redistribution license was established.
  Selected public OSTI and Valency metadata are undergoing library registration; no
  pending item is reported shared.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit dd5116b5ab50b905bfa0aaf9da0b16dc717a00a1.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2446
- https://github.com/CultureBotAI/HabitatMech/issues/2399
```
