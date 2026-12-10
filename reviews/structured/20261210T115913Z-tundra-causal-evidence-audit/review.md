# Tundra causal graph: measured DNA endpoints and experimental scope

- Review: 20261210T115913Z-tundra-causal-evidence-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T11:55:35Z
- Finished UTC: 2026-12-10T11:59:13Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two major causal-scope findings and one minor protein-coverage assertion need correction. A two-graph, nine-edge replacement is privately drafted but not applied.

## Scope And Provenance

Whole generated record and maintained overlay inspected, with exact ontology/PREGO context; scientific assessment focuses on the current causal chain and suitability of narrower experimental replacements.

Selection: Exact ENVO tundra biome owner selected during soil-priority curation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 926652231c82a03f5be438ff17f08e4e61102bb5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000180 | data/habitats/terrestrial/tundra_biome.yaml | generated | tundra biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict current-record validation | passed | True | ENVO:01000180 | One record scanned; zero error rows. |
| Private replacement schema validation | passed | False | ENVO:01000180 | Native LinkML validation reported no issues. The authoritative overlay remains unchanged. |
| Full offline quality gates | unavailable | True | ENVO:01000180 | The run started at the prior science batch is still active and has reported a citation-format failure. Review-base publication approval is also pending. No completed QC pass is claimed. |

## Scientific And Domain Assessments

### Exact biome identity and preserved source units

identity: supported. Targets: ENVO:01000180.

Preserve ENVO identity, biome parents, native status and PREGO source associations. Soil experiments are scoped examples within named tundra sites.

### Publication correspondence

evidence: supported. Targets: ENVO:01000180.

All three existing references identify the intended primary publications.

### Direction, measurement type and causal mediation

graph: concern. Targets: ENVO:01000180.

DNA abundance, field ecological changes and laboratory gas responses have been joined into a stronger protein-mediated mechanism than the cited designs isolate.

### Protein-instance availability

completeness: concern. Targets: ENVO:01000180.

No exact active protein instance is established by this gene-family analysis; the current global absence assertion must be narrowed.

## Findings

### F1: Gene-family DNA abundance is encoded as expression

major / open / confirmed; issue key: tundra-metagenomic-abundance-as-expression.

Replace the expresses assertion with the measured DNA endpoint or retire that edge. Romanowicz Methods specify genomic DNA analyses; no transcript or protein measurement supports the current predicate.

### F2: Separate studies are joined into an unisolated iron-protein-methane mechanism

major / open / confirmed; issue key: tundra-composite-iron-methane-causal-scope.

The current chain treats correlated gene abundance and proposed metabolic competition as demonstrated mediation. Preserve the studies as separately scoped experiments or associations. Controlled acetate addition and snow warming provide narrower supported comparisons; neither establishes the entire original chain.

### F3: Protein-example absence claim exceeds the documented search scope

minor / open / confirmed; issue key: tundra-uniprot-absence-scope.

The paper documents a raw-read deposit, while the maintained note asserts that deposited active UniProt examples are absent. No global accession-coverage assessment is established here. State the source measurement and exact remaining uncertainty; do not infer an active protein instance from family abundance.

## Recommended Actions And Acceptance Checks

### R1

Revise only the maintained overlay to retain source-specific experimental comparisons, record retired stable claims, append history and regenerate through a forced canary.

