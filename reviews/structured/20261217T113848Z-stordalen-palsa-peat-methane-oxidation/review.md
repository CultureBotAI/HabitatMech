# Methane supply and potential methane oxidation in active-layer peat from a Stordalen palsa

- Review: 20261217T113848Z-stordalen-palsa-peat-methane-oxidation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:36:36.401802Z
- Finished UTC: 2026-12-17T11:38:48.884551Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Peat collected above the frozen core of a thawing palsa at Stordalen oxidized methane faster when more methane was available in the incubation headspace. The response was measured in peat from 5–12 cm depth.

## Scope And Provenance

Methane supply and potential oxidation in active-layer peat from the thawing P2 palsa.

Selection: The native GOLD path identifies peat soil from a palsa, a mound with a perennially frozen core. The thawing P2 palsa at Stordalen Mire was a separate site from the collapsed palsa, bog and fen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 30ac58cdc6c333e4a7ea941f1347710f3202c097.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |

## Scientific And Domain Assessments

### Methane supply and microbial methane oxidation potential in palsa peat

evidence: supported. Targets: habitatmech:GOLD.4ea90c256b.

Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They collected an additional set of three cores for the variable-methane experiment. At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for the concentration-response experiment. The authors varied initial headspace methane over six nominal concentrations at 10 °C. Each point in Figure 2A is a rate calculated from the decrease in headspace methane over 12 hours, per gram dry peat. The archive contains 23 individual palsa rate estimates. For the six P2 observations starting between 180 and 233 ppm methane, potential oxidation ranged from 0.0024 to 0.0185 µg methane per g dry peat per hour. For the three highest starting concentrations, 6,190–7,349 ppm, rates were 0.637–1.101 in the same units. The full concentration series showed a positive relationship (P &lt; 0.05).

## Findings

### F1: Stordalen palsa peat shows greater potential methane oxidation with higher methane supply

minor / open / confirmed; issue key: stordalen-palsa-peat-methane-oxidation.

Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They collected an additional set of three cores for the variable-methane experiment. At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for the concentration-response experiment. The authors varied initial headspace methane over six nominal concentrations at 10 °C. Each point in Figure 2A is a rate calculated from the decrease in headspace methane over 12 hours, per gram dry peat. The archive contains 23 individual palsa rate estimates. For the six P2 observations starting between 180 and 233 ppm methane, potential oxidation ranged from 0.0024 to 0.0185 µg methane per g dry peat per hour. For the three highest starting concentrations, 6,190–7,349 ppm, rates were 0.637–1.101 in the same units. The full concentration series showed a positive relationship (P &lt; 0.05).

## Recommended Actions And Acceptance Checks

### ACT1

Add the concentration response of potential methane oxidation in Stordalen active-layer palsa peat.

- Verify the sampled P2 depth, site replication, and separate soil and incubation conditions.
- Check the range of individual observations from the archived experiment-one palsa rows against Figure 2A and its statistical scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa__47f5bccc.yaml; Native identity and source attestation | supports | The native GOLD path identifies peat soil from a palsa, a mound with a perennially frozen core. The thawing P2 palsa at Stordalen Mire was a separate site from the collapsed palsa, bog and fen. |
| E2 | https://doi.org/10.1029/2019JG005526; Sections 2.1–2.3 and Table 1, site conditions and P2 peat sampling depth | supports | Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They collected an additional set of three cores for the variable-methane experiment. At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for the concentration-response experiment. |
| E3 | https://doi.org/10.1029/2019JG005526; Sections 2.3 and 3.2, Figure 2A with time and units | supports | The authors varied initial headspace methane over six nominal concentrations at 10 °C. Each point in Figure 2A is a rate calculated from the decrease in headspace methane over 12 hours, per gram dry peat. The archive contains 23 individual palsa rate estimates. |
| E4 | https://doi.org/10.1029/2019JG005526; Authors’ IsoGenie dataset 0068, Concentration_Experiment1_CPerryman.csv, 23 palsa rows | supports | For the six P2 observations starting between 180 and 233 ppm methane, potential oxidation ranged from 0.0024 to 0.0185 µg methane per g dry peat per hour. For the three highest starting concentrations, 6,190–7,349 ppm, rates were 0.637–1.101 in the same units. The full concentration series showed a positive relationship (P &lt; 0.05). Archive location https://emerge-01p.asc.ohio-state.edu/datasources/0068_CH4Oxidation_AdditionalExperiments |
| E5 | https://doi.org/10.1029/2019JG005526; IsoGenie project README, concentration experiment one variable definitions and sampling year | supports | The low and high intervals summarize actual starting concentrations. Their six and three individual rate estimates are subsamples from one palsa, and the reported concentration test covers the full series. No pairwise test or independent field replication is assigned to those two intervals. |

