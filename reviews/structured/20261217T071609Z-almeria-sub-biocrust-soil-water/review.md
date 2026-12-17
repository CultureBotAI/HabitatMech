# Crust removal reduced shallow soil water content during drying at two Spanish dryland sites

- Review: 20261217T071609Z-almeria-sub-biocrust-soil-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:14:15.104426Z
- Finished UTC: 2026-12-17T07:16:09.006055Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Removing the surface crust reduced mean water content at 3 cm during two months of drying in paired plots at both field sites. A separate crust-stage comparison measured the water-holding capacity of the soil immediately beneath the crust.

## Scope And Provenance

Near-surface water content and drying in field soil beneath well-developed cyanobacterial crusts at El Cautivo and Las Amoladeras.

Selection: Both sites are semiarid. The field trial measured soil water at 3 cm beneath the crust. A separate sampling of the 0.5–1.5 cm layer documented available water capacity immediately below the crust.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5edeaf0db7f39d3740070b42882bf601470de38a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.10fdf7ff5a | data/habitats/terrestrial/sub_biocrust.yaml | generated | sub-biocrust soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |

## Scientific And Domain Assessments

### Direct field response of shallow sub-biocrust soil water to removal of the overlying crust

evidence: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

At each of two sites in Almería, Spain, the authors selected three areas bearing well-developed cyanobacterial crust. Each area supplied a pair of plots. One kept its crust and the other had the crust scraped off. Probes measured the underlying soil at 3 cm. During the drying period from 28 September to 28 November following 20 mm of rain, mean volumetric water content at 3 cm was 7.9% under intact crust and 5.1% after scraping at El Cautivo. At Las Amoladeras the corresponding values were 11.9% and 8.2%. Over the same period, the decrease from maximum to minimum water content at 3 cm was 83% of the maximum under intact crust and 94% after removal at El Cautivo. At Las Amoladeras the respective losses were 59% and 83%. In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below the surface held 21.8% available water beneath well-developed crust and 15.7% beneath incipient crust. This comparison used naturally occurring crust stages.

## Findings

### F1: A paired field comparison measured greater drying after removal of cyanobacterial crust

minor / open / confirmed; issue key: almeria-sub-biocrust-soil-water.

At each of two sites in Almería, Spain, the authors selected three areas bearing well-developed cyanobacterial crust. Each area supplied a pair of plots. One kept its crust and the other had the crust scraped off. Probes measured the underlying soil at 3 cm. During the drying period from 28 September to 28 November following 20 mm of rain, mean volumetric water content at 3 cm was 7.9% under intact crust and 5.1% after scraping at El Cautivo. At Las Amoladeras the corresponding values were 11.9% and 8.2%. Over the same period, the decrease from maximum to minimum water content at 3 cm was 83% of the maximum under intact crust and 94% after removal at El Cautivo. At Las Amoladeras the respective losses were 59% and 83%. In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below the surface held 21.8% available water beneath well-developed crust and 15.7% beneath incipient crust. This comparison used naturally occurring crust stages.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired removal trial and distinguish the naturally occurring stage comparison from the manipulation.

- Verify the Table 3 rows at 3 cm for each soil texture.
- Verify that available water capacity was measured in the 0.5–1.5 cm layer and that crust development was observed.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sub_biocrust.yaml; Native identity and source attestation | supports | Both sites are semiarid. The field trial measured soil water at 3 cm beneath the crust. A separate sampling of the 0.5–1.5 cm layer documented available water capacity immediately below the crust. |
| E2 | https://doi.org/10.3390/w12030720; Sections 2.1 and 2.3, paired field plots | supports | At each of two sites in Almería, Spain, the authors selected three areas bearing well-developed cyanobacterial crust. Each area supplied a pair of plots. One kept its crust and the other had the crust scraped off. Probes measured the underlying soil at 3 cm. |
| E3 | https://doi.org/10.3390/w12030720; Table 3, soil water content at 3 cm | supports | During the drying period from 28 September to 28 November following 20 mm of rain, mean volumetric water content at 3 cm was 7.9% under intact crust and 5.1% after scraping at El Cautivo. At Las Amoladeras the corresponding values were 11.9% and 8.2%. |
| E4 | https://doi.org/10.3390/w12030720; Table 3, relative soil water loss at 3 cm | supports | Over the same period, the decrease from maximum to minimum water content at 3 cm was 83% of the maximum under intact crust and 94% after removal at El Cautivo. At Las Amoladeras the respective losses were 59% and 83%. |
| E5 | https://doi.org/10.3390/w12030720; Sections 2.2 and 3, Table 1, El Cautivo soil water capacity | supports | In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below the surface held 21.8% available water beneath well-developed crust and 15.7% beneath incipient crust. This comparison used naturally occurring crust stages. |

