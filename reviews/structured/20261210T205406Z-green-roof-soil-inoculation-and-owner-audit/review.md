# Green-roof soil: inoculation evidence, citations and material parent

- Review: 20261210T205406Z-green-roof-soil-inoculation-and-owner-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:50:23Z
- Finished UTC: 2026-12-10T20:54:06Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

A private two-edge graph supports a whole-soil inoculation effect on fungal community structure in rooftop trays. Two maintained citation notes and one enclosure-context parent require correction. Comprehensive habitat-definition assessment and full publication QC remain incomplete.

## Scope And Provenance

Whole green-roof soil record, exact source and parent context, both citation identities and every proposed graph edge.

Selection: One graphless soil-priority record from the frozen inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fb4ac6a9029d310041daba73b743da04784b528b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current target strict validation | passed | True | habitatmech:GOLD.5d6193a7b8 | One complete record scanned with zero structural errors. |
| Private graph validation | passed | True | habitatmech:GOLD.5d6193a7b8 | The inspected two-edge candidate validates with native MESOCOSM evidence. Initial invalid FIELD enum was corrected privately before this successful validation. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.5d6193a7b8 | Earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass is claimed. |

## Scientific And Domain Assessments

### Engineered rooftop soil material

identity: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Retain minted soil identity, definition and exact synonyms. Engineered rooftop soil is directly studied, but the experiment is not a comprehensive test of every material covered by the broad existing definition. Preserve the independent soil parent and remove only the guarded garden enclosure contribution.

### Unrelated citation pair

evidence: concern. Targets: habitatmech:GOLD.5d6193a7b8.

Replace the exact parenthesized pair in both authoritative notes with Metzler 2024 explicitly as green-roof soil context. Preserve every other table cell.

### Whole-soil inoculation and fungal communities

graph: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Twenty live-inoculated and twenty sterilized-inoculum trays were followed at two times with four cover conditions. The combined treatment changes measured fungal community structure; unequal dispersion prevents interpreting the PERMANOVA as an isolated centroid shift. Adjacent trays are not independent roofs. No randomized design, five replicates per cell, plant benefit or AM-only mechanism is asserted.

### Garden context parent

grounding: concern. Targets: habitatmech:GOLD.5d6193a7b8.

Add one exact-path, expected-parent exclusion. Confirm that final seeded parents equal only ENVO:00001998 and preserve source attestations and context counts.

## Findings

### F1: Green-roof soil notes cite unrelated studies

major / open / confirmed; issue key: gold-5d6193a7b8-green-roof-unrelated-citations.

Both maintained notes pair a podocyte-study PMID with a different manure-study DOI. Neither establishes the target context; the references propagate into generated curation history.

### F2: Garden enclosure is not a broader soil-material class

major / open / confirmed; issue key: gold-5d6193a7b8-green-roof-garden-context-parent.

The exact GOLD context path contributes garden as a strict parent of green-roof soil. The committed garden definition describes an enclosure, whereas this target denotes soil material.

## Recommended Actions And Acceptance Checks

### A1

Apply the two-edge graph, two exact citation-note replacements and one guarded context-parent exclusion, then regenerate.

