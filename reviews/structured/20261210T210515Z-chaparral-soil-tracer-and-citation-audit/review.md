# Chaparral soil: nitrogen tracers, citations and contextual area label

- Review: 20261210T210515Z-chaparral-soil-tracer-and-citation-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T21:02:53Z
- Finished UTC: 2026-12-10T21:05:15Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

A private four-edge graph represents nitrate and ammonium tracer nitrogen reaching nitric oxide in wetted chaparral soil. Two maintained notes require citation and contextual-label corrections. The source does not isolate microbial mediators or establish every existing definition clause; full publication QC remains incomplete.

## Scope And Provenance

Whole chaparral soil record, exact source and parent context, citation identities, contextual ontology name and every prospective graph edge.

Selection: Next graphless soil-priority record from the frozen inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ef0f5424465fb4d0dd2cdc6cc6c3e6f085f93cc9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current target strict validation | passed | True | habitatmech:GOLD.0d8c6b3ef1 | One whole record scanned with zero structural errors. |
| Private graph validation | passed | True | habitatmech:GOLD.0d8c6b3ef1 | One four-edge graph validates; all four nodes and edges inspected. |
| Exact contextual ontology labels | passed | True | habitatmech:GOLD.0d8c6b3ef1 | OAK and committed ontology agree on chaparral area and soil. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.0d8c6b3ef1 | Earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass is claimed. |

## Scientific And Domain Assessments

### Chaparral soil material

identity: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Retain the minted soil-material identity, independent soil parent, definition and synonym. The source studies chamise-understory soil at a chaparral transition site. Seasonal dryness is supported locally; specific litter and fire-regime clauses are not comprehensively established for all members.

### Unrelated reference pair

evidence: concern. Targets: habitatmech:GOLD.0d8c6b3ef1.

Replace the exact unrelated pair in each maintained note with the Krichels DOI explicitly as chaparral-soil context. Preserve every other table cell.

### Nitrogen-source conversion to NO

graph: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Two context edges identify the separate nitrate and ammonium amendments; two result edges represent labeled nitrogen reaching emitted NO. Four passive-sampler shrubs are not the eight shrubs of the dose-gradient experiment or the desert site. Collection windows, isotope-index limitations and unresolved biological versus chemical steps remain explicit.

### Contextual ENVO area

nomenclature: concern. Targets: habitatmech:GOLD.0d8c6b3ef1.

Replace only chaparral biome itself with chaparral area itself in the two notes. Preserve ENVO:00000301 as contextual prose and do not make it soil identity or a parent.

## Findings

### F1: Chaparral soil notes cite unrelated studies

major / open / confirmed; issue key: gold-0d8c6b3ef1-chaparral-unrelated-citations.

Decision and term-request notes pair a podocyte PMID with a different manure-study DOI. Neither establishes chaparral soil; both propagate into generated history.

### F2: Contextual area identifier is called a biome

minor / open / confirmed; issue key: gold-0d8c6b3ef1-chaparral-context-area-label.

The same notes describe ENVO:00000301 as the chaparral biome; its canonical label is chaparral area. The actual minted soil identity and parent are already distinct and need no change.

## Recommended Actions And Acceptance Checks

### A1

Apply the four-edge tracer graph and two notes-only repairs, then regenerate.

