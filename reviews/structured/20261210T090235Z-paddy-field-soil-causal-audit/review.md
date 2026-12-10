# Paddy field soil: causal evidence and scope defects

- Review: 20261210T090235Z-paddy-field-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T09:02:35Z
- Finished UTC: 2026-12-10T09:02:35Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing paddy-soil graph contains unsupported causal and source-scope claims. Direct greenhouse genotype effects provide a narrower supported replacement. Curation and full QC remain pending.

## Scope And Provenance

The entire generated record and overlay were read. Scientific assessment covers all three current graph edges, their experimental scope, and exact habitat attachment; source taxa are context only.

Selection: Exact ENVO:00005740 and maintained overlay selected during the soil-priority goal after finding a network-to-causality inference.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 951fdb42be2c25d5cb59b2443cce9ae15a2bbeea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current overlay validation | passed | True | ENVO:00005740 | The existing overlay passes schema validation, which does not validate causal inference. |
| Current target closed-schema validation | passed | True | ENVO:00005740 | The generated target passes structural validation. |
| Full offline QC result | unavailable | True | ENVO:00005740 | The already-started just qc process is still running; no terminal result or success is asserted in this partial observation. |

## Scientific And Domain Assessments

### Exact habitat attachment

identity: supported. Targets: ENVO:00005740.

The target denotes paddy-field soil and is appropriate for experiments using soil collected from a rice field. Preserve all source attestations and their distinct count units.

### Causal inference and experimental scope

graph: concern. Targets: ENVO:00005740.

Network associations and transcript/model inferences are presented as causal microbial coupling. The node descriptions also collapse two studies with different designs and marker measurements.

### Supported replacement and remaining uncertainty

evidence: supported. Targets: ENVO:00005740.

Greenhouse genotype comparisons support effects on cumulative net methane emission. Do not claim proven hydrogen depletion, a specific exudate mediator, a universal oxidation percentage or field performance. The ambiguous microcosm figure is excluded.

## Findings

### F1: Causal mechanism exceeds the evidence attached to it

major / open / confirmed; issue key: paddy-field-soil-causal-scope.

The combined substrate/oxygen node and methanogen-to-methanotroph edge assert a directed mechanism beyond the quoted community associations. A review-wide 36-90% methane-oxidation estimate is transferred to the claimed consortium. Descriptions conflate 32-field mcrA/pmoA amplicon sampling with a greenhouse mcrA/pmoB metatranscriptomic experiment. These are material scientific-scope errors, even though the YAML validates.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained overlay to retain only supported intervention/outcome comparisons. Retire unsupported edge IDs explicitly instead of silently assigning them different meanings; preserve the graph ID and append new curation history.

- Every retained edge has inspected evidence with matching organism, compartment, intervention and outcome.
- Do not promote co-occurrence, transcript ratios or modeled hydrogen fluxes to experimentally proven intermediate steps.
- Validate the overlay, preview and inspect a forced canary, regenerate through write_validated_habitat, append session history, then verify corpus, site, labels as applicable and full QC.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/paddy_field_soil.yaml; graph paddy_field_soil_rhizosphere_methanogenesis_and_methane_oxidation; all nodes and edges | supports | The current overlay merges root carbon, litter and oxygen into one chemical node and uses co-occurrence-network observations for a directed methanogen-to-oxidation edge with a 36-90% oxidation claim. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/38801181/; Abstract, sampling and community-network results | partial | Inspected the primary bibliographic abstract: 32-field mcrA/pmoA amplicon sampling and positive network links. This supports community association; the quoted evidence does not demonstrate the directed causal interaction asserted in the graph. The full 2024 paper was not acquired, so this observation concerns the current edge support rather than a claim that the entire article lacks experiments. |
| E3 | https://www.nature.com/articles/s41467-026-68640-9; Results; Discussion; Methods, greenhouse design and methane measurements | supports | Inspected full text. This is a Davis-soil greenhouse experiment, not metatranscriptomics across the 32-field survey. It measures pmoB transcripts and direct net methane emissions. Hydrogen availability and particular exudate mediators remain inferred or modeled, and field generalization is explicitly unresolved. |
| E4 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-68640-9/MediaObjects/41467_2026_68640_MOESM1_ESM.pdf; Supplementary Figures 3 and 11, PDF pages 4 and 12 | supports | Rendered and visually inspected both pages. Fig. 3b has significant cumulative-emission differences among greenhouse genotype groups. Fig. 11 has nonzero bulk traces and declining curves despite cumulative labeling; it is insufficient here to encode the prose claim of a zero-methane water control or a strong exudate-specific causal comparison. |
| E5 | data/raw/ontology_terms.tsv; ENVO:00005740, ENVO:00001998, ENVO:00002259 and ENVO:00005755; exact GOLD and PREGO rows | supports | Exact habitat identity and soil parents match the source context. GOLD counts organisms; PREGO counts associated taxa. Neither source occurrence nor a PREGO association demonstrates the microbial mechanism. |

