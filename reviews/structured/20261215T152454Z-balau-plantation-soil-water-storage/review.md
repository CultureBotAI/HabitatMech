# Soil water storage under two oil palm mulches at Balau Estate

- Review: 20261215T152454Z-balau-plantation-soil-water-storage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:18:45.021879Z
- Finished UTC: 2026-12-15T15:24:54.514633Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Balau Estate in 2008–2009, soil under empty fruit bunch mulch stored more water on average than soil under the plantation’s conventional stacked fronds. The selected endpoint is the observed daily water storage in the top 0.75 m.

## Scope And Provenance

One Malaysian oil palm estate, two whole-plot treatments and one profile water-storage endpoint.

Selection: The named estate is a managed planting of oil palms. PREGO supplies separate habitat taxon evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000117 | data/habitats/other/plantation.yaml | generated | plantation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | ENVO:00000117 | The original plantation record passed strict validation. |
| candidate-schema | passed | True | ENVO:00000117 | The native two-edge field overlay passed schema validation. |
| projected-strict | passed | True | ENVO:00000117 | The projection changed only the plantation record among 3,218 native concepts. All locked paths matched and the target passed strict validation. |

## Scientific And Domain Assessments

### An intentionally managed plantation

identity: supported. Targets: ENVO:00000117.

The sampled plots lie within the eight-year-old oil palm crop at Balau Estate. The source is a field example of the ENVO land-use class.

### Repeated field measurements under randomized residue treatments

evidence: supported. Targets: ENVO:00000117.

Water storage in 0–0.75 m was higher under empty fruit bunches than under the conventional pruned fronds across the two water-observation years.

## Findings

### F1: Plantation lacks the measured mulch comparison for soil water storage at Balau Estate

minor / open / confirmed; issue key: plantation-balau-oil-palm-soil-water-storage.

Direct field probe measurements under assigned residue-management practices support a quantitative comparison within the plantation.

## Recommended Actions And Acceptance Checks

### A1

Add the controlled empty fruit bunch versus conventional pruned-frond comparison for two-year mean daily soil water storage.

- Check the whole-plot comparison, control material, sampling years, depth interval, units and two Table 5 rows.
- Run a forced canary against the complete projected record and its new event. Retain both parents, existing taxa, counts and mapping status.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/plantation.yaml; Complete plantation record and existing seed history | supports | This is the exact ENVO planting land use. The record has a single PREGO taxon assertion and currently has no graph. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00000117 plantation | supports | The source definition describes intentionally planted crops on a large scale, typically trees or shrubs. A managed oil palm estate is a specific example. |
| E3 | data/raw/prego_habitat_taxa.tsv; ENVO:00000117, taxon rank one | supports | The PREGO source associates the habitat with a single taxon. It provides no link to Balau Estate or to the plantation trial. |
| E4 | https://doi.org/10.1016/j.still.2014.08.005; Moradi et al. (2015), volume 145, pp. 62–71, sections 2.1–2.2 and 2.4 | supports | Four conservation practices were randomized at whole-plot level in three blocks of eight-year-old oil palms at Balau Estate in Malaysia. Empty fruit bunches were applied annually, whereas conventional pruning provided fronds stacked between rows. Daily probe readings covered five 0.15 m layers. |
| E5 | https://doi.org/10.1016/j.still.2014.08.005; Section 3.4, Table 5 p. 69, Both years and All (0.0–0.75 m), Figure 6 | supports | The two-year mean daily profile storage in 2008 and 2009 was 296.12 ± 1.02 mm with empty fruit bunches and 246.82 ± 1.40 mm with conventional pruned fronds (standard errors). The authors report that the empty-bunch treatment produced significantly greater storage. |

## Limits And Additional Notes

- An individual plantation was studied. The three blocks supplied independent treatment replication. Measurement days and individual depths are repeated observations within each plot.
- The soil-water endpoint covers 2008 and 2009. The third year of the study concerned decomposing residue nutrients. The published profile estimates are mean daily storage rather than cumulative rainfall or measured infiltration.
- The trial does not establish an oil-palm or study-site assignment for the PREGO taxon, a role for that organism, or a microbial mechanism. The two primary-source citations here denote the same experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T152454Z-balau-plantation-soil-water-storage
kind: record
repository: CultureBotAI/HabitatMech
title: Soil water storage under two oil palm mulches at Balau Estate
started_at: '2026-12-15T15:18:45.021879Z'
finished_at: '2026-12-15T15:24:54.514633Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study methods, Table 5, Figure 6 caption and
    results in the coauthor-hosted article. A separate reader independently confirmed
    the two means, uncertainties, experimental unit, depth, instrument timing and
    comparator.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/plantation.yaml
    sha256: 767cfd2757d408c3ff5a35773c2b08628e587080d9029d2937b08f7af725bcd3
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
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000117
  path: data/habitats/other/plantation.yaml
  label: plantation
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plantation.yaml
    role: Authoritative plantation graph overlay
