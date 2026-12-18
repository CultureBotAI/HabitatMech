# Bedding orientation and thermal conductivity of natural Boom Clay from Mol

- Review: 20261218T164226Z-mol-deep-clay-bedding-and-thermal-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:40:36.072852Z
- Finished UTC: 2026-12-18T16:42:26.867295Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Changing the orientation of the thermal probe relative to the clay bedding changed its apparent conductivity reading. Conductivity parallel to bedding was obtained from one orientation. The perpendicular component was calculated from two orientations.

## Scope And Provenance

Laboratory thermal conductivity of nine natural Boom Clay specimens and the components calculated from directional readings.

Selection: Dao and colleagues examined nine specimens from one horizontal core in the Boom Clay formation at 223 m depth near Mol, Belgium.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 483addb861edf51999266adca37558af7088b9a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.74550d0576 | data/habitats/terrestrial/clay__e2edbbfb.yaml | generated | deep subsurface clay-rich material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.74550d0576 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.74550d0576 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.74550d0576 | The native validation passed. |

## Scientific And Domain Assessments

### Bedding orientation and thermal conductivity of natural Boom Clay from Mol

evidence: supported. Targets: habitatmech:GOLD.74550d0576.

In July 2012 one horizontal borehole in the natural Boom Clay formation at 223 m depth near Mol supplied nine laboratory specimens. Table 1 gives degrees of saturation of 95.2–98.4%. The authors took five successive thermal-probe readings for each of three orientations in each specimen. These are technical replicates within the one sampled formation. With its axis normal to bedding, the probe measured heat conduction parallel to bedding. For specimens TH6, TH12 and TH11 respectively, Table 2 gives 1.33, 1.56 and 1.58 W m⁻¹ K⁻¹ at the sampled saturations of 97.9%, 95.2% and 96.3%. A separate correction to full saturation yielded 1.34, 1.59 and 1.61 W m⁻¹ K⁻¹. These are modeled corrections to the same readings. Figure 4 distinguishes the apparent thermal conductivities measured at probe angles of 0°, 45° and 90° to the normal of bedding. The filled symbols for TH12 give approximately 1.59, 1.43 and 1.30 W m⁻¹ K⁻¹. The corresponding TH11 values are about 1.60, 1.48 and 1.23 W m⁻¹ K⁻¹. The values are plotted on the saturation-corrected scale. The bars span the five successive readings. A probe parallel to bedding at 90° samples conduction in more than one direction. From the 0° and 90° measurements the authors calculated the thermal conductivity perpendicular to bedding. Figure 4 shows about 1.05 W m⁻¹ K⁻¹ for TH12 and 0.94 W m⁻¹ K⁻¹ for TH11. Across the nine specimens they report saturation-corrected values of 1.34–1.61 W m⁻¹ K⁻¹ parallel to bedding and 0.82–1.06 W m⁻¹ K⁻¹ perpendicular to bedding. These comparisons assume transverse isotropy, with the perpendicular values calculated from the directional measurements.

## Findings

### F1: Deep subsurface clay lacks direction-dependent thermal measurements on natural clay

minor / open / confirmed; issue key: mol-deep-clay-bedding-and-thermal-conductivity.

Changing the orientation of the thermal probe relative to the clay bedding changed its apparent conductivity reading. Conductivity parallel to bedding was obtained from one orientation. The perpendicular component was calculated from two orientations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured orientation-dependent thermal conductivity with separate saturation corrections and calculated perpendicular values.

