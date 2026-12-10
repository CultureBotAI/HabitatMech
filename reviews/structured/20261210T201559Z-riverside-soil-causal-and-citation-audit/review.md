# Riverside soil: controlled assay graph and citation audit

- Review: 20261210T201559Z-riverside-soil-causal-and-citation-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:14:32Z
- Finished UTC: 2026-12-10T20:15:59Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

A private two-edge graph has primary support for the stream-water assay response in restored riverbank soil. Two maintained note fields cite unrelated publications and require replacement evidence. Neither graph nor note correction has yet been applied; comprehensive definition support and full publication QC remain incomplete.

## Scope And Provenance

Whole riverside-soil record, exact source/parent context, citation identities and every prospective graph edge.

Selection: One further graphless record from the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3d8d49770e373a1ff20d0e7140a155325a761253.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current target strict validation | passed | True | habitatmech:GOLD.c520027f8e | One complete record scanned with no structural errors. |
| Private graph validation | passed | True | habitatmech:GOLD.c520027f8e | The two-edge candidate validates and was read in full. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.c520027f8e | The earlier retained-base publication block remains unresolved. No full-QC or whole-corpus scientific pass is claimed. |

## Scientific And Domain Assessments

### Soil at a river margin

identity: supported. Targets: habitatmech:GOLD.c520027f8e.

Retain the minted soil-material identity and soil parent. The inspected sources distinguish lateral floodplain or riparian soil from the stream channel. The existing definition also mentions alluvial deposition, water-table fluctuations and vegetation; these experiments do not independently establish every clause for the whole habitat class.

### Irrelevant reference pair

evidence: concern. Targets: habitatmech:GOLD.c520027f8e.

Replace the exact parenthesized citation pair in each authoritative note with Manis and Roley riparian-soil references. Preserve every other table cell; do not report complete definition revalidation.

### Within-date stream-water assay response

graph: supported. Targets: habitatmech:GOLD.c520027f8e.

The context edge and measured increase retain the constructed-floodplain, pooled-site and redox-optimized assay boundaries. Moisture, nitrate, other nutrients and water-borne organisms are not isolated. Manis provides a separate null pairwise flooding comparison and does not overturn the narrower Roley assay result.

## Findings

### F1: Riverside-soil curation notes cite unrelated surgery and chemistry papers

major / open / confirmed; issue key: gold-c520027f8e-riverside-unrelated-citations.

The decision and term-request notes pair PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370. These resolve to two different, irrelevant publications. The unrelated pair is propagated into generated curation history.

## Recommended Actions And Acceptance Checks

### A1

Replace the unrelated pair in both maintained notes and apply the two-edge assay overlay, then regenerate.

