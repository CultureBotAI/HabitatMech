# Truffle-orchard soil: field graphs, citation and parent audit

- Review: 20261210T234040Z-truffle-orchard-soil-field-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T23:36:15Z
- Finished UTC: 2026-12-10T23:40:40Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two inspected field studies support five private candidate edges for seasonal irrigation and host-carbon tracer recovery. The whole target audit confirms a mismatched mushroom citation and a context-only orchard parent. Apply narrowly guarded repairs while retaining experimental-unit and single-tree limitations; broader mechanism coverage and publication QC remain incomplete.

## Scope And Provenance

Whole soil record, contributing GOLD concept, maintained input routes and every candidate node/edge.

Selection: Next soil-priority record lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 932bd5c5bb8b1a56ff0e93ef7fc30e41be45898e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.308838e7f5 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.308838e7f5 | One private overlay with two graphs, seven nodes and five edges validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.308838e7f5 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Orchard soil versus orchard land unit

identity: concern. Targets: habitatmech:GOLD.308838e7f5.

Retain the soil mint, definition text, one synonym, source-label exclusion, count omission and lifecycle. Exclude the exact GOLD orchard parent and change the definition genus from soil to the more specific orchard soil, retaining ADD mode. Triad context and 47 biosamples do not redefine identity or counted assertions.

### Target-specific citation replacement

evidence: concern. Targets: habitatmech:GOLD.308838e7f5.

Replace the boreal-mushroom citation in the two selected notes with the inspected orchard experiments. Preserve the four fungal-host notes outside this target.

### Field irrigation and host-carbon tracer endpoints

graph: supported. Targets: habitatmech:GOLD.308838e7f5.

Two context edges and three response/recovery edges preserve the field studies separately. Root-tip counts remain distinct from fractional colonization and yield; tracer recovery remains distinct from a specific transport pathway and independent tree-level replication.

### General mechanisms and molecular mediators

completeness: unknown. Targets: habitatmech:GOLD.308838e7f5.

No universal irrigation optimum, causal photosynthesis mediator, exclusive ascogonial conduit, transporter or complete soil-organic-carbon exclusion is established. Other soil functions and molecular mediators remain unreviewed.

## Findings

### F1: Both truffle-orchard notes cite a boreal-mushroom study

major / open / confirmed; issue key: gold-308838e7f5-forest-mushroom-citation.

The matching PMID/DOI pair supports a different sampling context and does not establish the claimed cultivated orchard soil.

### F2: An orchard land unit is not a broader kind of orchard soil

major / open / confirmed; issue key: gold-308838e7f5-orchard-land-parent.

The exact GOLD source path contributes orchard as a parent. Suppress that guarded context-only edge and use the supported orchard-soil definition genus while preserving the narrower mint.

## Recommended Actions And Acceptance Checks

### A1

Apply the five-edge overlay, repair both selected notes, use orchard soil as definition genus and exclude the exact GOLD orchard-parent contribution.

