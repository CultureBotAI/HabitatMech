# Glacier forefield soil: causal scope and definition citation audit

- Review: 20261210T095015Z-glacier-forefield-causal-audit-provenance
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T09:47:52Z
- Finished UTC: 2026-12-10T09:50:15Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed major findings: genomic potential is encoded as expression and a composite causal chain, and two definition PMIDs identify unrelated articles. Full methods for two mechanism sources and full QC remain unavailable. This observation replaces the earlier incomplete provenance capture with explicit hashes for the maintained overlay and all listed inputs; the scientific findings are unchanged.

## Scope And Provenance

Entire record, authoritative definition/decision rows and four-edge overlay read. Scientific verdict covers graph evidence and exact habitat attachment, plus definition citation identity. Full texts were not acquired for every cited mechanism study.

Selection: Exact GOLD.fa0932d6fe selected during the soil-priority goal to assess an existing graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 27c7b29452a62e3c753e97ca93bc5f14af748d96.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa0932d6fe | data/habitats/terrestrial/glacier_forefield.yaml | generated | glacier forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current overlay validation | passed | True | habitatmech:GOLD.fa0932d6fe | Observed exit 0; structure alone does not establish scientific support. |
| Target closed-schema validation | passed | True | habitatmech:GOLD.fa0932d6fe | Observed exit 0; structure alone does not establish scientific support. |
| Full offline QC | unavailable | True | habitatmech:GOLD.fa0932d6fe | The already-running corpus check has no terminal result. This partial audit does not assert QC success. |

## Scientific And Domain Assessments

### Exact habitat owner

identity: supported. Targets: habitatmech:GOLD.fa0932d6fe.

The record is soil in a glacier forefield, with an exact GOLD path and soil parent. Its habitat identity is not glacier ice, the wider proglacial terrain or a microbial taxon.

### Gene detection versus expression and causal output

graph: concern. Targets: habitatmech:GOLD.fa0932d6fe.

The expresses edge exceeds the inspected metagenomic evidence. The terminal edge also combines molecular potential with nitrogen stocks, plant colonization and asynchronous C/N accumulation without a demonstrated common causal chain.

### Experimental and observational systems

scope: concern. Targets: habitatmech:GOLD.fa0932d6fe.

Duc includes perturbations and may support narrower population-response claims after full-method review. Nash is a DNA-based survey and Huang’s accessible report is a chronosequence analysis; their different systems and endpoints must remain explicit.

### Definition-source identifiers

provenance: concern. Targets: habitatmech:GOLD.fa0932d6fe.

Two PMIDs in maintained definition evidence identify unrelated medical articles. The Bradley DOI is valid but belongs to PMID:25274358. The other legacy DOI was not resolved and is not declared nonexistent.

## Findings

### F1: Genomic detection is encoded as expression and an ecological causal chain

major / open / confirmed; issue key: glacier-forefield-causal-scope.

The expresses predicate is unsupported by the inspected Nash DNA-sequencing methods. The composite nifH/nirS/C/S/Fe node and terminal catalyzes edge also overextend the cited gene/chronosequence evidence to nitrogen-stock accumulation and plant colonization. Correct gene detection semantics, separate sources and endpoints, and substantiate or retire the composite downstream edge. Duc contains experimental treatments and must be assessed on that basis; this finding does not dismiss all three sources as observational.

### F2: Two definition-evidence PMIDs resolve to unrelated medical articles

major / open / confirmed; issue key: glacier-forefield-definition-pmid-mismatch.

Both authoritative curation rows cite PMID:22037740 and PMID:25324264 as glacier-forefield support, but exact lookup resolves them to unrelated medical papers. Retain the valid Bradley review DOI only with its verified PMID:25274358, and resolve or replace the unverified Springer DOI. Correct maintained tables and regenerate; do not rewrite committed historical events.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained graph using source-specific observed versus experimental claims and correct the authoritative definition citations, then regenerate, validate and re-review.

