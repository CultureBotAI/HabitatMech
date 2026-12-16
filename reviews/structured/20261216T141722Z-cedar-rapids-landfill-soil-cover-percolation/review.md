# Water percolation through two landfill soil covers in Iowa

- Review: 20261216T141722Z-cedar-rapids-landfill-soil-cover-percolation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:15:25.950947Z
- Finished UTC: 2026-12-16T14:17:22.450107Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the Cedar Rapids landfill test site, a monolithic soil cover transmitted more water on average than the conventional compacted-clay cover. In the clay-cover section, three heavy rains were followed by rapid increases in percolation.

## Scope And Provenance

Water passing through monitored landfill-cover soil test sections at the Iowa field site.

Selection: The habitat is soil used to cap a landfill. The Iowa test sections contain landfill-cover soils observed at field scale, with a lysimeter underneath each profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 812162cbf41ee94ac1bc47e69d84efdcc233aec0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9585ae445d | data/habitats/terrestrial/cover_soil.yaml | generated | landfill cover soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |

## Scientific And Domain Assessments

### Field water percolation through landfill cover soils

evidence: supported. Targets: habitatmech:GOLD.9585ae445d.

Albright and colleagues used 10 × 20 m field lysimeters to measure water passing through full-depth landfill covers. At the Cedar Rapids site in Marion, Iowa, test sections included topsoil over compacted clay and a separate monolithic soil cover. The site construction report places the test sections at the landfill in Marion and identifies a conventional cover with 600 mm of compacted clay beneath 600 mm of topsoil. At the Iowa site the monolithic cover transmitted an average of 159.6 mm of water per year (18.4% of precipitation). For the conventional compacted-soil cover, the corresponding average was 52 mm per year (6.0%). These are section-specific averages over the reported monitoring periods. Three heavy precipitation periods in the conventional compacted-soil section were each followed promptly by a peak in percolation, while measured soil water storage changed little.

## Findings

### F1: Field lysimeters document the magnitude and timing of percolation through landfill soil covers

minor / open / confirmed; issue key: cedar-rapids-landfill-soil-cover-percolation.

Albright and colleagues used 10 × 20 m field lysimeters to measure water passing through full-depth landfill covers. At the Cedar Rapids site in Marion, Iowa, test sections included topsoil over compacted clay and a separate monolithic soil cover. The site construction report places the test sections at the landfill in Marion and identifies a conventional cover with 600 mm of compacted clay beneath 600 mm of topsoil. At the Iowa site the monolithic cover transmitted an average of 159.6 mm of water per year (18.4% of precipitation). For the conventional compacted-soil cover, the corresponding average was 52 mm per year (6.0%). These are section-specific averages over the reported monitoring periods. Three heavy precipitation periods in the conventional compacted-soil section were each followed promptly by a peak in percolation, while measured soil water storage changed little.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Iowa cover comparison and the timing of percolation after three precipitation events.

- Verify both cover types, field location, unit and precipitation denominator.
- Check the three events in Figure 8b and the datalogger gap before that sequence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cover_soil.yaml; Native identity and source attestation | supports | The habitat is soil used to cap a landfill. The Iowa test sections contain landfill-cover soils observed at field scale, with a lysimeter underneath each profile. |
| E2 | https://doi.org/10.2134/jeq2004.2317; Materials and methods, lysimeters. Field measurements beneath the Cedar Rapids cover test sections. | supports | Albright and colleagues used 10 × 20 m field lysimeters to measure water passing through full-depth landfill covers. At the Cedar Rapids site in Marion, Iowa, test sections included topsoil over compacted clay and a separate monolithic soil cover. |
| E3 | https://doi.org/10.2134/jeq2004.2317; Results, conventional covers with soil barriers and alternative covers in humid climates. Cedar Rapids averages and fractions of precipitation. | supports | At the Iowa site the monolithic cover transmitted an average of 159.6 mm of water per year (18.4% of precipitation). For the conventional compacted-soil cover, the corresponding average was 52 mm per year (6.0%). These are section-specific averages over the reported monitoring periods. |
| E4 | https://doi.org/10.2134/jeq2004.2317; Figure 8b and accompanying results for Cedar Rapids, precipitation events A, B and C. | supports | Three heavy precipitation periods in the conventional compacted-soil section were each followed promptly by a peak in percolation, while measured soil water storage changed little. |
| E5 | https://semspub.epa.gov/work/09/2037700.pdf; Roesler, Benson and Albright, Geo Engineering Report 02-08, section 3.2.2, pp. 28–29. | supports | The site construction report places the test sections at the landfill in Marion and identifies a conventional cover with 600 mm of compacted clay beneath 600 mm of topsoil. |

