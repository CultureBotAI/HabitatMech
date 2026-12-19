# Exchangeable nitrogen after spring fire and soil nitrogen mineralization in Cedar Creek oak savanna

- Review: 20261219T134842Z-cedar-creek-oak-savanna-fire-and-soil-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T13:42:58.845519Z
- Finished UTC: 2026-12-19T13:48:42.711905Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Exchangeable ammonium in surface soil and ash increased more under savanna oaks than in grass patches or unburned forest over the 2002 spring fire. Nitrate changes were similar in all three groups. In a separate series of soil-core measurements, net nitrogen mineralization was higher beneath living oaks than in grass patches even though their total soil nitrogen pools did not differ significantly.

## Scope And Provenance

Savanna soil, including ash in postfire surface samples, and adjacent long-unburned forest comparison.

Selection: The native GOLD Environmental &gt; Terrestrial &gt; Soil &gt; Oak savanna category lists nodes 7751 and 7752 with zero frozen member counts. The study independently sampled sandy soil beneath savanna oak and grass patches on the Cedar Creek glacial outwash plain in Minnesota. Long-unburned forest soil is a local comparator.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 382698c4871ca0c637c5fc1a281da018f668268b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.65d0d2b2f2 | data/habitats/terrestrial/oak_savanna.yaml | generated | oak savanna soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |

## Scientific And Domain Assessments

### Exchangeable nitrogen after spring fire and soil nitrogen mineralization in Cedar Creek oak savanna

evidence: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

Exchangeable ammonium in surface soil and ash increased more under savanna oaks than in grass patches or unburned forest over the 2002 spring fire. Nitrate changes were similar in all three groups. In a separate series of soil-core measurements, net nitrogen mineralization was higher beneath living oaks than in grass patches even though their total soil nitrogen pools did not differ significantly.

## Findings

### F1: Cedar Creek soil samples quantify ammonium changes after fire and nitrogen mineralization by patch

minor / open / confirmed; issue key: cedar-creek-oak-savanna-fire-and-soil-nitrogen.

Exchangeable ammonium in surface soil and ash increased more under savanna oaks than in grass patches or unburned forest over the 2002 spring fire. Nitrate changes were similar in all three groups. In a separate series of soil-core measurements, net nitrogen mineralization was higher beneath living oaks than in grass patches even though their total soil nitrogen pools did not differ significantly.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured nitrogen pool changes and field-core mineralization comparisons, retaining the four prior graphs.

