# Respiration and bacterial marker abundance after hydration of bare dune sand from Czołpino

- Review: 20261219T220438Z-czolpino-bare-dune-sand-hydration-and-community-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T22:03:53.930944Z
- Finished UTC: 2026-12-19T22:04:38.182124Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Hydrated native dune sand released more CO₂ than the combusted reference during the first five days on average in two laboratory experiments. A separate container showed an increase over time in bacterial marker concentration in the upper layer, with no detectable increase in the lower layer.

## Scope And Provenance

Methods §2.1–2.2. Two laboratory experiments hydrated the stored native dune sand and compared its CO₂ efflux to simultaneously hydrated, previously combusted sand. The 5-cm experiment used five native and two control containers. The 8-cm experiment used four native and three control containers. A third experiment followed the bacterial community in one separate 8-cm sand column.

Selection: Rychert et al. sampled bare mobile quartz dune sand at Czołpino on the Polish Baltic coast. Plants and biological crust did not stabilize the sand. Fine (100–250 µm) and medium (250–500 µm) sand comprised 26% and 74% of the material, respectively. Organic matter was 0.11 ± 0.02% (SD). The authors air-dried and sieved the sand and stored it for ten months before the laboratory experiments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cc58a379568b39ac231db824d43d87af4a821914.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000017 | data/habitats/terrestrial/sand.yaml | generated | sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000017 | The native validation passed. |
| overlay | passed | True | ENVO:01000017 | The native validation passed. |
| strict | passed | True | ENVO:01000017 | The native validation passed. |

## Scientific And Domain Assessments

### Respiration and bacterial marker abundance after hydration of bare dune sand from Czołpino

evidence: supported. Targets: ENVO:01000017.

Results §3.2. For 5-cm sand layers, the mean control-corrected CO₂ efflux over the first five days was 63.6 mg CO₂ m⁻² d⁻¹. The day 1, 3 and 5 means were 100 ± 32, 99 ± 21 and 77 ± 13 mg CO₂ m⁻² d⁻¹ (SD). Days 2, 4 and 6–10 did not differ significantly from zero. The same five native and two combusted-control containers were followed for ten days. Figure 2, lower panel, Methods §2.2 and Results §3.3. Across days 1–7 the bacterial 16S rRNA gene concentration in the top sand layer increased (R² = 0.36, P = 0.004). The plotted day 1 points were approximately 60–90 million copies cm⁻³ of sand and the visible day 7 points about 180–195 million. The same individual container supplied all sand samples for this experiment. Triplicate assays do not increase the container count.

## Findings

### F1: Respiration and resident bacterial responses in native bare terrestrial sand were missing

minor / open / confirmed; issue key: czolpino-bare-dune-sand-hydration-and-community-respiration.

Hydrated native dune sand released more CO₂ than the combusted reference during the first five days on average in two laboratory experiments. A separate container showed an increase over time in bacterial marker concentration in the upper layer, with no detectable increase in the lower layer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Czołpino bare terrestrial dune sand experiments and separate the aggregate bacterial marker trends from the respiration observations.