## Limits And Additional Notes

- Each site contained three pairs. The reported percentages describe the drying period following one rainfall event.
- The two textures belong to different sites. The field comparison does not isolate texture as a cause.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T071609Z-almeria-sub-biocrust-soil-water
kind: record
repository: CultureBotAI/HabitatMech
title: Crust removal reduced shallow soil water content during drying at two Spanish
  dryland sites
started_at: '2026-12-17T07:14:15.104426Z'
finished_at: '2026-12-17T07:16:09.006055Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the underlying layer against the GOLD record and verified
    the probe depth, texture, paired plots, unit, site order and treatment columns
    in the published tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Removing the surface crust reduced mean water content at 3 cm during two
  months of drying in paired plots at both field sites. A separate crust-stage comparison
  measured the water-holding capacity of the soil immediately beneath the crust.
source:
  git_revision: 5edeaf0db7f39d3740070b42882bf601470de38a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sub_biocrust.yaml
    sha256: be3025cc254432bab04247fa0970a0c41e570b44f3484525c8327d936cf085ac
    role: target
  - path: reviews/structured/20261215T215356Z-moab-sub-biocrust-soil/review.yaml
    sha256: 9c9ffd0dd6cf178f8035d31ea2f08734b975746cb15ae1ea44a46428b2dc0528
    role: context
