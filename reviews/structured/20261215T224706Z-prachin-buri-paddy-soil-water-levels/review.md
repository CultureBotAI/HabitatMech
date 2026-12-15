# Water levels under two reflooding regimes in Prachin Buri paddy soil

- Review: 20261215T224706Z-prachin-buri-paddy-soil-water-levels
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:45:14.467320Z
- Finished UTC: 2026-12-15T22:47:06.755550Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Prachin Buri, daily water-level records showed 20, 28 and 28 days below the paddy soil surface in three dry seasons under standard alternate wetting and drying. Under the site-specific regime the counts were 8, 16 and 18 days.

## Scope And Provenance

The existing paddy soil graph covers a greenhouse experiment. This independent replicated field irrigation experiment measured water level relative to the soil surface.

Selection: One exact paddy field soil material owner with its existing greenhouse study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | ENVO:00005740 | Original greenhouse graph and record passed. |
| Strict baseline | passed | True | ENVO:00005740 | The native record passed. |
| Two-graph overlay | passed | True | ENVO:00005740 | The graph validator accepted both graphs. |
| Strict owner-only projection | passed | True | ENVO:00005740 | Only the paddy field soil record changed and it passed strict validation. |

## Scientific And Domain Assessments

### Prachin Buri paddy soil

identity: supported. Targets: ENVO:00005740.

The trial site was a planted, irrigated experimental field on acid sulfate soil. Zero water-level elevation was the field soil surface.

### Daily water level under two reflooding regimes

graph: supported. Targets: ENVO:00005740.

At Prachin Buri, daily water-level records showed 20, 28 and 28 days below the paddy soil surface in three dry seasons under standard alternate wetting and drying. Under the site-specific regime the counts were 8, 16 and 18 days.

### Plot replication and physical endpoint

evidence: supported. Targets: ENVO:00005740.

The trial assigned irrigation regimes in replicated plots. Days below the soil surface were summarized by dry season and regime. No endpoint-specific p-value or per-plot uncertainty was reported.

## Findings

### F1: Water levels under two reflooding regimes in Prachin Buri paddy soil

minor / open / confirmed; issue key: prachin-buri-paddy-soil-dry-season-water-levels.

The existing paddy soil graph covers a greenhouse experiment. This independent replicated field irrigation experiment measured water level relative to the soil surface.

## Recommended Actions And Acceptance Checks

### A1

Append the dry-season water-level comparison to the paddy field soil overlay.

- Check the two reflooding targets and six drained-day counts against the original study.
- Verify original greenhouse graph and history bytes and the force-written paddy soil canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paddy_field_soil.yaml; Complete paddy field soil record and the Davis greenhouse genotype comparison | supports | The owner has exact soil identity, 133 GOLD organism assertions and 30 PREGO taxon assertions. The existing graph covers net methane emissions in a California greenhouse study. |
| E2 | https://doi.org/10.1080/00380768.2017.1399044; Methods 2.1–2.3 and crop dates in Table 2 | supports | Randomized complete blocks, three replicate 5 × 7 m plots per water regime. Daily water levels were measured automatically relative to the soil surface. The standard alternate wetting and drying treatment reflooded to 5 cm above the surface at a water level 15 cm below it. The Methods describe the site-specific treatment as similar with a 10 cm reflooded surface depth. A continuously flooded third arm is described separately. |
| E3 | https://doi.org/10.1080/00380768.2017.1399044; Results 3.1, exact drained-day counts for three dry-season crops; Figure 1g–i water-level traces | supports | At Prachin Buri, daily water-level records showed 20, 28 and 28 days below the paddy soil surface in three dry seasons under standard alternate wetting and drying. Under the site-specific regime the counts were 8, 16 and 18 days. |
| E4 | reviews/structured/20261212T110945Z-paddy-current-applied-graph-followup/review.yaml; Previous occurrence and resolved F1 greenhouse causal-scope finding | supports | The current greenhouse graph was accepted for its directly supported net-emission comparison. A distinct field water-level experiment does not reopen that review. |