- Preserve the four prior studies and their history.
- Match the two independent gas experiments to the correct container counts, days, units and reference.
- Keep the marker trends in the single third container distinct from microbial flux and overlying-water measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sand.yaml; Exact ENVO sand material and terrestrial GOLD path | supports | Rychert et al. sampled bare mobile quartz dune sand at Czołpino on the Polish Baltic coast. Plants and biological crust did not stabilize the sand. Fine (100–250 µm) and medium (250–500 µm) sand comprised 26% and 74% of the material, respectively. Organic matter was 0.11 ± 0.02% (SD). The authors air-dried and sieved the sand and stored it for ten months before the laboratory experiments. |
| E2 | doi:10.1029/2021JG006404; Introduction, Methods §§2–2.2, Results §§3.1–3.3 and Figures 1–2 | supports | Methods §2.1–2.2. Two laboratory experiments hydrated the stored native dune sand and compared its CO₂ efflux to simultaneously hydrated, previously combusted sand. The 5-cm experiment used five native and two control containers. The 8-cm experiment used four native and three control containers. A third experiment followed the bacterial community in one separate 8-cm sand column. |
| E3 | doi:10.1029/2021JG006404; Published Figure 1 and Results §3.2, p. 5 | supports | Results §3.2. For 5-cm sand layers, the mean control-corrected CO₂ efflux over the first five days was 63.6 mg CO₂ m⁻² d⁻¹. The day 1, 3 and 5 means were 100 ± 32, 99 ± 21 and 77 ± 13 mg CO₂ m⁻² d⁻¹ (SD). Days 2, 4 and 6–10 did not differ significantly from zero. The same five native and two combusted-control containers were followed for ten days. Figure 1 and Results §3.2. For 8-cm sand layers the first five days averaged 67.6 mg CO₂ m⁻² d⁻¹ after subtraction of combusted controls. The day 2 mean was about 90 and the day 14 mean about 14 mg CO₂ m⁻² d⁻¹. Day 14 did not differ significantly from zero. Four native and three control containers supplied the repeated daily measurements. The tests shown concern individual corrected rates relative to zero. |
| E4 | doi:10.1029/2021JG006404; Published Figure 2 lower panel, p. 6 | supports | Figure 2, lower panel, Methods §2.2 and Results §3.3. Across days 1–7 the bacterial 16S rRNA gene concentration in the top sand layer increased (R² = 0.36, P = 0.004). The plotted day 1 points were approximately 60–90 million copies cm⁻³ of sand and the visible day 7 points about 180–195 million. The same individual container supplied all sand samples for this experiment. Triplicate assays do not increase the container count. Figure 2, lower panel. The bacterial 16S rRNA gene concentration in the bottom layer showed no statistically detectable increase across sampling days (P = 0.16). Both depths were sampled from the same 8-cm container. The measurement was marker copies per cm³ of sand. The upper and lower trends were tested separately, without a reported layer-by-time comparison. |
| E5 | reviews/structured/20261219T035206Z-helgoland-sand-grain-community-and-surface-relief/review.yaml; Previous evidence on subtidal Helgoland sand | supports | The Helgoland study concerns marine sediment and the grain-surface distribution of microbial markers. The Czołpino experiment used terrestrial bare dune sand. |

## Limits And Additional Notes

- The sand came from one dune locality. Field moisture, seasonal fluxes and replication across dunes were not measured. Drying, sieving and storage preceded the assays.
- All gas containers received water. There was no unhydrated native treatment. Combustion removed resident organisms and organic matter together. The authors used corrected gas release to estimate respiration. A separate microbial biomass or carbon-source partition for this efflux was not measured.
- Daily observations revisited the same containers. Sand thickness and container procedures differed between experiments, and the first-five-day averages have no reported test comparing layer thicknesses.
- Marker measurements came from one third container. They measure community DNA concentration rather than carbon release or a direct cell count. ATP was measured in the overlying water, a separate compartment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T220438Z-czolpino-bare-dune-sand-hydration-and-community-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration and bacterial marker abundance after hydration of bare dune sand
  from Czołpino
started_at: '2026-12-19T22:03:53.930944Z'
finished_at: '2026-12-19T22:04:38.182124Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published field material description, Methods, Results
    and both original figures. A second reader independently checked the gas measurements,
    the controls and the sand-specific marker trends.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Hydrated native dune sand released more CO₂ than the combusted reference
  during the first five days on average in two laboratory experiments. A separate
  container showed an increase over time in bacterial marker concentration in the
  upper layer, with no detectable increase in the lower layer.
source:
  git_revision: cc58a379568b39ac231db824d43d87af4a821914
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sand.yaml
    sha256: c6bde62eb0bd47d606c5d21ca7da4230b0e9d031df4dfc330616e490b032d1d3
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T035206Z-helgoland-sand-grain-community-and-surface-relief/review.yaml
    sha256: fc63252211b5c480d6ae6886e66ffa2f51efd9ba93cff37b28c4bb73a4324bff
    role: context
