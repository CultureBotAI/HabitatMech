# Landfill cover soil: applied thermal graph and corrected citations

- Review: 20261210T193243Z-landfill-cover-applied-graph-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:24:07Z
- Finished UTC: 2026-12-10T19:32:43Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The applied two-edge graph retains the supported laboratory temperature-cycle response. Two maintained note fields now pair the intended DOIs with verified PMIDs. The predecessor citation finding is resolved locally; full publication QC remains unavailable.

## Scope And Provenance

Whole landfill-cover soil record, complete applied graph and exact maintained-note repairs, including every affected target of predecessor F1.

Selection: Landfill application from the preceding two-record audit; city-park soil is unchanged and remains evidence limited.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 29f22edd980ecaa05712e0df932d20912f593e00.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9585ae445d | data/habitats/terrestrial/cover_soil.yaml | generated | landfill cover soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native affected gates and exact generation | passed | True | habitatmech:GOLD.9585ae445d | Forced canary, strict target, exact 3210-record reproduction, 168 overlays/182 graphs, 1053 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, curation floor, semantic bundle, term-request and native generated-site checks passed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.9585ae445d | Earlier retained-base publication prerequisite remains blocked; no full-QC pass is claimed. |
| affected-tests | passed | True | habitatmech:GOLD.9585ae445d | 37 passed in 46.79s. Terminal exit 0; log SHA256 eaa03f98f9e8bdd9bf2660bd2bb98c05659cb132bb624d3c0eb56c7f30990404. |
| history-final | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 2f2faf610587dec2d5bee2bee58a694dee614ac47be5bac6619b067f81f534c9. |
| overlays-final | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 2f5a8f8509d3a3ed5012529ded9503da8cbb65af7d2f3082c68c2ee6ac36670b. |
| lint | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 454c71a8ca421f33567b90f05fa7ed3d720818e959d066be535e17d792744048. |
| evidence | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 901e1890a3be89cdd7961c84092d676dad711e4d128f08e930dc4003fbd65af4. |
| generated-site | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 1b586914ba59940f5bb950dd344414800e421a261534bf1a92dd8ee8d0436f4e. |
| term-requests | passed | True | habitatmech:GOLD.9585ae445d | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard diff whitespace checks | failed | True | habitatmech:GOLD.9585ae445d | Current diff flags decisions.tsv row 889; trusted-base diff also flags prior row 1339. Each ends with empty category/relation columns present before the citation repair. Exact table-cell checks preserve all other values. Default checks outside this table pass; a table-only check with end-of-line blank checking disabled also passes. No clean default or branch-wide result is claimed. |

## Scientific And Domain Assessments

### Soil material versus whole facility or landscape

identity: supported. Targets: habitatmech:GOLD.9585ae445d.

Maintain the minted landfill-cover soil identity, native soil parent, source count and label exclusion. No grounding or parent repair is warranted in this bounded assessment.

### Landfill citation identity

evidence: supported. Targets: habitatmech:GOLD.9585ae445d.

Both maintained notes now pair DOI 10.1111/j.1574-6941.2007.00368.x with PMID 17714486 and DOI 10.1038/ismej.2007.66 with PMID 18049457. The regenerated history, habitat page and term-request products preserve these pairings. GitHub issue #2406 remains open.

### Prepared cover soil and thermal response

graph: supported. Targets: habitatmech:GOLD.9585ae445d.

The applied graph retains the imposed 10/40-degree cycle versus constant 25 degrees C at field capacity. Laboratory replication, preincubation and source-site scope remain explicit; no biological mediation is inferred.

## Findings

### F1: Landfill-cover notes pair two incorrect PubMed IDs with intended study DOIs

major / resolved / confirmed; issue key: gold-9585ae445d-landfill-note-pmid-doi-mismatch.

Both the decision and definition notes cite 17764491 beside the Cebron DOI and 18043685 beside the Hery DOI. Direct PubMed records identify the intended publications as 17714486 and 18049457. The first stored ID is an unrelated clinical study; the second pairing does not identify the intended paper.

