# Placement of Azolla biomass affects nitrogen retention and recovery in flooded rice soil

- Review: 20261218T172441Z-los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T17:23:00.379972Z
- Finished UTC: 2026-12-18T17:24:41.539545Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Incorporating Azolla into flooded soil increased tracer recovery in the deeper soil layer and in exchangeable ammonium. Rice also recovered more fern nitrogen after incorporation than under surface placement in the field or floating ferns in greenhouse pots.

## Scope And Provenance

Plant-derived nitrogen retention, exchangeable ammonium and recovery by rice under different Azolla placements.

Selection: The native paddy field soil record has GOLD and PREGO attestations. This study examined fern-derived nitrogen in flooded rice-soil incubations, greenhouse rice pots and field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1c435ede9e32aeb1536dcab4a4c532578dc8d67e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005740 | The native validation passed. |
| overlay | passed | True | ENVO:00005740 | The native validation passed. |
| strict | passed | True | ENVO:00005740 | The native validation passed. |

## Scientific And Domain Assessments

### Placement of Azolla biomass affects nitrogen retention and recovery in flooded rice soil

evidence: supported. Targets: ENVO:00005740.

Ito and Watanabe compared labelled Azolla pinnata placed on the flooded soil surface, growing on the water, or mixed into soil. Their incubation used the Bicol fern strain and separately sampled three soil layers. At six weeks, 66.4% of the applied label was unaccounted for after soil-surface placement, 48.0% with floating ferns and 33.5% after incorporation. The residuals do not identify a particular gaseous loss. The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of the applied label after six weeks for soil-surface, floating and incorporated treatments, respectively. Across the three soil layers at week six, fern-derived exchangeable ammonium totalled 273 µg N with surface placement, 35.3 µg N with floating ferns and 585 µg N with incorporation. Rice in greenhouse pots recovered 51.8%, 49.5% and 53.0% of incorporated fern nitrogen at 42, 81 and 123 days after transplanting. The floating-fern treatment yielded 3.90%, 6.17% and 9.45% at those same harvests. In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen mixed into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern was added.

## Findings

### F1: Flooded-soil and rice recovery of fern nitrogen depend on placement

minor / open / confirmed; issue key: los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery.

Ito and Watanabe compared labelled Azolla pinnata placed on the flooded soil surface, growing on the water, or mixed into soil. Their incubation used the Bicol fern strain and separately sampled three soil layers. At six weeks, 66.4% of the applied label was unaccounted for after soil-surface placement, 48.0% with floating ferns and 33.5% after incorporation. The residuals do not identify a particular gaseous loss. The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of the applied label after six weeks for soil-surface, floating and incorporated treatments, respectively. Across the three soil layers at week six, fern-derived exchangeable ammonium totalled 273 µg N with surface placement, 35.3 µg N with floating ferns and 585 µg N with incorporation. Rice in greenhouse pots recovered 51.8%, 49.5% and 53.0% of incorporated fern nitrogen at 42, 81 and 123 days after transplanting. The floating-fern treatment yielded 3.90%, 6.17% and 9.45% at those same harvests. In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen mixed into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern was added.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the labelled fern-nitrogen balance in flooded soil and the greenhouse and field rice recoveries.