- Append actual native histories for two citation-note repairs and the graph.
- Inspect a forced canary; preserve all generated identity and source fields.
- Verify exact table-cell changes, reproduction, affected tests, strict record, overlays/history, ontology/evidence and generated site.
- Save an applied finding disposition; retain unresolved definition and publication limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riverside.yaml; Whole record; GOLD row 546, biosample-context row 905, decision 1117, definition 178, label exclusion 80 and PATHS 2735; native parent resolution | supports | Nine ORGANISM assertions derive from two GOLD ecosystem nodes. Separate biosample context counts two; no triad rows were found for this exact path. These units are not summed. The source and definition both supply soil ENVO:00001998 as parent. The mint, UNGROUNDED/REVIEWED lifecycle, riverbank synonym and exclusion of bare Riverside are retained. Bounded ignored-inclusive owner and directly targeted review searches found no preceding overlay or native review. |
| E2 | https://doi.org/10.1029/2012JG001950; Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9; Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure 4a | supports | Five site composites of pooled shallow floodplain cores were tested in laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates. This is an experimental water-addition response in constructed streamside soil, not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen flux. The source disagrees on the post-flood date; no exact elapsed interval is inferred. |
| E3 | https://doi.org/10.1371/journal.pone.0105149; Manis et al. 2014, PMID 25171209; original publisher XML Study Site and Experimental Design and Flood Experiment; publisher Methods also inspected through Tavily | supports | The study distinguishes riparian-bench soil outside the channel from channel sediments. Its three-day flooding intervention did not yield significant flooded-versus-control pairwise denitrification or nosZ/16S responses. It supports material context and limits generalization; no positive causal edge is derived from its abstract wording. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/; Exact CBORG Valency PMID/DOI lookups and returned titles | supports | PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668. The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2409; New issue body and OPEN-state readback | supports | Issue #2409 records the exact unrelated citation pair. Both complete note fields require replacement of that pair; changing only the PMID would retain an irrelevant source. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- A one-stream laboratory contrast does not establish a universal effect of river flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results and Figure 4a identify July. This unresolved inconsistency does not alter the within-date contrast; no exact post-flood duration is asserted.
- The text reports P &lt; 0.02 for the selected pairwise comparisons; Figure 4 caption states a letter threshold P &lt; 0.01. The graph uses the text threshold and does not infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with Drive publication pending. Its original query-bearing download URL is retained privately; the library field uses the canonical DOI because query URLs are refused. Three public Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload was attempted; no shared-source status is claimed. Selected pages and figure were inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion is unavailable.
- Exact historical input bytes verified at 3d8d49770e373a1ff20d0e7140a155325a761253.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T201559Z-riverside-soil-causal-and-citation-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Riverside soil: controlled assay graph and citation audit'
started_at: '2026-12-10T20:14:32Z'
finished_at: '2026-12-10T20:15:59Z'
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
summary: A private two-edge graph has primary support for the stream-water assay response
  in restored riverbank soil. Two maintained note fields cite unrelated publications
  and require replacement evidence. Neither graph nor note correction has yet been
  applied; comprehensive definition support and full publication QC remain incomplete.
source:
  git_revision: 3d8d49770e373a1ff20d0e7140a155325a761253
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 9de09f1d82f7ec6ab09d102d3a33889be5434307155e375da68a2a97dfc9d111
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: e068e392064bd68cef72fbbdce2246f07cac8417b28ff3438862bd0828cca15b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 031cb9878a5dde995953e7b73b3770f4e554b97f2d45457372c866864c679fd0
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
- target_id: habitatmech:GOLD.c520027f8e
  path: data/habitats/terrestrial/riverside.yaml
  label: riverside soil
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
    path: curation/causal_graphs/riverside.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole riverside-soil record, exact source/parent context, citation
    identities and every prospective graph edge.
  selection: One further graphless record from the frozen soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
  exclusions:
  - target: Universal riparian responses, channel/hyporheic sediment mechanisms, field
      nitrogen flux and complete proof of every definition process clause
    reason: The selected experiments establish a bounded soil context and assay response,
      not these broader claims.
