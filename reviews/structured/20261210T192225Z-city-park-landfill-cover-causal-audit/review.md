# City-park and landfill-cover soils: causal evidence and citation audit

- Review: 20261210T192225Z-city-park-landfill-cover-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:20:14Z
- Finished UTC: 2026-12-10T19:22:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The private landfill-cover graph has inspected primary support for temperature cycling and methane oxidation. Two incorrect citation identifiers require repair in maintained notes. City-park soil remains evidence limited because full experimental methods were unavailable. No graph has yet been applied; full publication QC remains unavailable.

## Scope And Provenance

Both whole records and native source/parent projections; exact existing citation identities; two prospective landfill graph edges and bounded park-evidence screening.

Selection: Two additional records from the frozen soil-priority inventory with no maintained causal graphs.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 5b57805a185e303364d83711264b4e737500fbb8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |
| habitatmech:GOLD.9585ae445d | data/habitats/terrestrial/cover_soil.yaml | generated | landfill cover soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete current target strict validation | passed | True | habitatmech:GOLD.046cccd783, habitatmech:GOLD.9585ae445d | Both complete current records scanned with zero structural errors. |
| Private landfill graph validation | passed | True | habitatmech:GOLD.9585ae445d | One private two-edge graph validated and fully read. An initial draft lacked the required history property; the corrected private scaffold passed without changing maintained files. |
| Park experimental full methods | unavailable | True | habitatmech:GOLD.046cccd783 | Abstract confirms a promising experiment, but source-method detail remains inaccessible. Park graph enrichment is not counted as completed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.046cccd783, habitatmech:GOLD.9585ae445d | Earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Soil material versus whole facility or landscape

identity: supported. Targets: habitatmech:GOLD.046cccd783, habitatmech:GOLD.9585ae445d.

Maintain both minted soil identities, native soil parents, source counts and label exclusions. No grounding or parent repair is warranted in this bounded assessment.

### Landfill citation identity

evidence: concern. Targets: habitatmech:GOLD.9585ae445d.

Correct the two wrong PMIDs in both maintained notes while retaining the intended DOIs and current record semantics.

### Prepared cover soil and thermal response

graph: supported. Targets: habitatmech:GOLD.9585ae445d.

The private graph retains the imposed 10/40-degree cycle versus constant 25 degrees C at field capacity. Laboratory replication, preincubation and source-site scope remain explicit; no biological mediation is inferred.

### Urban park evidence limitation

graph: unknown. Targets: habitatmech:GOLD.046cccd783.

Existing citation identifies genuine park soil, and an experimental compaction lead exists. Without full methods, a well-supported new graph is not yet established.

## Findings

### F1: Landfill-cover notes pair two incorrect PubMed IDs with intended study DOIs

major / open / confirmed; issue key: gold-9585ae445d-landfill-note-pmid-doi-mismatch.

Both the decision and definition notes cite 17764491 beside the Cebron DOI and 18043685 beside the Hery DOI. Direct PubMed records identify the intended publications as 17714486 and 18049457. The first stored ID is an unrelated clinical study; the second pairing does not identify the intended paper.

## Recommended Actions And Acceptance Checks

### A1

Correct only the two PMIDs in each landfill maintained note and add the assessed two-edge overlay, then regenerate.