- Verify the six-week labelled mass balance and deep-layer values in Table 5.
- Verify the fern-derived exchangeable ammonium total in Table 6.
- Check the sampling and application dates in Tables 7 and 8 and retain all four earlier graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paddy_field_soil.yaml; Native identity and source attestation | supports | The native paddy field soil record has GOLD and PREGO attestations. This study examined fern-derived nitrogen in flooded rice-soil incubations, greenhouse rice pots and field plots. |
| E2 | https://doi.org/10.1080/17470765.1985.10555220; Methods, p. 93 | supports | Ito and Watanabe compared labelled Azolla pinnata placed on the flooded soil surface, growing on the water, or mixed into soil. Their incubation used the Bicol fern strain and separately sampled three soil layers. |
| E3 | https://doi.org/10.1080/17470765.1985.10555220; Table 5, p. 100 | supports | At six weeks, 66.4% of the applied label was unaccounted for after soil-surface placement, 48.0% with floating ferns and 33.5% after incorporation. The residuals do not identify a particular gaseous loss. |
| E4 | https://doi.org/10.1080/17470765.1985.10555220; Table 5, p. 100 | supports | The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of the applied label after six weeks for soil-surface, floating and incorporated treatments, respectively. |
| E5 | https://doi.org/10.1080/17470765.1985.10555220; Table 6, p. 100 | supports | Across the three soil layers at week six, fern-derived exchangeable ammonium totalled 273 µg N with surface placement, 35.3 µg N with floating ferns and 585 µg N with incorporation. |
| E6 | https://doi.org/10.1080/17470765.1985.10555220; Table 7, p. 101 | supports | Rice in greenhouse pots recovered 51.8%, 49.5% and 53.0% of incorporated fern nitrogen at 42, 81 and 123 days after transplanting. The floating-fern treatment yielded 3.90%, 6.17% and 9.45% at those same harvests. |
| E7 | https://doi.org/10.1080/17470765.1985.10555220; Table 8, p. 102 | supports | In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen mixed into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern was added. |

## Limits And Additional Notes

- Unaccounted label is the residual mass balance. The measurements cannot partition it among individual loss pathways.
- Greenhouse sampling dates and field application dates refer to different events. The two designs give separate recovery estimates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T172441Z-los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery
kind: record
repository: CultureBotAI/HabitatMech
title: Placement of Azolla biomass affects nitrogen retention and recovery in flooded
  rice soil
started_at: '2026-12-18T17:23:00.379972Z'
finished_at: '2026-12-18T17:24:41.539545Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original publisher tables, distinguished application
    from harvest dates, verified the tracer balances and compared this study with
    the four existing paddy-soil graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Incorporating Azolla into flooded soil increased tracer recovery in the deeper
  soil layer and in exchangeable ammonium. Rice also recovered more fern nitrogen
  after incorporation than under surface placement in the field or floating ferns
  in greenhouse pots.
source:
  git_revision: 1c435ede9e32aeb1536dcab4a4c532578dc8d67e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: 5e75d80c0e91347eaccfdf96db63186da63c9b236db30f6aafbf43a4616b2a49
    role: target
  - path: reviews/structured/20261218T044746Z-capay-rice-soil-whole-pot-methane/review.yaml
    sha256: fc812a422b1837a84cfc552411efa4bc7e7181f67b6204939e721a5f34629198
    role: context