- DNA abundance remains distinct from expression, biochemical activity and inferred mediation.
- Site, horizon, treatment, time point, replication and gas/gene endpoint are explicit.
- Exact biome identity, source attestations and justified native status are unchanged.
- Overlay integrity, history, forced canary, corpus reproduction, full QC and final scientific assessment are completed.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/tundra_biome.yaml; All four edges, all five nodes, complete graph description and both historical curation events | supports | The current overlay labels metagenomic gene abundance as expression and encodes proposed iron-cycle suppression of methane as a demonstrated protein-mediated chain. Its protein note also asserts absence of deposited active UniProt examples. |
| E2 | https://doi.org/10.1038/s43705-023-00326-5; Romanowicz et al. 2023 original PDF: Methods, gene-abundance Results, Discussion and Data Availability | supports | The study used one wet-sedge-tundra field core, homogenized horizon material, three jars per horizon, frozen baseline samples, and DNA samples after 7 and 30 days of incubation at 4 C. DNA spike-in calibrated gene-copy abundance; the study did not measure transcripts or proteins. The authors interpret iron-mediated carbon cycling and explicitly assume suboxic conditions from the observed taxa. No selective gene or iron-guild perturbation isolates the asserted mediation. Raw reads are deposited under PRJNA976224. The cataloged original PDF was independently verified by SHA-256 and size after the literature get command failed. |
| E3 | https://doi.org/10.1073/pnas.1901307116; Johnston et al. 2019 original PMC HTML, Methods, taxonomic/functional Results, Figures 1 and 3 | supports | Six paired snow-warmed/control plots across three blocks were sampled after 4.5 years. The 45-55 cm layer showed higher Methanosarcinales DNA-derived relative abundance; the 15-25 cm layer showed higher relative CAZy annotations. These are different depths and DNA endpoints, not evidence that a shared guild expressed specific proteins or mediated field methane flux. Original Figures 1 and 3 were visually inspected. |
| E4 | https://doi.org/10.1039/d0em00124d; Philben et al. 2020 DOE-hosted accepted manuscript, Methods 2.1-2.2, Results 3.2, Figure 1 and Supplementary Table S1 | supports | At 8 C, 9.2 micromol sodium acetate per gram wet soil increased cumulative CO2/CH4 in Teller incubations by day 180 but decreased both gases in Council incubations by day 60. Each treatment/time point used three laboratory microcosms. The treatment does not isolate pH as the cause of the site difference. Original Figure 1 was visually inspected; this is the accepted-manuscript version, not an asserted publisher PDF. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/37996661/; Exact CBORG Valency lookups and PubMed pages for PMIDs 37996661, 31285347 and 33084697 | supports | All three existing PMID/DOI pairs resolve to the correct tundra publications. The finding concerns causal interpretation, not mismatched publication identity. |
| E6 | data/raw/ontology_terms.tsv; ENVO:01000180 with parents ENVO:00000446 and ENVO:01001370; PATHS.tsv and exact PREGO source rows | supports | The record is an exact tundra biome owner. Its 1971 PREGO assertions use the TAXON unit and score 4; the 25 emitted ranked taxa are source associations, not experimental mechanism evidence. Preserve native SEEDED status, source channels and all counts/units. |
| E7 | reviews/structured; Ignored-inclusive rg searches for ENVO:01000180, tundra_biome, tundra biome and the graph ID across structured reviews and maintained decision/definition tables | supports | The only pre-existing structured-review matches in the searched roots concern a meltwater review that quotes tundra as an environmental-triad context. That is not a scientific review of this tundra target. This bounded search does not claim absence of all references elsewhere. |

## Limits And Additional Notes

- Partial self-review; no correction has been applied and this target is not scientifically completed.
- Philben evidence is the DOE-hosted accepted manuscript. Its original figure and included supplementary dose table were inspected; no exact publisher-pagination equivalence is claimed.
- Johnston reports a field intervention with ecological and thaw changes, not temperature isolated from every covariate. Its DNA endpoints are not direct microbial flux measurements.
- Romanowicz catalog PDF was locally verified and reused after a generic library-get failure; this does not establish current Drive availability. New selected original sources and metadata have locally durable, pending-publication receipts.
- No exhaustive current UniProt search was performed for the uncultured gene families. Missing examples are not replaced with guessed isolate accessions.
- The current full QC run is unfinished; required retained-base publication remains pending explicit approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T115913Z-tundra-causal-evidence-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tundra causal graph: measured DNA endpoints and experimental scope'
started_at: '2026-12-10T11:55:35Z'
finished_at: '2026-12-10T11:59:13Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate evidence assessment by the agent preparing the curation;
    no independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two major causal-scope findings and one minor protein-coverage assertion
  need correction. A two-graph, nine-edge replacement is privately drafted but not
  applied.
source:
  git_revision: 926652231c82a03f5be438ff17f08e4e61102bb5
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/tundra_biome.yaml
    sha256: 7f480e635e264cd0236e0230b6f082e015f8ba71d3fb70849fe08296415ab937
    role: context
  - path: curation/decisions.tsv
    sha256: 087e894682b751e1ef88e476388ef5d15227feb048081c72958ea35805fb6fe9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/tundra_biome.yaml
    sha256: 6722b789ebf54321c0cb59f633767c96570c11ee687119951926ef9de1120b12
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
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
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01000180
  path: data/habitats/terrestrial/tundra_biome.yaml
  label: tundra biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
