# Hill: bounded chamber-treatment and incubation-response proposal

- Review: 20261214T053307Z-hill-chamber-incubation-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T05:33:07Z
- Finished UTC: 2026-12-14T05:33:07Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A three-node, two-edge private graph represents a controlled hilltop chamber-treatment response measured by subsequent soil incubation. One major graph-gap finding remains open. Inherited association provenance, uninspected figure pixels and supplementary data, actual curation and acceptance remain explicit limits.

## Scope And Provenance

Exact hill owner and a bounded experimental graph; all generated components read for preservation.

Selection: Graphless terrestrial owner in the existing continuation inventory, following the soil priority work.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d44fc426e4dac4df95bf47cde74e8bda3d42c4f3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000083 | data/habitats/terrestrial/hill.yaml | generated | hill |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | ENVO:00000083 | Session 11267 exited zero with no issues. |
| Private native composition | passed | True | ENVO:00000083 | Session 1944 exited zero; only the intended graph changes, with 3,217 other complete concepts equal. The complete projection was read. |
| Private strict validation | passed | True | ENVO:00000083 | Session 62254 exited zero: one file, no files with errors and no error rows. |
| Applied full quality gate | skipped | True | ENVO:00000083 | The candidate is unapplied. The existing committed 68-owner quality run is still active; no candidate-applied full QC result is asserted. |

## Scientific And Domain Assessments

### Exact habitat context and source identity

identity: supported. Targets: ENVO:00000083.

The author-described hilltop provides a bounded context for the existing hill owner. The study does not measure local relief, and its absolute elevation is not a substitute for local relief. No generalization from the regional mountain name or the ontology mountain synonym is used.

### Whole-treatment response and assay scope

graph: supported. Targets: ENVO:00000083.

The candidate separates the habitat context, five-year field chamber treatment and subsequent incubation respiration assay. It represents the treatment main-effect direction qualitatively. It does not assign a causal fungal taxon, gene or mechanism from correlations or structural equation models.

### Inherited taxon and synonym limits

provenance: unknown. Targets: ENVO:00000083.

All inherited taxa, ranks, candidate-pool size, score and source-count units are retained. Their original isolation contexts and the broad exact ontology synonyms were not independently resolved in this graph-focused review; no characteristic-presence or whole-record scientific pass is asserted.

### Private generation and source durability

provenance: supported. Targets: ENVO:00000083.

The complete native projection was read, with no maintained mutation or fabricated history. The original source is locally durable. The current scientific result is a partial proposal; canonical saving, actual curation and application acceptance remain outstanding.

## Findings

### F1: The inspected hilltop treatment response has no maintained graph

major / open / confirmed; issue key: envo-00000083-hill-chamber-response-graph-gap.

The current record has no causal graph. The inspected primary study supports a bounded chamber-treatment to incubation-response example, and the private native candidate validates. The gap remains open until actual curation and acceptance; it is not a claim that all hill mechanisms have been surveyed or that field CO2 efflux was measured.

## Recommended Actions And Acceptance Checks

### ACT1

Apply the bounded hilltop chamber-treatment graph through the native overlay and generator.

