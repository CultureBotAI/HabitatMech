# Lakeshore wetland soil: submergence endpoints and citation audit

- Review: 20261210T215827Z-lakeshore-wetland-soil-submergence-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T21:56:33Z
- Finished UTC: 2026-12-10T21:58:27Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The selected Poyang Lake experiment supports a private three-edge graph for day-14 extractable nitrogen pools under controlled submergence. Both maintained evidence notes cite unrelated papers and require a scoped replacement. Native soil identity and parent mode remain defensible; inferred functional genes do not establish causal microbial pathways. Broader habitat completeness and full publication QC remain incomplete.

## Scope And Provenance

Whole generated record, contributing GOLD concept, maintained notes and all candidate nodes and edges.

Selection: Next soil-priority record lacking a maintained causal overlay.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4acd221df86050dd1a5bbca06bd21d18246e67f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.b449dc6329 | One whole record, zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.b449dc6329 | One three-edge candidate validates. Original source endpoints, supplementary pairwise p values and all candidate prose inspected. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.b449dc6329 | The retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Lakeshore wetland soil identity and parent scope

identity: supported. Targets: habitatmech:GOLD.b449dc6329.

Retain the mint, source-context definition, soil parent, REPLACE parent mode, source-label exclusion and zero-count omission. Containing lakeshore context is not a soil superclass. No host taxon or triad value is substituted for identity.

### Exact note citations

evidence: concern. Targets: habitatmech:GOLD.b449dc6329.

Replace only the unrelated citation pair in the two wetland notes with the inspected Poyang seasonal wetland example. Preserve all other cells. This source is not applied to the neighboring upland record.

### Controlled treatment and measured nitrogen endpoints

graph: supported. Targets: habitatmech:GOLD.b449dc6329.

One context edge and two treatment-response edges select day 14, SP12 versus SP0, with three independent buckets each. Ammonium and nitrate are measured pools, not pathway rates. No sterilization control, tracer or measured functional-gene evidence establishes exclusive microbial mediation.

### Definition-wide ecological and mechanistic support

completeness: unknown. Targets: habitatmech:GOLD.b449dc6329.

One Carex-associated seasonal wetland experiment does not establish every permanently saturated lakeshore setting or a complete nitrogen-cycle mechanism. Unspecified treatment allocation and the original timing inconsistency remain limitations.

## Findings

### F1: Both wetland-zone notes cite unrelated papers

major / open / confirmed; issue key: gold-b449dc6329-unrelated-definition-citations.

Decision and definition notes cite a surgical PMID and an antifungal DOI. Neither supports lakeshore wetland soil; generated history and term-request products propagate the pair.

## Recommended Actions And Acceptance Checks

### A1

Apply the scoped graph and two exact citation-note repairs with append-only native histories.

- Preserve all other maintained cells and generated record fields.
- Inspect the actual forced canary before full regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence, history and generated-site checks.
- Save a follow-up scientific disposition; keep upland issue occurrences and full publication prerequisites pending.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_zone.yaml; Whole record; GOLD raw row 1655; decision row 1041; term request row 392; source-label exclusion row 177 | supports | One GOLD source path and node 7286 resolve to this soil mint. All source counts are zero and omitted, with no exact-path biosample or triad rows. Definition parent mode REPLACE retains soil and removes the containing lakeshore from the superclass list. The lifecycle remains UNGROUNDED/REVIEWED. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/29599963/; Exact Valency lookup reused from the preceding wetland audit | supports | The cited PMID identifies a retroperitoneal schwannoma surgery report, DOI 10.1093/jscr/rjy040. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/29643840/; Exact Valency lookup for the stored DOI | supports | DOI 10.3389/fmicb.2018.00516 identifies Aspergillus terreus azole-resistance work, not lakeshore soil. |
| E4 | https://doi.org/10.1007/s13157-022-01656-1; Original Europe PMC JATS sections 3-7, 9 and 11; original Figures 1-2 visually inspected | supports | Poyang Lake seasonal wetland soil supplied controlled planted mesocosms, with three buckets per water depth. The selected day-14 SP12-versus-SP0 contrast has higher extractable ammonium and lower nitrate. Functional genes were inferred from 16S data and KEGG mappings; no pathway rates or exclusive microbial mediation follow. |
| E5 | http://purl.obolibrary.org/obo/ENVO_00001998; Committed ontology slice and reused exact OAK label response | supports | ENVO:00001998 is soil, a broader material class; lakeshore is spatial context. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2420; Complete issue body and OPEN-state readback | supports | Four erroneous note occurrences span two distinct lakeshore records. This audit covers the wetland record and its two occurrences; the upland repair remains separately pending. |
| E7 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9838405/supplementaryFiles; Original supplemental DOCX, complete Table S1 and opening captions | supports | Day-14 SP12 versus SP0 pairwise p values are 0.007 for ammonium and 0.012 for nitrate. No adjusted-p claim is made. Figure S1 calendar captions differ from the collection narrative; the graph uses elapsed days and the stated establishment period. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The graph is a private candidate and does not yet increase maintained coverage.
- Three buckets per treatment are repeatedly sampled; timepoints are not additional biological replicates. Random treatment allocation was not stated in the inspected methods.
- The graph uses only day-14 SP12 versus SP0. No persistent effect across the full experiment, field flux, pathway rate or exclusive microbial mechanism is inferred.
- The manuscript describes 16S community annotation and KEGG-based potential functions. Predicted genes are not measured gene copies or expression. Carex is plant context, not a microbial mediator.
- Original JATS sections 3-7,9,11, Figures 1-2 and supplemental Table S1 were inspected. Other main-text discussion and supplemental tables/figures were not comprehensively reviewed.
- Supplement Figure S1 captions give November/December dates differing from the Methods collection narrative. The graph records relative time and the stated 25-day establishment, not an exact calendar schedule.
- The original article and supplement lack established current redistribution authorization and remain private; no upload was attempted. Library catalog/get retrieval attempts and validated Europe PMC originals are recorded.
- Selected public Valency metadata is a verified durable library import with Drive publication pending, exit 2. Reused unrelated-publication metadata has the same individually verified pending status; none is called shared.
- Ignored-inclusive bounded searches of maintained overlays and review roots returned no direct target match; this is not a claim about every ignored directory in the repository.
- The neighboring upland record retains two erroneous note occurrences under issue 2420 pending separate source-matched curation.
- Earlier publication-tag and two unrelated copyrighted-source upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 4acd221df86050dd1a5bbca06bd21d18246e67f7.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T215827Z-lakeshore-wetland-soil-submergence-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Lakeshore wetland soil: submergence endpoints and citation audit'
started_at: '2026-12-10T21:56:33Z'
finished_at: '2026-12-10T21:58:27Z'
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
summary: The selected Poyang Lake experiment supports a private three-edge graph for
  day-14 extractable nitrogen pools under controlled submergence. Both maintained
  evidence notes cite unrelated papers and require a scoped replacement. Native soil
  identity and parent mode remain defensible; inferred functional genes do not establish
  causal microbial pathways. Broader habitat completeness and full publication QC
  remain incomplete.
