# Oil reservoir produced water: conditional enrichment response and metadata proposal

- Review: 20261213T135842Z-oil-produced-water-nitrate-and-metadata-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T13:56:07.459307Z
- Finished UTC: 2026-12-13T13:58:42.383939Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private conditional nitrate-response graph and three table changes address missing mechanism evidence, unrelated citations and a context-only parent. Exact ontology equivalence remains unresolved. No proposal is applied.

## Scope And Provenance

One exact GOLD produced-water owner and a narrower facility-derived culture experiment.

Selection: GOLD.72719ea056 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.72719ea056 | data/habitats/terrestrial/produced_water.yaml | generated | oil reservoir produced water |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | habitatmech:GOLD.72719ea056 | Actual exit zero; log SHA256 616d918b070f82f670c99da474f669a6ec1181433d165477bd161b9b59157eb6. |
| Focused native validation: overlay | passed | True | habitatmech:GOLD.72719ea056 | Actual exit zero; log SHA256 3c3be986e606a512d111072bed1f04d36be6d7f75a02750d5de769a18006322b. |
| Focused native validation: projection-strict | passed | True | habitatmech:GOLD.72719ea056 | Actual exit zero; log SHA256 41f6a5cf8b728c6492eb0ef54b23fd3f0bca32efc040eb60e8747d85bfab3799. |
| Actual application and full acceptance | unavailable | True | habitatmech:GOLD.72719ea056 | Actual graph event, native histories, maintained canary, regeneration, evidence/ontology/product checks and fresh full QC remain outstanding. |

## Scientific And Domain Assessments

### Resolved material owner and open exact grounding

identity: concern. Targets: habitatmech:GOLD.72719ea056.

The exact GOLD owner denotes oil-reservoir produced water and is not a landform, injection water or generic produced-water node. ENVO:00002194 is a consequential exact-match candidate. Preserve the current identity pending adjudication; the old no-fit claim is not reaffirmed.

### Experimental response and scope

graph: supported. Targets: habitatmech:GOLD.72719ea056.

One context edge and one response edge preserve the specific enrichment, treatment and salinity. The main-text comparison is sufficient for the qualitative response; no numerical effect or unverified endpoint duration is adopted.

### Negative comparisons and measurement limitations

evidence: supported. Targets: habitatmech:GOLD.72719ea056.

Other enrichments showed no nitrate inhibition, and the lower-salinity culture later resumed sulfate reduction. Starting medium contains sulfide reductant. The graph neither assigns all measured sulfide to new production nor asserts nitrite, enzyme or taxon mediation.

### Unrelated stored citations

provenance: concern. Targets: habitatmech:GOLD.72719ea056.

Both identifiers are unrelated to this habitat. Two notes-only corrections withdraw them explicitly and cite the relevant experiment without claiming historical GOLD specimen equivalence.

### Source context versus superclass

consistency: concern. Targets: habitatmech:GOLD.72719ea056.

The oil-reservoir landform is not a strictly broader water material. The exact source-parent exclusion retains the independent wastewater genus, path, counts and source-label exclusion.

### Counts, aliases and lifecycle

provenance: supported. Targets: habitatmech:GOLD.72719ea056.

Vocabulary nodes, organisms, BioSamples, triad samples and studies retain their distinct units. Authored aliases and exclusion of the ambiguous bare label are preserved. V2 avoids a newly dated confirmation of unresolved grounding. REVIEWED remains a native ITEM-mapping status, not a scientific pass.

### Outstanding identity and acceptance work

completeness: concern. Targets: habitatmech:GOLD.72719ea056.

The private proposal does not resolve the ontology candidate or completely revalidate the universal wording of the retained formation/injected-water definition. Maintained application, canonical persistence and full acceptance remain outstanding.

## Findings

### F1: Supported conditional graph remains private

minor / open / confirmed; issue key: oil-produced-water-nitrate-graph-missing.

The maintained record lacks the scoped enrichment response.

### F2: Oil-reservoir context is represented as a superclass

major / open / confirmed; issue key: oil-produced-water-landform-parent.

A water material inherits a landform through its source path.

### F3: Both stored citation identifiers are unrelated

major / open / confirmed; issue key: oil-produced-water-unrelated-citations.

Decision and definition notes cite dental-biofilm and myelitis publications as habitat support.

### F4: Exact ontology equivalence remains unresolved

