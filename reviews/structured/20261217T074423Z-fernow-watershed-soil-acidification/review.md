# Surface mineral soil chemistry after long-term ammonium sulfate addition at Fernow

- Review: 20261217T074423Z-fernow-watershed-soil-acidification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:43:08.109645Z
- Finished UTC: 2026-12-17T07:44:23.753635Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In July 2015, the 0–5 cm mineral soil of the Fernow catchment receiving ammonium sulfate had lower pH and less extractable Mg than soils in both reference catchments. Extractable Al was higher than in the reference catchment of similar stand age. The plots sampled one treated watershed.

## Scope And Provenance

July 2015 mineral soil at 0–5 cm in one amended and two reference forested catchments in West Virginia.

Selection: The native owner denotes soil within the area draining to a common outlet. The Fernow investigators directly sampled surface mineral soil inside each study catchment. No specimen is linked to the original East River GOLD assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d1654dd7f79cdc8f06645e61afca437ef11db230.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b005cd432 | data/habitats/terrestrial/watershed_soil.yaml | generated | watershed soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |

## Scientific And Domain Assessments

### Watershed-level amendment and measured soil pH, extractable magnesium and aluminum

evidence: supported. Targets: habitatmech:GOLD.2b005cd432.

WS3 received aerial ammonium sulfate additions beginning in 1989. WS4 and WS7 served as unfertilized reference catchments. In July 2015 the investigators combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha plots per catchment. The treatment was applied to one watershed. Soil pH measured in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in WS4 and 4.39 ± 0.05 in WS7. Both references differed from WS3 in the reported plot-based LSD comparison at α = 0.10. Values are watershed means ± one SE. Ammonium-chloride-extractable Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ± 3.1 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). Both references differed from WS3 at the authors’ α = 0.10. Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and 330.4 ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). The plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group with each.

## Findings

### F1: Long-term catchment amendment has direct surface-soil measurements from Fernow

minor / open / confirmed; issue key: fernow-watershed-soil-acidification.

WS3 received aerial ammonium sulfate additions beginning in 1989. WS4 and WS7 served as unfertilized reference catchments. In July 2015 the investigators combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha plots per catchment. The treatment was applied to one watershed. Soil pH measured in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in WS4 and 4.39 ± 0.05 in WS7. Both references differed from WS3 in the reported plot-based LSD comparison at α = 0.10. Values are watershed means ± one SE. Ammonium-chloride-extractable Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ± 3.1 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). Both references differed from WS3 at the authors’ α = 0.10. Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and 330.4 ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). The plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group with each.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Fernow surface mineral soil pH, extractable magnesium and extractable aluminum contrasts among WS3, WS4 and WS7.

- Identify one treated watershed and two reference catchments, seven composite soil samples per watershed, and the 0–5 cm interval.
- Verify Table 1 means, magnitudes, errors and comparison groups separately for each reference catchment.
- Preserve the Shatto Ditch and Andrews graphs and source identity records. Verify the forced one-owner canary and strict committed evidence report.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/watershed_soil.yaml; Native identity and source attestation | supports | The native owner denotes soil within the area draining to a common outlet. The Fernow investigators directly sampled surface mineral soil inside each study catchment. No specimen is linked to the original East River GOLD assertions. |
| E2 | https://doi.org/10.1002/jeq2.20113; Sections 2.1–2.3 and Figure 1, treatment allocation and soil sampling | supports | WS3 received aerial ammonium sulfate additions beginning in 1989. WS4 and WS7 served as unfertilized reference catchments. In July 2015 the investigators combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha plots per catchment. The treatment was applied to one watershed. |
| E3 | https://doi.org/10.1002/jeq2.20113; Table 1, pH row, and sections 2.2–2.3 | supports | Soil pH measured in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in WS4 and 4.39 ± 0.05 in WS7. Both references differed from WS3 in the reported plot-based LSD comparison at α = 0.10. Values are watershed means ± one SE. |
| E4 | https://doi.org/10.1002/jeq2.20113; Table 1, Mg row, and sections 2.2–2.3 | supports | Ammonium-chloride-extractable Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ± 3.1 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). Both references differed from WS3 at the authors’ α = 0.10. |
| E5 | https://doi.org/10.1002/jeq2.20113; Table 1, Al row, and sections 2.2–2.3 | supports | Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and 330.4 ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). The plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group with each. |

