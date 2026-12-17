# Organic amendments, bulk density and infiltration in in-ground vegetable plots at Urbana

- Review: 20261217T060706Z-urbana-farm-soil-amendment-and-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:05:19.187304Z
- Finished UTC: 2026-12-17T06:07:06.112871Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a four-block experiment at Urbana, the organic amendment treatment reduced bulk density and increased presaturated water infiltration in native farm soil compared with mineral fertilizer. The investigators calculated porosity from the measured bulk densities.

## Scope And Provenance

Two in-ground soil treatments in 2015 and 2016 at the University of Illinois Sustainable Student Farm in Urbana.

Selection: Both selected treatments used native farm soil in permanent vegetable plots. The site was previously cropped with maize and soybean and has predominantly Catlin silt loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9ad156e9be72407178369252028cb69edd2cb90c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005749 | The native validation passed. |
| overlay | passed | True | ENVO:00005749 | The native validation passed. |
| strict | passed | True | ENVO:00005749 | The native validation passed. |

## Scientific And Domain Assessments

### Farm-soil physical response to organic amendments in in-ground vegetable plots

evidence: supported. Targets: ENVO:00005749.

In 2015 and 2016, Miernicki and colleagues compared vegetable plots on the University of Illinois Sustainable Student Farm at Urbana. The two in-ground treatments in the four-block randomized experiment were native soil with mineral fertilizer and native soil with incorporated municipal compost and organic amendments. Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6 cm. Table 7 reports different Tukey–Kramer groups for these two treatments. Using the core bulk densities and an assumed particle density of 2.7 g/cm³, the authors calculated mean soil porosities of 52% with mineral fertilizer and 67% with the organic amendment treatment. After presaturating the soil, investigators measured water entry with a modified double-ring infiltrometer in the pepper and kale quadrants. Pooled infiltration rates averaged 226 mm/h with mineral fertilizer and 2,017 mm/h in the organically amended plots. The two treatment means were in different Tukey–Kramer groups.

## Findings

### F1: Urbana farm plots receiving organic amendments had lower bulk density and faster water infiltration

minor / open / confirmed; issue key: urbana-farm-soil-amendment-and-infiltration.

In 2015 and 2016, Miernicki and colleagues compared vegetable plots on the University of Illinois Sustainable Student Farm at Urbana. The two in-ground treatments in the four-block randomized experiment were native soil with mineral fertilizer and native soil with incorporated municipal compost and organic amendments. Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6 cm. Table 7 reports different Tukey–Kramer groups for these two treatments. Using the core bulk densities and an assumed particle density of 2.7 g/cm³, the authors calculated mean soil porosities of 52% with mineral fertilizer and 67% with the organic amendment treatment. After presaturating the soil, investigators measured water entry with a modified double-ring infiltrometer in the pepper and kale quadrants. Pooled infiltration rates averaged 226 mm/h with mineral fertilizer and 2,017 mm/h in the organically amended plots. The two treatment means were in different Tukey–Kramer groups.

## Recommended Actions And Acceptance Checks

### ACT1

Record the randomized in-ground comparison and distinguish the core and infiltration measurements from calculated porosity.

- Use only the two native-soil treatments and their means in Table 7.
- Keep the four blocks, pooled years, assumed particle density and presaturated infiltration measurement explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/farm_soil.yaml; Native identity and source attestation | supports | Both selected treatments used native farm soil in permanent vegetable plots. The site was previously cropped with maize and soybean and has predominantly Catlin silt loam. |
| E2 | https://doi.org/10.2134/urbanag2018.06.0002; Methods and Table 1, direct-soil treatments DSF and DSO | supports | In 2015 and 2016, Miernicki and colleagues compared vegetable plots on the University of Illinois Sustainable Student Farm at Urbana. The two in-ground treatments in the four-block randomized experiment were native soil with mineral fertilizer and native soil with incorporated municipal compost and organic amendments. |
| E3 | https://doi.org/10.2134/urbanag2018.06.0002; Methods and Table 7, 7.6 cm soil cores and bulk density column | supports | Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6 cm. Table 7 reports different Tukey–Kramer groups for these two treatments. |
| E4 | https://doi.org/10.2134/urbanag2018.06.0002; Methods, porosity calculation, and Table 7, direct-soil porosity | supports | Using the core bulk densities and an assumed particle density of 2.7 g/cm³, the authors calculated mean soil porosities of 52% with mineral fertilizer and 67% with the organic amendment treatment. |
| E5 | https://doi.org/10.2134/urbanag2018.06.0002; Methods and Table 7, two-year field infiltration means and significance groups | supports | After presaturating the soil, investigators measured water entry with a modified double-ring infiltrometer in the pepper and kale quadrants. Pooled infiltration rates averaged 226 mm/h with mineral fertilizer and 2,017 mm/h in the organically amended plots. The two treatment means were in different Tukey–Kramer groups. |

