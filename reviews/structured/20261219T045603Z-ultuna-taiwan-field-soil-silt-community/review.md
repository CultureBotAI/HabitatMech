# Microbial biomass indicators and bacterial communities on silt separated from field soils

- Review: 20261219T045603Z-ultuna-taiwan-field-soil-silt-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:54:47.463035Z
- Finished UTC: 2026-12-19T04:56:03.449497Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Tatajia in Taiwan, sterol concentration and respiration-derived microbial biomass differed among vegetation zones in the 2–53 µm fraction. An independent long-term field trial at Ultuna in Sweden measured bacterial community fingerprints in the 2–63 µm fraction across contrasting management histories.

## Scope And Provenance

Silt separated from measured soil profiles in Sweden and Taiwan with particle bounds and neighboring size-class comparisons retained.

Selection: The exact ENVO definition admits different particle thresholds. The four prior studies include respiration of separated silt under temperature cycles. The independently sampled field materials supply direct biomass-marker and community-profile observations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 55004b10e4938a1a2d86ba52f5736f4c79411714.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000016 | The native validation passed. |
| overlay | passed | True | ENVO:01000016 | The native validation passed. |
| strict | passed | True | ENVO:01000016 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass indicators and bacterial communities on silt separated from field soils

evidence: supported. Targets: ENVO:01000016.

Chiu and colleagues collected nine April 2000 surface-soil composites on one Tatajia landscape, three each in forest, transition and grassland. Each composite combined three points from the upper 0–10 cm O/A material. Table 2 gives 13.5, 3.9 and 1.8 µg ergosterol per gram of the separated 2–53 µm silt. Forest differed from both other zones by the within-column Duncan test at 0.05; transition and grassland shared a letter. The directly measured sterol is a fungal biomass indicator. Table 2 gives no within-cell dispersion. In the same forest, transition and grassland silt, substrate-induced respiration yielded total microbial biomass estimates of 9,280, 2,924 and 1,532 µg per gram, with distinct Duncan letters. Estimated fungal and bacterial components were respectively 3,916/5,364, 1,369/1,555 and 738/794 µg per gram. The fungi-to-bacteria ratios of 0.73, 0.88 and 0.93 all shared the same letters. The biomass partitions depend on the assay response and its conversion; two assay repeats per treatment accompany three field composites per zone. Sessitsch and colleagues sampled 0–20 cm soil in autumn 1998 from seven treatments in one long-term randomized-block field trial at Ultuna. The physically separated 2–63 µm silt yielded representative bacterial fingerprint counts of 14, 10, 19, 18, 16, 15 and 19 fragments in bare fallow, cropped without N fertilizer, calcium nitrate, green manure, animal manure, sewage sludge and peat, respectively. Peaks had to recur in at least two of three replicate profiles. The study reports four field blocks per treatment but does not map each profile to a particular block. Table 1 gives seven, 19 and 17 representative bacterial marker fragments in fine sand, silt and clay from the peat treatment, compared with 10, 10 and 22 in the cropped treatment without nitrogen fertilizer. The three fractions were 63–200, 2–63 and 0.1–2 µm, respectively. Total fragment counts carry neither significance letters nor a per-treatment uncertainty estimate. These are detected fragments within the recovered communities, with no inference of an absolute number of cells or species.

## Findings

### F1: The recovered silt material lacks a field-stratified community composition and biomass comparison

minor / open / confirmed; issue key: ultuna-taiwan-field-soil-silt-community.

At Tatajia in Taiwan, sterol concentration and respiration-derived microbial biomass differed among vegetation zones in the 2–53 µm fraction. An independent long-term field trial at Ultuna in Sweden measured bacterial community fingerprints in the 2–63 µm fraction across contrasting management histories.

## Recommended Actions And Acceptance Checks

### ACT1

Add separately measured microbial biomass indicators and bacterial fingerprint counts in field-derived silt fractions.

