# Soil moisture and extractable organic pools across the first autumn storm in Mission Canyon chaparral

- Review: 20261217T025456Z-mission-canyon-chaparral-soil-rain-pulse
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:50:27.893763Z
- Finished UTC: 2026-12-17T02:54:56.182030Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mean gravimetric soil moisture rose from 3.2 ± 0.5% before the storm to 13.9 ± 1.0% afterward. Extractable organic carbon fell from 1,112.9 ± 201.1 to 122.2 ± 24.8 µg C per g dry soil. The measure was non-purgeable organic carbon in the unfumigated soil extract. Estimated extractable organic nitrogen fell from 69.7 ± 15.2 to 1.3 ± 0.9 µg N per g dry soil. The researchers subtracted extractable inorganic nitrogen from total nitrogen in the extract.

## Scope And Provenance

Hanan and colleagues sampled four soil cores spaced 5 m apart at each of three locations on October 12, 2009, before seasonal rain. They sampled the same locations on October 22, after the first storm. Table 3 reports means ±1 SE across the preliminary samples.

Selection: The two frozen GOLD source nodes identify chaparral soil. Mission Canyon, near Santa Barbara in California, provided field soil from three chaparral locations inside the 2009 Jesusita Fire perimeter.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 67e2574cab8c400604e5701f191c040d3ae547a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |

## Scientific And Domain Assessments

### Preliminary paired-location observations, October 2009

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Hanan and colleagues sampled four soil cores spaced 5 m apart at each of three locations on October 12, 2009, before seasonal rain. They sampled the same locations on October 22, after the first storm. Table 3 reports means ±1 SE across the preliminary samples. The comparison covers one storm and two dates within one burned catchment. The individual cores sampled spatial variation. Table 3 gives no pairwise significance test for these pre- and post-storm means. The observations do not establish how much organic matter was leached, transformed or exported.

## Findings

### F1: The chaparral soil graph lacks the independently observed changes in moisture and extractable organic pools across the first Mission Canyon storm

minor / open / confirmed; issue key: mission-canyon-chaparral-soil-rain-pulse.

The two prior studies measured a California wetting tracer response and the physical effects of a San Dimas prescribed fire. The Mission Canyon measurements followed the first autumn storm in an independently sampled catchment. Hanan and colleagues sampled four soil cores spaced 5 m apart at each of three locations on October 12, 2009, before seasonal rain. They sampled the same locations on October 22, after the first storm. Table 3 reports means ±1 SE across the preliminary samples.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Mission Canyon repeat field observations of soil moisture, extractable organic carbon and estimated extractable organic nitrogen.

- Retain the two previous graphs and all historical events.
- Use the dates, locations and sampling units from the preliminary survey.
- Report the standard errors and the analytical definition of each organic pool.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD ecosystem nodes 6888 and 6889 | supports | The two frozen GOLD source nodes identify chaparral soil. Mission Canyon, near Santa Barbara in California, provided field soil from three chaparral locations inside the 2009 Jesusita Fire perimeter. |
| E2 | reviews/structured/20261216T061251Z-san-dimas-chaparral-repellency/review.yaml; Prior San Dimas physical measurements | supports | The two prior studies measured a California wetting tracer response and the physical effects of a San Dimas prescribed fire. The Mission Canyon measurements followed the first autumn storm in an independently sampled catchment. |
| E3 | https://doi.org/10.1007/s10021-016-9975-0; Field sampling, Tables 2–3, pp. 914–918 | supports | Hanan and colleagues sampled four soil cores spaced 5 m apart at each of three locations on October 12, 2009, before seasonal rain. They sampled the same locations on October 22, after the first storm. Table 3 reports means ±1 SE across the preliminary samples. Sampling depth for the preliminary cores was unspecified. Table 2 identifies an A horizon for the bulk-density values. The later 15-cm incubation cores and unburned comparison plots belonged to a separate sampling design. |
| E4 | https://doi.org/10.1007/s10021-016-9975-0; Soil physical and chemical properties; Table 3 | supports | Mean gravimetric soil moisture rose from 3.2 ± 0.5% before the storm to 13.9 ± 1.0% afterward. |
| E5 | https://doi.org/10.1007/s10021-016-9975-0; Extractable organic carbon and nitrogen methods; Table 3 | supports | Extractable organic carbon fell from 1,112.9 ± 201.1 to 122.2 ± 24.8 µg C per g dry soil. The measure was non-purgeable organic carbon in the unfumigated soil extract. Estimated extractable organic nitrogen fell from 69.7 ± 15.2 to 1.3 ± 0.9 µg N per g dry soil. The researchers subtracted extractable inorganic nitrogen from total nitrogen in the extract. |

