# Sub-biocrust soil: carbon-assay graph and citation audit

- Review: 20261210T230756Z-sub-biocrust-soil-carbon-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:59:32Z
- Finished UTC: 2026-12-10T23:07:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The inspected mesocosm study supports a private four-edge carbon-assay graph with explicit shading and tracer limitations. Both selected citation notes need repair. The second study limits claims about short-term leachate stimulation. Molecular mediators, field generalization, neighboring citation repairs and full publication QC remain incomplete.

## Scope And Provenance

Whole soil record, its contributing GOLD concept and maintained inputs, and every candidate node and edge.

Selection: Next soil-priority record lacking a maintained causal overlay.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4454897a41b3e55312a597a992bc2f4f640d4968.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.10fdf7ff5a | data/habitats/terrestrial/sub_biocrust.yaml | generated | sub-biocrust soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.10fdf7ff5a | One whole record; zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.10fdf7ff5a | One five-node, four-edge candidate validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.10fdf7ff5a | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Underlying mineral soil and source context

identity: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

Retain the minted identity, definition, two exact synonyms, soil parent, ADD mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle. The 18 biosamples and environmental triads are separate context; they do not replace source assertion units or establish a mechanism.

### Exact citation-note replacement

evidence: concern. Targets: habitatmech:GOLD.10fdf7ff5a.

Replace the unrelated identifier pair in each selected notes cell with the inspected biocrust–soil studies. All other cells and four neighboring records remain unchanged.

### Combined growth treatment and tracer incorporation

graph: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

Four candidate edges comprise two habitat-to-assay context edges, a combined light/growth treatment to bulk-carbon response, and 13CO2 exposure to underlying-soil PLFA label recovery. The graph preserves shading, depth, incubation scope, replication discrepancies and unresolved transport.

### Leaching, mediators and field generalization

completeness: unknown. Targets: habitatmech:GOLD.10fdf7ff5a.

The definition describes a plausible habitat context, but its nutrient-leaching influence is context dependent. Young et al. do not establish that a particular leachate source increases short-term respiration. Witzgall et al. do not isolate fungal transfer or exclude direct dark fixation. No universal field mechanism, nitrogen pathway or protein mediator is assigned.

## Findings

### F1: Both sub-biocrust soil notes cite unrelated publications

major / open / confirmed; issue key: gold-10fdf7ff5a-unrelated-citation-notes.

The PMID and DOI identify different studies, neither of which establishes the soil habitat or its biocrust interactions.

## Recommended Actions And Acceptance Checks

### A1

Apply the four-edge graph and two exact citation-note repairs with append-only native history.

