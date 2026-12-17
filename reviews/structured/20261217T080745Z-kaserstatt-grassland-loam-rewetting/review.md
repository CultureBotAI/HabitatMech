# Rewetting droughted Kaserstatt meadow loam produced a short-lived nitrous oxide pulse

- Review: 20261217T080745Z-kaserstatt-grassland-loam-rewetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:05:54.659336Z
- Finished UTC: 2026-12-17T08:07:45.370219Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

When rainwater returned to droughted meadow-loam monoliths in an Innsbruck common garden, water-filled pore space reached 31 ± 4%. Chamber measurements showed an N₂O emission pulse as high as 11.6 nmol m⁻² s⁻¹, with peaks 51 ± 12 hours after rewetting. Net emissions over the mid-June to October observation period were similar in drought and control monoliths.

## Scope And Provenance

Water-filled pore space and total soil-surface N₂O flux in intact grassland loam transferred from Kaserstatt Alm, Austria, to a randomized outdoor common-garden experiment in 2018.

Selection: The frozen GOLD path identifies grassland soil with loam texture. The original donor meadow has explicitly loam-textured soil. Its independent experiment follows intact monoliths after transfer to Innsbruck.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ad96615717e9089a79250ac18ab20314a3fdc257.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7e1f0d46a2 | data/habitats/terrestrial/loam_grassland_soil.yaml | generated | loam grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |

## Scientific And Domain Assessments

### Soil water and nitrous oxide responses to drought and rewetting of intact meadow loam

evidence: supported. Targets: habitatmech:GOLD.7e1f0d46a2.

Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow at Kaserstatt Alm were transported into an outdoor common garden in Innsbruck. The original Methods identify loam-textured dystric Cambisol. The authors randomly assigned four monoliths to each of four watering groups. They removed one drought monolith that received unintended rainfall, leaving seven across two staggered rewetting groups. Below 30% water-filled pore space during drought, N₂O flux stabilized at 0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6 nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated observations came from seven droughted monoliths. Cumulative net N₂O emissions from mid-June through October were similar in drought and control monoliths. The transient peak does not quantify a seasonal treatment effect or allocate gas production among processes.

## Findings

### F1: A replicated common-garden experiment documents a rewetting response in field-collected loam grassland soil

minor / open / confirmed; issue key: kaserstatt-grassland-loam-rewetting.

Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow at Kaserstatt Alm were transported into an outdoor common garden in Innsbruck. The original Methods identify loam-textured dystric Cambisol. The authors randomly assigned four monoliths to each of four watering groups. They removed one drought monolith that received unintended rainfall, leaving seven across two staggered rewetting groups. Below 30% water-filled pore space during drought, N₂O flux stabilized at 0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6 nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated observations came from seven droughted monoliths. Cumulative net N₂O emissions from mid-June through October were similar in drought and control monoliths. The transient peak does not quantify a seasonal treatment effect or allocate gas production among processes.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured moisture response and transient N₂O efflux pulse following rewetting of droughted Kaserstatt meadow loam.

- Preserve the existing Oklahoma pH and Welsh soil compaction studies.
- Identify the field donor and the common-garden experimental unit, the drought flux range, the post-wetting maximum, and the observation-period limitation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/loam_grassland_soil.yaml; Native identity and source attestation | supports | The frozen GOLD path identifies grassland soil with loam texture. The original donor meadow has explicitly loam-textured soil. Its independent experiment follows intact monoliths after transfer to Innsbruck. |
| E2 | https://doi.org/10.1126/sciadv.abb7118; Methods, site and experimental design, and Figure 6 | supports | Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow at Kaserstatt Alm were transported into an outdoor common garden in Innsbruck. The original Methods identify loam-textured dystric Cambisol. The authors randomly assigned four monoliths to each of four watering groups. They removed one drought monolith that received unintended rainfall, leaving seven across two staggered rewetting groups. |
| E3 | https://doi.org/10.1126/sciadv.abb7118; Results on rainfall after drought and supplementary figure S12 | supports | On September 3 or 11 the seven droughted monoliths received collected rainwater. Water-filled pore space reached 31 ± 4% after rewetting. Additional water drained from the monoliths, so different applied volumes did not produce the intended final moisture gradient. |
| E4 | https://doi.org/10.1126/sciadv.abb7118; Results on soil fluxes during drought and after rewetting, Figures 1 and 2 | supports | Below 30% water-filled pore space during drought, N₂O flux stabilized at 0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6 nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated observations came from seven droughted monoliths. |