## Limits And Additional Notes

- The comparison covers one storm and two dates within one burned catchment. The individual cores sampled spatial variation. Table 3 gives no pairwise significance test for these pre- and post-storm means. The observations do not establish how much organic matter was leached, transformed or exported.
- Sampling depth for the preliminary cores was unspecified. Table 2 identifies an A horizon for the bulk-density values. The later 15-cm incubation cores and unburned comparison plots belonged to a separate sampling design.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T025456Z-mission-canyon-chaparral-soil-rain-pulse
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture and extractable organic pools across the first autumn storm in
  Mission Canyon chaparral
started_at: '2026-12-17T02:50:27.893763Z'
finished_at: '2026-12-17T02:54:56.182030Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader checked the original Tables 2–3, both
    dates, all six means and standard errors, the four cores per location, and the
    analytical basis of organic carbon and nitrogen.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mean gravimetric soil moisture rose from 3.2 ± 0.5% before the storm to 13.9
  ± 1.0% afterward. Extractable organic carbon fell from 1,112.9 ± 201.1 to 122.2
  ± 24.8 µg C per g dry soil. The measure was non-purgeable organic carbon in the
  unfumigated soil extract. Estimated extractable organic nitrogen fell from 69.7
  ± 15.2 to 1.3 ± 0.9 µg N per g dry soil. The researchers subtracted extractable
  inorganic nitrogen from total nitrogen in the extract.
source:
  git_revision: 67e2574cab8c400604e5701f191c040d3ae547a9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 36a6ffa6af548c3c6d2e87c2201003b073b91c64017d7c7ec26e1838a989a3ec
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T061251Z-san-dimas-chaparral-repellency/review.yaml
    sha256: 5797a7da9968696c62a339ccacb01ffe5752c2de194cedacd95f421de288e303
    role: context
targets:
- target_id: habitatmech:GOLD.0d8c6b3ef1
  label: chaparral soil
  path: data/habitats/terrestrial/chaparral.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
