# Compost fraction, drying shrinkage and water storage in constructed soils from Île-de-France

- Review: 20261218T145738Z-ile-de-france-compost-soil-shrinkage-and-pore-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:56:02.377810Z
- Finished UTC: 2026-12-18T14:57:38.396551Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cores of constructed compost soil contracted during evaporative drying. Increasing the compost fraction from zero to half the mixture volume raised the end-of-drying void ratio and the available water estimated from shrinkage curves.

## Scope And Provenance

Laboratory physical comparison of green-waste compost fractions in constructed soils from Île-de-France.

Selection: The PREGO record identifies compost soil. Deeb et al. compared constructed soils made with compost from urban green waste and excavated mineral soil. The mineral-only treatment provides the comparator.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d4249fc7aedc2dadc3ddbfa64ac8f80d13889c3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005747 | The native validation passed. |
| overlay | passed | True | ENVO:00005747 | The native validation passed. |
| strict | passed | True | ENVO:00005747 | The native validation passed. |

## Scientific And Domain Assessments

### Compost fraction, drying shrinkage and water storage in constructed soils from Île-de-France

evidence: supported. Targets: ENVO:00005747.

The mineral component was carbonated sandy material composited from eight locations at the Villeneuve-sous-Dammartin depot. The investigators prepared one batch at each of six compost fractions (0, 10, 20, 30, 40 and 50% of total mixture volume), with four containers per batch. Figure 2b follows pore volume as the 30% compost soil dried. Repeated core mass, height and diameter readings showed that the soil contracted as it lost water. The resulting shrinkage curves had four phases across the constructed mixtures. Figure 2c shows the separate pure compost material. One core from each container supplied the shrinkage series. Table II gives final void ratios of 1.20 ± 0.1, 1.42 ± 0.1 and 2.25 ± 0.1 m³ pore space per m³ solids at 0%, 30% and 50% compost (mean ± SE, four containers each). These are end-of-drying parameters from the fitted shrinkage curves. The six-treatment test gave F = 12.8, P &lt; 0.001. Table II gives total available water estimated from the shrinkage curves as 0.19, 0.27 and 0.39 m³ per m³ of soil at 0%, 30% and 50% compost. The estimated macro- and micropore contributions were 0.07 and 0.12 at 0%, and 0.15 and 0.24 at 50%. The total-water test compares all six treatments (F = 39.3, P &lt; 0.001).

## Findings

### F1: The existing compost soil studies lack a physical comparison of shrinkage and water storage across compost fractions

minor / open / confirmed; issue key: ile-de-france-compost-soil-shrinkage-and-pore-water.

Cores of constructed compost soil contracted during evaporative drying. Increasing the compost fraction from zero to half the mixture volume raised the end-of-drying void ratio and the available water estimated from shrinkage curves.

## Recommended Actions And Acceptance Checks

### ACT1

Add the constructed-soil drying, final void ratio and estimated available water observations.

- Verify the assigned compost fractions, mineral comparator, batch and container counts against the Methods.
- Confirm the shrinkage endpoint units, fitted water estimates and scope of the tests against Figures 2–3 and Table II.
- Verify the three prior studies and their existing evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; PREGO compost soil attestation and three earlier study graphs | supports | The PREGO record identifies compost soil. Deeb et al. compared constructed soils made with compost from urban green waste and excavated mineral soil. The mineral-only treatment provides the comparator. |
| E2 | https://doi.org/10.1016/S1002-0160(15)60059-5; Technosol parent materials and Table I, pp. 487–488 | supports | The mineral component was carbonated sandy material composited from eight locations at the Villeneuve-sous-Dammartin depot. The investigators prepared one batch at each of six compost fractions (0, 10, 20, 30, 40 and 50% of total mixture volume), with four containers per batch. |
| E3 | https://doi.org/10.1016/S1002-0160(15)60059-5; Soil shrinkage curve measurement, pp. 488–489, Fig. 2b and Results pp. 490–491 | supports | Figure 2b follows pore volume as the 30% compost soil dried. Repeated core mass, height and diameter readings showed that the soil contracted as it lost water. The resulting shrinkage curves had four phases across the constructed mixtures. Figure 2c shows the separate pure compost material. One core from each container supplied the shrinkage series. |
| E4 | https://doi.org/10.1016/S1002-0160(15)60059-5; Statistical analysis p. 490, Fig. 3 p. 492 and Table II, final void ratio row p. 493 | supports | Table II gives final void ratios of 1.20 ± 0.1, 1.42 ± 0.1 and 2.25 ± 0.1 m³ pore space per m³ solids at 0%, 30% and 50% compost (mean ± SE, four containers each). These are end-of-drying parameters from the fitted shrinkage curves. The six-treatment test gave F = 12.8, P &lt; 0.001. |
| E5 | https://doi.org/10.1016/S1002-0160(15)60059-5; Table II, volumetric available water rows and footnotes p. 493, Fig. 5 | supports | Table II gives total available water estimated from the shrinkage curves as 0.19, 0.27 and 0.39 m³ per m³ of soil at 0%, 30% and 50% compost. The estimated macro- and micropore contributions were 0.07 and 0.12 at 0%, and 0.15 and 0.24 at 50%. The total-water test compares all six treatments (F = 39.3, P &lt; 0.001). |

