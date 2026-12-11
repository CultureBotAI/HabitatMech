# Riparian tree stand soil: nitrate-solution evidence and citation audit

- Review: 20261211T013956Z-riparian-tree-soil-nitrate-sequence-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T01:37:58Z
- Finished UTC: 2026-12-11T01:39:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

One private graph contains a field-comparison context edge and a scoped nitrate-solution response edge. Both inherited citation identifiers resolve to unrelated publications. The candidate preserves the sequential intervention, baseline calculation and single-forest setting; nitrate-specific mediation and ambient dinitrogen production remain unestablished.

## Scope And Provenance

Whole riparian tree stand soil record, native source routes, three candidate nodes and two edges.

Selection: Next soil-priority target lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1e7ab8db6d15fef6ebb2973784d96bb846addec0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.aa6bf27e0e | data/habitats/terrestrial/trees_stand.yaml | generated | riparian tree stand soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.aa6bf27e0e | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.aa6bf27e0e | One private overlay with one graph, three nodes and two edges validates. The initial omitted required empty curation-history list was restored before validation; no fictitious event was added. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.aa6bf27e0e | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| Original selected figure inspection | unavailable | True | habitatmech:GOLD.aa6bf27e0e | Official direct PDF downloads returned HTTP 403. Web screenshots yielded a text reference or access error, not inspected original images. The scoped candidate uses explicit primary Results and Table 5 text; no graph heights are digitized. |

## Scientific And Domain Assessments

### Wooded riparian soil and source context

identity: supported. Targets: habitatmech:GOLD.aa6bf27e0e.

Retain the source mint, definition, soil parent, absent exact synonym, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers the sole source concept. The resolved native GOLD parent is riparian-zone soil, not a landform. The selected study samples soil below tulip poplar and sweetgum beside a stream; it is a specific instance rather than a universal habitat criterion.

### Unrelated citation pair in two notes

evidence: concern. Targets: habitatmech:GOLD.aa6bf27e0e.

The PMID and DOI identify kitchen behaviour and New Zealand grassland publications. Replace only these two note occurrences with the inspected Jordan riparian-forest soil study; preserve other table cells.

### Measured nitrous-oxide response to a sequential solution addition

graph: supported. Targets: habitatmech:GOLD.aa6bf27e0e.

The context and response edges select chambers without acetylene and positive additional nitrous-oxide efflux relative to their own pretreatment baselines. The baseline predates water or nitrate addition. The intervention is nitrate solution in the reported sequence, with water and timing retained as inseparable factors.

### Replication, controls and unmeasured pathways

completeness: unknown. Targets: habitatmech:GOLD.aa6bf27e0e.

Nine treatment locations in one forest are not nine forest replicates. No concurrent randomized nitrate-versus-water contrast or statistical significance is claimed. Acetylene effectiveness, ambient dinitrogen production, molecular mediation and nitrate interception by the whole forest remain outside the graph.

## Findings

### F1: Riparian tree stand soil notes cite unrelated papers

major / open / confirmed; issue key: gold-aa6bf27e0e-unrelated-citation-pair.

Both maintained notes cite a PMID for UK kitchen behaviour and a DOI for New Zealand grassland bacterial communities. Neither supports this habitat claim, and the identifiers are not a matched bibliographic pair.

## Recommended Actions And Acceptance Checks

### A1

Apply the scoped nitrate-solution response graph and replace the two selected citation notes with the inspected Jordan study.

- Preserve unrelated cells and generated fields except mechanisms and derived curation history.
- Append native history and inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence, graph/history and site checks.
- Save an applied follow-up linked to this finding; do not claim whole-corpus completion or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/trees_stand.yaml; Whole target; decision 990, term 403, source-label exclusion 188, PATHS 2541, raw GOLD 1687 and native parent routes | supports | One GOLD source path denotes soil beneath a riparian tree stand. The source remains minted with a soil genus and REPLACE parent mode; the native GOLD parent resolves to the separate riparian-zone soil record. Zero vocabulary organism counts remain omitted. Independent context records 14 BioSamples and two studies, with broad terrestrial biome, local river bank and two medium assignments led by soil. Triad roles and source units remain distinct. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28658250/; Exact Valency PubMed record | supports | The stored PMID identifies a UK kitchen food-risk behaviour study, with DOI 10.1371/journal.pone.0175816, unrelated to the selected habitat. |
| E3 | https://api.crossref.org/works/10.1371/journal.pone.0179652; Exact DOI metadata, checked against the primary PLOS page | supports | The stored DOI identifies Griffith and colleagues' New Zealand Chionochloa grassland bacterial-community study. It is neither the PMID publication nor evidence for a riparian tree stand. |
| E4 | https://doi.org/10.1016/S0038-0717(98)00013-3; Jordan et al. 1998, cached primary Smithsonian PDF extraction; Methods, Results and Tables 1 and 5; extraction manifest hashes retained | supports | Nine chambers without acetylene received nitrate solution across eight campaigns in one riparian forest. All nine had positive additional nitrous-oxide efflux relative to continuation of their pre-water/nitrate baseline. Sequential amendments do not isolate nitrate from water and time, and nitrous oxide is not a direct dinitrogen measurement. Original figure images were unavailable. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2449; OPEN-state issue body read back | supports | Issue 2449 records the two unrelated citation-note occurrences and a scoped replacement with the inspected Jordan study. |