- Append actual native histories for the two note repairs and overlay.
- Inspect a forced canary before complete regeneration; preserve source, identity, definition and parent semantics.
- Pass affected tests, strict target, overlay/history, evidence, ontology, reproduction and site checks; record any unavailable publication gate and preserved TSV formatting diagnostic.
- Save a linked native finding disposition based on the applied bytes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/city_park.yaml; data/habitats/terrestrial/cover_soil.yaml; Whole records; GOLD rows 543/990, decisions 139/889, definitions 136/145, label exclusions 55/61, PATHS 1292/2395; exact native source-parent resolver | supports | Both minted identities are UNGROUNDED/REVIEWED soil materials, distinct from whole parks or landfills. City park retains nine ORGANISM assertions over two GOLD nodes; cover soil retains one over one node. Separate biosample-context counts 142/34 are not substituted for those assertions. No source triad rows, characteristic-taxon projection or current graph is present. Definition parent ADD/REPLACE semantics produce the intended soil parent. Bounded ignored-inclusive owner and directly targeted native-review searches found no preceding owner or review. |
| E2 | https://www.ars.usda.gov/ARSUserFiles/41695/Reprints/34.pdf; Spokas and Bogner, DOI 10.1016/j.wasman.2009.12.018, PMID 20096554; original PDF Methods 2.1-2.5, Results 3.5 and visually inspected Figure 5A | supports | Six cover-soil types from two California landfills were prepared for triplicate serum-vial experiments. At field capacity, daily 10/40-degree temperature cycling lowered methane oxidation relative to constant 25 degrees C. The candidate retains this intervention and response without identifying a microbial mediator or translating the assay into field emissions. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/17714486/; https://pubmed.ncbi.nlm.nih.gov/18049457/; https://pubmed.ncbi.nlm.nih.gov/17764491/; Direct PubMed title, author and DOI fields, crosschecked with CBORG Valency metadata and publisher records | supports | The two landfill note DOIs map to PMIDs 17714486 and 18049457. Stored 17764491 instead identifies an unrelated intestinal-citrulline diagnostic paper. Stored 18043685 was unavailable through attempted lookups; nonexistence is not claimed. The verified DOI pairing establishes the required correction. The original habitat definition and source-context distinctions remain supported; no new taxon mechanism is inferred from the cited abstracts. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/24288063/; Li et al. urban-park compaction study: public abstract, publisher subscription preview and legal full-text access ladder | supports | The abstract reports a controlled compaction and denitrification experiment in park soil, including different aerobic and anaerobic responses. Full methods could not be retrieved through the attempted library, legal full-text ladder and publisher access. No graph is applied from abstract-only experimental detail. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/25274366/; Ramirez et al. Central Park study: public bibliographic identity and abstract | supports | The source currently cited by city-park notes has the correct PMID-to-DOI pairing and directly addresses Central Park soils. This confirms the cited habitat context without establishing a controlled causal mechanism. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2406; New issue body and OPEN-state readback | supports | The exact citation-identity finding was filed after open/closed issue searches. The proposed correction changes two IDs in each of two maintained notes, preserving definition, hierarchy, source units and decision semantics. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The private landfill candidate does not yet increase maintained coverage; city park remains a gap, not a completed enrichment.
- Two landfill sites supply six cover-soil types; incubation replicates are not independent site replication.
- Only field-capacity Figure 5A is selected. The driest Methods value 1400 kPa differs from the Figure 5C label 1500 kPa; those conditions are excluded.
- Broader normalized temperature/moisture analyses have inconsistent replicate counts in the source; they are not selected for the graph.
- Original USDA-hosted PDF retains an Elsevier copyright notice without a verified reusable license. It stays private and no full-text upload was attempted. Public citation metadata has separate shared-library registration receipts; no blanket shared status is claimed.
- The source causal mechanism is explicitly unknown. No exact microbial strain, gene or protein is assigned.
- Park screening also inspected observational Yangzhou trampling classes and experimental Florence/Hefei stand descriptions; neither establishes an applicable controlled park-soil mechanism. Roadside Somerville soils are not automatically park soils.
- Source-dependent park methods remain unavailable; provider lookup failures do not establish that no usable paper exists.
- Complete table and source-projection checks do not reanalyze underlying GOLD genomes or establish characteristic microbial presence.
- Trusted-base whitespace checking previously reported preserved empty TSV fields in an earlier citation-repair row. No clean branch-wide result or full publication QC is claimed.
- Exact historical input bytes verified at 5b57805a185e303364d83711264b4e737500fbb8.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T192225Z-city-park-landfill-cover-causal-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'City-park and landfill-cover soils: causal evidence and citation audit'
started_at: '2026-12-10T19:20:14Z'
finished_at: '2026-12-10T19:22:25Z'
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
summary: The private landfill-cover graph has inspected primary support for temperature
  cycling and methane oxidation. Two incorrect citation identifiers require repair
  in maintained notes. City-park soil remains evidence limited because full experimental
  methods were unavailable. No graph has yet been applied; full publication QC remains
  unavailable.