## Limits And Additional Notes

- Four containers per composition shared one prepared batch. The field mineral material was one composite from eight depot locations.
- Measurements of core mass and dimensions underlie the shrinkage curves. Water partitioning between pore classes and total available water were estimated, and plant uptake was unmeasured.
- The reported F tests compare all six compost fractions. The 30% versus 50% comparison has no separate P value in Table II.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T145738Z-ile-de-france-compost-soil-shrinkage-and-pore-water
kind: record
repository: CultureBotAI/HabitatMech
title: Compost fraction, drying shrinkage and water storage in constructed soils from
  Île-de-France
started_at: '2026-12-18T14:56:02.377810Z'
finished_at: '2026-12-18T14:57:38.396551Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study, separated repeated dimensional and
    mass measurements from fitted endpoints, and checked the Table II water balance
    and omnibus tests with a second reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cores of constructed compost soil contracted during evaporative drying. Increasing
  the compost fraction from zero to half the mixture volume raised the end-of-drying
  void ratio and the available water estimated from shrinkage curves.
source:
  git_revision: 4d4249fc7aedc2dadc3ddbfa64ac8f80d13889c3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: af652a7859a415088e3c7b44fe43c02e531c1afaa18d6bb4ac4349d4041ad9d0
    role: target
  - path: reviews/structured/20261217T064540Z-new-york-compost-soil-sediment-amendment/review.yaml
    sha256: c9f37400da226491525e677cd819091a80f42742e982e2611db3422ba32e53f1
    role: context
targets:
- target_id: ENVO:00005747
  label: compost soil
  path: data/habitats/terrestrial/compost_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