checks:
- check_id: C1
  name: Whole current target strict validation
  command: just validate-strict data/habitats/terrestrial/riverside.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: One complete record scanned with no structural errors.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/riverside-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The two-edge candidate validates and was read in full.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The earlier retained-base publication block remains unresolved. No full-QC
    or whole-corpus scientific pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riverside.yaml
  locator: Whole record; GOLD row 546, biosample-context row 905, decision 1117, definition
    178, label exclusion 80 and PATHS 2735; native parent resolution
  summary: Nine ORGANISM assertions derive from two GOLD ecosystem nodes. Separate
    biosample context counts two; no triad rows were found for this exact path. These
    units are not summed. The source and definition both supply soil ENVO:00001998
    as parent. The mint, UNGROUNDED/REVIEWED lifecycle, riverbank synonym and exclusion
    of bare Riverside are retained. Bounded ignored-inclusive owner and directly targeted
    review searches found no preceding overlay or native review.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: dceb7c38d4daace330397c61935120546ab2fe1378053ed1a4a48856126e13d4
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9;
    Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure
    4a
  summary: Five site composites of pooled shallow floodplain cores were tested in
    laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates.
    This is an experimental water-addition response in constructed streamside soil,
    not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen
    flux. The source disagrees on the post-flood date; no exact elapsed interval is
    inferred.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0105149
  locator: Manis et al. 2014, PMID 25171209; original publisher XML Study Site and
    Experimental Design and Flood Experiment; publisher Methods also inspected through
    Tavily
  summary: The study distinguishes riparian-bench soil outside the channel from channel
    sediments. Its three-day flooding intervention did not yield significant flooded-versus-control
    pairwise denitrification or nosZ/16S responses. It supports material context and
    limits generalization; no positive causal edge is derived from its abstract wording.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: a1bfd81b8f01078c82ccba153d4b29a5124a7ab7f25b2142e101fd494eddd9da
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/
  locator: Exact CBORG Valency PMID/DOI lookups and returned titles
  summary: PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668.
    The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper
    chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 2b595836b360b979f05050902847228d2c3d970455cf77e33b541d7efa0017e7
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2409
  locator: New issue body and OPEN-state readback
  summary: 'Issue #2409 records the exact unrelated citation pair. Both complete note
    fields require replacement of that pair; changing only the PMID would retain an
    irrelevant source.'
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil at a river margin
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain the minted soil-material identity and soil parent. The inspected
    sources distinguish lateral floodplain or riparian soil from the stream channel.
    The existing definition also mentions alluvial deposition, water-table fluctuations
    and vegetation; these experiments do not independently establish every clause
    for the whole habitat class.
- assessment_id: A2
  area: evidence
  topic: Irrelevant reference pair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: Replace the exact parenthesized citation pair in each authoritative note
    with Manis and Roley riparian-soil references. Preserve every other table cell;
    do not report complete definition revalidation.
- assessment_id: A3
  area: graph
  topic: Within-date stream-water assay response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E2
  - E3
  summary: The context edge and measured increase retain the constructed-floodplain,
    pooled-site and redox-optimized assay boundaries. Moisture, nitrate, other nutrients
    and water-borne organisms are not isolated. Manis provides a separate null pairwise
    flooding comparison and does not overturn the narrower Roley assay result.
findings:
- finding_id: F1
  issue_key: gold-c520027f8e-riverside-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Riverside-soil curation notes cite unrelated surgery and chemistry papers
  description: The decision and term-request notes pair PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370.
    These resolve to two different, irrelevant publications. The unrelated pair is
    propagated into generated curation history.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Neither cited identifier supports the native habitat context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2409
actions:
- action_id: A1
  description: Replace the unrelated pair in both maintained notes and apply the two-edge
    assay overlay, then regenerate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained evidence or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained evidence or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Maintained evidence or mechanism input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append actual native histories for two citation-note repairs and the graph.
  - Inspect a forced canary; preserve all generated identity and source fields.
  - Verify exact table-cell changes, reproduction, affected tests, strict record,
    overlays/history, ontology/evidence and generated site.
  - Save an applied finding disposition; retain unresolved definition and publication
    limitations.
limitations:
- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- A one-stream laboratory contrast does not establish a universal effect of river
  flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not
  additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide
  emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results
  and Figure 4a identify July. This unresolved inconsistency does not alter the within-date
  contrast; no exact post-flood duration is asserted.
- The text reports P < 0.02 for the selected pairwise comparisons; Figure 4 caption
  states a letter threshold P < 0.01. The graph uses the text threshold and does not
  infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported
  by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with
  Drive publication pending. Its original query-bearing download URL is retained privately;
  the library field uses the canonical DOI because query URLs are refused. Three public
  Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload
  was attempted; no shared-source status is claimed. Selected pages and figure were
  inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and
  biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion
  is unavailable.
- Exact historical input bytes verified at 3d8d49770e373a1ff20d0e7140a155325a761253.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2409
```