- Append three native histories.
- Inspect the actual forced canary and preserve every field except graph and projected history.
- Verify exact note-cell changes, full reproduction, affected tests, strict target, overlays/history, ontology/evidence and regenerated site.
- Save both applied finding dispositions while retaining definition and publication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chaparral.yaml; Whole record; GOLD row 1638, decision 192, definition 269, label exclusion 122 and PATHS 1371; biosample row 356; native source/parent resolution | supports | Two GOLD nodes 6888 and 6889 have zero raw assertions, omitted in the generated attestation. The separate inventory has 47 biosamples for this path; no exact-path triad rows were found in the committed triad inventory. Preserve units, mint, soil parent, definition, synonym and UNGROUNDED/REVIEWED lifecycle. Bounded ignored-inclusive owner/review searches found no preceding target graph or native review. |
| E2 | https://doi.org/10.1007/s10533-022-00896-x; Krichels et al. 2022; original PDF full Methods, Results and Discussion, Tables 1-2; original pages 4, 8 and 11 visually inspected | supports | At a chamise-dominated coastal-sage-scrub/chaparral transition site, a passive-sampler experiment under four shrubs supplied isotope-labeled nitrate or ammonium with water and detected tracer nitrogen in NO. Source identity is verified by original title, authors and DOI; no PMID was inferred from near-match searches. |
| E3 | https://doi.org/10.1007/s10533-022-00896-x; Figure 4b and 4d, original PDF page 11, plus Results on page 8 and Methods on page 4 | supports | Nitrate-derived tracer nitrogen appears in chaparral NO during the first 0-15-minute collection window; ammonium-derived tracer nitrogen appears during the 15-minute to 12-hour window. The isotope measurements are indices, not absolute emitted-gas isotope values or source fractions. No exclusive microbial mechanism, exact onset time or microbial taxon is established. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/; Exact CBORG Valency lookups reused from the preceding green-roof investigation | supports | PMID 27528551 concerns podocyte B7-1 receptors and DOI 10.1038/ismej.2016.103 concerns swine-manure/housefly-larvae antibiotic resistance, PMID 27458785. Neither supports chaparral-soil context. |
| E5 | http://purl.obolibrary.org/obo/ENVO_00000301; Exact OAK labels through sqlite:obo:envo, and committed ontology_terms.tsv | supports | ENVO:00000301 is chaparral area; ENVO:00001998 is soil. The area is contextual and is not adopted as the minted soil identity or a new parent. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2416; Issue #2416, complete body and OPEN-state readback | supports | Records the unrelated pair and inaccurate contextual ontology name in the same two maintained note cells, with notes-only acceptance criteria. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- Four shrubs within one transition-site experiment do not establish replication across independent chaparral ecosystems. Interspace soils were excluded.
- Water and nitrogen were supplied together. Tracer conversion is not an isolated effect of moisture on a specific microbial process. No random allocation is asserted.
- Nitrate and ammonium automated flux measurements occurred on successive days. The passive isotope experiment is described separately; a simultaneous chemical-form-only effect is not inferred from detection windows.
- The isotope values are indices because of collection and analytical fractionation. They are not absolute emitted-gas isotopic composition, source fractions or conversion rates.
- The ex-situ Pseudomonas aureofaciens denitrifier assay is an analytical reagent, not evidence of that organism in soil. No species, gene or protein instance is assigned.
- Nitrate-derived NO can involve microbial and chemical steps. The source does not isolate their relative contributions, and the graph does not assert an exclusive denitrification or nitrification mechanism.
- The source states 500 mL in 20-cm-diameter collars as seven mm rainfall; that equivalence is not used. The Methods final-10-second N2O averaging description differs from the Figure 2 final-30-second caption. Table 1 ambient NO units/error values also differ from Results wording. None of these affected quantities supports a graph claim.
- Dose-gradient levels lack within-level replication in the described eight-shrub design; two chaparral nitrate collars were omitted because of a sample-loop block. These data are not pooled with the four-shrub tracer experiment.
- The full original Methods, Results and Discussion, Tables 1-2 and selected original pages 4, 8 and 11 were inspected. References, supplementary tables and underlying Dryad data were not comprehensively reviewed.
- The original publisher PDF explicitly grants CC BY 4.0. Its verified local library object and the exact OAK label artifact are durable with Drive publication pending, exit 2; no shared status is claimed. Earlier reused Valency metadata objects are also durable and pending.
- The literature catalog returned no selected PDF and get failed; the native fulltext ladder retrieved the publisher PDF through OpenAlex OA. Exact-title Valency discovery returned only semantic near matches, so none was assigned to this DOI.
- Full underlying GOLD organism and biosample records were not reanalyzed. The separate 47-biosample context is not added to the omitted zero-count assertion; no exact-path triad row was present in the inspected committed inventory.
- Existing sclerophyllous-litter and periodic-fire definition clauses remain incompletely assessed across the habitat; scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry; full native QC is unavailable.
- Exact historical input bytes verified at ef0f5424465fb4d0dd2cdc6cc6c3e6f085f93cc9.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T210515Z-chaparral-soil-tracer-and-citation-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Chaparral soil: nitrogen tracers, citations and contextual area label'
started_at: '2026-12-10T21:02:53Z'
finished_at: '2026-12-10T21:05:15Z'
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
summary: A private four-edge graph represents nitrate and ammonium tracer nitrogen
  reaching nitric oxide in wetted chaparral soil. Two maintained notes require citation
  and contextual-label corrections. The source does not isolate microbial mediators
  or establish every existing definition clause; full publication QC remains incomplete.