- Append four native histories.
- Inspect an actual forced canary and preserve all fields except graph, history and the one excluded parent.
- Verify exact table changes, corpus reproduction, affected tests including parent integrity, strict record, overlays/history, ontology/evidence and generated site.
- Save applied dispositions and retain explicit scientific and publication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Whole record; GOLD row 1645, decision 596, definition 311, label exclusion 140 and PATHS 1969; biosample row 483 and triad rows 1007-1009 | supports | One GOLD node 7135 has zero raw assertion counts, omitted from the generated attestation. The separate 24-biosample context and one-sample/one-study triad remain distinct units. Urban biome, building roof and soil occupy broad, local and medium slots; none is adopted as identity. Minted green-roof soil identity, synonyms, definition and UNGROUNDED/REVIEWED lifecycle are retained. Bounded ignored-inclusive owner and review searches found no preceding target overlay or review. |
| E2 | https://doi.org/10.1111/nph.19526; Metzler et al. 2024, PMID 38294152; original PDF pages 1-7 text, entire Methods and Results and selected Discussion; original pages 3, 5 and 6 visually inspected | supports | Forty rooftop trays compared equal-volume live native prairie-soil inoculum with sterilized inoculum across four cover conditions. Targeted fungal small-subunit rRNA gene profiles at two times differed with inoculation. Whole-soil transfer, sterilization and cover interactions constrain inference to the combined treatment. No plant benefit, root colonization, gene expression or protein mechanism is inferred. |
| E3 | https://doi.org/10.1111/nph.19526; Original Results and Figure 2 on PDF page 6; Methods statistical analysis | supports | Tray-blocked PERMANOVA reports inoculation P &lt; 0.001 and R-squared 0.06. Inoculated 2016 communities also have lower dispersion than every other year-by-inoculation group, P &lt; 0.001. The result is not interpreted as a pure centroid shift. NMDS stress is 0.24. Contradictory richness wording and the 66-percent/44-percent establishment arithmetic are excluded from causal claims. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/; Exact CBORG Valency identifier lookups and returned titles/DOIs | supports | PMID 27528551 is a podocyte B7-1 receptor study, DOI 10.1016/j.kint.2016.06.022. DOI 10.1038/ismej.2016.103 is a swine-manure/housefly-larvae antibiotic-resistome study, PMID 27458785. Neither supplies green-roof soil evidence. |
| E5 | curation/gold_parent_exclusions.tsv; Native ingest_gold counterfactual; exact path Environmental &gt; Terrestrial &gt; Soil &gt; Garden &gt; Green roof; committed garden and soil definitions | supports | Garden ENVO:00000011 is an enclosure, not a strictly broader material class. The native counterfactual removes its GOLD contribution and changes only parent bookkeeping. Soil ENVO:00001998 comes independently from the curated definition at the later seeding stage and must remain in the actual canary. The whole garden record was read for context; its own parent hierarchy is outside this change. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2414; Issue #2414, complete body and OPEN-state readback | supports | Records two unrelated identifiers in both maintained notes and the bounded replacement acceptance criteria. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2415; Issue #2415, complete body and OPEN-state readback | supports | Records the enclosure-versus-material parent mismatch and exact guarded exclusion acceptance criteria. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- One adjacent 40-tray rooftop installation is not forty independent roofs; movement between trays and preexisting Sedum microbiomes may influence assembly.
- Whole rhizosphere soil transfers other microbes. Sterilization can alter chemistry. An isolated AM-fungal intervention is not established.
- SSU rRNA gene profiles do not measure fungal transcription, absolute biomass, activity or root colonization.
- Sampling years 2014 and 2016 differ from the aerial-source 2017 collection. The latter is a qualitative source comparison, not a contemporaneous experimental control or dispersal manipulation.
- The original source contains inconsistent richness wording and establishment percentages. These are retained as limitations and excluded from graph claims. Supplementary tables and all references were not reviewed.
- Read scope is original-derived pages 1-7, including entire Methods and Results and selected Discussion. Original pages 3, 5 and 6 were visually inspected; Figure 3 was not visually inspected.
- The Wiley TDM original is private. Copyright is present and no redistribution license was established; no upload was attempted. Three exact Valency metadata objects have verified durable local imports with Drive publication pending, exit 2. No source is claimed shared.
- Library get failed to retrieve the paper; the native fulltext ladder selected an OpenAlex Wiley PDF URL that returned HTTP 403. The configured Wiley TDM fallback retrieved and hash-verified the original.
- Initial PyMuPDF dependency resolution failed without repository changes; an existing cached PyMuPDF 1.26.6 runtime rendered the inspected pages successfully.
- Full underlying GOLD organism and sample records were not reanalyzed. The separate biosample and triad inventories do not increase the zero-count source assertion.
- The whole garden record was read as parent context. Its own source merging and parent claims are outside the target assessment and are not declared corrected.
- The current definition is supported as rooftop engineered-soil context, but comprehensive material-class applicability and all defining clauses remain incompletely assessed.
- Earlier publication/tag refusal remains in force without retry; native full-QC completion is unavailable.
- Exact historical input bytes verified at fb4ac6a9029d310041daba73b743da04784b528b.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T205406Z-green-roof-soil-inoculation-and-owner-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Green-roof soil: inoculation evidence, citations and material parent'
started_at: '2026-12-10T20:50:23Z'
finished_at: '2026-12-10T20:54:06Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial assessment by the curation agent; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: A private two-edge graph supports a whole-soil inoculation effect on fungal
  community structure in rooftop trays. Two maintained citation notes and one enclosure-context
  parent require correction. Comprehensive habitat-definition assessment and full
  publication QC remain incomplete.
source:
  git_revision: fb4ac6a9029d310041daba73b743da04784b528b
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7e97775708536fb9bf871eb12397dcd5eb93c1f84250dd2300773188c140ff7b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: d0a426a0e078d195302446ee2a46943e6c4decc702a5400cb9d65aba13f7a954
    role: context
  - path: curation/term_requests.tsv
    sha256: 7f048a1bca8f24aab83b7215ba855333320efae2559f2f9f98d52bef2911feaf
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/garden.yaml
    sha256: e1e635fed4e4fb051693f520bb47fe24a68fa7a1082dad07a35d213af3d123e9
    role: context
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 9240a43737a3850843bef33c6f66778f79f59ce6eb8cce357f7a51b7716289f7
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
- target_id: habitatmech:GOLD.5d6193a7b8
  path: data/habitats/terrestrial/green_roof.yaml
  label: green roof soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/terrestrial/garden.yaml
    role: Native identity, source, contextual parent or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole green-roof soil record, exact source and parent context, both
    citation identities and every proposed graph edge.
  selection: One graphless soil-priority record from the frozen inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
  exclusions:
  - target: Universal roof benefits, isolated fungal mechanisms, root colonization,
      generalized richness, species and protein instances
    reason: The combined whole-soil treatment supports a bounded DNA-community response
      only.
