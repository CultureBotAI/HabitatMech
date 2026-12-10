# Vernal pool soil: nitrate assay and citation audit

- Review: 20261210T221423Z-vernal-pool-soil-nitrate-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:13:09Z
- Finished UTC: 2026-12-10T22:14:23Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The inspected Ohio experiment supports a two-edge private graph for nitrate addition and detectable acetylene-block N2O at pH 6. Two soil notes need a verified citation replacement. Preserve the separate soil and freshwater identities. Broader seasonal-definition support, neighboring citation repairs and full publication QC remain incomplete.

## Scope And Provenance

Whole soil record, its contributing GOLD concept and maintained inputs, and every candidate node and edge.

Selection: Next soil-priority record lacking a maintained causal overlay.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 239c8b6c278b4e504e49aee3519268552ba2dbe7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.30027d024a | data/habitats/terrestrial/vernal_pools.yaml | generated | vernal pool wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.30027d024a | One whole record; zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.30027d024a | One two-edge candidate validates after correcting an invalid MICROCOSM evidence enum to native LABORATORY. The initial failed log is retained. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.30027d024a | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Soil versus seasonal water body

identity: supported. Targets: habitatmech:GOLD.30027d024a.

Retain soil identity, source mint, exact synonym, soil parent, REPLACE mode, source-label exclusion and zero-count omission. No host or triad value supplies identity.

### Exact citation-note replacement

evidence: concern. Targets: habitatmech:GOLD.30027d024a.

Replace only the citation pair in each soil note with the explicitly scoped Ohio soil experiment. All other maintained cells and neighboring notes remain unchanged.

### Nitrate intervention and acetylene-block endpoint

graph: supported. Targets: habitatmech:GOLD.30027d024a.

One habitat-to-assay context edge and one observed treatment-response edge preserve pH 6, six jars per arm and below-detection controls. Figure p values compare pH within nitrate groups, not N treatments. No exclusive soil-community mediator, net field flux or quantitative effect size is inferred.

### Seasonal definition and broader mechanisms

completeness: unknown. Targets: habitatmech:GOLD.30027d024a.

The Ohio study confirms vernal-pool soil context but does not validate a globally fixed winter-spring inundation and summer-autumn desiccation calendar. Seasonal and regional definition breadth, natural field fluxes and other pathways remain unreviewed or unresolved; the assay does not close them.

## Findings

### F1: Both soil notes carry an unrelated PMID and unresolved DOI

major / open / confirmed; issue key: gold-30027d024a-unrelated-unresolved-definition-citations.

The decision and definition notes cite a medical decision-making paper and a DOI that currently returns 404. Their generated projections do not supply valid habitat evidence.

## Recommended Actions And Acceptance Checks

### A1

Apply the two-edge soil graph and two exact citation repairs with append-only native history.

- Preserve unrelated cells and generated fields.
- Inspect a successful forced canary before bulk regeneration.
- Run affected tests and strict, corpus, ontology, evidence, history and site gates.
- Save a follow-up disposition without treating the water-body citations or publication block as resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vernal_pools.yaml; Whole record; GOLD raw row 1719; decision row 382; term request row 395; source-label exclusion row 180 | supports | GOLD node 8553 denotes soil in a vernal-pool basin, distinct from water-body node 8552. All raw source counts are zero and omitted. No exact-path biosample or triad rows occur. REPLACE retains only the soil parent; identity and lifecycle remain UNGROUNDED/REVIEWED. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/25084274/; Exact Valency PMID lookup | supports | The stored PMID identifies a medical decision-making paper, DOI 10.1371/journal.pone.0103287, unrelated to vernal pool soil. |
| E3 | https://doi.org/10.1007/s00248-014-0468-0; Direct DOI resolver status and response body | supports | The stored DOI returned HTTP 404 and DOI Not Found at inspection. This is a current resolution failure, not a claim that no bibliographic variant could exist; no similar DOI is silently substituted. |
| E4 | https://doi.org/10.1111/j.1574-6941.2012.01397.x; Original final PDF pages 1–11; full Methods, Results, Discussion and Conclusion; original Figure 3 visually inspected | supports | Four Ohio field-pool soils were premixed for reconstructed soil–sand–leaf microcosms. At pH 6, nitrate addition versus water control yields detectable acetylene-block headspace N2O on days 30 and 31, with six jars per arm. No between-N-treatment p value, field flux, isotope-resolved nitrate fate or causal microbial mediator is established. |
| E5 | https://doi.org/10.1186/1471-2180-13-78; Original XML metadata, permissions and full Methods only | supports | Companion analysis of the same experiment, not an independent replication. Twelve pH-6 jars were sampled and pooled into one metagenomic library per arm. This report differs in sand texture and pulse/sampling timing from the 2012 paper; those details are not combined into a synthetic protocol. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2422; Complete issue body and OPEN-state readback | supports | Four mismatched citation occurrences span the soil and freshwater records. Only the two soil occurrences are selected for this application. |
| E7 | http://purl.obolibrary.org/obo/ENVO_00001998; Committed ontology slice and prior exact OAK response | supports | ENVO:00001998 is soil, the broader material class. The neighboring pond and containing wetland are not identical to soil. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- Six jars per arm contain a premixed four-pool soil sample; this is not four independent field-site replications. The soil–sand–leaf microcosms do not isolate soil from leaf-associated activity.
- Acetylene and imposed anoxia define a potential-denitrification assay. Dissolved N2O was omitted; headspace pressure was uncontrolled; jars were reopened after 16 hours. No isotope tracer or sterilization contrast establishes an exclusive pathway or N source.
- Below detection is not zero. No between-N-treatment p value or absolute rate is asserted; pH effects are excluded, including the discrepant day-31 p values in figure and text.
- The 2013 report uses the same experiment and pooled metagenomic libraries, not independent replication or causal gene evidence. Its sand texture and day-30/about-20-hour timing differ from the 2012 day-29/16-hour protocol; the graph follows 2012 without numeric rate merging.
- Original 2012 main text pages 1–11 and Figure 3 were inspected; final references and supplement were not fully reviewed. Original 2013 metadata, license and full Methods were read; Results and Discussion were not reviewed.
- The licensed 2012 PDF remains private with no upload attempted. Three public Valency responses and the verified CC BY 2.0 original 2013 XML are durable library imports with Drive publication pending, exit 2; none is called shared.
- Ignored-inclusive bounded searches of maintained overlays and review roots establish no direct soil overlay or native review there; they do not establish absence throughout every ignored repository directory.
- The neighbor retains two citation mismatches under issue 2422; historical issue 1585 remains open and is not closed by this audit.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 239c8b6c278b4e504e49aee3519268552ba2dbe7.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T221423Z-vernal-pool-soil-nitrate-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Vernal pool soil: nitrate assay and citation audit'
started_at: '2026-12-10T22:13:09Z'
finished_at: '2026-12-10T22:14:23Z'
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
summary: The inspected Ohio experiment supports a two-edge private graph for nitrate
  addition and detectable acetylene-block N2O at pH 6. Two soil notes need a verified
  citation replacement. Preserve the separate soil and freshwater identities. Broader
  seasonal-definition support, neighboring citation repairs and full publication QC
  remain incomplete.