source:
  git_revision: 5b57805a185e303364d83711264b4e737500fbb8
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 02e7cf5aa0c6421897e623e2d6775a780bd9876f4b51c638e27865a57b282a19
    role: context
  - path: curation/term_requests.tsv
    sha256: f9bcb7c07250a1f218d9e27644bd9a67545d532d17d822e15dc33737d262d2d8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: 614f9475d024efc32771b1ae1a8eb8703159ed7d4cb1050aee85f87bbd9790b1
    role: target
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 15eb0e49c63759b01ab0c08464300c12c36841cf67fdd2b1a6829fdc00189576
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  path: data/habitats/terrestrial/city_park.yaml
  label: city park soil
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
    path: curation/causal_graphs/city_park.yaml
    role: Prospective mechanism overlay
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
    role: Prospective mechanism overlay
scope:
  description: Both whole records and native source/parent projections; exact existing
    citation identities; two prospective landfill graph edges and bounded park-evidence
    screening.
  selection: Two additional records from the frozen soil-priority inventory with no
    maintained causal graphs.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
  - habitatmech:GOLD.9585ae445d
  exclusions:
  - target: Park treatment-response graph, all landfill mechanisms, specific proteins
      or taxa and whole-field flux predictions
    reason: Park source methods remain inaccessible; the selected landfill experiment
      supports the bounded laboratory response only.
checks:
- check_id: C1
  name: Complete current target strict validation
  command: just validate-strict data/habitats/terrestrial/city_park.yaml data/habitats/terrestrial/cover_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  - habitatmech:GOLD.9585ae445d
  summary: Both complete current records scanned with zero structural errors.
- check_id: C2
  name: Private landfill graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/city-landfill-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: One private two-edge graph validated and fully read. An initial draft lacked
    the required history property; the corrected private scaffold passed without changing
    maintained files.
- check_id: C3
  name: Park experimental full methods
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: Abstract confirms a promising experiment, but source-method detail remains
    inaccessible. Park graph enrichment is not counted as completed.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.046cccd783
  - habitatmech:GOLD.9585ae445d
  summary: Earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml; data/habitats/terrestrial/cover_soil.yaml
  locator: Whole records; GOLD rows 543/990, decisions 139/889, definitions 136/145,
    label exclusions 55/61, PATHS 1292/2395; exact native source-parent resolver
  summary: Both minted identities are UNGROUNDED/REVIEWED soil materials, distinct
    from whole parks or landfills. City park retains nine ORGANISM assertions over
    two GOLD nodes; cover soil retains one over one node. Separate biosample-context
    counts 142/34 are not substituted for those assertions. No source triad rows,
    characteristic-taxon projection or current graph is present. Definition parent
    ADD/REPLACE semantics produce the intended soil parent. Bounded ignored-inclusive
    owner and directly targeted native-review searches found no preceding owner or
    review.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
  snapshot_sha256: 18125cfae103c43017a28e75108d6b4d866ac83a85ddfda5f72d70bfbd6e95f9
