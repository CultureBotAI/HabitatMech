# Spring soil water potential and temperature were associated with later black truffle DNA levels in French orchards

- Review: 20261216T121946Z-french-truffle-orchard-soil-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:17:49.545672Z
- Finished UTC: 2026-12-16T12:19:46.515884Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In four French truffle orchards, drier spring soil was associated with less black truffle DNA three to four weeks later. Warmer spring soil was associated with more DNA about 16 days later.

## Scope And Provenance

Gigleux and colleagues monitored 18 productive oak trees in four French black truffle orchards for 52 or 53 months. They collected 3,612 soil samples at 10–20 cm depth and pooled DNA from four compass positions for each tree and sampling date. Probes at 12 cm recorded temperature and soil water potential.

Selection: The target is soil in an orchard established for truffle production. The four study sites were managed truffle orchards in France, and the measurements came directly from their soils.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal relationships between water potential, temperature and black truffle DNA in orchard soil

evidence: supported. Targets: habitatmech:GOLD.308838e7f5.

Gigleux and colleagues monitored 18 productive oak trees in four French black truffle orchards for 52 or 53 months. They collected 3,612 soil samples at 10–20 cm depth and pooled DNA from four compass positions for each tree and sampling date. Probes at 12 cm recorded temperature and soil water potential. In April and May, higher soil suction (drier soil) 21–29 days before sampling was associated with a lower subsequent black truffle DNA signal. The seasonal regression did not detect the same water-potential association in July and August (Figure 1a,b). Warmer spring soil was associated with a higher black truffle DNA signal roughly 16 days later. Figure 1c shows the relationship between the soil temperature series and the monthly measurement. The model estimates a time lag within these orchards. The authors quantified Tuber melanosporum DNA by droplet digital PCR and interpreted the signal as a measure of soil mycelium. These monthly measurements do not establish the survival of individual hyphae or the production of fruit bodies.

## Findings

### F1: Repeated orchard soil measurements support seasonal water and temperature relationships

minor / open / confirmed; issue key: french-truffle-orchard-soil-water.

Gigleux and colleagues monitored 18 productive oak trees in four French black truffle orchards for 52 or 53 months. They collected 3,612 soil samples at 10–20 cm depth and pooled DNA from four compass positions for each tree and sampling date. Probes at 12 cm recorded temperature and soil water potential. In April and May, higher soil suction (drier soil) 21–29 days before sampling was associated with a lower subsequent black truffle DNA signal. The seasonal regression did not detect the same water-potential association in July and August (Figure 1a,b). Warmer spring soil was associated with a higher black truffle DNA signal roughly 16 days later. Figure 1c shows the relationship between the soil temperature series and the monthly measurement. The model estimates a time lag within these orchards. The authors quantified Tuber melanosporum DNA by droplet digital PCR and interpreted the signal as a measure of soil mycelium. These monthly measurements do not establish the survival of individual hyphae or the production of fruit bodies.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed spring relationships between soil conditions and a DNA-based measure of the black truffle in four orchards.

- Check the number of orchards, trees, samples, sampling depths and pooling basis in Methods 2.1 and 2.2.
- Verify both spring time windows and the summer water-potential result against Figure 1. State that the fungal endpoint is based on DNA and the links are statistical.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/truffle_orchard.yaml; Native identity and source attestation | supports | The target is soil in an orchard established for truffle production. The four study sites were managed truffle orchards in France, and the measurements came directly from their soils. |
| E2 | https://doi.org/10.1002/ppp3.70112; Methods 2.1–2.3, pages 557–558. | supports | The authors measured conditions in orchard soil and sampled around 18 trees, pooling DNA across four directions within each tree. |
| E3 | https://doi.org/10.1002/ppp3.70112; Results and Discussion, pages 558–559 and Figure 1a–d. | supports | The seasonal regression related preceding soil conditions to DNA-based estimates from later samples. |

## Limits And Additional Notes

- The authors quantified Tuber melanosporum DNA by droplet digital PCR and interpreted the signal as a measure of soil mycelium. These monthly measurements do not establish the survival of individual hyphae or the production of fruit bodies.
- The spring regressions combine repeated field measurements from watered and unwatered trees. They estimate associations with observed conditions. They do not establish an irrigation treatment effect or a universal growth threshold.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T121946Z-french-truffle-orchard-soil-water
kind: record
repository: CultureBotAI/HabitatMech
title: Spring soil water potential and temperature were associated with later black
  truffle DNA levels in French orchards
started_at: '2026-12-16T12:17:49.545672Z'
finished_at: '2026-12-16T12:19:46.515884Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher PDF, including the sampling and pooling design,
    the seasonal model, and the water-potential and temperature results. Checked native
    orchard soil identity and both existing field graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In four French truffle orchards, drier spring soil was associated with less
  black truffle DNA three to four weeks later. Warmer spring soil was associated with
  more DNA about 16 days later.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: 9f8ac047594f35a8e4933691c41eb758a14c9d1366e9cd6fcb64520504aca5ba
    role: target
  - path: reviews/structured/20261211T000523Z-truffle-orchard-soil-applied-field-graphs/review.yaml
    sha256: aae4b1c06423569b6e15f0b10af450644350508e9c4897424ae0350611857fdb
    role: context