source:
  git_revision: 4acd221df86050dd1a5bbca06bd21d18246e67f7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 93931de95c5d8166f8068cd72128c726be57b80c25a441aaf100287eccfd4ac2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: 61ddf699ca7b7738be59fb8075a61ca2d775eecb926d1d0a9b1699c895fef349
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 513d80e54a91b03a9abe1159112663aa8472eef4c93a09adfbfb25bdf42e581c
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
- target_id: habitatmech:GOLD.b449dc6329
  path: data/habitats/terrestrial/wetland_zone.yaml
  label: lakeshore wetland zone soil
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
    path: curation/causal_graphs/wetland_zone.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole generated record, contributing GOLD concept, maintained notes
    and all candidate nodes and edges.
  selection: Next soil-priority record lacking a maintained causal overlay.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
  exclusions:
  - target: habitatmech:GOLD.16ef0500e1 lakeshore upland zone soil
    reason: Whole record and exact source context inspected as neighboring context.
      The Poyang wetland experiment does not establish a well-drained upland example;
      that record and its two citation repairs remain pending separate evidence assessment.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/wetland_zone.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: One whole record, zero structural errors.
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/lakewet-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: One three-edge candidate validates. Original source endpoints, supplementary
    pairwise p values and all candidate prose inspected.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The retained-base publication prerequisite remains blocked; no full QC
    or whole-corpus scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_zone.yaml
  locator: Whole record; GOLD raw row 1655; decision row 1041; term request row 392;
    source-label exclusion row 177
  summary: One GOLD source path and node 7286 resolve to this soil mint. All source
    counts are zero and omitted, with no exact-path biosample or triad rows. Definition
    parent mode REPLACE retains soil and removes the containing lakeshore from the
    superclass list. The lifecycle remains UNGROUNDED/REVIEWED.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: a69f39624ea2ab2758341faf99f0989d2a067b0a2a53ead53c4e1eb15cb69065
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/29599963/
  locator: Exact Valency lookup reused from the preceding wetland audit
  summary: The cited PMID identifies a retroperitoneal schwannoma surgery report,
    DOI 10.1093/jscr/rjy040.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: 3adb66b102a8e52b49e34bf9c6539a747ddb1e080cb6f9903dba0a5c8f7fd7eb
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/29643840/
  locator: Exact Valency lookup for the stored DOI
  summary: DOI 10.3389/fmicb.2018.00516 identifies Aspergillus terreus azole-resistance
    work, not lakeshore soil.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: cdc17ca3f93f2849ffcc5e8c8612984084e249fc4e10a57016b96f8713722043
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s13157-022-01656-1
  locator: Original Europe PMC JATS sections 3-7, 9 and 11; original Figures 1-2 visually
    inspected
  summary: Poyang Lake seasonal wetland soil supplied controlled planted mesocosms,
    with three buckets per water depth. The selected day-14 SP12-versus-SP0 contrast
    has higher extractable ammonium and lower nitrate. Functional genes were inferred
    from 16S data and KEGG mappings; no pathway rates or exclusive microbial mediation
    follow.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: ba8b6b9fdd6e8527e230e547a60390f1439ad3d449a1663432349eb27a3e6154
