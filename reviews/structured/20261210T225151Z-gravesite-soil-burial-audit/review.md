# Gravesite soil: controlled burial graph and citation audit

- Review: 20261210T225151Z-gravesite-soil-burial-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:40:05Z
- Finished UTC: 2026-12-10T22:51:51Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The inspected controlled rat-burial study supports three private graph edges: assay context and increased CO2-C and phosphodiesterase activity versus disturbance controls. Two soil citation notes need replacement. Preserve the soil/body distinction and unresolved microbial origin. Definition-specific microbial influx, neighboring citations and full publication QC remain incomplete.

## Scope And Provenance

Whole soil record, its contributing GOLD concept and maintained inputs, and every candidate node and edge.

Selection: Next soil-priority record lacking a maintained causal overlay.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e5e95f8249c5e30d52a66e6dfe6f4d666e8e5f1c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0a8125a01d | data/habitats/terrestrial/gravesite.yaml | generated | gravesite soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.0a8125a01d | One whole record; zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.0a8125a01d | One four-node, three-edge candidate validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.0a8125a01d | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Burial soil versus body and site feature

identity: supported. Targets: habitatmech:GOLD.0a8125a01d.

Retain the soil identity, source mint, two exact synonyms, soil parent, ADD mode, source-label exclusion and zero-count omission. No body, organism or triad value is promoted to soil identity.

### Exact citation-note replacement

evidence: concern. Targets: habitatmech:GOLD.0a8125a01d.

Replace only the citation pair in each soil note with the explicitly scoped controlled rat-burial study. The original DOI remains valid for its actual paper; all other cells and neighboring notes remain unchanged.

### Whole-body burial intervention and measured responses

graph: supported. Targets: habitatmech:GOLD.0a8125a01d.

One habitat-to-assay context edge and two treatment-response edges preserve three soil types, four replicates per combination and disturbance-only controls. The CO2 endpoint integrates the burial system; phosphodiesterase is an ex-situ assay. No specific-day effect size, exclusive microbial origin, gene identity or field rate is inferred.

### Microbial influx and broader mechanisms

completeness: unknown. Targets: habitatmech:GOLD.0a8125a01d.

The selected experiment supports burial-soil context and activity responses, but does not trace cadaver-to-soil microbial transfer or validate every microbial-influx clause of the definition. Natural burial trajectories, source-specific organisms and molecular mediators remain unresolved or unreviewed.

## Findings

### F1: Both gravesite-soil notes pair a decomposition DOI with an unrelated PMID

major / open / confirmed; issue key: gold-0a8125a01d-mismatched-pmid-doi-notes.

The DOI identifies a relevant decomposition paper, but the paired PMID identifies a magnetic-resonance spectroscopy paper. The exact citation pair is invalid; burial scope of the Science paper was not verified.

## Recommended Actions And Acceptance Checks

### A1

Apply the three-edge soil graph and two exact citation repairs with append-only native history.

- Preserve unrelated cells and generated fields.
- Inspect a successful forced canary before bulk regeneration.
- Run affected tests and strict, corpus, ontology, evidence, history and site gates.
- Save a follow-up disposition while retaining the separate carcass work and publication block.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/gravesite.yaml; Whole record; GOLD raw row 1650; decision row 175; term request row 265; source-label exclusion row 120 | supports | GOLD node 6162 denotes soil at a burial site. The single source concept has zero source counts, omitted from the record, and no exact-path biosample or triad rows. The definition parent and GOLD parent both resolve to soil under ADD mode. The habitat remains a source mint, UNGROUNDED/REVIEWED. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26656908/; Exact public Valency lookup | supports | The stored PMID identifies a magnetic-resonance spectroscopy study, DOI 10.1016/j.mri.2015.10.038, unrelated to gravesite soil. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26657285/; Exact Valency metadata and abstract; DOI match | supports | DOI 10.1126/science.aad2646 correctly identifies Metcalf and colleagues on mammalian corpse decomposition; PMID 26657285 is its corresponding PMID. The DOI is not itself unrelated. Full text and burial scope were not inspected. |
| E4 | https://doi.org/10.1016/j.apsoil.2008.03.010; Complete returned primary text from CBORG Tavily extraction of the institutional PDF, including Methods, Results, Discussion and captions; figure images unavailable | supports | Carter and colleagues compared juvenile-rat burial with disturbance-only controls in three Queensland soils at 15/22/29 degrees C. Four replicates per soil/temperature/burial/harvest combination give 288 microcosms. Results 3.2 and 3.4 report increased CO2-C and phosphodiesterase assay activity after burial (P&lt;0.05). The authors explicitly leave soil-versus-cadaver microbial origin unresolved. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2440; Complete issue body and OPEN-state readback | supports | Four mismatched PMID–DOI notes span gravesite soil and mammalian carcass. Only the two soil notes are selected for this application. |
| E6 | http://purl.obolibrary.org/obo/ENVO_00001998; Committed ontology slice and prior exact OAK response | supports | ENVO:00001998 is soil, a strictly broader material class. The carcass and burial-site feature are not the soil habitat identity. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- The 288 microcosms span three soils, three temperatures, two burial levels and four harvest times, with four replicates per combination. CO2 was measured only in day-28-designated jars with repeated daily headspace replacement; 288 is not the replication count for an individual contrast.
- The experiment used sieved soils, 500 g dry soil, approximately 18 g juvenile rats buried 2.5 cm, controlled matric potential and 15/22/29 degrees C. It does not establish natural field rates, human-grave equivalence or an exclusive soil microbial mediator.
- The source explicitly cannot distinguish soil-derived from cadaver-derived microbial activity. No measured ammonification, causal fungal succession, phosphorus limitation or gene pathway is asserted.
- Substrate-induced respiration estimates biomass indirectly, with unclear freezing versus within-one-hour processing language. That endpoint is excluded. Wet cadaver mass loss can include desiccation and is excluded. Temperature-response edges are not selected.
- All returned primary text and captions were read, but original PDF downloads returned 403 and figure images were not inspected. No exact numerical effect or specific-day significance is derived from figures.
- The institutional copy states Elsevier, used by permission; transferable redistribution rights were not established. The fulltext response remains private without upload attempt. Two public metadata responses are verified durable library imports with Drive publication pending, exit 2; neither is called shared.
- Before this audit, ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy review roots found no direct target overlay or review there. This bounded result is not a repository-wide absence claim.
- The mammalian-carcass neighbor retains two citation mismatches under issue 2440. A third decomposing-human-corpse record uses the same Science DOI with PMID 26659141, which was not verified in this audit and is not counted among confirmed mismatches.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit e5e95f8249c5e30d52a66e6dfe6f4d666e8e5f1c.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T225151Z-gravesite-soil-burial-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Gravesite soil: controlled burial graph and citation audit'
started_at: '2026-12-10T22:40:05Z'
finished_at: '2026-12-10T22:51:51Z'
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
summary: 'The inspected controlled rat-burial study supports three private graph edges:
  assay context and increased CO2-C and phosphodiesterase activity versus disturbance
  controls. Two soil citation notes need replacement. Preserve the soil/body distinction
  and unresolved microbial origin. Definition-specific microbial influx, neighboring
  citations and full publication QC remain incomplete.'
