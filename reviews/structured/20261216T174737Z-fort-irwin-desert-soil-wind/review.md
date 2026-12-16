# Foot traffic and wind erosion of Mojave Desert soils at Fort Irwin

- Review: 20261216T174737Z-fort-irwin-desert-soil-wind
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:46:37.038929Z
- Finished UTC: 2026-12-16T17:47:37.488747Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Trampling lowered the wind erosion threshold and increased sediment production in Fort Irwin desert soils. Each effect was statistically detectable at four of five sites, with different exceptions.

## Scope And Provenance

Paired trampled and untrampled plots on desert soil at Fort Irwin, California, in spring 2000.

Selection: The authors tested the surfaces of Mojave Desert soils in place. Three sites had a longer interval since prior disturbance and two were more recently disturbed. All five belong to the desert-soil compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 77f4a6dd3f4f7d736c46ec631a3b0904914ebd59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### Desert soil response to foot traffic during field wind-tunnel tests

evidence: supported. Targets: habitatmech:GOLD.e2cd238930.

At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues tested 24 pairs of plots in spring 2000. Within each block they randomly assigned one plot to foot traffic and kept the other untrampled. A portable wind tunnel tested the soil surface. Compared with untrampled plots, trampling lowered the friction velocity needed to start soil-particle movement by 84%, 72%, 50% and 43% at sites C1, C2, C3 and D1, respectively. The D2 contrast was not statistically significant. The wind tunnel collected significantly more sediment from trampled plots at C2, C3, D1 and D2. C1 also had a higher mean after trampling, but its contrast was not statistically significant. Trampled plots had significantly less surface cover by rocks larger than 1 mm at C1, C2, C3 and D2. D1 showed no significant difference.

## Findings

### F1: Fort Irwin plots directly measure wind erosion after trampling

minor / open / confirmed; issue key: fort-irwin-desert-soil-wind.

At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues tested 24 pairs of plots in spring 2000. Within each block they randomly assigned one plot to foot traffic and kept the other untrampled. A portable wind tunnel tested the soil surface. Compared with untrampled plots, trampling lowered the friction velocity needed to start soil-particle movement by 84%, 72%, 50% and 43% at sites C1, C2, C3 and D1, respectively. The D2 contrast was not statistically significant. The wind tunnel collected significantly more sediment from trampled plots at C2, C3, D1 and D2. C1 also had a higher mean after trampling, but its contrast was not statistically significant. Trampled plots had significantly less surface cover by rocks larger than 1 mm at C1, C2, C3 and D2. D1 showed no significant difference.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured site-specific changes in wind erosion threshold, sediment production and rock cover.

- Preserve the different site exceptions for the three outcomes.
- Keep the sediment response tied to the wind-tunnel test.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; Native identity and source attestation | supports | The authors tested the surfaces of Mojave Desert soils in place. Three sites had a longer interval since prior disturbance and two were more recently disturbed. All five belong to the desert-soil compartment. |
| E2 | https://doi.org/10.1002/esp.1372; Study sites, field methods, and Figures 3–5. | supports | Trampling lowered the wind erosion threshold and increased sediment production in Fort Irwin desert soils. Each effect was statistically detectable at four of five sites, with different exceptions. |
| E3 | https://doi.org/10.1002/esp.1372; Study sites, plot allocation and portable wind-tunnel methods, pp. 76–78. | supports | At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues tested 24 pairs of plots in spring 2000. Within each block they randomly assigned one plot to foot traffic and kept the other untrampled. A portable wind tunnel tested the soil surface. |
| E4 | https://doi.org/10.1002/esp.1372; Effects of trampling and Figure 3. | supports | Compared with untrampled plots, trampling lowered the friction velocity needed to start soil-particle movement by 84%, 72%, 50% and 43% at sites C1, C2, C3 and D1, respectively. The D2 contrast was not statistically significant. |
| E5 | https://doi.org/10.1002/esp.1372; Effects of trampling and Figure 5, site-level significance markers. | supports | The wind tunnel collected significantly more sediment from trampled plots at C2, C3, D1 and D2. C1 also had a higher mean after trampling, but its contrast was not statistically significant. |
| E6 | https://doi.org/10.1002/esp.1372; Effects of trampling and Figure 4. | supports | Trampled plots had significantly less surface cover by rocks larger than 1 mm at C1, C2, C3 and D2. D1 showed no significant difference. |

## Limits And Additional Notes

- Sites C1–C3 had older disturbance histories. They were not pristine sites.
- The authors give inconsistent directions in the abstract and results for the contrast in baseline sediment production between site groups. The graph uses the randomized within-site comparisons in Figures 3–5.
- High winds prevented measurement at planned site D3. The experiment did not measure annual landscape-scale erosion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T174737Z-fort-irwin-desert-soil-wind
kind: record
repository: CultureBotAI/HabitatMech
title: Foot traffic and wind erosion of Mojave Desert soils at Fort Irwin
started_at: '2026-12-16T17:46:37.038929Z'
finished_at: '2026-12-16T17:47:37.488747Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field study, checked the site assignments
    and the significance markers in Figures 3–5, and distinguished fresh trampling
    from site disturbance history.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Trampling lowered the wind erosion threshold and increased sediment production
  in Fort Irwin desert soils. Each effect was statistically detectable at four of
  five sites, with different exceptions.