## Limits And Additional Notes

- One monitored section represented each design at this site. The covers differed in profile and vegetation, and monitoring gaps affected their records.
- The authors discuss both preferential flow and pulses through already wet soil. The measurements do not distinguish these mechanisms or quantify subsequent flow through buried waste.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T141722Z-cedar-rapids-landfill-soil-cover-percolation
kind: record
repository: CultureBotAI/HabitatMech
title: Water percolation through two landfill soil covers in Iowa
started_at: '2026-12-16T14:15:25.950947Z'
finished_at: '2026-12-16T14:17:22.450107Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked field installation and profile composition against the
    construction report, then compared precipitation, percolation and monitoring limitations
    with the primary results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the Cedar Rapids landfill test site, a monolithic soil cover transmitted
  more water on average than the conventional compacted-clay cover. In the clay-cover
  section, three heavy rains were followed by rapid increases in percolation.
source:
  git_revision: 812162cbf41ee94ac1bc47e69d84efdcc233aec0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 9afcbd268165d6d1c42053691aad24138bea142664cd51518eda09b8b3a40ac8
    role: target
  - path: reviews/structured/20261215T221853Z-leon-county-landfill-cover-soil/review.yaml
    sha256: b47caba76e91a6f6574d87849558923762b0d601a68c98ae4d96b49fb93ecaf8
    role: context
targets:
- target_id: habitatmech:GOLD.9585ae445d
  label: landfill cover soil
  path: data/habitats/terrestrial/cover_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