- Preserve all unrelated table cells, source observations and generated records.
- Append native history for each changed maintained surface.
- Inspect a successful forced canary before full regeneration.
- Run affected tests, strict validation, exact corpus reproduction, ontology, evidence, history, semantic-map and site gates.
- Save an applied follow-up without claiming complete scientific coverage or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/truffle_orchard.yaml; Whole record; GOLD row 1667; decision 385; term request 291; source-label exclusion 131; biosample 357; triads 1064–1066 | supports | GOLD node 7684 has zero counted assertions, omitted from the record. The separate exact-path table reports 47 biosamples. The GOLD parent contribution resolves to orchard, while the definition independently supplies soil. Broad biome, local orchard and medium orchard-soil triad roles are context rather than identity. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28539921/; Exact public Valency publication lookup | supports | The stored PMID and DOI match Pent et al. on bacterial communities in boreal-forest mushrooms, not a cultivated truffle-orchard study. |
| E3 | https://doi.org/10.3389/fmicb.2017.00836; Materials and Methods, study sites and Table 1; not the full main text | supports | Fruitbodies were collected in Estonian boreal nature reserves. The listed hosts are basidiomycete mushroom genera; these methods do not establish cultivated Tuber orchard soil. |
| E4 | https://doi.org/10.1007/s00572-013-0545-4; Complete main text and captions read through preserved institutional PDF extraction; original PDF and Figures 1/2 visually inspected | supports | Five orchard blocks crossed five doses with three watering periods. One seedling per unit was excavated after three years. The selected May–July 50% ETo contrast increases T. melanosporum-colonized root-tip count relative to the non-irrigated arm. Treatment randomization and multiplicity correction are not stated. |
| E5 | https://doi.org/10.1371/journal.pone.0064626; Complete main text and Figure 1 caption read; original PDF Tables 3/4/5 and Figure 1 visually inspected | supports | Two canopy 13CO2 pulses to one productive hazel were followed by label recovery in identified mycorrhizas and 2010–2011 ascocarps. Spatial quadrats and multiple truffles are within-tree subsamples. A host-carbon contribution is supported; an exclusive transport conduit and general flux are not established. |
| E6 | http://purl.obolibrary.org/obo/ENVO_00005772; Exact OAK labels and committed ontology terms | supports | ENVO:00001998 is soil, ENVO:00000115 is orchard and ENVO:00005772 is orchard soil. The soil mint is narrower than orchard soil; its occurrence in an orchard does not make it a subtype of the planted land unit. |
| E7 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005772; Whole live public OLS response; exact ID, label, definition and obsolescence status | supports | The current orchard-soil term describes soil in which orchard trees grow and is not obsolete. This agrees with the committed definition and supports the proposed more specific genus. |
| E8 | https://github.com/CultureBotAI/HabitatMech/issues/2442; Whole issue body and exact OPEN-state readback | supports | Both target-specific findings and the proposed guarded repair are recorded in issue 2442. Four other maintained notes citing the mushroom paper concern fungal fruiting-body or inner-tissue records and are excluded from this repair. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review.
- The private graphs do not yet increase maintained coverage.
- The irrigation experiment has five orchard blocks across four sites and 75 experimental units. One seedling was randomly selected per unit for excavation; treatment randomization was not stated. Pairwise t tests used alpha 0.05 without a stated multiplicity correction.
- The watering response is a count of morphologically identified truffle-colonized root tips. Relative Tuber abundance did not change. No soil mycelial biomass, fungal-individual count, truffle yield or general irrigation optimum is inferred.
- The tracer experiment labels one productive tree. Four spatial quadrats, repeated dates and multiple ascocarps do not supply independent labeled-tree replication.
- Host-carbon recovery does not isolate the proposed ascogonial connection, a specific transporter or starch-hydrolysis mechanism. No positive soil-DOC transfer edge is asserted; the sampled soil water extracts were not detectably enriched.
- The tracer paper reports a mycorrhizal peak of 55.35 per mil in text but 52.35 in Table 3; no exact peak is selected. Methods give three ascocarps for the following 2011–2012 harvest while Table 4 gives six; that later harvest is not the selected contrast. Published flux estimates assume synchronized growth and exclude the last 2010–2011 harvest; no general flux is asserted.
- Both selected experiments were read through complete main texts. Original irrigation Figures 1/2 and tracer Tables 3/4/5 and Figure 1 were visually inspected. Other table contents and raw data were not reanalyzed.
- Only the original mushroom paper’s metadata and Materials and Methods were inspected; no complete scientific review of that paper or its fungal-host records is claimed.
- The Springer personal-use irrigation PDF and extraction remain private because the e-offprint prohibits repository self-archiving; no upload was attempted. The selected CC BY tracer PDF and two exact public metadata responses are verified durable library imports with Drive publication pending, exit 2.
- The exact OAK and OLS public responses are now verified durable library imports with Drive publication pending, exit 2.
- Ignored-inclusive ID/label/slug searches in maintained overlays and native/legacy record-review roots found no direct target overlay/review there. Candidate-DOI searches in overlays and native reviews also found no matches. These are bounded pre-application results, not global absence claims.
- Loverock 2026 and Piñuela 2021 were inspected only through discovery metadata/abstracts and are not selected as graph evidence.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 932bd5c5bb8b1a56ff0e93ef7fc30e41be45898e.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T234040Z-truffle-orchard-soil-field-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Truffle-orchard soil: field graphs, citation and parent audit'
started_at: '2026-12-10T23:36:15Z'
finished_at: '2026-12-10T23:40:40Z'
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
summary: Two inspected field studies support five private candidate edges for seasonal
  irrigation and host-carbon tracer recovery. The whole target audit confirms a mismatched
  mushroom citation and a context-only orchard parent. Apply narrowly guarded repairs
  while retaining experimental-unit and single-tree limitations; broader mechanism
  coverage and publication QC remain incomplete.