major / open / provisional; issue key: oil-produced-water-exact-ontology-candidate.

ENVO:00002194 oil field production water is a consequential candidate. The inspected ontology lacks a definition; native medium annotations alone do not settle coterminality. The current no-fit assertion is not newly endorsed.

## Recommended Actions And Acceptance Checks

### R1

After frozen53 acceptance, apply the exact conditional graph, citation audit and parent correction.

- Refresh input hashes and finding heads; save the native scientific review against its verified Git base before application.
- Apply the graph and three exact table changes; preserve original decision/definition attribution and dates, explicit new audit attribution, source counts, aliases and label exclusion.
- Record one actual graph event and four native histories with exact slug produced_water: one CREATE and three EDIT events.
- Validate overlays, force and read the complete canary, regenerate without pruning, inspect full generated differences and run required evidence, ontology, product, corpus and full QC checks.
- Commit accepted changes and save an applied follow-up before resolving F1-F3. Retain F4 and experimental and historical-sample limitations.

### R2

Adjudicate exact identity and definition scope against ENVO:00002194 before any identifier transition.

- Establish exact scope using ontology and primary source evidence rather than triad presence alone.
- If grounding is supported, audit collisions, retirement and successor/redirect handling, definitions and overlay ownership through native routes; canary and run all grounding/product gates.
- Preserve F4 until a separately evidenced follow-up adjudicates it.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/produced_water.yaml; Complete current YAML | supports | Minted UNGROUNDED/REVIEWED produced-water record with a wastewater definition, two parents, two authored exact aliases and one GOLD vocabulary attestation; no graph, taxa or measured parameters. |
| E2 | .temp/soil-causal-20261210/oil-produced-water-native-context.json; Thirteen selected rows in twelve native tables and bounded owner/slug archive search | supports | Two GOLD nodes share the source path with five ORGANISM assertions. Separate tables have six BioSamples, triads covering four samples/two studies and three study rows. Counts are not summed or equated with the experiment. |
| E3 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.01164/full; Sampling and enrichment Methods, Figure1 caption, enrichment Results referring to S4A-D | supports | The main text supports the within-enrichment nitrate contrast. Facility material is commingled produced water after oil separation; its culture conditions and response are explicitly limited in the graph. |
| E4 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.00856/full; Original title and abstract | supports | The stored DOI concerns pyruvate kinase and cariogenic Streptococcus mutans biofilms, not produced water. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/28539913/; Original metadata and abstract | supports | The stored PMID identifies a herpes simplex myelitis case report, DOI10.3389/fneur.2017.00199, not produced-water evidence. |
| E6 | .temp/soil-causal-20261210/woodland-envo-2026-10-23-original.obo; Complete ENVO:00002194, ENVO:00002185 and ENVO:00002001 stanzas; matching native term/subclass rows | supports | Oil reservoir denotes a subsurface landform. Oil field production water is an active water-material candidate with a liquid-water parent but no definition in the inspected release. The native medium triad supplies a lead, not automatic equivalence. |
| E7 | .temp/soil-causal-20261210/oil-produced-water-an2017-projection-proof-v2.json; Whole candidate, projection, generated diff and three table changes | supports | All three focused validators pass. Exactly one complete concept changes and3217 others remain identical. Changes are graph, parent and derived history; decision/definition attribution and dates are retained in v2. |
| E8 | .temp/soil-causal-20261210/oil-produced-water-an2017-private-v2/source-reading.json; Source-reading scope and actual library results | supports | Publisher main text was inspected. The catalog list was empty and get exited1 with a generic failure. No original acquisition, publication, supplemental figure inspection or pixel reading is claimed. |
| E9 | .temp/soil-causal-20261210/oil-produced-water-an2017-v1-revision.json; Whole first generated projection and recorded v2 correction | supports | V1 re-dated unchanged decision semantics and was not selected. V2 preserves original attribution/date while explicitly dating and attributing the notes-only audit. |

## Limits And Additional Notes