## Limits And Additional Notes

- The experiment had one amended catchment and two reference catchments. The seven composites within each provide spatial subsampling. The authors identify the resulting pseudoreplication. WS3 and WS7 supported stands about 45 years old with different management histories, while WS4 supported an approximately 100-year-old stand.
- The July 2015 means compare the three catchments. The 1991 observations followed three years of treatment, and the limited 1988 and intervening observations vary in site coverage, sampling depth or method. The data cannot separate a treatment lag from differences already present among watersheds.
- Each extractable ion is an operational soil concentration. The chemical assays did not quantify leaching from these soil samples or a stream export flux.
- The Fernow soils form an independent environmental example of soil within a drainage basin. The East River GOLD source study, the overlapping drainage-basin soil concept and the earlier Shatto Ditch and Andrews studies retain their separate provenance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T074423Z-fernow-watershed-soil-acidification
kind: record
repository: CultureBotAI/HabitatMech
title: Surface mineral soil chemistry after long-term ammonium sulfate addition at
  Fernow
started_at: '2026-12-17T07:43:08.109645Z'
finished_at: '2026-12-17T07:44:23.753635Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original soil sampling, treatment unit,
    three separate reference comparisons and statistical groupings. The antecedent
    five source paths were independently compared with the cumulative record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In July 2015, the 0–5 cm mineral soil of the Fernow catchment receiving ammonium
  sulfate had lower pH and less extractable Mg than soils in both reference catchments.
  Extractable Al was higher than in the reference catchment of similar stand age.
  The plots sampled one treated watershed.
source:
  git_revision: d1654dd7f79cdc8f06645e61afca437ef11db230
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/watershed_soil.yaml
    sha256: 111cb92b8f7c75c5a2a13ae77db9f6601b98363c20880bf72e94b5f9b3796c4a
    role: target
  - path: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
    sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
    role: context
  - path: reviews/structured/20261216T015520Z-andrews-watershed-soil-irrigation/review.yaml
    sha256: 905168087850b293a3440eff31009639247db980a4f92f291fc8fcf17b788a6c
    role: context
targets:
- target_id: habitatmech:GOLD.2b005cd432
  label: watershed soil
  path: data/habitats/terrestrial/watershed_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
