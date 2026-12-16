# Soil acidity and reduced sulfur after tidal restoration at East Trinity

- Review: 20261216T173302Z-east-trinity-coastal-soil-acidity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:32:14.084652Z
- Finished UTC: 2026-12-16T17:33:02.696307Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Former sulfuric horizons at East Trinity became less acidic and accumulated reduced inorganic sulfur during five years of tidal restoration. The deeper sulfidic material retained some acidity.

## Scope And Provenance

Soil profiles in the tidally inundated part of the Firewood Creek catchment at East Trinity, Queensland.

Selection: The investigators sampled acid sulfate soils on a coastal plain. The field measurements concern the former sulfuric soil horizons and identify a separate depth limit in underlying sulfidic soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bf402adb4183f530eac69c7d18b03a15c21c5e62.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |

## Scientific And Domain Assessments

### Changes in coastal acid sulfate soil during tidal restoration

evidence: supported. Targets: habitatmech:GOLD.6d518b2c16.

Johnston and colleagues compared soil profiles in the Firewood Creek catchment of East Trinity, Queensland, before and after about five years of restored tidal exchange. Partial reopening of floodgates admitted seawater. The restoration program also treated residual acidic drainage with hydrated lime. Former sulfuric horizons in the tidally flooded area showed a pH increase of about 2–3 units. In the study's example profile, residual acidity persisted below 1 m in underlying sulfidic soil. The investigators reported that titratable actual acidity in the former sulfuric horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately five years of tidal flooding. Reduced inorganic sulfur in the former sulfuric horizons increased by about 60 µmol per gram of soil. Electron microscopy and elemental analysis of soil from these horizons corroborated formation of new pyrite.

## Findings

### F1: East Trinity soil profiles document acidity and sulfur changes during restoration

minor / open / confirmed; issue key: east-trinity-coastal-soil-acidity.

Johnston and colleagues compared soil profiles in the Firewood Creek catchment of East Trinity, Queensland, before and after about five years of restored tidal exchange. Partial reopening of floodgates admitted seawater. The restoration program also treated residual acidic drainage with hydrated lime. Former sulfuric horizons in the tidally flooded area showed a pH increase of about 2–3 units. In the study's example profile, residual acidity persisted below 1 m in underlying sulfidic soil. The investigators reported that titratable actual acidity in the former sulfuric horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately five years of tidal flooding. Reduced inorganic sulfur in the former sulfuric horizons increased by about 60 µmol per gram of soil. Electron microscopy and elemental analysis of soil from these horizons corroborated formation of new pyrite.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured pH, titratable acidity and reduced inorganic sulfur responses from East Trinity.

- Report the changes in the former sulfuric horizons.
- Identify the lower-profile residual acidity and the drainage-water lime treatment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/acid_sulfate_soil.yaml; Native identity and source attestation | supports | The investigators sampled acid sulfate soils on a coastal plain. The field measurements concern the former sulfuric soil horizons and identify a separate depth limit in underlying sulfidic soil. |
| E2 | https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf; Firewood Creek study area and Figures 7–8. | supports | Former sulfuric horizons at East Trinity became less acidic and accumulated reduced inorganic sulfur during five years of tidal restoration. The deeper sulfidic material retained some acidity. |
| E3 | https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf; Study area, remediation program and soil sampling, pp. 2–5. | supports | Johnston and colleagues compared soil profiles in the Firewood Creek catchment of East Trinity, Queensland, before and after about five years of restored tidal exchange. Partial reopening of floodgates admitted seawater. The restoration program also treated residual acidic drainage with hydrated lime. |
| E4 | https://doi.org/10.1016/j.geoderma.2008.12.013; Curator readback of the journal abstract, checked against Figure 7 in the authors' field report. | supports | Former sulfuric horizons in the tidally flooded area showed a pH increase of about 2–3 units. In the study's example profile, residual acidity persisted below 1 m in underlying sulfidic soil. |
| E5 | https://doi.org/10.1016/j.geoderma.2008.12.013; Curator readback of the journal abstract, titratable actual acidity after five years of flooding. | supports | The investigators reported that titratable actual acidity in the former sulfuric horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately five years of tidal flooding. |
| E6 | https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf; Soil acidity and reformation of pyrite, Figures 7–8. | supports | Reduced inorganic sulfur in the former sulfuric horizons increased by about 60 µmol per gram of soil. Electron microscopy and elemental analysis of soil from these horizons corroborated formation of new pyrite. |

## Limits And Additional Notes

- The before-and-after comparison cannot apportion the contributions of alkalinity inputs, iron reduction and sulfate reduction.
- The plotted example profile retains acidity at depth; restoration responses vary within the soil profile.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T173302Z-east-trinity-coastal-soil-acidity
kind: record
repository: CultureBotAI/HabitatMech
title: Soil acidity and reduced sulfur after tidal restoration at East Trinity
started_at: '2026-12-16T17:32:14.084652Z'
finished_at: '2026-12-16T17:33:02.696307Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators' report from the field site, including
    Figures 1 and 7–8, and checked their measurements against the Geoderma article
    abstract. Distinguished residual drainage treatment from the soil measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Former sulfuric horizons at East Trinity became less acidic and accumulated
  reduced inorganic sulfur during five years of tidal restoration. The deeper sulfidic
  material retained some acidity.