- Preserve unrelated cells and generated fields.
- Inspect a successful forced canary before bulk regeneration.
- Run affected tests and strict, corpus, ontology, evidence, history and site gates.
- Save a follow-up assessment, retaining scientific and publication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sub_biocrust.yaml; Whole record; GOLD raw row 1691; decision row 207; term request row 270; biosample row 531; triad rows 1157–1159 | supports | The source path denotes soil below a biocrust, not the crust itself. GOLD nodes 7707/7708 have zero counted assertions in the ecosystem inventory, which are omitted from the record. The separate exact-path biosample table reports 18 samples; triads describe desert biome, desert and soil biocrust in distinct roles. Soil is the strictly broader parent under ADD mode. No triad identity or source-count summation is warranted. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26283369/; Exact public Valency lookup | supports | The stored PMID identifies Talin determines nanoscale architecture of focal adhesions, DOI 10.1073/pnas.1512025112, unrelated to soil. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26394007/; Exact public Valency lookup and DOI match | supports | The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS study with PMID 26394007, not a sub-biocrust soil study. |
| E4 | https://doi.org/10.1111/gcb.17519; Original institutional PDF; complete main text through data availability; Figures 2 and 6 visually inspected | supports | Witzgall and colleagues reconstructed biocrust–soil mesocosms from pooled Chilean field soil. Under ambient temperature and normal watering, light-enabled crust growth versus shaded bare soil increased underlying 0–1 cm bulk carbon (reported P=0.033). Repeated 13CO2 exposure yielded excess label in underlying-soil PLFA biomarkers. Light and crust growth are combined; tracer recovery does not isolate a transport route. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2441; Complete issue body and OPEN-state readback | supports | Four incorrect citation-note occurrences span sub-biocrust and glacial-till soils. Only the two sub-biocrust notes are selected here. Six additional boreal-horizon occurrences belong to issues 2424 and 2399. |
| E6 | http://purl.obolibrary.org/obo/ENVO_00001998; Committed ontology slice and previously inspected exact OAK response | supports | ENVO:00001998 is soil. It is strictly broader than the mineral layer below a biocrust; the surface crust or desert biome is not promoted to habitat identity. |
| E7 | https://doi.org/10.1016/j.geoderma.2021.115495; Young et al. accepted manuscript returned by CBORG Tavily from the UC institutional PDF URL; main text and all figure captions read, images unavailable | supports | Field and laboratory work near Moab distinguishes the biocrust from underlying mineral soil. Leachate chemistry varies among crust types, but a 24-hour factorial soil incubation detected no respiration difference between leachate sources (P=0.452) and no biomass difference (P=0.86). Differences between field-collected soil origins do not isolate causal long-term leaching. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- Witzgall et al. pooled field soil from five subplots, reconstructed mesocosms and removed the grown crust plus adhering soil before collecting the underlying 0–1 cm layer. Growth lasted 60 days before 73 days of water treatment. The light-grown versus shaded-bare comparison does not isolate biocrust presence from light exposure.
- Methods describe eight incubation replicates pooled by two into four analytical replicates; figures report n=3. This difference is unresolved. One chamber per temperature does not provide independent chamber replication, so no warming-effect edge is selected.
- The selected bulk-carbon contrast is reported P=0.033. A mineral-associated-carbon result at P=0.090 and a nitrogen result at P=0.084 are not selected as significant. Figure 6 caption comparison labels differ from the plotted treatment groups; no exact numerical isotope effect or significance contrast is extracted.
- The 13C-PLFA endpoint supports label incorporation but does not identify an exclusive biocrust source, fungal mediator, transport route or exclusion of direct dark fixation. No gene, protein, measured field flux or universal soil response is inferred.
- Young et al. separated the 0–2 cm crust from underlying mineral soil. Their field pools and crust-type comparisons are observational. The 24-hour assay used 15 g of 2–5 cm soil at 50 percent water-holding capacity with three replicates per soil–leachate pairing; Methods name three crust-source leachates while Results refer to four leachates. No strong absence-of-effect claim or causal soil-origin edge is selected.
- The Witzgall original PDF main text and Figures 2 and 6 were inspected. The printed Dryad DOI did not resolve in the attempted lookup; supplements and raw data were not acquired. That bounded access failure does not establish global dataset absence.
- Young main text and captions were read from the preserved Tavily response. Direct institutional downloads yielded zero-byte files, which were rejected as PDFs. Original figure images were unavailable. The response retains the institutional CC BY-NC notice; registration state is recorded separately.
- The Witzgall CC BY-NC PDF and three public Valency metadata responses are verified durable library imports with Drive publication pending, exit 2. They are not called shared.
- Before this audit, ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy review roots found no direct target overlay or review there. This is a bounded pre-application result, not a repository-wide absence claim.
- Issue 2441 remains open for glacial-till citation repairs. The six boreal-horizon notes remain with issues 2424 and 2399; their other scientific claims were not assessed here.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 4454897a41b3e55312a597a992bc2f4f640d4968.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T230756Z-sub-biocrust-soil-carbon-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Sub-biocrust soil: carbon-assay graph and citation audit'
started_at: '2026-12-10T22:59:32Z'
finished_at: '2026-12-10T23:07:56Z'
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
summary: The inspected mesocosm study supports a private four-edge carbon-assay graph
  with explicit shading and tracer limitations. Both selected citation notes need
  repair. The second study limits claims about short-term leachate stimulation. Molecular
  mediators, field generalization, neighboring citation repairs and full publication
  QC remain incomplete.