targets:
- target_id: ENVO:00005740
  label: paddy field soil
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Plant-derived nitrogen retention, exchangeable ammonium and recovery
    by rice under different Azolla placements.
  selection: The native paddy field soil record has GOLD and PREGO attestations. This
    study examined fern-derived nitrogen in flooded rice-soil incubations, greenhouse
    rice pots and field plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paddy_field_soil.yaml
  locator: Native identity and source attestation
  summary: The native paddy field soil record has GOLD and PREGO attestations. This
    study examined fern-derived nitrogen in flooded rice-soil incubations, greenhouse
    rice pots and field plots.
  snapshot_sha256: 5e75d80c0e91347eaccfdf96db63186da63c9b236db30f6aafbf43a4616b2a49
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Methods, p. 93
  summary: Ito and Watanabe compared labelled Azolla pinnata placed on the flooded
    soil surface, growing on the water, or mixed into soil. Their incubation used
    the Bicol fern strain and separately sampled three soil layers.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Table 5, p. 100
  summary: At six weeks, 66.4% of the applied label was unaccounted for after soil-surface
    placement, 48.0% with floating ferns and 33.5% after incorporation. The residuals
    do not identify a particular gaseous loss.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Table 5, p. 100
  summary: The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of the applied label after
    six weeks for soil-surface, floating and incorporated treatments, respectively.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Table 6, p. 100
  summary: Across the three soil layers at week six, fern-derived exchangeable ammonium
    totalled 273 µg N with surface placement, 35.3 µg N with floating ferns and 585
    µg N with incorporation.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Table 7, p. 101
  summary: Rice in greenhouse pots recovered 51.8%, 49.5% and 53.0% of incorporated
    fern nitrogen at 42, 81 and 123 days after transplanting. The floating-fern treatment
    yielded 3.90%, 6.17% and 9.45% at those same harvests.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1080/17470765.1985.10555220
  locator: Table 8, p. 102
  summary: In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen mixed
    into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding
    soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern
    was added.
  snapshot_sha256: 7e6acee9b6ef368f98876067e342a8b164c9e36a049e1f480d820aaf85763d27
  accessed_at: '2026-12-18T17:24:41.539545Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Placement of Azolla biomass affects nitrogen retention and recovery in flooded
    rice soil
  outcome: supported
  summary: Ito and Watanabe compared labelled Azolla pinnata placed on the flooded
    soil surface, growing on the water, or mixed into soil. Their incubation used
    the Bicol fern strain and separately sampled three soil layers. At six weeks,
    66.4% of the applied label was unaccounted for after soil-surface placement, 48.0%
    with floating ferns and 33.5% after incorporation. The residuals do not identify
    a particular gaseous loss. The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of
    the applied label after six weeks for soil-surface, floating and incorporated
    treatments, respectively. Across the three soil layers at week six, fern-derived
    exchangeable ammonium totalled 273 µg N with surface placement, 35.3 µg N with
    floating ferns and 585 µg N with incorporation. Rice in greenhouse pots recovered
    51.8%, 49.5% and 53.0% of incorporated fern nitrogen at 42, 81 and 123 days after
    transplanting. The floating-fern treatment yielded 3.90%, 6.17% and 9.45% at those
    same harvests. In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen
    mixed into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding
    soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern
    was added.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Flooded-soil and rice recovery of fern nitrogen depend on placement
  description: Ito and Watanabe compared labelled Azolla pinnata placed on the flooded
    soil surface, growing on the water, or mixed into soil. Their incubation used
    the Bicol fern strain and separately sampled three soil layers. At six weeks,
    66.4% of the applied label was unaccounted for after soil-surface placement, 48.0%
    with floating ferns and 33.5% after incorporation. The residuals do not identify
    a particular gaseous loss. The 6–9 cm layer contained 3.4%, 0.61% and 14.5% of
    the applied label after six weeks for soil-surface, floating and incorporated
    treatments, respectively. Across the three soil layers at week six, fern-derived
    exchangeable ammonium totalled 273 µg N with surface placement, 35.3 µg N with
    floating ferns and 585 µg N with incorporation. Rice in greenhouse pots recovered
    51.8%, 49.5% and 53.0% of incorporated fern nitrogen at 42, 81 and 123 days after
    transplanting. The floating-fern treatment yielded 3.90%, 6.17% and 9.45% at those
    same harvests. In the field, rice recovered 25.8%, 27.5% and 14.1% of fern nitrogen
    mixed into soil at 30, 53 and 78 days after transplanting, respectively. Corresponding
    soil-surface values were 12.5%, 14.4% and 11.1%. The dates identify when the fern
    was added.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the labelled fern-nitrogen balance in flooded soil and the
    greenhouse and field rice recoveries.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the six-week labelled mass balance and deep-layer values in Table 5.
  - Verify the fern-derived exchangeable ammonium total in Table 6.
  - Check the sampling and application dates in Tables 7 and 8 and retain all four
    earlier graphs.
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- Unaccounted label is the residual mass balance. The measurements cannot partition
  it among individual loss pathways.
- Greenhouse sampling dates and field application dates refer to different events.
  The two designs give separate recovery estimates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T044746Z-capay-rice-soil-whole-pot-methane
  relationship: follows_up
```