- Every retained edge has source-specific support and exact experimental or observational scope.
- Definition reference identifiers resolve to the cited publication.
- Generated record and pages reproduce from maintained inputs; native validation and required QC pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/glacier_forefield.yaml; Complete graph, five nodes and four edges, and curation history | supports | Read the maintained overlay and entire generated record. The gene node combines nifH, nirS and broad C/S/Fe functions; the gene edge uses expresses and the terminal edge uses catalyzes for a composite ecological outcome. |
| E2 | https://doi.org/10.1093/femsec/fiy114; Methods pp. 2-3; Results and Discussion pp. 4-7; gene abundance and sequence interpretation | supports | Inspected the publisher PDF obtained from the Bristol institutional repository. The study sequences bulk-soil DNA, annotates 70 metagenomes and extracts 185 nif sequences. It establishes genomic detection and inferred functional potential, not measured transcription. The authors explicitly discuss imperfect correspondence between gene abundance and nitrogenase activity; functions of cultured relatives are separate evidence. |
| E3 | https://doi.org/10.1139/w10-100; Primary abstract, PMID:21326352 | partial | The abstract describes nifH microarray population profiling, including laboratory temperature and nitrogen treatments and plant presence. Thus this is not simply an observational study. It does not justify merging the entire multi-study guild and gene set into one proven plant-colonization mechanism. Full methods were not acquired through the available legal-access ladder. |
| E4 | https://doi.org/10.1016/j.scitotenv.2023.164405; Primary abstract, PMID:37245808 | partial | The inspected abstract reports metagenomic/metabolomic and community associations along a 120-year Hailuogou chronosequence. These stated associations and the quoted conclusion do not establish the graph’s composite gene-to-colonization causal edge. Full methods were not acquired; additional experimental evidence elsewhere in the full article has not been ruled out. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/22037740/; Exact PMID title and abstract metadata via Valency | refutes | This PMID identifies a CA-125 study in gynecological disease, not a glacier-forefield soil study. |
| E6 | https://pubmed.ncbi.nlm.nih.gov/25324264/; Exact PMID title, DOI and abstract metadata via Valency | refutes | This PMID identifies a pediatric mediastinitis case report, DOI:10.1177/2150135114539170, not the cited glacier-forefield review. |
| E7 | https://doi.org/10.1098/rspb.2014.0882; PMC4213609 publication metadata; Abstract; sections 1 and 2 | supports | The maintained Royal Society DOI is valid and identifies Bradley et al. 2014, PMID:25274358. The inspected review describes deglaciated forefield soils and distinguishes space-for-time chronosequences from mechanisms. It supports habitat context, not an experimental causal claim. |
| E8 | curation/term_requests.tsv; Exact habitatmech:GOLD.fa0932d6fe row and matching decisions.tsv row | supports | Both maintained rows contain the two mismatched PMIDs. PATHS.tsv and the GOLD inventory resolve the exact soil owner, source path and gold.ecosystem:7974 attestation. The retained soil genus is compatible with that source context. |
| E9 | reviews/structured/20261210T094752Z-glacier-forefield-causal-audit/review.yaml; source.inputs and the identical graph findings | context_only | The earlier saved observation captured the entire generated graph but omitted the separate maintained-overlay hash. It remains immutable. This new observation explicitly captures that overlay, the earlier review and the other inspected inputs. |

## Limits And Additional Notes

- This is a partial assessment, not a completed graph enrichment or corpus-wide scientific pass.
- Duc and Huang full methods were unavailable through the attempted legal-access ladder; only their primary abstracts were assessed.
- The unresolved Springer DOI is not claimed to be globally nonexistent.
- No exhaustive UniProt coverage audit or exact protein reassignment was performed.
- Validated Nash PDF and Bradley HTML were registered locally through the literature CLI; both Drive publications are pending (exit 2).
- Self-review only; full QC remains in progress.
- The earlier review 20261210T094752Z-glacier-forefield-causal-audit lacks a separate overlay hash; use this replacement provenance capture. The earlier bundle was not edited.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T095015Z-glacier-forefield-causal-audit-provenance
kind: record
repository: CultureBotAI/HabitatMech
title: 'Glacier forefield soil: causal scope and definition citation audit'
started_at: '2026-12-10T09:47:52Z'
finished_at: '2026-12-10T09:50:15Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source-by-source review by the agent curating this
    goal; no independent human or second-agent approval.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Two confirmed major findings: genomic potential is encoded as expression
  and a composite causal chain, and two definition PMIDs identify unrelated articles.
  Full methods for two mechanism sources and full QC remain unavailable. This observation
  replaces the earlier incomplete provenance capture with explicit hashes for the
  maintained overlay and all listed inputs; the scientific findings are unchanged.'