source:
  git_revision: 4454897a41b3e55312a597a992bc2f4f640d4968
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 49358c31509a9d08f1ac5d7fc259f2f2188a5b81adbabadc2d983a3fcb8075dc
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: ca1b0abc18adda5760c81ac4d4729b28f64ab177ab5221c2693429684e494832
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/sub_biocrust.yaml
    sha256: 41c83bcc901d1eda077d370fd575bbfecefb836751a28ae8f843f7ca61b624a6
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
- target_id: habitatmech:GOLD.10fdf7ff5a
  path: data/habitats/terrestrial/sub_biocrust.yaml
  label: sub-biocrust soil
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
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole soil record, its contributing GOLD concept and maintained inputs,
    and every candidate node and edge.
  selection: Next soil-priority record lacking a maintained causal overlay.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  exclusions:
  - target: Glacial till GOLD.2629126433 and boreal horizons GOLD.3bbb8de388, GOLD.3d33a253af,
      GOLD.7bbfe1f8d2
    reason: Whole neighboring records and exact citation-note occurrences were read,
      but their hierarchy and mechanisms are not assessed here. The eight neighboring
      notes remain pending under the cited issues.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/sub_biocrust.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: One whole record; zero structural errors.
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/subcrust-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: One five-node, four-edge candidate validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sub_biocrust.yaml
  locator: Whole record; GOLD raw row 1691; decision row 207; term request row 270;
    biosample row 531; triad rows 1157–1159
  summary: The source path denotes soil below a biocrust, not the crust itself. GOLD
    nodes 7707/7708 have zero counted assertions in the ecosystem inventory, which
    are omitted from the record. The separate exact-path biosample table reports 18
    samples; triads describe desert biome, desert and soil biocrust in distinct roles.
    Soil is the strictly broader parent under ADD mode. No triad identity or source-count
    summation is warranted.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: f92ee30100efce19b094ab8c22ccdbbd139a39a828057b76e2e6747f85e4cc57
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26283369/
  locator: Exact public Valency lookup
  summary: The stored PMID identifies Talin determines nanoscale architecture of focal
    adhesions, DOI 10.1073/pnas.1512025112, unrelated to soil.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: b4596b7d011d7651d40d3817fe6d03192a37f7f696e577c5679bda27107eeb6c
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26394007/
  locator: Exact public Valency lookup and DOI match
  summary: The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS
    study with PMID 26394007, not a sub-biocrust soil study.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: ed12c43418bcd032bc996e9ff8e791322a0d67cde9f924a95670eee3be68cffc
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17519
  locator: Original institutional PDF; complete main text through data availability;
    Figures 2 and 6 visually inspected
  summary: Witzgall and colleagues reconstructed biocrust–soil mesocosms from pooled
    Chilean field soil. Under ambient temperature and normal watering, light-enabled
    crust growth versus shaded bare soil increased underlying 0–1 cm bulk carbon (reported
    P=0.033). Repeated 13CO2 exposure yielded excess label in underlying-soil PLFA
    biomarkers. Light and crust growth are combined; tracer recovery does not isolate
    a transport route.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: 6584323893c21fde3937b0faad363258fa69d2f68e1b665ab2e0b8cc05dabaa1
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2441
  locator: Complete issue body and OPEN-state readback
  summary: Four incorrect citation-note occurrences span sub-biocrust and glacial-till
    soils. Only the two sub-biocrust notes are selected here. Six additional boreal-horizon
    occurrences belong to issues 2424 and 2399.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00001998
  locator: Committed ontology slice and previously inspected exact OAK response
  summary: ENVO:00001998 is soil. It is strictly broader than the mineral layer below
    a biocrust; the surface crust or desert biome is not promoted to habitat identity.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2021.115495
  locator: Young et al. accepted manuscript returned by CBORG Tavily from the UC institutional
    PDF URL; main text and all figure captions read, images unavailable
  summary: Field and laboratory work near Moab distinguishes the biocrust from underlying
    mineral soil. Leachate chemistry varies among crust types, but a 24-hour factorial
    soil incubation detected no respiration difference between leachate sources (P=0.452)
    and no biomass difference (P=0.86). Differences between field-collected soil origins
    do not isolate causal long-term leaching.
  accessed_at: '2026-12-10T23:07:56Z'
  support: supports
  snapshot_sha256: 8a61663cfe1ef228651243df0155d7e3a9e9eabfc552961b543fa348bda10c05
assessments:
- assessment_id: A1
  area: identity
  topic: Underlying mineral soil and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  summary: Retain the minted identity, definition, two exact synonyms, soil parent,
    ADD mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle. The 18 biosamples
    and environmental triads are separate context; they do not replace source assertion
    units or establish a mechanism.
- assessment_id: A2
  area: evidence
  topic: Exact citation-note replacement
  outcome: concern
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  summary: Replace the unrelated identifier pair in each selected notes cell with
    the inspected biocrust–soil studies. All other cells and four neighboring records
    remain unchanged.
