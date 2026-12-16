# Irrigation salinity increased soil salinity in a loam cotton field near Shihezi

- Review: 20261216T155109Z-shihezi-loam-irrigation-salinity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:50:12.773746Z
- Finished UTC: 2026-12-16T15:51:09.710176Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Over two cotton seasons near Shihezi, saline irrigation produced higher measured conductivity in soil extracts and larger estimated seasonal gains in profile salt storage than low-salinity irrigation at the same quota. Each treatment had one plot in each of four blocks.

## Scope And Provenance

Two full-quota irrigation arms at a field with measured loam topsoil in northern Xinjiang.

Selection: GOLD node 4242 denotes agricultural land with loam soil, with one frozen organism assertion. At Shihezi, Wang reports a cultivated cotton field with loam in the upper 60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents an independent field example of the named land type. Its field plots and soil samples do not identify the historic GOLD organism or change the existing source count.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.41a1abb4c2 | data/habitats/terrestrial/agricultural_land.yaml | generated | loam agricultural land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.41a1abb4c2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.41a1abb4c2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.41a1abb4c2 | The native validation passed. |

## Scientific And Domain Assessments

### Cotton-field soil salinity and profile salt storage under two irrigation water salinities

evidence: supported. Targets: habitatmech:GOLD.41a1abb4c2.

Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44% silt and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized complete blocks each had one plot for every combination of three water salinities and two irrigation quotas. The same 24 plots retained their treatments in 2024 and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500 mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity water 6.8 and 7.2 dS/m, respectively. At full irrigation quota, seasonal mean soil-extract conductivity under film in the upper 60 cm was 3.42 ± 0.23 versus 4.62 ± 0.43 dS/m in 2024, and 3.04 ± 0.21 versus 6.16 ± 0.06 in 2025, for lower- and higher-salinity irrigation, respectively (means ± SE; four plots per treatment). Conductivity was measured on saturated-paste extracts at 25 °C. Five sampling dates contributed to the time-weighted seasonal mean. Table 2 gives separate Tukey groups for the lower and higher salinity treatments in both years (P &lt; 0.05). In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase in stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6 versus 18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at full quota (means ± SE; four plots per treatment). The authors calculated the change from measured extract conductivity, layer thickness, bulk density and a fixed conductivity-to-salt conversion. They weighted covered and uncovered soil by area (90% and 10%). The two treatments had different Tukey groups within each season (P &lt; 0.05).

## Findings

### F1: The Shihezi experiment supplies a direct field irrigation comparison in confirmed loam

minor / open / confirmed; issue key: shihezi-loam-irrigation-salinity.

Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44% silt and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized complete blocks each had one plot for every combination of three water salinities and two irrigation quotas. The same 24 plots retained their treatments in 2024 and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500 mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity water 6.8 and 7.2 dS/m, respectively. At full irrigation quota, seasonal mean soil-extract conductivity under film in the upper 60 cm was 3.42 ± 0.23 versus 4.62 ± 0.43 dS/m in 2024, and 3.04 ± 0.21 versus 6.16 ± 0.06 in 2025, for lower- and higher-salinity irrigation, respectively (means ± SE; four plots per treatment). Conductivity was measured on saturated-paste extracts at 25 °C. Five sampling dates contributed to the time-weighted seasonal mean. Table 2 gives separate Tukey groups for the lower and higher salinity treatments in both years (P &lt; 0.05). In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase in stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6 versus 18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at full quota (means ± SE; four plots per treatment). The authors calculated the change from measured extract conductivity, layer thickness, bulk density and a fixed conductivity-to-salt conversion. They weighted covered and uncovered soil by area (90% and 10%). The two treatments had different Tukey groups within each season (P &lt; 0.05).

## Recommended Actions And Acceptance Checks

### ACT1

Append the full-quota Shihezi field irrigation comparison to the loam agricultural land record.

