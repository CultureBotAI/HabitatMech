# Ammonium-derived nitrogen recovered in nitrate from Enon sandy loam after corn harvest

- Review: 20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:10:29.255251Z
- Finished UTC: 2026-12-18T13:11:16.497121Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across three fertilizer rates, nitrogen originally supplied in ammonium was recovered in nitrate both at the surface and across the 0–75 cm profile. The harvest measurement identifies the source of residual nitrogen and provides partial evidence for the two nitrification relationships.

## Scope And Provenance

Two existing edges on substrate supply and nitrate formation in the agricultural soil synthesis. The evidence comes from a corn field on Enon sandy loam in North Carolina.

Selection: The edges cited reviews of nitrogen transformations. A field study with reciprocal stable-isotope labels directly assayed the soil ammonium and nitrate fractions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f5628a9b8a85cc47c134a783572ead88aa40237c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Field evidence linking an ammonium nitrogen source to residual soil nitrate

evidence: supported. Targets: ENVO:00002259.

In rate order 50, 100 and 200 kg total N/ha, the source-derived nitrate stock was 0.33, 0.18 and 1.17 kg nitrate-N/ha in the upper 15 cm and 0.66, 0.27 and 1.75 kg nitrate-N/ha across the 75-cm profile. The field trial used three randomized blocks. Retention, subsequent transformations, uptake and transport contribute to end-of-season stocks.

## Findings

### F1: Two agricultural soil relationships lack field isotope evidence connecting the ammonium source to the nitrate pool

minor / open / confirmed; issue key: enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest.

The existing reviews give substrate chemistry and nitrate formation. Neither edge identifies a field assay in which nitrogen originating from ammonium was recovered separately in soil nitrate.

## Recommended Actions And Acceptance Checks

### ACT1

Add field isotope evidence graded PARTIAL to the substrate-supply and nitrate-formation edges, specifying residual stocks and source attribution.

- Check the labelled nitrogen source, the reported stock units, five depth intervals and the surface and profile totals.
- Verify the field-block and microplot design and the difference between harvest stocks and gross transformations.
- Retain all four graphs, node and edge identities, source attestations and existing evidence entries.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss, ammonium substrate and nitrate product edges | supports | The two synthesis edges have previously cited reviews of substrate identity and nitrate formation. |
| E2 | reviews/structured/20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/review.yaml; Yaqui Valley field soil isotope measurements of emitted nitrous oxide | supports | The earlier primary study traced nitrogen into a gaseous loss in an irrigated wheat field. |
| E3 | DOI:10.2136/sssaj1993.03615995005700010021x; Reddy and Reddy, pp. 111–114, field design, soil sampling, nitrogen recovery and isotope analysis; Table 3, ammonium-labelled and nitrate-labelled microplots; Table 4, treatment tests. | supports | Table 3 gives labelled-ammonium-derived nitrogen remaining in extractable nitrate in five soil layers after corn harvest. |

## Limits And Additional Notes

- A single corn field was followed for one growing season. Rate comparisons use three field blocks and samples combined within microplot depths.
- Recovery of the ammonium label in nitrate cannot isolate the organisms, reacting chemical species or route through intermediate pools. Stocks at one harvest cannot quantify a gross nitrification rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest
kind: record
repository: CultureBotAI/HabitatMech
title: Ammonium-derived nitrogen recovered in nitrate from Enon sandy loam after corn
  harvest
started_at: '2026-12-18T13:10:29.255251Z'
finished_at: '2026-12-18T13:11:16.497121Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers checked the printed fertilizer-label rows
    and stock units against their source image. They verified the field layout, extractions
    and isotope analysis from the Methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across three fertilizer rates, nitrogen originally supplied in ammonium was
  recovered in nitrate both at the surface and across the 0–75 cm profile. The harvest
  measurement identifies the source of residual nitrogen and provides partial evidence
  for the two nitrification relationships.
source:
  git_revision: f5628a9b8a85cc47c134a783572ead88aa40237c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 74a9abe3ee324b3650ff2519f80fe20144cf29cf443041e34f67e11e2a8049e5
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/review.yaml
    sha256: 972239201ef794ebb523bb8e52543af7f32f6b1e76c6c48c359fd716120b3fb3
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: Two existing edges on substrate supply and nitrate formation in the
    agricultural soil synthesis. The evidence comes from a corn field on Enon sandy
    loam in North Carolina.
  selection: The edges cited reviews of nitrogen transformations. A field study with
    reciprocal stable-isotope labels directly assayed the soil ammonium and nitrate
    fractions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss, ammonium substrate and nitrate
    product edges
  summary: The two synthesis edges have previously cited reviews of substrate identity
    and nitrate formation.
  snapshot_sha256: f527eb6915628e171f14a2a1b748591b76c1027b7d4a3bc307496a16f14c2ec9
  accessed_at: '2026-12-18T13:11:16.497121Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/review.yaml
  locator: Yaqui Valley field soil isotope measurements of emitted nitrous oxide
  summary: The earlier primary study traced nitrogen into a gaseous loss in an irrigated
    wheat field.
  snapshot_sha256: 972239201ef794ebb523bb8e52543af7f32f6b1e76c6c48c359fd716120b3fb3
  accessed_at: '2026-12-18T13:11:16.497121Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.2136/sssaj1993.03615995005700010021x
  locator: Reddy and Reddy, pp. 111–114, field design, soil sampling, nitrogen recovery
    and isotope analysis; Table 3, ammonium-labelled and nitrate-labelled microplots;
    Table 4, treatment tests.
  summary: Table 3 gives labelled-ammonium-derived nitrogen remaining in extractable
    nitrate in five soil layers after corn harvest.
  snapshot_sha256: 994944ee512c1bb3b42cd046a63d6b2772a0a80deba75d763545ec1bc192f46b
  accessed_at: '2026-12-18T13:11:16.497121Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field evidence linking an ammonium nitrogen source to residual soil nitrate
  outcome: supported
  summary: In rate order 50, 100 and 200 kg total N/ha, the source-derived nitrate
    stock was 0.33, 0.18 and 1.17 kg nitrate-N/ha in the upper 15 cm and 0.66, 0.27
    and 1.75 kg nitrate-N/ha across the 75-cm profile. The field trial used three
    randomized blocks. Retention, subsequent transformations, uptake and transport
    contribute to end-of-season stocks.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two agricultural soil relationships lack field isotope evidence connecting
    the ammonium source to the nitrate pool
  description: The existing reviews give substrate chemistry and nitrate formation.
    Neither edge identifies a field assay in which nitrogen originating from ammonium
    was recovered separately in soil nitrate.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field isotope evidence graded PARTIAL to the substrate-supply and
    nitrate-formation edges, specifying residual stocks and source attribution.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the labelled nitrogen source, the reported stock units, five depth intervals
    and the surface and profile totals.
  - Verify the field-block and microplot design and the difference between harvest
    stocks and gross transformations.
  - Retain all four graphs, node and edge identities, source attestations and existing
    evidence entries.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- A single corn field was followed for one growing season. Rate comparisons use three
  field blocks and samples combined within microplot depths.
- Recovery of the ammonium label in nitrate cannot isolate the organisms, reacting
  chemical species or route through intermediate pools. Stocks at one harvest cannot
  quantify a gross nitrification rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide
  relationship: The earlier study followed labelled nitrogen into emitted nitrous
    oxide. The Enon study traced fertilizer nitrogen remaining in separate extractable
    soil pools at corn harvest.
```