source:
  git_revision: 27c7b29452a62e3c753e97ca93bc5f14af748d96
  state: working_tree
  inputs:
  - path: curation/causal_graphs/glacier_forefield.yaml
    sha256: cec05f7a20ab1affc597e41d1aca7a8d150f11308683247a248cac360da1ae42
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: curation/term_requests.tsv
    sha256: 06899933f50e4e11961f2932e3f176b11511c40a3dc984879a7ed48838fc6ebc
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/glacier_forefield.yaml
    sha256: 4a74473b67b6bf8473c4fad590644a3ba1bed4b4bbff516e494ead4a5ad5b5b4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T094752Z-glacier-forefield-causal-audit/review.yaml
    sha256: 5d3aa95693073acfcff923d7e4c4493d1f35d9578882a498bdeca21fd1dccd69
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.fa0932d6fe
  path: data/habitats/terrestrial/glacier_forefield.yaml
  label: glacier forefield soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: causal mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
scope:
  description: Entire record, authoritative definition/decision rows and four-edge
    overlay read. Scientific verdict covers graph evidence and exact habitat attachment,
    plus definition citation identity. Full texts were not acquired for every cited
    mechanism study.
  selection: Exact GOLD.fa0932d6fe selected during the soil-priority goal to assess
    an existing graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa0932d6fe
  exclusions:
  - target: Other 3208 records and exhaustive protein coverage
    reason: Not assessed by this per-record observation.
checks:
- check_id: C1
  name: Current overlay validation
  command: just validate-causal curation/causal_graphs/glacier_forefield.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: Observed exit 0; structure alone does not establish scientific support.
- check_id: C2
  name: Target closed-schema validation
  command: just validate-strict data/habitats/terrestrial/glacier_forefield.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: Observed exit 0; structure alone does not establish scientific support.
- check_id: C3
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The already-running corpus check has no terminal result. This partial audit
    does not assert QC success.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/glacier_forefield.yaml
  locator: Complete graph, five nodes and four edges, and curation history
  accessed_at: '2026-12-10T09:47:52Z'
  support: supports
  summary: Read the maintained overlay and entire generated record. The gene node
    combines nifH, nirS and broad C/S/Fe functions; the gene edge uses expresses and
    the terminal edge uses catalyzes for a composite ecological outcome.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiy114
  locator: Methods pp. 2-3; Results and Discussion pp. 4-7; gene abundance and sequence
    interpretation
  accessed_at: '2026-12-10T09:47:52Z'
  support: supports
  summary: Inspected the publisher PDF obtained from the Bristol institutional repository.
    The study sequences bulk-soil DNA, annotates 70 metagenomes and extracts 185 nif
    sequences. It establishes genomic detection and inferred functional potential,
    not measured transcription. The authors explicitly discuss imperfect correspondence
    between gene abundance and nitrogenase activity; functions of cultured relatives
    are separate evidence.
  snapshot_sha256: a09c48318abd61d5457a01e8597f1e4da15d43f8d264043c62b0780ada78b39f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1139/w10-100
  locator: Primary abstract, PMID:21326352
  accessed_at: '2026-12-10T09:47:52Z'
  support: partial
  summary: The abstract describes nifH microarray population profiling, including
    laboratory temperature and nitrogen treatments and plant presence. Thus this is
    not simply an observational study. It does not justify merging the entire multi-study
    guild and gene set into one proven plant-colonization mechanism. Full methods
    were not acquired through the available legal-access ladder.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2023.164405
  locator: Primary abstract, PMID:37245808
  accessed_at: '2026-12-10T09:47:52Z'
  support: partial
  summary: The inspected abstract reports metagenomic/metabolomic and community associations
    along a 120-year Hailuogou chronosequence. These stated associations and the quoted
    conclusion do not establish the graph’s composite gene-to-colonization causal
    edge. Full methods were not acquired; additional experimental evidence elsewhere
    in the full article has not been ruled out.
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/22037740/
  locator: Exact PMID title and abstract metadata via Valency
  accessed_at: '2026-12-10T09:47:52Z'
  support: refutes
  summary: This PMID identifies a CA-125 study in gynecological disease, not a glacier-forefield
    soil study.
- evidence_id: E6
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25324264/
  locator: Exact PMID title, DOI and abstract metadata via Valency
  accessed_at: '2026-12-10T09:47:52Z'
  support: refutes
  summary: This PMID identifies a pediatric mediastinitis case report, DOI:10.1177/2150135114539170,
    not the cited glacier-forefield review.
- evidence_id: E7
  kind: authority
  reference: https://doi.org/10.1098/rspb.2014.0882
  locator: PMC4213609 publication metadata; Abstract; sections 1 and 2
  accessed_at: '2026-12-10T09:47:52Z'
  support: supports
  summary: The maintained Royal Society DOI is valid and identifies Bradley et al.
    2014, PMID:25274358. The inspected review describes deglaciated forefield soils
    and distinguishes space-for-time chronosequences from mechanisms. It supports
    habitat context, not an experimental causal claim.
  snapshot_sha256: 13399937558404d80078603c3b392352fe31aa98bdf7420b2e96c33e3f65572e
