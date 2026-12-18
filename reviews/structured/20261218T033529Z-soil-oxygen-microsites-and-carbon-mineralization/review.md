# Quartz grain size, oxygen penetration and carbon mineralization in Woodburn topsoil

- Review: 20261218T033529Z-soil-oxygen-microsites-and-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:33:12.864643Z
- Finished UTC: 2026-12-18T03:35:29.173242Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At equal soil and quartz masses, finer quartz restricted oxygen penetration and lowered the rate of carbon mineralization in Woodburn topsoil reactors. Fine-quartz reactors produced 37% less CO₂ per day than coarse-quartz reactors.

## Scope And Provenance

The laboratory comparison of quartz grain sizes in Woodburn topsoil collected at 10–30 cm in Oregon.

Selection: The native record includes topsoil as an exact synonym. The experiment used the explicitly identified topsoil interval. The field survey also included deeper soil from three soil series.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f3a264dde1174ee564eae575ace967bcf33ddc5c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000059 | data/habitats/terrestrial/surface_soil.yaml | generated | surface soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:02000059 | The native validation passed. |
| overlay | passed | True | ENVO:02000059 | The native validation passed. |
| strict | passed | True | ENVO:02000059 | The native validation passed. |

## Scientific And Domain Assessments

### Quartz grain size, oxygen penetration and carbon mineralization in Woodburn topsoil

evidence: supported. Targets: ENVO:02000059.

Keiluweit and colleagues used Woodburn-series topsoil from the OSU Hyslop Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil collection interval was 10–30 cm. The investigators divided the same soil among flow reactors and mixed it 1:1 by mass with either coarse or fine quartz. The soil mixture lay beside a flow channel carrying oxygenated solution. Microelectrode profiles on day 35 showed shallower oxygen penetration into the soil mixed with fine quartz (25–45 µm) than into soil mixed with coarse quartz (150–250 µm). Figure 1a averages three profiles. The coarse-quartz reactors produced 23.0 ± 0.9 µmol C per day as CO₂. The fine-quartz reactors produced 14.5 ± 0.5 µmol C per day. The fitted rates differed by 37%. Figure 1b reports four replicate reactors per treatment. The investigators used the oxygen profiles to delimit aerated and anaerobic soil volume. Combining incubations, chemistry and mass balance, they estimated 91–94% lower carbon oxidation per unit volume in the anaerobic zone than in the aerobic zone across the two treatments.

## Findings

### F1: Woodburn topsoil has a controlled comparison of oxygen penetration and carbon mineralization

minor / open / confirmed; issue key: soil-oxygen-microsites-and-carbon-mineralization.

Keiluweit and colleagues used Woodburn-series topsoil from the OSU Hyslop Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil collection interval was 10–30 cm. The investigators divided the same soil among flow reactors and mixed it 1:1 by mass with either coarse or fine quartz. The soil mixture lay beside a flow channel carrying oxygenated solution. Microelectrode profiles on day 35 showed shallower oxygen penetration into the soil mixed with fine quartz (25–45 µm) than into soil mixed with coarse quartz (150–250 µm). Figure 1a averages three profiles. The coarse-quartz reactors produced 23.0 ± 0.9 µmol C per day as CO₂. The fine-quartz reactors produced 14.5 ± 0.5 µmol C per day. The fitted rates differed by 37%. Figure 1b reports four replicate reactors per treatment. The investigators used the oxygen profiles to delimit aerated and anaerobic soil volume. Combining incubations, chemistry and mass balance, they estimated 91–94% lower carbon oxidation per unit volume in the anaerobic zone than in the aerobic zone across the two treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Woodburn topsoil reactor comparison, with separate measurements of oxygen penetration, reactor-wide CO₂ production and estimated oxidation per unit volume.

