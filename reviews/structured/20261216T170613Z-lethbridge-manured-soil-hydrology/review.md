# Shallow soil water and infiltration after long-term cattle-manure addition at Lethbridge

- Review: 20261216T170613Z-lethbridge-manured-soil-hydrology
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:04:57.922675Z
- Finished UTC: 2026-12-16T17:06:13.695932Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Long-term cattle-manure additions at Lethbridge increased summer water content in shallow clay loam. The largest ponded-infiltration responses occurred at specific application rates and differed between the dryland and irrigated experiments.

## Scope And Provenance

Surface and shallow soil from dryland and irrigated clay-loam plots amended with beef cattle manure for 24 years at Lethbridge.

Selection: The field plots received measured amounts of cattle manure annually. They supply a direct example of the native soil material. The two existing graphs describe distinct experiments in Switzerland and Britain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7c2347f7d30859a63f093b6b855012076dae0946.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f4b3e65e7c | data/habitats/terrestrial/manure_fertilized.yaml | generated | manure-fertilized soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |

## Scientific And Domain Assessments

### Effects of long-term cattle manure on shallow soil water and infiltration

evidence: supported. Targets: habitatmech:GOLD.f4b3e65e7c.

Miller, Sweetland and Chang studied clay loam after 24 years of annual autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha. Their companion physical-soil report identifies the trial at Lethbridge, Alberta. Across the summer measurements in 1997 and 1998, the authors report 10–22% higher field soil water content under manure treatment for the 0–5 and 10–15 cm samples. The abstract gives a range across the reported measurements. Relative to the control, ponded infiltration increased by more than 200% at 90 Mg/ha on dryland in 1998. In the irrigated plots in 1997, that increase occurred at 120 Mg/ha and above. Near the soil surface (1 cm), field-saturated hydraulic conductivity rose by 76–128% in the reported 1998 dryland and 1997 irrigated comparisons. Manure rate had little or no effect on unsaturated conductivity measured at four matric potentials between −0.3 and −1.0 kPa in those two years.

## Findings

### F1: The Lethbridge field trial supports year- and treatment-specific hydraulic responses

minor / open / confirmed; issue key: lethbridge-manured-soil-hydrology.

Miller, Sweetland and Chang studied clay loam after 24 years of annual autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha. Their companion physical-soil report identifies the trial at Lethbridge, Alberta. Across the summer measurements in 1997 and 1998, the authors report 10–22% higher field soil water content under manure treatment for the 0–5 and 10–15 cm samples. The abstract gives a range across the reported measurements. Relative to the control, ponded infiltration increased by more than 200% at 90 Mg/ha on dryland in 1998. In the irrigated plots in 1997, that increase occurred at 120 Mg/ha and above. Near the soil surface (1 cm), field-saturated hydraulic conductivity rose by 76–128% in the reported 1998 dryland and 1997 irrigated comparisons. Manure rate had little or no effect on unsaturated conductivity measured at four matric potentials between −0.3 and −1.0 kPa in those two years.

## Recommended Actions And Acceptance Checks

### ACT1

Add the shallow soil water, ponded infiltration and field conductivity measurements with their treatment and year.

- Preserve the fresh-mass application units.
- Keep irrigated and dryland years distinct.
- Distinguish saturated and unsaturated conductivity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/manure_fertilized.yaml; Native identity and source attestation | supports | The field plots received measured amounts of cattle manure annually. They supply a direct example of the native soil material. The two existing graphs describe distinct experiments in Switzerland and Britain. |
| E2 | https://doi.org/10.2134/jeq2002.9890; Authors’ hydrology abstract, management and summer water measurements (also PMID 12026104). | supports | Long-term cattle-manure additions at Lethbridge increased summer water content in shallow clay loam. The largest ponded-infiltration responses occurred at specific application rates and differed between the dryland and irrigated experiments. |
| E3 | https://doi.org/10.4141/S01-025; Authors’ companion abstract, Lethbridge site and dryland and irrigated manure rates. | supports | Miller, Sweetland and Chang studied clay loam after 24 years of annual autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha. Their companion physical-soil report identifies the trial at Lethbridge, Alberta. |
| E4 | https://doi.org/10.2134/jeq2002.9890; Authors’ abstract, summer field water content at the two sampled depths. | supports | Across the summer measurements in 1997 and 1998, the authors report 10–22% higher field soil water content under manure treatment for the 0–5 and 10–15 cm samples. The abstract gives a range across the reported measurements. |
| E5 | https://doi.org/10.2134/jeq2002.9890; Authors’ abstract, dryland 1998 and irrigated 1997 ponded-infiltration comparisons. | supports | Relative to the control, ponded infiltration increased by more than 200% at 90 Mg/ha on dryland in 1998. In the irrigated plots in 1997, that increase occurred at 120 Mg/ha and above. |
| E6 | https://doi.org/10.2134/jeq2002.9890; Authors’ abstract, surface conductivity at saturation and four unsaturated potentials. | supports | Near the soil surface (1 cm), field-saturated hydraulic conductivity rose by 76–128% in the reported 1998 dryland and 1997 irrigated comparisons. Manure rate had little or no effect on unsaturated conductivity measured at four matric potentials between −0.3 and −1.0 kPa in those two years. |