## Limits And Additional Notes

- The organic treatment combined municipal compost with other organic fertility practices, so the contrast applies to the treatment as a whole.
- The infiltration rates describe short presaturated ring measurements. The trial did not measure storm runoff from these plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T060706Z-urbana-farm-soil-amendment-and-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Organic amendments, bulk density and infiltration in in-ground vegetable plots
  at Urbana
started_at: '2026-12-17T06:05:19.187304Z'
finished_at: '2026-12-17T06:07:06.112871Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study design, Tables 1 and 7 and the field
    measurement methods. Checked the two in-ground treatment codes, pooled means,
    units and multiple-comparison letters, and how the paper calculated porosity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a four-block experiment at Urbana, the organic amendment treatment reduced
  bulk density and increased presaturated water infiltration in native farm soil compared
  with mineral fertilizer. The investigators calculated porosity from the measured
  bulk densities.
source:
  git_revision: 9ad156e9be72407178369252028cb69edd2cb90c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: 48af4bca6de8b01fb54e3cd823bfa06128ddc9d164248ff4dfd427c757497165
    role: target
  - path: reviews/structured/20261217T022657Z-foulum-farm-soil-traction-and-pore-space/review.yaml
    sha256: 2353deec65f9c8118164897f5b5611e84c432921df7184c3e49db4dbe89251a3
    role: context
targets:
- target_id: ENVO:00005749
  label: farm soil
  path: data/habitats/terrestrial/farm_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