source:
  git_revision: e5e95f8249c5e30d52a66e6dfe6f4d666e8e5f1c
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 3d331c99eb7c16f6c6de106930b9e317085ed32e62bc524d140571ab67969cf2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: 66a9b6fe338355f836b7abb64ecf845227f5adf938dd7775767c9cd9e390fa9b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/gravesite.yaml
    sha256: eadde07ae9d4c8c3770d56a905459c8a6a127fb7def5e720bba30e477dea9c31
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
- target_id: habitatmech:GOLD.0a8125a01d
  path: data/habitats/terrestrial/gravesite.yaml
  label: gravesite soil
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
    path: curation/causal_graphs/gravesite.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole soil record, its contributing GOLD concept and maintained inputs,
    and every candidate node and edge.
  selection: Next soil-priority record lacking a maintained causal overlay.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a8125a01d
  exclusions:
  - target: habitatmech:GOLD.dbfbcdfbbd mammalian carcass
    reason: Whole record and native source context inspected as neighboring context.
      It retains three ORGANISM assertions and a distinct body identity. Its two citation
      occurrences, parent semantics and mechanism assessment remain separately pending.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/gravesite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: One whole record; zero structural errors.
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/grave-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: One four-node, three-edge candidate validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/gravesite.yaml
  locator: Whole record; GOLD raw row 1650; decision row 175; term request row 265;
    source-label exclusion row 120
  summary: GOLD node 6162 denotes soil at a burial site. The single source concept
    has zero source counts, omitted from the record, and no exact-path biosample or
    triad rows. The definition parent and GOLD parent both resolve to soil under ADD
    mode. The habitat remains a source mint, UNGROUNDED/REVIEWED.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
  snapshot_sha256: 5829627167b418fcb58134a7609e9cec40f6b4dab76e046c7ce6f5997a134c83
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26656908/
  locator: Exact public Valency lookup
  summary: The stored PMID identifies a magnetic-resonance spectroscopy study, DOI
    10.1016/j.mri.2015.10.038, unrelated to gravesite soil.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
  snapshot_sha256: 8d652c8a71873d90bdfbd49db1a4027962bbf6b3a6566cbe959190714365648e
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26657285/
  locator: Exact Valency metadata and abstract; DOI match
  summary: DOI 10.1126/science.aad2646 correctly identifies Metcalf and colleagues
    on mammalian corpse decomposition; PMID 26657285 is its corresponding PMID. The
    DOI is not itself unrelated. Full text and burial scope were not inspected.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
  snapshot_sha256: 9e21fb17233b48e97a38112c25d124e024e2d4d09c1b294c3a90ace1ab43c72d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2008.03.010
  locator: Complete returned primary text from CBORG Tavily extraction of the institutional
    PDF, including Methods, Results, Discussion and captions; figure images unavailable
  summary: Carter and colleagues compared juvenile-rat burial with disturbance-only
    controls in three Queensland soils at 15/22/29 degrees C. Four replicates per
    soil/temperature/burial/harvest combination give 288 microcosms. Results 3.2 and
    3.4 report increased CO2-C and phosphodiesterase assay activity after burial (P<0.05).
    The authors explicitly leave soil-versus-cadaver microbial origin unresolved.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
  snapshot_sha256: 317ef44b8067f5684e6e763e4f0c3dc0445faa958790cadf6ba292a0a0bf40f9
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2440
  locator: Complete issue body and OPEN-state readback
  summary: Four mismatched PMID–DOI notes span gravesite soil and mammalian carcass.
    Only the two soil notes are selected for this application.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00001998
  locator: Committed ontology slice and prior exact OAK response
  summary: ENVO:00001998 is soil, a strictly broader material class. The carcass and
    burial-site feature are not the soil habitat identity.
  accessed_at: '2026-12-10T22:51:51Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