## Limits And Additional Notes

- The three field measurements at each of the intact and thawing palsas describe conditions that July. The sampled peat lay above the frozen core. The two spatial observations cannot determine a rate of thaw over time.
- The incubation rates estimate headspace methane loss. The study does not directly determine field surface flux, the organism responsible in each sample or the fate of the consumed methane carbon.
- The low and high intervals summarize actual starting concentrations. Their six and three individual rate estimates are subsamples from one palsa, and the reported concentration test covers the full series. No pairwise test or independent field replication is assigned to those two intervals.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T113848Z-stordalen-palsa-peat-methane-oxidation
kind: record
repository: CultureBotAI/HabitatMech
title: Methane supply and potential methane oxidation in active-layer peat from a
  Stordalen palsa
started_at: '2026-12-17T11:36:36.401802Z'
finished_at: '2026-12-17T11:38:48.884551Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article and independently reduced the archived
    concentration and rate measurements. A second reader verified the sampled compartment,
    replication, Fig. 2A range and fitted relationship.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Peat collected above the frozen core of a thawing palsa at Stordalen oxidized
  methane faster when more methane was available in the incubation headspace. The
  response was measured in peat from 5–12 cm depth.
source:
  git_revision: 30ac58cdc6c333e4a7ea941f1347710f3202c097
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: 712b32962292022ae0bc14203753b4be55660d2b3ea056e92144fafda5c494d9
    role: target
  - path: reviews/structured/20261215T194259Z-vaisjeaggi-palsa-peat/review.yaml
    sha256: e44e29653b93b609660051aa292b928bf852e574d19ec7a2b70346c7d7b125cb
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  label: peat palsa soil
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
scope:
  description: Methane supply and potential oxidation in active-layer peat from the
    thawing P2 palsa.
  selection: The native GOLD path identifies peat soil from a palsa, a mound with
    a perennially frozen core. The thawing P2 palsa at Stordalen Mire was a separate
    site from the collapsed palsa, bog and fen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa__47f5bccc.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path identifies peat soil from a palsa, a mound with a
    perennially frozen core. The thawing P2 palsa at Stordalen Mire was a separate
    site from the collapsed palsa, bog and fen.
  snapshot_sha256: 712b32962292022ae0bc14203753b4be55660d2b3ea056e92144fafda5c494d9
  accessed_at: '2026-12-17T11:38:48.884551Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2019JG005526
  locator: Sections 2.1–2.3 and Table 1, site conditions and P2 peat sampling depth
  summary: Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing
    palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They
    collected an additional set of three cores for the variable-methane experiment.
    At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature
    at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the
    corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for
    the concentration-response experiment.
  snapshot_sha256: dc7f89a79e7a65b20924fcd51bf2739c02c00d9eab28ccfa0f4c836f3238839b
  accessed_at: '2026-12-17T11:38:48.884551Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2019JG005526
  locator: Sections 2.3 and 3.2, Figure 2A with time and units
  summary: The authors varied initial headspace methane over six nominal concentrations
    at 10 °C. Each point in Figure 2A is a rate calculated from the decrease in headspace
    methane over 12 hours, per gram dry peat. The archive contains 23 individual palsa
    rate estimates.
  snapshot_sha256: dc7f89a79e7a65b20924fcd51bf2739c02c00d9eab28ccfa0f4c836f3238839b
  accessed_at: '2026-12-17T11:38:48.884551Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2019JG005526
  locator: Authors’ IsoGenie dataset 0068, Concentration_Experiment1_CPerryman.csv,
    23 palsa rows
  summary: For the six P2 observations starting between 180 and 233 ppm methane, potential
    oxidation ranged from 0.0024 to 0.0185 µg methane per g dry peat per hour. For
    the three highest starting concentrations, 6,190–7,349 ppm, rates were 0.637–1.101
    in the same units. The full concentration series showed a positive relationship
    (P < 0.05). Archive location https://emerge-01p.asc.ohio-state.edu/datasources/0068_CH4Oxidation_AdditionalExperiments
  snapshot_sha256: d069f1aa67e51c31094eefae48d75c1b48d06ba9df8bc009232e8a5e3114c654
  accessed_at: '2026-12-17T11:38:48.884551Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2019JG005526
  locator: IsoGenie project README, concentration experiment one variable definitions
    and sampling year
  summary: The low and high intervals summarize actual starting concentrations. Their
    six and three individual rate estimates are subsamples from one palsa, and the
    reported concentration test covers the full series. No pairwise test or independent
    field replication is assigned to those two intervals.
  snapshot_sha256: 8a32aa7a8e0feb92a6bc0642498c193ceaff24f2e4ead3c4615e16f977f6d1e4
  accessed_at: '2026-12-17T11:38:48.884551Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa__47f5bccc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stordalen-palsa-peat-methane-oxidation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stordalen-palsa-peat-methane-oxidation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stordalen-palsa-peat-methane-oxidation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane supply and microbial methane oxidation potential in palsa peat
  outcome: supported
  summary: Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing
    palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They
    collected an additional set of three cores for the variable-methane experiment.
    At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature
    at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the
    corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for
    the concentration-response experiment. The authors varied initial headspace methane
    over six nominal concentrations at 10 °C. Each point in Figure 2A is a rate calculated
    from the decrease in headspace methane over 12 hours, per gram dry peat. The archive
    contains 23 individual palsa rate estimates. For the six P2 observations starting
    between 180 and 233 ppm methane, potential oxidation ranged from 0.0024 to 0.0185
    µg methane per g dry peat per hour. For the three highest starting concentrations,
    6,190–7,349 ppm, rates were 0.637–1.101 in the same units. The full concentration
    series showed a positive relationship (P < 0.05).
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: stordalen-palsa-peat-methane-oxidation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Stordalen palsa peat shows greater potential methane oxidation with higher
    methane supply
  description: Perryman and colleagues sampled active-layer peat at 5–12 cm in a thawing
    palsa (P2) at Stordalen Mire near Abisko in northern Sweden in July 2017. They
    collected an additional set of three cores for the variable-methane experiment.
    At P2, July thaw depth averaged 35 ± 2.4 cm across three observations, and temperature
    at 10 cm averaged 9.6 ± 0.4 °C (mean ± SD). At the separate intact palsa P1 the
    corresponding values were 24 ± 2.7 cm and 5.6 ± 0.7 °C. P2 supplied the peat for
    the concentration-response experiment. The authors varied initial headspace methane
    over six nominal concentrations at 10 °C. Each point in Figure 2A is a rate calculated
    from the decrease in headspace methane over 12 hours, per gram dry peat. The archive
    contains 23 individual palsa rate estimates. For the six P2 observations starting
    between 180 and 233 ppm methane, potential oxidation ranged from 0.0024 to 0.0185
    µg methane per g dry peat per hour. For the three highest starting concentrations,
    6,190–7,349 ppm, rates were 0.637–1.101 in the same units. The full concentration
    series showed a positive relationship (P < 0.05).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the concentration response of potential methane oxidation in Stordalen
    active-layer palsa peat.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the sampled P2 depth, site replication, and separate soil and incubation
    conditions.
  - Check the range of individual observations from the archived experiment-one palsa
    rows against Figure 2A and its statistical scope.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
limitations:
- The three field measurements at each of the intact and thawing palsas describe conditions
  that July. The sampled peat lay above the frozen core. The two spatial observations
  cannot determine a rate of thaw over time.
- The incubation rates estimate headspace methane loss. The study does not directly
  determine field surface flux, the organism responsible in each sample or the fate
  of the consumed methane carbon.
- The low and high intervals summarize actual starting concentrations. Their six and
  three individual rate estimates are subsamples from one palsa, and the reported
  concentration test covers the full series. No pairwise test or independent field
  replication is assigned to those two intervals.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T194259Z-vaisjeaggi-palsa-peat
  relationship: follows_up
```