- Same-agent partial scientific assessment, not independent peer review or exhaustive mechanism coverage.
- Whole current/v2 projected record, candidate, capture, generated diff, all13 selected native rows and all three table changes were read.85 incidental archive target lists were parsed; those entire unrelated reviews were not scientifically reassessed.
- Main-text Methods, relevant Results, selected Discussion and captions were inspected. Supplemental figures, figure pixels, raw data and active sequences were not inspected. No protein exemplar is authored.
- The experiment uses a narrower commingled treater-water enrichment; it is not a native field-effect demonstration or reconstruction of the GOLD samples.
- Exact ENVO equivalence and the universal mixture wording of the existing definition remain unadjudicated. Original identity, definition, authored aliases and mapping status are preserved without a new no-fit endorsement.
- Catalog list exited0 empty; get exited1 generically. No source original was downloaded, registered or shared; no failed lookup was reinterpreted as authorization to acquire.
- No canonical review save, actual event/history, maintained canary, commit or full acceptance occurred. F1-F4 remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T135842Z-oil-produced-water-nitrate-and-metadata-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil reservoir produced water: conditional enrichment response and metadata
  proposal'
started_at: '2026-12-13T13:56:07.459307Z'
finished_at: '2026-12-13T13:58:42.383939Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of whole current and projected
    records, original experimental text, exact source rows and native table changes.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 8793f10dd3a3e1d53f2039c989e20e4657995d59
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/produced_water.yaml
    sha256: 8401adecfb72317594ce4a1c795dc0dbbebcdd09c6eaaae67e7334a1aeba8f4a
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.72719ea056
  path: data/habitats/terrestrial/produced_water.yaml
  label: oil reservoir produced water
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/produced_water.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Owner citation correction; unresolved exact grounding
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Owner citation correction
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
summary: One private conditional nitrate-response graph and three table changes address
  missing mechanism evidence, unrelated citations and a context-only parent. Exact
  ontology equivalence remains unresolved. No proposal is applied.
scope:
  description: One exact GOLD produced-water owner and a narrower facility-derived
    culture experiment.
  selection: GOLD.72719ea056 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.72719ea056
  exclusions:
  - target: Other produced-water records, historical sample membership and exhaustive
      mechanisms
    reason: This owner and a conditional material example do not establish those claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/produced_water.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72719ea056
  summary: Actual exit zero; log SHA256 616d918b070f82f670c99da474f669a6ec1181433d165477bd161b9b59157eb6.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/oil-produced-water-an2017-private-v2/produced_water.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72719ea056
  summary: Actual exit zero; log SHA256 3c3be986e606a512d111072bed1f04d36be6d7f75a02750d5de769a18006322b.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/oil-produced-water-an2017-private-v2/projection-produced-water.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72719ea056
  summary: Actual exit zero; log SHA256 41f6a5cf8b728c6492eb0ef54b23fd3f0bca32efc040eb60e8747d85bfab3799.
- check_id: C4
  name: Actual application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.72719ea056
  summary: Actual graph event, native histories, maintained canary, regeneration,
    evidence/ontology/product checks and fresh full QC remain outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/produced_water.yaml
  locator: Complete current YAML
  summary: Minted UNGROUNDED/REVIEWED produced-water record with a wastewater definition,
    two parents, two authored exact aliases and one GOLD vocabulary attestation; no
    graph, taxa or measured parameters.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: 8401adecfb72317594ce4a1c795dc0dbbebcdd09c6eaaae67e7334a1aeba8f4a
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-produced-water-native-context.json
  locator: Thirteen selected rows in twelve native tables and bounded owner/slug archive
    search
  summary: Two GOLD nodes share the source path with five ORGANISM assertions. Separate
    tables have six BioSamples, triads covering four samples/two studies and three
    study rows. Counts are not summed or equated with the experiment.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: 11e9d831500af52b9ba49fb7f85d1175fb583c9e1408570866e03cc655ece7e1
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.01164/full
  locator: Sampling and enrichment Methods, Figure1 caption, enrichment Results referring
    to S4A-D
  summary: The main text supports the within-enrichment nitrate contrast. Facility
    material is commingled produced water after oil separation; its culture conditions
    and response are explicitly limited in the graph.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.00856/full
  locator: Original title and abstract
  summary: The stored DOI concerns pyruvate kinase and cariogenic Streptococcus mutans
    biofilms, not produced water.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/28539913/
  locator: Original metadata and abstract
  summary: The stored PMID identifies a herpes simplex myelitis case report, DOI10.3389/fneur.2017.00199,
    not produced-water evidence.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: .temp/soil-causal-20261210/woodland-envo-2026-10-23-original.obo
  locator: Complete ENVO:00002194, ENVO:00002185 and ENVO:00002001 stanzas; matching
    native term/subclass rows
  summary: Oil reservoir denotes a subsurface landform. Oil field production water
    is an active water-material candidate with a liquid-water parent but no definition
    in the inspected release. The native medium triad supplies a lead, not automatic
    equivalence.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/oil-produced-water-an2017-projection-proof-v2.json
  locator: Whole candidate, projection, generated diff and three table changes
  summary: All three focused validators pass. Exactly one complete concept changes
    and3217 others remain identical. Changes are graph, parent and derived history;
    decision/definition attribution and dates are retained in v2.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: 898a90fd4bab02203a408e660d0f6a9826d7d34dcc5714ad7a2b32f8fd859e20
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-produced-water-an2017-private-v2/source-reading.json
  locator: Source-reading scope and actual library results
  summary: Publisher main text was inspected. The catalog list was empty and get exited1
    with a generic failure. No original acquisition, publication, supplemental figure
    inspection or pixel reading is claimed.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: 9518ceb5ee195ba4ae2cec10a3a24e48144f3f63977cfda5bdbc9b14d9d3a350
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-produced-water-an2017-v1-revision.json
  locator: Whole first generated projection and recorded v2 correction
  summary: V1 re-dated unchanged decision semantics and was not selected. V2 preserves
    original attribution/date while explicitly dating and attributing the notes-only
    audit.
  accessed_at: '2026-12-13T13:58:42.383939Z'
  support: supports
  snapshot_sha256: e029c85451e6c28ff1f78c43989b4537f5d869b64980e673abefae3cef9457a6