## Limits And Additional Notes

- One field location and three dry-season crops. The reported treatment counts describe the daily water-level series and are not independent plot counts. No significance test is reported for this cross-regime frequency comparison.
- The site-specific treatment has a deeper reflooding target. No distinct numerical trigger is documented specifically for that variant. The comparison concerns the two implemented regimes.
- A water level below the soil surface does not quantify volumetric soil water content, water potential, or redox potential. The field chamber greenhouse-gas endpoints concern the planted system.
- The older greenhouse rice-genotype graph and the resolved December audit finding remain independent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T224706Z-prachin-buri-paddy-soil-water-levels
kind: record
repository: CultureBotAI/HabitatMech
title: Water levels under two reflooding regimes in Prachin Buri paddy soil
started_at: '2026-12-15T22:45:14.467320Z'
finished_at: '2026-12-15T22:47:06.755550Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original study design and field measurements,
    retained the earlier greenhouse finding and checked the native projection. A second
    reader verified the day counts, treatment design and limits in the primary paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/paddy_field_soil.yaml
    sha256: 50da8e70ecb80fc340c17f2e321133447e46dbc6db9265861750a5d69960103f
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: fbfa4a09d7f9874c23babebb53025366eb48f19eb8850912b6b069b72ecf70af
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261011T120211Z-hydrocarbon/review.yaml
    sha256: 55518b8e078a61ecfddd00506d301a248a186b420fa4453221c03eef331c42b0
    role: context
  - path: reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml
    sha256: 1340b58c41d8e5ae1d9484df7c8cef6881f97b88fa915c001282eebc1085bc89
    role: context
  - path: reviews/structured/20261210T181311Z-contaminated-creosote-soil-causal-assessment/review.yaml
    sha256: ed4641d2c882c20526bfd7e44f32d069f38650be104830049da03afed0c6cbef
    role: context
  - path: reviews/structured/20261210T182215Z-contaminated-creosote-applied-graph-assessment/review.yaml
    sha256: 8bb38cb0bbd6a0be68d912844d58080c596b6975ec80c4e2c6747c55b2b839da
    role: context
  - path: reviews/structured/20261212T110945Z-paddy-current-applied-graph-followup/review.yaml
    sha256: 10bb5bc7b522cbcfa056b45981ceac512c0180a751c12a2c0139337d64b8b66a
    role: context
  - path: reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml
    sha256: 8d82c2e8340533e93fc715daf76c081b54129dff95a16e01247c7709d1315682
    role: context
targets:
- target_id: ENVO:00005740
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  label: paddy field soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative paddy field soil graph overlay
scope:
  description: The existing paddy soil graph covers a greenhouse experiment. This
    independent replicated field irrigation experiment measured water level relative
    to the soil surface.
  selection: One exact paddy field soil material owner with its existing greenhouse
    study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
summary: At Prachin Buri, daily water-level records showed 20, 28 and 28 days below
  the paddy soil surface in three dry seasons under standard alternate wetting and
  drying. Under the site-specific regime the counts were 8, 16 and 18 days.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: Original greenhouse graph and record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native record passed.
- check_id: C3
  name: Two-graph overlay
  command: just validate-causal .temp/prachin-buri-paddy/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The graph validator accepted both graphs.
