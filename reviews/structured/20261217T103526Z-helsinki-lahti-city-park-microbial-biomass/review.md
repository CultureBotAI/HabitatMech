# Microbial lipid concentrations across park ages under deciduous trees in Finland

- Review: 20261217T103526Z-helsinki-lahti-city-park-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:31:04.978278Z
- Finished UTC: 2026-12-17T10:35:26.222153Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil beneath deciduous trees had the lowest microbial lipid concentrations among vegetation types in young Finnish parks and the highest in old parks. The comparison uses separately sampled parks.

## Scope And Provenance

Soil in managed urban parks in Helsinki and Lahti, Finland.

Selection: In October 2014 the investigators sampled 41 constructed city parks in Helsinki and Lahti. At each sampling point they pooled three soil cores taken at the canopy edge or in an open lawn.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ac3abe06a990400ff55133a1d1900ed687626825.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial lipids beneath trees in city park soil

evidence: supported. Targets: habitatmech:GOLD.046cccd783.

In October 2014 the investigators sampled 41 constructed city parks in Helsinki and Lahti. At each sampling point they pooled three soil cores taken at the canopy edge or in an open lawn. The cross-sectional survey compared 7–15-year-old, approximately 50-year-old and over-100-year-old parks. Lawn vegetation also extended beneath the tree canopies. Under deciduous trees, the mean total microbial lipid concentration was 271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73 µg/g in old parks (mean ± SD). The corresponding open-lawn means were 460.25 and 473.87 µg/g. The bacterial lipid markers beneath deciduous canopies averaged 116.54 µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation types the deciduous plots ranked lowest in young parks and highest in old parks. The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil under deciduous trees in young parks and 111.03 µg/g in old parks. This chemical marker does not distinguish fungal species.

## Findings

### F1: Finnish park soils provide direct microbial biomass indicators for vegetation and park-age comparisons

minor / open / confirmed; issue key: helsinki-lahti-city-park-microbial-biomass.

In October 2014 the investigators sampled 41 constructed city parks in Helsinki and Lahti. At each sampling point they pooled three soil cores taken at the canopy edge or in an open lawn. The cross-sectional survey compared 7–15-year-old, approximately 50-year-old and over-100-year-old parks. Lawn vegetation also extended beneath the tree canopies. Under deciduous trees, the mean total microbial lipid concentration was 271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73 µg/g in old parks (mean ± SD). The corresponding open-lawn means were 460.25 and 473.87 µg/g. The bacterial lipid markers beneath deciduous canopies averaged 116.54 µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation types the deciduous plots ranked lowest in young parks and highest in old parks. The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil under deciduous trees in young parks and 111.03 µg/g in old parks. This chemical marker does not distinguish fungal species.

## Recommended Actions And Acceptance Checks

### ACT1

Add the stratified field comparisons and the measured denominators.

- Verify the public park sampling frame and age classes.
- Read Table 2 with its row labels, units and uncertainty measure.
- Verify earlier park graphs and the generated habitat.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/city_park.yaml; Native identity and source attestation | supports | In October 2014 the investigators sampled 41 constructed city parks in Helsinki and Lahti. At each sampling point they pooled three soil cores taken at the canopy edge or in an open lawn. |
| E2 | https://doi.org/10.1016/j.soilbio.2017.11.019; Study sites and soil sampling, manuscript lines 198–239 | supports | In October 2014 the investigators sampled 41 constructed city parks in Helsinki and Lahti. At each sampling point they pooled three soil cores taken at the canopy edge or in an open lawn. |
| E3 | https://doi.org/10.1016/j.soilbio.2017.11.019; Study sites, lines 202–229 | supports | The cross-sectional survey compared 7–15-year-old, approximately 50-year-old and over-100-year-old parks. Lawn vegetation also extended beneath the tree canopies. |
| E4 | https://doi.org/10.1016/j.soilbio.2017.11.019; Table 2, total microbial PLFAs and Figure 1 | supports | Under deciduous trees, the mean total microbial lipid concentration was 271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73 µg/g in old parks (mean ± SD). The corresponding open-lawn means were 460.25 and 473.87 µg/g. |
| E5 | https://doi.org/10.1016/j.soilbio.2017.11.019; Table 2, bacterial PLFAs and Results section 3.1 | supports | The bacterial lipid markers beneath deciduous canopies averaged 116.54 µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation types the deciduous plots ranked lowest in young parks and highest in old parks. |
| E6 | https://doi.org/10.1016/j.soilbio.2017.11.019; Table 2, fungal PLFAs and Methods lines 283–287 | supports | The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil under deciduous trees in young parks and 111.03 µg/g in old parks. This chemical marker does not distinguish fungal species. |

## Limits And Additional Notes

- Different parks represent different ages. The survey did not follow the same parks through time.
- The response depends on the combination of vegetation and park age. A single effect of age across all park soils would overstate the evidence.
- Lipid concentrations provide community biomass indicators and do not measure individual taxa or respiration rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T103526Z-helsinki-lahti-city-park-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial lipid concentrations across park ages under deciduous trees in Finland
started_at: '2026-12-17T10:31:04.978278Z'
finished_at: '2026-12-17T10:35:26.222153Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the site selection, original table column headers and
    means, dry-soil unit and model interaction against the authors’ manuscript.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil beneath deciduous trees had the lowest microbial lipid concentrations
  among vegetation types in young Finnish parks and the highest in old parks. The
  comparison uses separately sampled parks.
source:
  git_revision: ac3abe06a990400ff55133a1d1900ed687626825
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: 8fef504e2e75f98e65ace5ef975a4097cc0e214c44457ce49e4bbf2c7009f047
    role: target
  - path: reviews/structured/20261215T132425Z-city-park-turf-hydraulic-conductivity/review.yaml
    sha256: a40c0e32d799d9fc1a9e0c576bc1ef70d1205750fc96561637a67a5ffcdb0bd2
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  label: city park soil
  path: data/habitats/terrestrial/city_park.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