- Confirm fire units and within-unit plots and distinguish the earlier transects.
- Check all nitrogen response signs, units, statistical letters and depth intervals against the source.
- Regenerate the target and confirm unchanged native authority and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oak_savanna.yaml; Native identity and source attestation | supports | The native GOLD Environmental &gt; Terrestrial &gt; Soil &gt; Oak savanna category lists nodes 7751 and 7752 with zero frozen member counts. The study independently sampled sandy soil beneath savanna oak and grass patches on the Cedar Creek glacial outwash plain in Minnesota. Long-unburned forest soil is a local comparator. |
| E2 | https://doi.org/10.1007/s10021-006-0004-6; pp. 442–444, Study Site and Sampling Plots and Net N Mineralization | supports | Twelve 5 × 5 m tree plots and twelve grass plots were divided equally between Cedar Creek burn units 103 and 104, each with a long-term frequency of 0.84 fires per year. Six forest plots occupied units 109 and 110, unburned since 1964. Patch type was selected within existing vegetation. These four management units supply the field comparison. |
| E3 | https://doi.org/10.1007/s10021-006-0004-6; pp. 444–446, sampling and Results; p. 448, Table 2 | supports | One day before and one day after the 2002 spring burn, three soil cores per plot and date were pooled by depth. In the 0–5 cm material, including postburn ash, ammonium-N changes in unburned forest, savanna tree and savanna grass were −0.002 ± 0.08, +0.23 ± 0.07 and +0.06 ± 0.02 g N m⁻². Changes in total exchangeable inorganic N were −0.009 ± 0.08, +0.23 ± 0.07 and +0.05 ± 0.02 g N m⁻². Each column had Tukey groups a/b/a (mean ± SE, P &lt; 0.05). The authors separately identified a significant within-group increase in the tree patches. |
| E4 | https://doi.org/10.1007/s10021-006-0004-6; pp. 444–446, sampling and Results; p. 448, Table 2 | supports | Exchangeable nitrate-N changed by −0.007 ± 0.007, −0.0003 ± 0.0003 and −0.008 ± 0.005 g N m⁻² in the 0–5 cm soil of unburned forest, savanna tree and savanna grass plots, respectively (mean ± SE). All three changes shared Tukey group a. The sampled 5–20 cm layer has no separate numerical result in Table 2. |
| E5 | https://doi.org/10.1007/s10021-006-0004-6; pp. 443–444, Net N Mineralization; p. 446, Table 1 | supports | Within burn unit 104, sixteen transects extended from oaks to open grass. The inner and outer three positions on each transect supplied the tree and grass means. Growing-season net N mineralization in 0–15 cm soil was 16.2 ± 3.3 versus 8.9 ± 0.9 mg N m⁻² d⁻¹ in 1995 and 21.2 ± 3.8 versus 9.0 ± 1.1 in 1996 (mean ± SE). The year-specific ANOVAs gave P = 0.05 and P = 0.005. Each core measurement used the difference in extractable ammonium plus nitrate between initial and incubated soil. |
| E6 | https://doi.org/10.1007/s10021-006-0004-6; pp. 443–445, Net N Mineralization; p. 446, Table 1; p. 448, Table 3 | supports | Using the later plot design, growing-season 2002 net N mineralization in 0–15 cm soil averaged 40.5 ± 3.6, 26.1 ± 3.0 and 7.2 ± 1.1 mg N m⁻² d⁻¹ in the unburned forest, savanna tree and savanna grass plots, respectively (Tukey a/b/c). Across May 2002 to May 2003, corresponding annual rates were 7.75 ± 0.55, 3.42 ± 0.35 and 0.88 ± 0.06 g N m⁻² y⁻¹ (a/b/c, mean ± SE). Three cores per plot were pooled per sampling interval. Conversion to area used bulk density estimated from soil carbon. |
| E7 | https://doi.org/10.1007/s10021-006-0004-6; pp. 445 and 447–448, Root and Total Soil N and Table 3 | supports | Total N in the upper 15 cm averaged 105 ± 7, 90 ± 5 and 76 ± 4 g N m⁻² for unburned forest, savanna tree and savanna grass (mean ± SE). Their Tukey groups were a/ab/b. The tree and grass patches shared a group for this pool despite their different net mineralization rates. |

## Limits And Additional Notes

- Two management units at the highest fire frequency and two long-unburned forest units supplied the comparison. Plots within a unit shared its burn history. Tree and grass vegetation were selected within burned units. The contrast includes differences between existing vegetation patches.
- The short-term response is a change in the exchangeable nitrogen pool in the upper 5 cm, including the ash in burned plots. Ash deposition and changes in microbial processing could both contribute. The authors did not measure their individual contributions. The table gives no numerical changes for 5–20 cm.
- The 1995 and 1996 transects were within one burn unit. The 2002 plot study used two burned units and two unburned units. Mineralization is the net change of extractable ammonium plus nitrate in the field cores. Area-based values used estimated bulk density.
- The 2002–2003 annual and 2002 growing-season estimates share field cores and plots. Tree mortality dates came from field surveys. The study also estimated leaching and volatilization by combining other measurements and assumptions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T134842Z-cedar-creek-oak-savanna-fire-and-soil-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Exchangeable nitrogen after spring fire and soil nitrogen mineralization in
  Cedar Creek oak savanna