- Recheck current target and input hashes and preserve the exact hill identity, source associations and SEEDED status.
- Append the actual graph event and native session history, validate the overlay and inspect a forced native canary.
- Keep the common-condition incubation endpoint and whole-treatment scope; do not add fungal mediation, pure-temperature attribution or a field-flux claim.
- Regenerate products, inspect the full target and changed outputs, and pass applicable native quality and correspondence gates before resolving this finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/hill.yaml; Complete maintained record and exact contributing PREGO, ontology and PATHS rows | supports | The record retains the ENVO hill definition, exact grounding, terrestrial category and ENVO:00000477 parent. PREGO supplies eleven TAXON assertions, score 3 and eleven ranked taxon associations. These are source associations, not measurements of abundance or evidence of a causal participant. No maintained graph or matching overlay was found in the hidden/ignored-inclusive maintained-input search. |
| E2 | https://doi.org/10.1002/mlf2.12098; Qiu et al. (2023), Methods: study site, randomized field design, soil sampling, incubation and statistics; Results: CO2 response; Discussion and figure captions | supports | The study explicitly locates the plots on a largely flat hilltop. Four blocks received randomized field treatments beginning in 2015. August 2020 composite surface-soil samples were incubated under common conditions; the chamber-treated soils had lower mean CO2 efflux across precipitation levels. The supported exposure is the complete open-top-chamber treatment. The text does not isolate chamber effects, fungal mediation or field efflux in 2020. The whole main narrative and captions were read from the validated original XML. |
| E3 | src/habitatmech/seed.py; Private native composition and complete projected hill record | supports | The private three-node, two-edge candidate changes only causal_graphs for this owner; all 3,217 other complete concepts remain equal. Every other hill field, including SEEDED mapping status and all source associations, is preserved. This is private structural validation, not a written canary, actual event or accepted application. |
| E4 | reviews/structured/; Exact-owner discovery across all 2,739 canonical review YAML paths, including hidden and ignored | supports | The only textual occurrence found belongs to the separate mesocosm-soil review 20261011T182923Z-soil__cbcc9126, whose sole target is GOLD.3e86b794ef. No exact hill-target predecessor was found in the stated canonical archive. This does not establish absence outside that archive. |
| E5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10989086/fullTextXML; Validated article identifiers, explicit CC BY 4.0 permissions and access limits | context_only | The original identifies DOI 10.1002/mlf2.12098, PMID 38818267 and PMC10989086. Its local library import is durable and byte-verified; Drive publication is pending. Direct PDF and image attempts returned HTTP 403 and were not bypassed. Figure captions and written Results support the bounded qualitative contrast; figure pixels and supplementary contents were not inspected. |

## Limits And Additional Notes

- The site is explicitly called a hilltop, but no quantified local-relief measurement establishes the ontology threshold. Absolute elevation is a different quantity.
- A whole open-top-chamber treatment is represented. No dummy-chamber contrast isolates temperature from other enclosure effects.
- CO2 was measured in standardized 28-day soil incubations; field efflux, temperature and soil moisture were not monitored in 2020.
- The bulk-soil assay does not partition abiotic CO2 or organism-specific contributions. Correlations and SEM do not establish fungal causation.
- Figure captions and written Results were inspected, but image/PDF retrieval returned HTTP 403. No figure pixels, raw-data reanalysis, error-bar reconstruction or supplementary-method verification is claimed.
- All eleven PREGO taxon associations and upstream synonyms are preserved without new certification of characteristic presence or exact synonym scope.
- The source XML is locally durable and registered; Drive publication is pending.
- This is a same-agent private proposal. No actual graph event, session history, maintained application, saved canonical review or whole-corpus completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T053307Z-hill-chamber-incubation-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Hill: bounded chamber-treatment and incubation-response proposal'
started_at: '2026-12-14T05:33:07Z'
finished_at: '2026-12-14T05:33:07Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-source, full-record and private-projection
    inspection. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A three-node, two-edge private graph represents a controlled hilltop chamber-treatment
  response measured by subsequent soil incubation. One major graph-gap finding remains
  open. Inherited association provenance, uninspected figure pixels and supplementary
  data, actual curation and acceptance remain explicit limits.