scope:
  description: Two in-ground soil treatments in 2015 and 2016 at the University of
    Illinois Sustainable Student Farm in Urbana.
  selection: Both selected treatments used native farm soil in permanent vegetable
    plots. The site was previously cropped with maize and soybean and has predominantly
    Catlin silt loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005749
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/farm_soil.yaml
  locator: Native identity and source attestation
  summary: Both selected treatments used native farm soil in permanent vegetable plots.
    The site was previously cropped with maize and soybean and has predominantly Catlin
    silt loam.
  snapshot_sha256: 48af4bca6de8b01fb54e3cd823bfa06128ddc9d164248ff4dfd427c757497165
  accessed_at: '2026-12-17T06:07:06.112871Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/urbanag2018.06.0002
  locator: Methods and Table 1, direct-soil treatments DSF and DSO
  summary: In 2015 and 2016, Miernicki and colleagues compared vegetable plots on
    the University of Illinois Sustainable Student Farm at Urbana. The two in-ground
    treatments in the four-block randomized experiment were native soil with mineral
    fertilizer and native soil with incorporated municipal compost and organic amendments.
  snapshot_sha256: e36cad0e6b6e1f738345cfe682a6b1457ec1ae9f64df568949e6e51251975aa4
  accessed_at: '2026-12-17T06:07:06.112871Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/urbanag2018.06.0002
  locator: Methods and Table 7, 7.6 cm soil cores and bulk density column
  summary: Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer
    and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6
    cm. Table 7 reports different Tukey–Kramer groups for these two treatments.
  snapshot_sha256: e36cad0e6b6e1f738345cfe682a6b1457ec1ae9f64df568949e6e51251975aa4
  accessed_at: '2026-12-17T06:07:06.112871Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/urbanag2018.06.0002
  locator: Methods, porosity calculation, and Table 7, direct-soil porosity
  summary: Using the core bulk densities and an assumed particle density of 2.7 g/cm³,
    the authors calculated mean soil porosities of 52% with mineral fertilizer and
    67% with the organic amendment treatment.
  snapshot_sha256: e36cad0e6b6e1f738345cfe682a6b1457ec1ae9f64df568949e6e51251975aa4
  accessed_at: '2026-12-17T06:07:06.112871Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/urbanag2018.06.0002
  locator: Methods and Table 7, two-year field infiltration means and significance
    groups
  summary: After presaturating the soil, investigators measured water entry with a
    modified double-ring infiltrometer in the pepper and kale quadrants. Pooled infiltration
    rates averaged 226 mm/h with mineral fertilizer and 2,017 mm/h in the organically
    amended plots. The two treatment means were in different Tukey–Kramer groups.
  snapshot_sha256: e36cad0e6b6e1f738345cfe682a6b1457ec1ae9f64df568949e6e51251975aa4
  accessed_at: '2026-12-17T06:07:06.112871Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/farm_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/urbana-farm-soil-amendment-and-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/urbana-farm-soil-amendment-and-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/urbana-farm-soil-amendment-and-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Farm-soil physical response to organic amendments in in-ground vegetable
    plots
  outcome: supported
  summary: In 2015 and 2016, Miernicki and colleagues compared vegetable plots on
    the University of Illinois Sustainable Student Farm at Urbana. The two in-ground
    treatments in the four-block randomized experiment were native soil with mineral
    fertilizer and native soil with incorporated municipal compost and organic amendments.
    Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer
    and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6
    cm. Table 7 reports different Tukey–Kramer groups for these two treatments. Using
    the core bulk densities and an assumed particle density of 2.7 g/cm³, the authors
    calculated mean soil porosities of 52% with mineral fertilizer and 67% with the
    organic amendment treatment. After presaturating the soil, investigators measured
    water entry with a modified double-ring infiltrometer in the pepper and kale quadrants.
    Pooled infiltration rates averaged 226 mm/h with mineral fertilizer and 2,017
    mm/h in the organically amended plots. The two treatment means were in different
    Tukey–Kramer groups.
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: urbana-farm-soil-amendment-and-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Urbana farm plots receiving organic amendments had lower bulk density and
    faster water infiltration
  description: In 2015 and 2016, Miernicki and colleagues compared vegetable plots
    on the University of Illinois Sustainable Student Farm at Urbana. The two in-ground
    treatments in the four-block randomized experiment were native soil with mineral
    fertilizer and native soil with incorporated municipal compost and organic amendments.
    Across the two seasons, mean bulk density was 1.30 g/cm³ with mineral fertilizer
    and 0.87 g/cm³ with the organic amendment treatment. Soil cores extended to 7.6
    cm. Table 7 reports different Tukey–Kramer groups for these two treatments. Using
    the core bulk densities and an assumed particle density of 2.7 g/cm³, the authors
    calculated mean soil porosities of 52% with mineral fertilizer and 67% with the
    organic amendment treatment. After presaturating the soil, investigators measured
    water entry with a modified double-ring infiltrometer in the pepper and kale quadrants.
    Pooled infiltration rates averaged 226 mm/h with mineral fertilizer and 2,017
    mm/h in the organically amended plots. The two treatment means were in different
    Tukey–Kramer groups.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the randomized in-ground comparison and distinguish the core
    and infiltration measurements from calculated porosity.
  finding_ids:
  - F1
  acceptance_checks:
  - Use only the two native-soil treatments and their means in Table 7.
  - Keep the four blocks, pooled years, assumed particle density and presaturated
    infiltration measurement explicit.
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
limitations:
- The organic treatment combined municipal compost with other organic fertility practices,
  so the contrast applies to the treatment as a whole.
- The infiltration rates describe short presaturated ring measurements. The trial
  did not measure storm runoff from these plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T022657Z-foulum-farm-soil-traction-and-pore-space
  relationship: The Foulum review measured soil compaction and air permeability following
    wheel traffic. Urbana tests a separate organic amendment treatment and directly
    measures water infiltration.
```
