# Crude oil altered packing density and drainage measurements in Buena Vista clay

- Review: 20261219T013540Z-buena-vista-vertisol-crude-oil-and-density
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T01:34:11.654133Z
- Finished UTC: 2026-12-19T01:35:40.359266Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Marín García compared untreated and oil-amended portions of a surface Vertisol collected in Buena Vista, Tabasco. The oil grade and dose changed the bulk density and particle density of the processed soil. Heavy crude also left more water in a 24-hour column assay, where surface water persisted on some samples.

## Scope And Provenance

Oil-dependent repacked-soil measurements on a homogenized, clay-textured Vertisol from Buena Vista.

Selection: The existing Karamay and Tabasco graphs address extractable petroleum and repellency. This experiment measured the density and drainage behavior of a separately collected Vertisol.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a577f3b29559c66eac9529662bd741054fd22167.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1987807a0b | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml | generated | oil-contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |

## Scientific And Domain Assessments

### Crude oil altered packing density and drainage measurements in Buena Vista clay

evidence: supported. Targets: habitatmech:GOLD.1987807a0b.

Native surface soil came from the upper 30 cm of a Vertisol at Buena Vista near Cárdenas, Tabasco. The original soil tested as 60.0% clay, 39.3% silt and 0.7% sand. Around 60 kg of material from one location was dried, ground, sieved and homogenized before the oil comparisons. Four grades of crude oil were applied at 1%, 2%, 4% and 8% of dry soil mass. The randomized design comprised three vessels for each of the 16 combinations and three untreated vessels, 51 in total. The material from each mixture was distributed to vessels. The report gives no count of independently prepared mixtures within each treatment. Bulk density was measured as mass per bulk volume after tapping the processed soil in a graduated cylinder. The untreated clay gave 1.10 g/cm³. At 4% oil, medium and heavy grades gave 1.01 and 0.96 g/cm³, respectively. At 8% light crude the value was 1.01 g/cm³. The analysis across grades and doses gave P &lt; 0.001. These measurements describe repacked soil. The water-pycnometer measurement gave particle densities of 2.36 g/cm³ for untreated soil and 2.13 g/cm³ at 8% light crude. The original reports no significant particle-density difference from the control at 1% or 2% medium or heavy crude in its Tukey comparisons. The calculated porosity in Figure 14 used both particle and bulk density. After a 24-hour drainage period, the author weighed the column samples wet and again after oven drying. At 4% heavy crude the reported moisture rose from 36.7% in untreated clay to 41.9%. The 2% and 4% heavy-crude treatments differed from the control (P &lt; 0.0001). Visible surface water remained on some samples, particularly with heavy crude, and could increase the apparent field-capacity estimate.

## Findings

### F1: The oil-contaminated clay graph lacks measured density and drainage responses from the Buena Vista trial

minor / open / confirmed; issue key: buena-vista-vertisol-crude-oil-and-density.

Marín García compared untreated and oil-amended portions of a surface Vertisol collected in Buena Vista, Tabasco. The oil grade and dose changed the bulk density and particle density of the processed soil. Heavy crude also left more water in a 24-hour column assay, where surface water persisted on some samples.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Buena Vista clay density and 24-hour water observations with their measurement and replication limits.

- Retain the clay soil owner, seven GOLD organism assertions and three prior studies.
- Check the experimental treatment units, selected densities and the measured water percentage.
- Keep calculated porosity distinct and qualify the 24-hour water measurement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml; Source-qualified GOLD clay soil and three prior graphs | supports | Seven GOLD organism assertions attest the oil-contaminated clay source category. The Buena Vista material is an independent experimental case. |
| E2 | https://ri.ujat.mx/handle/200.500.12107/80; Methods §§7.1–7.3 p. 25–26 and Table 5 p. 38, source, depth and original soil texture | supports | Native surface soil came from the upper 30 cm of a Vertisol at Buena Vista near Cárdenas, Tabasco. The original soil tested as 60.0% clay, 39.3% silt and 0.7% sand. Around 60 kg of material from one location was dried, ground, sieved and homogenized before the oil comparisons. |
| E3 | https://ri.ujat.mx/handle/200.500.12107/80; Methods §§7.5–7.6 pp. 34–35 and Figure 9, dry-mass treatment loadings and allocation of 51 experimental units | supports | Four grades of crude oil were applied at 1%, 2%, 4% and 8% of dry soil mass. The randomized design comprised three vessels for each of the 16 combinations and three untreated vessels, 51 in total. The material from each mixture was distributed to vessels. The report gives no count of independently prepared mixtures within each treatment. |
| E4 | https://ri.ujat.mx/handle/200.500.12107/80; Abstract, Methods §7.3.6 p. 27, Results §8.3.1 p. 41 and Figure 12, mass of repacked soil per bulk volume | supports | Bulk density was measured as mass per bulk volume after tapping the processed soil in a graduated cylinder. The untreated clay gave 1.10 g/cm³. At 4% oil, medium and heavy grades gave 1.01 and 0.96 g/cm³, respectively. At 8% light crude the value was 1.01 g/cm³. The analysis across grades and doses gave P &lt; 0.001. These measurements describe repacked soil. |
| E5 | https://ri.ujat.mx/handle/200.500.12107/80; Abstract, Table 5 p. 38, Results §§8.3.2–8.3.3 pp. 42–44 and Figures 13–14, particle density, comparisons and calculated porosity | supports | The water-pycnometer measurement gave particle densities of 2.36 g/cm³ for untreated soil and 2.13 g/cm³ at 8% light crude. The original reports no significant particle-density difference from the control at 1% or 2% medium or heavy crude in its Tukey comparisons. The calculated porosity in Figure 14 used both particle and bulk density. |
| E6 | https://ri.ujat.mx/handle/200.500.12107/80; Abstract, Methods §7.3.11 p. 29 and Results §8.3.7 pp. 53–54, Figure 22, observed residual surface water and water percentage following drainage | supports | After a 24-hour drainage period, the author weighed the column samples wet and again after oven drying. At 4% heavy crude the reported moisture rose from 36.7% in untreated clay to 41.9%. The 2% and 4% heavy-crude treatments differed from the control (P &lt; 0.0001). Visible surface water remained on some samples, particularly with heavy crude, and could increase the apparent field-capacity estimate. |