- evidence_id: E5
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00001998
  locator: Committed ontology slice and reused exact OAK label response
  summary: ENVO:00001998 is soil, a broader material class; lakeshore is spatial context.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2420
  locator: Complete issue body and OPEN-state readback
  summary: Four erroneous note occurrences span two distinct lakeshore records. This
    audit covers the wetland record and its two occurrences; the upland repair remains
    separately pending.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9838405/supplementaryFiles
  locator: Original supplemental DOCX, complete Table S1 and opening captions
  summary: Day-14 SP12 versus SP0 pairwise p values are 0.007 for ammonium and 0.012
    for nitrate. No adjusted-p claim is made. Figure S1 calendar captions differ from
    the collection narrative; the graph uses elapsed days and the stated establishment
    period.
  accessed_at: '2026-12-10T21:58:27Z'
  support: supports
  snapshot_sha256: 6295eeaff3527c78e6fe74123d9c75a0896da8f36dc4491cb21d648113b2e2b5
assessments:
- assessment_id: A1
  area: identity
  topic: Lakeshore wetland soil identity and parent scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E5
  summary: Retain the mint, source-context definition, soil parent, REPLACE parent
    mode, source-label exclusion and zero-count omission. Containing lakeshore context
    is not a soil superclass. No host taxon or triad value is substituted for identity.
- assessment_id: A2
  area: evidence
  topic: Exact note citations
  outcome: concern
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: Replace only the unrelated citation pair in the two wetland notes with
    the inspected Poyang seasonal wetland example. Preserve all other cells. This
    source is not applied to the neighboring upland record.
- assessment_id: A3
  area: graph
  topic: Controlled treatment and measured nitrogen endpoints
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E4
  - E7
  summary: One context edge and two treatment-response edges select day 14, SP12 versus
    SP0, with three independent buckets each. Ammonium and nitrate are measured pools,
    not pathway rates. No sterilization control, tracer or measured functional-gene
    evidence establishes exclusive microbial mediation.
- assessment_id: A4
  area: completeness
  topic: Definition-wide ecological and mechanistic support
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E4
  summary: One Carex-associated seasonal wetland experiment does not establish every
    permanently saturated lakeshore setting or a complete nitrogen-cycle mechanism.
    Unspecified treatment allocation and the original timing inconsistency remain
    limitations.
findings:
- finding_id: F1
  issue_key: gold-b449dc6329-unrelated-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Both wetland-zone notes cite unrelated papers
  description: Decision and definition notes cite a surgical PMID and an antifungal
    DOI. Neither supports lakeshore wetland soil; generated history and term-request
    products propagate the pair.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: Resolvable but unrelated publications do not support the habitat
    claim.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2420
actions:
- action_id: A1
  description: Apply the scoped graph and two exact citation-note repairs with append-only
    native histories.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all other maintained cells and generated record fields.
  - Inspect the actual forced canary before full regeneration.
  - Run affected tests, strict validation, reproduction, ontology, evidence, history
    and generated-site checks.
  - Save a follow-up scientific disposition; keep upland issue occurrences and full
    publication prerequisites pending.
limitations:
- Same-agent review, not independent peer review.
- The graph is a private candidate and does not yet increase maintained coverage.
- Three buckets per treatment are repeatedly sampled; timepoints are not additional
  biological replicates. Random treatment allocation was not stated in the inspected
  methods.
- The graph uses only day-14 SP12 versus SP0. No persistent effect across the full
  experiment, field flux, pathway rate or exclusive microbial mechanism is inferred.
- The manuscript describes 16S community annotation and KEGG-based potential functions.
  Predicted genes are not measured gene copies or expression. Carex is plant context,
  not a microbial mediator.
- Original JATS sections 3-7,9,11, Figures 1-2 and supplemental Table S1 were inspected.
  Other main-text discussion and supplemental tables/figures were not comprehensively
  reviewed.
- Supplement Figure S1 captions give November/December dates differing from the Methods
  collection narrative. The graph records relative time and the stated 25-day establishment,
  not an exact calendar schedule.
- The original article and supplement lack established current redistribution authorization
  and remain private; no upload was attempted. Library catalog/get retrieval attempts
  and validated Europe PMC originals are recorded.
- Selected public Valency metadata is a verified durable library import with Drive
  publication pending, exit 2. Reused unrelated-publication metadata has the same
  individually verified pending status; none is called shared.
- Ignored-inclusive bounded searches of maintained overlays and review roots returned
  no direct target match; this is not a claim about every ignored directory in the
  repository.
- The neighboring upland record retains two erroneous note occurrences under issue
  2420 pending separate source-matched curation.
- Earlier publication-tag and two unrelated copyrighted-source upload rejections remain
  in force without retry.
- All inspected authoritative input hashes agree with commit 4acd221df86050dd1a5bbca06bd21d18246e67f7.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2420
```
