# Review initial nitrous oxide accumulation in Heinersreuth garden soil

- Review: 20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:00:21.919064Z
- Finished UTC: 2026-12-18T05:02:10.607786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the 18% water content of the fresh soil, the mean initial net N₂O accumulation rate was 0.00 ± 0.00 under oxic conditions and 0.90 ± 0.19 under anoxia (nmol N₂O g⁻¹ dry soil h⁻¹, mean ± SD). The Results describe no detectable N₂O under the oxic condition. Under anoxia, the initial net accumulation rates were 0.90 ± 0.19, 0.21 ± 0.10 and 0.18 ± 0.01 nmol N₂O g⁻¹ dry soil h⁻¹ at 18%, 50% and 70% water content, respectively (mean ± SD). Both wetter groups had lower observed means than fresh soil. The table supplies no pairwise inference for the small difference between 50% and 70%. The authors proposed dilution of nitrogen substrates as one explanation.

## Scope And Provenance

The fourth garden soil graph and the soil-only treatment series in Horn et al. Table 4.

Selection: The exact garden soil owner has four studies and independent GOLD and PREGO attestations. The Heinersreuth experiment used unamended site H garden soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aff5ebf01576565098db0affc038761244243dea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002263 | The native validation passed. |
| overlay | passed | True | ENVO:00002263 | The native validation passed. |
| strict | passed | True | ENVO:00002263 | The native validation passed. |

## Scientific And Domain Assessments

### Net gas and liquid phase accumulation under controlled soil moisture and oxygen

graph: concern. Targets: ENVO:00002263.

Horn et al. collected sandy clay loam from an organically managed garden at Heinersreuth, Germany (site H in Table 1). The Table 4 experiment compared unamended soil in three vessels per condition. Fresh soil contained 18% water. The authors varied headspace oxygen at that water content and varied water content under anoxia. The analytical methods combine measured gas-phase N₂O with an aqueous amount calculated from the sample water content. Table 4 gives the initial slope of this combined amount per gram dry soil. Its slope describes net accumulation across both phases. Gross formation and consumption were unresolved. The initial linear interval covered 10–24 h, with at least four observations and R² of 0.90–0.99. Table 4 reports means ± SD across three vessels per condition. The table gives neither rates for individual vessels nor pairwise P values.

## Findings

### F1: The graph treats net nitrous oxide accumulation as microbial production

minor / open / confirmed; issue key: heinersreuth-garden-soil-net-nitrous-oxide.

The measured response includes gas sampled from each vessel and a calculated dissolved pool that depends on water content. The endpoint does not partition gross gas formation and consumption. The moisture series also lacks a reported pairwise test.

## Recommended Actions And Acceptance Checks

### ACT1

Represent initial two-phase net N₂O accumulation per dry soil mass and report the observed treatment means and their uncertainty.

- Preserve all four existing edges and the three previous garden soil studies.
- Record all four means and standard deviations in the source units with the source regression interval.
- Retain the oxygen comparison at 18% water and the moisture series under anoxia; identify dilution as an interpretation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1128/AEM.69.3.1662-1669.2003; Sampling and Table 1, site H | supports | Horn et al. collected sandy clay loam from an organically managed garden at Heinersreuth, Germany (site H in Table 1). The Table 4 experiment compared unamended soil in three vessels per condition. Fresh soil contained 18% water. The authors varied headspace oxygen at that water content and varied water content under anoxia. |
| E2 | DOI:10.1128/AEM.69.3.1662-1669.2003; Analytical methods and Table 4, footnotes a–c | supports | The analytical methods combine measured gas-phase N₂O with an aqueous amount calculated from the sample water content. Table 4 gives the initial slope of this combined amount per gram dry soil. Its slope describes net accumulation across both phases. Gross formation and consumption were unresolved. The initial linear interval covered 10–24 h, with at least four observations and R² of 0.90–0.99. Table 4 reports means ± SD across three vessels per condition. The table gives neither rates for individual vessels nor pairwise P values. |
| E3 | DOI:10.1128/AEM.69.3.1662-1669.2003; Table 4, four oxygen and water conditions | supports | At the 18% water content of the fresh soil, the mean initial net N₂O accumulation rate was 0.00 ± 0.00 under oxic conditions and 0.90 ± 0.19 under anoxia (nmol N₂O g⁻¹ dry soil h⁻¹, mean ± SD). The Results describe no detectable N₂O under the oxic condition. Under anoxia, the initial net accumulation rates were 0.90 ± 0.19, 0.21 ± 0.10 and 0.18 ± 0.01 nmol N₂O g⁻¹ dry soil h⁻¹ at 18%, 50% and 70% water content, respectively (mean ± SD). Both wetter groups had lower observed means than fresh soil. The table supplies no pairwise inference for the small difference between 50% and 70%. The authors proposed dilution of nitrogen substrates as one explanation. |