- assessment_id: A3
  area: graph
  topic: Combined growth treatment and tracer incorporation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E4
  summary: Four candidate edges comprise two habitat-to-assay context edges, a combined
    light/growth treatment to bulk-carbon response, and 13CO2 exposure to underlying-soil
    PLFA label recovery. The graph preserves shading, depth, incubation scope, replication
    discrepancies and unresolved transport.
- assessment_id: A4
  area: completeness
  topic: Leaching, mediators and field generalization
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E4
  - E7
  summary: The definition describes a plausible habitat context, but its nutrient-leaching
    influence is context dependent. Young et al. do not establish that a particular
    leachate source increases short-term respiration. Witzgall et al. do not isolate
    fungal transfer or exclude direct dark fixation. No universal field mechanism,
    nitrogen pathway or protein mediator is assigned.
findings:
- finding_id: F1
  issue_key: gold-10fdf7ff5a-unrelated-citation-notes
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Both sub-biocrust soil notes cite unrelated publications
  description: The PMID and DOI identify different studies, neither of which establishes
    the soil habitat or its biocrust interactions.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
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
    role: Exact sub-biocrust soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact sub-biocrust soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: Both identifiers are verified and unrelated to the claimed
    habitat.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2441
actions:
- action_id: A1
  description: Apply the four-edge graph and two exact citation-note repairs with
    append-only native history.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact sub-biocrust soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact sub-biocrust soil definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields.
  - Inspect a successful forced canary before bulk regeneration.
  - Run affected tests and strict, corpus, ontology, evidence, history and site gates.
  - Save a follow-up assessment, retaining scientific and publication limits.
limitations:
- Same-agent assessment, not independent peer review.
- The graph is private and does not yet increase maintained coverage.
- Witzgall et al. pooled field soil from five subplots, reconstructed mesocosms and
  removed the grown crust plus adhering soil before collecting the underlying 0–1
  cm layer. Growth lasted 60 days before 73 days of water treatment. The light-grown
  versus shaded-bare comparison does not isolate biocrust presence from light exposure.
- Methods describe eight incubation replicates pooled by two into four analytical
  replicates; figures report n=3. This difference is unresolved. One chamber per temperature
  does not provide independent chamber replication, so no warming-effect edge is selected.
- The selected bulk-carbon contrast is reported P=0.033. A mineral-associated-carbon
  result at P=0.090 and a nitrogen result at P=0.084 are not selected as significant.
  Figure 6 caption comparison labels differ from the plotted treatment groups; no
  exact numerical isotope effect or significance contrast is extracted.
- The 13C-PLFA endpoint supports label incorporation but does not identify an exclusive
  biocrust source, fungal mediator, transport route or exclusion of direct dark fixation.
  No gene, protein, measured field flux or universal soil response is inferred.
- Young et al. separated the 0–2 cm crust from underlying mineral soil. Their field
  pools and crust-type comparisons are observational. The 24-hour assay used 15 g
  of 2–5 cm soil at 50 percent water-holding capacity with three replicates per soil–leachate
  pairing; Methods name three crust-source leachates while Results refer to four leachates.
  No strong absence-of-effect claim or causal soil-origin edge is selected.
- The Witzgall original PDF main text and Figures 2 and 6 were inspected. The printed
  Dryad DOI did not resolve in the attempted lookup; supplements and raw data were
  not acquired. That bounded access failure does not establish global dataset absence.
- Young main text and captions were read from the preserved Tavily response. Direct
  institutional downloads yielded zero-byte files, which were rejected as PDFs. Original
  figure images were unavailable. The response retains the institutional CC BY-NC
  notice; registration state is recorded separately.
- The Witzgall CC BY-NC PDF and three public Valency metadata responses are verified
  durable library imports with Drive publication pending, exit 2. They are not called
  shared.
- Before this audit, ignored-inclusive exact ID/label/slug searches in maintained
  overlays and native/legacy review roots found no direct target overlay or review
  there. This is a bounded pre-application result, not a repository-wide absence claim.
- Issue 2441 remains open for glacial-till citation repairs. The six boreal-horizon
  notes remain with issues 2424 and 2399; their other scientific claims were not assessed
  here.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All inspected authoritative input hashes agree with commit 4454897a41b3e55312a597a992bc2f4f640d4968.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2441
- https://github.com/CultureBotAI/HabitatMech/issues/2424
- https://github.com/CultureBotAI/HabitatMech/issues/2399
```