## Limits And Additional Notes

- Separate same-agent adversarial scientific assessment, not independent peer review. The candidate remains private and does not yet increase maintained coverage.
- The study concerns one Rhode River headwater forest in Maryland. Three 1993 campaigns used one pair of 5.7-square-metre chambers, and five 1994 campaigns used two pairs of 3.1-square-metre chambers. Two pairs received nitrate in April; one pair received nitrate in other campaigns. The selected nine no-acetylene chambers are treatment locations, not independent forests. Repeated sensor measurements are not biological replicates.
- The 1993 and 1994 areas were approximately 150 metres apart and differed in groundwater context. Chambers moved between campaigns. Location, year and conditions are confounded; no seasonal or water-table causal effect is encoded.
- Except in April, water preceded nitrate solution by at least about one day. Solution volumes matched the earlier water additions. No-acetylene chambers received nitrogen-sparged solution. Table 5 calculates additional flux relative to continuation of the baseline before water or nitrate. This supports the combined sequential amendment response, without isolating nitrate, moisture, oxygen supply or elapsed time.
- The selected endpoint is nitrous-oxide emission measured by flow-through chambers and infrared gas analysis. Dinitrogen was inferred elsewhere using acetylene, whose inhibition was uncertain at ambient nitrate. That inferred gas partitioning, total denitrification and whole-forest nitrate removal are excluded. Proposed anaerobic microzones and standing enzyme stocks were interpretations, not separately measured mediators.
- Sucrose and water responses varied across campaigns and are not encoded as universal effects. The negative final sucrose response is preserved as a reason not to generalize that treatment. No exact flux magnitude, statistical significance or figure-derived peak is encoded.
- Cached primary PDF text was read through Methods, Results, Discussion and Acknowledgements, including Tables 1-5. Extracted figure descriptions were read but are not original-image inspection. Direct official downloads returned HTTP 403 and screenshots did not expose usable images. No access challenge was bypassed and no PDF acquisition is claimed.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research trees found only the frozen inventory and soil worklist for this target. A named parameter-table search found no riparian/trees-stand rows. These are bounded searches, not claims of repository-wide or literature-wide absence. The existing Roley graph belongs to a different riparian-zone soil record and a constructed floodplain experiment.
- The shared DOI catalog was empty and the configured get transport failed. No explicit redistribution license was established for the extracted Jordan publication version, so its text remains private and is not reported shared. All three selected public bibliographic-response imports have verified local objects and receipts, with Drive publication pending, exit 2. None is reported shared.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit 1e7ab8db6d15fef6ebb2973784d96bb846addec0.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T013956Z-riparian-tree-soil-nitrate-sequence-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Riparian tree stand soil: nitrate-solution evidence and citation audit'
started_at: '2026-12-11T01:37:58Z'
finished_at: '2026-12-11T01:39:56Z'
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
summary: One private graph contains a field-comparison context edge and a scoped nitrate-solution
  response edge. Both inherited citation identifiers resolve to unrelated publications.
  The candidate preserves the sequential intervention, baseline calculation and single-forest
  setting; nitrate-specific mediation and ambient dinitrogen production remain unestablished.