scope:
  description: Hanan and colleagues sampled four soil cores spaced 5 m apart at each
    of three locations on October 12, 2009, before seasonal rain. They sampled the
    same locations on October 22, after the first storm. Table 3 reports means ±1
    SE across the preliminary samples.
  selection: The two frozen GOLD source nodes identify chaparral soil. Mission Canyon,
    near Santa Barbara in California, provided field soil from three chaparral locations
    inside the 2009 Jesusita Fire perimeter.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD ecosystem nodes 6888 and 6889
  summary: The two frozen GOLD source nodes identify chaparral soil. Mission Canyon,
    near Santa Barbara in California, provided field soil from three chaparral locations
    inside the 2009 Jesusita Fire perimeter.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T02:54:56.182030Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T061251Z-san-dimas-chaparral-repellency/review.yaml
  locator: Prior San Dimas physical measurements
  summary: The two prior studies measured a California wetting tracer response and
    the physical effects of a San Dimas prescribed fire. The Mission Canyon measurements
    followed the first autumn storm in an independently sampled catchment.
  snapshot_sha256: 5797a7da9968696c62a339ccacb01ffe5752c2de194cedacd95f421de288e303
  accessed_at: '2026-12-17T02:54:56.182030Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-016-9975-0
  locator: Field sampling, Tables 2–3, pp. 914–918
  summary: Hanan and colleagues sampled four soil cores spaced 5 m apart at each of
    three locations on October 12, 2009, before seasonal rain. They sampled the same
    locations on October 22, after the first storm. Table 3 reports means ±1 SE across
    the preliminary samples. Sampling depth for the preliminary cores was unspecified.
    Table 2 identifies an A horizon for the bulk-density values. The later 15-cm incubation
    cores and unburned comparison plots belonged to a separate sampling design.
  snapshot_sha256: 9632316bef668f3fcdbf8ad83fd6a368815314d11bf49587d5e634919c270a23
  accessed_at: '2026-12-17T02:54:56.182030Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-016-9975-0
  locator: Soil physical and chemical properties; Table 3
  summary: Mean gravimetric soil moisture rose from 3.2 ± 0.5% before the storm to
    13.9 ± 1.0% afterward.
  snapshot_sha256: 9632316bef668f3fcdbf8ad83fd6a368815314d11bf49587d5e634919c270a23
  accessed_at: '2026-12-17T02:54:56.182030Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-016-9975-0
  locator: Extractable organic carbon and nitrogen methods; Table 3
  summary: Extractable organic carbon fell from 1,112.9 ± 201.1 to 122.2 ± 24.8 µg
    C per g dry soil. The measure was non-purgeable organic carbon in the unfumigated
    soil extract. Estimated extractable organic nitrogen fell from 69.7 ± 15.2 to
    1.3 ± 0.9 µg N per g dry soil. The researchers subtracted extractable inorganic
    nitrogen from total nitrogen in the extract.
  snapshot_sha256: 9632316bef668f3fcdbf8ad83fd6a368815314d11bf49587d5e634919c270a23
  accessed_at: '2026-12-17T02:54:56.182030Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/chaparral.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mission-canyon-chaparral-soil-rain-pulse/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mission-canyon-chaparral-soil-rain-pulse/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mission-canyon-chaparral-soil-rain-pulse/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Preliminary paired-location observations, October 2009
  outcome: supported
  summary: Hanan and colleagues sampled four soil cores spaced 5 m apart at each of
    three locations on October 12, 2009, before seasonal rain. They sampled the same
    locations on October 22, after the first storm. Table 3 reports means ±1 SE across
    the preliminary samples. The comparison covers one storm and two dates within
    one burned catchment. The individual cores sampled spatial variation. Table 3
    gives no pairwise significance test for these pre- and post-storm means. The observations
    do not establish how much organic matter was leached, transformed or exported.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mission-canyon-chaparral-soil-rain-pulse
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The chaparral soil graph lacks the independently observed changes in moisture
    and extractable organic pools across the first Mission Canyon storm
  description: The two prior studies measured a California wetting tracer response
    and the physical effects of a San Dimas prescribed fire. The Mission Canyon measurements
    followed the first autumn storm in an independently sampled catchment. Hanan and
    colleagues sampled four soil cores spaced 5 m apart at each of three locations
    on October 12, 2009, before seasonal rain. They sampled the same locations on
    October 22, after the first storm. Table 3 reports means ±1 SE across the preliminary
    samples.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Mission Canyon repeat field observations of soil moisture,
    extractable organic carbon and estimated extractable organic nitrogen.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two previous graphs and all historical events.
  - Use the dates, locations and sampling units from the preliminary survey.
  - Report the standard errors and the analytical definition of each organic pool.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
limitations:
- The comparison covers one storm and two dates within one burned catchment. The individual
  cores sampled spatial variation. Table 3 gives no pairwise significance test for
  these pre- and post-storm means. The observations do not establish how much organic
  matter was leached, transformed or exported.
- Sampling depth for the preliminary cores was unspecified. Table 2 identifies an
  A horizon for the bulk-density values. The later 15-cm incubation cores and unburned
  comparison plots belonged to a separate sampling design.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T061251Z-san-dimas-chaparral-repellency
  relationship: follows_up
```