summary: At Balau Estate in 2008–2009, soil under empty fruit bunch mulch stored more
  water on average than soil under the plantation’s conventional stacked fronds. The
  selected endpoint is the observed daily water storage in the top 0.75 m.
scope:
  description: One Malaysian oil palm estate, two whole-plot treatments and one profile
    water-storage endpoint.
  selection: The named estate is a managed planting of oil palms. PREGO supplies separate
    habitat taxon evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000117
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/other/plantation.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000117
  exit_code: 0
  summary: The original plantation record passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/balau-plantation/candidate.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000117
  exit_code: 0
  summary: The native two-edge field overlay passed schema validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/balau-plantation/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000117
  exit_code: 0
  summary: The projection changed only the plantation record among 3,218 native concepts.
    All locked paths matched and the target passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/plantation.yaml
  locator: Complete plantation record and existing seed history
  summary: This is the exact ENVO planting land use. The record has a single PREGO
    taxon assertion and currently has no graph.
  support: supports
  accessed_at: '2026-12-15T15:24:54.495256Z'
  snapshot_sha256: 767cfd2757d408c3ff5a35773c2b08628e587080d9029d2937b08f7af725bcd3
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000117 plantation
  summary: The source definition describes intentionally planted crops on a large
    scale, typically trees or shrubs. A managed oil palm estate is a specific example.
  support: supports
  accessed_at: '2026-12-15T15:24:54.495606Z'
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: database
  reference: data/raw/prego_habitat_taxa.tsv
  locator: ENVO:00000117, taxon rank one
  summary: The PREGO source associates the habitat with a single taxon. It provides
    no link to Balau Estate or to the plantation trial.
  support: supports
  accessed_at: '2026-12-15T15:24:54.508803Z'
  snapshot_sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2014.08.005
  locator: Moradi et al. (2015), volume 145, pp. 62–71, sections 2.1–2.2 and 2.4
  summary: Four conservation practices were randomized at whole-plot level in three
    blocks of eight-year-old oil palms at Balau Estate in Malaysia. Empty fruit bunches
    were applied annually, whereas conventional pruning provided fronds stacked between
    rows. Daily probe readings covered five 0.15 m layers.
  support: supports
  accessed_at: '2026-12-15T15:24:54.513476Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2014.08.005
  locator: Section 3.4, Table 5 p. 69, Both years and All (0.0–0.75 m), Figure 6
  summary: The two-year mean daily profile storage in 2008 and 2009 was 296.12 ± 1.02
    mm with empty fruit bunches and 246.82 ± 1.40 mm with conventional pruned fronds
    (standard errors). The authors report that the empty-bunch treatment produced
    significantly greater storage.
  support: supports
  accessed_at: '2026-12-15T15:24:54.513495Z'
assessments:
- assessment_id: A1
  area: identity
  topic: An intentionally managed plantation
  outcome: supported
  target_ids:
  - ENVO:00000117
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The sampled plots lie within the eight-year-old oil palm crop at Balau
    Estate. The source is a field example of the ENVO land-use class.
- assessment_id: A2
  area: evidence
  topic: Repeated field measurements under randomized residue treatments
  outcome: supported
  target_ids:
  - ENVO:00000117
  evidence_ids:
  - E4
  - E5
  summary: Water storage in 0–0.75 m was higher under empty fruit bunches than under
    the conventional pruned fronds across the two water-observation years.
findings:
- finding_id: F1
  issue_key: plantation-balau-oil-palm-soil-water-storage
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: Plantation lacks the measured mulch comparison for soil water storage at
    Balau Estate
  description: Direct field probe measurements under assigned residue-management practices
    support a quantitative comparison within the plantation.
  target_ids:
  - ENVO:00000117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plantation.yaml
    role: Authoritative plantation graph overlay
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
actions:
- action_id: A1
  description: Add the controlled empty fruit bunch versus conventional pruned-frond
    comparison for two-year mean daily soil water storage.
  target_ids:
  - ENVO:00000117
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plantation.yaml
    role: Authoritative plantation graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the whole-plot comparison, control material, sampling years, depth interval,
    units and two Table 5 rows.
  - Run a forced canary against the complete projected record and its new event. Retain
    both parents, existing taxa, counts and mapping status.
limitations:
- An individual plantation was studied. The three blocks supplied independent treatment
  replication. Measurement days and individual depths are repeated observations within
  each plot.
- The soil-water endpoint covers 2008 and 2009. The third year of the study concerned
  decomposing residue nutrients. The published profile estimates are mean daily storage
  rather than cumulative rainfall or measured infiltration.
- The trial does not establish an oil-palm or study-site assignment for the PREGO
  taxon, a role for that organism, or a microbial mechanism. The two primary-source
  citations here denote the same experiment.
```
