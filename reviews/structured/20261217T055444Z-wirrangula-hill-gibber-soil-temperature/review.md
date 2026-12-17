# Daily temperature change with depth in the gibber plain soil at Wirrangula Hill

- Review: 20261217T055444Z-wirrangula-hill-gibber-soil-temperature
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:52:49.230274Z
- Finished UTC: 2026-12-17T05:54:44.949501Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In August 2009 the near-surface soil at Wirrangula Hill warmed and cooled each day while its temperature at 40 cm varied little. At the central station on 11 August the 2.5-cm trace spanned approximately 9–30 °C while the 40-cm trace remained near 18 °C. The paper also reports a daytime north–south contrast at 2.5 cm.

## Scope And Provenance

In-place soil temperature at 2.5 and 40 cm on the Wirrangula Hill gibber plain, South Australia, in August 2009.

Selection: Table I identifies the area as gibber, and section II.B describes stone pavement over soil on a large desert plain. The measured substrate was the underlying soil. This field study supplies a class-specific example independent of the GOLD 8082 source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ff43d2f41b55a05aa932b2c6b4f726c4a3942d2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1ae8ae7f23 | data/habitats/terrestrial/gibber_plain.yaml | generated | gibber plain desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1ae8ae7f23 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1ae8ae7f23 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1ae8ae7f23 | The native validation passed. |

## Scientific And Domain Assessments

### Depth and station differences in the daily thermal cycle of gibber plain soil

evidence: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

At Wirrangula Hill, South Australia, five stations monitored soil beneath the gibber pavement in August 2009. The researchers installed temperature probes horizontally at five depths. Readings taken every two minutes were averaged over 20 minutes. Figure 5 presents the 2.5- and 40-cm series. At the central station on 11 August 2009, soil at 2.5 cm warmed from approximately 9 °C to a daily peak near 30 °C. These are visual readings from the blue CEN trace in the upper panel of Figure 5. The horizontal axis gives calendar dates. At the same central station on 11 August, soil at 40 cm stayed near 18 °C through the pronounced shallow warming and cooling cycle. The lower panel of Figure 5 uses the same temperature scale and dates as the upper panel. Both curves are ground-probe measurements. The authors report daytime soil at 2.5 cm was 5–10 K warmer in the south than in the north. The shallow temperatures converged at night. At 40 cm the four stations outside the northwestern stream-belt station remained within 2 K of one another during the record.

## Findings

### F1: A field record resolves the daily temperature cycle at two depths beneath the gibber pavement

minor / open / confirmed; issue key: wirrangula-hill-gibber-soil-temperature.

At Wirrangula Hill, South Australia, five stations monitored soil beneath the gibber pavement in August 2009. The researchers installed temperature probes horizontally at five depths. Readings taken every two minutes were averaged over 20 minutes. Figure 5 presents the 2.5- and 40-cm series. At the central station on 11 August 2009, soil at 2.5 cm warmed from approximately 9 °C to a daily peak near 30 °C. These are visual readings from the blue CEN trace in the upper panel of Figure 5. The horizontal axis gives calendar dates. At the same central station on 11 August, soil at 40 cm stayed near 18 °C through the pronounced shallow warming and cooling cycle. The lower panel of Figure 5 uses the same temperature scale and dates as the upper panel. Both curves are ground-probe measurements. The authors report daytime soil at 2.5 cm was 5–10 K warmer in the south than in the north. The shallow temperatures converged at night. At 40 cm the four stations outside the northwestern stream-belt station remained within 2 K of one another during the record.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured central-station temperature cycle at both depths and the reported regional contrast at Wirrangula Hill.

- Verify the field soil and retain both existing graphs, their source distinctions, and their histories.
- Check the Figure 5 temperatures and depths, the 20-minute averaging and the regional northwest exception.
- Regenerate only the native owner and verify the projected graph, record, history and strict evidence scan.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/gibber_plain.yaml; Native identity and source attestation | supports | Table I identifies the area as gibber, and section II.B describes stone pavement over soil on a large desert plain. The measured substrate was the underlying soil. This field study supplies a class-specific example independent of the GOLD 8082 source. |
| E2 | https://doi.org/10.1109/TGRS.2013.2254121; Table I, site in section II.B and ground instruments in section II.D.2 | supports | At Wirrangula Hill, South Australia, five stations monitored soil beneath the gibber pavement in August 2009. The researchers installed temperature probes horizontally at five depths. Readings taken every two minutes were averaged over 20 minutes. Figure 5 presents the 2.5- and 40-cm series. |
| E3 | https://doi.org/10.1109/TGRS.2013.2254121; Figure 5 upper panel, central station CEN, 11 August 2009 | supports | At the central station on 11 August 2009, soil at 2.5 cm warmed from approximately 9 °C to a daily peak near 30 °C. These are visual readings from the blue CEN trace in the upper panel of Figure 5. The horizontal axis gives calendar dates. |
| E4 | https://doi.org/10.1109/TGRS.2013.2254121; Figure 5 lower panel, same station CEN and date | supports | At the same central station on 11 August, soil at 40 cm stayed near 18 °C through the pronounced shallow warming and cooling cycle. The lower panel of Figure 5 uses the same temperature scale and dates as the upper panel. Both curves are ground-probe measurements. |
| E5 | https://doi.org/10.1109/TGRS.2013.2254121; Section IV.B and Figure 5, regional station temperatures | supports | The authors report daytime soil at 2.5 cm was 5–10 K warmer in the south than in the north. The shallow temperatures converged at night. At 40 cm the four stations outside the northwestern stream-belt station remained within 2 K of one another during the record. |