source:
  git_revision: d44fc426e4dac4df95bf47cde74e8bda3d42c4f3
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 28cb0468d85996eae70d721a7c46878b3e7e474fd04a88364a1e688343837d1c
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 7edc0b23cba2eab14ade3eb6857eab392d0635fda8b1be529783038cdc8334bd
    role: context
  - path: curation/term_requests.tsv
    sha256: 43d1ff6c271225fef4559747ddc5091af8bebcdfe7800b361761aed4fb9a465f
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/hill.yaml
    sha256: 5cda2fe554a0203f91dc6cbcffb8941978d55cc8499f21d8b1f9c0b2c5e9d51a
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000083
  path: data/habitats/terrestrial/hill.yaml
  label: hill
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/hill.yaml
    role: Maintained causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen habitat attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Ontology identity and synonyms
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level mapping decisions
scope:
  description: Exact hill owner and a bounded experimental graph; all generated components
    read for preservation.
  selection: Graphless terrestrial owner in the existing continuation inventory, following
    the soil priority work.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000083
  exclusions:
  - target: Whole-corpus mechanisms, independent original taxon contexts, figure pixels
      and supplementary contents
    reason: The selected main text supports one treatment-response example; these
      additional scopes were not verified.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/hill.yaml
  locator: Complete maintained record and exact contributing PREGO, ontology and PATHS
    rows
  summary: The record retains the ENVO hill definition, exact grounding, terrestrial
    category and ENVO:00000477 parent. PREGO supplies eleven TAXON assertions, score
    3 and eleven ranked taxon associations. These are source associations, not measurements
    of abundance or evidence of a causal participant. No maintained graph or matching
    overlay was found in the hidden/ignored-inclusive maintained-input search.
  accessed_at: '2026-12-14T05:33:07Z'
  support: supports
  snapshot_sha256: 5cda2fe554a0203f91dc6cbcffb8941978d55cc8499f21d8b1f9c0b2c5e9d51a
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/mlf2.12098
  locator: 'Qiu et al. (2023), Methods: study site, randomized field design, soil
    sampling, incubation and statistics; Results: CO2 response; Discussion and figure
    captions'
  summary: The study explicitly locates the plots on a largely flat hilltop. Four
    blocks received randomized field treatments beginning in 2015. August 2020 composite
    surface-soil samples were incubated under common conditions; the chamber-treated
    soils had lower mean CO2 efflux across precipitation levels. The supported exposure
    is the complete open-top-chamber treatment. The text does not isolate chamber
    effects, fungal mediation or field efflux in 2020. The whole main narrative and
    captions were read from the validated original XML.
  accessed_at: '2026-12-14T05:33:07Z'
  support: supports
  snapshot_sha256: d04da0bdc15942379d55dec785a844471a52f77a16e5a58fd57c77eb21f176fd
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private native composition and complete projected hill record
  summary: The private three-node, two-edge candidate changes only causal_graphs for
    this owner; all 3,217 other complete concepts remain equal. Every other hill field,
    including SEEDED mapping status and all source associations, is preserved. This
    is private structural validation, not a written canary, actual event or accepted
    application.
  accessed_at: '2026-12-14T05:33:07Z'
  support: supports
  snapshot_sha256: 906c6df673fd712467b667fa8e1690b9b89542fce7b90ea5ef796aa4db9e1fbf
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/
  locator: Exact-owner discovery across all 2,739 canonical review YAML paths, including
    hidden and ignored
  summary: The only textual occurrence found belongs to the separate mesocosm-soil
    review 20261011T182923Z-soil__cbcc9126, whose sole target is GOLD.3e86b794ef.
    No exact hill-target predecessor was found in the stated canonical archive. This
    does not establish absence outside that archive.
  accessed_at: '2026-12-14T05:33:07Z'
  support: supports
  snapshot_sha256: ad3f584056f58eb7bd4c5727d4ca9b017688fdc93f6d8d9dd7ce02fc5fdfef0f
- evidence_id: E5
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10989086/fullTextXML
  locator: Validated article identifiers, explicit CC BY 4.0 permissions and access
    limits
  summary: The original identifies DOI 10.1002/mlf2.12098, PMID 38818267 and PMC10989086.
    Its local library import is durable and byte-verified; Drive publication is pending.
    Direct PDF and image attempts returned HTTP 403 and were not bypassed. Figure
    captions and written Results support the bounded qualitative contrast; figure
    pixels and supplementary contents were not inspected.
  accessed_at: '2026-12-14T05:33:07Z'
  support: context_only
  snapshot_sha256: bd9d82ec4b2c0b304873d7ab113120bec6a80ac130cb72c3495ba3f10ccafb8f
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/hill-qiu2023-private/hill.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000083
  summary: Session 11267 exited zero with no issues.
- check_id: C2
  name: Private native composition
  command: uv run python .temp/soil-causal-20261210/prove_hill_qiu2023.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000083
  summary: Session 1944 exited zero; only the intended graph changes, with 3,217 other
    complete concepts equal. The complete projection was read.
- check_id: C3
  name: Private strict validation
  command: just validate-strict .temp/soil-causal-20261210/hill-qiu2023-projection-d44/hill.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000083
  summary: 'Session 62254 exited zero: one file, no files with errors and no error
    rows.'
