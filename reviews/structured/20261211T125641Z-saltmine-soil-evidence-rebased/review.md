# Salt mine soil: current identity and graph applicability

- Review: 20261211T125641Z-saltmine-soil-evidence-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:56:41Z
- Finished UTC: 2026-12-11T12:56:41Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing qualified soil identity and broader material parent are supported. The inspected literature still does not establish a sufficiently supported, appropriately scoped causal graph; preserve that evidence gap without inventing an edge.

## Scope And Provenance

Whole current record, retained source semantics and bounded graph-evidence/applicability assessment.

Selection: One remaining frozen soil-priority inventory member outside the thirty-record graph application.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current target strict schema | passed | True | habitatmech:GOLD.a73e965336 | Fresh terminal success on the captured current target; log SHA256 20f2882cd152ef82cca7c7a8f525270eb251a9f64e43b7b2f51c289a4e2e447f |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.a73e965336 | Running at the captured commit; no terminal result observed. No replacement run launched. |

## Scientific And Domain Assessments

### Qualified soil in a containing mine

identity: supported. Targets: habitatmech:GOLD.a73e965336.

Retain the current qualified material definition, soil genus and ITEM source identity. No further identity or category mutation is warranted.

### Unresolved soil-specific experimental scope

graph: concern. Targets: habitatmech:GOLD.a73e965336.

No graph selected. Distinguish a qualitative isolate screen, an out-of-habitat toxicity experiment, and an abstract-level salt-response lead from demonstrated soil environmental mechanisms.

### Native preservation

provenance: supported. Targets: habitatmech:GOLD.a73e965336.

Current source node, full path, zero-count omissions, category and existing native events are retained. No record mutation or new curation event occurs in this assessment.

## Findings

### F3: A soil-specific causal graph remains unresolved

minor / open / confirmed; issue key: salt-mine-soil-causal-evidence-unresolved.

The original community comparison is observational and the YPL8 source remains ambiguous between soil and halite. A new Khewra screen establishes soil-derived isolates but omits selected assay-design details; a separate controlled extract study tests toxicity outside the soil habitat. The Halomonas soil-isolate study remains abstract-level pending complete Methods. No current inspected source justifies the proposed environmental causal edges. This is a bounded evidence gap, not exhaustive absence.

## Recommended Actions And Acceptance Checks

### A2

Resolve experimental evidence for the exact subsurface-soil context.