- Verify the soil series, collection interval and quartz treatments in the methods.
- Check the units and slopes in Figure 1b, calculate the percentage change and read the volume-normalized contrast in Figure 2c.
- Verify that the three prior graphs, native soil identity and PREGO attestation survive regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_soil.yaml; Native identity and source attestation | supports | The native record includes topsoil as an exact synonym. The experiment used the explicitly identified topsoil interval. The field survey also included deeper soil from three soil series. |
| E2 | https://doi.org/10.1038/s41467-017-01406-6; Methods, site description and reactor experiments | supports | Keiluweit and colleagues used Woodburn-series topsoil from the OSU Hyslop Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil collection interval was 10–30 cm. |
| E3 | https://doi.org/10.1038/s41467-017-01406-6; Methods, reactor experiments and Figure 1 | supports | The investigators divided the same soil among flow reactors and mixed it 1:1 by mass with either coarse or fine quartz. The soil mixture lay beside a flow channel carrying oxygenated solution. |
| E4 | https://doi.org/10.1038/s41467-017-01406-6; Figure 1a and results on oxygen profiles | supports | Microelectrode profiles on day 35 showed shallower oxygen penetration into the soil mixed with fine quartz (25–45 µm) than into soil mixed with coarse quartz (150–250 µm). Figure 1a averages three profiles. |
| E5 | https://doi.org/10.1038/s41467-017-01406-6; Figure 1b, fitted slopes, and Figure 2a | supports | The coarse-quartz reactors produced 23.0 ± 0.9 µmol C per day as CO₂. The fine-quartz reactors produced 14.5 ± 0.5 µmol C per day. The fitted rates differed by 37%. Figure 1b reports four replicate reactors per treatment. |
| E6 | https://doi.org/10.1038/s41467-017-01406-6; Figure 2c and methods on aerobic and anaerobic processes | supports | The investigators used the oxygen profiles to delimit aerated and anaerobic soil volume. Combining incubations, chemistry and mass balance, they estimated 91–94% lower carbon oxidation per unit volume in the anaerobic zone than in the aerobic zone across the two treatments. |

## Limits And Additional Notes

- The reactors contained sieved, repacked soil mixed with quartz. The measured CO₂ rates apply to the reactor as a whole. They do not provide an in situ soil flux or annual field loss.
- The zone-specific respiration values use a mass balance. Microelectrodes measured oxygen at discrete positions. The climate projections and the three-series field comparison are outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T033529Z-soil-oxygen-microsites-and-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Quartz grain size, oxygen penetration and carbon mineralization in Woodburn
  topsoil
started_at: '2026-12-18T03:33:12.864643Z'
finished_at: '2026-12-18T03:35:29.173242Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full primary article, checked its soil identity and
    reconstructed the reactor contrast from the figure slopes. Verified the distinction
    between directly measured effluent and the zone-specific mass balance.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At equal soil and quartz masses, finer quartz restricted oxygen penetration
  and lowered the rate of carbon mineralization in Woodburn topsoil reactors. Fine-quartz
  reactors produced 37% less CO₂ per day than coarse-quartz reactors.
source:
  git_revision: f3a264dde1174ee564eae575ace967bcf33ddc5c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_soil.yaml
    sha256: e0e04a729302ac649a34f8b8282a298d55c650c0cc029c57e25c23e1a5f9bcd7
    role: target
  - path: reviews/structured/20261217T133526Z-butterwick-surface-soil-rainfall-and-sealing/review.yaml
    sha256: f0ed2be2fc0da337eb7535032337ebe50beddaeb40cb81d2e9f9de50c1a5b438
    role: context
targets:
- target_id: ENVO:02000059
  label: surface soil
  path: data/habitats/terrestrial/surface_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