- check_id: C4
  name: Applied full quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000083
  summary: The candidate is unapplied. The existing committed 68-owner quality run
    is still active; no candidate-applied full QC result is asserted.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact habitat context and source identity
  outcome: supported
  target_ids:
  - ENVO:00000083
  evidence_ids:
  - E1
  - E2
  summary: The author-described hilltop provides a bounded context for the existing
    hill owner. The study does not measure local relief, and its absolute elevation
    is not a substitute for local relief. No generalization from the regional mountain
    name or the ontology mountain synonym is used.
- assessment_id: A2
  area: graph
  topic: Whole-treatment response and assay scope
  outcome: supported
  target_ids:
  - ENVO:00000083
  evidence_ids:
  - E2
  - E3
  - E5
  summary: The candidate separates the habitat context, five-year field chamber treatment
    and subsequent incubation respiration assay. It represents the treatment main-effect
    direction qualitatively. It does not assign a causal fungal taxon, gene or mechanism
    from correlations or structural equation models.
- assessment_id: A3
  area: provenance
  topic: Inherited taxon and synonym limits
  outcome: unknown
  target_ids:
  - ENVO:00000083
  evidence_ids:
  - E1
  summary: All inherited taxa, ranks, candidate-pool size, score and source-count
    units are retained. Their original isolation contexts and the broad exact ontology
    synonyms were not independently resolved in this graph-focused review; no characteristic-presence
    or whole-record scientific pass is asserted.
- assessment_id: A4
  area: provenance
  topic: Private generation and source durability
  outcome: supported
  target_ids:
  - ENVO:00000083
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The complete native projection was read, with no maintained mutation or
    fabricated history. The original source is locally durable. The current scientific
    result is a partial proposal; canonical saving, actual curation and application
    acceptance remain outstanding.
findings:
- finding_id: F1
  issue_key: envo-00000083-hill-chamber-response-graph-gap
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The inspected hilltop treatment response has no maintained graph
  description: The current record has no causal graph. The inspected primary study
    supports a bounded chamber-treatment to incubation-response example, and the private
    native candidate validates. The gap remains open until actual curation and acceptance;
    it is not a claim that all hill mechanisms have been surveyed or that field CO2
    efflux was measured.
  target_ids:
  - ENVO:00000083
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/hill.yaml
    role: Maintained causal overlay
actions:
- action_id: ACT1
  description: Apply the bounded hilltop chamber-treatment graph through the native
    overlay and generator.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000083
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/hill.yaml
    role: Maintained causal overlay
  acceptance_checks:
  - Recheck current target and input hashes and preserve the exact hill identity,
    source associations and SEEDED status.
  - Append the actual graph event and native session history, validate the overlay
    and inspect a forced native canary.
  - Keep the common-condition incubation endpoint and whole-treatment scope; do not
    add fungal mediation, pure-temperature attribution or a field-flux claim.
  - Regenerate products, inspect the full target and changed outputs, and pass applicable
    native quality and correspondence gates before resolving this finding.
limitations:
- The site is explicitly called a hilltop, but no quantified local-relief measurement
  establishes the ontology threshold. Absolute elevation is a different quantity.
- A whole open-top-chamber treatment is represented. No dummy-chamber contrast isolates
  temperature from other enclosure effects.
- CO2 was measured in standardized 28-day soil incubations; field efflux, temperature
  and soil moisture were not monitored in 2020.
- The bulk-soil assay does not partition abiotic CO2 or organism-specific contributions.
  Correlations and SEM do not establish fungal causation.
- Figure captions and written Results were inspected, but image/PDF retrieval returned
  HTTP 403. No figure pixels, raw-data reanalysis, error-bar reconstruction or supplementary-method
  verification is claimed.
- All eleven PREGO taxon associations and upstream synonyms are preserved without
  new certification of characteristic presence or exact synonym scope.
- The source XML is locally durable and registered; Drive publication is pending.
- This is a same-agent private proposal. No actual graph event, session history, maintained
  application, saved canonical review or whole-corpus completion is asserted.
links:
- https://doi.org/10.1002/mlf2.12098
- https://pubmed.ncbi.nlm.nih.gov/38818267/
```