- Match each measured set to its field source and explicitly reported silt size interval.
- Separate measured fungal sterol concentration from inferred biomass; preserve shared test letters and assay units.
- Report Swedish fingerprint counts and sampling limits, including the distinct peat size profile and the lack of a formal test on fragment counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/silt.yaml; ENVO silt definition, GOLD mapping and the four prior graphs | supports | The earlier temperature-cycling experiment addresses respiration of silt separated from different field soils. |
| E2 | https://doi.org/10.1016/j.geoderma.2005.01.025; Table 2 ergosterol concentration, forest/transition/grassland 2.0–53 µm rows; §2.2 | supports | Chiu and colleagues collected nine April 2000 surface-soil composites on one Tatajia landscape, three each in forest, transition and grassland. Each composite combined three points from the upper 0–10 cm O/A material. Table 2 gives 13.5, 3.9 and 1.8 µg ergosterol per gram of the separated 2–53 µm silt. Forest differed from both other zones by the within-column Duncan test at 0.05; transition and grassland shared a letter. The directly measured sterol is a fungal biomass indicator. Table 2 gives no within-cell dispersion. |
| E3 | https://doi.org/10.1016/j.geoderma.2005.01.025; Table 2 SIR biomass and fungi/bacteria ratio, 2.0–53 µm rows; §§2.5–2.7 | supports | In the same forest, transition and grassland silt, substrate-induced respiration yielded total microbial biomass estimates of 9,280, 2,924 and 1,532 µg per gram, with distinct Duncan letters. Estimated fungal and bacterial components were respectively 3,916/5,364, 1,369/1,555 and 738/794 µg per gram. The fungi-to-bacteria ratios of 0.73, 0.88 and 0.93 all shared the same letters. The biomass partitions depend on the assay response and its conversion; two assay repeats per treatment accompany three field composites per zone. |
| E4 | PMID:11526026; Table 1, seven 63–2 µm rows, number of terminal restriction fragments; Methods and Results, field and analytical replication | supports | Sessitsch and colleagues sampled 0–20 cm soil in autumn 1998 from seven treatments in one long-term randomized-block field trial at Ultuna. The physically separated 2–63 µm silt yielded representative bacterial fingerprint counts of 14, 10, 19, 18, 16, 15 and 19 fragments in bare fallow, cropped without N fertilizer, calcium nitrate, green manure, animal manure, sewage sludge and peat, respectively. Peaks had to recur in at least two of three replicate profiles. The study reports four field blocks per treatment but does not map each profile to a particular block. |
| E5 | PMID:11526026; Table 1, NoN and peat rows in all three size fractions; Results, representative profiles | supports | Table 1 gives seven, 19 and 17 representative bacterial marker fragments in fine sand, silt and clay from the peat treatment, compared with 10, 10 and 22 in the cropped treatment without nitrogen fertilizer. The three fractions were 63–200, 2–63 and 0.1–2 µm, respectively. Total fragment counts carry neither significance letters nor a per-treatment uncertainty estimate. These are detected fragments within the recovered communities, with no inference of an absolute number of cells or species. |

## Limits And Additional Notes

- These distinct studies used explicitly separated silt and have different upper particle-size bounds. Material of silt-equivalent size may include small aggregates. The results describe the recovered fractions rather than all mineral grains of a particular composition.
- The vegetation zones came from one Taiwanese landscape. Sterol concentration is a measured indicator, while inferred biomass values depend on respiration and conversion assumptions.
- The Ultuna fragment counts are conservative community fingerprints from replicate profiles. The counts have no reported per-treatment significance test. The seven sampled management histories belong to one field experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T045603Z-ultuna-taiwan-field-soil-silt-community
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial biomass indicators and bacterial communities on silt separated from
  field soils
started_at: '2026-12-19T04:54:47.463035Z'
finished_at: '2026-12-19T04:56:03.449497Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two additional readers independently checked the original numerical
    tables and field and laboratory sampling units. The retained Taiwan reading identifies
    direct and conversion-dependent quantities, while the Swedish source retains observed
    and representative counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Tatajia in Taiwan, sterol concentration and respiration-derived microbial
  biomass differed among vegetation zones in the 2–53 µm fraction. An independent
  long-term field trial at Ultuna in Sweden measured bacterial community fingerprints
  in the 2–63 µm fraction across contrasting management histories.