source:
  git_revision: bf402adb4183f530eac69c7d18b03a15c21c5e62
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: c1817f30790d4274414fd5270ade214c38b0060fed488c36ad3d4e08b90075ec
    role: target
  - path: reviews/structured/20261215T181328Z-coastal-acid-sulfate-soil-groundwater/review.yaml
    sha256: 9bef7012abd02cbd9c56ccc55798cc1308fc58c23649f799522baa49baf0cfa6
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  label: coastal acid sulfate soil
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
scope:
  description: Soil profiles in the tidally inundated part of the Firewood Creek catchment
    at East Trinity, Queensland.
  selection: The investigators sampled acid sulfate soils on a coastal plain. The
    field measurements concern the former sulfuric soil horizons and identify a separate
    depth limit in underlying sulfidic soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/acid_sulfate_soil.yaml
  locator: Native identity and source attestation
  summary: The investigators sampled acid sulfate soils on a coastal plain. The field
    measurements concern the former sulfuric soil horizons and identify a separate
    depth limit in underlying sulfidic soil.
  snapshot_sha256: c1817f30790d4274414fd5270ade214c38b0060fed488c36ad3d4e08b90075ec
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf
  locator: Firewood Creek study area and Figures 7–8.
  summary: Former sulfuric horizons at East Trinity became less acidic and accumulated
    reduced inorganic sulfur during five years of tidal restoration. The deeper sulfidic
    material retained some acidity.
  snapshot_sha256: 50279f041f6ed1246d1f3317c0bd9826c07a747e4c30dba8f9f36b3638655461
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf
  locator: Study area, remediation program and soil sampling, pp. 2–5.
  summary: Johnston and colleagues compared soil profiles in the Firewood Creek catchment
    of East Trinity, Queensland, before and after about five years of restored tidal
    exchange. Partial reopening of floodgates admitted seawater. The restoration program
    also treated residual acidic drainage with hydrated lime.
  snapshot_sha256: 50279f041f6ed1246d1f3317c0bd9826c07a747e4c30dba8f9f36b3638655461
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.12.013
  locator: Curator readback of the journal abstract, checked against Figure 7 in the
    authors' field report.
  summary: Former sulfuric horizons in the tidally flooded area showed a pH increase
    of about 2–3 units. In the study's example profile, residual acidity persisted
    below 1 m in underlying sulfidic soil.
  snapshot_sha256: b3068e7f34ef41efbc9b5e03b8669d84dc5f0df39c5766c91e84d0121b8d2dac
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.12.013
  locator: Curator readback of the journal abstract, titratable actual acidity after
    five years of flooding.
  summary: The investigators reported that titratable actual acidity in the former
    sulfuric horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately
    five years of tidal flooding.
  snapshot_sha256: b3068e7f34ef41efbc9b5e03b8669d84dc5f0df39c5766c91e84d0121b8d2dac
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.coastalconference.com/2009/papers2009/Scott%20Johnston%20Full%20paper.pdf
  locator: Soil acidity and reformation of pyrite, Figures 7–8.
  summary: Reduced inorganic sulfur in the former sulfuric horizons increased by about
    60 µmol per gram of soil. Electron microscopy and elemental analysis of soil from
    these horizons corroborated formation of new pyrite.
  snapshot_sha256: 50279f041f6ed1246d1f3317c0bd9826c07a747e4c30dba8f9f36b3638655461
  accessed_at: '2026-12-16T17:33:02.696307Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/acid_sulfate_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-trinity-coastal-soil-acidity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-trinity-coastal-soil-acidity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-trinity-coastal-soil-acidity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Changes in coastal acid sulfate soil during tidal restoration
  outcome: supported
  summary: Johnston and colleagues compared soil profiles in the Firewood Creek catchment
    of East Trinity, Queensland, before and after about five years of restored tidal
    exchange. Partial reopening of floodgates admitted seawater. The restoration program
    also treated residual acidic drainage with hydrated lime. Former sulfuric horizons
    in the tidally flooded area showed a pH increase of about 2–3 units. In the study's
    example profile, residual acidity persisted below 1 m in underlying sulfidic soil.
    The investigators reported that titratable actual acidity in the former sulfuric
    horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately five
    years of tidal flooding. Reduced inorganic sulfur in the former sulfuric horizons
    increased by about 60 µmol per gram of soil. Electron microscopy and elemental
    analysis of soil from these horizons corroborated formation of new pyrite.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: east-trinity-coastal-soil-acidity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: East Trinity soil profiles document acidity and sulfur changes during restoration
  description: Johnston and colleagues compared soil profiles in the Firewood Creek
    catchment of East Trinity, Queensland, before and after about five years of restored
    tidal exchange. Partial reopening of floodgates admitted seawater. The restoration
    program also treated residual acidic drainage with hydrated lime. Former sulfuric
    horizons in the tidally flooded area showed a pH increase of about 2–3 units.
    In the study's example profile, residual acidity persisted below 1 m in underlying
    sulfidic soil. The investigators reported that titratable actual acidity in the
    former sulfuric horizons fell by about 40–50 µmol H⁺ per gram of soil after approximately
    five years of tidal flooding. Reduced inorganic sulfur in the former sulfuric
    horizons increased by about 60 µmol per gram of soil. Electron microscopy and
    elemental analysis of soil from these horizons corroborated formation of new pyrite.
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
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured pH, titratable acidity and reduced inorganic sulfur
    responses from East Trinity.
  finding_ids:
  - F1
  acceptance_checks:
  - Report the changes in the former sulfuric horizons.
  - Identify the lower-profile residual acidity and the drainage-water lime treatment.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
limitations:
- The before-and-after comparison cannot apportion the contributions of alkalinity
  inputs, iron reduction and sulfate reduction.
- The plotted example profile retains acidity at depth; restoration responses vary
  within the soil profile.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T181328Z-coastal-acid-sulfate-soil-groundwater
  relationship: The earlier study measured groundwater levels under agricultural drainage
    in Finland. The East Trinity study measured soil chemistry during restoration
    of an Australian tidal wetland.
```
