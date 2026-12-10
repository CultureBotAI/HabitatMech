# Glacial-till soil: field-fertilization graph and evidence audit

- Review: 20261210T232158Z-glacial-till-soil-fertilization-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T23:16:35Z
- Finished UTC: 2026-12-10T23:21:58Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The randomized Puca field study supports a private two-edge graph for combined fertilization and bacterial compositional change. An earlier cited site description establishes the till-derived context. Both maintained notes require literature replacement and removal of a false wind-speed identifier. Broader mechanisms, molecular mediators and full publication QC remain incomplete.

## Scope And Provenance

Whole soil record, its contributing GOLD concept and maintained inputs, and every candidate graph element.

Selection: Next soil-priority record lacking a maintained causal graph; follow-up to issue 2441.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 234af6e40bdb138c54258bdb87738d9b8e8c8381.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2629126433 | data/habitats/terrestrial/glacial_till.yaml | generated | glacial till soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.2629126433 | One whole record; zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.2629126433 | One three-node, two-edge candidate validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.2629126433 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Till-derived soil versus parent material and glacier

identity: supported. Targets: habitatmech:GOLD.2629126433.

Retain the soil mint, definition, one till-derived-soil synonym, broader soil parent, ADD mode, source-label exclusion and zero-count omission. The separate 153 biosamples do not replace the source inventory’s assertion count. The glacier, raw till material and a wind-speed quality are not the soil identity.

### Two corrections within each selected notes cell

evidence: concern. Targets: habitatmech:GOLD.2629126433.

Replace the unrelated citation pair with the inspected context and field studies and remove the false ENVO:01001362 parenthetical. Preserve all other cells and actual hierarchy.

### Randomized combined-fertilizer response

graph: supported. Targets: habitatmech:GOLD.2629126433.

One habitat-to-experiment context edge and one combined-fertilizer-to-compositional-shift edge preserve field randomization, four plots per arm, depth and one-year sampling. Evidence for the treatment contrast is separate from evidence for till context.

### Community composition versus mechanisms and long-term development

completeness: unknown. Targets: habitatmech:GOLD.2629126433.

The selected treatment does not isolate N from P, potassium or indirect plant effects. No absolute bacterial growth, nitrogen fixation, phosphatase pathway or universal 85-year acceleration is inferred. Broader till-soil mechanisms and protein mediators remain unreviewed.

## Findings

### F1: Both glacial-till soil notes cite unrelated publications

major / open / confirmed; issue key: gold-2629126433-unrelated-citation-notes.

The stored PMID and DOI identify separate focal-adhesion and methane-seep studies, neither matching the claimed habitat.

### F2: Both notes misidentify atmospheric wind speed as glacial till

major / open / confirmed; issue key: gold-2629126433-wind-speed-as-till-note.

The prose parenthetical ENVO:01001362 denotes atmospheric wind speed. Remove that incorrect identifier without replacing the correct soil parent or inventing a material grounding.

## Recommended Actions And Acceptance Checks

### A1

Apply the two-edge graph and repair both literature and ontology references within the two selected notes cells.

