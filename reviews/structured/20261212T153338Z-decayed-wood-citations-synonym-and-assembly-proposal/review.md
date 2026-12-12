# Decayed wood litter: citation and synonym repairs with a fungal assembly graph

- Review: 20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T15:25:49.658556Z
- Finished UTC: 2026-12-12T15:33:38.276721Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One major citation finding and one minor synonym finding remain open. A private two-row repair and three-node, two-edge graph preserve all 3,217 unrelated complete concepts. The forest-floor material identity is retained; application and final acceptance are pending.

## Scope And Provenance

Whole exact forest-floor decayed-wood owner and all native contributors, plus one field experiment and contextual sources.

Selection: Graphless terrestrial litter owner selected from the soil-related material screen, resolved separately from host-associated decayed wood.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2d60be6d95 | data/habitats/terrestrial/decayed_wood.yaml | generated | decayed wood litter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict validation | passed | True | habitatmech:GOLD.2d60be6d95 | Observed session 41790 exit 0. One complete record, zero errors. |
| Candidate overlay validation | passed | True | habitatmech:GOLD.2d60be6d95 | Observed session 3265 exit 0. Three nodes, two cited edges. |
| Native projection and complete-concept comparison | passed | True | habitatmech:GOLD.2d60be6d95 | Observed session 57570 exit 0. Only target graph, derived curation history and the assessed synonym change; all other concepts remain equal. |
| Projected strict validation | passed | True | habitatmech:GOLD.2d60be6d95 | Observed session 92628 exit 0. One complete projected record, zero errors. |
| Applied whole-corpus acceptance | skipped | True | habitatmech:GOLD.2d60be6d95 | The proposal is unapplied. Baseline QC session 68223 remains live on frozen HEAD 3c42fa4; actual events, history, canary, generation and final gates remain required. |

## Scientific And Domain Assessments

### Material and host-path boundaries

identity: supported. Targets: habitatmech:GOLD.2d60be6d95.

Retain the minted terrestrial forest-floor wood material. It is neither a host organism nor the separate host-associated source concept. No unsupported exact ontology merge is proposed.

### Broader parent and source labels

grounding: supported. Targets: habitatmech:GOLD.2d60be6d95.

The native fallen-plant-material genus supports ENVO:01000628 plant litter. Keep the ADD parent mode and the existing exclusion of the ambiguous bare source label; preserve that label verbatim in the attestation.

### Source counts and mapping status

provenance: supported. Targets: habitatmech:GOLD.2d60be6d95.

Preserve 21 ORGANISM assertions and two source nodes. Do not sum or substitute the later 12 BioSamples. ITEM input derives REVIEWED status; this does not certify complete biological knowledge.

### Active citation identities

evidence: concern. Targets: habitatmech:GOLD.2d60be6d95.

Both active citation identifiers are unrelated. The proposed notes use inspected deadwood sources and leave immutable history and earlier reviews untouched.

### Exact synonym scope

identity: concern. Targets: habitatmech:GOLD.2d60be6d95.

Remove coarse woody debris litter from exact synonyms because it is narrower than the size-unrestricted definition. Retain decomposing wood litter and avoid importing a sampling threshold into identity.

### Fungal arrival treatment and measured responses

graph: supported. Targets: habitatmech:GOLD.2d60be6d95.

The two unsigned affects edges reflect comparisons among seven arrival histories at six and thirteen months, across two starting nitrogen treatments. Ranking changes prevent a universal signed response. Bulk mass includes microbial biomass; nitrogen concentration does not identify fixation or transport.

### Taxa and environmental parameters

scope: unknown. Targets: habitatmech:GOLD.2d60be6d95.

Experimental fungi, substrate tree species and site conditions remain graph scope, not universal residents or characteristic habitat parameters. No new taxon association or molecular mediator is asserted.

### Proposal versus accepted enrichment

completeness: unknown. Targets: habitatmech:GOLD.2d60be6d95.

Private projection is supported and preserves unrelated concepts. Composition, saved review, maintained application, actual history and final acceptance are outstanding.

## Findings

### F1: Active definition notes cite unrelated publications

major / open / confirmed; issue key: habitatmech-gold.2d60be6d95-unrelated-definition-citations.