source:
  git_revision: 239c8b6c278b4e504e49aee3519268552ba2dbe7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: e37a00cb0832e8a00250dab59feaeec9c8c931f35b756c05554029085e4bbb27
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: a37e0f187f9aa75b0e7cb8f0f9237f0bc282d9664dfae163d3436b0564105898
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: c1dccb80b06fc7fd2d394ce639df1c6be7ee2be7b774f61ca62317f5ee1e79a3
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
- target_id: habitatmech:GOLD.30027d024a
  path: data/habitats/terrestrial/vernal_pools.yaml
  label: vernal pool wetland soil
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
    path: curation/causal_graphs/vernal_pools.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole soil record, its contributing GOLD concept and maintained inputs,
    and every candidate node and edge.
  selection: Next soil-priority record lacking a maintained causal overlay.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.30027d024a
  exclusions:
  - target: habitatmech:GOLD.e5e577a249 freshwater vernal pool
    reason: Whole record, source context and historical issue 1585 inspected as neighboring
      context. Current REPLACE defines a pond parent; the old wetland-area-parent
      claim is not repeated as a current defect. Its two citation occurrences and
      aquatic mechanism assessment remain separately pending.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/vernal_pools.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: One whole record; zero structural errors.
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/vernal-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: One two-edge candidate validates after correcting an invalid MICROCOSM
    evidence enum to native LABORATORY. The initial failed log is retained.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vernal_pools.yaml
  locator: Whole record; GOLD raw row 1719; decision row 382; term request row 395;
    source-label exclusion row 180
  summary: GOLD node 8553 denotes soil in a vernal-pool basin, distinct from water-body
    node 8552. All raw source counts are zero and omitted. No exact-path biosample
    or triad rows occur. REPLACE retains only the soil parent; identity and lifecycle
    remain UNGROUNDED/REVIEWED.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: c5f017744cbf9fd0a70869f047a637ebbbd7b8b6d4ffc7d85ccb835d9a06a13d
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25084274/
  locator: Exact Valency PMID lookup
  summary: The stored PMID identifies a medical decision-making paper, DOI 10.1371/journal.pone.0103287,
    unrelated to vernal pool soil.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: c832338bba3bb99c4484cac915ff468391eddd24bce34e6f6edffeb888d35985