- Confirm the natural clay formation and true count of specimens and boreholes.
- Distinguish needle orientation, measured apparent conductivity and calculated principal components.
- Check Table 2 before and after saturation correction and preserve both earlier soil studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay__e2edbbfb.yaml; Native deep subsurface clay owner and two earlier study graphs | supports | Dao and colleagues examined nine specimens from one horizontal core in the Boom Clay formation at 223 m depth near Mol, Belgium. |
| E2 | https://doi.org/10.1016/j.clay.2014.09.003; Methods 3.1–3.2 and Table 1: nine Boom Clay specimens, source formation, orientation and repeated measurements | supports | In July 2012 one horizontal borehole in the natural Boom Clay formation at 223 m depth near Mol supplied nine laboratory specimens. Table 1 gives degrees of saturation of 95.2–98.4%. The authors took five successive thermal-probe readings for each of three orientations in each specimen. These are technical replicates within the one sampled formation. |
| E3 | https://doi.org/10.1016/j.clay.2014.09.003; Table 2, rows TH6, TH12 and TH11: initial parallel conductivity and the separate correction for full saturation | supports | With its axis normal to bedding, the probe measured heat conduction parallel to bedding. For specimens TH6, TH12 and TH11 respectively, Table 2 gives 1.33, 1.56 and 1.58 W m⁻¹ K⁻¹ at the sampled saturations of 97.9%, 95.2% and 96.3%. A separate correction to full saturation yielded 1.34, 1.59 and 1.61 W m⁻¹ K⁻¹. These are modeled corrections to the same readings. |
| E4 | https://doi.org/10.1016/j.clay.2014.09.003; Figure 3 and Figure 4: probe direction relative to bedding, filled circle, diamond and square for TH12 and TH11, with ranges of readings | supports | Figure 4 distinguishes the apparent thermal conductivities measured at probe angles of 0°, 45° and 90° to the normal of bedding. The filled symbols for TH12 give approximately 1.59, 1.43 and 1.30 W m⁻¹ K⁻¹. The corresponding TH11 values are about 1.60, 1.48 and 1.23 W m⁻¹ K⁻¹. The values are plotted on the saturation-corrected scale. The bars span the five successive readings. A probe parallel to bedding at 90° samples conduction in more than one direction. |
| E5 | https://doi.org/10.1016/j.clay.2014.09.003; Equation 6 and sections 4.1–4.3 with Fig. 4: calculated perpendicular component (open triangle) and range of saturated directional components | supports | From the 0° and 90° measurements the authors calculated the thermal conductivity perpendicular to bedding. Figure 4 shows about 1.05 W m⁻¹ K⁻¹ for TH12 and 0.94 W m⁻¹ K⁻¹ for TH11. Across the nine specimens they report saturation-corrected values of 1.34–1.61 W m⁻¹ K⁻¹ parallel to bedding and 0.82–1.06 W m⁻¹ K⁻¹ perpendicular to bedding. These comparisons assume transverse isotropy, with the perpendicular values calculated from the directional measurements. |

## Limits And Additional Notes

- The nine specimens came from one source core. Repeated probe measurements quantify within-specimen variation. The manufacturer gives nominal probe accuracy of ±5%. Figure 4 bars mark the range of the five readings.
- A probe aligned parallel to bedding samples mixed heat flow. The perpendicular principal component and the correction to full saturation are calculations. The authors did not manipulate saturation independently in Table 2.
- The selected observations concern extracted, laboratory-tested clay. The study gives no population-level test of these two selected specimens.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T164226Z-mol-deep-clay-bedding-and-thermal-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Bedding orientation and thermal conductivity of natural Boom Clay from Mol
started_at: '2026-12-18T16:40:36.072852Z'
finished_at: '2026-12-18T16:42:26.867295Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the deposited original manuscript, verified the three probe
    orientations and compared Table 2 with the plotted readings. A second reader checked
    the reported values, origin and denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Changing the orientation of the thermal probe relative to the clay bedding
  changed its apparent conductivity reading. Conductivity parallel to bedding was
  obtained from one orientation. The perpendicular component was calculated from two
  orientations.
source:
  git_revision: 483addb861edf51999266adca37558af7088b9a4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay__e2edbbfb.yaml
    sha256: 01d9d6107e5b0ab89c21acd3b566446e1a5cd315842f93343a7ecce0e9d07d9c
    role: target
  - path: reviews/structured/20261218T120440Z-mol-deep-boom-clay-suction-and-shrinkage/review.yaml
    sha256: 90e72c648ae67b22b90bde9d88cfceb8b50fac26940079d9f5dde5e0e48fe05a
    role: context