source:
  git_revision: 932bd5c5bb8b1a56ff0e93ef7fc30e41be45898e
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 1bfef2b2774f3b8b93cf03ca48256cc89013c596b57561257b2bf36b687879f7
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: bd620f9ae415346294eed46b86c15390e4271225f10fb32dfac54eafeeacb09b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: 8276ca7987439fa208ed488dd42a39e0a069092e48d0f7f4b8c54f5413002826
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
- target_id: habitatmech:GOLD.308838e7f5
  path: data/habitats/terrestrial/truffle_orchard.yaml
  label: truffle orchard soil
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
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole soil record, contributing GOLD concept, maintained input routes
    and every candidate node/edge.
  selection: Next soil-priority record lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
  exclusions:
  - target: Fungal fruiting-body GOLD.92cbc36828 and inner-tissue GOLD.0353227a54
      records
    reason: Their four notes also cite the mushroom study, but those host-associated
      contexts are outside this soil audit and are not declared erroneous.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/truffle_orchard.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/truffle-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: One private overlay with two graphs, seven nodes and five edges validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/truffle_orchard.yaml
  locator: Whole record; GOLD row 1667; decision 385; term request 291; source-label
    exclusion 131; biosample 357; triads 1064–1066
  summary: GOLD node 7684 has zero counted assertions, omitted from the record. The
    separate exact-path table reports 47 biosamples. The GOLD parent contribution
    resolves to orchard, while the definition independently supplies soil. Broad biome,
    local orchard and medium orchard-soil triad roles are context rather than identity.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: 881d83b561cf6eece5323b3a7e3074f45f5c990ee0d9a348897da8484e801d20
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28539921/
  locator: Exact public Valency publication lookup
  summary: The stored PMID and DOI match Pent et al. on bacterial communities in boreal-forest
    mushrooms, not a cultivated truffle-orchard study.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: defa206b8d565c033de5b820c65b74ee1a6529b0131d42cb18e6ac6360c86b6a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.00836
  locator: Materials and Methods, study sites and Table 1; not the full main text
  summary: Fruitbodies were collected in Estonian boreal nature reserves. The listed
    hosts are basidiomycete mushroom genera; these methods do not establish cultivated
    Tuber orchard soil.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: 2c2e3dc825b63c88ce1c484c7b78e15b5724642791dfc0104de1d251d77c7751
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s00572-013-0545-4
  locator: Complete main text and captions read through preserved institutional PDF
    extraction; original PDF and Figures 1/2 visually inspected
  summary: Five orchard blocks crossed five doses with three watering periods. One
    seedling per unit was excavated after three years. The selected May–July 50% ETo
    contrast increases T. melanosporum-colonized root-tip count relative to the non-irrigated
    arm. Treatment randomization and multiplicity correction are not stated.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: 069c49fea8b04c0e0380c7873e384a157041f09bb3db62d889e87c97bff926f9
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0064626
  locator: Complete main text and Figure 1 caption read; original PDF Tables 3/4/5
    and Figure 1 visually inspected
  summary: Two canopy 13CO2 pulses to one productive hazel were followed by label
    recovery in identified mycorrhizas and 2010–2011 ascocarps. Spatial quadrats and
    multiple truffles are within-tree subsamples. A host-carbon contribution is supported;
    an exclusive transport conduit and general flux are not established.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: cec04a1e50ab048738e261151e312400dbc0f731696933b23143fbfa649d2466
- evidence_id: E6
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00005772
  locator: Exact OAK labels and committed ontology terms
  summary: ENVO:00001998 is soil, ENVO:00000115 is orchard and ENVO:00005772 is orchard
    soil. The soil mint is narrower than orchard soil; its occurrence in an orchard
    does not make it a subtype of the planted land unit.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: 7bceb5588cbe96dafcf4785698d1c5e822f88750965f69897fe2bf490ddf5534
- evidence_id: E7
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005772
  locator: Whole live public OLS response; exact ID, label, definition and obsolescence
    status
  summary: The current orchard-soil term describes soil in which orchard trees grow
    and is not obsolete. This agrees with the committed definition and supports the
    proposed more specific genus.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
  snapshot_sha256: 55c411c98014764f3bba68d3ecd01b8816d591bae331edbca0162bacd62fe781
- evidence_id: E8
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2442
  locator: Whole issue body and exact OPEN-state readback
  summary: Both target-specific findings and the proposed guarded repair are recorded
    in issue 2442. Four other maintained notes citing the mushroom paper concern fungal
    fruiting-body or inner-tissue records and are excluded from this repair.
  accessed_at: '2026-12-10T23:39:32Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Orchard soil versus orchard land unit
  outcome: concern
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  summary: Retain the soil mint, definition text, one synonym, source-label exclusion,
    count omission and lifecycle. Exclude the exact GOLD orchard parent and change
    the definition genus from soil to the more specific orchard soil, retaining ADD
    mode. Triad context and 47 biosamples do not redefine identity or counted assertions.
- assessment_id: A2
  area: evidence
  topic: Target-specific citation replacement
  outcome: concern
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E8
  summary: Replace the boreal-mushroom citation in the two selected notes with the
    inspected orchard experiments. Preserve the four fungal-host notes outside this
    target.
- assessment_id: A3
  area: graph
  topic: Field irrigation and host-carbon tracer endpoints
  outcome: supported
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E4
  - E5
  summary: Two context edges and three response/recovery edges preserve the field
    studies separately. Root-tip counts remain distinct from fractional colonization
    and yield; tracer recovery remains distinct from a specific transport pathway
    and independent tree-level replication.