Both maintained notes cite a pesticide-detection PMID and a Xanthomonas multispecies-biofilm DOI. These identifiers do not support the forest-floor wood definition. The private replacement cites inspected deadwood studies; application remains pending.

### F2: Size-limited coarse wood is not an exact synonym of unrestricted decayed wood litter

minor / open / confirmed; issue key: habitatmech-gold.2d60be6d95-coarse-wood-exact-synonym.

The definition includes fallen branches and wood without a minimum size. The exact synonym coarse woody debris litter introduces a size qualification; the Forest Service protocol distinguishes coarse from fine debris. Remove this exact synonym while preserving the definition and decomposing wood litter alias. No protocol-specific size cutoff is imposed on the habitat.

## Recommended Actions And Acceptance Checks

### R1

Apply the exact citation and synonym repairs with the bounded fungal-arrival graph after baseline QC and review persistence.

- Replace only the two assessed rows; preserve all other rows and unrelated concepts.
- Append one actual graph event and native histories for the graph and both maintained row changes.
- Force-canary, inspect the complete target and generated diff, then render and run required gates.
- Retain definition, parent, counts, source-label exclusion and derived mapping status; remove only the assessed exact synonym.
- Save an applied follow-up preserving both finding keys and predecessor identities.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/decayed_wood.yaml; Whole current record | supports | Minted terrestrial habitat, native definition, plant-litter parent, two exact aliases, one GOLD attestation and four derived history entries. |
| E2 | Authoritative HabitatMech input rows; decisions.tsv:366; term_requests.tsv:166; PATHS.tsv:1613; gold_ecosystem_paths.tsv:405; gold_path_biosamples.tsv:593; ontology_terms.tsv:8129 | supports | One frozen source concept with 21 ORGANISM assertions across nodes 7116 and 7117. The later 12-BioSample count uses a different snapshot and unit. No exact-path triad or study row in the captured inventories. |
| E3 | https://web.stanford.edu/~fukamit/dickie-et-al-2012.pdf; Dickie et al. 2012, Methods; ecosystem Results; Figure 2 and 5 captions; selected Discussion | supports | Seven initial fungal species were compared with the same final ten-species pool in prepared wood discs placed in a New Zealand forest floor. Arrival history affected mass loss and bulk nitrogen at two harvests. The uninoculated group was excluded from statistical tests. |
| E4 | https://journals.asm.org/doi/full/10.1128/msystems.01078-20; Tlaskal et al. 2021, original Results; Study site; Study design and sampling; wood chemistry and gas-flux methods | supports | Fallen beech logs hosted fungal and bacterial activity. This is contextual support for decomposing microbial material; observational omics and gas assays do not isolate a cross-kingdom causal chain. |
| E5 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A27528554+AND+SRC%3AMED&amp;format=json; Exact MED identifier result | supports | PMID 27528554 resolves to An ordered array of hierarchical spheres for surface-enhanced Raman scattering detection of traces of pesticide; DOI:10.1088/0957-4484/27/38/384001. Direct metadata was read in session 83435, exit 0. |
| E6 | https://api.crossref.org/works/10.1038%2Fismej.2016.107; Exact publisher-deposited DOI metadata | supports | DOI:10.1038/ismej.2016.107 resolves to Distinct gene expression profile of Xanthomonas retroflexus engaged in synergistic multispecies biofilm formation. Direct metadata was read in session 83435, exit 0. |
| E7 | Private native projection; Whole written record and exact two-row changes | supports | Definition, parent, source attestations and mapping status remain unchanged. One exact alias is removed. The seed and source-label-exclusion events remain equal; decision and definition events derive from updated inputs. |
| E8 | Current target capture; All maintained overlay YAML and structured-review descendants, including hidden and ignored files | supports | No exact-owner overlay among 323 and no exact-owner prior structured review in this bounded search. |
| E9 | https://www.fs.usda.gov/nrs/pubs/gtr/gtr_nrs22.pdf; Woodall and Monleon 2008, NRS-22, glossary p. 48 (PDF page 50) | supports | The inventory protocol separates coarse and fine woody debris by size. Its numerical thresholds are not asserted as a universal ecological definition. |

## Limits And Additional Notes