- Preserve all other cells and record fields.
- Append three native history records, inspect a successful forced canary, then regenerate the corpus.
- Run affected tests and strict, corpus, ontology, evidence, history and site gates.
- Save a follow-up assessment without claiming complete scientific coverage or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacial_till.yaml; Whole record; GOLD raw row 1646; decision row 331; term request row 285; source-label exclusion row 127; biosample row 170 | supports | A single GOLD path resolves to the soil mint and the soil parent. Nodes 7678/7679 have zero counted assertions in the ecosystem inventory, omitted from the generated record. A separate exact-path biosample table reports 153 samples; no exact-path triad row is present. Preserve the count distinction, ADD mode and exclusion of ambiguous bare Glacial till as an exact synonym. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26283369/; Previously inspected exact public Valency response, reused without changing its bytes | supports | The stored PMID identifies a talin/focal-adhesion paper, DOI 10.1073/pnas.1512025112. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26394007/; Previously inspected exact public Valency response, reused without changing its bytes | supports | The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS study with PMID 26394007. Neither stored publication establishes till-derived soil. |
| E4 | https://doi.org/10.1371/journal.pone.0102609; Complete main text and captions read through the preserved primary-page extraction; original PDF identity/license checked; original Figure 1 and Table 1 visually inspected | supports | Knelman et al. randomized sixteen 1 m2 field plots among N, P, NP and water controls, four plots per arm. In initially bare, approximately three-year-old Puca forefield soils, paired pre/post bacterial compositional shifts differed between NP and water treatments after one year (Tukey HSD P=0.037). The selected outcome is weighted-UniFrac change, not absolute growth or a biochemical pathway. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2441; Updated complete issue body and exact OPEN-state readback | supports | Issue 2441 now includes both unrelated literature citations and the incorrect atmospheric-wind-speed identifier in the two glacial-till notes. Sub-biocrust repairs are committed locally; publication and boreal-horizon work remain pending. |
| E6 | http://purl.obolibrary.org/obo/ENVO_01001362; Exact OAK labels and committed ontology slice | supports | ENVO:00001998 is soil; ENVO:01001362 is atmospheric wind speed. The latter appears falsely labeled as glacial till in prose, not in the record’s actual broader-parent list. |
| E7 | https://doi.org/10.1098/rspb.2008.0808; Bibliographic/rights header and Methods 2a–b site context only, read from the preserved primary PMC extraction | supports | Schmidt et al. explicitly describe soils inside the Puca Little Ice Age boundary as undeveloped glacial till. The 2014 field study cites this earlier source for site details. Site continuity supports the till-derived context; it does not establish identical plots or sampling years, and this context source is not used to prove the fertilizer response. |
| E8 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001362; Live public OLS JSON; exact obo_id, label, description and obsolescence status inspected | supports | The current term is atmospheric wind speed, defined as the speed of an atmospheric wind, and is_obsolete is false. This agrees with the committed slice and OAK lookup. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The private graph does not yet increase maintained coverage.
- The Puca field experiment has four randomized 1 m2 plots per arm, with two 0–5 cm samples combined into one sample per plot. The NP dose is 5.25 g N/m2 as NH4NO3 plus 0.5 g P/m2 as KH2PO4. The graph describes the whole mixture, including potassium, rather than an isolated nutrient mechanism.
- Treatment contrasts were rarefied to 407 sequences; comparisons with older reference soils used 71. The reported Tukey HSD P=0.037 supports the selected treatment-related compositional shift. No exact effect size is assigned. PERMANOVA comparisons were uncorrected, and non-significance against 85-year soils does not establish equivalence or a maturation rate.
- Sparse vegetation appeared in NP plots after treatment. Sampling away from those plants does not experimentally exclude plant mediation; no exclusively direct microbial effect is claimed. Taxon relative abundance is not absolute growth, and unmeasured N-fixation or phosphatase pathways are excluded.
- The 2014 main text and figure captions were read; original Figure 1 and Table 1 were visually inspected. Supplementary tables and raw sequences were not acquired or reanalyzed.
- Only the 2008 source’s bibliographic/rights header and site/sampling Methods 2a–b were inspected. That source supports site context, not a new causal mechanism. It remains private under its Royal Society copyright notice; transferable redistribution rights were not established and no upload was attempted.
- The selected 2014 CC BY PDF and exact public Valency metadata are verified durable library imports with Drive publication pending, exit 2. Original OAK and OLS lookup responses are preserved; their library registration is in progress at audit preparation.
- Before this audit, ignored-inclusive exact ID/label/slug searches in overlays and native/legacy review roots found sub-biocrust context mentions and an older review of a different freshwater-glacier record. No direct glacial-till overlay or review was found in that bounded search. The older review was read and does not establish this target’s scientific status.
- The misleading identifier appears in notes only. Its removal does not change a structured grounding or parent. No substitute glacial-material ontology identifier is assigned.
- Goransson et al. 2011, DOI 10.1016/j.soilbio.2011.03.006, was inspected only at abstract/metadata level and is not selected for this graph.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 234af6e40bdb138c54258bdb87738d9b8e8c8381.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T232158Z-glacial-till-soil-fertilization-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Glacial-till soil: field-fertilization graph and evidence audit'
started_at: '2026-12-10T23:16:35Z'
finished_at: '2026-12-10T23:21:58Z'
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
summary: The randomized Puca field study supports a private two-edge graph for combined
  fertilization and bacterial compositional change. An earlier cited site description
  establishes the till-derived context. Both maintained notes require literature replacement
  and removal of a false wind-speed identifier. Broader mechanisms, molecular mediators
  and full publication QC remain incomplete.