source:
  git_revision: 1e7ab8db6d15fef6ebb2973784d96bb846addec0
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 93db91e42799a818d4c67e2ab7e4decc653d012caec7e0969b050175ee8878c8
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: 487f181c138cedf51552480f556cfb78e7338827167b0e5e7bb75f69b4967a1c
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/trees_stand.yaml
    sha256: 9fa28c718ca56ec5ee58b1d34921c774bf3cb7bd0fe4e4b74f5f728cffe61fb6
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
- target_id: habitatmech:GOLD.aa6bf27e0e
  path: data/habitats/terrestrial/trees_stand.yaml
  label: riparian tree stand soil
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
    path: curation/causal_graphs/trees_stand.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole riparian tree stand soil record, native source routes, three
    candidate nodes and two edges.
  selection: Next soil-priority target lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  exclusions:
  - target: Acetylene-inferred dinitrogen, seasonal contrasts, specific denitrification
      enzymes and natural nitrate interception
    reason: The selected endpoint is measured nitrous-oxide efflux after a sequential
      amendment. Those broader inferences are not established by the selected contrast.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/trees_stand.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/riparian-tree-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: One private overlay with one graph, three nodes and two edges validates.
    The initial omitted required empty curation-history list was restored before validation;
    no fictitious event was added.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C4
  name: Original selected figure inspection
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: Official direct PDF downloads returned HTTP 403. Web screenshots yielded
    a text reference or access error, not inspected original images. The scoped candidate
    uses explicit primary Results and Table 5 text; no graph heights are digitized.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/trees_stand.yaml
  locator: Whole target; decision 990, term 403, source-label exclusion 188, PATHS
    2541, raw GOLD 1687 and native parent routes
  summary: One GOLD source path denotes soil beneath a riparian tree stand. The source
    remains minted with a soil genus and REPLACE parent mode; the native GOLD parent
    resolves to the separate riparian-zone soil record. Zero vocabulary organism counts
    remain omitted. Independent context records 14 BioSamples and two studies, with
    broad terrestrial biome, local river bank and two medium assignments led by soil.
    Triad roles and source units remain distinct.
  accessed_at: '2026-12-11T01:37:58Z'
  support: supports
  snapshot_sha256: b1b61de79f8de893277a83211ade8a44b894c903b61e7c90d66d7bcf6390726f
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28658250/
  locator: Exact Valency PubMed record
  summary: The stored PMID identifies a UK kitchen food-risk behaviour study, with
    DOI 10.1371/journal.pone.0175816, unrelated to the selected habitat.
  accessed_at: '2026-12-11T01:37:58Z'
  support: supports
  snapshot_sha256: 395d58e9cb8674033d12cfe62c95fe8ca210e8571ef79c0f93fd37292ecba0c2
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1371/journal.pone.0179652
  locator: Exact DOI metadata, checked against the primary PLOS page
  summary: The stored DOI identifies Griffith and colleagues' New Zealand Chionochloa
    grassland bacterial-community study. It is neither the PMID publication nor evidence
    for a riparian tree stand.
  accessed_at: '2026-12-11T01:37:58Z'
  support: supports
  snapshot_sha256: 677b6ce0b7b4b6b58b7ec56baa0089ae40578a34b4018f55010d2f5ca2e31928
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0038-0717(98)00013-3
  locator: Jordan et al. 1998, cached primary Smithsonian PDF extraction; Methods,
    Results and Tables 1 and 5; extraction manifest hashes retained
  summary: Nine chambers without acetylene received nitrate solution across eight
    campaigns in one riparian forest. All nine had positive additional nitrous-oxide
    efflux relative to continuation of their pre-water/nitrate baseline. Sequential
    amendments do not isolate nitrate from water and time, and nitrous oxide is not
    a direct dinitrogen measurement. Original figure images were unavailable.
  accessed_at: '2026-12-11T01:37:58Z'
  support: supports
  snapshot_sha256: b5544b3965529611904ee7da951937d45770ead62e6182e7715f267f6a196e22
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2449
  locator: OPEN-state issue body read back
  summary: Issue 2449 records the two unrelated citation-note occurrences and a scoped
    replacement with the inspected Jordan study.
  accessed_at: '2026-12-11T01:37:58Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Wooded riparian soil and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E4
  summary: Retain the source mint, definition, soil parent, absent exact synonym,
    source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers
    the sole source concept. The resolved native GOLD parent is riparian-zone soil,
    not a landform. The selected study samples soil below tulip poplar and sweetgum
    beside a stream; it is a specific instance rather than a universal habitat criterion.
- assessment_id: A2
  area: evidence
  topic: Unrelated citation pair in two notes
  outcome: concern
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The PMID and DOI identify kitchen behaviour and New Zealand grassland publications.
    Replace only these two note occurrences with the inspected Jordan riparian-forest
    soil study; preserve other table cells.