targets:
- target_id: habitatmech:GOLD.74550d0576
  label: deep subsurface clay-rich material
  path: data/habitats/terrestrial/clay__e2edbbfb.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay__e2edbbfb.yaml
    role: Authoritative study graph
scope:
  description: Laboratory thermal conductivity of nine natural Boom Clay specimens
    and the components calculated from directional readings.
  selection: Dao and colleagues examined nine specimens from one horizontal core in
    the Boom Clay formation at 223 m depth near Mol, Belgium.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.74550d0576
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay__e2edbbfb.yaml
  locator: Native deep subsurface clay owner and two earlier study graphs
  summary: Dao and colleagues examined nine specimens from one horizontal core in
    the Boom Clay formation at 223 m depth near Mol, Belgium.
  snapshot_sha256: 01d9d6107e5b0ab89c21acd3b566446e1a5cd315842f93343a7ecce0e9d07d9c
  accessed_at: '2026-12-18T16:42:26.867295Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.clay.2014.09.003
  locator: 'Methods 3.1–3.2 and Table 1: nine Boom Clay specimens, source formation,
    orientation and repeated measurements'
  summary: In July 2012 one horizontal borehole in the natural Boom Clay formation
    at 223 m depth near Mol supplied nine laboratory specimens. Table 1 gives degrees
    of saturation of 95.2–98.4%. The authors took five successive thermal-probe readings
    for each of three orientations in each specimen. These are technical replicates
    within the one sampled formation.
  snapshot_sha256: 89a5295d5c1aac23d95c3b230f737a72418836b33e73468b829da15a4b82753f
  accessed_at: '2026-12-18T16:42:26.867295Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.clay.2014.09.003
  locator: 'Table 2, rows TH6, TH12 and TH11: initial parallel conductivity and the
    separate correction for full saturation'
  summary: With its axis normal to bedding, the probe measured heat conduction parallel
    to bedding. For specimens TH6, TH12 and TH11 respectively, Table 2 gives 1.33,
    1.56 and 1.58 W m⁻¹ K⁻¹ at the sampled saturations of 97.9%, 95.2% and 96.3%.
    A separate correction to full saturation yielded 1.34, 1.59 and 1.61 W m⁻¹ K⁻¹.
    These are modeled corrections to the same readings.
  snapshot_sha256: 89a5295d5c1aac23d95c3b230f737a72418836b33e73468b829da15a4b82753f
  accessed_at: '2026-12-18T16:42:26.867295Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.clay.2014.09.003
  locator: 'Figure 3 and Figure 4: probe direction relative to bedding, filled circle,
    diamond and square for TH12 and TH11, with ranges of readings'
  summary: Figure 4 distinguishes the apparent thermal conductivities measured at
    probe angles of 0°, 45° and 90° to the normal of bedding. The filled symbols for
    TH12 give approximately 1.59, 1.43 and 1.30 W m⁻¹ K⁻¹. The corresponding TH11
    values are about 1.60, 1.48 and 1.23 W m⁻¹ K⁻¹. The values are plotted on the
    saturation-corrected scale. The bars span the five successive readings. A probe
    parallel to bedding at 90° samples conduction in more than one direction.
  snapshot_sha256: 89a5295d5c1aac23d95c3b230f737a72418836b33e73468b829da15a4b82753f
  accessed_at: '2026-12-18T16:42:26.867295Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.clay.2014.09.003
  locator: 'Equation 6 and sections 4.1–4.3 with Fig. 4: calculated perpendicular
    component (open triangle) and range of saturated directional components'
  summary: From the 0° and 90° measurements the authors calculated the thermal conductivity
    perpendicular to bedding. Figure 4 shows about 1.05 W m⁻¹ K⁻¹ for TH12 and 0.94
    W m⁻¹ K⁻¹ for TH11. Across the nine specimens they report saturation-corrected
    values of 1.34–1.61 W m⁻¹ K⁻¹ parallel to bedding and 0.82–1.06 W m⁻¹ K⁻¹ perpendicular
    to bedding. These comparisons assume transverse isotropy, with the perpendicular
    values calculated from the directional measurements.
  snapshot_sha256: 89a5295d5c1aac23d95c3b230f737a72418836b33e73468b829da15a4b82753f
  accessed_at: '2026-12-18T16:42:26.867295Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay__e2edbbfb.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74550d0576
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mol-deep-clay-bedding-and-thermal-conductivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74550d0576
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mol-deep-clay-bedding-and-thermal-conductivity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mol-deep-clay-bedding-and-thermal-conductivity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74550d0576
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bedding orientation and thermal conductivity of natural Boom Clay from Mol
  outcome: supported
  summary: In July 2012 one horizontal borehole in the natural Boom Clay formation
    at 223 m depth near Mol supplied nine laboratory specimens. Table 1 gives degrees
    of saturation of 95.2–98.4%. The authors took five successive thermal-probe readings
    for each of three orientations in each specimen. These are technical replicates
    within the one sampled formation. With its axis normal to bedding, the probe measured
    heat conduction parallel to bedding. For specimens TH6, TH12 and TH11 respectively,
    Table 2 gives 1.33, 1.56 and 1.58 W m⁻¹ K⁻¹ at the sampled saturations of 97.9%,
    95.2% and 96.3%. A separate correction to full saturation yielded 1.34, 1.59 and
    1.61 W m⁻¹ K⁻¹. These are modeled corrections to the same readings. Figure 4 distinguishes
    the apparent thermal conductivities measured at probe angles of 0°, 45° and 90°
    to the normal of bedding. The filled symbols for TH12 give approximately 1.59,
    1.43 and 1.30 W m⁻¹ K⁻¹. The corresponding TH11 values are about 1.60, 1.48 and
    1.23 W m⁻¹ K⁻¹. The values are plotted on the saturation-corrected scale. The
    bars span the five successive readings. A probe parallel to bedding at 90° samples
    conduction in more than one direction. From the 0° and 90° measurements the authors
    calculated the thermal conductivity perpendicular to bedding. Figure 4 shows about
    1.05 W m⁻¹ K⁻¹ for TH12 and 0.94 W m⁻¹ K⁻¹ for TH11. Across the nine specimens
    they report saturation-corrected values of 1.34–1.61 W m⁻¹ K⁻¹ parallel to bedding
    and 0.82–1.06 W m⁻¹ K⁻¹ perpendicular to bedding. These comparisons assume transverse
    isotropy, with the perpendicular values calculated from the directional measurements.
  target_ids:
  - habitatmech:GOLD.74550d0576
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mol-deep-clay-bedding-and-thermal-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Deep subsurface clay lacks direction-dependent thermal measurements on natural
    clay
  description: Changing the orientation of the thermal probe relative to the clay
    bedding changed its apparent conductivity reading. Conductivity parallel to bedding
    was obtained from one orientation. The perpendicular component was calculated
    from two orientations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.74550d0576
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay__e2edbbfb.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured orientation-dependent thermal conductivity with separate
    saturation corrections and calculated perpendicular values.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the natural clay formation and true count of specimens and boreholes.
  - Distinguish needle orientation, measured apparent conductivity and calculated
    principal components.
  - Check Table 2 before and after saturation correction and preserve both earlier
    soil studies.
  target_ids:
  - habitatmech:GOLD.74550d0576
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay__e2edbbfb.yaml
    role: Authoritative study graph
limitations:
- The nine specimens came from one source core. Repeated probe measurements quantify
  within-specimen variation. The manufacturer gives nominal probe accuracy of ±5%.
  Figure 4 bars mark the range of the five readings.
- A probe aligned parallel to bedding samples mixed heat flow. The perpendicular principal
  component and the correction to full saturation are calculations. The authors did
  not manipulate saturation independently in Table 2.
- The selected observations concern extracted, laboratory-tested clay. The study gives
  no population-level test of these two selected specimens.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T120440Z-mol-deep-boom-clay-suction-and-shrinkage
  relationship: The earlier Mol study compared suction and volume. This separate study
    tested directional heat conduction in field-excavated Boom Clay.
```