- evidence_id: E8
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact habitatmech:GOLD.fa0932d6fe row and matching decisions.tsv row
  accessed_at: '2026-12-10T09:47:52Z'
  support: supports
  summary: Both maintained rows contain the two mismatched PMIDs. PATHS.tsv and the
    GOLD inventory resolve the exact soil owner, source path and gold.ecosystem:7974
    attestation. The retained soil genus is compatible with that source context.
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261210T094752Z-glacier-forefield-causal-audit/review.yaml
  locator: source.inputs and the identical graph findings
  accessed_at: '2026-12-10T09:50:15Z'
  support: context_only
  summary: The earlier saved observation captured the entire generated graph but omitted
    the separate maintained-overlay hash. It remains immutable. This new observation
    explicitly captures that overlay, the earlier review and the other inspected inputs.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact habitat owner
  outcome: supported
  summary: The record is soil in a glacier forefield, with an exact GOLD path and
    soil parent. Its habitat identity is not glacier ice, the wider proglacial terrain
    or a microbial taxon.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E8
- assessment_id: A2
  area: graph
  topic: Gene detection versus expression and causal output
  outcome: concern
  summary: The expresses edge exceeds the inspected metagenomic evidence. The terminal
    edge also combines molecular potential with nitrogen stocks, plant colonization
    and asynchronous C/N accumulation without a demonstrated common causal chain.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E1
  - E2
  - E4
- assessment_id: A3
  area: scope
  topic: Experimental and observational systems
  outcome: concern
  summary: Duc includes perturbations and may support narrower population-response
    claims after full-method review. Nash is a DNA-based survey and Huang’s accessible
    report is a chronosequence analysis; their different systems and endpoints must
    remain explicit.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E2
  - E3
  - E4
- assessment_id: A4
  area: provenance
  topic: Definition-source identifiers
  outcome: concern
  summary: Two PMIDs in maintained definition evidence identify unrelated medical
    articles. The Bradley DOI is valid but belongs to PMID:25274358. The other legacy
    DOI was not resolved and is not declared nonexistent.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: glacier-forefield-causal-scope
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Genomic detection is encoded as expression and an ecological causal chain
  description: The expresses predicate is unsupported by the inspected Nash DNA-sequencing
    methods. The composite nifH/nirS/C/S/Fe node and terminal catalyzes edge also
    overextend the cited gene/chronosequence evidence to nitrogen-stock accumulation
    and plant colonization. Correct gene detection semantics, separate sources and
    endpoints, and substantiate or retire the composite downstream edge. Duc contains
    experimental treatments and must be assessed on that basis; this finding does
    not dismiss all three sources as observational.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].edges
  - causal_graphs[0].nodes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2379
- finding_id: F2
  issue_key: glacier-forefield-definition-pmid-mismatch
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Two definition-evidence PMIDs resolve to unrelated medical articles
  description: Both authoritative curation rows cite PMID:22037740 and PMID:25324264
    as glacier-forefield support, but exact lookup resolves them to unrelated medical
    papers. Retain the valid Bradley review DOI only with its verified PMID:25274358,
    and resolve or replace the unverified Springer DOI. Correct maintained tables
    and regenerate; do not rewrite committed historical events.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2379
actions:
- action_id: R1
  description: Revise the maintained graph using source-specific observed versus experimental
    claims and correct the authoritative definition citations, then regenerate, validate
    and re-review.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  acceptance_checks:
  - Every retained edge has source-specific support and exact experimental or observational
    scope.
  - Definition reference identifiers resolve to the cited publication.
  - Generated record and pages reproduce from maintained inputs; native validation
    and required QC pass.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: causal mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
  generator: src/habitatmech/seed.py via write_validated_habitat
limitations:
- This is a partial assessment, not a completed graph enrichment or corpus-wide scientific
  pass.
- Duc and Huang full methods were unavailable through the attempted legal-access ladder;
  only their primary abstracts were assessed.
- The unresolved Springer DOI is not claimed to be globally nonexistent.
- No exhaustive UniProt coverage audit or exact protein reassignment was performed.
- Validated Nash PDF and Bradley HTML were registered locally through the literature
  CLI; both Drive publications are pending (exit 2).
- Self-review only; full QC remains in progress.
- The earlier review 20261210T094752Z-glacier-forefield-causal-audit lacks a separate
  overlay hash; use this replacement provenance capture. The earlier bundle was not
  edited.
```