- Private and unapplied; no saved scientific review or completed enrichment is claimed.
- Dickie Methods, ecosystem Results, captions and selected Discussion were read in the original author-hosted PDF. Figures were not visually inspected, and supplementary data were not independently evaluated. No significance value is inferred from unviewed plots.
- Dickie shared-library list returned an empty catalog. Its get emitted a generic failure; the terminal tool exit was lost at compaction and is not asserted. Browser full text remained usable. No local Dickie PDF or shared copy is claimed.
- Tlaskal get ended with generic exit 1 in session 7594. The retained original XML matches the catalog hash and prior durable-import receipt; that receipt records publication pending. No new publication or remote availability is claimed.
- The original private v1 projection emitted a complete receipt but its tool terminal status was lost. The revised v2 projection was observed exiting 0 and supersedes v1.
- The Forest Service glossary was read as source text. Its coarse/fine distinction informs the synonym assessment without establishing a universal size threshold.
- No whole-corpus completeness, universal fungal effect or isolated cross-kingdom mechanism is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Decayed wood litter: citation and synonym repairs with a fungal assembly graph'
started_at: '2026-12-12T15:25:49.658556Z'
finished_at: '2026-12-12T15:33:38.276721Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent inspection of the whole target, native inputs, original
    source text and complete private projection. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: One major citation finding and one minor synonym finding remain open. A private
  two-row repair and three-node, two-edge graph preserve all 3,217 unrelated complete
  concepts. The forest-floor material identity is retained; application and final
  acceptance are pending.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/decayed_wood.yaml
    sha256: f135661617f03e5272f731ff7abddb92d5ddc08475793f3096c74833bc6846fe
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.2d60be6d95
  path: data/habitats/terrestrial/decayed_wood.yaml
  label: decayed wood litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decayed_wood.yaml
    role: Proposed mechanism overlay; currently absent
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source attestation
scope:
  description: Whole exact forest-floor decayed-wood owner and all native contributors,
    plus one field experiment and contextual sources.
  selection: Graphless terrestrial litter owner selected from the soil-related material
    screen, resolved separately from host-associated decayed wood.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2d60be6d95
  exclusions:
  - target: habitatmech:GOLD.d27bcd61e0
    reason: Host-associated decayed wood was inspected only as a distinct source-path
      boundary; no full review or graph transfer.
checks:
- check_id: C1
  name: Current strict validation
  command: just validate-strict data/habitats/terrestrial/decayed_wood.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  summary: Observed session 41790 exit 0. One complete record, zero errors.
- check_id: C2
  name: Candidate overlay validation
  command: just validate-causal .temp/soil-causal-20261210/decayed-wood-candidate/decayed_wood.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  summary: Observed session 3265 exit 0. Three nodes, two cited edges.
- check_id: C3
  name: Native projection and complete-concept comparison
  command: uv run python .temp/soil-causal-20261210/prove_decayed_wood_candidate_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  summary: Observed session 57570 exit 0. Only target graph, derived curation history
    and the assessed synonym change; all other concepts remain equal.
- check_id: C4
  name: Projected strict validation
  command: just validate-strict .temp/soil-causal-20261210/decayed-wood-projection-v2/decayed_wood.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  summary: Observed session 92628 exit 0. One complete projected record, zero errors.
- check_id: C5
  name: Applied whole-corpus acceptance
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  summary: The proposal is unapplied. Baseline QC session 68223 remains live on frozen
    HEAD 3c42fa4; actual events, history, canary, generation and final gates remain
    required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/decayed_wood.yaml
  locator: Whole current record
  summary: Minted terrestrial habitat, native definition, plant-litter parent, two
    exact aliases, one GOLD attestation and four derived history entries.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
  snapshot_sha256: f135661617f03e5272f731ff7abddb92d5ddc08475793f3096c74833bc6846fe
- evidence_id: E2
  kind: record_content
  reference: Authoritative HabitatMech input rows
  locator: decisions.tsv:366; term_requests.tsv:166; PATHS.tsv:1613; gold_ecosystem_paths.tsv:405;
    gold_path_biosamples.tsv:593; ontology_terms.tsv:8129
  summary: One frozen source concept with 21 ORGANISM assertions across nodes 7116
    and 7117. The later 12-BioSample count uses a different snapshot and unit. No
    exact-path triad or study row in the captured inventories.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
  snapshot_sha256: 66a1864b7a73a738cb03727e021d33e0a05d099202184220380c4b01e9afdf28