- evidence_id: E3
  kind: database
  reference: https://doi.org/10.1007/s00248-014-0468-0
  locator: Direct DOI resolver status and response body
  summary: The stored DOI returned HTTP 404 and DOI Not Found at inspection. This
    is a current resolution failure, not a claim that no bibliographic variant could
    exist; no similar DOI is silently substituted.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: 6831547863e16c8e6004a6765a6849518817755829c064e56eba416dec4d17e6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01397.x
  locator: Original final PDF pages 1–11; full Methods, Results, Discussion and Conclusion;
    original Figure 3 visually inspected
  summary: Four Ohio field-pool soils were premixed for reconstructed soil–sand–leaf
    microcosms. At pH 6, nitrate addition versus water control yields detectable acetylene-block
    headspace N2O on days 30 and 31, with six jars per arm. No between-N-treatment
    p value, field flux, isotope-resolved nitrate fate or causal microbial mediator
    is established.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: f325783dea9a53006aa9c47178f040f801483626b951b112213a04ebd1c394b8
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1186/1471-2180-13-78
  locator: Original XML metadata, permissions and full Methods only
  summary: Companion analysis of the same experiment, not an independent replication.
    Twelve pH-6 jars were sampled and pooled into one metagenomic library per arm.
    This report differs in sand texture and pulse/sampling timing from the 2012 paper;
    those details are not combined into a synthetic protocol.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: c33f2ad6b7e2c58765d1f21da71e9ef0769dfade58cd54e5505544278d858137
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2422
  locator: Complete issue body and OPEN-state readback
  summary: Four mismatched citation occurrences span the soil and freshwater records.
    Only the two soil occurrences are selected for this application.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
- evidence_id: E7
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00001998
  locator: Committed ontology slice and prior exact OAK response
  summary: ENVO:00001998 is soil, the broader material class. The neighboring pond
    and containing wetland are not identical to soil.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
assessments:
- assessment_id: A1
  area: identity
  topic: Soil versus seasonal water body
  outcome: supported
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E4
  - E7
  summary: Retain soil identity, source mint, exact synonym, soil parent, REPLACE
    mode, source-label exclusion and zero-count omission. No host or triad value supplies
    identity.
- assessment_id: A2
  area: evidence
  topic: Exact citation-note replacement
  outcome: concern
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: Replace only the citation pair in each soil note with the explicitly scoped
    Ohio soil experiment. All other maintained cells and neighboring notes remain
    unchanged.
- assessment_id: A3
  area: graph
  topic: Nitrate intervention and acetylene-block endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E4
  - E5
  summary: One habitat-to-assay context edge and one observed treatment-response edge
    preserve pH 6, six jars per arm and below-detection controls. Figure p values
    compare pH within nitrate groups, not N treatments. No exclusive soil-community
    mediator, net field flux or quantitative effect size is inferred.
- assessment_id: A4
  area: completeness
  topic: Seasonal definition and broader mechanisms
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E4
  summary: The Ohio study confirms vernal-pool soil context but does not validate
    a globally fixed winter-spring inundation and summer-autumn desiccation calendar.
    Seasonal and regional definition breadth, natural field fluxes and other pathways
    remain unreviewed or unresolved; the assay does not close them.
findings:
- finding_id: F1
  issue_key: gold-30027d024a-unrelated-unresolved-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Both soil notes carry an unrelated PMID and unresolved DOI
  description: The decision and definition notes cite a medical decision-making paper
    and a DOI that currently returns 404. Their generated projections do not supply
    valid habitat evidence.
  target_ids:
  - habitatmech:GOLD.30027d024a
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
    role: Exact soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: An unrelated publication and currently unresolved DOI do not
    support the habitat claim.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2422
actions:
- action_id: A1
  description: Apply the two-edge soil graph and two exact citation repairs with append-only
    native history.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact soil definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields.
  - Inspect a successful forced canary before bulk regeneration.
  - Run affected tests and strict, corpus, ontology, evidence, history and site gates.
  - Save a follow-up disposition without treating the water-body citations or publication
    block as resolved.
limitations:
- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- Six jars per arm contain a premixed four-pool soil sample; this is not four independent
  field-site replications. The soil–sand–leaf microcosms do not isolate soil from
  leaf-associated activity.
- Acetylene and imposed anoxia define a potential-denitrification assay. Dissolved
  N2O was omitted; headspace pressure was uncontrolled; jars were reopened after 16
  hours. No isotope tracer or sterilization contrast establishes an exclusive pathway
  or N source.
- Below detection is not zero. No between-N-treatment p value or absolute rate is
  asserted; pH effects are excluded, including the discrepant day-31 p values in figure
  and text.
- The 2013 report uses the same experiment and pooled metagenomic libraries, not independent
  replication or causal gene evidence. Its sand texture and day-30/about-20-hour timing
  differ from the 2012 day-29/16-hour protocol; the graph follows 2012 without numeric
  rate merging.
- Original 2012 main text pages 1–11 and Figure 3 were inspected; final references
  and supplement were not fully reviewed. Original 2013 metadata, license and full
  Methods were read; Results and Discussion were not reviewed.
- The licensed 2012 PDF remains private with no upload attempted. Three public Valency
  responses and the verified CC BY 2.0 original 2013 XML are durable library imports
  with Drive publication pending, exit 2; none is called shared.
- Ignored-inclusive bounded searches of maintained overlays and review roots establish
  no direct soil overlay or native review there; they do not establish absence throughout
  every ignored repository directory.
- The neighbor retains two citation mismatches under issue 2422; historical issue
  1585 remains open and is not closed by this audit.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All inspected authoritative input hashes agree with commit 239c8b6c278b4e504e49aee3519268552ba2dbe7.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2422
- https://github.com/CultureBotAI/HabitatMech/issues/1585
```