- evidence_id: E2
  kind: primary_source
  reference: https://www.ars.usda.gov/ARSUserFiles/41695/Reprints/34.pdf
  locator: Spokas and Bogner, DOI 10.1016/j.wasman.2009.12.018, PMID 20096554; original
    PDF Methods 2.1-2.5, Results 3.5 and visually inspected Figure 5A
  summary: Six cover-soil types from two California landfills were prepared for triplicate
    serum-vial experiments. At field capacity, daily 10/40-degree temperature cycling
    lowered methane oxidation relative to constant 25 degrees C. The candidate retains
    this intervention and response without identifying a microbial mediator or translating
    the assay into field emissions.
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
- evidence_id: E4
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24288063/
  locator: 'Li et al. urban-park compaction study: public abstract, publisher subscription
    preview and legal full-text access ladder'
  summary: The abstract reports a controlled compaction and denitrification experiment
    in park soil, including different aerobic and anaerobic responses. Full methods
    could not be retrieved through the attempted library, legal full-text ladder and
    publisher access. No graph is applied from abstract-only experimental detail.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
  snapshot_sha256: daf9cdb6dbd75f25ac78bd1625f6bd743e4584d5baf3ed5113c6e37fd29381fc
- evidence_id: E5
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/25274366/
  locator: 'Ramirez et al. Central Park study: public bibliographic identity and abstract'
  summary: The source currently cited by city-park notes has the correct PMID-to-DOI
    pairing and directly addresses Central Park soils. This confirms the cited habitat
    context without establishing a controlled causal mechanism.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
  snapshot_sha256: 06050f4300a0332c82f5f16c2c3ef9039fd472726c7913767f803b7d6eb9e8e9
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2406
  locator: New issue body and OPEN-state readback
  summary: The exact citation-identity finding was filed after open/closed issue searches.
    The proposed correction changes two IDs in each of two maintained notes, preserving
    definition, hierarchy, source units and decision semantics.
  accessed_at: '2026-12-10T19:22:25Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material versus whole facility or landscape
  outcome: supported
  target_ids:
  - habitatmech:GOLD.046cccd783
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Maintain both minted soil identities, native soil parents, source counts
    and label exclusions. No grounding or parent repair is warranted in this bounded
    assessment.
- assessment_id: A2
  area: evidence
  topic: Landfill citation identity
  outcome: concern
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E3
  - E6
  summary: Correct the two wrong PMIDs in both maintained notes while retaining the
    intended DOIs and current record semantics.
- assessment_id: A3
  area: graph
  topic: Prepared cover soil and thermal response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E2
  summary: The private graph retains the imposed 10/40-degree cycle versus constant
    25 degrees C at field capacity. Laboratory replication, preincubation and source-site
    scope remain explicit; no biological mediation is inferred.
- assessment_id: A4
  area: graph
  topic: Urban park evidence limitation
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E4
  - E5
  summary: Existing citation identifies genuine park soil, and an experimental compaction
    lead exists. Without full methods, a well-supported new graph is not yet established.
findings:
- finding_id: F1
  issue_key: gold-9585ae445d-landfill-note-pmid-doi-mismatch
  category: evidence
  severity: major
  status: open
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
actions:
- action_id: A1
  description: Correct only the two PMIDs in each landfill maintained note and add
    the assessed two-edge overlay, then regenerate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained citation or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained citation or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Maintained citation or mechanism input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append actual native histories for the two note repairs and overlay.
  - Inspect a forced canary before complete regeneration; preserve source, identity,
    definition and parent semantics.
  - Pass affected tests, strict target, overlay/history, evidence, ontology, reproduction
    and site checks; record any unavailable publication gate and preserved TSV formatting
    diagnostic.
  - Save a linked native finding disposition based on the applied bytes.
limitations:
- Same-agent assessment, not independent peer review.
- The private landfill candidate does not yet increase maintained coverage; city park
  remains a gap, not a completed enrichment.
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
- Trusted-base whitespace checking previously reported preserved empty TSV fields
  in an earlier citation-repair row. No clean branch-wide result or full publication
  QC is claimed.
- Exact historical input bytes verified at 5b57805a185e303364d83711264b4e737500fbb8.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2406
```
