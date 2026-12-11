# Physical soil crust: removal experiment and citation audit

- Review: 20261211T015637Z-physical-soil-crust-removal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T01:56:37Z
- Finished UTC: 2026-12-11T01:56:37Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

One private graph contains a field-comparison edge and two measured carbon-export responses to physical-crust scraping. The inherited PMID is unrelated. Distinct carbon fractions, paired plots, rainfall conditions and the separate biological-crust results remain explicit.

## Scope And Provenance

Whole physical soil crust record, native source routes, four candidate nodes and three edges.

Selection: Next soil-priority target without a maintained graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base addd3e388182290e0140beb136fa93dde35eb367.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.e7812ea290 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.e7812ea290 | One graph, four nodes and three edges validate. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.e7812ea290 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| Original selected results inspection | passed | True | habitatmech:GOLD.e7812ea290 | Original Cantón PDF page 4/Table 3 and page 6/Figure 3 inspected as rendered images. Bold within-type significance markers were distinguished from superscript between-type letters. No plot heights were digitized. |

## Scientific And Domain Assessments

### Physical surface crust and broader soil parents

identity: supported. Targets: habitatmech:GOLD.e7812ea290.

Retain the mint, native definition, exact synonym, both strictly broader parents, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The sole ITEM decision covers this source. The study concerns structural crust over marl regolith; its instance does not validate every formation route listed in the existing definition.

### Unrelated PMID paired with a different book DOI

evidence: concern. Targets: habitatmech:GOLD.e7812ea290.

Replace the two selected citation notes with the inspected physical-crust experiment. The finding establishes the PMID error and bibliographic mismatch without declaring the entire book irrelevant.

### Different dissolved and sediment-bound carbon responses

graph: supported. Targets: habitatmech:GOLD.e7812ea290.

Scraping increases dissolved-carbon export and decreases sediment-bound carbon export in the reported physical-crust comparisons. These are event exports per area, not concentrations alone. The graph keeps the two fractions separate and does not claim a significant total-carbon decrease.

### Treatment scope, replication and unmeasured mediation

completeness: unknown. Targets: habitatmech:GOLD.e7812ea290.

Four paired locations at one site do not establish universal soil-crust behavior. Scraping alters several surface properties. Random allocation and a mechanism-isolating intervention were not reported. Crust-type associations, proposed resealing and carbon-origin explanations are not encoded as isolated causal mediators.

## Findings

### F1: Physical soil crust notes cite an unrelated contact-allergy PMID

major / open / confirmed; issue key: gold-e7812ea290-unrelated-pmid-pair.

Both maintained notes pair a PMID for contact-allergy registries with a DOI for a different soil-crust book. The PMID does not support the habitat claim.

## Recommended Actions And Acceptance Checks

### A1

Apply the scoped physical-crust removal graph and repair both selected citation notes.