- assessment_id: A4
  area: completeness
  topic: General mechanisms and molecular mediators
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E4
  - E5
  summary: No universal irrigation optimum, causal photosynthesis mediator, exclusive
    ascogonial conduit, transporter or complete soil-organic-carbon exclusion is established.
    Other soil functions and molecular mediators remain unreviewed.
findings:
- severity: major
  status: open
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.308838e7f5
  rule_id: 'docs/CURATION.md: real cited evidence and strictly broader parent_habitats'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2442
  category: evidence
  finding_id: F1
  issue_key: gold-308838e7f5-forest-mushroom-citation
  title: Both truffle-orchard notes cite a boreal-mushroom study
  description: The matching PMID/DOI pair supports a different sampling context and
    does not establish the claimed cultivated orchard soil.
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact truffle-orchard item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact truffle-orchard definition row
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  normalization_reason: Publication identity and primary study-site methods were verified.
- severity: major
  status: open
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.308838e7f5
  rule_id: 'docs/CURATION.md: real cited evidence and strictly broader parent_habitats'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2442
  category: grounding
  finding_id: F2
  issue_key: gold-308838e7f5-orchard-land-parent
  title: An orchard land unit is not a broader kind of orchard soil
  description: The exact GOLD source path contributes orchard as a parent. Suppress
    that guarded context-only edge and use the supported orchard-soil definition genus
    while preserving the narrower mint.
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-path parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition genus
  evidence_ids:
  - E1
  - E6
  - E7
  - E8
  normalization_reason: Source-route reconstruction identifies the contribution; ontology
    definitions distinguish the land unit from its soil.
actions:
- action_id: A1
  description: Apply the five-edge overlay, repair both selected notes, use orchard
    soil as definition genus and exclude the exact GOLD orchard-parent contribution.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact truffle-orchard item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact truffle-orchard definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded GOLD parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all unrelated table cells, source observations and generated records.
  - Append native history for each changed maintained surface.
  - Inspect a successful forced canary before full regeneration.
  - Run affected tests, strict validation, exact corpus reproduction, ontology, evidence,
    history, semantic-map and site gates.
  - Save an applied follow-up without claiming complete scientific coverage or publication.
limitations:
- Separate same-agent adversarial assessment, not independent peer review.
- The private graphs do not yet increase maintained coverage.
- The irrigation experiment has five orchard blocks across four sites and 75 experimental
  units. One seedling was randomly selected per unit for excavation; treatment randomization
  was not stated. Pairwise t tests used alpha 0.05 without a stated multiplicity correction.
- The watering response is a count of morphologically identified truffle-colonized
  root tips. Relative Tuber abundance did not change. No soil mycelial biomass, fungal-individual
  count, truffle yield or general irrigation optimum is inferred.
- The tracer experiment labels one productive tree. Four spatial quadrats, repeated
  dates and multiple ascocarps do not supply independent labeled-tree replication.
- Host-carbon recovery does not isolate the proposed ascogonial connection, a specific
  transporter or starch-hydrolysis mechanism. No positive soil-DOC transfer edge is
  asserted; the sampled soil water extracts were not detectably enriched.
- The tracer paper reports a mycorrhizal peak of 55.35 per mil in text but 52.35 in
  Table 3; no exact peak is selected. Methods give three ascocarps for the following
  2011–2012 harvest while Table 4 gives six; that later harvest is not the selected
  contrast. Published flux estimates assume synchronized growth and exclude the last
  2010–2011 harvest; no general flux is asserted.
- Both selected experiments were read through complete main texts. Original irrigation
  Figures 1/2 and tracer Tables 3/4/5 and Figure 1 were visually inspected. Other
  table contents and raw data were not reanalyzed.
- Only the original mushroom paper’s metadata and Materials and Methods were inspected;
  no complete scientific review of that paper or its fungal-host records is claimed.
- The Springer personal-use irrigation PDF and extraction remain private because the
  e-offprint prohibits repository self-archiving; no upload was attempted. The selected
  CC BY tracer PDF and two exact public metadata responses are verified durable library
  imports with Drive publication pending, exit 2.
- The exact OAK and OLS public responses are now verified durable library imports
  with Drive publication pending, exit 2.
- Ignored-inclusive ID/label/slug searches in maintained overlays and native/legacy
  record-review roots found no direct target overlay/review there. Candidate-DOI searches
  in overlays and native reviews also found no matches. These are bounded pre-application
  results, not global absence claims.
- Loverock 2026 and Piñuela 2021 were inspected only through discovery metadata/abstracts
  and are not selected as graph evidence.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All inspected authoritative input hashes agree with commit 932bd5c5bb8b1a56ff0e93ef7fc30e41be45898e.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2442
```