assessments:
- assessment_id: A1
  area: identity
  topic: Resolved material owner and open exact grounding
  outcome: concern
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The exact GOLD owner denotes oil-reservoir produced water and is not a
    landform, injection water or generic produced-water node. ENVO:00002194 is a consequential
    exact-match candidate. Preserve the current identity pending adjudication; the
    old no-fit claim is not reaffirmed.
- assessment_id: A2
  area: graph
  topic: Experimental response and scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E3
  - E7
  - E8
  summary: One context edge and one response edge preserve the specific enrichment,
    treatment and salinity. The main-text comparison is sufficient for the qualitative
    response; no numerical effect or unverified endpoint duration is adopted.
- assessment_id: A3
  area: evidence
  topic: Negative comparisons and measurement limitations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E3
  - E8
  summary: Other enrichments showed no nitrate inhibition, and the lower-salinity
    culture later resumed sulfate reduction. Starting medium contains sulfide reductant.
    The graph neither assigns all measured sulfide to new production nor asserts nitrite,
    enzyme or taxon mediation.
- assessment_id: A4
  area: provenance
  topic: Unrelated stored citations
  outcome: concern
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E7
  summary: Both identifiers are unrelated to this habitat. Two notes-only corrections
    withdraw them explicitly and cite the relevant experiment without claiming historical
    GOLD specimen equivalence.
- assessment_id: A5
  area: consistency
  topic: Source context versus superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The oil-reservoir landform is not a strictly broader water material. The
    exact source-parent exclusion retains the independent wastewater genus, path,
    counts and source-label exclusion.
- assessment_id: A6
  area: provenance
  topic: Counts, aliases and lifecycle
  outcome: supported
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E1
  - E2
  - E7
  - E9
  summary: Vocabulary nodes, organisms, BioSamples, triad samples and studies retain
    their distinct units. Authored aliases and exclusion of the ambiguous bare label
    are preserved. V2 avoids a newly dated confirmation of unresolved grounding. REVIEWED
    remains a native ITEM-mapping status, not a scientific pass.
- assessment_id: A7
  area: completeness
  topic: Outstanding identity and acceptance work
  outcome: concern
  target_ids:
  - habitatmech:GOLD.72719ea056
  evidence_ids:
  - E1
  - E6
  - E7
  - E8
  - E9
  summary: The private proposal does not resolve the ontology candidate or completely
    revalidate the universal wording of the retained formation/injected-water definition.
    Maintained application, canonical persistence and full acceptance remain outstanding.
findings:
- finding_id: F1
  issue_key: oil-produced-water-nitrate-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported conditional graph remains private
  description: The maintained record lacks the scoped enrichment response.
  target_ids:
  - habitatmech:GOLD.72719ea056
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/produced_water.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed local defects and a probable grounding gap remain
    open; private validation is not maintained resolution.