scope:
  description: Whole generated record and maintained overlay inspected, with exact
    ontology/PREGO context; scientific assessment focuses on the current causal chain
    and suitability of narrower experimental replacements.
  selection: Exact ENVO tundra biome owner selected during soil-priority curation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000180
  exclusions:
  - target: Other tundra and permafrost records
    reason: Distinct owners outside this one-record assessment.
  - target: Independent biological validation of every PREGO taxon association
    reason: Source association provenance was inspected, but the 1971-member source
      population was not independently reassessed as characteristic occupancy.
checks:
- check_id: C1
  name: Strict current-record validation
  command: just validate-strict data/habitats/terrestrial/tundra_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: One record scanned; zero error rows.
- check_id: C2
  name: Private replacement schema validation
  command: just validate-causal .temp/soil-causal-20261210/tundra_biome-overlay-draft.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: Native LinkML validation reported no issues. The authoritative overlay
    remains unchanged.
- check_id: C3
  name: Full offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000180
  summary: The run started at the prior science batch is still active and has reported
    a citation-format failure. Review-base publication approval is also pending. No
    completed QC pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/tundra_biome.yaml
  locator: All four edges, all five nodes, complete graph description and both historical
    curation events
  summary: The current overlay labels metagenomic gene abundance as expression and
    encodes proposed iron-cycle suppression of methane as a demonstrated protein-mediated
    chain. Its protein note also asserts absence of deposited active UniProt examples.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s43705-023-00326-5
  locator: 'Romanowicz et al. 2023 original PDF: Methods, gene-abundance Results,
    Discussion and Data Availability'
  summary: The study used one wet-sedge-tundra field core, homogenized horizon material,
    three jars per horizon, frozen baseline samples, and DNA samples after 7 and 30
    days of incubation at 4 C. DNA spike-in calibrated gene-copy abundance; the study
    did not measure transcripts or proteins. The authors interpret iron-mediated carbon
    cycling and explicitly assume suboxic conditions from the observed taxa. No selective
    gene or iron-guild perturbation isolates the asserted mediation. Raw reads are
    deposited under PRJNA976224. The cataloged original PDF was independently verified
    by SHA-256 and size after the literature get command failed.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
  snapshot_sha256: 33c796f5eeac12f1ca2423ff224a6eb06920179dc22af6372ec61b719eb38bb5
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1901307116
  locator: Johnston et al. 2019 original PMC HTML, Methods, taxonomic/functional Results,
    Figures 1 and 3
  summary: Six paired snow-warmed/control plots across three blocks were sampled after
    4.5 years. The 45-55 cm layer showed higher Methanosarcinales DNA-derived relative
    abundance; the 15-25 cm layer showed higher relative CAZy annotations. These are
    different depths and DNA endpoints, not evidence that a shared guild expressed
    specific proteins or mediated field methane flux. Original Figures 1 and 3 were
    visually inspected.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
  snapshot_sha256: ccd387f743758b05273bb0c0dd8c51246bee7a3735d8c12bd94a02e2a080d170
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1039/d0em00124d
  locator: Philben et al. 2020 DOE-hosted accepted manuscript, Methods 2.1-2.2, Results
    3.2, Figure 1 and Supplementary Table S1
  summary: At 8 C, 9.2 micromol sodium acetate per gram wet soil increased cumulative
    CO2/CH4 in Teller incubations by day 180 but decreased both gases in Council incubations
    by day 60. Each treatment/time point used three laboratory microcosms. The treatment
    does not isolate pH as the cause of the site difference. Original Figure 1 was
    visually inspected; this is the accepted-manuscript version, not an asserted publisher
    PDF.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
  snapshot_sha256: 93bdae8e020546866574dbfd7aaa2d567e33c82bd8e2be1d84c2162fa92336d2
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/37996661/
  locator: Exact CBORG Valency lookups and PubMed pages for PMIDs 37996661, 31285347
    and 33084697
  summary: All three existing PMID/DOI pairs resolve to the correct tundra publications.
    The finding concerns causal interpretation, not mismatched publication identity.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
  snapshot_sha256: 348c3353867ea329ebd6aa419ea6a8be6f8bcbaf5f8741857940233eb1554056
