# Water levels and sediment in an open borehole in the North Mound at Jelling

- Review: 20261219T080629Z-jelling-north-mound-borehole-and-sediment-settling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T08:05:31.743587Z
- Finished UTC: 2026-12-19T08:06:29.051306Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Water rose in a newly opened borehole in the North Mound. After 25 days the water near the bottom held more suspended sediment than water at shallower depths. Mud at the bottom contained more water by mass than the original muddy horizon in the mound.

## Scope And Provenance

Water levels and sediment measurements in the Jelling North Mound borehole and its original muddy fill.

Selection: The researchers observed mud entering the newly opened holes from waterlogged fill in the mound and measured suspended sediment and accumulated mud in N4.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 87543e70622ef2e2325e461bdaee102d55cf4fdc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f2b3898665 | data/habitats/terrestrial/sediment__a0cc022c.yaml | generated | gravesite sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |

## Scientific And Domain Assessments

### Water levels and sediment in an open borehole in the North Mound at Jelling

evidence: supported. Targets: habitatmech:GOLD.f2b3898665.

At Jelling in Denmark, N4 was drilled with a 7 cm diameter auger on the west side of the North Mound plateau. Table 1 logs the original profile to 7.65 m and places the waterlogged muddy mound fill at about 2.0–2.7 m. The researchers observed mud from that layer entering the openings during boring. N4 was the only North Mound hole left open for water-level monitoring and subsequent sediment measurements. Figure 7 records the depth of the water surface below the mound surface. The open hole was initially dry after boring. By day nine, the water level in N4 had stabilized at 2.3–2.4 m below ground. These repeated observations describe one borehole. The study gives no undrilled water-level series for the same profile. On 22 September 2009, 25 days after boring, water at 2.4–3.0, 3.0–4.0, 4.0–4.5, 4.5–5.0, 5.0–5.5 and 5.5–6.0 m contained 0.6, 0.9, 2.0, 5.3, 6.3 and 45.3 g dry sediment per litre of water, respectively. Table 3 reports a single depth profile. Converting these concentrations to total deposited mass or flux would require additional measurements. Bottom mud collected from the open hole at 6.5–6.8, 6.8–7.2 and 7.2–7.5 m contained 71%, 64% and 52% water by weight. Its total carbon concentrations were 4.8%, 3.2% and 3.0% of dry mud. The original muddy soil at 2.5–2.7 m contained 36% water by weight and 3.0% carbon. The three deeper samples are newly accumulated mud within the hole. Table 3 gives one value per material and depth.

## Findings

### F1: The sampled North Mound sediment provides a depth-resolved comparison during borehole infilling

minor / open / confirmed; issue key: jelling-north-mound-borehole-and-sediment-settling.

Water rose in a newly opened borehole in the North Mound. After 25 days the water near the bottom held more suspended sediment than water at shallower depths. Mud at the bottom contained more water by mass than the original muddy horizon in the mound.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Jelling North Mound borehole profile, water-level observations and depth-specific sediment concentrations and mud properties.

- Preserve each prior graph.
- Match the six sediment concentrations to their individual water-depth intervals.
- Distinguish the water-level series from the single sediment sampling date and from the original muddy soil comparator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__a0cc022c.yaml; GOLD ecosystem 6163, native definition, sediment parent and three previous study graphs | supports | The owner covers sediment within a burial site. The three previous graphs address other sites and materials. |
| E2 | https://doi.org/10.1080/00167223.2012.707797; Fig. 3 and Table 1, pp. 42–44, profile N4 and the original waterlogged horizon. Results pp. 47–48, influx of mud. | supports | At Jelling in Denmark, N4 was drilled with a 7 cm diameter auger on the west side of the North Mound plateau. Table 1 logs the original profile to 7.65 m and places the waterlogged muddy mound fill at about 2.0–2.7 m. The researchers observed mud from that layer entering the openings during boring. N4 was the only North Mound hole left open for water-level monitoring and subsequent sediment measurements. |
| E3 | https://doi.org/10.1080/00167223.2012.707797; Fig. 7, pp. 47–48, North Mound N4 water level after opening. | supports | Figure 7 records the depth of the water surface below the mound surface. The open hole was initially dry after boring. By day nine, the water level in N4 had stabilized at 2.3–2.4 m below ground. These repeated observations describe one borehole. The study gives no undrilled water-level series for the same profile. |
| E4 | https://doi.org/10.1080/00167223.2012.707797; Methods pp. 43–44 and Table 3 p. 49, six water intervals in N4 on 22 September 2009. | supports | On 22 September 2009, 25 days after boring, water at 2.4–3.0, 3.0–4.0, 4.0–4.5, 4.5–5.0, 5.0–5.5 and 5.5–6.0 m contained 0.6, 0.9, 2.0, 5.3, 6.3 and 45.3 g dry sediment per litre of water, respectively. Table 3 reports a single depth profile. Converting these concentrations to total deposited mass or flux would require additional measurements. |
| E5 | https://doi.org/10.1080/00167223.2012.707797; Table 1 pp. 44–45 and Table 3 p. 49, N4 accumulated mud at three depths and the original muddy horizon at 2.5–2.7 m. | supports | Bottom mud collected from the open hole at 6.5–6.8, 6.8–7.2 and 7.2–7.5 m contained 71%, 64% and 52% water by weight. Its total carbon concentrations were 4.8%, 3.2% and 3.0% of dry mud. The original muddy soil at 2.5–2.7 m contained 36% water by weight and 3.0% carbon. The three deeper samples are newly accumulated mud within the hole. Table 3 gives one value per material and depth. |