## Limits And Additional Notes

- The detailed hydrological comparisons here come from the authors' abstract. It does not supply individual plot values or separate estimates for every year, depth and rate.
- Both articles report the 24-year Lethbridge experiment. The companion report identifies the site and treatment design.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T170613Z-lethbridge-manured-soil-hydrology
kind: record
repository: CultureBotAI/HabitatMech
title: Shallow soil water and infiltration after long-term cattle-manure addition
  at Lethbridge
started_at: '2026-12-16T17:04:57.922675Z'
finished_at: '2026-12-16T17:06:13.695932Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared Miller and colleagues' publisher-deposited hydrology
    abstract with PubMed 12026104 and their companion abstract identifying the same
    authors, soil type, years, management rates and Lethbridge trial site. The field
    outcomes below are all explicit in the hydrology abstract.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Long-term cattle-manure additions at Lethbridge increased summer water content
  in shallow clay loam. The largest ponded-infiltration responses occurred at specific
  application rates and differed between the dryland and irrigated experiments.
source:
  git_revision: 7c2347f7d30859a63f093b6b855012076dae0946
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/manure_fertilized.yaml
    sha256: 1211e732030d2e2297e44f183372ebf196abcac8217f748cfc41f4f06acf2404
    role: target
  - path: reviews/structured/20261216T011819Z-broadbalk-manure-soil-carbon/review.yaml
    sha256: 0471f1cb61efe78c7d0177a329eb922eada474e209ba9f0d95fb26a6fa4bb0b3
    role: context
targets:
- target_id: habitatmech:GOLD.f4b3e65e7c
  label: manure-fertilized soil
  path: data/habitats/terrestrial/manure_fertilized.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