source:
  git_revision: 77f4a6dd3f4f7d736c46ec631a3b0904914ebd59
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: 2933e3d91ed7fc737e19fbbd68fa6e32151d9d418cd6485d140e81ba84767885
    role: target
  - path: reviews/structured/20261216T015400Z-gansu-desert-soil-rain/review.yaml
    sha256: 6c65744ddce006571e3418db15a329adb684abe202f7f5537c5919a1347eb343
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: Paired trampled and untrampled plots on desert soil at Fort Irwin,
    California, in spring 2000.
  selection: The authors tested the surfaces of Mojave Desert soils in place. Three
    sites had a longer interval since prior disturbance and two were more recently
    disturbed. All five belong to the desert-soil compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Native identity and source attestation
  summary: The authors tested the surfaces of Mojave Desert soils in place. Three
    sites had a longer interval since prior disturbance and two were more recently
    disturbed. All five belong to the desert-soil compartment.
  snapshot_sha256: 2933e3d91ed7fc737e19fbbd68fa6e32151d9d418cd6485d140e81ba84767885
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/esp.1372
  locator: Study sites, field methods, and Figures 3–5.
  summary: Trampling lowered the wind erosion threshold and increased sediment production
    in Fort Irwin desert soils. Each effect was statistically detectable at four of
    five sites, with different exceptions.
  snapshot_sha256: 98c36138d819bba2b4a7af22b61a9f00a874d6abf11a150d8af88273493d5176
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/esp.1372
  locator: Study sites, plot allocation and portable wind-tunnel methods, pp. 76–78.
  summary: At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues tested
    24 pairs of plots in spring 2000. Within each block they randomly assigned one
    plot to foot traffic and kept the other untrampled. A portable wind tunnel tested
    the soil surface.
  snapshot_sha256: 98c36138d819bba2b4a7af22b61a9f00a874d6abf11a150d8af88273493d5176
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/esp.1372
  locator: Effects of trampling and Figure 3.
  summary: Compared with untrampled plots, trampling lowered the friction velocity
    needed to start soil-particle movement by 84%, 72%, 50% and 43% at sites C1, C2,
    C3 and D1, respectively. The D2 contrast was not statistically significant.
  snapshot_sha256: 98c36138d819bba2b4a7af22b61a9f00a874d6abf11a150d8af88273493d5176
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/esp.1372
  locator: Effects of trampling and Figure 5, site-level significance markers.
  summary: The wind tunnel collected significantly more sediment from trampled plots
    at C2, C3, D1 and D2. C1 also had a higher mean after trampling, but its contrast
    was not statistically significant.
  snapshot_sha256: 98c36138d819bba2b4a7af22b61a9f00a874d6abf11a150d8af88273493d5176
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/esp.1372
  locator: Effects of trampling and Figure 4.
  summary: Trampled plots had significantly less surface cover by rocks larger than
    1 mm at C1, C2, C3 and D2. D1 showed no significant difference.
  snapshot_sha256: 98c36138d819bba2b4a7af22b61a9f00a874d6abf11a150d8af88273493d5176
  accessed_at: '2026-12-16T17:47:37.488747Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fort-irwin-desert-soil-wind/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fort-irwin-desert-soil-wind/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fort-irwin-desert-soil-wind/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Desert soil response to foot traffic during field wind-tunnel tests
  outcome: supported
  summary: At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues tested
    24 pairs of plots in spring 2000. Within each block they randomly assigned one
    plot to foot traffic and kept the other untrampled. A portable wind tunnel tested
    the soil surface. Compared with untrampled plots, trampling lowered the friction
    velocity needed to start soil-particle movement by 84%, 72%, 50% and 43% at sites
    C1, C2, C3 and D1, respectively. The D2 contrast was not statistically significant.
    The wind tunnel collected significantly more sediment from trampled plots at C2,
    C3, D1 and D2. C1 also had a higher mean after trampling, but its contrast was
    not statistically significant. Trampled plots had significantly less surface cover
    by rocks larger than 1 mm at C1, C2, C3 and D2. D1 showed no significant difference.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: fort-irwin-desert-soil-wind
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Fort Irwin plots directly measure wind erosion after trampling
  description: At five Fort Irwin sites in the Mojave Desert, Belnap and colleagues
    tested 24 pairs of plots in spring 2000. Within each block they randomly assigned
    one plot to foot traffic and kept the other untrampled. A portable wind tunnel
    tested the soil surface. Compared with untrampled plots, trampling lowered the
    friction velocity needed to start soil-particle movement by 84%, 72%, 50% and
    43% at sites C1, C2, C3 and D1, respectively. The D2 contrast was not statistically
    significant. The wind tunnel collected significantly more sediment from trampled
    plots at C2, C3, D1 and D2. C1 also had a higher mean after trampling, but its
    contrast was not statistically significant. Trampled plots had significantly less
    surface cover by rocks larger than 1 mm at C1, C2, C3 and D2. D1 showed no significant
    difference.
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
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured site-specific changes in wind erosion threshold, sediment
    production and rock cover.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the different site exceptions for the three outcomes.
  - Keep the sediment response tied to the wind-tunnel test.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- Sites C1–C3 had older disturbance histories. They were not pristine sites.
- The authors give inconsistent directions in the abstract and results for the contrast
  in baseline sediment production between site groups. The graph uses the randomized
  within-site comparisons in Figures 3–5.
- High winds prevented measurement at planned site D3. The experiment did not measure
  annual landscape-scale erosion.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T015400Z-gansu-desert-soil-rain
  relationship: The earlier graph documents a rainfall pulse in Chinese desert soil.
    This study tests foot traffic and wind erosion in Mojave Desert soil.
```