## Limits And Additional Notes

- This is a partial audit with unresolved curation and a running required QC check, not a completed enrichment.
- The 2024 community-network source was inspected at abstract level only; no assertion that its full text contains no experiments is made.
- The 2026 source and supplement are registered locally; literature CLI publication returned exit 2 and Drive publication remains pending.
- No exhaustive reassessment of PREGO taxon associations, source occurrence chains or every neighboring soil record was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T090235Z-paddy-field-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Paddy field soil: causal evidence and scope defects'
started_at: '2026-12-10T09:02:35Z'
finished_at: '2026-12-10T09:02:35Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent auditing the existing overlay is preparing its
    replacement; no independent reviewer approval is claimed.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The existing paddy-soil graph contains unsupported causal and source-scope
  claims. Direct greenhouse genotype effects provide a narrower supported replacement.
  Curation and full QC remain pending.
source:
  git_revision: 951fdb42be2c25d5cb59b2443cce9ae15a2bbeea
  state: working_tree
  inputs:
  - path: curation/causal_graphs/paddy_field_soil.yaml
    sha256: e56e8a1a804ed753d18ebf09d5a361c5026fba5ba63cd0fb9a36e50d39f5cc8b
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: cd668303bb886a4e66e64ce7b6df345b73ea90a6374ad43437d80a7c6de893d6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005740
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  label: paddy field soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: causal mechanism overlay
scope:
  description: The entire generated record and overlay were read. Scientific assessment
    covers all three current graph edges, their experimental scope, and exact habitat
    attachment; source taxa are context only.
  selection: Exact ENVO:00005740 and maintained overlay selected during the soil-priority
    goal after finding a network-to-causality inference.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
  exclusions:
  - target: Other 3208 records and original PREGO taxon-observation chains
    reason: Not scientifically evaluated by this focused causal-graph assessment.
checks:
- check_id: C1
  name: Current overlay validation
  status: passed
  required: true
  summary: The existing overlay passes schema validation, which does not validate
    causal inference.
  target_ids:
  - ENVO:00005740
  command: just validate-causal curation/causal_graphs/paddy_field_soil.yaml
  exit_code: 0
- check_id: C2
  name: Current target closed-schema validation
  status: passed
  required: true
  summary: The generated target passes structural validation.
  target_ids:
  - ENVO:00005740
  command: just validate-strict data/habitats/terrestrial/paddy_field_soil.yaml
  exit_code: 0
- check_id: C3
  name: Full offline QC result
  status: unavailable
  required: true
  summary: The already-started just qc process is still running; no terminal result
    or success is asserted in this partial observation.
  target_ids:
  - ENVO:00005740
  command: just qc
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/paddy_field_soil.yaml
  locator: graph paddy_field_soil_rhizosphere_methanogenesis_and_methane_oxidation;
    all nodes and edges
  accessed_at: '2026-12-10T09:02:35Z'
  support: supports
  summary: The current overlay merges root carbon, litter and oxygen into one chemical
    node and uses co-occurrence-network observations for a directed methanogen-to-oxidation
    edge with a 36-90% oxidation claim.
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/38801181/
  locator: Abstract, sampling and community-network results
  accessed_at: '2026-12-10T09:02:35Z'
  support: partial
  summary: 'Inspected the primary bibliographic abstract: 32-field mcrA/pmoA amplicon
    sampling and positive network links. This supports community association; the
    quoted evidence does not demonstrate the directed causal interaction asserted
    in the graph. The full 2024 paper was not acquired, so this observation concerns
    the current edge support rather than a claim that the entire article lacks experiments.'