- evidence_id: E3
  kind: primary_source
  reference: https://web.stanford.edu/~fukamit/dickie-et-al-2012.pdf
  locator: Dickie et al. 2012, Methods; ecosystem Results; Figure 2 and 5 captions;
    selected Discussion
  summary: Seven initial fungal species were compared with the same final ten-species
    pool in prepared wood discs placed in a New Zealand forest floor. Arrival history
    affected mass loss and bulk nitrogen at two harvests. The uninoculated group was
    excluded from statistical tests.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://journals.asm.org/doi/full/10.1128/msystems.01078-20
  locator: Tlaskal et al. 2021, original Results; Study site; Study design and sampling;
    wood chemistry and gas-flux methods
  summary: Fallen beech logs hosted fungal and bacterial activity. This is contextual
    support for decomposing microbial material; observational omics and gas assays
    do not isolate a cross-kingdom causal chain.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
  snapshot_sha256: b142087cc0404c859438a32fe78cafbd8bbd7494fda93011a42ad663029d5f4b
- evidence_id: E5
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A27528554+AND+SRC%3AMED&format=json
  locator: Exact MED identifier result
  summary: PMID 27528554 resolves to An ordered array of hierarchical spheres for
    surface-enhanced Raman scattering detection of traces of pesticide; DOI:10.1088/0957-4484/27/38/384001.
    Direct metadata was read in session 83435, exit 0.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
- evidence_id: E6
  kind: authority
  reference: https://api.crossref.org/works/10.1038%2Fismej.2016.107
  locator: Exact publisher-deposited DOI metadata
  summary: DOI:10.1038/ismej.2016.107 resolves to Distinct gene expression profile
    of Xanthomonas retroflexus engaged in synergistic multispecies biofilm formation.
    Direct metadata was read in session 83435, exit 0.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: Private native projection
  locator: Whole written record and exact two-row changes
  summary: Definition, parent, source attestations and mapping status remain unchanged.
    One exact alias is removed. The seed and source-label-exclusion events remain
    equal; decision and definition events derive from updated inputs.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
  snapshot_sha256: 5d131e54ac27f227ce407d16d2a9e46fa29a00ca23544959d131f2854fdccac9
- evidence_id: E8
  kind: validation
  reference: Current target capture
  locator: All maintained overlay YAML and structured-review descendants, including
    hidden and ignored files
  summary: No exact-owner overlay among 323 and no exact-owner prior structured review
    in this bounded search.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
  snapshot_sha256: 9a6b4b4ce8a0a5e5e32ddf930654b9a51a716d8698c7909b4037c18aeda1024a
- evidence_id: E9
  kind: authority
  reference: https://www.fs.usda.gov/nrs/pubs/gtr/gtr_nrs22.pdf
  locator: Woodall and Monleon 2008, NRS-22, glossary p. 48 (PDF page 50)
  summary: The inventory protocol separates coarse and fine woody debris by size.
    Its numerical thresholds are not asserted as a universal ecological definition.
  accessed_at: '2026-12-12T15:33:38.276721Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Material and host-path boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Retain the minted terrestrial forest-floor wood material. It is neither
    a host organism nor the separate host-associated source concept. No unsupported
    exact ontology merge is proposed.
- assessment_id: A2
  area: grounding
  topic: Broader parent and source labels
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  summary: The native fallen-plant-material genus supports ENVO:01000628 plant litter.
    Keep the ADD parent mode and the existing exclusion of the ambiguous bare source
    label; preserve that label verbatim in the attestation.
- assessment_id: A3
  area: provenance
  topic: Source counts and mapping status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  summary: Preserve 21 ORGANISM assertions and two source nodes. Do not sum or substitute
    the later 12 BioSamples. ITEM input derives REVIEWED status; this does not certify
    complete biological knowledge.
- assessment_id: A4
  area: evidence
  topic: Active citation identities
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E2
  - E5
  - E6
  summary: Both active citation identifiers are unrelated. The proposed notes use
    inspected deadwood sources and leave immutable history and earlier reviews untouched.