- Confirm whether the YPL8 isolation material is soil, a mixture, or halite and obtain direct assay details before using its phenotype.
- Alternatively identify and inspect a controlled soil experiment or an unambiguously soil-derived isolate assay, preserving exposure, endpoint, replication and limitations.
- Do not transfer salt, brine, surface-saltern or neighboring-rhizosphere evidence into this deep-subsurface soil identity.
- Add only edge-level supported claims; if no suitable evidence is acquired, keep the gap open without claiming exhaustive absence.
- Obtain complete Halomonas qiaohouensis growth-assay Methods, timing and controls before selecting any salt-response edge; retain the record gap if the necessary evidence remains unavailable.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__1b8be4ed.yaml; Whole current generated record and exact native source rows | supports | The current native record already defines salt mine soil as a soil material, with sole parent ENVO:00001998 and ITEM-reviewed source identity. Its source observations remain [{"source": "GOLD", "source_id": "gold.ecosystem:8134", "source_label": "Soil", "source_path": "Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Salt mine &gt; Soil"}]. Zero-count unit/count omissions remain intact. No graph is present; no further identity edit is proposed. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=salt%20mine%20soil&amp;ontology=envo&amp;rows=100; Whole bounded ENVO response and pinned soil/mine context | supports | The bounded query returns one unrelated red-soil class, not an exact salt-mine soil identity. Soil remains the material genus; the mine is the containing place. This does not establish exhaustive ontology absence. |
| E3 | https://doi.org/10.1002/jobm.201200200; Xiao et al. 2013, original PDF pp. 1-4, sampling, clone-library Methods and initial Results | supports | The authors collected soil from tunnel walls of two underground salt mines. Their composite sampling and DNA clone-library comparison supports the material identity. Between-mine differences in salinity, ions and communities are observational and cannot isolate a salinity intervention or prove inferred metabolic activities. |
| E4 | https://doi.org/10.1099/ijsem.0.005385; Bao et al. 2022, publisher text extracted by Tavily: isolation/Table1, phenotype Methods and YPL8 species description | supports | The tool-extracted publisher text describes the YPL8 source as saline soil, halite and reports a washed-cell salt-dilution microscopy phenotype. This leaves source-material scope ambiguous for a soil-only graph. The inspected Methods does not give exposure duration or replicate design for the selected lysis assay. No candidate edge is accepted from it yet. The preserved file is the extraction response, not publisher-original HTML. |
| E5 | curation/term_requests.tsv; Exact current definition and decision rows for habitatmech:GOLD.a73e965336 | supports | Compatible upstream curation already supplies the qualified definition, soil genus, ITEM source decision and exclusion of the ambiguous source label as an exact synonym. The earlier private identity-change proof is superseded. Retain current rows and attribution; only the causal-evidence gap remains open. |
| E6 | https://doi.org/10.1590/S1517-838220080001000029; Akhtar et al. 2008; PMC publisher-text extraction: sampling, Table 3, enzyme Methods/Table 5, growth Methods and Discussion | supports | Samples S1 and SL-1 are soils from the sixth mine floor. BPT-19 maps to S1 and BPT-5 to SL-1; positive substrate-hydrolysis plates are reported. The inspected assay Methods does not specify negative controls, replicate numbers, incubation duration or quantitative zone effects. Temperature/pH optimization data are not shown. These observations support laboratory phenotypes but do not establish an environmental salinity effect or quantified substrate-turnover mechanism in salt-mine soil. No graph is selected from this screen. |
| E7 | https://doi.org/10.1186/s40659-015-0046-3; Aftab et al. 2015; publisher-text extraction: soil isolation, cytotoxicity Results and assay Methods | supports | The paper unambiguously isolates Streptomyces sp. KML-2 from Khewra mine soil and reports controlled replicated extract-toxicity assays. Their endpoints are brine-shrimp mortality and mammalian-cell viability outside the soil habitat. They do not demonstrate an ecological interaction or turnover mechanism within mine soil. No habitat graph is added from these pharmacological assays. |
| E8 | https://doi.org/10.1007/s10482-014-0189-1; Wang et al. 2014; publisher abstract and access-limited landing-page extraction | supports | Halomonas qiaohouensis is a promising soil-derived salt-response lead. The publisher page available to this inspection provides the abstract, not assay Methods. Its growth ranges are not sufficient to establish controls, timing and quantitative comparisons. Full experimental support remains unverified. |

## Limits And Additional Notes

- Reassessed on the reconciled current baseline 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The old private identity-change plan is obsolete; current source attribution is preserved. No maintained save, new graph or coverage increment has occurred yet.
- Same-agent scientific assessment, not independent peer review.
- Xiao original PDF pp.1-4 were inspected; later Results, Discussion and external supplement were not fully inspected. Its original sampling supports identity, not a controlled environmental-effect edge.
- Bao evidence was read from a preserved Tavily extraction of the publisher page. Direct publisher and Crossref-linked requests returned HTTP403; the native ladder also failed with incomplete metadata. These failures do not prove that the paper is paywalled or legally unavailable.
- The YPL8 source wording saline soil, halite is ambiguous. No soil-only provenance, exact exposure duration, independent replication or quantified lysis effect is inferred.
- A primary Methods excerpt from the Turda study, DOI10.1007/s11084-014-9375-4, specifies salt and water samples, so it is not selected as soil evidence. The KCY07-B2 genome report gives mine provenance without resolving soil material in the inspected section.
- No exhaustive search or permanent causal inapplicability is claimed; further research remains necessary.
- The bounded OLS query and ignored-inclusive exact-phrase search of pinned terms, curation definitions and structured-review YAML did not identify an exact ontology identity.
- Licensed Xiao PDF and rights-unresolved Bao extraction remain local. Public OLS original is durably registered with Drive publication pending.
- New Khewra source observations use preserved Tavily extraction responses, not validated publisher-original downloads. Only the stated sections were inspected. Their extraction hashes must not be described as original article hashes.
- The 2008 shared-library catalog lookup was empty, but subsequent get calls failed generically, including an authorized cache-access attempt. This is an unresolved retrieval failure, not a verified remote catalog miss or permission to bypass integrity checks. No newly acquired original or successful publication is claimed.
- The 2015 publisher text states CC BY 4.0; no original was selected for download because its toxicity endpoints were not adopted for this habitat graph. The 2008 generic Creative Commons statement has not been resolved to an exact license.
- The bounded Valency and web searches also returned saline fields, salt marshes and mine-surrounding soils. These are distinct from subsurface salt-mine soil and are not substituted.
- The committed full quality gate is still running at this assessment. Structural validation cannot resolve the stated scientific evidence gaps.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T125641Z-saltmine-soil-evidence-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Salt mine soil: current identity and graph applicability'
started_at: '2026-12-11T12:56:41Z'
finished_at: '2026-12-11T12:56:41Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The existing qualified soil identity and broader material parent are supported.
  The inspected literature still does not establish a sufficiently supported, appropriately
  scoped causal graph; preserve that evidence gap without inventing an edge.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: 8e49dcf4c14772e03094df980887d0033f74f423c0932f4fd4f4711284693da2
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_gold_parent_exclusions.py
    sha256: e3e1fbdb0ab664652d59bacba52e33a784d444eb212465bcb2c45953c4fb0f43
    role: context