## Limits And Additional Notes

- The five stations were deliberately located within one plain. Each curve represents a fixed monitoring location, with observations repeated over the dated study window. Figure 5 supplies no independent replicates at each station or uncertainty bars for its traces.
- The central daily endpoints are approximate readings from a plotted 20-minute average series. The axis labels give dates without exact times for these extrema. Horizontal separation among curves, sampling depth and daily changes describe observed physical differences; the study did not manipulate radiation, rock cover, surface compaction or soil moisture.
- The northwest station in a vegetated ephemeral-stream belt is included in Figure 5. The authors exclude it only when summarizing the spread at 40 cm. Brightness temperature from airborne or satellite instruments, surface infrared temperature and forward-model estimates are separate endpoints.
- GOLD 8082 supplies the gibber plain soil class. The monitored plain supplies a separate field example with five within-site stations. No specimen link to the source classification is documented. The prior resolved citation finding and both earlier graph contexts are retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T055444Z-wirrangula-hill-gibber-soil-temperature
kind: record
repository: CultureBotAI/HabitatMech
title: Daily temperature change with depth in the gibber plain soil at Wirrangula
  Hill
started_at: '2026-12-17T05:52:49.230274Z'
finished_at: '2026-12-17T05:54:44.949501Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original article, site description, ground instruments,
    both Figure 5 panels, the plotted central cycle and the explicitly qualified regional
    spread. An independent reader verified the central depths and northwestern exception.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In August 2009 the near-surface soil at Wirrangula Hill warmed and cooled
  each day while its temperature at 40 cm varied little. At the central station on
  11 August the 2.5-cm trace spanned approximately 9–30 °C while the 40-cm trace remained
  near 18 °C. The paper also reports a daytime north–south contrast at 2.5 cm.
source:
  git_revision: 4ff43d2f41b55a05aa932b2c6b4f726c4a3942d2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/gibber_plain.yaml
    sha256: b2d772ae7a913acd887e0c6ea7b06c4d87127c967d891c375904fe6ea174fbed
    role: target
  - path: reviews/structured/20261215T224414Z-arcoona-gibber-soil-field-saltation/review.yaml
    sha256: 3c572d52a315c761f6c1f896f5f2a441142c1de79acd9b8a29c606a017de719a
    role: context
targets:
- target_id: habitatmech:GOLD.1ae8ae7f23
  label: gibber plain desert soil
  path: data/habitats/terrestrial/gibber_plain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Authoritative study graph