scope:
  description: Water passing through monitored landfill-cover soil test sections at
    the Iowa field site.
  selection: The habitat is soil used to cap a landfill. The Iowa test sections contain
    landfill-cover soils observed at field scale, with a lysimeter underneath each
    profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9585ae445d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cover_soil.yaml
  locator: Native identity and source attestation
  summary: The habitat is soil used to cap a landfill. The Iowa test sections contain
    landfill-cover soils observed at field scale, with a lysimeter underneath each
    profile.
  snapshot_sha256: 9afcbd268165d6d1c42053691aad24138bea142664cd51518eda09b8b3a40ac8
  accessed_at: '2026-12-16T14:17:22.450107Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2004.2317
  locator: Materials and methods, lysimeters. Field measurements beneath the Cedar
    Rapids cover test sections.
  summary: Albright and colleagues used 10 × 20 m field lysimeters to measure water
    passing through full-depth landfill covers. At the Cedar Rapids site in Marion,
    Iowa, test sections included topsoil over compacted clay and a separate monolithic
    soil cover.
  snapshot_sha256: d3736b9fc3dddb76f15151fdc80d07ba57f95a6430f26b001b32c801db1b015c
  accessed_at: '2026-12-16T14:17:22.450107Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2004.2317
  locator: Results, conventional covers with soil barriers and alternative covers
    in humid climates. Cedar Rapids averages and fractions of precipitation.
  summary: At the Iowa site the monolithic cover transmitted an average of 159.6 mm
    of water per year (18.4% of precipitation). For the conventional compacted-soil
    cover, the corresponding average was 52 mm per year (6.0%). These are section-specific
    averages over the reported monitoring periods.
  snapshot_sha256: d3736b9fc3dddb76f15151fdc80d07ba57f95a6430f26b001b32c801db1b015c
  accessed_at: '2026-12-16T14:17:22.450107Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2004.2317
  locator: Figure 8b and accompanying results for Cedar Rapids, precipitation events
    A, B and C.
  summary: Three heavy precipitation periods in the conventional compacted-soil section
    were each followed promptly by a peak in percolation, while measured soil water
    storage changed little.
  snapshot_sha256: d3736b9fc3dddb76f15151fdc80d07ba57f95a6430f26b001b32c801db1b015c
  accessed_at: '2026-12-16T14:17:22.450107Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://semspub.epa.gov/work/09/2037700.pdf
  locator: Roesler, Benson and Albright, Geo Engineering Report 02-08, section 3.2.2,
    pp. 28–29.
  summary: The site construction report places the test sections at the landfill in
    Marion and identifies a conventional cover with 600 mm of compacted clay beneath
    600 mm of topsoil.
  snapshot_sha256: a73c9ba40aacc83426e43bad5bf2a4eae5296167681f87f88369897dc25a3f12
  accessed_at: '2026-12-16T14:17:22.450107Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cover_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cedar-rapids-landfill-soil-cover-percolation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cedar-rapids-landfill-soil-cover-percolation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cedar-rapids-landfill-soil-cover-percolation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field water percolation through landfill cover soils
  outcome: supported
  summary: Albright and colleagues used 10 × 20 m field lysimeters to measure water
    passing through full-depth landfill covers. At the Cedar Rapids site in Marion,
    Iowa, test sections included topsoil over compacted clay and a separate monolithic
    soil cover. The site construction report places the test sections at the landfill
    in Marion and identifies a conventional cover with 600 mm of compacted clay beneath
    600 mm of topsoil. At the Iowa site the monolithic cover transmitted an average
    of 159.6 mm of water per year (18.4% of precipitation). For the conventional compacted-soil
    cover, the corresponding average was 52 mm per year (6.0%). These are section-specific
    averages over the reported monitoring periods. Three heavy precipitation periods
    in the conventional compacted-soil section were each followed promptly by a peak
    in percolation, while measured soil water storage changed little.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cedar-rapids-landfill-soil-cover-percolation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field lysimeters document the magnitude and timing of percolation through
    landfill soil covers
  description: Albright and colleagues used 10 × 20 m field lysimeters to measure
    water passing through full-depth landfill covers. At the Cedar Rapids site in
    Marion, Iowa, test sections included topsoil over compacted clay and a separate
    monolithic soil cover. The site construction report places the test sections at
    the landfill in Marion and identifies a conventional cover with 600 mm of compacted
    clay beneath 600 mm of topsoil. At the Iowa site the monolithic cover transmitted
    an average of 159.6 mm of water per year (18.4% of precipitation). For the conventional
    compacted-soil cover, the corresponding average was 52 mm per year (6.0%). These
    are section-specific averages over the reported monitoring periods. Three heavy
    precipitation periods in the conventional compacted-soil section were each followed
    promptly by a peak in percolation, while measured soil water storage changed little.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Iowa cover comparison and the timing of percolation after three
    precipitation events.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both cover types, field location, unit and precipitation denominator.
  - Check the three events in Figure 8b and the datalogger gap before that sequence.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
limitations:
- One monitored section represented each design at this site. The covers differed
  in profile and vegetation, and monitoring gaps affected their records.
- The authors discuss both preferential flow and pulses through already wet soil.
  The measurements do not distinguish these mechanisms or quantify subsequent flow
  through buried waste.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T221853Z-leon-county-landfill-cover-soil
  relationship: The two existing graphs measure methane transformations in landfill-cover
    soils. The Iowa observations concern the hydrology of two cover profiles.
```