targets:
- target_id: habitatmech:GOLD.308838e7f5
  label: truffle orchard soil
  path: data/habitats/terrestrial/truffle_orchard.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
scope:
  description: Gigleux and colleagues monitored 18 productive oak trees in four French
    black truffle orchards for 52 or 53 months. They collected 3,612 soil samples
    at 10–20 cm depth and pooled DNA from four compass positions for each tree and
    sampling date. Probes at 12 cm recorded temperature and soil water potential.
  selection: The target is soil in an orchard established for truffle production.
    The four study sites were managed truffle orchards in France, and the measurements
    came directly from their soils.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/truffle_orchard.yaml
  locator: Native identity and source attestation
  summary: The target is soil in an orchard established for truffle production. The
    four study sites were managed truffle orchards in France, and the measurements
    came directly from their soils.
  snapshot_sha256: 9f8ac047594f35a8e4933691c41eb758a14c9d1366e9cd6fcb64520504aca5ba
  accessed_at: '2026-12-16T12:19:46.515884Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ppp3.70112
  locator: Methods 2.1–2.3, pages 557–558.
  summary: The authors measured conditions in orchard soil and sampled around 18 trees,
    pooling DNA across four directions within each tree.
  snapshot_sha256: 482a8625454a3c9484b0afa4626a882b6430f3e273731c3a32af18b42c231122
  accessed_at: '2026-12-16T12:19:46.515884Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ppp3.70112
  locator: Results and Discussion, pages 558–559 and Figure 1a–d.
  summary: The seasonal regression related preceding soil conditions to DNA-based
    estimates from later samples.
  snapshot_sha256: 482a8625454a3c9484b0afa4626a882b6430f3e273731c3a32af18b42c231122
  accessed_at: '2026-12-16T12:19:46.515884Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/truffle_orchard.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/french-truffle-orchard-soil-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/french-truffle-orchard-soil-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/french-truffle-orchard-soil-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal relationships between water potential, temperature and black truffle
    DNA in orchard soil
  outcome: supported
  summary: Gigleux and colleagues monitored 18 productive oak trees in four French
    black truffle orchards for 52 or 53 months. They collected 3,612 soil samples
    at 10–20 cm depth and pooled DNA from four compass positions for each tree and
    sampling date. Probes at 12 cm recorded temperature and soil water potential.
    In April and May, higher soil suction (drier soil) 21–29 days before sampling
    was associated with a lower subsequent black truffle DNA signal. The seasonal
    regression did not detect the same water-potential association in July and August
    (Figure 1a,b). Warmer spring soil was associated with a higher black truffle DNA
    signal roughly 16 days later. Figure 1c shows the relationship between the soil
    temperature series and the monthly measurement. The model estimates a time lag
    within these orchards. The authors quantified Tuber melanosporum DNA by droplet
    digital PCR and interpreted the signal as a measure of soil mycelium. These monthly
    measurements do not establish the survival of individual hyphae or the production
    of fruit bodies.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: french-truffle-orchard-soil-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Repeated orchard soil measurements support seasonal water and temperature
    relationships
  description: Gigleux and colleagues monitored 18 productive oak trees in four French
    black truffle orchards for 52 or 53 months. They collected 3,612 soil samples
    at 10–20 cm depth and pooled DNA from four compass positions for each tree and
    sampling date. Probes at 12 cm recorded temperature and soil water potential.
    In April and May, higher soil suction (drier soil) 21–29 days before sampling
    was associated with a lower subsequent black truffle DNA signal. The seasonal
    regression did not detect the same water-potential association in July and August
    (Figure 1a,b). Warmer spring soil was associated with a higher black truffle DNA
    signal roughly 16 days later. Figure 1c shows the relationship between the soil
    temperature series and the monthly measurement. The model estimates a time lag
    within these orchards. The authors quantified Tuber melanosporum DNA by droplet
    digital PCR and interpreted the signal as a measure of soil mycelium. These monthly
    measurements do not establish the survival of individual hyphae or the production
    of fruit bodies.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed spring relationships between soil conditions and a
    DNA-based measure of the black truffle in four orchards.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the number of orchards, trees, samples, sampling depths and pooling basis
    in Methods 2.1 and 2.2.
  - Verify both spring time windows and the summer water-potential result against
    Figure 1. State that the fungal endpoint is based on DNA and the links are statistical.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
limitations:
- The authors quantified Tuber melanosporum DNA by droplet digital PCR and interpreted
  the signal as a measure of soil mycelium. These monthly measurements do not establish
  the survival of individual hyphae or the production of fruit bodies.
- The spring regressions combine repeated field measurements from watered and unwatered
  trees. They estimate associations with observed conditions. They do not establish
  an irrigation treatment effect or a universal growth threshold.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T000523Z-truffle-orchard-soil-applied-field-graphs
  relationship: The prior review addressed seasonal irrigation and host-carbon movement.
    The French monitoring series adds direct soil measurements and a separate DNA
    endpoint.
```