- check_id: C4
  name: Strict owner-only projection
  command: just validate-strict .temp/prachin-buri-paddy/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: Only the paddy field soil record changed and it passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paddy_field_soil.yaml
  locator: Complete paddy field soil record and the Davis greenhouse genotype comparison
  summary: The owner has exact soil identity, 133 GOLD organism assertions and 30
    PREGO taxon assertions. The existing graph covers net methane emissions in a California
    greenhouse study.
  support: supports
  accessed_at: '2026-12-15T22:47:06.753556Z'
  snapshot_sha256: fbfa4a09d7f9874c23babebb53025366eb48f19eb8850912b6b069b72ecf70af
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/00380768.2017.1399044
  locator: Methods 2.1–2.3 and crop dates in Table 2
  summary: Randomized complete blocks, three replicate 5 × 7 m plots per water regime.
    Daily water levels were measured automatically relative to the soil surface. The
    standard alternate wetting and drying treatment reflooded to 5 cm above the surface
    at a water level 15 cm below it. The Methods describe the site-specific treatment
    as similar with a 10 cm reflooded surface depth. A continuously flooded third
    arm is described separately.
  support: supports
  accessed_at: '2026-12-15T22:47:06.753556Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00380768.2017.1399044
  locator: Results 3.1, exact drained-day counts for three dry-season crops; Figure
    1g–i water-level traces
  summary: At Prachin Buri, daily water-level records showed 20, 28 and 28 days below
    the paddy soil surface in three dry seasons under standard alternate wetting and
    drying. Under the site-specific regime the counts were 8, 16 and 18 days.
  support: supports
  accessed_at: '2026-12-15T22:47:06.753556Z'
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T110945Z-paddy-current-applied-graph-followup/review.yaml
  locator: Previous occurrence and resolved F1 greenhouse causal-scope finding
  summary: The current greenhouse graph was accepted for its directly supported net-emission
    comparison. A distinct field water-level experiment does not reopen that review.
  support: supports
  accessed_at: '2026-12-15T22:47:06.753556Z'
  snapshot_sha256: 10bb5bc7b522cbcfa056b45981ceac512c0180a751c12a2c0139337d64b8b66a
assessments:
- assessment_id: A1
  area: identity
  topic: Prachin Buri paddy soil
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  summary: The trial site was a planted, irrigated experimental field on acid sulfate
    soil. Zero water-level elevation was the field soil surface.
- assessment_id: A2
  area: graph
  topic: Daily water level under two reflooding regimes
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E2
  - E3
  summary: At Prachin Buri, daily water-level records showed 20, 28 and 28 days below
    the paddy soil surface in three dry seasons under standard alternate wetting and
    drying. Under the site-specific regime the counts were 8, 16 and 18 days.
- assessment_id: A3
  area: evidence
  topic: Plot replication and physical endpoint
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The trial assigned irrigation regimes in replicated plots. Days below the
    soil surface were summarized by dry season and regime. No endpoint-specific p-value
    or per-plot uncertainty was reported.
findings:
- finding_id: F1
  issue_key: prachin-buri-paddy-soil-dry-season-water-levels
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Water levels under two reflooding regimes in Prachin Buri paddy soil
  description: The existing paddy soil graph covers a greenhouse experiment. This
    independent replicated field irrigation experiment measured water level relative
    to the soil surface.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative paddy field soil graph overlay
actions:
- action_id: A1
  description: Append the dry-season water-level comparison to the paddy field soil
    overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative paddy field soil graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the two reflooding targets and six drained-day counts against the original
    study.
  - Verify original greenhouse graph and history bytes and the force-written paddy
    soil canary.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T110945Z-paddy-current-applied-graph-followup
  relationship: Preserves the resolved greenhouse rice-genotype mechanism finding.
limitations:
- One field location and three dry-season crops. The reported treatment counts describe
  the daily water-level series and are not independent plot counts. No significance
  test is reported for this cross-regime frequency comparison.
- The site-specific treatment has a deeper reflooding target. No distinct numerical
  trigger is documented specifically for that variant. The comparison concerns the
  two implemented regimes.
- A water level below the soil surface does not quantify volumetric soil water content,
  water potential, or redox potential. The field chamber greenhouse-gas endpoints
  concern the planted system.
- The older greenhouse rice-genotype graph and the resolved December audit finding
  remain independent.
```