assessments:
- assessment_id: A1
  area: identity
  topic: Burial soil versus body and site feature
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  evidence_ids:
  - E1
  - E4
  - E6
  summary: Retain the soil identity, source mint, two exact synonyms, soil parent,
    ADD mode, source-label exclusion and zero-count omission. No body, organism or
    triad value is promoted to soil identity.
- assessment_id: A2
  area: evidence
  topic: Exact citation-note replacement
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: Replace only the citation pair in each soil note with the explicitly scoped
    controlled rat-burial study. The original DOI remains valid for its actual paper;
    all other cells and neighboring notes remain unchanged.
- assessment_id: A3
  area: graph
  topic: Whole-body burial intervention and measured responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  evidence_ids:
  - E4
  summary: One habitat-to-assay context edge and two treatment-response edges preserve
    three soil types, four replicates per combination and disturbance-only controls.
    The CO2 endpoint integrates the burial system; phosphodiesterase is an ex-situ
    assay. No specific-day effect size, exclusive microbial origin, gene identity
    or field rate is inferred.
- assessment_id: A4
  area: completeness
  topic: Microbial influx and broader mechanisms
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  evidence_ids:
  - E1
  - E4
  summary: The selected experiment supports burial-soil context and activity responses,
    but does not trace cadaver-to-soil microbial transfer or validate every microbial-influx
    clause of the definition. Natural burial trajectories, source-specific organisms
    and molecular mediators remain unresolved or unreviewed.
findings:
- finding_id: F1
  issue_key: gold-0a8125a01d-mismatched-pmid-doi-notes
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Both gravesite-soil notes pair a decomposition DOI with an unrelated PMID
  description: The DOI identifies a relevant decomposition paper, but the paired PMID
    identifies a magnetic-resonance spectroscopy paper. The exact citation pair is
    invalid; burial scope of the Science paper was not verified.
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact gravesite-soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact gravesite-soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: The authoritative citation identifiers refer to different
    publications.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2440
actions:
- action_id: A1
  description: Apply the three-edge soil graph and two exact citation repairs with
    append-only native history.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact gravesite-soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact gravesite-soil definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gravesite.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields.
  - Inspect a successful forced canary before bulk regeneration.
  - Run affected tests and strict, corpus, ontology, evidence, history and site gates.
  - Save a follow-up disposition while retaining the separate carcass work and publication
    block.
limitations:
- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- The 288 microcosms span three soils, three temperatures, two burial levels and four
  harvest times, with four replicates per combination. CO2 was measured only in day-28-designated
  jars with repeated daily headspace replacement; 288 is not the replication count
  for an individual contrast.
- The experiment used sieved soils, 500 g dry soil, approximately 18 g juvenile rats
  buried 2.5 cm, controlled matric potential and 15/22/29 degrees C. It does not establish
  natural field rates, human-grave equivalence or an exclusive soil microbial mediator.
- The source explicitly cannot distinguish soil-derived from cadaver-derived microbial
  activity. No measured ammonification, causal fungal succession, phosphorus limitation
  or gene pathway is asserted.
- Substrate-induced respiration estimates biomass indirectly, with unclear freezing
  versus within-one-hour processing language. That endpoint is excluded. Wet cadaver
  mass loss can include desiccation and is excluded. Temperature-response edges are
  not selected.
- All returned primary text and captions were read, but original PDF downloads returned
  403 and figure images were not inspected. No exact numerical effect or specific-day
  significance is derived from figures.
- The institutional copy states Elsevier, used by permission; transferable redistribution
  rights were not established. The fulltext response remains private without upload
  attempt. Two public metadata responses are verified durable library imports with
  Drive publication pending, exit 2; neither is called shared.
- Before this audit, ignored-inclusive exact ID/label/slug searches in maintained
  overlays and native/legacy review roots found no direct target overlay or review
  there. This bounded result is not a repository-wide absence claim.
- The mammalian-carcass neighbor retains two citation mismatches under issue 2440.
  A third decomposing-human-corpse record uses the same Science DOI with PMID 26659141,
  which was not verified in this audit and is not counted among confirmed mismatches.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All inspected authoritative input hashes agree with commit e5e95f8249c5e30d52a66e6dfe6f4d666e8e5f1c.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2440
```