scope:
  description: Soil in managed urban parks in Helsinki and Lahti, Finland.
  selection: In October 2014 the investigators sampled 41 constructed city parks in
    Helsinki and Lahti. At each sampling point they pooled three soil cores taken
    at the canopy edge or in an open lawn.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml
  locator: Native identity and source attestation
  summary: In October 2014 the investigators sampled 41 constructed city parks in
    Helsinki and Lahti. At each sampling point they pooled three soil cores taken
    at the canopy edge or in an open lawn.
  snapshot_sha256: 8fef504e2e75f98e65ace5ef975a4097cc0e214c44457ce49e4bbf2c7009f047
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.11.019
  locator: Study sites and soil sampling, manuscript lines 198–239
  summary: In October 2014 the investigators sampled 41 constructed city parks in
    Helsinki and Lahti. At each sampling point they pooled three soil cores taken
    at the canopy edge or in an open lawn.
  snapshot_sha256: 42597455354f28041840e0b7b85a251b6a4a2c861724dfdb9379ed0588e5d1d8
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.11.019
  locator: Study sites, lines 202–229
  summary: The cross-sectional survey compared 7–15-year-old, approximately 50-year-old
    and over-100-year-old parks. Lawn vegetation also extended beneath the tree canopies.
  snapshot_sha256: 42597455354f28041840e0b7b85a251b6a4a2c861724dfdb9379ed0588e5d1d8
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.11.019
  locator: Table 2, total microbial PLFAs and Figure 1
  summary: Under deciduous trees, the mean total microbial lipid concentration was
    271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73 µg/g in old parks
    (mean ± SD). The corresponding open-lawn means were 460.25 and 473.87 µg/g.
  snapshot_sha256: 42597455354f28041840e0b7b85a251b6a4a2c861724dfdb9379ed0588e5d1d8
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.11.019
  locator: Table 2, bacterial PLFAs and Results section 3.1
  summary: The bacterial lipid markers beneath deciduous canopies averaged 116.54
    µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation
    types the deciduous plots ranked lowest in young parks and highest in old parks.
  snapshot_sha256: 42597455354f28041840e0b7b85a251b6a4a2c861724dfdb9379ed0588e5d1d8
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.11.019
  locator: Table 2, fungal PLFAs and Methods lines 283–287
  summary: The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil
    under deciduous trees in young parks and 111.03 µg/g in old parks. This chemical
    marker does not distinguish fungal species.
  snapshot_sha256: 42597455354f28041840e0b7b85a251b6a4a2c861724dfdb9379ed0588e5d1d8
  accessed_at: '2026-12-17T10:35:26.222153Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/city_park.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/helsinki-lahti-city-park-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/helsinki-lahti-city-park-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/helsinki-lahti-city-park-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial lipids beneath trees in city park soil
  outcome: supported
  summary: In October 2014 the investigators sampled 41 constructed city parks in
    Helsinki and Lahti. At each sampling point they pooled three soil cores taken
    at the canopy edge or in an open lawn. The cross-sectional survey compared 7–15-year-old,
    approximately 50-year-old and over-100-year-old parks. Lawn vegetation also extended
    beneath the tree canopies. Under deciduous trees, the mean total microbial lipid
    concentration was 271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73
    µg/g in old parks (mean ± SD). The corresponding open-lawn means were 460.25 and
    473.87 µg/g. The bacterial lipid markers beneath deciduous canopies averaged 116.54
    µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation
    types the deciduous plots ranked lowest in young parks and highest in old parks.
    The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil under
    deciduous trees in young parks and 111.03 µg/g in old parks. This chemical marker
    does not distinguish fungal species.
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: helsinki-lahti-city-park-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Finnish park soils provide direct microbial biomass indicators for vegetation
    and park-age comparisons
  description: In October 2014 the investigators sampled 41 constructed city parks
    in Helsinki and Lahti. At each sampling point they pooled three soil cores taken
    at the canopy edge or in an open lawn. The cross-sectional survey compared 7–15-year-old,
    approximately 50-year-old and over-100-year-old parks. Lawn vegetation also extended
    beneath the tree canopies. Under deciduous trees, the mean total microbial lipid
    concentration was 271.04 ± 93.78 µg/g dry soil in young parks and 616.97 ± 347.73
    µg/g in old parks (mean ± SD). The corresponding open-lawn means were 460.25 and
    473.87 µg/g. The bacterial lipid markers beneath deciduous canopies averaged 116.54
    µg/g dry soil in young parks and 241.89 µg/g in old parks. Across the vegetation
    types the deciduous plots ranked lowest in young parks and highest in old parks.
    The predominantly fungal lipid marker 18:2ω6 averaged 24.65 µg/g dry soil under
    deciduous trees in young parks and 111.03 µg/g in old parks. This chemical marker
    does not distinguish fungal species.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the stratified field comparisons and the measured denominators.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the public park sampling frame and age classes.
  - Read Table 2 with its row labels, units and uncertainty measure.
  - Verify earlier park graphs and the generated habitat.
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
limitations:
- Different parks represent different ages. The survey did not follow the same parks
  through time.
- The response depends on the combination of vegetation and park age. A single effect
  of age across all park soils would overstate the evidence.
- Lipid concentrations provide community biomass indicators and do not measure individual
  taxa or respiration rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T132425Z-city-park-turf-hydraulic-conductivity
  relationship: The Maple Lakes study measured water conductivity. The Finnish study
    measured microbial lipids in soils beneath trees and lawns.
```