targets:
- target_id: ENVO:01000017
  label: sand
  path: data/habitats/terrestrial/sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
scope:
  description: Methods §2.1–2.2. Two laboratory experiments hydrated the stored native
    dune sand and compared its CO₂ efflux to simultaneously hydrated, previously combusted
    sand. The 5-cm experiment used five native and two control containers. The 8-cm
    experiment used four native and three control containers. A third experiment followed
    the bacterial community in one separate 8-cm sand column.
  selection: Rychert et al. sampled bare mobile quartz dune sand at Czołpino on the
    Polish Baltic coast. Plants and biological crust did not stabilize the sand. Fine
    (100–250 µm) and medium (250–500 µm) sand comprised 26% and 74% of the material,
    respectively. Organic matter was 0.11 ± 0.02% (SD). The authors air-dried and
    sieved the sand and stored it for ten months before the laboratory experiments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000017
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sand.yaml
  locator: Exact ENVO sand material and terrestrial GOLD path
  summary: Rychert et al. sampled bare mobile quartz dune sand at Czołpino on the
    Polish Baltic coast. Plants and biological crust did not stabilize the sand. Fine
    (100–250 µm) and medium (250–500 µm) sand comprised 26% and 74% of the material,
    respectively. Organic matter was 0.11 ± 0.02% (SD). The authors air-dried and
    sieved the sand and stored it for ten months before the laboratory experiments.
  snapshot_sha256: c6bde62eb0bd47d606c5d21ca7da4230b0e9d031df4dfc330616e490b032d1d3
  accessed_at: '2026-12-19T22:04:38.182124Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1029/2021JG006404
  locator: Introduction, Methods §§2–2.2, Results §§3.1–3.3 and Figures 1–2
  summary: Methods §2.1–2.2. Two laboratory experiments hydrated the stored native
    dune sand and compared its CO₂ efflux to simultaneously hydrated, previously combusted
    sand. The 5-cm experiment used five native and two control containers. The 8-cm
    experiment used four native and three control containers. A third experiment followed
    the bacterial community in one separate 8-cm sand column.
  snapshot_sha256: d866403f97704698a5ef359ad98469421b1b8bd70823204021470e76fd00c443
  accessed_at: '2026-12-19T22:04:38.182124Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1029/2021JG006404
  locator: Published Figure 1 and Results §3.2, p. 5
  summary: Results §3.2. For 5-cm sand layers, the mean control-corrected CO₂ efflux
    over the first five days was 63.6 mg CO₂ m⁻² d⁻¹. The day 1, 3 and 5 means were
    100 ± 32, 99 ± 21 and 77 ± 13 mg CO₂ m⁻² d⁻¹ (SD). Days 2, 4 and 6–10 did not
    differ significantly from zero. The same five native and two combusted-control
    containers were followed for ten days. Figure 1 and Results §3.2. For 8-cm sand
    layers the first five days averaged 67.6 mg CO₂ m⁻² d⁻¹ after subtraction of combusted
    controls. The day 2 mean was about 90 and the day 14 mean about 14 mg CO₂ m⁻²
    d⁻¹. Day 14 did not differ significantly from zero. Four native and three control
    containers supplied the repeated daily measurements. The tests shown concern individual
    corrected rates relative to zero.
  snapshot_sha256: f0434046a0caa946c86b06e9e19e2cb291d93a18d53b5ca5f0a9889f6b3a6b0b
  accessed_at: '2026-12-19T22:04:38.182124Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1029/2021JG006404
  locator: Published Figure 2 lower panel, p. 6
  summary: Figure 2, lower panel, Methods §2.2 and Results §3.3. Across days 1–7 the
    bacterial 16S rRNA gene concentration in the top sand layer increased (R² = 0.36,
    P = 0.004). The plotted day 1 points were approximately 60–90 million copies cm⁻³
    of sand and the visible day 7 points about 180–195 million. The same individual
    container supplied all sand samples for this experiment. Triplicate assays do
    not increase the container count. Figure 2, lower panel. The bacterial 16S rRNA
    gene concentration in the bottom layer showed no statistically detectable increase
    across sampling days (P = 0.16). Both depths were sampled from the same 8-cm container.
    The measurement was marker copies per cm³ of sand. The upper and lower trends
    were tested separately, without a reported layer-by-time comparison.
  snapshot_sha256: d487419a928fd67fd570673243c3ac39d787ca1da8ac1eed0f959dfaa008c0d8
  accessed_at: '2026-12-19T22:04:38.182124Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261219T035206Z-helgoland-sand-grain-community-and-surface-relief/review.yaml
  locator: Previous evidence on subtidal Helgoland sand
  summary: The Helgoland study concerns marine sediment and the grain-surface distribution
    of microbial markers. The Czołpino experiment used terrestrial bare dune sand.
  snapshot_sha256: fc63252211b5c480d6ae6886e66ffa2f51efd9ba93cff37b28c4bb73a4324bff
  accessed_at: '2026-12-19T22:04:38.182124Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/czolpino-bare-dune-sand-hydration-and-community-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/czolpino-bare-dune-sand-hydration-and-community-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/czolpino-bare-dune-sand-hydration-and-community-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Respiration and bacterial marker abundance after hydration of bare dune sand
    from Czołpino
  outcome: supported
  summary: Results §3.2. For 5-cm sand layers, the mean control-corrected CO₂ efflux
    over the first five days was 63.6 mg CO₂ m⁻² d⁻¹. The day 1, 3 and 5 means were
    100 ± 32, 99 ± 21 and 77 ± 13 mg CO₂ m⁻² d⁻¹ (SD). Days 2, 4 and 6–10 did not
    differ significantly from zero. The same five native and two combusted-control
    containers were followed for ten days. Figure 2, lower panel, Methods §2.2 and
    Results §3.3. Across days 1–7 the bacterial 16S rRNA gene concentration in the
    top sand layer increased (R² = 0.36, P = 0.004). The plotted day 1 points were
    approximately 60–90 million copies cm⁻³ of sand and the visible day 7 points about
    180–195 million. The same individual container supplied all sand samples for this
    experiment. Triplicate assays do not increase the container count.
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: czolpino-bare-dune-sand-hydration-and-community-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Respiration and resident bacterial responses in native bare terrestrial sand
    were missing
  description: Hydrated native dune sand released more CO₂ than the combusted reference
    during the first five days on average in two laboratory experiments. A separate
    container showed an increase over time in bacterial marker concentration in the
    upper layer, with no detectable increase in the lower layer.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Czołpino bare terrestrial dune sand experiments and separate
    the aggregate bacterial marker trends from the respiration observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four prior studies and their history.
  - Match the two independent gas experiments to the correct container counts, days,
    units and reference.
  - Keep the marker trends in the single third container distinct from microbial flux
    and overlying-water measurements.
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
limitations:
- The sand came from one dune locality. Field moisture, seasonal fluxes and replication
  across dunes were not measured. Drying, sieving and storage preceded the assays.
- All gas containers received water. There was no unhydrated native treatment. Combustion
  removed resident organisms and organic matter together. The authors used corrected
  gas release to estimate respiration. A separate microbial biomass or carbon-source
  partition for this efflux was not measured.
- Daily observations revisited the same containers. Sand thickness and container procedures
  differed between experiments, and the first-five-day averages have no reported test
  comparing layer thicknesses.
- Marker measurements came from one third container. They measure community DNA concentration
  rather than carbon release or a direct cell count. ATP was measured in the overlying
  water, a separate compartment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T035206Z-helgoland-sand-grain-community-and-surface-relief
  relationship: follows_up
```