Disposition: Both incorrect PMID occurrences in each of the two maintained notes are corrected, and the forced-canary record, complete reproduction, generated page and term-request outputs carry the verified pairs. Every other table cell is preserved. This resolves the local citation finding only; issue #2406 remains open and publication prerequisites remain unmet.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cover_soil.yaml; Complete forced-canary record, overlay, three native histories, exact two maintained notes and regenerated site/term-request products | supports | The same canary bytes persisted through complete regeneration. Only causal_graphs and curation_history changed in the record. Both maintained tables changed one notes cell each, correcting the two PMID occurrences and retaining every other cell, source assertion, soil parent, definition and UNGROUNDED/REVIEWED lifecycle. |
| E2 | https://www.ars.usda.gov/ARSUserFiles/41695/Reprints/34.pdf; Spokas and Bogner, DOI 10.1016/j.wasman.2009.12.018, PMID 20096554; original PDF Methods 2.1-2.5, Results 3.5 and visually inspected Figure 5A | supports | Six cover-soil types from two California landfills were prepared for triplicate serum-vial experiments. At field capacity, daily 10/40-degree temperature cycling lowered methane oxidation relative to constant 25 degrees C. The applied graph retains this intervention and response without identifying a microbial mediator or translating the assay into field emissions. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/17714486/; https://pubmed.ncbi.nlm.nih.gov/18049457/; https://pubmed.ncbi.nlm.nih.gov/17764491/; Direct PubMed title, author and DOI fields, crosschecked with CBORG Valency metadata and publisher records | supports | The two landfill note DOIs map to PMIDs 17714486 and 18049457. Stored 17764491 instead identifies an unrelated intestinal-citrulline diagnostic paper. Stored 18043685 was unavailable through attempted lookups; nonexistence is not claimed. The verified DOI pairing establishes the required correction. The original habitat definition and source-context distinctions remain supported; no new taxon mechanism is inferred from the cited abstracts. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2406; New issue body and OPEN-state readback | supports | The exact citation-identity finding was filed after open/closed issue searches. The proposed correction changes two IDs in each of two maintained notes, preserving definition, hierarchy, source units and decision semantics. |
| E7 | reviews/structured/20261210T192225Z-city-park-landfill-cover-causal-audit/review.yaml; Exact preceding F1 and its sole affected target | supports | The local citation finding is reassessed using current maintained and generated bytes. The predecessor park evidence limitation remains unchanged. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Two landfill sites supply six cover-soil types; incubation replicates are not independent site replication.
- Only field-capacity Figure 5A is selected. The driest Methods value 1400 kPa differs from the Figure 5C label 1500 kPa; those conditions are excluded.
- Broader normalized temperature/moisture analyses have inconsistent replicate counts in the source; they are not selected for the graph.
- Original USDA-hosted PDF retains an Elsevier copyright notice without a verified reusable license. It stays private and no full-text upload was attempted. Public citation metadata has separate shared-library registration receipts; no blanket shared status is claimed.
- The source causal mechanism is explicitly unknown. No exact microbial strain, gene or protein is assigned.
- Park screening also inspected observational Yangzhou trampling classes and experimental Florence/Hefei stand descriptions; neither establishes an applicable controlled park-soil mechanism. Roadside Somerville soils are not automatically park soils.
- Source-dependent park methods remain unavailable; provider lookup failures do not establish that no usable paper exists.
- Complete table and source-projection checks do not reanalyze underlying GOLD genomes or establish characteristic microbial presence.
- City-park soil remains unchanged and evidence limited under the preceding review; it is not included in this one-record application.
- Standard whitespace checks flag the original empty terminal columns in the two changed decision rows across the branch; no source fields were stripped to conceal that diagnostic.
- Working-tree source hashes attest applied bytes at base 29f22edd980ecaa05712e0df932d20912f593e00 before this follow-up was committed. Full publication QC and whole-corpus scientific completion remain unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T193243Z-landfill-cover-applied-graph-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Landfill cover soil: applied thermal graph and corrected citations'
started_at: '2026-12-10T19:24:07Z'
finished_at: '2026-12-10T19:32:43Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial scientific assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The applied two-edge graph retains the supported laboratory temperature-cycle
  response. Two maintained note fields now pair the intended DOIs with verified PMIDs.
  The predecessor citation finding is resolved locally; full publication QC remains
  unavailable.