- evidence_id: E3
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-026-68640-9
  locator: Results; Discussion; Methods, greenhouse design and methane measurements
  accessed_at: '2026-12-10T09:02:35Z'
  support: supports
  snapshot_sha256: ca1222186cb9dbc6ab76a035190fc1e01ca82fee0c7d730d21f4f2f381d040d0
  summary: Inspected full text. This is a Davis-soil greenhouse experiment, not metatranscriptomics
    across the 32-field survey. It measures pmoB transcripts and direct net methane
    emissions. Hydrogen availability and particular exudate mediators remain inferred
    or modeled, and field generalization is explicitly unresolved.
- evidence_id: E4
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-68640-9/MediaObjects/41467_2026_68640_MOESM1_ESM.pdf
  locator: Supplementary Figures 3 and 11, PDF pages 4 and 12
  accessed_at: '2026-12-10T09:02:35Z'
  support: supports
  snapshot_sha256: 00036a088788b182315e9810e0598850d34f633cf0887e057eadc97fc06bdd33
  summary: Rendered and visually inspected both pages. Fig. 3b has significant cumulative-emission
    differences among greenhouse genotype groups. Fig. 11 has nonzero bulk traces
    and declining curves despite cumulative labeling; it is insufficient here to encode
    the prose claim of a zero-methane water control or a strong exudate-specific causal
    comparison.
- evidence_id: E5
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00005740, ENVO:00001998, ENVO:00002259 and ENVO:00005755; exact GOLD
    and PREGO rows
  accessed_at: '2026-12-10T09:02:35Z'
  support: supports
  summary: Exact habitat identity and soil parents match the source context. GOLD
    counts organisms; PREGO counts associated taxa. Neither source occurrence nor
    a PREGO association demonstrates the microbial mechanism.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact habitat attachment
  outcome: supported
  summary: The target denotes paddy-field soil and is appropriate for experiments
    using soil collected from a rice field. Preserve all source attestations and their
    distinct count units.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E5
- assessment_id: A2
  area: graph
  topic: Causal inference and experimental scope
  outcome: concern
  summary: Network associations and transcript/model inferences are presented as causal
    microbial coupling. The node descriptions also collapse two studies with different
    designs and marker measurements.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A3
  area: evidence
  topic: Supported replacement and remaining uncertainty
  outcome: supported
  summary: Greenhouse genotype comparisons support effects on cumulative net methane
    emission. Do not claim proven hydrogen depletion, a specific exudate mediator,
    a universal oxidation percentage or field performance. The ambiguous microcosm
    figure is excluded.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: paddy-field-soil-causal-scope
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Causal mechanism exceeds the evidence attached to it
  description: The combined substrate/oxygen node and methanogen-to-methanotroph edge
    assert a directed mechanism beyond the quoted community associations. A review-wide
    36-90% methane-oxidation estimate is transferred to the claimed consortium. Descriptions
    conflate 32-field mcrA/pmoA amplicon sampling with a greenhouse mcrA/pmoB metatranscriptomic
    experiment. These are material scientific-scope errors, even though the YAML validates.
  target_ids:
  - ENVO:00005740
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].nodes
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2377
actions:
- action_id: R1
  description: Revise the maintained overlay to retain only supported intervention/outcome
    comparisons. Retire unsupported edge IDs explicitly instead of silently assigning
    them different meanings; preserve the graph ID and append new curation history.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: causal mechanism overlay
  generator: src/habitatmech/seed.py via the validated seeder
  acceptance_checks:
  - Every retained edge has inspected evidence with matching organism, compartment,
    intervention and outcome.
  - Do not promote co-occurrence, transcript ratios or modeled hydrogen fluxes to
    experimentally proven intermediate steps.
  - Validate the overlay, preview and inspect a forced canary, regenerate through
    write_validated_habitat, append session history, then verify corpus, site, labels
    as applicable and full QC.
limitations:
- This is a partial audit with unresolved curation and a running required QC check,
  not a completed enrichment.
- The 2024 community-network source was inspected at abstract level only; no assertion
  that its full text contains no experiments is made.
- The 2026 source and supplement are registered locally; literature CLI publication
  returned exit 2 and Drive publication remains pending.
- No exhaustive reassessment of PREGO taxon associations, source occurrence chains
  or every neighboring soil record was performed.
```