scope:
  description: Laboratory physical comparison of green-waste compost fractions in
    constructed soils from Île-de-France.
  selection: The PREGO record identifies compost soil. Deeb et al. compared constructed
    soils made with compost from urban green waste and excavated mineral soil. The
    mineral-only treatment provides the comparator.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml
  locator: PREGO compost soil attestation and three earlier study graphs
  summary: The PREGO record identifies compost soil. Deeb et al. compared constructed
    soils made with compost from urban green waste and excavated mineral soil. The
    mineral-only treatment provides the comparator.
  snapshot_sha256: af652a7859a415088e3c7b44fe43c02e531c1afaa18d6bb4ac4349d4041ad9d0
  accessed_at: '2026-12-18T14:57:38.396551Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/S1002-0160(15)60059-5
  locator: Technosol parent materials and Table I, pp. 487–488
  summary: The mineral component was carbonated sandy material composited from eight
    locations at the Villeneuve-sous-Dammartin depot. The investigators prepared one
    batch at each of six compost fractions (0, 10, 20, 30, 40 and 50% of total mixture
    volume), with four containers per batch.
  snapshot_sha256: 4902a1062cf621ee3bf9605e46042a7d69d9b1526090315e7e15061ec6c46ddb
  accessed_at: '2026-12-18T14:57:38.396551Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S1002-0160(15)60059-5
  locator: Soil shrinkage curve measurement, pp. 488–489, Fig. 2b and Results pp.
    490–491
  summary: Figure 2b follows pore volume as the 30% compost soil dried. Repeated core
    mass, height and diameter readings showed that the soil contracted as it lost
    water. The resulting shrinkage curves had four phases across the constructed mixtures.
    Figure 2c shows the separate pure compost material. One core from each container
    supplied the shrinkage series.
  snapshot_sha256: 4902a1062cf621ee3bf9605e46042a7d69d9b1526090315e7e15061ec6c46ddb
  accessed_at: '2026-12-18T14:57:38.396551Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S1002-0160(15)60059-5
  locator: Statistical analysis p. 490, Fig. 3 p. 492 and Table II, final void ratio
    row p. 493
  summary: Table II gives final void ratios of 1.20 ± 0.1, 1.42 ± 0.1 and 2.25 ± 0.1
    m³ pore space per m³ solids at 0%, 30% and 50% compost (mean ± SE, four containers
    each). These are end-of-drying parameters from the fitted shrinkage curves. The
    six-treatment test gave F = 12.8, P < 0.001.
  snapshot_sha256: 4902a1062cf621ee3bf9605e46042a7d69d9b1526090315e7e15061ec6c46ddb
  accessed_at: '2026-12-18T14:57:38.396551Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S1002-0160(15)60059-5
  locator: Table II, volumetric available water rows and footnotes p. 493, Fig. 5
  summary: Table II gives total available water estimated from the shrinkage curves
    as 0.19, 0.27 and 0.39 m³ per m³ of soil at 0%, 30% and 50% compost. The estimated
    macro- and micropore contributions were 0.07 and 0.12 at 0%, and 0.15 and 0.24
    at 50%. The total-water test compares all six treatments (F = 39.3, P < 0.001).
  snapshot_sha256: 4902a1062cf621ee3bf9605e46042a7d69d9b1526090315e7e15061ec6c46ddb
  accessed_at: '2026-12-18T14:57:38.396551Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/compost_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ile-de-france-compost-soil-shrinkage-and-pore-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ile-de-france-compost-soil-shrinkage-and-pore-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ile-de-france-compost-soil-shrinkage-and-pore-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Compost fraction, drying shrinkage and water storage in constructed soils
    from Île-de-France
  outcome: supported
  summary: The mineral component was carbonated sandy material composited from eight
    locations at the Villeneuve-sous-Dammartin depot. The investigators prepared one
    batch at each of six compost fractions (0, 10, 20, 30, 40 and 50% of total mixture
    volume), with four containers per batch. Figure 2b follows pore volume as the
    30% compost soil dried. Repeated core mass, height and diameter readings showed
    that the soil contracted as it lost water. The resulting shrinkage curves had
    four phases across the constructed mixtures. Figure 2c shows the separate pure
    compost material. One core from each container supplied the shrinkage series.
    Table II gives final void ratios of 1.20 ± 0.1, 1.42 ± 0.1 and 2.25 ± 0.1 m³ pore
    space per m³ solids at 0%, 30% and 50% compost (mean ± SE, four containers each).
    These are end-of-drying parameters from the fitted shrinkage curves. The six-treatment
    test gave F = 12.8, P < 0.001. Table II gives total available water estimated
    from the shrinkage curves as 0.19, 0.27 and 0.39 m³ per m³ of soil at 0%, 30%
    and 50% compost. The estimated macro- and micropore contributions were 0.07 and
    0.12 at 0%, and 0.15 and 0.24 at 50%. The total-water test compares all six treatments
    (F = 39.3, P < 0.001).
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: ile-de-france-compost-soil-shrinkage-and-pore-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing compost soil studies lack a physical comparison of shrinkage
    and water storage across compost fractions
  description: Cores of constructed compost soil contracted during evaporative drying.
    Increasing the compost fraction from zero to half the mixture volume raised the
    end-of-drying void ratio and the available water estimated from shrinkage curves.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the constructed-soil drying, final void ratio and estimated available
    water observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the assigned compost fractions, mineral comparator, batch and container
    counts against the Methods.
  - Confirm the shrinkage endpoint units, fitted water estimates and scope of the
    tests against Figures 2–3 and Table II.
  - Verify the three prior studies and their existing evidence.
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
limitations:
- Four containers per composition shared one prepared batch. The field mineral material
  was one composite from eight depot locations.
- Measurements of core mass and dimensions underlie the shrinkage curves. Water partitioning
  between pore classes and total available water were estimated, and plant uptake
  was unmeasured.
- The reported F tests compare all six compost fractions. The 30% versus 50% comparison
  has no separate P value in Table II.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T064540Z-new-york-compost-soil-sediment-amendment
  relationship: The New York study tested sediment addition and respiration in other
    compost soils. The present study measures soil shrinkage and estimates water storage.
```