scope:
  description: July 2015 mineral soil at 0–5 cm in one amended and two reference forested
    catchments in West Virginia.
  selection: The native owner denotes soil within the area draining to a common outlet.
    The Fernow investigators directly sampled surface mineral soil inside each study
    catchment. No specimen is linked to the original East River GOLD assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b005cd432
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/watershed_soil.yaml
  locator: Native identity and source attestation
  summary: The native owner denotes soil within the area draining to a common outlet.
    The Fernow investigators directly sampled surface mineral soil inside each study
    catchment. No specimen is linked to the original East River GOLD assertions.
  snapshot_sha256: 111cb92b8f7c75c5a2a13ae77db9f6601b98363c20880bf72e94b5f9b3796c4a
  accessed_at: '2026-12-17T07:44:23.753635Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.20113
  locator: Sections 2.1–2.3 and Figure 1, treatment allocation and soil sampling
  summary: WS3 received aerial ammonium sulfate additions beginning in 1989. WS4 and
    WS7 served as unfertilized reference catchments. In July 2015 the investigators
    combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha
    plots per catchment. The treatment was applied to one watershed.
  snapshot_sha256: 4f21eb7d4227571ceeda771ba91efd82fd14af76bdc987eff94387194961184a
  accessed_at: '2026-12-17T07:44:23.753635Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.20113
  locator: Table 1, pH row, and sections 2.2–2.3
  summary: Soil pH measured in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in
    WS4 and 4.39 ± 0.05 in WS7. Both references differed from WS3 in the reported
    plot-based LSD comparison at α = 0.10. Values are watershed means ± one SE.
  snapshot_sha256: 4f21eb7d4227571ceeda771ba91efd82fd14af76bdc987eff94387194961184a
  accessed_at: '2026-12-17T07:44:23.753635Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.20113
  locator: Table 1, Mg row, and sections 2.2–2.3
  summary: Ammonium-chloride-extractable Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ±
    3.1 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). Both references
    differed from WS3 at the authors’ α = 0.10.
  snapshot_sha256: 4f21eb7d4227571ceeda771ba91efd82fd14af76bdc987eff94387194961184a
  accessed_at: '2026-12-17T07:44:23.753635Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.20113
  locator: Table 1, Al row, and sections 2.2–2.3
  summary: Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and 330.4
    ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE). The
    plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group
    with each.
  snapshot_sha256: 4f21eb7d4227571ceeda771ba91efd82fd14af76bdc987eff94387194961184a
  accessed_at: '2026-12-17T07:44:23.753635Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/watershed_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fernow-watershed-soil-acidification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fernow-watershed-soil-acidification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fernow-watershed-soil-acidification/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Watershed-level amendment and measured soil pH, extractable magnesium and
    aluminum
  outcome: supported
  summary: WS3 received aerial ammonium sulfate additions beginning in 1989. WS4 and
    WS7 served as unfertilized reference catchments. In July 2015 the investigators
    combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha
    plots per catchment. The treatment was applied to one watershed. Soil pH measured
    in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in WS4 and 4.39 ± 0.05 in
    WS7. Both references differed from WS3 in the reported plot-based LSD comparison
    at α = 0.10. Values are watershed means ± one SE. Ammonium-chloride-extractable
    Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ± 3.1 µg per g of soil in WS3, WS4 and
    WS7 respectively (mean ± one SE). Both references differed from WS3 at the authors’
    α = 0.10. Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and
    330.4 ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE).
    The plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group
    with each.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: fernow-watershed-soil-acidification
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Long-term catchment amendment has direct surface-soil measurements from Fernow
  description: WS3 received aerial ammonium sulfate additions beginning in 1989. WS4
    and WS7 served as unfertilized reference catchments. In July 2015 the investigators
    combined five samples of surface mineral soil (0–5 cm) in each of seven 0.04-ha
    plots per catchment. The treatment was applied to one watershed. Soil pH measured
    in water was 4.03 ± 0.09 in treated WS3, 4.41 ± 0.05 in WS4 and 4.39 ± 0.05 in
    WS7. Both references differed from WS3 in the reported plot-based LSD comparison
    at α = 0.10. Values are watershed means ± one SE. Ammonium-chloride-extractable
    Mg was 18.0 ± 0.8, 24.6 ± 2.3 and 28.4 ± 3.1 µg per g of soil in WS3, WS4 and
    WS7 respectively (mean ± one SE). Both references differed from WS3 at the authors’
    α = 0.10. Ammonium-chloride-extractable Al was 513.4 ± 81.7, 398.0 ± 42.9 and
    330.4 ± 35.9 µg per g of soil in WS3, WS4 and WS7 respectively (mean ± one SE).
    The plot-based LSD groups a, ab and b distinguish WS3 from WS7. WS4 shared a group
    with each.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Fernow surface mineral soil pH, extractable magnesium and extractable
    aluminum contrasts among WS3, WS4 and WS7.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify one treated watershed and two reference catchments, seven composite soil
    samples per watershed, and the 0–5 cm interval.
  - Verify Table 1 means, magnitudes, errors and comparison groups separately for
    each reference catchment.
  - Preserve the Shatto Ditch and Andrews graphs and source identity records. Verify
    the forced one-owner canary and strict committed evidence report.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
limitations:
- The experiment had one amended catchment and two reference catchments. The seven
  composites within each provide spatial subsampling. The authors identify the resulting
  pseudoreplication. WS3 and WS7 supported stands about 45 years old with different
  management histories, while WS4 supported an approximately 100-year-old stand.
- The July 2015 means compare the three catchments. The 1991 observations followed
  three years of treatment, and the limited 1988 and intervening observations vary
  in site coverage, sampling depth or method. The data cannot separate a treatment
  lag from differences already present among watersheds.
- Each extractable ion is an operational soil concentration. The chemical assays did
  not quantify leaching from these soil samples or a stream export flux.
- The Fernow soils form an independent environmental example of soil within a drainage
  basin. The East River GOLD source study, the overlapping drainage-basin soil concept
  and the earlier Shatto Ditch and Andrews studies retain their separate provenance.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T015520Z-andrews-watershed-soil-irrigation
  relationship: The prior review and graph concern hillslope wetting in Oregon. The
    prior Shatto Ditch assay concerns a different catchment and response. The Fernow
    whole-catchment amendment and soil chemistry are independent of each study.
```