source:
  git_revision: 234af6e40bdb138c54258bdb87738d9b8e8c8381
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: ec4ff564378f9725b54dce1fbba38eb0edcffaec7695319949a60392c8a250ca
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: 6bcb1f62bad7e49adeff0c2497536ffad6393e919b4e8ddfbf1fc096c3439012
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/glacial_till.yaml
    sha256: 4f5193d53bd8e01a3855a4e5ef948ea565077b94d8de157de6e864ede272bab9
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
- target_id: habitatmech:GOLD.2629126433
  path: data/habitats/terrestrial/glacial_till.yaml
  label: glacial till soil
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
    path: curation/causal_graphs/glacial_till.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole soil record, its contributing GOLD concept and maintained inputs,
    and every candidate graph element.
  selection: Next soil-priority record lacking a maintained causal graph; follow-up
    to issue 2441.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2629126433
  exclusions:
  - target: Sub-biocrust soil GOLD.10fdf7ff5a and boreal C/O/E horizon records
    reason: Sub-biocrust corrections are already committed locally. The six boreal-horizon
      citation notes remain under issues 2424 and 2399; those records receive no new
      scientific assessment here.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/glacial_till.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: One whole record; zero structural errors.
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/till-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: One three-node, two-edge candidate validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacial_till.yaml
  locator: Whole record; GOLD raw row 1646; decision row 331; term request row 285;
    source-label exclusion row 127; biosample row 170
  summary: A single GOLD path resolves to the soil mint and the soil parent. Nodes
    7678/7679 have zero counted assertions in the ecosystem inventory, omitted from
    the generated record. A separate exact-path biosample table reports 153 samples;
    no exact-path triad row is present. Preserve the count distinction, ADD mode and
    exclusion of ambiguous bare Glacial till as an exact synonym.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: aad74e159401b1ef1d1b49721c0be4b9af6ea4ad260c07d3221af22d03f2c830
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26283369/
  locator: Previously inspected exact public Valency response, reused without changing
    its bytes
  summary: The stored PMID identifies a talin/focal-adhesion paper, DOI 10.1073/pnas.1512025112.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: b4596b7d011d7651d40d3817fe6d03192a37f7f696e577c5679bda27107eeb6c
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26394007/
  locator: Previously inspected exact public Valency response, reused without changing
    its bytes
  summary: The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS
    study with PMID 26394007. Neither stored publication establishes till-derived
    soil.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: ed12c43418bcd032bc996e9ff8e791322a0d67cde9f924a95670eee3be68cffc
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0102609
  locator: Complete main text and captions read through the preserved primary-page
    extraction; original PDF identity/license checked; original Figure 1 and Table
    1 visually inspected
  summary: Knelman et al. randomized sixteen 1 m2 field plots among N, P, NP and water
    controls, four plots per arm. In initially bare, approximately three-year-old
    Puca forefield soils, paired pre/post bacterial compositional shifts differed
    between NP and water treatments after one year (Tukey HSD P=0.037). The selected
    outcome is weighted-UniFrac change, not absolute growth or a biochemical pathway.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: c92fe39dbd29d52d5c840039d1330c2a08f44cd47a3235d7724f1b862c60395d
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2441
  locator: Updated complete issue body and exact OPEN-state readback
  summary: Issue 2441 now includes both unrelated literature citations and the incorrect
    atmospheric-wind-speed identifier in the two glacial-till notes. Sub-biocrust
    repairs are committed locally; publication and boreal-horizon work remain pending.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_01001362
  locator: Exact OAK labels and committed ontology slice
  summary: ENVO:00001998 is soil; ENVO:01001362 is atmospheric wind speed. The latter
    appears falsely labeled as glacial till in prose, not in the record’s actual broader-parent
    list.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: cf4baeae144d7e219809e1609eb8c905651082dc11df4da2501fb8dbfe36bb2c
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1098/rspb.2008.0808
  locator: Bibliographic/rights header and Methods 2a–b site context only, read from
    the preserved primary PMC extraction
  summary: Schmidt et al. explicitly describe soils inside the Puca Little Ice Age
    boundary as undeveloped glacial till. The 2014 field study cites this earlier
    source for site details. Site continuity supports the till-derived context; it
    does not establish identical plots or sampling years, and this context source
    is not used to prove the fertilizer response.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: 7478f4bf394f0ad343baa77078905d4d190db3edcad50f0fbd035c542198baac
- evidence_id: E8
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001362
  locator: Live public OLS JSON; exact obo_id, label, description and obsolescence
    status inspected
  summary: The current term is atmospheric wind speed, defined as the speed of an
    atmospheric wind, and is_obsolete is false. This agrees with the committed slice
    and OAK lookup.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: 09a3306bc4c5d16fce3e24dd937d70d88618118febcc32d153856bde406e7f0a
assessments:
- assessment_id: A1
  area: identity
  topic: Till-derived soil versus parent material and glacier
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  summary: Retain the soil mint, definition, one till-derived-soil synonym, broader
    soil parent, ADD mode, source-label exclusion and zero-count omission. The separate
    153 biosamples do not replace the source inventory’s assertion count. The glacier,
    raw till material and a wind-speed quality are not the soil identity.
- assessment_id: A2
  area: evidence
  topic: Two corrections within each selected notes cell
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  summary: Replace the unrelated citation pair with the inspected context and field
    studies and remove the false ENVO:01001362 parenthetical. Preserve all other cells
    and actual hierarchy.