checks:
- check_id: C1
  name: Whole current target strict validation
  command: just validate-strict data/habitats/terrestrial/green_roof.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: One complete record scanned with zero structural errors.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/green-roof-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The inspected two-edge candidate validates with native MESOCOSM evidence.
    Initial invalid FIELD enum was corrected privately before this successful validation.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: Earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Whole record; GOLD row 1645, decision 596, definition 311, label exclusion
    140 and PATHS 1969; biosample row 483 and triad rows 1007-1009
  summary: One GOLD node 7135 has zero raw assertion counts, omitted from the generated
    attestation. The separate 24-biosample context and one-sample/one-study triad
    remain distinct units. Urban biome, building roof and soil occupy broad, local
    and medium slots; none is adopted as identity. Minted green-roof soil identity,
    synonyms, definition and UNGROUNDED/REVIEWED lifecycle are retained. Bounded ignored-inclusive
    owner and review searches found no preceding target overlay or review.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
  snapshot_sha256: 678a3e997aa48ad3e20cc4d745b94f1d881661acfa6da44415fa025babe0cb64
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/nph.19526
  locator: Metzler et al. 2024, PMID 38294152; original PDF pages 1-7 text, entire
    Methods and Results and selected Discussion; original pages 3, 5 and 6 visually
    inspected
  summary: Forty rooftop trays compared equal-volume live native prairie-soil inoculum
    with sterilized inoculum across four cover conditions. Targeted fungal small-subunit
    rRNA gene profiles at two times differed with inoculation. Whole-soil transfer,
    sterilization and cover interactions constrain inference to the combined treatment.
    No plant benefit, root colonization, gene expression or protein mechanism is inferred.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
  snapshot_sha256: fc45e9964a7782d10821b91022b6a461a2fb5883a19e057975534aa56893a21b
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.19526
  locator: Original Results and Figure 2 on PDF page 6; Methods statistical analysis
  summary: Tray-blocked PERMANOVA reports inoculation P < 0.001 and R-squared 0.06.
    Inoculated 2016 communities also have lower dispersion than every other year-by-inoculation
    group, P < 0.001. The result is not interpreted as a pure centroid shift. NMDS
    stress is 0.24. Contradictory richness wording and the 66-percent/44-percent establishment
    arithmetic are excluded from causal claims.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
  snapshot_sha256: d999c30308d11c25fbeae3d66ccf2bbb08623c9de6d3efacd13ce699c32e5cd0
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/
  locator: Exact CBORG Valency identifier lookups and returned titles/DOIs
  summary: PMID 27528551 is a podocyte B7-1 receptor study, DOI 10.1016/j.kint.2016.06.022.
    DOI 10.1038/ismej.2016.103 is a swine-manure/housefly-larvae antibiotic-resistome
    study, PMID 27458785. Neither supplies green-roof soil evidence.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
  snapshot_sha256: 1e640dbf3697f1966344c64fcf23803a0fccf349b6efe1d087f161d5c5b96af2
- evidence_id: E5
  kind: record_content
  reference: curation/gold_parent_exclusions.tsv
  locator: Native ingest_gold counterfactual; exact path Environmental > Terrestrial
    > Soil > Garden > Green roof; committed garden and soil definitions
  summary: Garden ENVO:00000011 is an enclosure, not a strictly broader material class.
    The native counterfactual removes its GOLD contribution and changes only parent
    bookkeeping. Soil ENVO:00001998 comes independently from the curated definition
    at the later seeding stage and must remain in the actual canary. The whole garden
    record was read for context; its own parent hierarchy is outside this change.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
  snapshot_sha256: e92f1544501e48b78ec68b9e07a3eed83c2259775ea59e7e9a8cfa2fbee9d728
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2414
  locator: 'Issue #2414, complete body and OPEN-state readback'
  summary: Records two unrelated identifiers in both maintained notes and the bounded
    replacement acceptance criteria.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2415
  locator: 'Issue #2415, complete body and OPEN-state readback'
  summary: Records the enclosure-versus-material parent mismatch and exact guarded
    exclusion acceptance criteria.
  accessed_at: '2026-12-10T20:54:06Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Engineered rooftop soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain minted soil identity, definition and exact synonyms. Engineered
    rooftop soil is directly studied, but the experiment is not a comprehensive test
    of every material covered by the broad existing definition. Preserve the independent
    soil parent and remove only the guarded garden enclosure contribution.