source:
  git_revision: ef0f5424465fb4d0dd2cdc6cc6c3e6f085f93cc9
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 52c1fc3529a37998b2198af579cb1d066a4700b002b38addf96312491ffc8a1a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: cace29dd3a3d8d95b17090f325332444dd3bdf5d582a36fb93cba08c431cec3a
    role: context
  - path: curation/term_requests.tsv
    sha256: d4e73f7dc551452bad2f34b4faedd3bd68a25217256e87f2410ac2a75f57aab5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 41db0bfe0a3e7805c1dc8e5e97e8a61e5823abfef3bfc3c55b7099f7e6a6d8b9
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
- target_id: habitatmech:GOLD.0d8c6b3ef1
  path: data/habitats/terrestrial/chaparral.yaml
  label: chaparral soil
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
    path: curation/causal_graphs/chaparral.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole chaparral soil record, exact source and parent context, citation
    identities, contextual ontology name and every prospective graph edge.
  selection: Next graphless soil-priority record from the frozen inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  exclusions:
  - target: Exclusive enzymatic pathways, microbial abundance or identity, protein
      instances, universal fire/drought effects and nitrogen budgets
    reason: Selected original evidence establishes bounded tracer conversion, with
      unresolved biological and chemical contributions.
checks:
- check_id: C1
  name: Whole current target strict validation
  command: just validate-strict data/habitats/terrestrial/chaparral.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: One whole record scanned with zero structural errors.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/chaparral-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: One four-edge graph validates; all four nodes and edges inspected.
- check_id: C3
  name: Exact contextual ontology labels
  command: uv run runoak -i sqlite:obo:envo labels ENVO:00000301 ENVO:00001998 -O
    json
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: OAK and committed ontology agree on chaparral area and soil.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chaparral.yaml
  locator: Whole record; GOLD row 1638, decision 192, definition 269, label exclusion
    122 and PATHS 1371; biosample row 356; native source/parent resolution
  summary: Two GOLD nodes 6888 and 6889 have zero raw assertions, omitted in the generated
    attestation. The separate inventory has 47 biosamples for this path; no exact-path
    triad rows were found in the committed triad inventory. Preserve units, mint,
    soil parent, definition, synonym and UNGROUNDED/REVIEWED lifecycle. Bounded ignored-inclusive
    owner/review searches found no preceding target graph or native review.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: f65cdf1b7a4184ffd964eeaf1059875d6674715b4e3c5c52e801f7a1bf28461b
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-022-00896-x
  locator: Krichels et al. 2022; original PDF full Methods, Results and Discussion,
    Tables 1-2; original pages 4, 8 and 11 visually inspected
  summary: At a chamise-dominated coastal-sage-scrub/chaparral transition site, a
    passive-sampler experiment under four shrubs supplied isotope-labeled nitrate
    or ammonium with water and detected tracer nitrogen in NO. Source identity is
    verified by original title, authors and DOI; no PMID was inferred from near-match
    searches.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 30320a46d1a9cf592a837da15a04bc3468a1218340b13e5d02ef5c39a7a2b960
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-022-00896-x
  locator: Figure 4b and 4d, original PDF page 11, plus Results on page 8 and Methods
    on page 4
  summary: Nitrate-derived tracer nitrogen appears in chaparral NO during the first
    0-15-minute collection window; ammonium-derived tracer nitrogen appears during
    the 15-minute to 12-hour window. The isotope measurements are indices, not absolute
    emitted-gas isotope values or source fractions. No exclusive microbial mechanism,
    exact onset time or microbial taxon is established.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 1823a42d1d8ada1bb6f0e06444539beb9542a4be81be67e3b1064b5526c757b2
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/
  locator: Exact CBORG Valency lookups reused from the preceding green-roof investigation
  summary: PMID 27528551 concerns podocyte B7-1 receptors and DOI 10.1038/ismej.2016.103
    concerns swine-manure/housefly-larvae antibiotic resistance, PMID 27458785. Neither
    supports chaparral-soil context.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 1e640dbf3697f1966344c64fcf23803a0fccf349b6efe1d087f161d5c5b96af2
- evidence_id: E5
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00000301
  locator: Exact OAK labels through sqlite:obo:envo, and committed ontology_terms.tsv
  summary: ENVO:00000301 is chaparral area; ENVO:00001998 is soil. The area is contextual
    and is not adopted as the minted soil identity or a new parent.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2416
  locator: 'Issue #2416, complete body and OPEN-state readback'
  summary: Records the unrelated pair and inaccurate contextual ontology name in the
    same two maintained note cells, with notes-only acceptance criteria.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Chaparral soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the minted soil-material identity, independent soil parent, definition
    and synonym. The source studies chamise-understory soil at a chaparral transition
    site. Seasonal dryness is supported locally; specific litter and fire-regime clauses
    are not comprehensively established for all members.
- assessment_id: A2
  area: evidence
  topic: Unrelated reference pair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Replace the exact unrelated pair in each maintained note with the Krichels
    DOI explicitly as chaparral-soil context. Preserve every other table cell.