## Limits And Additional Notes

- One open North Mound borehole supplied the water-level series and the sediment measurements. The borehole in the South Mound has its own water-level history. No undrilled treatment-control comparison or independent replicate of the N4 sediment profile was reported.
- Water levels were followed over time. Suspended sediment and mud properties were measured on one date. The original 2.5–2.7 m soil serves as a material comparator, with no before-and-after mass balance or tracer for settling.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T080629Z-jelling-north-mound-borehole-and-sediment-settling
kind: record
repository: CultureBotAI/HabitatMech
title: Water levels and sediment in an open borehole in the North Mound at Jelling
started_at: '2026-12-19T08:05:31.743587Z'
finished_at: '2026-12-19T08:06:29.051306Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the sampling geometry, North Mound water
    levels and every Table 3 sediment concentration and mud water and carbon measurement
    against the published original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Water rose in a newly opened borehole in the North Mound. After 25 days the
  water near the bottom held more suspended sediment than water at shallower depths.
  Mud at the bottom contained more water by mass than the original muddy horizon in
  the mound.
source:
  git_revision: 87543e70622ef2e2325e461bdaee102d55cf4fdc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sediment__a0cc022c.yaml
    sha256: 7271b8220a42ce80093e632bc471cd6deb7296deefe5ed52823b762f2f7df96d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T051949Z-yangguanzhai-archaeological-grave-fill-bacterial-diversity/review.yaml
    sha256: e2f1c6fe08afa1a5f95048f28fc7497bf4e7dfe62edf549ce855e2eae481d685
    role: context
targets:
- target_id: habitatmech:GOLD.f2b3898665
  label: gravesite sediment
  path: data/habitats/terrestrial/sediment__a0cc022c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