source:
  git_revision: 55004b10e4938a1a2d86ba52f5736f4c79411714
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/silt.yaml
    sha256: a952998a48beaf9bc3da84ecc168ba323828307e87cb3885657a7e4406112542
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T022850Z-duolun-and-beijing-soil-silt-temperature-and-microbial-respiration/review.yaml
    sha256: ff07101cbb2bbafd7b1d2f636e66f0c33d994b5d2b9b487dad6ef263c54dd03e
    role: context
targets:
- target_id: ENVO:01000016
  label: silt
  path: data/habitats/terrestrial/silt.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
scope:
  description: Silt separated from measured soil profiles in Sweden and Taiwan with
    particle bounds and neighboring size-class comparisons retained.
  selection: The exact ENVO definition admits different particle thresholds. The four
    prior studies include respiration of separated silt under temperature cycles.
    The independently sampled field materials supply direct biomass-marker and community-profile
    observations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000016
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/silt.yaml
  locator: ENVO silt definition, GOLD mapping and the four prior graphs
  summary: The earlier temperature-cycling experiment addresses respiration of silt
    separated from different field soils.
  snapshot_sha256: a952998a48beaf9bc3da84ecc168ba323828307e87cb3885657a7e4406112542
  accessed_at: '2026-12-19T04:56:03.449497Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2005.01.025
  locator: Table 2 ergosterol concentration, forest/transition/grassland 2.0–53 µm
    rows; §2.2
  summary: Chiu and colleagues collected nine April 2000 surface-soil composites on
    one Tatajia landscape, three each in forest, transition and grassland. Each composite
    combined three points from the upper 0–10 cm O/A material. Table 2 gives 13.5,
    3.9 and 1.8 µg ergosterol per gram of the separated 2–53 µm silt. Forest differed
    from both other zones by the within-column Duncan test at 0.05; transition and
    grassland shared a letter. The directly measured sterol is a fungal biomass indicator.
    Table 2 gives no within-cell dispersion.
  snapshot_sha256: 87d8e7fa374ba11683b52543e5c1f8f49a0a2d933a32c335db94b78ea49f7c95
  accessed_at: '2026-12-19T04:56:03.449497Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2005.01.025
  locator: Table 2 SIR biomass and fungi/bacteria ratio, 2.0–53 µm rows; §§2.5–2.7
  summary: In the same forest, transition and grassland silt, substrate-induced respiration
    yielded total microbial biomass estimates of 9,280, 2,924 and 1,532 µg per gram,
    with distinct Duncan letters. Estimated fungal and bacterial components were respectively
    3,916/5,364, 1,369/1,555 and 738/794 µg per gram. The fungi-to-bacteria ratios
    of 0.73, 0.88 and 0.93 all shared the same letters. The biomass partitions depend
    on the assay response and its conversion; two assay repeats per treatment accompany
    three field composites per zone.
  snapshot_sha256: 87d8e7fa374ba11683b52543e5c1f8f49a0a2d933a32c335db94b78ea49f7c95
  accessed_at: '2026-12-19T04:56:03.449497Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:11526026
  locator: Table 1, seven 63–2 µm rows, number of terminal restriction fragments;
    Methods and Results, field and analytical replication
  summary: Sessitsch and colleagues sampled 0–20 cm soil in autumn 1998 from seven
    treatments in one long-term randomized-block field trial at Ultuna. The physically
    separated 2–63 µm silt yielded representative bacterial fingerprint counts of
    14, 10, 19, 18, 16, 15 and 19 fragments in bare fallow, cropped without N fertilizer,
    calcium nitrate, green manure, animal manure, sewage sludge and peat, respectively.
    Peaks had to recur in at least two of three replicate profiles. The study reports
    four field blocks per treatment but does not map each profile to a particular
    block.
  snapshot_sha256: 37b6d5f3614b0136d30b5624f064bbc26b41de445ac346d458fc7f1ddd224377
  accessed_at: '2026-12-19T04:56:03.449497Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:11526026
  locator: Table 1, NoN and peat rows in all three size fractions; Results, representative
    profiles
  summary: Table 1 gives seven, 19 and 17 representative bacterial marker fragments
    in fine sand, silt and clay from the peat treatment, compared with 10, 10 and
    22 in the cropped treatment without nitrogen fertilizer. The three fractions were
    63–200, 2–63 and 0.1–2 µm, respectively. Total fragment counts carry neither significance
    letters nor a per-treatment uncertainty estimate. These are detected fragments
    within the recovered communities, with no inference of an absolute number of cells
    or species.
  snapshot_sha256: 37b6d5f3614b0136d30b5624f064bbc26b41de445ac346d458fc7f1ddd224377
  accessed_at: '2026-12-19T04:56:03.449497Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-taiwan-field-soil-silt-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-taiwan-field-soil-silt-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-taiwan-field-soil-silt-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass indicators and bacterial communities on silt separated
    from field soils
  outcome: supported
  summary: Chiu and colleagues collected nine April 2000 surface-soil composites on
    one Tatajia landscape, three each in forest, transition and grassland. Each composite
    combined three points from the upper 0–10 cm O/A material. Table 2 gives 13.5,
    3.9 and 1.8 µg ergosterol per gram of the separated 2–53 µm silt. Forest differed
    from both other zones by the within-column Duncan test at 0.05; transition and
    grassland shared a letter. The directly measured sterol is a fungal biomass indicator.
    Table 2 gives no within-cell dispersion. In the same forest, transition and grassland
    silt, substrate-induced respiration yielded total microbial biomass estimates
    of 9,280, 2,924 and 1,532 µg per gram, with distinct Duncan letters. Estimated
    fungal and bacterial components were respectively 3,916/5,364, 1,369/1,555 and
    738/794 µg per gram. The fungi-to-bacteria ratios of 0.73, 0.88 and 0.93 all shared
    the same letters. The biomass partitions depend on the assay response and its
    conversion; two assay repeats per treatment accompany three field composites per
    zone. Sessitsch and colleagues sampled 0–20 cm soil in autumn 1998 from seven
    treatments in one long-term randomized-block field trial at Ultuna. The physically
    separated 2–63 µm silt yielded representative bacterial fingerprint counts of
    14, 10, 19, 18, 16, 15 and 19 fragments in bare fallow, cropped without N fertilizer,
    calcium nitrate, green manure, animal manure, sewage sludge and peat, respectively.
    Peaks had to recur in at least two of three replicate profiles. The study reports
    four field blocks per treatment but does not map each profile to a particular
    block. Table 1 gives seven, 19 and 17 representative bacterial marker fragments
    in fine sand, silt and clay from the peat treatment, compared with 10, 10 and
    22 in the cropped treatment without nitrogen fertilizer. The three fractions were
    63–200, 2–63 and 0.1–2 µm, respectively. Total fragment counts carry neither significance
    letters nor a per-treatment uncertainty estimate. These are detected fragments
    within the recovered communities, with no inference of an absolute number of cells
    or species.
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: ultuna-taiwan-field-soil-silt-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The recovered silt material lacks a field-stratified community composition
    and biomass comparison
  description: At Tatajia in Taiwan, sterol concentration and respiration-derived
    microbial biomass differed among vegetation zones in the 2–53 µm fraction. An
    independent long-term field trial at Ultuna in Sweden measured bacterial community
    fingerprints in the 2–63 µm fraction across contrasting management histories.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add separately measured microbial biomass indicators and bacterial
    fingerprint counts in field-derived silt fractions.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each measured set to its field source and explicitly reported silt size
    interval.
  - Separate measured fungal sterol concentration from inferred biomass; preserve
    shared test letters and assay units.
  - Report Swedish fingerprint counts and sampling limits, including the distinct
    peat size profile and the lack of a formal test on fragment counts.
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
limitations:
- These distinct studies used explicitly separated silt and have different upper particle-size
  bounds. Material of silt-equivalent size may include small aggregates. The results
  describe the recovered fractions rather than all mineral grains of a particular
  composition.
- The vegetation zones came from one Taiwanese landscape. Sterol concentration is
  a measured indicator, while inferred biomass values depend on respiration and conversion
  assumptions.
- The Ultuna fragment counts are conservative community fingerprints from replicate
  profiles. The counts have no reported per-treatment significance test. The seven
  sampled management histories belong to one field experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T022850Z-duolun-and-beijing-soil-silt-temperature-and-microbial-respiration
  relationship: follows_up
```
