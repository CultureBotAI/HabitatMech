# Urban forest soil: nitrogen tracing, amendment response and citation audit

- Review: 20261211T003317Z-urban-forest-soil-field-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T00:33:07Z
- Finished UTC: 2026-12-11T00:33:17Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two inspected experiments support four private candidate edges for urban forest soil: context and nitrogen-label recovery, plus context and basal respiration after combined cork/compost amendment. Two authoritative notes cite unrelated biomedical studies and need correction. Chemical mediation, wider habitat coverage and publication QC remain incomplete.

## Scope And Provenance

Whole urban forest soil record, exact source routes and all six candidate nodes/four edges.

Selection: Next soil-priority record lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 15e681940aaeb9332d1c2939a3b790fe0f694ad5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.47755865da | data/habitats/terrestrial/urban_forest.yaml | generated | urban forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.47755865da | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.47755865da | One private overlay with two graphs, six nodes and four edges validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.47755865da | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Soil within metropolitan forest patches and tree stands

identity: supported. Targets: habitatmech:GOLD.47755865da.

Retain source mint, native definition, soil parent, exact urban-woodland synonym, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The single ITEM decision applies to the one contributing path. The two source nodes are not two counted organism assertions; zero counts stay omitted. No taxon or environmental parameter is invented from the experiments.

### Mismatched biomedical references

evidence: concern. Targets: habitatmech:GOLD.47755865da.

The PMID and DOI identify different biomedical studies. Replace the two selected notes with the verified urban-forest nitrogen study; preserve all unrelated cells and citation-bearing neighbors.

### Nitrogen contribution to an operational microbial pool

graph: supported. Targets: habitatmech:GOLD.47755865da.

One context edge and one labels edge retain the four-forest-plot field tracer and pre-label baseline. Original Figure 2d supports 15N recovery in measured microbial biomass; intermediate transformations, direct nitrate uptake, specific taxa and biomass stimulation are not established.

### Combined amendment and laboratory basal respiration

graph: supported. Targets: habitatmech:GOLD.47755865da.

One context edge and one increases edge retain CRK+CMP versus C under matching tillage/compaction. Original Table 1 reports 6.04 versus 2.44 mg C-CO2 per kg soil per day with different significance letters. This is a field-treatment effect on a subsequent 72-hour assay, not an ecosystem gas flux or isolated ingredient mechanism.

### Unresolved mediation and source limits

completeness: unknown. Targets: habitatmech:GOLD.47755865da.

Neither graph establishes a universal urbanization response. Chemical nitrogen transformations and amendment nutrient/inoculum/porosity mediation remain unresolved. Nonselected enzyme-table units and nitrate/ammonium turnover equations are inconsistent with the corresponding Methods labels; no edge depends on them.

## Findings

### F1: Urban forest soil notes cite unrelated biomedical studies

major / open / confirmed; issue key: gold-47755865da-biomedical-citation-mismatch.

The two selected notes pair a CFTR PMID with a hepatitis B/HCV DOI. They neither identify the same publication nor support the urban forest soil definition.

## Recommended Actions And Acceptance Checks

### A1

Apply the four-edge urban forest overlay and replace the two selected citation-note cells with the matching primary nitrogen study.