scope:
  description: Water levels and sediment measurements in the Jelling North Mound borehole
    and its original muddy fill.
  selection: The researchers observed mud entering the newly opened holes from waterlogged
    fill in the mound and measured suspended sediment and accumulated mud in N4.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f2b3898665
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__a0cc022c.yaml
  locator: GOLD ecosystem 6163, native definition, sediment parent and three previous
    study graphs
  summary: The owner covers sediment within a burial site. The three previous graphs
    address other sites and materials.
  snapshot_sha256: 7271b8220a42ce80093e632bc471cd6deb7296deefe5ed52823b762f2f7df96d
  accessed_at: '2026-12-19T08:06:29.051306Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/00167223.2012.707797
  locator: Fig. 3 and Table 1, pp. 42–44, profile N4 and the original waterlogged
    horizon. Results pp. 47–48, influx of mud.
  summary: At Jelling in Denmark, N4 was drilled with a 7 cm diameter auger on the
    west side of the North Mound plateau. Table 1 logs the original profile to 7.65
    m and places the waterlogged muddy mound fill at about 2.0–2.7 m. The researchers
    observed mud from that layer entering the openings during boring. N4 was the only
    North Mound hole left open for water-level monitoring and subsequent sediment
    measurements.
  snapshot_sha256: b1dc44aa21020de861f15f07398dacd2249c5d0e4b0f3ac332933d0c7517e2f5
  accessed_at: '2026-12-19T08:06:29.051306Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00167223.2012.707797
  locator: Fig. 7, pp. 47–48, North Mound N4 water level after opening.
  summary: Figure 7 records the depth of the water surface below the mound surface.
    The open hole was initially dry after boring. By day nine, the water level in
    N4 had stabilized at 2.3–2.4 m below ground. These repeated observations describe
    one borehole. The study gives no undrilled water-level series for the same profile.
  snapshot_sha256: b1dc44aa21020de861f15f07398dacd2249c5d0e4b0f3ac332933d0c7517e2f5
  accessed_at: '2026-12-19T08:06:29.051306Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/00167223.2012.707797
  locator: Methods pp. 43–44 and Table 3 p. 49, six water intervals in N4 on 22 September
    2009.
  summary: On 22 September 2009, 25 days after boring, water at 2.4–3.0, 3.0–4.0,
    4.0–4.5, 4.5–5.0, 5.0–5.5 and 5.5–6.0 m contained 0.6, 0.9, 2.0, 5.3, 6.3 and
    45.3 g dry sediment per litre of water, respectively. Table 3 reports a single
    depth profile. Converting these concentrations to total deposited mass or flux
    would require additional measurements.
  snapshot_sha256: b1dc44aa21020de861f15f07398dacd2249c5d0e4b0f3ac332933d0c7517e2f5
  accessed_at: '2026-12-19T08:06:29.051306Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1080/00167223.2012.707797
  locator: Table 1 pp. 44–45 and Table 3 p. 49, N4 accumulated mud at three depths
    and the original muddy horizon at 2.5–2.7 m.
  summary: Bottom mud collected from the open hole at 6.5–6.8, 6.8–7.2 and 7.2–7.5
    m contained 71%, 64% and 52% water by weight. Its total carbon concentrations
    were 4.8%, 3.2% and 3.0% of dry mud. The original muddy soil at 2.5–2.7 m contained
    36% water by weight and 3.0% carbon. The three deeper samples are newly accumulated
    mud within the hole. Table 3 gives one value per material and depth.
  snapshot_sha256: b1dc44aa21020de861f15f07398dacd2249c5d0e4b0f3ac332933d0c7517e2f5
  accessed_at: '2026-12-19T08:06:29.051306Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sediment__a0cc022c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/jelling-north-mound-borehole-and-sediment-settling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/jelling-north-mound-borehole-and-sediment-settling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/jelling-north-mound-borehole-and-sediment-settling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water levels and sediment in an open borehole in the North Mound at Jelling
  outcome: supported
  summary: At Jelling in Denmark, N4 was drilled with a 7 cm diameter auger on the
    west side of the North Mound plateau. Table 1 logs the original profile to 7.65
    m and places the waterlogged muddy mound fill at about 2.0–2.7 m. The researchers
    observed mud from that layer entering the openings during boring. N4 was the only
    North Mound hole left open for water-level monitoring and subsequent sediment
    measurements. Figure 7 records the depth of the water surface below the mound
    surface. The open hole was initially dry after boring. By day nine, the water
    level in N4 had stabilized at 2.3–2.4 m below ground. These repeated observations
    describe one borehole. The study gives no undrilled water-level series for the
    same profile. On 22 September 2009, 25 days after boring, water at 2.4–3.0, 3.0–4.0,
    4.0–4.5, 4.5–5.0, 5.0–5.5 and 5.5–6.0 m contained 0.6, 0.9, 2.0, 5.3, 6.3 and
    45.3 g dry sediment per litre of water, respectively. Table 3 reports a single
    depth profile. Converting these concentrations to total deposited mass or flux
    would require additional measurements. Bottom mud collected from the open hole
    at 6.5–6.8, 6.8–7.2 and 7.2–7.5 m contained 71%, 64% and 52% water by weight.
    Its total carbon concentrations were 4.8%, 3.2% and 3.0% of dry mud. The original
    muddy soil at 2.5–2.7 m contained 36% water by weight and 3.0% carbon. The three
    deeper samples are newly accumulated mud within the hole. Table 3 gives one value
    per material and depth.
  target_ids:
  - habitatmech:GOLD.f2b3898665
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: jelling-north-mound-borehole-and-sediment-settling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sampled North Mound sediment provides a depth-resolved comparison during
    borehole infilling
  description: Water rose in a newly opened borehole in the North Mound. After 25
    days the water near the bottom held more suspended sediment than water at shallower
    depths. Mud at the bottom contained more water by mass than the original muddy
    horizon in the mound.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.f2b3898665
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Jelling North Mound borehole profile, water-level observations
    and depth-specific sediment concentrations and mud properties.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve each prior graph.
  - Match the six sediment concentrations to their individual water-depth intervals.
  - Distinguish the water-level series from the single sediment sampling date and
    from the original muddy soil comparator.
  target_ids:
  - habitatmech:GOLD.f2b3898665
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
limitations:
- One open North Mound borehole supplied the water-level series and the sediment measurements.
  The borehole in the South Mound has its own water-level history. No undrilled treatment-control
  comparison or independent replicate of the N4 sediment profile was reported.
- Water levels were followed over time. Suspended sediment and mud properties were
  measured on one date. The original 2.5–2.7 m soil serves as a material comparator,
  with no before-and-after mass balance or tracer for settling.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T051949Z-yangguanzhai-archaeological-grave-fill-bacterial-diversity
  relationship: follows_up
```