started_at: '2026-12-19T13:42:58.845519Z'
finished_at: '2026-12-19T13:48:42.711905Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the soil and ash compartments, depth, paired sampling
    dates, field unit hierarchy, endpoint units and among-group post hoc tests in
    the original tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Exchangeable ammonium in surface soil and ash increased more under savanna
  oaks than in grass patches or unburned forest over the 2002 spring fire. Nitrate
  changes were similar in all three groups. In a separate series of soil-core measurements,
  net nitrogen mineralization was higher beneath living oaks than in grass patches
  even though their total soil nitrogen pools did not differ significantly.
source:
  git_revision: 382698c4871ca0c637c5fc1a281da018f668268b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oak_savanna.yaml
    sha256: 29ac0a1adbbd28cbb448bbbfb496739fcd5d2518493727a35e3e36068c0cb42d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T102605Z-majadas-oak-savanna-microbial-nitrogen/review.yaml
    sha256: 92ee389d817e0726d75792f3ea0f24616d3d999de01b93ce26e3ae6307b16077
    role: context
targets:
- target_id: habitatmech:GOLD.65d0d2b2f2
  label: oak savanna soil
  path: data/habitats/terrestrial/oak_savanna.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
scope:
  description: Savanna soil, including ash in postfire surface samples, and adjacent
    long-unburned forest comparison.
  selection: The native GOLD Environmental > Terrestrial > Soil > Oak savanna category
    lists nodes 7751 and 7752 with zero frozen member counts. The study independently
    sampled sandy soil beneath savanna oak and grass patches on the Cedar Creek glacial
    outwash plain in Minnesota. Long-unburned forest soil is a local comparator.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.65d0d2b2f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oak_savanna.yaml
  locator: Native identity and source attestation
  summary: The native GOLD Environmental > Terrestrial > Soil > Oak savanna category
    lists nodes 7751 and 7752 with zero frozen member counts. The study independently
    sampled sandy soil beneath savanna oak and grass patches on the Cedar Creek glacial
    outwash plain in Minnesota. Long-unburned forest soil is a local comparator.
  snapshot_sha256: 29ac0a1adbbd28cbb448bbbfb496739fcd5d2518493727a35e3e36068c0cb42d
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 442–444, Study Site and Sampling Plots and Net N Mineralization
  summary: Twelve 5 × 5 m tree plots and twelve grass plots were divided equally between
    Cedar Creek burn units 103 and 104, each with a long-term frequency of 0.84 fires
    per year. Six forest plots occupied units 109 and 110, unburned since 1964. Patch
    type was selected within existing vegetation. These four management units supply
    the field comparison.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 444–446, sampling and Results; p. 448, Table 2
  summary: One day before and one day after the 2002 spring burn, three soil cores
    per plot and date were pooled by depth. In the 0–5 cm material, including postburn
    ash, ammonium-N changes in unburned forest, savanna tree and savanna grass were
    −0.002 ± 0.08, +0.23 ± 0.07 and +0.06 ± 0.02 g N m⁻². Changes in total exchangeable
    inorganic N were −0.009 ± 0.08, +0.23 ± 0.07 and +0.05 ± 0.02 g N m⁻². Each column
    had Tukey groups a/b/a (mean ± SE, P < 0.05). The authors separately identified
    a significant within-group increase in the tree patches.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 444–446, sampling and Results; p. 448, Table 2
  summary: Exchangeable nitrate-N changed by −0.007 ± 0.007, −0.0003 ± 0.0003 and
    −0.008 ± 0.005 g N m⁻² in the 0–5 cm soil of unburned forest, savanna tree and
    savanna grass plots, respectively (mean ± SE). All three changes shared Tukey
    group a. The sampled 5–20 cm layer has no separate numerical result in Table 2.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 443–444, Net N Mineralization; p. 446, Table 1
  summary: Within burn unit 104, sixteen transects extended from oaks to open grass.
    The inner and outer three positions on each transect supplied the tree and grass
    means. Growing-season net N mineralization in 0–15 cm soil was 16.2 ± 3.3 versus
    8.9 ± 0.9 mg N m⁻² d⁻¹ in 1995 and 21.2 ± 3.8 versus 9.0 ± 1.1 in 1996 (mean ±
    SE). The year-specific ANOVAs gave P = 0.05 and P = 0.005. Each core measurement
    used the difference in extractable ammonium plus nitrate between initial and incubated
    soil.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 443–445, Net N Mineralization; p. 446, Table 1; p. 448, Table 3
  summary: Using the later plot design, growing-season 2002 net N mineralization in
    0–15 cm soil averaged 40.5 ± 3.6, 26.1 ± 3.0 and 7.2 ± 1.1 mg N m⁻² d⁻¹ in the
    unburned forest, savanna tree and savanna grass plots, respectively (Tukey a/b/c).
    Across May 2002 to May 2003, corresponding annual rates were 7.75 ± 0.55, 3.42
    ± 0.35 and 0.88 ± 0.06 g N m⁻² y⁻¹ (a/b/c, mean ± SE). Three cores per plot were
    pooled per sampling interval. Conversion to area used bulk density estimated from
    soil carbon.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0004-6
  locator: pp. 445 and 447–448, Root and Total Soil N and Table 3
  summary: Total N in the upper 15 cm averaged 105 ± 7, 90 ± 5 and 76 ± 4 g N m⁻²
    for unburned forest, savanna tree and savanna grass (mean ± SE). Their Tukey groups
    were a/ab/b. The tree and grass patches shared a group for this pool despite their
    different net mineralization rates.
  snapshot_sha256: 44d6b2437ce9ea2cd213a5e01cf1cba43e77cb6d0f1a2835989e877975a828d3
  accessed_at: '2026-12-19T13:48:42.711905Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oak_savanna.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cedar-creek-oak-savanna-fire-and-soil-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cedar-creek-oak-savanna-fire-and-soil-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cedar-creek-oak-savanna-fire-and-soil-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Exchangeable nitrogen after spring fire and soil nitrogen mineralization
    in Cedar Creek oak savanna
  outcome: supported
  summary: Exchangeable ammonium in surface soil and ash increased more under savanna
    oaks than in grass patches or unburned forest over the 2002 spring fire. Nitrate
    changes were similar in all three groups. In a separate series of soil-core measurements,
    net nitrogen mineralization was higher beneath living oaks than in grass patches
    even though their total soil nitrogen pools did not differ significantly.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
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
  issue_key: cedar-creek-oak-savanna-fire-and-soil-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Cedar Creek soil samples quantify ammonium changes after fire and nitrogen
    mineralization by patch
  description: Exchangeable ammonium in surface soil and ash increased more under
    savanna oaks than in grass patches or unburned forest over the 2002 spring fire.
    Nitrate changes were similar in all three groups. In a separate series of soil-core
    measurements, net nitrogen mineralization was higher beneath living oaks than
    in grass patches even though their total soil nitrogen pools did not differ significantly.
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
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured nitrogen pool changes and field-core mineralization
    comparisons, retaining the four prior graphs.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm fire units and within-unit plots and distinguish the earlier transects.
  - Check all nitrogen response signs, units, statistical letters and depth intervals
    against the source.
  - Regenerate the target and confirm unchanged native authority and previous graphs.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
limitations:
- Two management units at the highest fire frequency and two long-unburned forest
  units supplied the comparison. Plots within a unit shared its burn history. Tree
  and grass vegetation were selected within burned units. The contrast includes differences
  between existing vegetation patches.
- The short-term response is a change in the exchangeable nitrogen pool in the upper
  5 cm, including the ash in burned plots. Ash deposition and changes in microbial
  processing could both contribute. The authors did not measure their individual contributions.
  The table gives no numerical changes for 5–20 cm.
- The 1995 and 1996 transects were within one burn unit. The 2002 plot study used
  two burned units and two unburned units. Mineralization is the net change of extractable
  ammonium plus nitrate in the field cores. Area-based values used estimated bulk
  density.
- The 2002–2003 annual and 2002 growing-season estimates share field cores and plots.
  Tree mortality dates came from field surveys. The study also estimated leaching
  and volatilization by combining other measurements and assumptions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T102605Z-majadas-oak-savanna-microbial-nitrogen
  relationship: follows_up
```