- Preserve all unrelated cells and all generated fields except mechanism and derived curation history.
- Append native history; inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, corpus reproduction, ontology, evidence, graph/history and site checks.
- Save an applied scientific follow-up with the exact predecessor finding; do not claim full coverage or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/urban_forest.yaml; Whole target; decision 497, term 304, source-label exclusion 138, PATHS 1823 and raw GOLD 1710; exact parent routes and side-table searches | supports | The source mint denotes soil within an urban tree stand. Retain soil parent, one exact synonym, two GOLD nodes and the omission of count/unit because all raw assertion counts are zero. Exact-path BioSample, triad, study and parameter searches found no matching rows in these named inputs. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28855508/; Whole corrected Valency response | supports | The PMID identifies a CFTR chaperone study with actual DOI 10.1038/s41467-017-00444-4, unrelated to the current notes and urban soil. |
| E3 | https://api.crossref.org/works/10.1038/s41598-017-09965-w; Exact DOI, title, authors, date and journal; primary first-page identity also checked | supports | The separately cited DOI identifies hepatitis B/HCV research, not the CFTR paper or an urban-soil study. Neither old paper received a full scientific review. |
| E4 | https://doi.org/10.1890/07-1062.1; Complete main text, main tables and figure captions; original printed page 1620 Figure 2d and page 1618 calculations visually inspected | supports | Four forest plots in Baltimore metropolitan parks received a small 15N-nitrate pulse. Recovery in the operational microbial-biomass nitrogen pool supports a labeled-input contribution, with chemical transformations unresolved. This is not a randomized urbanization or lawn-conversion experiment. |
| E5 | https://doi.org/10.3390/urbansci9010005; Complete main text and captions through publisher HTML/extraction; original PDF Table 1 on page 7 and license on page 1 visually inspected | supports | A reported randomized block experiment in an urban holm-oak stand supports higher assayed basal respiration after combined cork/compost amendment versus unamended soil under matching tillage and compaction. The response is a whole-treatment effect measured in a subsequent laboratory assay. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2445; Exact OPEN-state whole-body readback | supports | Issue 2445 records the two incorrect urban-soil citation notes and scoped acceptance checks. Ten other notes share the identifiers but their five habitat records are not assessed or changed by this application. |
| E7 | reports/yaml_record_review/20260927T213114Z-urban_forest.md; Whole historical report and issue 1291 body | supports | The legacy report assessed the pre-October definition/ITEM-decision state. Its old Pass verdict and old validation counts are not current checks. The report remains unchanged; this fresh native assessment follows the current persistence contract. Issue 1291 also covers five other reports, so it remains open. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review. Private candidates do not yet increase maintained coverage.
- Raciti 2008 has four forest plots in two parks. Repeated times and two composited cores per subplot are not additional independent plots. Lawn-versus-forest differences are observational vegetation comparisons, not effects of assigned forest conversion.
- Raciti microbial biomass is an operational chloroform-extraction pool. Label recovery establishes an added-input contribution, not direct nitrate uptake, increased biomass, a specific microbial taxon or enzyme, or a universal retention fraction.
- Original page 1618 prints nitrate turnover divided by gross mineralization and ammonium turnover divided by gross nitrification. These appear transposed relative to the process labels; the selected tracer-recovery edge does not use these equations or turnover estimates.
- Rompato 2025 reports three trees per treatment in one stand and a randomized block design, but the stated analysis is one-way ANOVA. Selected trees are scattered within a 1.8 m planting grid; 1.5 m treatment radii are described without an explicit nonoverlap map. Independent-site replication and raw-data statistical confirmation are not claimed.
- Rompato B versus C also differs in tillage; only the matched C versus CRK+CMP comparison is selected. The whole amendment combines cork, compost and their physical/chemical/biological contributions, with no isolated synergy or mediator.
- The Rompato respiration result is the specified 72-hour, 25-degree laboratory assay. Field CO2 flux contains other sources. Table 1 urease/protease unit labels conflict with the named Methods products; enzyme values and associated pathways are not selected.
- Primary main texts and captions were read, with original selected figure/table inspection. Supplements and raw data were not reanalyzed; cited bibliographies were not comprehensively assessed.
- Nascimento 2020 main text was read, but N reagent/application and collar partitioning/statistical units were insufficiently clear for a selected edge. Pierre 2016 previews report no significant pairwise N2O effect. Hefei 2025 and Yangzhou 2025 were only partially read; the latter uses observational path-distance classes. These sources are not graph support.
- The exact PMID/DOI old-source assessments establish citation identity only, not full biomedical scientific reviews. Ten other notes remain outside this repair.
- Raciti licensed Wiley PDF/text/images remain private; no full-text upload was attempted. Rompato original PDF explicitly grants CC BY 4.0. Selected public metadata and the CC BY PDF are being registered through the literature CLI; no Drive publication is claimed without terminal receipts.
- The selected shared-library DOI lists returned empty and get calls failed generically; originals were acquired through the publisher TDM route and an author institutional repository. Failed provider requests are not evidence of publication absence.
- Ignored-inclusive bounded target searches in maintained overlays and native reviews found no direct current overlay/review. The legacy report was read and preserved. Exact named raw-side-table searches were empty; neither result establishes repository-wide or literature-wide absence.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit 15e681940aaeb9332d1c2939a3b790fe0f694ad5.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T003317Z-urban-forest-soil-field-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Urban forest soil: nitrogen tracing, amendment response and citation audit'
started_at: '2026-12-11T00:33:07Z'
finished_at: '2026-12-11T00:33:17Z'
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
summary: 'Two inspected experiments support four private candidate edges for urban
  forest soil: context and nitrogen-label recovery, plus context and basal respiration
  after combined cork/compost amendment. Two authoritative notes cite unrelated biomedical
  studies and need correction. Chemical mediation, wider habitat coverage and publication
  QC remain incomplete.'
