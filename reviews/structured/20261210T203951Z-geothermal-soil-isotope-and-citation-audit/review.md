# Geothermal field soil: isotope experiment and citation audit

- Review: 20261210T203951Z-geothermal-soil-isotope-and-citation-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:38:18Z
- Finished UTC: 2026-12-10T20:39:51Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

A private two-edge graph supports methane-dependent carbon-dioxide incorporation into microbial DNA in selected geothermal-soil incubations. Two maintained note fields cite unrelated publications and require replacement. Comprehensive definition support and publication QC remain incomplete.

## Scope And Provenance

Whole geothermal-soil record, exact source and parent context, citation identities and every prospective graph edge.

Selection: One further graphless record from the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base beb40f3814186be608bb9c895ac705ff157d30f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.df411b28d5 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml | generated | geothermal field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current target strict validation | passed | True | habitatmech:GOLD.df411b28d5 | One complete record scanned with no structural errors. |
| Private graph validation | passed | True | habitatmech:GOLD.df411b28d5 | Two-edge candidate validates; every node and edge was inspected. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.df411b28d5 | The earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass is claimed. |

## Scientific And Domain Assessments

### Geothermal soil material

identity: supported. Targets: habitatmech:GOLD.df411b28d5.

Retain the minted soil-material identity and soil parent. The original source directly samples acidic heated geothermal soil. Steam exposure and acidic-gas clauses in the existing definition are not independently established for all habitat members by this experiment.

### Unrelated reference pair

evidence: concern. Targets: habitatmech:GOLD.df411b28d5.

Replace the exact parenthesized pair in each authoritative note with the inspected Sharp geothermal-soil reference, explicitly as context evidence. Preserve all other table cells and retain the incomplete definition assessment.

### Methane-dependent isotope incorporation

graph: supported. Targets: habitatmech:GOLD.df411b28d5.

Two soil depth samples were assayed at 45 and 55 degrees C with duplicate incubations. Methane addition with labeled carbon dioxide shifts relative pmoA DNA density compared with labeled carbon dioxide alone. This is evidence of carbon incorporation under laboratory conditions, not a quantitative rate, gene-expression effect or identified protein mechanism. Whole-community heavy-fraction assignments can include other autotrophs and cross-feeding.

## Findings

### F1: Geothermal-soil notes cite unrelated RSV and lake studies

major / open / confirmed; issue key: gold-df411b28d5-geothermal-unrelated-citations.

The decision and term-request notes pair PMID 25609811 and DOI 10.1038/ismej.2014.254. These resolve to two different publications outside the soil context and propagate into generated history.

## Recommended Actions And Acceptance Checks

### A1

Replace the unrelated pair in both maintained notes and apply the bounded isotope graph, then regenerate.

- Append native histories for the two note repairs and graph.
- Inspect an actual forced canary and preserve identity and source fields.
- Verify exact table changes, reproduction, affected tests, strict record, overlays/history, ontology/evidence and generated site.
- Save an applied finding disposition and retain unresolved definition and publication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml; Whole record; GOLD logical row 988, decision 1255, definition 251, label exclusion 112 and PATHS 2945; native parent resolution | supports | One ORGANISM assertion derives from two GOLD ecosystem nodes 7913 and 7915. No exact-path biosample-context or triad rows are present in the inspected committed inventories. The source and definition supply soil ENVO:00001998 as parent. The mint, UNGROUNDED/REVIEWED lifecycle, geothermally heated soil synonym and exclusion of bare Geothermal field are retained. Bounded ignored-inclusive owner and targeted review searches found no preceding overlay or native review. |
| E2 | https://doi.org/10.3389/fmicb.2012.00303; Sharp, Stott and Dunfield 2012, PMID 22912630; original publisher XML entire Methods and Results including Table 1; original Figure 2 visually inspected | supports | Two geothermal-soil depth samples were incubated in duplicate with labeled carbon dioxide and methane or without methane. The methane-containing treatment shifted the verrucomicrobial pmoA DNA profile toward higher density; the no-methane comparison showed little or no shift. The source supports substrate-dependent carbon assimilation in this assay, not field temperature causality, absolute abundance, transcription or a protein-instance mechanism. |
| E3 | https://www.frontiersin.org/files/Articles/29579/xml-images/fmicb-03-00303-g0002.webp; Figure 2A TIK4 and 2B TIK5, original publisher image and XML caption | supports | Unlabeled methane plus labeled carbon dioxide shifts the normalized DNA profile to heavier fractions than labeled carbon dioxide alone. Each profile is normalized to its own maximum; points are technical qPCR duplicate means and one representative incubation is shown from duplicate experiments. No effect size or P value is inferred from the plot. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/25609811/; https://pubmed.ncbi.nlm.nih.gov/25575307/; Exact CBORG Valency identifier lookups, titles, abstracts and returned DOIs | supports | PMID 25609811 is an RSV whole-genome epidemiology study, DOI 10.1128/JVI.03391-14. DOI 10.1038/ismej.2014.254 identifies a sulfurous-lake metagenomic study, PMID 25575307. Neither supplies geothermal-soil evidence. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2413; Issue #2413, complete body and OPEN-state readback | supports | The finding records the two unrelated references and requires replacing the pair in both maintained note cells while preserving every other cell. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- TIK4 and TIK5 are two depth samples from one geothermal area, not independent geothermal-field replicates. Incubations were duplicated; technical qPCR replicates do not add biological replication.
- Methane was supplied at 10 percent headspace with 10 percent labeled carbon dioxide. This does not establish environmental gas concentrations or a field carbon budget.
- The 14-day and more-than-95-percent methane-consumption endpoint applies to the methane incubations; no methane consumption is assigned to the no-methane control.
- Relative DNA density profiles were normalized separately; neither absolute cell number nor pmoA expression is measured. No formal comparison P value or fixation-rate magnitude is reported for the selected response.
- No isolate species, gene accession or protein instance is assigned from environmental qPCR or partial 16S similarity. The culture V4 experiment is not substituted for the soil experiment.
- The original entire Methods and Results, Table 1 and Figure 2 were inspected. The full Discussion, supplementary data and all cited articles were not comprehensively reviewed.
- The original XML carries verified CC BY 3.0; its library import is locally durable with Drive publication pending, exit 2. Three exact Valency metadata objects are also durable and pending. Initial sandboxed CLI import attempts failed before receipt creation; authorized calls returned verified local receipts. No shared status is claimed.
- The selected publisher figure is retained as an original private evidence file; its separate library lookup and registration status is tracked privately.
- Full underlying GOLD organism, genome and sample inventories were not reanalyzed. Missing exact-path biosample and triad context is a bounded inventory observation.
- Existing definition steam and acidic-gas clauses remain incompletely assessed; comprehensive scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion is unavailable.
- Exact historical input bytes verified at beb40f3814186be608bb9c895ac705ff157d30f7.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T203951Z-geothermal-soil-isotope-and-citation-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Geothermal field soil: isotope experiment and citation audit'
started_at: '2026-12-10T20:38:18Z'
finished_at: '2026-12-10T20:39:51Z'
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
summary: A private two-edge graph supports methane-dependent carbon-dioxide incorporation
  into microbial DNA in selected geothermal-soil incubations. Two maintained note
  fields cite unrelated publications and require replacement. Comprehensive definition
  support and publication QC remain incomplete.