source:
  git_revision: 29f22edd980ecaa05712e0df932d20912f593e00
  state: working_tree
  inputs:
  - path: curation/causal_graphs/cover_soil.yaml
    sha256: c87ccf2aabd95ae814a2b14c201a673f7898d468e3c2baf9ad320d37c05654a9
    role: context
  - path: curation/decisions.tsv
    sha256: 269771e2e1014aa99f9ebdf00b27d2f4abd74e61f6d1aad9846494611a3e7f4e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 02e7cf5aa0c6421897e623e2d6775a780bd9876f4b51c638e27865a57b282a19
    role: context
  - path: curation/term_requests.tsv
    sha256: 34fa9d897e878e356ceae38bbefa4f697303b4dbaeb1a1aca0041952e62aa102
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 347895597efc147f562d030ed44772d72e9df5f458f139f26fab4daa5b486392
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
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
  - path: reviews/structured/20261210T192225Z-city-park-landfill-cover-causal-audit/review.yaml
    sha256: bd269fb9d77671fede96e2f3d204f02f276b6f1530cf0b4046fd9edd0517805f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.9585ae445d
  path: data/habitats/terrestrial/cover_soil.yaml
  label: landfill cover soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole landfill-cover soil record, complete applied graph and exact
    maintained-note repairs, including every affected target of predecessor F1.
  selection: Landfill application from the preceding two-record audit; city-park soil
    is unchanged and remains evidence limited.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9585ae445d
  exclusions:
  - target: City-park soil graph, universal landfill responses and specific microbial
      mediation
    reason: Park full methods remain inaccessible; the selected landfill experiment
      supports only the stated prepared-soil assay.
checks:
- check_id: C1
  name: Native affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Forced canary, strict target, exact 3210-record reproduction, 168 overlays/182
    graphs, 1053 histories, 37 affected tests, ontology, evidence with unchanged exceptions,
    lint, curation floor, semantic bundle, term-request and native generated-site
    checks passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Earlier retained-base publication prerequisite remains blocked; no full-QC
    pass is claimed.
- check_id: C3
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: 37 passed in 46.79s. Terminal exit 0; log SHA256 eaa03f98f9e8bdd9bf2660bd2bb98c05659cb132bb624d3c0eb56c7f30990404.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 2f2faf610587dec2d5bee2bee58a694dee614ac47be5bac6619b067f81f534c9.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 2f5a8f8509d3a3ed5012529ded9503da8cbb65af7d2f3082c68c2ee6ac36670b.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 454c71a8ca421f33567b90f05fa7ed3d720818e959d066be535e17d792744048.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/city-landfill-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 901e1890a3be89cdd7961c84092d676dad711e4d128f08e930dc4003fbd65af4.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 1b586914ba59940f5bb950dd344414800e421a261534bf1a92dd8ee8d0436f4e.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard diff whitespace checks
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: Current diff flags decisions.tsv row 889; trusted-base diff also flags
    prior row 1339. Each ends with empty category/relation columns present before
    the citation repair. Exact table-cell checks preserve all other values. Default
    checks outside this table pass; a table-only check with end-of-line blank checking
    disabled also passes. No clean default or branch-wide result is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cover_soil.yaml
  locator: Complete forced-canary record, overlay, three native histories, exact two
    maintained notes and regenerated site/term-request products
  summary: The same canary bytes persisted through complete regeneration. Only causal_graphs
    and curation_history changed in the record. Both maintained tables changed one
    notes cell each, correcting the two PMID occurrences and retaining every other
    cell, source assertion, soil parent, definition and UNGROUNDED/REVIEWED lifecycle.
  accessed_at: '2026-12-10T19:32:43Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.ars.usda.gov/ARSUserFiles/41695/Reprints/34.pdf
  locator: Spokas and Bogner, DOI 10.1016/j.wasman.2009.12.018, PMID 20096554; original
    PDF Methods 2.1-2.5, Results 3.5 and visually inspected Figure 5A
  summary: Six cover-soil types from two California landfills were prepared for triplicate
    serum-vial experiments. At field capacity, daily 10/40-degree temperature cycling
    lowered methane oxidation relative to constant 25 degrees C. The applied graph
    retains this intervention and response without identifying a microbial mediator
    or translating the assay into field emissions.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
  snapshot_sha256: fb93aa2a4b5bdbb287f87558be1e3ad3da88c9793e67942717d6966a75b24300
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/17714486/; https://pubmed.ncbi.nlm.nih.gov/18049457/;
    https://pubmed.ncbi.nlm.nih.gov/17764491/
  locator: Direct PubMed title, author and DOI fields, crosschecked with CBORG Valency
    metadata and publisher records
  summary: The two landfill note DOIs map to PMIDs 17714486 and 18049457. Stored 17764491
    instead identifies an unrelated intestinal-citrulline diagnostic paper. Stored
    18043685 was unavailable through attempted lookups; nonexistence is not claimed.
    The verified DOI pairing establishes the required correction. The original habitat
    definition and source-context distinctions remain supported; no new taxon mechanism
    is inferred from the cited abstracts.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2406
  locator: New issue body and OPEN-state readback
  summary: The exact citation-identity finding was filed after open/closed issue searches.
    The proposed correction changes two IDs in each of two maintained notes, preserving
    definition, hierarchy, source units and decision semantics.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T192225Z-city-park-landfill-cover-causal-audit/review.yaml
  locator: Exact preceding F1 and its sole affected target
  summary: The local citation finding is reassessed using current maintained and generated
    bytes. The predecessor park evidence limitation remains unchanged.
  accessed_at: '2026-12-10T19:32:43Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material versus whole facility or landscape
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  summary: Maintain the minted landfill-cover soil identity, native soil parent, source
    count and label exclusion. No grounding or parent repair is warranted in this
    bounded assessment.