source:
  git_revision: 15e681940aaeb9332d1c2939a3b790fe0f694ad5
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: b87be7da41c60c9028d9fe7bf5466d669094655d4d888072cef9d29a2d3151c5
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: ae5fa8ff077e15b65603e3294f406ecd3eb3743711e5813c00d2523e02000113
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/urban_forest.yaml
    sha256: f6de81ba02afce27d5009c82402f3b9d4a86b7f585952c10ea0b353ac9337e18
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
- target_id: habitatmech:GOLD.47755865da
  path: data/habitats/terrestrial/urban_forest.yaml
  label: urban forest soil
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
    path: curation/causal_graphs/urban_forest.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole urban forest soil record, exact source routes and all six candidate
    nodes/four edges.
  selection: Next soil-priority record lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.47755865da
  exclusions:
  - target: Lawn comparison and five habitats sharing the incorrect citation pair
    reason: Lawn plots do not denote urban forest soil. Other citation-bearing records
      require their own scientific assessments and are not changed.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/urban_forest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/urban-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: One private overlay with two graphs, six nodes and four edges validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/urban_forest.yaml
  locator: Whole target; decision 497, term 304, source-label exclusion 138, PATHS
    1823 and raw GOLD 1710; exact parent routes and side-table searches
  summary: The source mint denotes soil within an urban tree stand. Retain soil parent,
    one exact synonym, two GOLD nodes and the omission of count/unit because all raw
    assertion counts are zero. Exact-path BioSample, triad, study and parameter searches
    found no matching rows in these named inputs.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
  snapshot_sha256: fecd8f4b004736bf6da23ce841e835b28203ab55f33796a5fe496bb6ff29ef99
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28855508/
  locator: Whole corrected Valency response
  summary: The PMID identifies a CFTR chaperone study with actual DOI 10.1038/s41467-017-00444-4,
    unrelated to the current notes and urban soil.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
  snapshot_sha256: 88251cafff41dcd9ef30b606c2b1564cc071a5cad32e417f4d70f680d89c177d
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1038/s41598-017-09965-w
  locator: Exact DOI, title, authors, date and journal; primary first-page identity
    also checked
  summary: The separately cited DOI identifies hepatitis B/HCV research, not the CFTR
    paper or an urban-soil study. Neither old paper received a full scientific review.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
  snapshot_sha256: 1b6b33935e2f28743c38d19cefc9cc9f29d62f56d48440248cb4ebc5c5913969
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1890/07-1062.1
  locator: Complete main text, main tables and figure captions; original printed page
    1620 Figure 2d and page 1618 calculations visually inspected
  summary: Four forest plots in Baltimore metropolitan parks received a small 15N-nitrate
    pulse. Recovery in the operational microbial-biomass nitrogen pool supports a
    labeled-input contribution, with chemical transformations unresolved. This is
    not a randomized urbanization or lawn-conversion experiment.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
  snapshot_sha256: 0602ed41419ed223c442440ea7a986e2832d0f86ab5ce5aae3451f5ad85c3f4c
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/urbansci9010005
  locator: Complete main text and captions through publisher HTML/extraction; original
    PDF Table 1 on page 7 and license on page 1 visually inspected
  summary: A reported randomized block experiment in an urban holm-oak stand supports
    higher assayed basal respiration after combined cork/compost amendment versus
    unamended soil under matching tillage and compaction. The response is a whole-treatment
    effect measured in a subsequent laboratory assay.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
  snapshot_sha256: a67ec166e3ebdb0823fadd9f8e74dff3b35ab419a0d1d4796615f254238eb621
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2445
  locator: Exact OPEN-state whole-body readback
  summary: Issue 2445 records the two incorrect urban-soil citation notes and scoped
    acceptance checks. Ten other notes share the identifiers but their five habitat
    records are not assessed or changed by this application.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reports/yaml_record_review/20260927T213114Z-urban_forest.md
  locator: Whole historical report and issue 1291 body
  summary: The legacy report assessed the pre-October definition/ITEM-decision state.
    Its old Pass verdict and old validation counts are not current checks. The report
    remains unchanged; this fresh native assessment follows the current persistence
    contract. Issue 1291 also covers five other reports, so it remains open.
  accessed_at: '2026-12-11T00:33:17Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil within metropolitan forest patches and tree stands
  outcome: supported
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  summary: Retain source mint, native definition, soil parent, exact urban-woodland
    synonym, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The single
    ITEM decision applies to the one contributing path. The two source nodes are not
    two counted organism assertions; zero counts stay omitted. No taxon or environmental
    parameter is invented from the experiments.
- assessment_id: A2
  area: evidence
  topic: Mismatched biomedical references
  outcome: concern
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The PMID and DOI identify different biomedical studies. Replace the two
    selected notes with the verified urban-forest nitrogen study; preserve all unrelated
    cells and citation-bearing neighbors.
- assessment_id: A3
  area: graph
  topic: Nitrogen contribution to an operational microbial pool
  outcome: supported
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E4
  summary: One context edge and one labels edge retain the four-forest-plot field
    tracer and pre-label baseline. Original Figure 2d supports 15N recovery in measured
    microbial biomass; intermediate transformations, direct nitrate uptake, specific
    taxa and biomass stimulation are not established.