- finding_id: F2
  issue_key: oil-produced-water-landform-parent
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Oil-reservoir context is represented as a superclass
  description: A water material inherits a landform through its source path.
  target_ids:
  - habitatmech:GOLD.72719ea056
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed local defects and a probable grounding gap remain
    open; private validation is not maintained resolution.
- finding_id: F3
  issue_key: oil-produced-water-unrelated-citations
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Both stored citation identifiers are unrelated
  description: Decision and definition notes cite dental-biofilm and myelitis publications
    as habitat support.
  target_ids:
  - habitatmech:GOLD.72719ea056
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Owner citation correction; unresolved exact grounding
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Owner citation correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed local defects and a probable grounding gap remain
    open; private validation is not maintained resolution.
- finding_id: F4
  issue_key: oil-produced-water-exact-ontology-candidate
  category: identity
  severity: major
  status: open
  certainty: provisional
  title: Exact ontology equivalence remains unresolved
  description: ENVO:00002194 oil field production water is a consequential candidate.
    The inspected ontology lacks a definition; native medium annotations alone do
    not settle coterminality. The current no-fit assertion is not newly endorsed.
  target_ids:
  - habitatmech:GOLD.72719ea056
  field_paths:
  - identifier
  - grounding_status
  - definition
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Owner citation correction; unresolved exact grounding
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Owner citation correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed local defects and a probable grounding gap remain
    open; private validation is not maintained resolution.
actions:
- action_id: R1
  description: After frozen53 acceptance, apply the exact conditional graph, citation
    audit and parent correction.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.72719ea056
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/produced_water.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Owner citation correction; unresolved exact grounding
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Owner citation correction
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  generator: Native overlays and table loaders; seeder and write_validated_habitat
  acceptance_checks:
  - Refresh input hashes and finding heads; save the native scientific review against
    its verified Git base before application.
  - Apply the graph and three exact table changes; preserve original decision/definition
    attribution and dates, explicit new audit attribution, source counts, aliases
    and label exclusion.
  - 'Record one actual graph event and four native histories with exact slug produced_water:
    one CREATE and three EDIT events.'
  - Validate overlays, force and read the complete canary, regenerate without pruning,
    inspect full generated differences and run required evidence, ontology, product,
    corpus and full QC checks.
  - Commit accepted changes and save an applied follow-up before resolving F1-F3.
    Retain F4 and experimental and historical-sample limitations.
- action_id: R2
  description: Adjudicate exact identity and definition scope against ENVO:00002194
    before any identifier transition.
  finding_ids:
  - F4
  target_ids:
  - habitatmech:GOLD.72719ea056
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Owner citation correction; unresolved exact grounding
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Owner citation correction
  acceptance_checks:
  - Establish exact scope using ontology and primary source evidence rather than triad
    presence alone.
  - If grounding is supported, audit collisions, retirement and successor/redirect
    handling, definitions and overlay ownership through native routes; canary and
    run all grounding/product gates.
  - Preserve F4 until a separately evidenced follow-up adjudicates it.
limitations:
- Same-agent partial scientific assessment, not independent peer review or exhaustive
  mechanism coverage.
- Whole current/v2 projected record, candidate, capture, generated diff, all13 selected
  native rows and all three table changes were read.85 incidental archive target lists
  were parsed; those entire unrelated reviews were not scientifically reassessed.
- Main-text Methods, relevant Results, selected Discussion and captions were inspected.
  Supplemental figures, figure pixels, raw data and active sequences were not inspected.
  No protein exemplar is authored.
- The experiment uses a narrower commingled treater-water enrichment; it is not a
  native field-effect demonstration or reconstruction of the GOLD samples.
- Exact ENVO equivalence and the universal mixture wording of the existing definition
  remain unadjudicated. Original identity, definition, authored aliases and mapping
  status are preserved without a new no-fit endorsement.
- Catalog list exited0 empty; get exited1 generically. No source original was downloaded,
  registered or shared; no failed lookup was reinterpreted as authorization to acquire.
- No canonical review save, actual event/history, maintained canary, commit or full
  acceptance occurred. F1-F4 remain open.
links:
- https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2017.01164/full
- .temp/soil-causal-20261210/oil-produced-water-an2017-projection-proof-v2.json
- .temp/soil-causal-20261210/oil-produced-water-an2017-proposal-reading.json
```