## Limits And Additional Notes

- The initial linear interval covered 10–24 h, with at least four observations and R² of 0.90–0.99. Table 4 reports means ± SD across three vessels per condition. The table gives neither rates for individual vessels nor pairwise P values.
- The analytical methods combine measured gas-phase N₂O with an aqueous amount calculated from the sample water content. Table 4 gives the initial slope of this combined amount per gram dry soil. Its slope describes net accumulation across both phases. Gross formation and consumption were unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review initial nitrous oxide accumulation in Heinersreuth garden soil
started_at: '2026-12-18T05:00:21.919064Z'
finished_at: '2026-12-18T05:02:10.607786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Table 1, Table 4 and the analytical methods. Verified the
    four treatment cells, denominator, spread and initial regression interval directly
    in the original table, and cross-checked the interpretation independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the 18% water content of the fresh soil, the mean initial net N₂O accumulation
  rate was 0.00 ± 0.00 under oxic conditions and 0.90 ± 0.19 under anoxia (nmol N₂O
  g⁻¹ dry soil h⁻¹, mean ± SD). The Results describe no detectable N₂O under the oxic
  condition. Under anoxia, the initial net accumulation rates were 0.90 ± 0.19, 0.21
  ± 0.10 and 0.18 ± 0.01 nmol N₂O g⁻¹ dry soil h⁻¹ at 18%, 50% and 70% water content,
  respectively (mean ± SD). Both wetter groups had lower observed means than fresh
  soil. The table supplies no pairwise inference for the small difference between
  50% and 70%. The authors proposed dilution of nitrogen substrates as one explanation.
source:
  git_revision: aff5ebf01576565098db0affc038761244243dea
  state: git_commit
  inputs:
  - path: curation/causal_graphs/garden_soil.yaml
    sha256: 4b2e07727825bf272e06c0c440010a07fd6df29490ffc0c1f4d7588a8c071dc7
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: 66b468871919e2349bb85985eaa417f6c447bfeee9a4f3e1ed14c654a2734785
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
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
  - path: reviews/structured/20261217T093100Z-heinersreuth-garden-soil-oxygen-and-moisture/review.yaml
    sha256: 47e51ef56d9e9346b9541171ed95c94e63b9cf1cac3881369dc2bb41468e7b00
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002263
  label: garden soil
  path: data/habitats/terrestrial/garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