- Preserve unrelated fields and table cells.
- Append history and inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence and site checks.
- Save an applied follow-up; retain publication and whole-corpus limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/physical.yaml; Whole target; decision 1298, term 404, exclusion 189, PATHS 3011 and raw GOLD 1690 | supports | One GOLD source concept denotes physical surface crust. Soil and the broader native soil-crust record remain parents under ADD mode. The exact synonym is abiotic soil crust. Independent context records one BioSample and one study, with desert biome, desert and surface soil in distinct triad roles. Zero vocabulary organism counts remain omitted. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26905626/; Exact Valency PubMed record | supports | The stored PMID identifies European contact-allergy surveillance registries, DOI 10.3414/ME15-01-0099, unrelated to this habitat. |
| E3 | https://api.crossref.org/works/10.1007/978-3-319-30214-0; Exact DOI metadata | supports | The stored DOI identifies the 2016 edited book Biological Soil Crusts: An Organizing Principle in Drylands. Its complete contents were not assessed; it is a different publication from the PMID and is not classified as wholly unrelated to physical crusts. |
| E4 | https://doi.org/10.2478/johh-2014-0033; Cantón et al. 2014, Methods, Results, Tables 1-3 and original Figure 3 | supports | Four physical-crust plot pairs underwent intact-versus-scraped rainfall comparisons. The reported within-type tests support increased dissolved-carbon export and decreased sediment-bound carbon export after scraping. The total-carbon contrast is not marked significant. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2450; OPEN issue readback | supports | Issue 2450 records both citation-note occurrences and the scoped repair. |
| E6 | https://doi.org/10.3389/fmicb.2023.1171096; Lázaro et al. 2023, full primary text, Tables 1-2 and original Figures 3 and 6 | supports | Rainfall responses differ among structural, depositional and island physical crusts. This study is contextual evidence against a universal monotonic physical-crust response, not an additional selected causal graph. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review. The candidate is private and does not yet increase maintained coverage.
- Four pairs per crust type were selected on northwest-facing hillslopes. One plot per pair was scraped by about 0.5 cm and the partner remained intact. A 0.25-square-metre ring collected runoff during one hour at 50 mm per hour. Random allocation was not reported. Five runoff sampling intervals are repeated measurements, not additional plot replicates.
- Table 1 reports zero cyanobacterial and lichen cover in physical-crust plots, not absence of all microorganisms. Organic carbon was measured by modified dichromate oxidation. The filtered fraction uses a 0.75-micrometre cutoff; the experiment did not resolve carbon origin, dissolved molecules, taxa or enzymes.
- Table 3 bold entries mark within-type treatment differences; superscript letters compare crust types within columns. The physical-crust dissolved and sediment-bound contrasts are significant under the reported Fisher LSD procedure at 0.05. Table 2 has a nonsignificant pooled dissolved-carbon treatment main effect. The graph reports the specific comparisons without implying an overall effect or providing unreported exact pairwise p values.
- Original Figure 3 depicts one representative plot per treatment/type, not replicate means. Lower early runoff and later resealing are contextual observations and interpretation. No independent hydraulic conductivity, carbon-origin or molecular mechanism intervention is inferred. A total-carbon decrease is not marked significant for physical crusts in Table 3.
- The Lázaro 2023 experiment concerns distinct physical crust types and laboratory rainfall sequences. Structural-crust runoff is nonmonotonic in the original plotted means. Natural crust-type contrasts are not randomized colonization interventions, and the final 240-mm-per-hour run shares antecedent wetting history. Its results are contextual rather than additional causal edges.
- Ignored-inclusive searches in the named review, research, overlay and raw-data trees found only this target in the frozen inventory and priority worklist. The named environmental-parameter table search found no exact physical-crust rows. These bounded searches do not establish literature-wide or repository-wide absence. Study Gs0141841 spans 17 paths and is not a dedicated replicate of this habitat.
- The whole Cantón primary text through Conclusions and Acknowledgements was read, including Methods and Results. Original Table 3 and Figure 3 were visually inspected. The original 11-page journal PDF is preserved unchanged; its publisher landing page states CC BY-NC-ND 3.0. Library import and Drive status are reported separately after receipt verification.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit addd3e388182290e0140beb136fa93dde35eb367.
- Both selected original PDFs and all three public bibliographic-response objects have verified durable local imports and receipts, exit 2, with Drive publication pending. None is reported shared. The initial Canton import rejected a query-string source URL; the successful import uses its observed final journal redirect URL. This was CLI validation, not an approval rejection.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T015637Z-physical-soil-crust-removal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Physical soil crust: removal experiment and citation audit'
started_at: '2026-12-11T01:56:37Z'
finished_at: '2026-12-11T01:56:37Z'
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
summary: One private graph contains a field-comparison edge and two measured carbon-export
  responses to physical-crust scraping. The inherited PMID is unrelated. Distinct
  carbon fractions, paired plots, rainfall conditions and the separate biological-crust
  results remain explicit.