source:
  git_revision: beb40f3814186be608bb9c895ac705ff157d30f7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: e23cabb7b0be9c8ea53a7032d4c86a1e16cb3553e54461f3e237fe05055556ff
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: d0a426a0e078d195302446ee2a46943e6c4decc702a5400cb9d65aba13f7a954
    role: context
  - path: curation/term_requests.tsv
    sha256: f9255fea9f910ea253019280931859f9fb69c2194ec85d5a843e87b8732a530e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
    sha256: 7863ddc6ff6110f45a9287b25774aba37246455f1a6fd511bf63ad9498167728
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
- target_id: habitatmech:GOLD.df411b28d5
  path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  label: geothermal field soil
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
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole geothermal-soil record, exact source and parent context, citation
    identities and every prospective graph edge.
  selection: One further graphless record from the frozen soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.df411b28d5
  exclusions:
  - target: Universal geothermal processes, warming effects, absolute growth or fixation
      rates and specific protein mechanisms
    reason: The selected experiment establishes a bounded substrate-dependent isotope
      response and assay identity.
checks:
- check_id: C1
  name: Whole current target strict validation
  command: just validate-strict data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: One complete record scanned with no structural errors.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/geothermal-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Two-edge candidate validates; every node and edge was inspected.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  locator: Whole record; GOLD logical row 988, decision 1255, definition 251, label
    exclusion 112 and PATHS 2945; native parent resolution
  summary: One ORGANISM assertion derives from two GOLD ecosystem nodes 7913 and 7915.
    No exact-path biosample-context or triad rows are present in the inspected committed
    inventories. The source and definition supply soil ENVO:00001998 as parent. The
    mint, UNGROUNDED/REVIEWED lifecycle, geothermally heated soil synonym and exclusion
    of bare Geothermal field are retained. Bounded ignored-inclusive owner and targeted
    review searches found no preceding overlay or native review.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: 41fbc8fe8f000fab2b8a8efa6d0b8c62e46f221c93042e82d8f8f53ad5e29c1c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2012.00303
  locator: Sharp, Stott and Dunfield 2012, PMID 22912630; original publisher XML entire
    Methods and Results including Table 1; original Figure 2 visually inspected
  summary: Two geothermal-soil depth samples were incubated in duplicate with labeled
    carbon dioxide and methane or without methane. The methane-containing treatment
    shifted the verrucomicrobial pmoA DNA profile toward higher density; the no-methane
    comparison showed little or no shift. The source supports substrate-dependent
    carbon assimilation in this assay, not field temperature causality, absolute abundance,
    transcription or a protein-instance mechanism.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: eea333adc545b90f982f5c7037d8e13ead849e3a716f92d2c31472c989e0db6d
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/29579/xml-images/fmicb-03-00303-g0002.webp
  locator: Figure 2A TIK4 and 2B TIK5, original publisher image and XML caption
  summary: Unlabeled methane plus labeled carbon dioxide shifts the normalized DNA
    profile to heavier fractions than labeled carbon dioxide alone. Each profile is
    normalized to its own maximum; points are technical qPCR duplicate means and one
    representative incubation is shown from duplicate experiments. No effect size
    or P value is inferred from the plot.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: ad41ea8eb7651438df6010e4b3f641d40f76292f49b7e5048311f3bf79174076
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25609811/; https://pubmed.ncbi.nlm.nih.gov/25575307/
  locator: Exact CBORG Valency identifier lookups, titles, abstracts and returned
    DOIs
  summary: PMID 25609811 is an RSV whole-genome epidemiology study, DOI 10.1128/JVI.03391-14.
    DOI 10.1038/ismej.2014.254 identifies a sulfurous-lake metagenomic study, PMID
    25575307. Neither supplies geothermal-soil evidence.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: eab1294dfa54e99382b90a0e5209da0dbad85945abe012933112f1ca3d93df15
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2413
  locator: 'Issue #2413, complete body and OPEN-state readback'
  summary: The finding records the two unrelated references and requires replacing
    the pair in both maintained note cells while preserving every other cell.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Geothermal soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  summary: Retain the minted soil-material identity and soil parent. The original
    source directly samples acidic heated geothermal soil. Steam exposure and acidic-gas
    clauses in the existing definition are not independently established for all habitat
    members by this experiment.