- assessment_id: A5
  area: identity
  topic: Exact synonym scope
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  - E9
  summary: Remove coarse woody debris litter from exact synonyms because it is narrower
    than the size-unrestricted definition. Retain decomposing wood litter and avoid
    importing a sampling threshold into identity.
- assessment_id: A6
  area: graph
  topic: Fungal arrival treatment and measured responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E3
  - E7
  summary: The two unsigned affects edges reflect comparisons among seven arrival
    histories at six and thirteen months, across two starting nitrogen treatments.
    Ranking changes prevent a universal signed response. Bulk mass includes microbial
    biomass; nitrogen concentration does not identify fixation or transport.
- assessment_id: A7
  area: scope
  topic: Taxa and environmental parameters
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Experimental fungi, substrate tree species and site conditions remain graph
    scope, not universal residents or characteristic habitat parameters. No new taxon
    association or molecular mediator is asserted.
- assessment_id: A8
  area: completeness
  topic: Proposal versus accepted enrichment
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E7
  - E8
  summary: Private projection is supported and preserves unrelated concepts. Composition,
    saved review, maintained application, actual history and final acceptance are
    outstanding.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.2d60be6d95-unrelated-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Active definition notes cite unrelated publications
  description: Both maintained notes cite a pesticide-detection PMID and a Xanthomonas
    multispecies-biofilm DOI. These identifiers do not support the forest-floor wood
    definition. The private replacement cites inspected deadwood studies; application
    remains pending.
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
- finding_id: F2
  issue_key: habitatmech-gold.2d60be6d95-coarse-wood-exact-synonym
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Size-limited coarse wood is not an exact synonym of unrestricted decayed
    wood litter
  description: The definition includes fallen branches and wood without a minimum
    size. The exact synonym coarse woody debris litter introduces a size qualification;
    the Forest Service protocol distinguishes coarse from fine debris. Remove this
    exact synonym while preserving the definition and decomposing wood litter alias.
    No protocol-specific size cutoff is imposed on the habitat.
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
actions:
- action_id: R1
  description: Apply the exact citation and synonym repairs with the bounded fungal-arrival
    graph after baseline QC and review persistence.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decayed_wood.yaml
    role: Proposed mechanism overlay; currently absent
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Replace only the two assessed rows; preserve all other rows and unrelated concepts.
  - Append one actual graph event and native histories for the graph and both maintained
    row changes.
  - Force-canary, inspect the complete target and generated diff, then render and
    run required gates.
  - Retain definition, parent, counts, source-label exclusion and derived mapping
    status; remove only the assessed exact synonym.
  - Save an applied follow-up preserving both finding keys and predecessor identities.
limitations:
- Private and unapplied; no saved scientific review or completed enrichment is claimed.
- Dickie Methods, ecosystem Results, captions and selected Discussion were read in
  the original author-hosted PDF. Figures were not visually inspected, and supplementary
  data were not independently evaluated. No significance value is inferred from unviewed
  plots.
- Dickie shared-library list returned an empty catalog. Its get emitted a generic
  failure; the terminal tool exit was lost at compaction and is not asserted. Browser
  full text remained usable. No local Dickie PDF or shared copy is claimed.
- Tlaskal get ended with generic exit 1 in session 7594. The retained original XML
  matches the catalog hash and prior durable-import receipt; that receipt records
  publication pending. No new publication or remote availability is claimed.
- The original private v1 projection emitted a complete receipt but its tool terminal
  status was lost. The revised v2 projection was observed exiting 0 and supersedes
  v1.
- The Forest Service glossary was read as source text. Its coarse/fine distinction
  informs the synonym assessment without establishing a universal size threshold.
- No whole-corpus completeness, universal fungal effect or isolated cross-kingdom
  mechanism is asserted.
links:
- https://web.stanford.edu/~fukamit/dickie-et-al-2012.pdf
- https://journals.asm.org/doi/full/10.1128/msystems.01078-20
- https://www.fs.usda.gov/nrs/pubs/gtr/gtr_nrs22.pdf
native_verdict: Material identity supported; two open input findings; field graph
  and exact repairs supported pending application
```