- assessment_id: A4
  area: graph
  topic: Combined amendment and laboratory basal respiration
  outcome: supported
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E5
  summary: One context edge and one increases edge retain CRK+CMP versus C under matching
    tillage/compaction. Original Table 1 reports 6.04 versus 2.44 mg C-CO2 per kg
    soil per day with different significance letters. This is a field-treatment effect
    on a subsequent 72-hour assay, not an ecosystem gas flux or isolated ingredient
    mechanism.
- assessment_id: A5
  area: completeness
  topic: Unresolved mediation and source limits
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E4
  - E5
  summary: Neither graph establishes a universal urbanization response. Chemical nitrogen
    transformations and amendment nutrient/inoculum/porosity mediation remain unresolved.
    Nonselected enzyme-table units and nitrate/ammonium turnover equations are inconsistent
    with the corresponding Methods labels; no edge depends on them.
findings:
- finding_id: F1
  issue_key: gold-47755865da-biomedical-citation-mismatch
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Urban forest soil notes cite unrelated biomedical studies
  description: The two selected notes pair a CFTR PMID with a hepatitis B/HCV DOI.
    They neither identify the same publication nor support the urban forest soil definition.
  target_ids:
  - habitatmech:GOLD.47755865da
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact urban-forest notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact urban-forest definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2445
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: The PMID metadata and DOI metadata/primary title were verified
    separately.
actions:
- action_id: A1
  description: Apply the four-edge urban forest overlay and replace the two selected
    citation-note cells with the matching primary nitrogen study.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.47755865da
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact urban-forest notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact urban-forest definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all unrelated cells and all generated fields except mechanism and derived
    curation history.
  - Append native history; inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, corpus reproduction, ontology, evidence,
    graph/history and site checks.
  - Save an applied scientific follow-up with the exact predecessor finding; do not
    claim full coverage or publication.
limitations:
- Separate same-agent adversarial assessment, not independent peer review. Private
  candidates do not yet increase maintained coverage.
- Raciti 2008 has four forest plots in two parks. Repeated times and two composited
  cores per subplot are not additional independent plots. Lawn-versus-forest differences
  are observational vegetation comparisons, not effects of assigned forest conversion.
- Raciti microbial biomass is an operational chloroform-extraction pool. Label recovery
  establishes an added-input contribution, not direct nitrate uptake, increased biomass,
  a specific microbial taxon or enzyme, or a universal retention fraction.
- Original page 1618 prints nitrate turnover divided by gross mineralization and ammonium
  turnover divided by gross nitrification. These appear transposed relative to the
  process labels; the selected tracer-recovery edge does not use these equations or
  turnover estimates.
- Rompato 2025 reports three trees per treatment in one stand and a randomized block
  design, but the stated analysis is one-way ANOVA. Selected trees are scattered within
  a 1.8 m planting grid; 1.5 m treatment radii are described without an explicit nonoverlap
  map. Independent-site replication and raw-data statistical confirmation are not
  claimed.
- Rompato B versus C also differs in tillage; only the matched C versus CRK+CMP comparison
  is selected. The whole amendment combines cork, compost and their physical/chemical/biological
  contributions, with no isolated synergy or mediator.
- The Rompato respiration result is the specified 72-hour, 25-degree laboratory assay.
  Field CO2 flux contains other sources. Table 1 urease/protease unit labels conflict
  with the named Methods products; enzyme values and associated pathways are not selected.
- Primary main texts and captions were read, with original selected figure/table inspection.
  Supplements and raw data were not reanalyzed; cited bibliographies were not comprehensively
  assessed.
- Nascimento 2020 main text was read, but N reagent/application and collar partitioning/statistical
  units were insufficiently clear for a selected edge. Pierre 2016 previews report
  no significant pairwise N2O effect. Hefei 2025 and Yangzhou 2025 were only partially
  read; the latter uses observational path-distance classes. These sources are not
  graph support.
- The exact PMID/DOI old-source assessments establish citation identity only, not
  full biomedical scientific reviews. Ten other notes remain outside this repair.
- Raciti licensed Wiley PDF/text/images remain private; no full-text upload was attempted.
  Rompato original PDF explicitly grants CC BY 4.0. Selected public metadata and the
  CC BY PDF are being registered through the literature CLI; no Drive publication
  is claimed without terminal receipts.
- The selected shared-library DOI lists returned empty and get calls failed generically;
  originals were acquired through the publisher TDM route and an author institutional
  repository. Failed provider requests are not evidence of publication absence.
- Ignored-inclusive bounded target searches in maintained overlays and native reviews
  found no direct current overlay/review. The legacy report was read and preserved.
  Exact named raw-side-table searches were empty; neither result establishes repository-wide
  or literature-wide absence.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit 15e681940aaeb9332d1c2939a3b790fe0f694ad5.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2445
- https://github.com/CultureBotAI/HabitatMech/issues/1291
```