- assessment_id: A3
  area: graph
  topic: Nitrogen-source conversion to NO
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E2
  - E3
  summary: Two context edges identify the separate nitrate and ammonium amendments;
    two result edges represent labeled nitrogen reaching emitted NO. Four passive-sampler
    shrubs are not the eight shrubs of the dose-gradient experiment or the desert
    site. Collection windows, isotope-index limitations and unresolved biological
    versus chemical steps remain explicit.
- assessment_id: A4
  area: nomenclature
  topic: Contextual ENVO area
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E5
  - E6
  summary: Replace only chaparral biome itself with chaparral area itself in the two
    notes. Preserve ENVO:00000301 as contextual prose and do not make it soil identity
    or a parent.
findings:
- finding_id: F1
  issue_key: gold-0d8c6b3ef1-chaparral-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Chaparral soil notes cite unrelated studies
  description: Decision and term-request notes pair a podocyte PMID with a different
    manure-study DOI. Neither establishes chaparral soil; both propagate into generated
    history.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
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
  normalization_reason: Unrelated identifiers cannot support the target habitat context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2416
- finding_id: F2
  issue_key: gold-0d8c6b3ef1-chaparral-context-area-label
  category: nomenclature
  severity: minor
  status: open
  certainty: confirmed
  title: Contextual area identifier is called a biome
  description: The same notes describe ENVO:00000301 as the chaparral biome; its canonical
    label is chaparral area. The actual minted soil identity and parent are already
    distinct and need no change.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  field_paths:
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained contextual ontology name
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained contextual ontology name
  rule_id: 'AGENTS.md: grounding target and label correspondence'
  native_severity: minor
  normalization_reason: Correct the contextual ontology name without changing the
    identifier or soil identity.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2416
actions:
- action_id: A1
  description: Apply the four-edge tracer graph and two notes-only repairs, then regenerate.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Maintained mechanism or evidence input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained mechanism or evidence input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained mechanism or evidence input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append three native histories.
  - Inspect the actual forced canary and preserve every field except graph and projected
    history.
  - Verify exact note-cell changes, full reproduction, affected tests, strict target,
    overlays/history, ontology/evidence and regenerated site.
  - Save both applied finding dispositions while retaining definition and publication
    limits.
limitations:
- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- Four shrubs within one transition-site experiment do not establish replication across
  independent chaparral ecosystems. Interspace soils were excluded.
- Water and nitrogen were supplied together. Tracer conversion is not an isolated
  effect of moisture on a specific microbial process. No random allocation is asserted.
- Nitrate and ammonium automated flux measurements occurred on successive days. The
  passive isotope experiment is described separately; a simultaneous chemical-form-only
  effect is not inferred from detection windows.
- The isotope values are indices because of collection and analytical fractionation.
  They are not absolute emitted-gas isotopic composition, source fractions or conversion
  rates.
- The ex-situ Pseudomonas aureofaciens denitrifier assay is an analytical reagent,
  not evidence of that organism in soil. No species, gene or protein instance is assigned.
- Nitrate-derived NO can involve microbial and chemical steps. The source does not
  isolate their relative contributions, and the graph does not assert an exclusive
  denitrification or nitrification mechanism.
- The source states 500 mL in 20-cm-diameter collars as seven mm rainfall; that equivalence
  is not used. The Methods final-10-second N2O averaging description differs from
  the Figure 2 final-30-second caption. Table 1 ambient NO units/error values also
  differ from Results wording. None of these affected quantities supports a graph
  claim.
- Dose-gradient levels lack within-level replication in the described eight-shrub
  design; two chaparral nitrate collars were omitted because of a sample-loop block.
  These data are not pooled with the four-shrub tracer experiment.
- The full original Methods, Results and Discussion, Tables 1-2 and selected original
  pages 4, 8 and 11 were inspected. References, supplementary tables and underlying
  Dryad data were not comprehensively reviewed.
- The original publisher PDF explicitly grants CC BY 4.0. Its verified local library
  object and the exact OAK label artifact are durable with Drive publication pending,
  exit 2; no shared status is claimed. Earlier reused Valency metadata objects are
  also durable and pending.
- The literature catalog returned no selected PDF and get failed; the native fulltext
  ladder retrieved the publisher PDF through OpenAlex OA. Exact-title Valency discovery
  returned only semantic near matches, so none was assigned to this DOI.
- Full underlying GOLD organism and biosample records were not reanalyzed. The separate
  47-biosample context is not added to the omitted zero-count assertion; no exact-path
  triad row was present in the inspected committed inventory.
- Existing sclerophyllous-litter and periodic-fire definition clauses remain incompletely
  assessed across the habitat; scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry; full native QC is
  unavailable.
- Exact historical input bytes verified at ef0f5424465fb4d0dd2cdc6cc6c3e6f085f93cc9.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2416
```