scope:
  description: The laboratory comparison of quartz grain sizes in Woodburn topsoil
    collected at 10–30 cm in Oregon.
  selection: The native record includes topsoil as an exact synonym. The experiment
    used the explicitly identified topsoil interval. The field survey also included
    deeper soil from three soil series.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000059
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_soil.yaml
  locator: Native identity and source attestation
  summary: The native record includes topsoil as an exact synonym. The experiment
    used the explicitly identified topsoil interval. The field survey also included
    deeper soil from three soil series.
  snapshot_sha256: e0e04a729302ac649a34f8b8282a298d55c650c0cc029c57e25c23e1a5f9bcd7
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-017-01406-6
  locator: Methods, site description and reactor experiments
  summary: Keiluweit and colleagues used Woodburn-series topsoil from the OSU Hyslop
    Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil collection
    interval was 10–30 cm.
  snapshot_sha256: 983164ea11240b95fb32ac2d009b014f5912a6de8b01ba3ea97bf4e4c55ae926
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-017-01406-6
  locator: Methods, reactor experiments and Figure 1
  summary: The investigators divided the same soil among flow reactors and mixed it
    1:1 by mass with either coarse or fine quartz. The soil mixture lay beside a flow
    channel carrying oxygenated solution.
  snapshot_sha256: 10f6e660c2f8b6d53cd6d6e503f47cb0e40e18f27ced40dabd58a402a1af3a84
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-017-01406-6
  locator: Figure 1a and results on oxygen profiles
  summary: Microelectrode profiles on day 35 showed shallower oxygen penetration into
    the soil mixed with fine quartz (25–45 µm) than into soil mixed with coarse quartz
    (150–250 µm). Figure 1a averages three profiles.
  snapshot_sha256: 10f6e660c2f8b6d53cd6d6e503f47cb0e40e18f27ced40dabd58a402a1af3a84
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-017-01406-6
  locator: Figure 1b, fitted slopes, and Figure 2a
  summary: The coarse-quartz reactors produced 23.0 ± 0.9 µmol C per day as CO₂. The
    fine-quartz reactors produced 14.5 ± 0.5 µmol C per day. The fitted rates differed
    by 37%. Figure 1b reports four replicate reactors per treatment.
  snapshot_sha256: 10f6e660c2f8b6d53cd6d6e503f47cb0e40e18f27ced40dabd58a402a1af3a84
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-017-01406-6
  locator: Figure 2c and methods on aerobic and anaerobic processes
  summary: The investigators used the oxygen profiles to delimit aerated and anaerobic
    soil volume. Combining incubations, chemistry and mass balance, they estimated
    91–94% lower carbon oxidation per unit volume in the anaerobic zone than in the
    aerobic zone across the two treatments.
  snapshot_sha256: 10f6e660c2f8b6d53cd6d6e503f47cb0e40e18f27ced40dabd58a402a1af3a84
  accessed_at: '2026-12-18T03:35:29.173242Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/soil-oxygen-microsites-and-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/soil-oxygen-microsites-and-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/soil-oxygen-microsites-and-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Quartz grain size, oxygen penetration and carbon mineralization in Woodburn
    topsoil
  outcome: supported
  summary: Keiluweit and colleagues used Woodburn-series topsoil from the OSU Hyslop
    Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil collection
    interval was 10–30 cm. The investigators divided the same soil among flow reactors
    and mixed it 1:1 by mass with either coarse or fine quartz. The soil mixture lay
    beside a flow channel carrying oxygenated solution. Microelectrode profiles on
    day 35 showed shallower oxygen penetration into the soil mixed with fine quartz
    (25–45 µm) than into soil mixed with coarse quartz (150–250 µm). Figure 1a averages
    three profiles. The coarse-quartz reactors produced 23.0 ± 0.9 µmol C per day
    as CO₂. The fine-quartz reactors produced 14.5 ± 0.5 µmol C per day. The fitted
    rates differed by 37%. Figure 1b reports four replicate reactors per treatment.
    The investigators used the oxygen profiles to delimit aerated and anaerobic soil
    volume. Combining incubations, chemistry and mass balance, they estimated 91–94%
    lower carbon oxidation per unit volume in the anaerobic zone than in the aerobic
    zone across the two treatments.
  target_ids:
  - ENVO:02000059
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: soil-oxygen-microsites-and-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Woodburn topsoil has a controlled comparison of oxygen penetration and carbon
    mineralization
  description: Keiluweit and colleagues used Woodburn-series topsoil from the OSU
    Hyslop Field Research Laboratory in the Willamette Valley, Oregon. Their topsoil
    collection interval was 10–30 cm. The investigators divided the same soil among
    flow reactors and mixed it 1:1 by mass with either coarse or fine quartz. The
    soil mixture lay beside a flow channel carrying oxygenated solution. Microelectrode
    profiles on day 35 showed shallower oxygen penetration into the soil mixed with
    fine quartz (25–45 µm) than into soil mixed with coarse quartz (150–250 µm). Figure
    1a averages three profiles. The coarse-quartz reactors produced 23.0 ± 0.9 µmol
    C per day as CO₂. The fine-quartz reactors produced 14.5 ± 0.5 µmol C per day.
    The fitted rates differed by 37%. Figure 1b reports four replicate reactors per
    treatment. The investigators used the oxygen profiles to delimit aerated and anaerobic
    soil volume. Combining incubations, chemistry and mass balance, they estimated
    91–94% lower carbon oxidation per unit volume in the anaerobic zone than in the
    aerobic zone across the two treatments.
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
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Woodburn topsoil reactor comparison, with separate measurements
    of oxygen penetration, reactor-wide CO₂ production and estimated oxidation per
    unit volume.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the soil series, collection interval and quartz treatments in the methods.
  - Check the units and slopes in Figure 1b, calculate the percentage change and read
    the volume-normalized contrast in Figure 2c.
  - Verify that the three prior graphs, native soil identity and PREGO attestation
    survive regeneration.
  target_ids:
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
limitations:
- The reactors contained sieved, repacked soil mixed with quartz. The measured CO₂
  rates apply to the reactor as a whole. They do not provide an in situ soil flux
  or annual field loss.
- The zone-specific respiration values use a mass balance. Microelectrodes measured
  oxygen at discrete positions. The climate projections and the three-series field
  comparison are outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T133526Z-butterwick-surface-soil-rainfall-and-sealing
  relationship: The earlier review documents the separate Butterwick surface-seal
    experiment.
```