scope:
  description: The fourth garden soil graph and the soil-only treatment series in
    Horn et al. Table 4.
  selection: The exact garden soil owner has four studies and independent GOLD and
    PREGO attestations. The Heinersreuth experiment used unamended site H garden soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002263
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1128/AEM.69.3.1662-1669.2003
  locator: Sampling and Table 1, site H
  summary: Horn et al. collected sandy clay loam from an organically managed garden
    at Heinersreuth, Germany (site H in Table 1). The Table 4 experiment compared
    unamended soil in three vessels per condition. Fresh soil contained 18% water.
    The authors varied headspace oxygen at that water content and varied water content
    under anoxia.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-18T05:02:10.607786Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1128/AEM.69.3.1662-1669.2003
  locator: Analytical methods and Table 4, footnotes a–c
  summary: The analytical methods combine measured gas-phase N₂O with an aqueous amount
    calculated from the sample water content. Table 4 gives the initial slope of this
    combined amount per gram dry soil. Its slope describes net accumulation across
    both phases. Gross formation and consumption were unresolved. The initial linear
    interval covered 10–24 h, with at least four observations and R² of 0.90–0.99.
    Table 4 reports means ± SD across three vessels per condition. The table gives
    neither rates for individual vessels nor pairwise P values.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-18T05:02:10.607786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1128/AEM.69.3.1662-1669.2003
  locator: Table 4, four oxygen and water conditions
  summary: At the 18% water content of the fresh soil, the mean initial net N₂O accumulation
    rate was 0.00 ± 0.00 under oxic conditions and 0.90 ± 0.19 under anoxia (nmol
    N₂O g⁻¹ dry soil h⁻¹, mean ± SD). The Results describe no detectable N₂O under
    the oxic condition. Under anoxia, the initial net accumulation rates were 0.90
    ± 0.19, 0.21 ± 0.10 and 0.18 ± 0.01 nmol N₂O g⁻¹ dry soil h⁻¹ at 18%, 50% and
    70% water content, respectively (mean ± SD). Both wetter groups had lower observed
    means than fresh soil. The table supplies no pairwise inference for the small
    difference between 50% and 70%. The authors proposed dilution of nitrogen substrates
    as one explanation.
  snapshot_sha256: c42a82cbcfab5f3fa7d3cacfc3bf97aa6f8aa10857d22e7ba952a5ef33c3e4a9
  accessed_at: '2026-12-18T05:02:10.607786Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/heinersreuth-garden-soil-net-nitrous-oxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/heinersreuth-garden-soil-net-nitrous-oxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/heinersreuth-garden-soil-net-nitrous-oxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Net gas and liquid phase accumulation under controlled soil moisture and
    oxygen
  outcome: concern
  summary: Horn et al. collected sandy clay loam from an organically managed garden
    at Heinersreuth, Germany (site H in Table 1). The Table 4 experiment compared
    unamended soil in three vessels per condition. Fresh soil contained 18% water.
    The authors varied headspace oxygen at that water content and varied water content
    under anoxia. The analytical methods combine measured gas-phase N₂O with an aqueous
    amount calculated from the sample water content. Table 4 gives the initial slope
    of this combined amount per gram dry soil. Its slope describes net accumulation
    across both phases. Gross formation and consumption were unresolved. The initial
    linear interval covered 10–24 h, with at least four observations and R² of 0.90–0.99.
    Table 4 reports means ± SD across three vessels per condition. The table gives
    neither rates for individual vessels nor pairwise P values.
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: heinersreuth-garden-soil-net-nitrous-oxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph treats net nitrous oxide accumulation as microbial production
  description: The measured response includes gas sampled from each vessel and a calculated
    dissolved pool that depends on water content. The endpoint does not partition
    gross gas formation and consumption. The moisture series also lacks a reported
    pairwise test.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent initial two-phase net N₂O accumulation per dry soil mass
    and report the observed treatment means and their uncertainty.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all four existing edges and the three previous garden soil studies.
  - Record all four means and standard deviations in the source units with the source
    regression interval.
  - Retain the oxygen comparison at 18% water and the moisture series under anoxia;
    identify dilution as an interpretation.
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
limitations:
- The initial linear interval covered 10–24 h, with at least four observations and
  R² of 0.90–0.99. Table 4 reports means ± SD across three vessels per condition.
  The table gives neither rates for individual vessels nor pairwise P values.
- The analytical methods combine measured gas-phase N₂O with an aqueous amount calculated
  from the sample water content. Table 4 gives the initial slope of this combined
  amount per gram dry soil. Its slope describes net accumulation across both phases.
  Gross formation and consumption were unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T093100Z-heinersreuth-garden-soil-oxygen-and-moisture
  relationship: Refines the outcome measured in the garden-soil Table 4 series.
```
