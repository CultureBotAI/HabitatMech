# Field soil-moisture responses to warming and CO₂ enrichment at Jasper Ridge Biological Preserve

- Review: 20261216T074003Z-jasper-ridge-reserve-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:38:32.746723Z
- Finished UTC: 2026-12-16T07:40:03.771796Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across the two years, warming increased mean spring volumetric soil moisture by 1.1 percentage points. The annual warming tests gave P = 0.016 in 1999 and P = 0.065 in 2000. Across the two years, elevated atmospheric CO₂ increased mean spring volumetric soil moisture by 1.6 percentage points. The annual CO₂ tests gave P = 0.011 in 1999 and P = 0.004 in 2000.

## Scope And Provenance

Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge Biological Preserve, California. Beginning in November 1998, 32 circular field plots received the four combinations of warming and atmospheric CO₂ enrichment, with eight plots per combination.

Selection: The exact GOLD 5616 category denotes soil within a nature reserve and has zero frozen organism, study and BioSample assertions. Stanford identifies Jasper Ridge as a biological preserve. The field plots provide an independent example of this material. The study did not test the effect of reserve designation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.576e16fca0 | data/habitats/terrestrial/nature_reserve_soil.yaml | generated | nature reserve soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |

## Scientific And Domain Assessments

### Two field climate treatments and volumetric moisture in preserve soil

evidence: supported. Targets: habitatmech:GOLD.576e16fca0.

Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge Biological Preserve, California. Beginning in November 1998, 32 circular field plots received the four combinations of warming and atmospheric CO₂ enrichment, with eight plots per combination. Time-domain reflectometry measured volumetric soil water content in the upper 15 cm approximately weekly. Figure 1 averages January–July readings at 20 dates in 1999 and 15 in 2000. The positive spring response was observed from mid-March to early July. The combined treatment increased soil moisture by 2.7 percentage points, about 15% above baseline. The Results print ±0.95, ±1.0 and ±1.1 for the warming, CO₂ and combined increases, respectively, without defining the uncertainty statistic.

## Findings

### F1: Nature reserve soil has laboratory evidence and lacks the measured Jasper Ridge field response

minor / open / confirmed; issue key: jasper-ridge-reserve-soil-warming.

The resolved 82-owner follow-up F16 accepted the earlier Qiao laboratory work. This finding addresses separate, directly measured field responses to climate treatments in another reserve. Across the two years, warming increased mean spring volumetric soil moisture by 1.1 percentage points. The annual warming tests gave P = 0.016 in 1999 and P = 0.065 in 2000. Across the two years, elevated atmospheric CO₂ increased mean spring volumetric soil moisture by 1.6 percentage points. The annual CO₂ tests gave P = 0.011 in 1999 and P = 0.004 in 2000.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Jasper Ridge field warming and atmospheric CO₂ comparisons with measured 0–15 cm soil water content.

- Bind the four treatment combinations and the eight independent plots per combination to the original Methods.
- Verify both mean increments, the annual repeated-measures P values and the soil depth against the original source.
- Preserve the earlier laboratory graph, prior curation events, native identity and stable paths. Inspect the actual forced canary against the reviewed projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/nature_reserve_soil.yaml; Generated record, material definition, GOLD 5616 attestation and Qiao graph | supports | The earlier study examined glucose additions to prepared mineral soil from Ailaoshan. Jasper Ridge supplies a separate field intervention. |
| E2 | GOLD ecosystem 5616; Exact native habitat and curated input rows | supports | The exact GOLD 5616 category denotes soil within a nature reserve and has zero frozen organism, study and BioSample assertions. Stanford identifies Jasper Ridge as a biological preserve. The field plots provide an independent example of this material. The study did not test the effect of reserve designation. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Finding F16 and the accepted laboratory graph in the 82-owner follow-up | supports | The resolved 82-owner follow-up F16 accepted the earlier Qiao laboratory work. This finding addresses separate, directly measured field responses to climate treatments in another reserve. |
| E4 | https://jrbp.stanford.edu/about/about-preserve; Stanford University, About the Preserve | supports | Stanford identifies the field site as a biological preserve. |
| E5 | https://pmc.ncbi.nlm.nih.gov/articles/PMC187878/; Zavaleta et al. (2003), Methods and Results, pp. 9892–9893 | supports | Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge Biological Preserve, California. Beginning in November 1998, 32 circular field plots received the four combinations of warming and atmospheric CO₂ enrichment, with eight plots per combination. Time-domain reflectometry measured volumetric soil water content in the upper 15 cm approximately weekly. Figure 1 averages January–July readings at 20 dates in 1999 and 15 in 2000. The positive spring response was observed from mid-March to early July. |
| E6 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a6e1/187878/972aa6ac42b7/pq1732012001.jpg; Figure 1 with the original article caption and Results | supports | For both 1999 and 2000 the treatment means lie above control. Across the two years, warming increased mean spring volumetric soil moisture by 1.1 percentage points. The annual warming tests gave P = 0.016 in 1999 and P = 0.065 in 2000. Across the two years, elevated atmospheric CO₂ increased mean spring volumetric soil moisture by 1.6 percentage points. The annual CO₂ tests gave P = 0.011 in 1999 and P = 0.004 in 2000. |