targets:
- target_id: habitatmech:GOLD.10fdf7ff5a
  label: sub-biocrust soil
  path: data/habitats/terrestrial/sub_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Near-surface water content and drying in field soil beneath well-developed
    cyanobacterial crusts at El Cautivo and Las Amoladeras.
  selection: Both sites are semiarid. The field trial measured soil water at 3 cm
    beneath the crust. A separate sampling of the 0.5–1.5 cm layer documented available
    water capacity immediately below the crust.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.10fdf7ff5a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sub_biocrust.yaml
  locator: Native identity and source attestation
  summary: Both sites are semiarid. The field trial measured soil water at 3 cm beneath
    the crust. A separate sampling of the 0.5–1.5 cm layer documented available water
    capacity immediately below the crust.
  snapshot_sha256: be3025cc254432bab04247fa0970a0c41e570b44f3484525c8327d936cf085ac
  accessed_at: '2026-12-17T07:16:09.006055Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w12030720
  locator: Sections 2.1 and 2.3, paired field plots
  summary: At each of two sites in Almería, Spain, the authors selected three areas
    bearing well-developed cyanobacterial crust. Each area supplied a pair of plots.
    One kept its crust and the other had the crust scraped off. Probes measured the
    underlying soil at 3 cm.
  snapshot_sha256: 13d71a7f6e0bce04e8b2568b03224da1dfd183a2d70b6b3f4101ec26c4863678
  accessed_at: '2026-12-17T07:16:09.006055Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/w12030720
  locator: Table 3, soil water content at 3 cm
  summary: During the drying period from 28 September to 28 November following 20
    mm of rain, mean volumetric water content at 3 cm was 7.9% under intact crust
    and 5.1% after scraping at El Cautivo. At Las Amoladeras the corresponding values
    were 11.9% and 8.2%.
  snapshot_sha256: 13d71a7f6e0bce04e8b2568b03224da1dfd183a2d70b6b3f4101ec26c4863678
  accessed_at: '2026-12-17T07:16:09.006055Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/w12030720
  locator: Table 3, relative soil water loss at 3 cm
  summary: Over the same period, the decrease from maximum to minimum water content
    at 3 cm was 83% of the maximum under intact crust and 94% after removal at El
    Cautivo. At Las Amoladeras the respective losses were 59% and 83%.
  snapshot_sha256: 13d71a7f6e0bce04e8b2568b03224da1dfd183a2d70b6b3f4101ec26c4863678
  accessed_at: '2026-12-17T07:16:09.006055Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/w12030720
  locator: Sections 2.2 and 3, Table 1, El Cautivo soil water capacity
  summary: In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below the
    surface held 21.8% available water beneath well-developed crust and 15.7% beneath
    incipient crust. This comparison used naturally occurring crust stages.
  snapshot_sha256: 13d71a7f6e0bce04e8b2568b03224da1dfd183a2d70b6b3f4101ec26c4863678
  accessed_at: '2026-12-17T07:16:09.006055Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sub_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/almeria-sub-biocrust-soil-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/almeria-sub-biocrust-soil-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/almeria-sub-biocrust-soil-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct field response of shallow sub-biocrust soil water to removal of the
    overlying crust
  outcome: supported
  summary: At each of two sites in Almería, Spain, the authors selected three areas
    bearing well-developed cyanobacterial crust. Each area supplied a pair of plots.
    One kept its crust and the other had the crust scraped off. Probes measured the
    underlying soil at 3 cm. During the drying period from 28 September to 28 November
    following 20 mm of rain, mean volumetric water content at 3 cm was 7.9% under
    intact crust and 5.1% after scraping at El Cautivo. At Las Amoladeras the corresponding
    values were 11.9% and 8.2%. Over the same period, the decrease from maximum to
    minimum water content at 3 cm was 83% of the maximum under intact crust and 94%
    after removal at El Cautivo. At Las Amoladeras the respective losses were 59%
    and 83%. In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below
    the surface held 21.8% available water beneath well-developed crust and 15.7%
    beneath incipient crust. This comparison used naturally occurring crust stages.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: almeria-sub-biocrust-soil-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A paired field comparison measured greater drying after removal of cyanobacterial
    crust
  description: At each of two sites in Almería, Spain, the authors selected three
    areas bearing well-developed cyanobacterial crust. Each area supplied a pair of
    plots. One kept its crust and the other had the crust scraped off. Probes measured
    the underlying soil at 3 cm. During the drying period from 28 September to 28
    November following 20 mm of rain, mean volumetric water content at 3 cm was 7.9%
    under intact crust and 5.1% after scraping at El Cautivo. At Las Amoladeras the
    corresponding values were 11.9% and 8.2%. Over the same period, the decrease from
    maximum to minimum water content at 3 cm was 83% of the maximum under intact crust
    and 94% after removal at El Cautivo. At Las Amoladeras the respective losses were
    59% and 83%. In a separate comparison at El Cautivo, soil sampled 0.5–1.5 cm below
    the surface held 21.8% available water beneath well-developed crust and 15.7%
    beneath incipient crust. This comparison used naturally occurring crust stages.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired removal trial and distinguish the naturally occurring
    stage comparison from the manipulation.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the Table 3 rows at 3 cm for each soil texture.
  - Verify that available water capacity was measured in the 0.5–1.5 cm layer and
    that crust development was observed.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
limitations:
- Each site contained three pairs. The reported percentages describe the drying period
  following one rainfall event.
- The two textures belong to different sites. The field comparison does not isolate
  texture as a cause.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T215356Z-moab-sub-biocrust-soil
  relationship: The Moab study characterized naturally occurring nutrient and respiration
    differences. The Almería study tested how removing the cover changed the water
    content of the soil beneath it.
```