- Confirm measured particle fractions, field ownership, randomized blocks and repeated years.
- Read the Table 1 water conductivity and quota by treatment; read Table 2 soil-extract conductivity, plot n, Tukey groups and standard errors.
- Reconcile the estimated seasonal 0–100 cm stock with the measured 0–60 cm conductivity and preserve the prior Hangzhou graph and historical member.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land.yaml; Native identity and source attestation | supports | GOLD node 4242 denotes agricultural land with loam soil, with one frozen organism assertion. At Shihezi, Wang reports a cultivated cotton field with loam in the upper 60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents an independent field example of the named land type. Its field plots and soil samples do not identify the historic GOLD organism or change the existing source count. |
| E2 | https://doi.org/10.3390/w18222880; Sections 2.1–2.3 and Table 1, pp. 3–6. Soil texture, plot design, measured irrigation water conductivity and seasonal irrigation. | supports | Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44% silt and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized complete blocks each had one plot for every combination of three water salinities and two irrigation quotas. The same 24 plots retained their treatments in 2024 and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500 mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity water 6.8 and 7.2 dS/m, respectively. |
| E3 | https://doi.org/10.3390/w18222880; Table 2, p. 5, ECe-rz columns for S1W100 and S7W100 in 2024 and 2025. Section 2.3, soil extraction and sampling. | supports | At full irrigation quota, seasonal mean soil-extract conductivity under film in the upper 60 cm was 3.42 ± 0.23 versus 4.62 ± 0.43 dS/m in 2024, and 3.04 ± 0.21 versus 6.16 ± 0.06 in 2025, for lower- and higher-salinity irrigation, respectively (means ± SE; four plots per treatment). Conductivity was measured on saturated-paste extracts at 25 °C. Five sampling dates contributed to the time-weighted seasonal mean. Table 2 gives separate Tukey groups for the lower and higher salinity treatments in both years (P &lt; 0.05). |
| E4 | https://doi.org/10.3390/w18222880; Table 2, p. 5, ΔSS columns for S1W100 and S7W100. Section 2.5, equation 3 and weighting of covered and bare strips. | supports | In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase in stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6 versus 18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at full quota (means ± SE; four plots per treatment). The authors calculated the change from measured extract conductivity, layer thickness, bulk density and a fixed conductivity-to-salt conversion. They weighted covered and uncovered soil by area (90% and 10%). The two treatments had different Tukey groups within each season (P &lt; 0.05). |

## Limits And Additional Notes

- The four field plots per treatment, one per block, supplied independent treatment replicates at one site. The same plots were followed in both years. At each depth and position, three auger cores within a plot were pooled before analysis.
- The five sampling dates cover the in-film 0–60 cm soil. Full profiles sampled separately before sowing and at harvest include the bare strips and reach 100 cm. The paper gives the particle-size distribution specifically for 0–60 cm. The subsoil is part of the same field profile; its deeper intervals are not assigned a texture class here.
- The full quota treatments compared two irrigation waters with different ion mixtures. All plots also received 30 mm of fresh water at emergence and 200 mm of fresh water after the 2024 harvest. Results do not isolate a single ion.
- The profile storage change uses the original fixed 0.256 g/kg per dS/m conversion and is an estimated mass per land area, distinct from measured extract conductivity. No drainage-water salt flux, long-term steady state or microbial response is asserted.
- GOLD node 4242 denotes agricultural land with loam soil, with one frozen organism assertion. At Shihezi, Wang reports a cultivated cotton field with loam in the upper 60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents an independent field example of the named land type. Its field plots and soil samples do not identify the historic GOLD organism or change the existing source count.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T155109Z-shihezi-loam-irrigation-salinity
kind: record
repository: CultureBotAI/HabitatMech
title: Irrigation salinity increased soil salinity in a loam cotton field near Shihezi
started_at: '2026-12-16T15:50:12.773746Z'
finished_at: '2026-12-16T15:51:09.710176Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher PDF and verified Tables 1 and 2, soil texture,
    measurement definitions, replicate structure and statistics against an independent
    readback.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Over two cotton seasons near Shihezi, saline irrigation produced higher measured
  conductivity in soil extracts and larger estimated seasonal gains in profile salt
  storage than low-salinity irrigation at the same quota. Each treatment had one plot
  in each of four blocks.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land.yaml
    sha256: add7847b1bde06b24aaae004fe981a90dc5330e1c98d909942e2a57aa4dabbad
    role: target
  - path: reviews/structured/20261211T192937Z-agricultural-land-sampled-soil-dcd/review.yaml
    sha256: 9e10069f64436bd0ca7ad374e1aced4de51fd99fb132990579731ff845049f18
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.41a1abb4c2
  label: loam agricultural land
  path: data/habitats/terrestrial/agricultural_land.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land.yaml
    role: Authoritative study graph