## Limits And Additional Notes

- The two years and repeated dates belong to the same plots. The experiment measured soil moisture. The authors proposed lower transpiration during earlier senescence as an explanation; the moisture comparison did not directly measure transpiration.
- The original does not identify an uncertainty statistic for the prose increments. A common site and plot cohort underlie both treatment comparisons.
- The exact GOLD 5616 category denotes soil within a nature reserve and has zero frozen organism, study and BioSample assertions. Stanford identifies Jasper Ridge as a biological preserve. The field plots provide an independent example of this material. The study did not test the effect of reserve designation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T074003Z-jasper-ridge-reserve-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil-moisture responses to warming and CO₂ enrichment at Jasper Ridge
  Biological Preserve
started_at: '2026-12-16T07:38:32.746723Z'
finished_at: '2026-12-16T07:40:03.771796Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator examined the original experimental methods, results,
    published Figure 1 and preserve identity. An independent reader checked the factorial
    design, results and timing.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across the two years, warming increased mean spring volumetric soil moisture
  by 1.1 percentage points. The annual warming tests gave P = 0.016 in 1999 and P
  = 0.065 in 2000. Across the two years, elevated atmospheric CO₂ increased mean spring
  volumetric soil moisture by 1.6 percentage points. The annual CO₂ tests gave P =
  0.011 in 1999 and P = 0.004 in 2000.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/nature_reserve_soil.yaml
    sha256: 2a1ac418bcf69bc2bd57e4fa2714dc91c662d6a3c83cc3f386977096e8d2b153
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T150530Z-reserve-garden-shrubland-soil-experiments/review.yaml
    sha256: ac2cd218eb4863e272196dd1ff5045a33dc9f22a83af633d1cca8e00bdd3182b
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.576e16fca0
  label: nature reserve soil
  path: data/habitats/terrestrial/nature_reserve_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