- assessment_id: A2
  area: evidence
  topic: Unrelated citation pair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Replace the exact parenthesized pair in both authoritative notes with Metzler
    2024 explicitly as green-roof soil context. Preserve every other table cell.
- assessment_id: A3
  area: graph
  topic: Whole-soil inoculation and fungal communities
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E2
  - E3
  summary: Twenty live-inoculated and twenty sterilized-inoculum trays were followed
    at two times with four cover conditions. The combined treatment changes measured
    fungal community structure; unequal dispersion prevents interpreting the PERMANOVA
    as an isolated centroid shift. Adjacent trays are not independent roofs. No randomized
    design, five replicates per cell, plant benefit or AM-only mechanism is asserted.
- assessment_id: A4
  area: grounding
  topic: Garden context parent
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E5
  - E7
  summary: Add one exact-path, expected-parent exclusion. Confirm that final seeded
    parents equal only ENVO:00001998 and preserve source attestations and context
    counts.
findings:
- finding_id: F1
  issue_key: gold-5d6193a7b8-green-roof-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Green-roof soil notes cite unrelated studies
  description: Both maintained notes pair a podocyte-study PMID with a different manure-study
    DOI. Neither establishes the target context; the references propagate into generated
    curation history.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Neither identifier supports green-roof soil context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2414
- finding_id: F2
  issue_key: gold-5d6193a7b8-green-roof-garden-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Garden enclosure is not a broader soil-material class
  description: The exact GOLD context path contributes garden as a strict parent of
    green-roof soil. The committed garden definition describes an enclosure, whereas
    this target denotes soil material.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded GOLD context-parent exclusion
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: Containing spatial context cannot supply a strictly broader
    material parent.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2415
actions:
- action_id: A1
  description: Apply the two-edge graph, two exact citation-note replacements and
    one guarded context-parent exclusion, then regenerate.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Maintained mechanism, citation or parent input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained mechanism, citation or parent input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained mechanism, citation or parent input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained mechanism, citation or parent input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append four native histories.
  - Inspect an actual forced canary and preserve all fields except graph, history
    and the one excluded parent.
  - Verify exact table changes, corpus reproduction, affected tests including parent
    integrity, strict record, overlays/history, ontology/evidence and generated site.
  - Save applied dispositions and retain explicit scientific and publication limits.
limitations:
- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- One adjacent 40-tray rooftop installation is not forty independent roofs; movement
  between trays and preexisting Sedum microbiomes may influence assembly.
- Whole rhizosphere soil transfers other microbes. Sterilization can alter chemistry.
  An isolated AM-fungal intervention is not established.
- SSU rRNA gene profiles do not measure fungal transcription, absolute biomass, activity
  or root colonization.
- Sampling years 2014 and 2016 differ from the aerial-source 2017 collection. The
  latter is a qualitative source comparison, not a contemporaneous experimental control
  or dispersal manipulation.
- The original source contains inconsistent richness wording and establishment percentages.
  These are retained as limitations and excluded from graph claims. Supplementary
  tables and all references were not reviewed.
- Read scope is original-derived pages 1-7, including entire Methods and Results and
  selected Discussion. Original pages 3, 5 and 6 were visually inspected; Figure 3
  was not visually inspected.
- The Wiley TDM original is private. Copyright is present and no redistribution license
  was established; no upload was attempted. Three exact Valency metadata objects have
  verified durable local imports with Drive publication pending, exit 2. No source
  is claimed shared.
- Library get failed to retrieve the paper; the native fulltext ladder selected an
  OpenAlex Wiley PDF URL that returned HTTP 403. The configured Wiley TDM fallback
  retrieved and hash-verified the original.
- Initial PyMuPDF dependency resolution failed without repository changes; an existing
  cached PyMuPDF 1.26.6 runtime rendered the inspected pages successfully.
- Full underlying GOLD organism and sample records were not reanalyzed. The separate
  biosample and triad inventories do not increase the zero-count source assertion.
- The whole garden record was read as parent context. Its own source merging and parent
  claims are outside the target assessment and are not declared corrected.
- The current definition is supported as rooftop engineered-soil context, but comprehensive
  material-class applicability and all defining clauses remain incompletely assessed.
- Earlier publication/tag refusal remains in force without retry; native full-QC completion
  is unavailable.
- Exact historical input bytes verified at fb4ac6a9029d310041daba73b743da04784b528b.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2414
- https://github.com/CultureBotAI/HabitatMech/issues/2415
```