targets:
- target_id: habitatmech:GOLD.a73e965336
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  label: salt mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: tests/test_gold_parent_exclusions.py
    role: Authoritative input or generation constraint
scope:
  description: Whole current record, retained source semantics and bounded graph-evidence/applicability
    assessment.
  selection: One remaining frozen soil-priority inventory member outside the thirty-record
    graph application.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a73e965336
  exclusions:
  - target: Exhaustive salt-mine literature and uninspected assay/supplement details
    reason: The bounded search and inspected sources cannot establish permanent absence
      of a suitable causal graph.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__1b8be4ed.yaml
  locator: Whole current generated record and exact native source rows
  summary: 'The current native record already defines salt mine soil as a soil material,
    with sole parent ENVO:00001998 and ITEM-reviewed source identity. Its source observations
    remain [{"source": "GOLD", "source_id": "gold.ecosystem:8134", "source_label":
    "Soil", "source_path": "Environmental > Terrestrial > Deep subsurface > Salt mine
    > Soil"}]. Zero-count unit/count omissions remain intact. No graph is present;
    no further identity edit is proposed.'
  accessed_at: '2026-12-11T12:56:41Z'
  support: supports
  snapshot_sha256: 8e49dcf4c14772e03094df980887d0033f74f423c0932f4fd4f4711284693da2
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=salt%20mine%20soil&ontology=envo&rows=100
  locator: Whole bounded ENVO response and pinned soil/mine context
  summary: The bounded query returns one unrelated red-soil class, not an exact salt-mine
    soil identity. Soil remains the material genus; the mine is the containing place.
    This does not establish exhaustive ontology absence.
  accessed_at: '2026-12-11T10:38:10Z'
  support: supports
  snapshot_sha256: 0efec132f0aaf54900c9530c53c315d4cfff3f7357043e8b05f9181eb058170f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/jobm.201200200
  locator: Xiao et al. 2013, original PDF pp. 1-4, sampling, clone-library Methods
    and initial Results
  summary: The authors collected soil from tunnel walls of two underground salt mines.
    Their composite sampling and DNA clone-library comparison supports the material
    identity. Between-mine differences in salinity, ions and communities are observational
    and cannot isolate a salinity intervention or prove inferred metabolic activities.
  accessed_at: '2026-12-11T10:38:10Z'
  support: supports
  snapshot_sha256: 463e5aa9749d1db912280c427a159d74da8f818d7e438723fc473a20af633b2f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1099/ijsem.0.005385
  locator: 'Bao et al. 2022, publisher text extracted by Tavily: isolation/Table1,
    phenotype Methods and YPL8 species description'
  summary: The tool-extracted publisher text describes the YPL8 source as saline soil,
    halite and reports a washed-cell salt-dilution microscopy phenotype. This leaves
    source-material scope ambiguous for a soil-only graph. The inspected Methods does
    not give exposure duration or replicate design for the selected lysis assay. No
    candidate edge is accepted from it yet. The preserved file is the extraction response,
    not publisher-original HTML.
  accessed_at: '2026-12-11T10:38:10Z'
  support: supports
  snapshot_sha256: db3b9c7a558d74d0a3581cde4add5a8dab2680cf1db5171ec16d0d47e4160ea1
- evidence_id: E5
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact current definition and decision rows for habitatmech:GOLD.a73e965336
  summary: Compatible upstream curation already supplies the qualified definition,
    soil genus, ITEM source decision and exclusion of the ambiguous source label as
    an exact synonym. The earlier private identity-change proof is superseded. Retain
    current rows and attribution; only the causal-evidence gap remains open.
  accessed_at: '2026-12-11T12:56:41Z'
  support: supports
  snapshot_sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-838220080001000029
  locator: 'Akhtar et al. 2008; PMC publisher-text extraction: sampling, Table 3,
    enzyme Methods/Table 5, growth Methods and Discussion'
  summary: Samples S1 and SL-1 are soils from the sixth mine floor. BPT-19 maps to
    S1 and BPT-5 to SL-1; positive substrate-hydrolysis plates are reported. The inspected
    assay Methods does not specify negative controls, replicate numbers, incubation
    duration or quantitative zone effects. Temperature/pH optimization data are not
    shown. These observations support laboratory phenotypes but do not establish an
    environmental salinity effect or quantified substrate-turnover mechanism in salt-mine
    soil. No graph is selected from this screen.
  accessed_at: '2026-12-11T12:56:41Z'
  support: supports
  snapshot_sha256: 94d21c3e8dd24b5f4e870a10dcaeb3e00cf7a2c09679c4f303d922a7fe975268
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1186/s40659-015-0046-3
  locator: 'Aftab et al. 2015; publisher-text extraction: soil isolation, cytotoxicity
    Results and assay Methods'
  summary: The paper unambiguously isolates Streptomyces sp. KML-2 from Khewra mine
    soil and reports controlled replicated extract-toxicity assays. Their endpoints
    are brine-shrimp mortality and mammalian-cell viability outside the soil habitat.
    They do not demonstrate an ecological interaction or turnover mechanism within
    mine soil. No habitat graph is added from these pharmacological assays.
  accessed_at: '2026-12-11T12:56:41Z'
  support: supports
  snapshot_sha256: 94d21c3e8dd24b5f4e870a10dcaeb3e00cf7a2c09679c4f303d922a7fe975268
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1007/s10482-014-0189-1
  locator: Wang et al. 2014; publisher abstract and access-limited landing-page extraction
  summary: Halomonas qiaohouensis is a promising soil-derived salt-response lead.
    The publisher page available to this inspection provides the abstract, not assay
    Methods. Its growth ranges are not sufficient to establish controls, timing and
    quantitative comparisons. Full experimental support remains unverified.
  accessed_at: '2026-12-11T12:56:41Z'
  support: supports
  snapshot_sha256: 79a454b5cf4c4696821017394980f59a58b271711e55c7e6bb96adae51ddac94
findings:
- finding_id: F3
  issue_key: salt-mine-soil-causal-evidence-unresolved
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A soil-specific causal graph remains unresolved
  description: The original community comparison is observational and the YPL8 source
    remains ambiguous between soil and halite. A new Khewra screen establishes soil-derived
    isolates but omits selected assay-design details; a separate controlled extract
    study tests toxicity outside the soil habitat. The Halomonas soil-isolate study
    remains abstract-level pending complete Methods. No current inspected source justifies
    the proposed environmental causal edges. This is a bounded evidence gap, not exhaustive
    absence.
  target_ids:
  - habitatmech:GOLD.a73e965336
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative curation surface
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  - E8
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: An evidence-limited enrichment gap under this goal, not a
    universal schema requirement or proof of literature absence. Current material
    identity is already supported.
checks:
- check_id: C1
  name: Current target strict schema
  command: just validate-strict data/habitats/terrestrial/soil__1b8be4ed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Fresh terminal success on the captured current target; log SHA256 20f2882cd152ef82cca7c7a8f525270eb251a9f64e43b7b2f51c289a4e2e447f
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Running at the captured commit; no terminal result observed. No replacement
    run launched.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified soil in a containing mine
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Retain the current qualified material definition, soil genus and ITEM source
    identity. No further identity or category mutation is warranted.
- assessment_id: A2
  area: graph
  topic: Unresolved soil-specific experimental scope
  outcome: concern
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  - E8
  summary: No graph selected. Distinguish a qualitative isolate screen, an out-of-habitat
    toxicity experiment, and an abstract-level salt-response lead from demonstrated
    soil environmental mechanisms.
- assessment_id: A3
  area: provenance
  topic: Native preservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E5
  summary: Current source node, full path, zero-count omissions, category and existing
    native events are retained. No record mutation or new curation event occurs in
    this assessment.
actions:
- action_id: A2
  description: Resolve experimental evidence for the exact subsurface-soil context.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Potential overlay if warranted
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Confirm whether the YPL8 isolation material is soil, a mixture, or halite and
    obtain direct assay details before using its phenotype.
  - Alternatively identify and inspect a controlled soil experiment or an unambiguously
    soil-derived isolate assay, preserving exposure, endpoint, replication and limitations.
  - Do not transfer salt, brine, surface-saltern or neighboring-rhizosphere evidence
    into this deep-subsurface soil identity.
  - Add only edge-level supported claims; if no suitable evidence is acquired, keep
    the gap open without claiming exhaustive absence.
  - Obtain complete Halomonas qiaohouensis growth-assay Methods, timing and controls
    before selecting any salt-response edge; retain the record gap if the necessary
    evidence remains unavailable.
limitations:
- Reassessed on the reconciled current baseline 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
  The old private identity-change plan is obsolete; current source attribution is
  preserved. No maintained save, new graph or coverage increment has occurred yet.
- Same-agent scientific assessment, not independent peer review.
- Xiao original PDF pp.1-4 were inspected; later Results, Discussion and external
  supplement were not fully inspected. Its original sampling supports identity, not
  a controlled environmental-effect edge.
- Bao evidence was read from a preserved Tavily extraction of the publisher page.
  Direct publisher and Crossref-linked requests returned HTTP403; the native ladder
  also failed with incomplete metadata. These failures do not prove that the paper
  is paywalled or legally unavailable.
- The YPL8 source wording saline soil, halite is ambiguous. No soil-only provenance,
  exact exposure duration, independent replication or quantified lysis effect is inferred.
- A primary Methods excerpt from the Turda study, DOI10.1007/s11084-014-9375-4, specifies
  salt and water samples, so it is not selected as soil evidence. The KCY07-B2 genome
  report gives mine provenance without resolving soil material in the inspected section.
- No exhaustive search or permanent causal inapplicability is claimed; further research
  remains necessary.
- The bounded OLS query and ignored-inclusive exact-phrase search of pinned terms,
  curation definitions and structured-review YAML did not identify an exact ontology
  identity.
- Licensed Xiao PDF and rights-unresolved Bao extraction remain local. Public OLS
  original is durably registered with Drive publication pending.
- New Khewra source observations use preserved Tavily extraction responses, not validated
  publisher-original downloads. Only the stated sections were inspected. Their extraction
  hashes must not be described as original article hashes.
- The 2008 shared-library catalog lookup was empty, but subsequent get calls failed
  generically, including an authorized cache-access attempt. This is an unresolved
  retrieval failure, not a verified remote catalog miss or permission to bypass integrity
  checks. No newly acquired original or successful publication is claimed.
- The 2015 publisher text states CC BY 4.0; no original was selected for download
  because its toxicity endpoints were not adopted for this habitat graph. The 2008
  generic Creative Commons statement has not been resolved to an exact license.
- The bounded Valency and web searches also returned saline fields, salt marshes and
  mine-surrounding soils. These are distinct from subsurface salt-mine soil and are
  not substituted.
- The committed full quality gate is still running at this assessment. Structural
  validation cannot resolve the stated scientific evidence gaps.
links:
- https://doi.org/10.1002/jobm.201200200
- https://doi.org/10.1099/ijsem.0.005385
- https://doi.org/10.1007/s11084-014-9375-4
- https://doi.org/10.1186/s40793-015-0113-y
- https://doi.org/10.1590/S1517-838220080001000029
- https://doi.org/10.1186/s40659-015-0046-3
- https://doi.org/10.1007/s10482-014-0189-1
```