scope:
  description: Two full-quota irrigation arms at a field with measured loam topsoil
    in northern Xinjiang.
  selection: GOLD node 4242 denotes agricultural land with loam soil, with one frozen
    organism assertion. At Shihezi, Wang reports a cultivated cotton field with loam
    in the upper 60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents
    an independent field example of the named land type. Its field plots and soil
    samples do not identify the historic GOLD organism or change the existing source
    count.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.41a1abb4c2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land.yaml
  locator: Native identity and source attestation
  summary: GOLD node 4242 denotes agricultural land with loam soil, with one frozen
    organism assertion. At Shihezi, Wang reports a cultivated cotton field with loam
    in the upper 60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents
    an independent field example of the named land type. Its field plots and soil
    samples do not identify the historic GOLD organism or change the existing source
    count.
  snapshot_sha256: add7847b1bde06b24aaae004fe981a90dc5330e1c98d909942e2a57aa4dabbad
  accessed_at: '2026-12-16T15:51:09.710176Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w18222880
  locator: Sections 2.1–2.3 and Table 1, pp. 3–6. Soil texture, plot design, measured
    irrigation water conductivity and seasonal irrigation.
  summary: Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44% silt
    and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized
    complete blocks each had one plot for every combination of three water salinities
    and two irrigation quotas. The same 24 plots retained their treatments in 2024
    and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500
    mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity
    water 6.8 and 7.2 dS/m, respectively.
  snapshot_sha256: e1b4821fe3f44571d5ef32890f35ed22bde88be6a7fc3df4c3cdbcf64f2370e8
  accessed_at: '2026-12-16T15:51:09.710176Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/w18222880
  locator: Table 2, p. 5, ECe-rz columns for S1W100 and S7W100 in 2024 and 2025. Section
    2.3, soil extraction and sampling.
  summary: At full irrigation quota, seasonal mean soil-extract conductivity under
    film in the upper 60 cm was 3.42 ± 0.23 versus 4.62 ± 0.43 dS/m in 2024, and 3.04
    ± 0.21 versus 6.16 ± 0.06 in 2025, for lower- and higher-salinity irrigation,
    respectively (means ± SE; four plots per treatment). Conductivity was measured
    on saturated-paste extracts at 25 °C. Five sampling dates contributed to the time-weighted
    seasonal mean. Table 2 gives separate Tukey groups for the lower and higher salinity
    treatments in both years (P < 0.05).
  snapshot_sha256: e554e366cde0da39f0efa224068e90510bfc20261e62879697751594b2de0df6
  accessed_at: '2026-12-16T15:51:09.710176Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/w18222880
  locator: Table 2, p. 5, ΔSS columns for S1W100 and S7W100. Section 2.5, equation
    3 and weighting of covered and bare strips.
  summary: In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase
    in stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6
    versus 18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at
    full quota (means ± SE; four plots per treatment). The authors calculated the
    change from measured extract conductivity, layer thickness, bulk density and a
    fixed conductivity-to-salt conversion. They weighted covered and uncovered soil
    by area (90% and 10%). The two treatments had different Tukey groups within each
    season (P < 0.05).
  snapshot_sha256: e554e366cde0da39f0efa224068e90510bfc20261e62879697751594b2de0df6
  accessed_at: '2026-12-16T15:51:09.710176Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/shihezi-loam-irrigation-salinity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/shihezi-loam-irrigation-salinity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/shihezi-loam-irrigation-salinity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cotton-field soil salinity and profile salt storage under two irrigation
    water salinities
  outcome: supported
  summary: Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44% silt
    and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized
    complete blocks each had one plot for every combination of three water salinities
    and two irrigation quotas. The same 24 plots retained their treatments in 2024
    and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500
    mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity
    water 6.8 and 7.2 dS/m, respectively. At full irrigation quota, seasonal mean
    soil-extract conductivity under film in the upper 60 cm was 3.42 ± 0.23 versus
    4.62 ± 0.43 dS/m in 2024, and 3.04 ± 0.21 versus 6.16 ± 0.06 in 2025, for lower-
    and higher-salinity irrigation, respectively (means ± SE; four plots per treatment).
    Conductivity was measured on saturated-paste extracts at 25 °C. Five sampling
    dates contributed to the time-weighted seasonal mean. Table 2 gives separate Tukey
    groups for the lower and higher salinity treatments in both years (P < 0.05).
    In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase in
    stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6 versus
    18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at full quota
    (means ± SE; four plots per treatment). The authors calculated the change from
    measured extract conductivity, layer thickness, bulk density and a fixed conductivity-to-salt
    conversion. They weighted covered and uncovered soil by area (90% and 10%). The
    two treatments had different Tukey groups within each season (P < 0.05).
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: shihezi-loam-irrigation-salinity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Shihezi experiment supplies a direct field irrigation comparison in confirmed
    loam
  description: Near Shihezi, northern Xinjiang, a cotton field with 38% sand, 44%
    silt and 18% clay in the upper 60 cm was drip irrigated under film. Four randomized
    complete blocks each had one plot for every combination of three water salinities
    and two irrigation quotas. The same 24 plots retained their treatments in 2024
    and 2025. At full quota, the paired treatments received 460 mm in 2024 and 500
    mm in 2025. The lower-salinity water measured 0.9 dS/m both years and the higher-salinity
    water 6.8 and 7.2 dS/m, respectively. At full irrigation quota, seasonal mean
    soil-extract conductivity under film in the upper 60 cm was 3.42 ± 0.23 versus
    4.62 ± 0.43 dS/m in 2024, and 3.04 ± 0.21 versus 6.16 ± 0.06 in 2025, for lower-
    and higher-salinity irrigation, respectively (means ± SE; four plots per treatment).
    Conductivity was measured on saturated-paste extracts at 25 °C. Five sampling
    dates contributed to the time-weighted seasonal mean. Table 2 gives separate Tukey
    groups for the lower and higher salinity treatments in both years (P < 0.05).
    In the 0–100 cm soil profile, the estimated pre-sowing to harvest increase in
    stored salt averaged 1.6 ± 0.7 versus 17.2 ± 0.6 t/ha in 2024 and 2.5 ± 0.6 versus
    18.8 ± 0.5 t/ha in 2025, under lower- and higher-salinity irrigation at full quota
    (means ± SE; four plots per treatment). The authors calculated the change from
    measured extract conductivity, layer thickness, bulk density and a fixed conductivity-to-salt
    conversion. They weighted covered and uncovered soil by area (90% and 10%). The
    two treatments had different Tukey groups within each season (P < 0.05).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the full-quota Shihezi field irrigation comparison to the loam
    agricultural land record.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm measured particle fractions, field ownership, randomized blocks and repeated
    years.
  - Read the Table 1 water conductivity and quota by treatment; read Table 2 soil-extract
    conductivity, plot n, Tukey groups and standard errors.
  - Reconcile the estimated seasonal 0–100 cm stock with the measured 0–60 cm conductivity
    and preserve the prior Hangzhou graph and historical member.
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land.yaml
    role: Authoritative study graph