scope:
  description: Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge
    Biological Preserve, California. Beginning in November 1998, 32 circular field
    plots received the four combinations of warming and atmospheric CO₂ enrichment,
    with eight plots per combination.
  selection: The exact GOLD 5616 category denotes soil within a nature reserve and
    has zero frozen organism, study and BioSample assertions. Stanford identifies
    Jasper Ridge as a biological preserve. The field plots provide an independent
    example of this material. The study did not test the effect of reserve designation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.576e16fca0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/nature_reserve_soil.yaml
  locator: Generated record, material definition, GOLD 5616 attestation and Qiao graph
  summary: The earlier study examined glucose additions to prepared mineral soil from
    Ailaoshan. Jasper Ridge supplies a separate field intervention.
  snapshot_sha256: 2a1ac418bcf69bc2bd57e4fa2714dc91c662d6a3c83cc3f386977096e8d2b153
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD ecosystem 5616
  locator: Exact native habitat and curated input rows
  summary: The exact GOLD 5616 category denotes soil within a nature reserve and has
    zero frozen organism, study and BioSample assertions. Stanford identifies Jasper
    Ridge as a biological preserve. The field plots provide an independent example
    of this material. The study did not test the effect of reserve designation.
  snapshot_sha256: e025e64a0a32d0058170c8e3e1a8a5a6f33498deb23b73e3d52eeecc6e1ea9b8
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Finding F16 and the accepted laboratory graph in the 82-owner follow-up
  summary: The resolved 82-owner follow-up F16 accepted the earlier Qiao laboratory
    work. This finding addresses separate, directly measured field responses to climate
    treatments in another reserve.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://jrbp.stanford.edu/about/about-preserve
  locator: Stanford University, About the Preserve
  summary: Stanford identifies the field site as a biological preserve.
  snapshot_sha256: e28409c7fc0e04d243cf909ad0bafae43687db29c36fd872448c6d0da568ba7f
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC187878/
  locator: Zavaleta et al. (2003), Methods and Results, pp. 9892–9893
  summary: Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge Biological
    Preserve, California. Beginning in November 1998, 32 circular field plots received
    the four combinations of warming and atmospheric CO₂ enrichment, with eight plots
    per combination. Time-domain reflectometry measured volumetric soil water content
    in the upper 15 cm approximately weekly. Figure 1 averages January–July readings
    at 20 dates in 1999 and 15 in 2000. The positive spring response was observed
    from mid-March to early July.
  snapshot_sha256: 12d42f47975eb9187fe7d8c50c13db73d905b1605970185f76ce811c8674fb80
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a6e1/187878/972aa6ac42b7/pq1732012001.jpg
  locator: Figure 1 with the original article caption and Results
  summary: For both 1999 and 2000 the treatment means lie above control. Across the
    two years, warming increased mean spring volumetric soil moisture by 1.1 percentage
    points. The annual warming tests gave P = 0.016 in 1999 and P = 0.065 in 2000.
    Across the two years, elevated atmospheric CO₂ increased mean spring volumetric
    soil moisture by 1.6 percentage points. The annual CO₂ tests gave P = 0.011 in
    1999 and P = 0.004 in 2000.
  snapshot_sha256: bea5e336bdaffff1f4e2470c40fb451aca392ded8a27d994ffcd42d2588304f6
  accessed_at: '2026-12-16T07:40:03.771796Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/nature_reserve_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jasper-ridge-reserve-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jasper-ridge-reserve-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jasper-ridge-reserve-soil-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Two field climate treatments and volumetric moisture in preserve soil
  outcome: supported
  summary: Zavaleta et al. (2003) studied annual grassland soil in Jasper Ridge Biological
    Preserve, California. Beginning in November 1998, 32 circular field plots received
    the four combinations of warming and atmospheric CO₂ enrichment, with eight plots
    per combination. Time-domain reflectometry measured volumetric soil water content
    in the upper 15 cm approximately weekly. Figure 1 averages January–July readings
    at 20 dates in 1999 and 15 in 2000. The positive spring response was observed
    from mid-March to early July. The combined treatment increased soil moisture by
    2.7 percentage points, about 15% above baseline. The Results print ±0.95, ±1.0
    and ±1.1 for the warming, CO₂ and combined increases, respectively, without defining
    the uncertainty statistic.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: jasper-ridge-reserve-soil-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Nature reserve soil has laboratory evidence and lacks the measured Jasper
    Ridge field response
  description: The resolved 82-owner follow-up F16 accepted the earlier Qiao laboratory
    work. This finding addresses separate, directly measured field responses to climate
    treatments in another reserve. Across the two years, warming increased mean spring
    volumetric soil moisture by 1.1 percentage points. The annual warming tests gave
    P = 0.016 in 1999 and P = 0.065 in 2000. Across the two years, elevated atmospheric
    CO₂ increased mean spring volumetric soil moisture by 1.6 percentage points. The
    annual CO₂ tests gave P = 0.011 in 1999 and P = 0.004 in 2000.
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
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Jasper Ridge field warming and atmospheric CO₂ comparisons
    with measured 0–15 cm soil water content.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind the four treatment combinations and the eight independent plots per combination
    to the original Methods.
  - Verify both mean increments, the annual repeated-measures P values and the soil
    depth against the original source.
  - Preserve the earlier laboratory graph, prior curation events, native identity
    and stable paths. Inspect the actual forced canary against the reviewed projection.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
limitations:
- The two years and repeated dates belong to the same plots. The experiment measured
  soil moisture. The authors proposed lower transpiration during earlier senescence
  as an explanation; the moisture comparison did not directly measure transpiration.
- The original does not identify an uncertainty statistic for the prose increments.
  A common site and plot cohort underlie both treatment comparisons.
- The exact GOLD 5616 category denotes soil within a nature reserve and has zero frozen
  organism, study and BioSample assertions. Stanford identifies Jasper Ridge as a
  biological preserve. The field plots provide an independent example of this material.
  The study did not test the effect of reserve designation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The resolved 82-owner follow-up F16 accepted the earlier Qiao laboratory
    work. This finding addresses separate, directly measured field responses to climate
    treatments in another reserve.
```