## Limits And Additional Notes

- The sampled field material is a homogenized topsoil from one site. Vessel replication and the three control determinations characterize that material. The study gives no independent field-site replication.
- Repacked cylinder bulk density and pycnometer particle density are different physical quantities. Porosity was calculated from their ratio.
- Residual free water in the Colman-column assay can inflate the reported field capacity. The study did not measure in situ soil storage or plant-available water in this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T013540Z-buena-vista-vertisol-crude-oil-and-density
kind: record
repository: CultureBotAI/HabitatMech
title: Crude oil altered packing density and drainage measurements in Buena Vista
  clay
started_at: '2026-12-19T01:34:11.654133Z'
finished_at: '2026-12-19T01:35:40.359266Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the institutional original and read the original table
    and plotted treatment means. The measurements and experimental units were cross-checked
    separately from the other Tabasco soil studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Marín García compared untreated and oil-amended portions of a surface Vertisol
  collected in Buena Vista, Tabasco. The oil grade and dose changed the bulk density
  and particle density of the processed soil. Heavy crude also left more water in
  a 24-hour column assay, where surface water persisted on some samples.
source:
  git_revision: a577f3b29559c66eac9529662bd741054fd22167
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
    sha256: 97e0641ead7f6732b1417dac807ef02886b959e1685be5370f7b63d641e300e5
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261217T011713Z-tabasco-floodable-clay-oil-wettability/review.yaml
    sha256: b2fc6c6b7e88772f0ba892766013255b9a772e04144bae7b4e8116948de0e435
    role: context