## Limits And Additional Notes

- An outdoor common-garden experiment used intact material from one subalpine meadow. Soil water-filled pore space was calculated from sensor-derived water content and soil porosity.
- The 11.6 nmol m⁻² s⁻¹ value is a maximum. Routine watering in controls produced an average increase of 1.5 nmol m⁻² s⁻¹, peaking at about 12 hours. The controls responded more strongly on the first rewetting date than the second.
- Cumulative net N₂O emissions from mid-June through October were similar in drought and control monoliths. The transient peak does not quantify a seasonal treatment effect or allocate gas production among processes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T080745Z-kaserstatt-grassland-loam-rewetting
kind: record
repository: CultureBotAI/HabitatMech
title: Rewetting droughted Kaserstatt meadow loam produced a short-lived nitrous oxide
  pulse
started_at: '2026-12-17T08:05:54.659336Z'
finished_at: '2026-12-17T08:07:45.370219Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original Methods, water balances and chamber flux summaries
    were checked independently against the preserved study and field donor. A second
    reader confirmed the seven analyzed drought monoliths, peak magnitude and timing,
    and seasonal comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: When rainwater returned to droughted meadow-loam monoliths in an Innsbruck
  common garden, water-filled pore space reached 31 ± 4%. Chamber measurements showed
  an N₂O emission pulse as high as 11.6 nmol m⁻² s⁻¹, with peaks 51 ± 12 hours after
  rewetting. Net emissions over the mid-June to October observation period were similar
  in drought and control monoliths.
source:
  git_revision: ad96615717e9089a79250ac18ab20314a3fdc257
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/loam_grassland_soil.yaml
    sha256: 3f82bd904215c16225d82d834dbb0f2fa842eb0c237dcce7a53bb1462e0cdcc2
    role: target
  - path: reviews/structured/20261216T024018Z-rheidol-grassland-loam-compaction/review.yaml
    sha256: 2d7ef04d536d4ec98be8169a12f919428a0b1c293637a1be9685b93aa7ac60cc
    role: context