source:
  git_revision: addd3e388182290e0140beb136fa93dde35eb367
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 0efbf87c428e77c095f41501314d3bf2ab6651db6a6adb101b5ffb67ceb94d03
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: 2335c3edb39ec10eca725ef9ba8cb169029bf1ac64b2f788590b8566c647ba94
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 0d0eeabe57e4585df0ce3a5187938d93c614c7b68c876215af0143e4620d37f7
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
- target_id: habitatmech:GOLD.e7812ea290
  path: data/habitats/terrestrial/physical.yaml
  label: physical soil crust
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
    path: curation/causal_graphs/physical.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole physical soil crust record, native source routes, four candidate
    nodes and three edges.
  selection: Next soil-priority target without a maintained graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
  exclusions:
  - target: Biocrust-colonization mechanisms, isolated infiltration mediation and
      catchment carbon balance
    reason: These were not isolated by the selected physical-crust removal comparison.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/physical.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/physical-crust-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: One graph, four nodes and three edges validate.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C4
  name: Original selected results inspection
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: Original Cantón PDF page 4/Table 3 and page 6/Figure 3 inspected as rendered
    images. Bold within-type significance markers were distinguished from superscript
    between-type letters. No plot heights were digitized.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/physical.yaml
  locator: Whole target; decision 1298, term 404, exclusion 189, PATHS 3011 and raw
    GOLD 1690
  summary: One GOLD source concept denotes physical surface crust. Soil and the broader
    native soil-crust record remain parents under ADD mode. The exact synonym is abiotic
    soil crust. Independent context records one BioSample and one study, with desert
    biome, desert and surface soil in distinct triad roles. Zero vocabulary organism
    counts remain omitted.
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
  snapshot_sha256: f71dfe62ba9b784591bd6d0f59bf676bd11c50e6fb839e1854addab4c7ed1853
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26905626/
  locator: Exact Valency PubMed record
  summary: The stored PMID identifies European contact-allergy surveillance registries,
    DOI 10.3414/ME15-01-0099, unrelated to this habitat.
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
  snapshot_sha256: fcce51680c8b9dbb35a5852fe4095acf945d95cf9724d65865ffcd8ea3e19aeb
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1007/978-3-319-30214-0
  locator: Exact DOI metadata
  summary: 'The stored DOI identifies the 2016 edited book Biological Soil Crusts:
    An Organizing Principle in Drylands. Its complete contents were not assessed;
    it is a different publication from the PMID and is not classified as wholly unrelated
    to physical crusts.'
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
  snapshot_sha256: e587e539bbcc9506fa3cbfeeb1f89d037ae59c17daf0ddb8061a5a5fb5b475db
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2014-0033
  locator: Cantón et al. 2014, Methods, Results, Tables 1-3 and original Figure 3
  summary: Four physical-crust plot pairs underwent intact-versus-scraped rainfall
    comparisons. The reported within-type tests support increased dissolved-carbon
    export and decreased sediment-bound carbon export after scraping. The total-carbon
    contrast is not marked significant.
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
  snapshot_sha256: eb516eb2979af37505389b8f81f8cb7a3908a823397fb7857e5158f93040a72b
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2450
  locator: OPEN issue readback
  summary: Issue 2450 records both citation-note occurrences and the scoped repair.
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1171096
  locator: Lázaro et al. 2023, full primary text, Tables 1-2 and original Figures
    3 and 6
  summary: Rainfall responses differ among structural, depositional and island physical
    crusts. This study is contextual evidence against a universal monotonic physical-crust
    response, not an additional selected causal graph.
  accessed_at: '2026-12-11T01:56:37Z'
  support: supports
  snapshot_sha256: e07e95f73fa22746f37fdc9296e850b0c8af27c40137a644f67fa27833784a7b
assessments:
- assessment_id: A1
  area: identity
  topic: Physical surface crust and broader soil parents
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E4
  summary: Retain the mint, native definition, exact synonym, both strictly broader
    parents, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The sole ITEM
    decision covers this source. The study concerns structural crust over marl regolith;
    its instance does not validate every formation route listed in the existing definition.
- assessment_id: A2
  area: evidence
  topic: Unrelated PMID paired with a different book DOI
  outcome: concern
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: Replace the two selected citation notes with the inspected physical-crust
    experiment. The finding establishes the PMID error and bibliographic mismatch
    without declaring the entire book irrelevant.
- assessment_id: A3
  area: graph
  topic: Different dissolved and sediment-bound carbon responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E4
  summary: Scraping increases dissolved-carbon export and decreases sediment-bound
    carbon export in the reported physical-crust comparisons. These are event exports
    per area, not concentrations alone. The graph keeps the two fractions separate
    and does not claim a significant total-carbon decrease.