- assessment_id: A3
  area: graph
  topic: Randomized combined-fertilizer response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E4
  - E7
  summary: One habitat-to-experiment context edge and one combined-fertilizer-to-compositional-shift
    edge preserve field randomization, four plots per arm, depth and one-year sampling.
    Evidence for the treatment contrast is separate from evidence for till context.
- assessment_id: A4
  area: completeness
  topic: Community composition versus mechanisms and long-term development
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E4
  - E7
  summary: The selected treatment does not isolate N from P, potassium or indirect
    plant effects. No absolute bacterial growth, nitrogen fixation, phosphatase pathway
    or universal 85-year acceleration is inferred. Broader till-soil mechanisms and
    protein mediators remain unreviewed.
findings:
- category: evidence
  severity: major
  status: open
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.2629126433
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact glacial-till soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact glacial-till soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence and correct identifier labels'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2441
  finding_id: F1
  issue_key: gold-2629126433-unrelated-citation-notes
  title: Both glacial-till soil notes cite unrelated publications
  description: The stored PMID and DOI identify separate focal-adhesion and methane-seep
    studies, neither matching the claimed habitat.
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  normalization_reason: Exact publication identity was verified; the pair is unrelated
    to the habitat.
- category: evidence
  severity: major
  status: open
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.2629126433
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact glacial-till soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact glacial-till soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence and correct identifier labels'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2441
  finding_id: F2
  issue_key: gold-2629126433-wind-speed-as-till-note
  title: Both notes misidentify atmospheric wind speed as glacial till
  description: The prose parenthetical ENVO:01001362 denotes atmospheric wind speed.
    Remove that incorrect identifier without replacing the correct soil parent or
    inventing a material grounding.
  evidence_ids:
  - E1
  - E5
  - E6
  - E8
  normalization_reason: Committed, cached and live ontology evidence agree on the
    label mismatch.
actions:
- action_id: A1
  description: Apply the two-edge graph and repair both literature and ontology references
    within the two selected notes cells.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact glacial-till soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact glacial-till soil definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all other cells and record fields.
  - Append three native history records, inspect a successful forced canary, then
    regenerate the corpus.
  - Run affected tests and strict, corpus, ontology, evidence, history and site gates.
  - Save a follow-up assessment without claiming complete scientific coverage or publication.
limitations:
- Same-agent assessment, not independent peer review.
- The private graph does not yet increase maintained coverage.
- The Puca field experiment has four randomized 1 m2 plots per arm, with two 0–5 cm
  samples combined into one sample per plot. The NP dose is 5.25 g N/m2 as NH4NO3
  plus 0.5 g P/m2 as KH2PO4. The graph describes the whole mixture, including potassium,
  rather than an isolated nutrient mechanism.
- Treatment contrasts were rarefied to 407 sequences; comparisons with older reference
  soils used 71. The reported Tukey HSD P=0.037 supports the selected treatment-related
  compositional shift. No exact effect size is assigned. PERMANOVA comparisons were
  uncorrected, and non-significance against 85-year soils does not establish equivalence
  or a maturation rate.
- Sparse vegetation appeared in NP plots after treatment. Sampling away from those
  plants does not experimentally exclude plant mediation; no exclusively direct microbial
  effect is claimed. Taxon relative abundance is not absolute growth, and unmeasured
  N-fixation or phosphatase pathways are excluded.
- The 2014 main text and figure captions were read; original Figure 1 and Table 1
  were visually inspected. Supplementary tables and raw sequences were not acquired
  or reanalyzed.
- Only the 2008 source’s bibliographic/rights header and site/sampling Methods 2a–b
  were inspected. That source supports site context, not a new causal mechanism. It
  remains private under its Royal Society copyright notice; transferable redistribution
  rights were not established and no upload was attempted.
- The selected 2014 CC BY PDF and exact public Valency metadata are verified durable
  library imports with Drive publication pending, exit 2. Original OAK and OLS lookup
  responses are preserved; their library registration is in progress at audit preparation.
- Before this audit, ignored-inclusive exact ID/label/slug searches in overlays and
  native/legacy review roots found sub-biocrust context mentions and an older review
  of a different freshwater-glacier record. No direct glacial-till overlay or review
  was found in that bounded search. The older review was read and does not establish
  this target’s scientific status.
- The misleading identifier appears in notes only. Its removal does not change a structured
  grounding or parent. No substitute glacial-material ontology identifier is assigned.
- Goransson et al. 2011, DOI 10.1016/j.soilbio.2011.03.006, was inspected only at
  abstract/metadata level and is not selected for this graph.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All inspected authoritative input hashes agree with commit 234af6e40bdb138c54258bdb87738d9b8e8c8381.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2441
- https://github.com/CultureBotAI/HabitatMech/issues/2424
- https://github.com/CultureBotAI/HabitatMech/issues/2399
```