scope:
  description: In-place soil temperature at 2.5 and 40 cm on the Wirrangula Hill gibber
    plain, South Australia, in August 2009.
  selection: Table I identifies the area as gibber, and section II.B describes stone
    pavement over soil on a large desert plain. The measured substrate was the underlying
    soil. This field study supplies a class-specific example independent of the GOLD
    8082 source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1ae8ae7f23
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/gibber_plain.yaml
  locator: Native identity and source attestation
  summary: Table I identifies the area as gibber, and section II.B describes stone
    pavement over soil on a large desert plain. The measured substrate was the underlying
    soil. This field study supplies a class-specific example independent of the GOLD
    8082 source.
  snapshot_sha256: b2d772ae7a913acd887e0c6ea7b06c4d87127c967d891c375904fe6ea174fbed
  accessed_at: '2026-12-17T05:54:44.949501Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1109/TGRS.2013.2254121
  locator: Table I, site in section II.B and ground instruments in section II.D.2
  summary: At Wirrangula Hill, South Australia, five stations monitored soil beneath
    the gibber pavement in August 2009. The researchers installed temperature probes
    horizontally at five depths. Readings taken every two minutes were averaged over
    20 minutes. Figure 5 presents the 2.5- and 40-cm series.
  snapshot_sha256: d7969ea36f110f265402bb4da6041e95c146e0f9d3bca25c9472a6d6bbf4988c
  accessed_at: '2026-12-17T05:54:44.949501Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1109/TGRS.2013.2254121
  locator: Figure 5 upper panel, central station CEN, 11 August 2009
  summary: At the central station on 11 August 2009, soil at 2.5 cm warmed from approximately
    9 °C to a daily peak near 30 °C. These are visual readings from the blue CEN trace
    in the upper panel of Figure 5. The horizontal axis gives calendar dates.
  snapshot_sha256: d7969ea36f110f265402bb4da6041e95c146e0f9d3bca25c9472a6d6bbf4988c
  accessed_at: '2026-12-17T05:54:44.949501Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1109/TGRS.2013.2254121
  locator: Figure 5 lower panel, same station CEN and date
  summary: At the same central station on 11 August, soil at 40 cm stayed near 18
    °C through the pronounced shallow warming and cooling cycle. The lower panel of
    Figure 5 uses the same temperature scale and dates as the upper panel. Both curves
    are ground-probe measurements.
  snapshot_sha256: d7969ea36f110f265402bb4da6041e95c146e0f9d3bca25c9472a6d6bbf4988c
  accessed_at: '2026-12-17T05:54:44.949501Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1109/TGRS.2013.2254121
  locator: Section IV.B and Figure 5, regional station temperatures
  summary: The authors report daytime soil at 2.5 cm was 5–10 K warmer in the south
    than in the north. The shallow temperatures converged at night. At 40 cm the four
    stations outside the northwestern stream-belt station remained within 2 K of one
    another during the record.
  snapshot_sha256: d7969ea36f110f265402bb4da6041e95c146e0f9d3bca25c9472a6d6bbf4988c
  accessed_at: '2026-12-17T05:54:44.949501Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/gibber_plain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/wirrangula-hill-gibber-soil-temperature/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/wirrangula-hill-gibber-soil-temperature/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/wirrangula-hill-gibber-soil-temperature/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth and station differences in the daily thermal cycle of gibber plain
    soil
  outcome: supported
  summary: At Wirrangula Hill, South Australia, five stations monitored soil beneath
    the gibber pavement in August 2009. The researchers installed temperature probes
    horizontally at five depths. Readings taken every two minutes were averaged over
    20 minutes. Figure 5 presents the 2.5- and 40-cm series. At the central station
    on 11 August 2009, soil at 2.5 cm warmed from approximately 9 °C to a daily peak
    near 30 °C. These are visual readings from the blue CEN trace in the upper panel
    of Figure 5. The horizontal axis gives calendar dates. At the same central station
    on 11 August, soil at 40 cm stayed near 18 °C through the pronounced shallow warming
    and cooling cycle. The lower panel of Figure 5 uses the same temperature scale
    and dates as the upper panel. Both curves are ground-probe measurements. The authors
    report daytime soil at 2.5 cm was 5–10 K warmer in the south than in the north.
    The shallow temperatures converged at night. At 40 cm the four stations outside
    the northwestern stream-belt station remained within 2 K of one another during
    the record.
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: wirrangula-hill-gibber-soil-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field record resolves the daily temperature cycle at two depths beneath
    the gibber pavement
  description: At Wirrangula Hill, South Australia, five stations monitored soil beneath
    the gibber pavement in August 2009. The researchers installed temperature probes
    horizontally at five depths. Readings taken every two minutes were averaged over
    20 minutes. Figure 5 presents the 2.5- and 40-cm series. At the central station
    on 11 August 2009, soil at 2.5 cm warmed from approximately 9 °C to a daily peak
    near 30 °C. These are visual readings from the blue CEN trace in the upper panel
    of Figure 5. The horizontal axis gives calendar dates. At the same central station
    on 11 August, soil at 40 cm stayed near 18 °C through the pronounced shallow warming
    and cooling cycle. The lower panel of Figure 5 uses the same temperature scale
    and dates as the upper panel. Both curves are ground-probe measurements. The authors
    report daytime soil at 2.5 cm was 5–10 K warmer in the south than in the north.
    The shallow temperatures converged at night. At 40 cm the four stations outside
    the northwestern stream-belt station remained within 2 K of one another during
    the record.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured central-station temperature cycle at both depths and
    the reported regional contrast at Wirrangula Hill.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the field soil and retain both existing graphs, their source distinctions,
    and their histories.
  - Check the Figure 5 temperatures and depths, the 20-minute averaging and the regional
    northwest exception.
  - Regenerate only the native owner and verify the projected graph, record, history
    and strict evidence scan.
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Authoritative study graph
limitations:
- The five stations were deliberately located within one plain. Each curve represents
  a fixed monitoring location, with observations repeated over the dated study window.
  Figure 5 supplies no independent replicates at each station or uncertainty bars
  for its traces.
- The central daily endpoints are approximate readings from a plotted 20-minute average
  series. The axis labels give dates without exact times for these extrema. Horizontal
  separation among curves, sampling depth and daily changes describe observed physical
  differences; the study did not manipulate radiation, rock cover, surface compaction
  or soil moisture.
- The northwest station in a vegetated ephemeral-stream belt is included in Figure
  5. The authors exclude it only when summarizing the spread at 40 cm. Brightness
  temperature from airborne or satellite instruments, surface infrared temperature
  and forward-model estimates are separate endpoints.
- GOLD 8082 supplies the gibber plain soil class. The monitored plain supplies a separate
  field example with five within-site stations. No specimen link to the source classification
  is documented. The prior resolved citation finding and both earlier graph contexts
  are retained.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224414Z-arcoona-gibber-soil-field-saltation
  relationship: The existing Jordaan microcosm and Arcoona optical wind study concern
    hydrogen consumption and the onset of particle movement. Rüdiger and colleagues
    measured the daily thermal response of in-place gibber plain soil.
```