targets:
- target_id: habitatmech:GOLD.7e1f0d46a2
  label: loam grassland soil
  path: data/habitats/terrestrial/loam_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Water-filled pore space and total soil-surface N₂O flux in intact grassland
    loam transferred from Kaserstatt Alm, Austria, to a randomized outdoor common-garden
    experiment in 2018.
  selection: The frozen GOLD path identifies grassland soil with loam texture. The
    original donor meadow has explicitly loam-textured soil. Its independent experiment
    follows intact monoliths after transfer to Innsbruck.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7e1f0d46a2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/loam_grassland_soil.yaml
  locator: Native identity and source attestation
  summary: The frozen GOLD path identifies grassland soil with loam texture. The original
    donor meadow has explicitly loam-textured soil. Its independent experiment follows
    intact monoliths after transfer to Innsbruck.
  snapshot_sha256: 3f82bd904215c16225d82d834dbb0f2fa842eb0c237dcce7a53bb1462e0cdcc2
  accessed_at: '2026-12-17T08:07:45.370219Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.abb7118
  locator: Methods, site and experimental design, and Figure 6
  summary: Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow at
    Kaserstatt Alm were transported into an outdoor common garden in Innsbruck. The
    original Methods identify loam-textured dystric Cambisol. The authors randomly
    assigned four monoliths to each of four watering groups. They removed one drought
    monolith that received unintended rainfall, leaving seven across two staggered
    rewetting groups.
  snapshot_sha256: b039bbfe4cc79df3b5bee210ee2cf68f0524b04d9b181a216fee1a2c8c038e26
  accessed_at: '2026-12-17T08:07:45.370219Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.abb7118
  locator: Results on rainfall after drought and supplementary figure S12
  summary: On September 3 or 11 the seven droughted monoliths received collected rainwater.
    Water-filled pore space reached 31 ± 4% after rewetting. Additional water drained
    from the monoliths, so different applied volumes did not produce the intended
    final moisture gradient.
  snapshot_sha256: b039bbfe4cc79df3b5bee210ee2cf68f0524b04d9b181a216fee1a2c8c038e26
  accessed_at: '2026-12-17T08:07:45.370219Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.abb7118
  locator: Results on soil fluxes during drought and after rewetting, Figures 1 and
    2
  summary: Below 30% water-filled pore space during drought, N₂O flux stabilized at
    0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6
    nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated
    observations came from seven droughted monoliths.
  snapshot_sha256: b039bbfe4cc79df3b5bee210ee2cf68f0524b04d9b181a216fee1a2c8c038e26
  accessed_at: '2026-12-17T08:07:45.370219Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/loam_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-kaserstatt-grassland-loam/.temp/kaserstatt-grassland-loam-rewetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-kaserstatt-grassland-loam/.temp/kaserstatt-grassland-loam-rewetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-kaserstatt-grassland-loam/.temp/kaserstatt-grassland-loam-rewetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water and nitrous oxide responses to drought and rewetting of intact
    meadow loam
  outcome: supported
  summary: Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow at
    Kaserstatt Alm were transported into an outdoor common garden in Innsbruck. The
    original Methods identify loam-textured dystric Cambisol. The authors randomly
    assigned four monoliths to each of four watering groups. They removed one drought
    monolith that received unintended rainfall, leaving seven across two staggered
    rewetting groups. Below 30% water-filled pore space during drought, N₂O flux stabilized
    at 0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6
    nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated
    observations came from seven droughted monoliths. Cumulative net N₂O emissions
    from mid-June through October were similar in drought and control monoliths. The
    transient peak does not quantify a seasonal treatment effect or allocate gas production
    among processes.
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kaserstatt-grassland-loam-rewetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated common-garden experiment documents a rewetting response in field-collected
    loam grassland soil
  description: Sixteen intact 28-cm-deep monoliths from one managed subalpine meadow
    at Kaserstatt Alm were transported into an outdoor common garden in Innsbruck.
    The original Methods identify loam-textured dystric Cambisol. The authors randomly
    assigned four monoliths to each of four watering groups. They removed one drought
    monolith that received unintended rainfall, leaving seven across two staggered
    rewetting groups. Below 30% water-filled pore space during drought, N₂O flux stabilized
    at 0.2–0.3 nmol m⁻² s⁻¹. After rewetting, the largest emission peak reached 11.6
    nmol m⁻² s⁻¹. The authors report peaks 51 ± 12 hours after wetting. These repeated
    observations came from seven droughted monoliths. Cumulative net N₂O emissions
    from mid-June through October were similar in drought and control monoliths. The
    transient peak does not quantify a seasonal treatment effect or allocate gas production
    among processes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured moisture response and transient N₂O efflux pulse following
    rewetting of droughted Kaserstatt meadow loam.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing Oklahoma pH and Welsh soil compaction studies.
  - Identify the field donor and the common-garden experimental unit, the drought
    flux range, the post-wetting maximum, and the observation-period limitation.
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- An outdoor common-garden experiment used intact material from one subalpine meadow.
  Soil water-filled pore space was calculated from sensor-derived water content and
  soil porosity.
- The 11.6 nmol m⁻² s⁻¹ value is a maximum. Routine watering in controls produced
  an average increase of 1.5 nmol m⁻² s⁻¹, peaking at about 12 hours. The controls
  responded more strongly on the first rewetting date than the second.
- Cumulative net N₂O emissions from mid-June through October were similar in drought
  and control monoliths. The transient peak does not quantify a seasonal treatment
  effect or allocate gas production among processes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T024018Z-rheidol-grassland-loam-compaction
  relationship: follows_up
```