- assessment_id: A2
  area: evidence
  topic: Landfill citation identity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E3
  - E6
  summary: 'Both maintained notes now pair DOI 10.1111/j.1574-6941.2007.00368.x with
    PMID 17714486 and DOI 10.1038/ismej.2007.66 with PMID 18049457. The regenerated
    history, habitat page and term-request products preserve these pairings. GitHub
    issue #2406 remains open.'
- assessment_id: A3
  area: graph
  topic: Prepared cover soil and thermal response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E2
  summary: The applied graph retains the imposed 10/40-degree cycle versus constant
    25 degrees C at field capacity. Laboratory replication, preincubation and source-site
    scope remain explicit; no biological mediation is inferred.
findings:
- finding_id: F1
  issue_key: gold-9585ae445d-landfill-note-pmid-doi-mismatch
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Landfill-cover notes pair two incorrect PubMed IDs with intended study DOIs
  description: Both the decision and definition notes cite 17764491 beside the Cebron
    DOI and 18043685 beside the Hery DOI. Direct PubMed records identify the intended
    publications as 17714486 and 18049457. The first stored ID is an unrelated clinical
    study; the second pairing does not identify the intended paper.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E3
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Incorrect study identifiers misdirect the evidence supporting
    the native curation.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2406
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T192225Z-city-park-landfill-cover-causal-audit
    finding_id: F1
  disposition_reason: 'Both incorrect PMID occurrences in each of the two maintained
    notes are corrected, and the forced-canary record, complete reproduction, generated
    page and term-request outputs carry the verified pairs. Every other table cell
    is preserved. This resolves the local citation finding only; issue #2406 remains
    open and publication prerequisites remain unmet.'
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Two landfill sites supply six cover-soil types; incubation replicates are not independent
  site replication.
- Only field-capacity Figure 5A is selected. The driest Methods value 1400 kPa differs
  from the Figure 5C label 1500 kPa; those conditions are excluded.
- Broader normalized temperature/moisture analyses have inconsistent replicate counts
  in the source; they are not selected for the graph.
- Original USDA-hosted PDF retains an Elsevier copyright notice without a verified
  reusable license. It stays private and no full-text upload was attempted. Public
  citation metadata has separate shared-library registration receipts; no blanket
  shared status is claimed.
- The source causal mechanism is explicitly unknown. No exact microbial strain, gene
  or protein is assigned.
- Park screening also inspected observational Yangzhou trampling classes and experimental
  Florence/Hefei stand descriptions; neither establishes an applicable controlled
  park-soil mechanism. Roadside Somerville soils are not automatically park soils.
- Source-dependent park methods remain unavailable; provider lookup failures do not
  establish that no usable paper exists.
- Complete table and source-projection checks do not reanalyze underlying GOLD genomes
  or establish characteristic microbial presence.
- City-park soil remains unchanged and evidence limited under the preceding review;
  it is not included in this one-record application.
- Standard whitespace checks flag the original empty terminal columns in the two changed
  decision rows across the branch; no source fields were stripped to conceal that
  diagnostic.
- Working-tree source hashes attest applied bytes at base 29f22edd980ecaa05712e0df932d20912f593e00
  before this follow-up was committed. Full publication QC and whole-corpus scientific
  completion remain unavailable.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2406
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T192225Z-city-park-landfill-cover-causal-audit
  relationship: Resolves only landfill citation finding F1; city-park evidence limitation
    unchanged
```