- assessment_id: A2
  area: evidence
  topic: Unrelated reference pair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: Replace the exact parenthesized pair in each authoritative note with the
    inspected Sharp geothermal-soil reference, explicitly as context evidence. Preserve
    all other table cells and retain the incomplete definition assessment.
- assessment_id: A3
  area: graph
  topic: Methane-dependent isotope incorporation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E2
  - E3
  summary: Two soil depth samples were assayed at 45 and 55 degrees C with duplicate
    incubations. Methane addition with labeled carbon dioxide shifts relative pmoA
    DNA density compared with labeled carbon dioxide alone. This is evidence of carbon
    incorporation under laboratory conditions, not a quantitative rate, gene-expression
    effect or identified protein mechanism. Whole-community heavy-fraction assignments
    can include other autotrophs and cross-feeding.
findings:
- finding_id: F1
  issue_key: gold-df411b28d5-geothermal-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Geothermal-soil notes cite unrelated RSV and lake studies
  description: The decision and term-request notes pair PMID 25609811 and DOI 10.1038/ismej.2014.254.
    These resolve to two different publications outside the soil context and propagate
    into generated history.
  target_ids:
  - habitatmech:GOLD.df411b28d5
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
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
  normalization_reason: Neither identifier supports the native geothermal-soil context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2413
actions:
- action_id: A1
  description: Replace the unrelated pair in both maintained notes and apply the bounded
    isotope graph, then regenerate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.df411b28d5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained evidence or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained evidence or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Maintained evidence or mechanism input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append native histories for the two note repairs and graph.
  - Inspect an actual forced canary and preserve identity and source fields.
  - Verify exact table changes, reproduction, affected tests, strict record, overlays/history,
    ontology/evidence and generated site.
  - Save an applied finding disposition and retain unresolved definition and publication
    limits.
limitations:
- Same-agent review, not independent peer review.
- The private candidate does not yet increase graph coverage.
- TIK4 and TIK5 are two depth samples from one geothermal area, not independent geothermal-field
  replicates. Incubations were duplicated; technical qPCR replicates do not add biological
  replication.
- Methane was supplied at 10 percent headspace with 10 percent labeled carbon dioxide.
  This does not establish environmental gas concentrations or a field carbon budget.
- The 14-day and more-than-95-percent methane-consumption endpoint applies to the
  methane incubations; no methane consumption is assigned to the no-methane control.
- Relative DNA density profiles were normalized separately; neither absolute cell
  number nor pmoA expression is measured. No formal comparison P value or fixation-rate
  magnitude is reported for the selected response.
- No isolate species, gene accession or protein instance is assigned from environmental
  qPCR or partial 16S similarity. The culture V4 experiment is not substituted for
  the soil experiment.
- The original entire Methods and Results, Table 1 and Figure 2 were inspected. The
  full Discussion, supplementary data and all cited articles were not comprehensively
  reviewed.
- The original XML carries verified CC BY 3.0; its library import is locally durable
  with Drive publication pending, exit 2. Three exact Valency metadata objects are
  also durable and pending. Initial sandboxed CLI import attempts failed before receipt
  creation; authorized calls returned verified local receipts. No shared status is
  claimed.
- The selected publisher figure is retained as an original private evidence file;
  its separate library lookup and registration status is tracked privately.
- Full underlying GOLD organism, genome and sample inventories were not reanalyzed.
  Missing exact-path biosample and triad context is a bounded inventory observation.
- Existing definition steam and acidic-gas clauses remain incompletely assessed; comprehensive
  scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion
  is unavailable.
- Exact historical input bytes verified at beb40f3814186be608bb9c895ac705ff157d30f7.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2413
```