- assessment_id: A3
  area: graph
  topic: Measured nitrous-oxide response to a sequential solution addition
  outcome: supported
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E4
  summary: The context and response edges select chambers without acetylene and positive
    additional nitrous-oxide efflux relative to their own pretreatment baselines.
    The baseline predates water or nitrate addition. The intervention is nitrate solution
    in the reported sequence, with water and timing retained as inseparable factors.
- assessment_id: A4
  area: completeness
  topic: Replication, controls and unmeasured pathways
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E4
  summary: Nine treatment locations in one forest are not nine forest replicates.
    No concurrent randomized nitrate-versus-water contrast or statistical significance
    is claimed. Acetylene effectiveness, ambient dinitrogen production, molecular
    mediation and nitrate interception by the whole forest remain outside the graph.
findings:
- finding_id: F1
  issue_key: gold-aa6bf27e0e-unrelated-citation-pair
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Riparian tree stand soil notes cite unrelated papers
  description: Both maintained notes cite a PMID for UK kitchen behaviour and a DOI
    for New Zealand grassland bacterial communities. Neither supports this habitat
    claim, and the identifiers are not a matched bibliographic pair.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact riparian-tree notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact riparian-tree definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2449
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: Exact positive registry matches and the primary PLOS page
    establish mismatched publications and unrelated subjects.
actions:
- action_id: A1
  description: Apply the scoped nitrate-solution response graph and replace the two
    selected citation notes with the inspected Jordan study.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact riparian-tree notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact riparian-tree definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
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
  The candidate remains private and does not yet increase maintained coverage.
- The study concerns one Rhode River headwater forest in Maryland. Three 1993 campaigns
  used one pair of 5.7-square-metre chambers, and five 1994 campaigns used two pairs
  of 3.1-square-metre chambers. Two pairs received nitrate in April; one pair received
  nitrate in other campaigns. The selected nine no-acetylene chambers are treatment
  locations, not independent forests. Repeated sensor measurements are not biological
  replicates.
- The 1993 and 1994 areas were approximately 150 metres apart and differed in groundwater
  context. Chambers moved between campaigns. Location, year and conditions are confounded;
  no seasonal or water-table causal effect is encoded.
- Except in April, water preceded nitrate solution by at least about one day. Solution
  volumes matched the earlier water additions. No-acetylene chambers received nitrogen-sparged
  solution. Table 5 calculates additional flux relative to continuation of the baseline
  before water or nitrate. This supports the combined sequential amendment response,
  without isolating nitrate, moisture, oxygen supply or elapsed time.
- The selected endpoint is nitrous-oxide emission measured by flow-through chambers
  and infrared gas analysis. Dinitrogen was inferred elsewhere using acetylene, whose
  inhibition was uncertain at ambient nitrate. That inferred gas partitioning, total
  denitrification and whole-forest nitrate removal are excluded. Proposed anaerobic
  microzones and standing enzyme stocks were interpretations, not separately measured
  mediators.
- Sucrose and water responses varied across campaigns and are not encoded as universal
  effects. The negative final sucrose response is preserved as a reason not to generalize
  that treatment. No exact flux magnitude, statistical significance or figure-derived
  peak is encoded.
- Cached primary PDF text was read through Methods, Results, Discussion and Acknowledgements,
  including Tables 1-5. Extracted figure descriptions were read but are not original-image
  inspection. Direct official downloads returned HTTP 403 and screenshots did not
  expose usable images. No access challenge was bypassed and no PDF acquisition is
  claimed.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research
  trees found only the frozen inventory and soil worklist for this target. A named
  parameter-table search found no riparian/trees-stand rows. These are bounded searches,
  not claims of repository-wide or literature-wide absence. The existing Roley graph
  belongs to a different riparian-zone soil record and a constructed floodplain experiment.
- The shared DOI catalog was empty and the configured get transport failed. No explicit
  redistribution license was established for the extracted Jordan publication version,
  so its text remains private and is not reported shared. All three selected public
  bibliographic-response imports have verified local objects and receipts, with Drive
  publication pending, exit 2. None is reported shared.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit 1e7ab8db6d15fef6ebb2973784d96bb846addec0.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2449
- https://doi.org/10.1016/S0038-0717(98)00013-3
- https://pubmed.ncbi.nlm.nih.gov/28658250/
- https://doi.org/10.1371/journal.pone.0179652
```