targets:
- target_id: habitatmech:GOLD.1987807a0b
  label: oil-contaminated clay soil
  path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Oil-dependent repacked-soil measurements on a homogenized, clay-textured
    Vertisol from Buena Vista.
  selection: The existing Karamay and Tabasco graphs address extractable petroleum
    and repellency. This experiment measured the density and drainage behavior of
    a separately collected Vertisol.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1987807a0b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  locator: Source-qualified GOLD clay soil and three prior graphs
  summary: Seven GOLD organism assertions attest the oil-contaminated clay source
    category. The Buena Vista material is an independent experimental case.
  snapshot_sha256: 97e0641ead7f6732b1417dac807ef02886b959e1685be5370f7b63d641e300e5
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://ri.ujat.mx/handle/200.500.12107/80
  locator: Methods §§7.1–7.3 p. 25–26 and Table 5 p. 38, source, depth and original
    soil texture
  summary: Native surface soil came from the upper 30 cm of a Vertisol at Buena Vista
    near Cárdenas, Tabasco. The original soil tested as 60.0% clay, 39.3% silt and
    0.7% sand. Around 60 kg of material from one location was dried, ground, sieved
    and homogenized before the oil comparisons.
  snapshot_sha256: 5b9bbb7577e2a203c22f35f47a15930f0f5066f2a4cc909b9f1c8ea46399e001
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://ri.ujat.mx/handle/200.500.12107/80
  locator: Methods §§7.5–7.6 pp. 34–35 and Figure 9, dry-mass treatment loadings and
    allocation of 51 experimental units
  summary: Four grades of crude oil were applied at 1%, 2%, 4% and 8% of dry soil
    mass. The randomized design comprised three vessels for each of the 16 combinations
    and three untreated vessels, 51 in total. The material from each mixture was distributed
    to vessels. The report gives no count of independently prepared mixtures within
    each treatment.
  snapshot_sha256: 5b9bbb7577e2a203c22f35f47a15930f0f5066f2a4cc909b9f1c8ea46399e001
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://ri.ujat.mx/handle/200.500.12107/80
  locator: Abstract, Methods §7.3.6 p. 27, Results §8.3.1 p. 41 and Figure 12, mass
    of repacked soil per bulk volume
  summary: Bulk density was measured as mass per bulk volume after tapping the processed
    soil in a graduated cylinder. The untreated clay gave 1.10 g/cm³. At 4% oil, medium
    and heavy grades gave 1.01 and 0.96 g/cm³, respectively. At 8% light crude the
    value was 1.01 g/cm³. The analysis across grades and doses gave P < 0.001. These
    measurements describe repacked soil.
  snapshot_sha256: 5b9bbb7577e2a203c22f35f47a15930f0f5066f2a4cc909b9f1c8ea46399e001
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://ri.ujat.mx/handle/200.500.12107/80
  locator: Abstract, Table 5 p. 38, Results §§8.3.2–8.3.3 pp. 42–44 and Figures 13–14,
    particle density, comparisons and calculated porosity
  summary: The water-pycnometer measurement gave particle densities of 2.36 g/cm³
    for untreated soil and 2.13 g/cm³ at 8% light crude. The original reports no significant
    particle-density difference from the control at 1% or 2% medium or heavy crude
    in its Tukey comparisons. The calculated porosity in Figure 14 used both particle
    and bulk density.
  snapshot_sha256: 5b9bbb7577e2a203c22f35f47a15930f0f5066f2a4cc909b9f1c8ea46399e001
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://ri.ujat.mx/handle/200.500.12107/80
  locator: Abstract, Methods §7.3.11 p. 29 and Results §8.3.7 pp. 53–54, Figure 22,
    observed residual surface water and water percentage following drainage
  summary: After a 24-hour drainage period, the author weighed the column samples
    wet and again after oven drying. At 4% heavy crude the reported moisture rose
    from 36.7% in untreated clay to 41.9%. The 2% and 4% heavy-crude treatments differed
    from the control (P < 0.0001). Visible surface water remained on some samples,
    particularly with heavy crude, and could increase the apparent field-capacity
    estimate.
  snapshot_sha256: 5b9bbb7577e2a203c22f35f47a15930f0f5066f2a4cc909b9f1c8ea46399e001
  accessed_at: '2026-12-19T01:35:40.359266Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/buena-vista-vertisol-crude-oil-and-density/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/buena-vista-vertisol-crude-oil-and-density/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/buena-vista-vertisol-crude-oil-and-density/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Crude oil altered packing density and drainage measurements in Buena Vista
    clay
  outcome: supported
  summary: Native surface soil came from the upper 30 cm of a Vertisol at Buena Vista
    near Cárdenas, Tabasco. The original soil tested as 60.0% clay, 39.3% silt and
    0.7% sand. Around 60 kg of material from one location was dried, ground, sieved
    and homogenized before the oil comparisons. Four grades of crude oil were applied
    at 1%, 2%, 4% and 8% of dry soil mass. The randomized design comprised three vessels
    for each of the 16 combinations and three untreated vessels, 51 in total. The
    material from each mixture was distributed to vessels. The report gives no count
    of independently prepared mixtures within each treatment. Bulk density was measured
    as mass per bulk volume after tapping the processed soil in a graduated cylinder.
    The untreated clay gave 1.10 g/cm³. At 4% oil, medium and heavy grades gave 1.01
    and 0.96 g/cm³, respectively. At 8% light crude the value was 1.01 g/cm³. The
    analysis across grades and doses gave P < 0.001. These measurements describe repacked
    soil. The water-pycnometer measurement gave particle densities of 2.36 g/cm³ for
    untreated soil and 2.13 g/cm³ at 8% light crude. The original reports no significant
    particle-density difference from the control at 1% or 2% medium or heavy crude
    in its Tukey comparisons. The calculated porosity in Figure 14 used both particle
    and bulk density. After a 24-hour drainage period, the author weighed the column
    samples wet and again after oven drying. At 4% heavy crude the reported moisture
    rose from 36.7% in untreated clay to 41.9%. The 2% and 4% heavy-crude treatments
    differed from the control (P < 0.0001). Visible surface water remained on some
    samples, particularly with heavy crude, and could increase the apparent field-capacity
    estimate.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: buena-vista-vertisol-crude-oil-and-density
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The oil-contaminated clay graph lacks measured density and drainage responses
    from the Buena Vista trial
  description: Marín García compared untreated and oil-amended portions of a surface
    Vertisol collected in Buena Vista, Tabasco. The oil grade and dose changed the
    bulk density and particle density of the processed soil. Heavy crude also left
    more water in a 24-hour column assay, where surface water persisted on some samples.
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
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Buena Vista clay density and 24-hour water observations with
    their measurement and replication limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the clay soil owner, seven GOLD organism assertions and three prior studies.
  - Check the experimental treatment units, selected densities and the measured water
    percentage.
  - Keep calculated porosity distinct and qualify the 24-hour water measurement.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- The sampled field material is a homogenized topsoil from one site. Vessel replication
  and the three control determinations characterize that material. The study gives
  no independent field-site replication.
- Repacked cylinder bulk density and pycnometer particle density are different physical
  quantities. Porosity was calculated from their ratio.
- Residual free water in the Colman-column assay can inflate the reported field capacity.
  The study did not measure in situ soil storage or plant-available water in this
  comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T011713Z-tabasco-floodable-clay-oil-wettability
  relationship: follows_up
```