- assessment_id: A4
  area: completeness
  topic: Treatment scope, replication and unmeasured mediation
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E4
  - E6
  summary: Four paired locations at one site do not establish universal soil-crust
    behavior. Scraping alters several surface properties. Random allocation and a
    mechanism-isolating intervention were not reported. Crust-type associations, proposed
    resealing and carbon-origin explanations are not encoded as isolated causal mediators.
findings:
- finding_id: F1
  issue_key: gold-e7812ea290-unrelated-pmid-pair
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Physical soil crust notes cite an unrelated contact-allergy PMID
  description: Both maintained notes pair a PMID for contact-allergy registries with
    a DOI for a different soil-crust book. The PMID does not support the habitat claim.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact physical-crust notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact physical-crust definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2450
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: Exact positive registry matches establish the unrelated PMID
    and mismatched pair.
actions:
- action_id: A1
  description: Apply the scoped physical-crust removal graph and repair both selected
    citation notes.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact physical-crust notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact physical-crust definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated fields and table cells.
  - Append history and inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, reproduction, ontology, evidence and site
    checks.
  - Save an applied follow-up; retain publication and whole-corpus limitations.
limitations:
- Separate same-agent adversarial assessment, not independent peer review. The candidate
  is private and does not yet increase maintained coverage.
- Four pairs per crust type were selected on northwest-facing hillslopes. One plot
  per pair was scraped by about 0.5 cm and the partner remained intact. A 0.25-square-metre
  ring collected runoff during one hour at 50 mm per hour. Random allocation was not
  reported. Five runoff sampling intervals are repeated measurements, not additional
  plot replicates.
- Table 1 reports zero cyanobacterial and lichen cover in physical-crust plots, not
  absence of all microorganisms. Organic carbon was measured by modified dichromate
  oxidation. The filtered fraction uses a 0.75-micrometre cutoff; the experiment did
  not resolve carbon origin, dissolved molecules, taxa or enzymes.
- Table 3 bold entries mark within-type treatment differences; superscript letters
  compare crust types within columns. The physical-crust dissolved and sediment-bound
  contrasts are significant under the reported Fisher LSD procedure at 0.05. Table
  2 has a nonsignificant pooled dissolved-carbon treatment main effect. The graph
  reports the specific comparisons without implying an overall effect or providing
  unreported exact pairwise p values.
- Original Figure 3 depicts one representative plot per treatment/type, not replicate
  means. Lower early runoff and later resealing are contextual observations and interpretation.
  No independent hydraulic conductivity, carbon-origin or molecular mechanism intervention
  is inferred. A total-carbon decrease is not marked significant for physical crusts
  in Table 3.
- The Lázaro 2023 experiment concerns distinct physical crust types and laboratory
  rainfall sequences. Structural-crust runoff is nonmonotonic in the original plotted
  means. Natural crust-type contrasts are not randomized colonization interventions,
  and the final 240-mm-per-hour run shares antecedent wetting history. Its results
  are contextual rather than additional causal edges.
- Ignored-inclusive searches in the named review, research, overlay and raw-data trees
  found only this target in the frozen inventory and priority worklist. The named
  environmental-parameter table search found no exact physical-crust rows. These bounded
  searches do not establish literature-wide or repository-wide absence. Study Gs0141841
  spans 17 paths and is not a dedicated replicate of this habitat.
- The whole Cantón primary text through Conclusions and Acknowledgements was read,
  including Methods and Results. Original Table 3 and Figure 3 were visually inspected.
  The original 11-page journal PDF is preserved unchanged; its publisher landing page
  states CC BY-NC-ND 3.0. Library import and Drive status are reported separately
  after receipt verification.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit addd3e388182290e0140beb136fa93dde35eb367.
- Both selected original PDFs and all three public bibliographic-response objects
  have verified durable local imports and receipts, exit 2, with Drive publication
  pending. None is reported shared. The initial Canton import rejected a query-string
  source URL; the successful import uses its observed final journal redirect URL.
  This was CLI validation, not an approval rejection.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2450
- https://doi.org/10.2478/johh-2014-0033
- https://doi.org/10.3389/fmicb.2023.1171096
- https://pubmed.ncbi.nlm.nih.gov/26905626/
- https://doi.org/10.1007/978-3-319-30214-0
```