- evidence_id: E6
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:01000180 with parents ENVO:00000446 and ENVO:01001370; PATHS.tsv and
    exact PREGO source rows
  summary: The record is an exact tundra biome owner. Its 1971 PREGO assertions use
    the TAXON unit and score 4; the 25 emitted ranked taxa are source associations,
    not experimental mechanism evidence. Preserve native SEEDED status, source channels
    and all counts/units.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: reviews/structured
  locator: Ignored-inclusive rg searches for ENVO:01000180, tundra_biome, tundra biome
    and the graph ID across structured reviews and maintained decision/definition
    tables
  summary: The only pre-existing structured-review matches in the searched roots concern
    a meltwater review that quotes tundra as an environmental-triad context. That
    is not a scientific review of this tundra target. This bounded search does not
    claim absence of all references elsewhere.
  accessed_at: '2026-12-10T11:59:13Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Exact biome identity and preserved source units
  outcome: supported
  summary: Preserve ENVO identity, biome parents, native status and PREGO source associations.
    Soil experiments are scoped examples within named tundra sites.
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E3
  - E4
  - E6
- assessment_id: A2
  area: evidence
  topic: Publication correspondence
  outcome: supported
  summary: All three existing references identify the intended primary publications.
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
- assessment_id: A3
  area: graph
  topic: Direction, measurement type and causal mediation
  outcome: concern
  summary: DNA abundance, field ecological changes and laboratory gas responses have
    been joined into a stronger protein-mediated mechanism than the cited designs
    isolate.
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- assessment_id: A4
  area: completeness
  topic: Protein-instance availability
  outcome: concern
  summary: No exact active protein instance is established by this gene-family analysis;
    the current global absence assertion must be narrowed.
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: tundra-metagenomic-abundance-as-expression
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Gene-family DNA abundance is encoded as expression
  description: Replace the expresses assertion with the measured DNA endpoint or retire
    that edge. Romanowicz Methods specify genomic DNA analyses; no transcript or protein
    measurement supports the current predicate.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.edges
  - causal_graphs.nodes
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
- finding_id: F2
  issue_key: tundra-composite-iron-methane-causal-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Separate studies are joined into an unisolated iron-protein-methane mechanism
  description: The current chain treats correlated gene abundance and proposed metabolic
    competition as demonstrated mediation. Preserve the studies as separately scoped
    experiments or associations. Controlled acetate addition and snow warming provide
    narrower supported comparisons; neither establishes the entire original chain.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.description
  - causal_graphs.edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
- finding_id: F3
  issue_key: tundra-uniprot-absence-scope
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Protein-example absence claim exceeds the documented search scope
  description: The paper documents a raw-read deposit, while the maintained note asserts
    that deposited active UniProt examples are absent. No global accession-coverage
    assessment is established here. State the source measurement and exact remaining
    uncertainty; do not infer an active protein instance from family abundance.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.nodes.description
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
actions:
- action_id: R1
  description: Revise only the maintained overlay to retain source-specific experimental
    comparisons, record retired stable claims, append history and regenerate through
    a forced canary.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:01000180
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - DNA abundance remains distinct from expression, biochemical activity and inferred
    mediation.
  - Site, horizon, treatment, time point, replication and gas/gene endpoint are explicit.
  - Exact biome identity, source attestations and justified native status are unchanged.
  - Overlay integrity, history, forced canary, corpus reproduction, full QC and final
    scientific assessment are completed.
limitations:
- Partial self-review; no correction has been applied and this target is not scientifically
  completed.
- Philben evidence is the DOE-hosted accepted manuscript. Its original figure and
  included supplementary dose table were inspected; no exact publisher-pagination
  equivalence is claimed.
- Johnston reports a field intervention with ecological and thaw changes, not temperature
  isolated from every covariate. Its DNA endpoints are not direct microbial flux measurements.
- Romanowicz catalog PDF was locally verified and reused after a generic library-get
  failure; this does not establish current Drive availability. New selected original
  sources and metadata have locally durable, pending-publication receipts.
- No exhaustive current UniProt search was performed for the uncultured gene families.
  Missing examples are not replaced with guessed isolate accessions.
- The current full QC run is unfinished; required retained-base publication remains
  pending explicit approval.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2387
```