scope:
  description: Surface and shallow soil from dryland and irrigated clay-loam plots
    amended with beef cattle manure for 24 years at Lethbridge.
  selection: The field plots received measured amounts of cattle manure annually.
    They supply a direct example of the native soil material. The two existing graphs
    describe distinct experiments in Switzerland and Britain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f4b3e65e7c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/manure_fertilized.yaml
  locator: Native identity and source attestation
  summary: The field plots received measured amounts of cattle manure annually. They
    supply a direct example of the native soil material. The two existing graphs describe
    distinct experiments in Switzerland and Britain.
  snapshot_sha256: 1211e732030d2e2297e44f183372ebf196abcac8217f748cfc41f4f06acf2404
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2002.9890
  locator: Authors’ hydrology abstract, management and summer water measurements (also
    PMID 12026104).
  summary: Long-term cattle-manure additions at Lethbridge increased summer water
    content in shallow clay loam. The largest ponded-infiltration responses occurred
    at specific application rates and differed between the dryland and irrigated experiments.
  snapshot_sha256: 131f834bfb8eaf4f65efc55e33e8f7f34de49625f5df9f963babfa8a826d87b6
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4141/S01-025
  locator: Authors’ companion abstract, Lethbridge site and dryland and irrigated
    manure rates.
  summary: Miller, Sweetland and Chang studied clay loam after 24 years of annual
    autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha
    each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha.
    Their companion physical-soil report identifies the trial at Lethbridge, Alberta.
  snapshot_sha256: 22607169047a403528035da1545a1f9e78210bb48197d5bc5a0678451aebfc5d
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2002.9890
  locator: Authors’ abstract, summer field water content at the two sampled depths.
  summary: Across the summer measurements in 1997 and 1998, the authors report 10–22%
    higher field soil water content under manure treatment for the 0–5 and 10–15 cm
    samples. The abstract gives a range across the reported measurements.
  snapshot_sha256: 131f834bfb8eaf4f65efc55e33e8f7f34de49625f5df9f963babfa8a826d87b6
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2002.9890
  locator: Authors’ abstract, dryland 1998 and irrigated 1997 ponded-infiltration
    comparisons.
  summary: Relative to the control, ponded infiltration increased by more than 200%
    at 90 Mg/ha on dryland in 1998. In the irrigated plots in 1997, that increase
    occurred at 120 Mg/ha and above.
  snapshot_sha256: 131f834bfb8eaf4f65efc55e33e8f7f34de49625f5df9f963babfa8a826d87b6
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2002.9890
  locator: Authors’ abstract, surface conductivity at saturation and four unsaturated
    potentials.
  summary: Near the soil surface (1 cm), field-saturated hydraulic conductivity rose
    by 76–128% in the reported 1998 dryland and 1997 irrigated comparisons. Manure
    rate had little or no effect on unsaturated conductivity measured at four matric
    potentials between −0.3 and −1.0 kPa in those two years.
  snapshot_sha256: 131f834bfb8eaf4f65efc55e33e8f7f34de49625f5df9f963babfa8a826d87b6
  accessed_at: '2026-12-16T17:06:13.695932Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/manure_fertilized.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lethbridge-manured-soil-hydrology/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lethbridge-manured-soil-hydrology/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lethbridge-manured-soil-hydrology/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of long-term cattle manure on shallow soil water and infiltration
  outcome: supported
  summary: Miller, Sweetland and Chang studied clay loam after 24 years of annual
    autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha
    each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha.
    Their companion physical-soil report identifies the trial at Lethbridge, Alberta.
    Across the summer measurements in 1997 and 1998, the authors report 10–22% higher
    field soil water content under manure treatment for the 0–5 and 10–15 cm samples.
    The abstract gives a range across the reported measurements. Relative to the control,
    ponded infiltration increased by more than 200% at 90 Mg/ha on dryland in 1998.
    In the irrigated plots in 1997, that increase occurred at 120 Mg/ha and above.
    Near the soil surface (1 cm), field-saturated hydraulic conductivity rose by 76–128%
    in the reported 1998 dryland and 1997 irrigated comparisons. Manure rate had little
    or no effect on unsaturated conductivity measured at four matric potentials between
    −0.3 and −1.0 kPa in those two years.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: lethbridge-manured-soil-hydrology
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Lethbridge field trial supports year- and treatment-specific hydraulic
    responses
  description: Miller, Sweetland and Chang studied clay loam after 24 years of annual
    autumn beef-manure additions. The dryland plots received 0, 30, 60 or 90 Mg/ha
    each year on a fresh-mass basis. Irrigated plots received 0, 60, 120 or 180 Mg/ha.
    Their companion physical-soil report identifies the trial at Lethbridge, Alberta.
    Across the summer measurements in 1997 and 1998, the authors report 10–22% higher
    field soil water content under manure treatment for the 0–5 and 10–15 cm samples.
    The abstract gives a range across the reported measurements. Relative to the control,
    ponded infiltration increased by more than 200% at 90 Mg/ha on dryland in 1998.
    In the irrigated plots in 1997, that increase occurred at 120 Mg/ha and above.
    Near the soil surface (1 cm), field-saturated hydraulic conductivity rose by 76–128%
    in the reported 1998 dryland and 1997 irrigated comparisons. Manure rate had little
    or no effect on unsaturated conductivity measured at four matric potentials between
    −0.3 and −1.0 kPa in those two years.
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
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the shallow soil water, ponded infiltration and field conductivity
    measurements with their treatment and year.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the fresh-mass application units.
  - Keep irrigated and dryland years distinct.
  - Distinguish saturated and unsaturated conductivity.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
limitations:
- The detailed hydrological comparisons here come from the authors' abstract. It does
  not supply individual plot values or separate estimates for every year, depth and
  rate.
- Both articles report the 24-year Lethbridge experiment. The companion report identifies
  the site and treatment design.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T011819Z-broadbalk-manure-soil-carbon
  relationship: The Broadbalk record covers changes in soil carbon and fine-soil mass.
    The present study adds directly measured hydraulic responses at a separate site.
```