limitations:
- The four field plots per treatment, one per block, supplied independent treatment
  replicates at one site. The same plots were followed in both years. At each depth
  and position, three auger cores within a plot were pooled before analysis.
- The five sampling dates cover the in-film 0–60 cm soil. Full profiles sampled separately
  before sowing and at harvest include the bare strips and reach 100 cm. The paper
  gives the particle-size distribution specifically for 0–60 cm. The subsoil is part
  of the same field profile; its deeper intervals are not assigned a texture class
  here.
- The full quota treatments compared two irrigation waters with different ion mixtures.
  All plots also received 30 mm of fresh water at emergence and 200 mm of fresh water
  after the 2024 harvest. Results do not isolate a single ion.
- The profile storage change uses the original fixed 0.256 g/kg per dS/m conversion
  and is an estimated mass per land area, distinct from measured extract conductivity.
  No drainage-water salt flux, long-term steady state or microbial response is asserted.
- GOLD node 4242 denotes agricultural land with loam soil, with one frozen organism
  assertion. At Shihezi, Wang reports a cultivated cotton field with loam in the upper
  60 cm (38% sand, 44% silt, 18% clay). The Chinese trial documents an independent
  field example of the named land type. Its field plots and soil samples do not identify
  the historic GOLD organism or change the existing source count.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T192937Z-agricultural-land-sampled-soil-dcd
  relationship: The original Hangzhou tea-plantation study exposed recovered soil
    to a nitrification inhibitor. The Shihezi field study compared irrigation waters
    in planted soil in four randomized blocks. Previous source membership, graph and
    history remain intact.
```
