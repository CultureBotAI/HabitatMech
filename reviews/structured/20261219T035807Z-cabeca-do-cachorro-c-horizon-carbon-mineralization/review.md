# Carbon mineralization in water-adjusted C-horizon cores from an Amazonian forest Podzol

- Review: 20261219T035807Z-cabeca-do-cachorro-c-horizon-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:56:55.812894Z
- Finished UTC: 2026-12-19T03:58:07.381907Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Direct 68-day measurements quantify CO₂-C released by the sampled C and C2 materials across five matric potentials. The authors found no clear moisture-response trend. Four sample rows at each potential represent three forest profiles.

## Scope And Provenance

Direct respiratory carbon release in forest C-horizon soil from the first experiment.

Selection: The prior studies characterize horizon material physically or chemically. These incubations directly measured mineralization in the identified horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a4626dc1389c59f026c6a80f4265e7a8dd2d005e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon mineralization in water-adjusted C-horizon cores from an Amazonian forest Podzol

evidence: supported. Targets: habitatmech:GOLD.c1dd680dc7.

The investigators recovered C material beneath the Bh horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first referee identifies the sampling expedition as taking place in the Amazon forest. For each matric potential, the respiration files group four rows as C. The companion depth table identifies p7/C2 at 320 cm, o7/C and C2 at 230 and 330 cm, and p10/C at 210 cm. The original Methods summarize collection to 3 m. At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, cumulative release over 68 days averaged 0.3950, 0.4050, 0.3575, 0.1975 and 0.6475 mg CO₂-C per gram of C-horizon soil. Arithmetic means give equal weight to the four deposited rows per potential, including two depths in profile o7. The three field profiles were sampled within one forest area. Figure 2A and Results §3.1 report no clear trend with matric potential. The separately normalized values averaged 47.29, 24.10, 47.51, 23.22 and 39.61 mg CO₂-C per gram of C-horizon soil carbon over 68 days at the five potentials in order from saturation to −1585 kPa. These means use each of the four C rows per potential in Respiro_g_soilC.csv. The C and C2 rows in the companion depth table are both included under C in the respiration files. Figure 2B and Results §3.1 report no significant difference among horizons within an individual matric potential for respiration per gram of soil carbon. The authors reported no consistent response to water potential within the C horizon. Attributing the response of Bh soil to added nitrogen or oxygen to the deeper C material would require a separate experiment.

## Findings

### F1: Direct C-horizon soil respiration is missing from the native graph

minor / open / confirmed; issue key: cabeca-do-cachorro-c-horizon-carbon-mineralization.

Direct 68-day measurements quantify CO₂-C released by the sampled C and C2 materials across five matric potentials. The authors found no clear moisture-response trend. Four sample rows at each potential represent three forest profiles.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured 68-day C-horizon respiration at the five water potentials.

- Preserve all previous graphs, source assertions and identity.
- Distinguish the soil and soil-carbon denominators.
- Preserve the field-profile count and the authors’ stated null or pooled comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml; Native forest horizon identity and existing graphs | supports | The prior 4 graphs characterize the named horizon. |
| E2 | DOI:10.5194/bg-23-1279-2026; Methods §§2.1–2.3 and Figure 2; author response to referee 1 on sampling; Zenodo C_N_CN_incubation_pF.csv | supports | The investigators recovered C material beneath the Bh horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first referee identifies the sampling expedition as taking place in the Amazon forest. For each matric potential, the respiration files group four rows as C. The companion depth table identifies p7/C2 at 320 cm, o7/C and C2 at 230 and 330 cm, and p10/C at 210 cm. The original Methods summarize collection to 3 m. |
| E3 | DOI:10.5281/zenodo.15824641; Respiro_g_soil.csv, C rows at pF 0, 1.7, 2.5, 3.5 and 4.2; Figure 2A | supports | At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, cumulative release over 68 days averaged 0.3950, 0.4050, 0.3575, 0.1975 and 0.6475 mg CO₂-C per gram of C-horizon soil. Arithmetic means give equal weight to the four deposited rows per potential, including two depths in profile o7. The three field profiles were sampled within one forest area. Figure 2A and Results §3.1 report no clear trend with matric potential. |
| E4 | DOI:10.5281/zenodo.15824641; Respiro_g_soilC.csv, C rows at the same five pF values; Figure 2B | supports | The separately normalized values averaged 47.29, 24.10, 47.51, 23.22 and 39.61 mg CO₂-C per gram of C-horizon soil carbon over 68 days at the five potentials in order from saturation to −1585 kPa. These means use each of the four C rows per potential in Respiro_g_soilC.csv. The C and C2 rows in the companion depth table are both included under C in the respiration files. |
| E5 | DOI:10.5194/bg-23-1279-2026; Figure 2B caption and Results §3.1 | supports | Figure 2B and Results §3.1 report no significant difference among horizons within an individual matric potential for respiration per gram of soil carbon. The authors reported no consistent response to water potential within the C horizon. Attributing the response of Bh soil to added nitrogen or oxygen to the deeper C material would require a separate experiment. |
| E6 | https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf; Response to referee 1, missing-treatment rationale | supports | The investigators locate this specific Podzol coring campaign in Amazon forest. |
| E7 | DOI:10.5281/zenodo.15824641; Site, Depth and Horizon columns at all matric potentials | supports | The archive includes two depths of o7 per potential. Four measurements represent three field profiles. The source gives no C-only estimate that independently assigns a monotonic water-potential effect. |

## Limits And Additional Notes

- The field locations were about 100 m apart within one Amazonian forest sampling area. Cultivation, community composition, taxa and landscape emissions were not measured.
- The archive includes two depths of o7 per potential. Four measurements represent three field profiles. The source gives no C-only estimate that independently assigns a monotonic water-potential effect.
- The quantities are cumulative CO₂-C from intact cores in the first experiment. Authors interpret release as organic C mineralization. The separate Bh-only mechanism and field extrapolation are outside the measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035807Z-cabeca-do-cachorro-c-horizon-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon mineralization in water-adjusted C-horizon cores from an Amazonian forest
  Podzol
started_at: '2026-12-19T03:56:55.812894Z'
finished_at: '2026-12-19T03:58:07.381907Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readings of the original article and deposited CSV
    rows, with different profile counts checked against the companion depth table.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Direct 68-day measurements quantify CO₂-C released by the sampled C and C2
  materials across five matric potentials. The authors found no clear moisture-response
  trend. Four sample rows at each potential represent three forest profiles.
source:
  git_revision: a4626dc1389c59f026c6a80f4265e7a8dd2d005e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: b6aa73bf2dd79312d3e9d6fc660e27e661daccca2c641f1a4590d5609eb76f43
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T115318Z-san-gerardo-forest-c-horizon-pressure-and-retained-water/review.yaml
    sha256: 0372e5f2430b2b63e2ac4dfd0a9ff04573d6279b87b69f36625e1dcd253f0d00
    role: context
targets:
- target_id: habitatmech:GOLD.c1dd680dc7
  label: tropical forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
scope:
  description: Direct respiratory carbon release in forest C-horizon soil from the
    first experiment.
  selection: The prior studies characterize horizon material physically or chemically.
    These incubations directly measured mineralization in the identified horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  locator: Native forest horizon identity and existing graphs
  summary: The prior 4 graphs characterize the named horizon.
  snapshot_sha256: b6aa73bf2dd79312d3e9d6fc660e27e661daccca2c641f1a4590d5609eb76f43
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/bg-23-1279-2026
  locator: Methods §§2.1–2.3 and Figure 2; author response to referee 1 on sampling;
    Zenodo C_N_CN_incubation_pF.csv
  summary: The investigators recovered C material beneath the Bh horizon in forest
    Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first
    referee identifies the sampling expedition as taking place in the Amazon forest.
    For each matric potential, the respiration files group four rows as C. The companion
    depth table identifies p7/C2 at 320 cm, o7/C and C2 at 230 and 330 cm, and p10/C
    at 210 cm. The original Methods summarize collection to 3 m.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Respiro_g_soil.csv, C rows at pF 0, 1.7, 2.5, 3.5 and 4.2; Figure 2A
  summary: At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, cumulative release
    over 68 days averaged 0.3950, 0.4050, 0.3575, 0.1975 and 0.6475 mg CO₂-C per gram
    of C-horizon soil. Arithmetic means give equal weight to the four deposited rows
    per potential, including two depths in profile o7. The three field profiles were
    sampled within one forest area. Figure 2A and Results §3.1 report no clear trend
    with matric potential.
  snapshot_sha256: c3cdd227cb3c05d09d7ff96083538dd7e12e3250e33b926da53c97989956a38d
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Respiro_g_soilC.csv, C rows at the same five pF values; Figure 2B
  summary: The separately normalized values averaged 47.29, 24.10, 47.51, 23.22 and
    39.61 mg CO₂-C per gram of C-horizon soil carbon over 68 days at the five potentials
    in order from saturation to −1585 kPa. These means use each of the four C rows
    per potential in Respiro_g_soilC.csv. The C and C2 rows in the companion depth
    table are both included under C in the respiration files.
  snapshot_sha256: d0794749334cd28488fdff1f19c0ea197abce53421493679aed19417cbe7597f
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.5194/bg-23-1279-2026
  locator: Figure 2B caption and Results §3.1
  summary: Figure 2B and Results §3.1 report no significant difference among horizons
    within an individual matric potential for respiration per gram of soil carbon.
    The authors reported no consistent response to water potential within the C horizon.
    Attributing the response of Bh soil to added nitrogen or oxygen to the deeper
    C material would require a separate experiment.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf
  locator: Response to referee 1, missing-treatment rationale
  summary: The investigators locate this specific Podzol coring campaign in Amazon
    forest.
  snapshot_sha256: be94918405bbb1f50f26b04775a49db21a0d23c369c7396a83330b701730308a
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Site, Depth and Horizon columns at all matric potentials
  summary: The archive includes two depths of o7 per potential. Four measurements
    represent three field profiles. The source gives no C-only estimate that independently
    assigns a monotonic water-potential effect.
  snapshot_sha256: 58b1492dac56bccd52afd2e0d893f6f488e0625d350882a4812a862b74b8194d
  accessed_at: '2026-12-19T03:58:07.381907Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cabeca-do-cachorro-c-horizon-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cabeca-do-cachorro-c-horizon-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cabeca-do-cachorro-c-horizon-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon mineralization in water-adjusted C-horizon cores from an Amazonian
    forest Podzol
  outcome: supported
  summary: The investigators recovered C material beneath the Bh horizon in forest
    Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first
    referee identifies the sampling expedition as taking place in the Amazon forest.
    For each matric potential, the respiration files group four rows as C. The companion
    depth table identifies p7/C2 at 320 cm, o7/C and C2 at 230 and 330 cm, and p10/C
    at 210 cm. The original Methods summarize collection to 3 m. At matric potentials
    of 0, −5, −31.6, −316 and −1585 kPa, cumulative release over 68 days averaged
    0.3950, 0.4050, 0.3575, 0.1975 and 0.6475 mg CO₂-C per gram of C-horizon soil.
    Arithmetic means give equal weight to the four deposited rows per potential, including
    two depths in profile o7. The three field profiles were sampled within one forest
    area. Figure 2A and Results §3.1 report no clear trend with matric potential.
    The separately normalized values averaged 47.29, 24.10, 47.51, 23.22 and 39.61
    mg CO₂-C per gram of C-horizon soil carbon over 68 days at the five potentials
    in order from saturation to −1585 kPa. These means use each of the four C rows
    per potential in Respiro_g_soilC.csv. The C and C2 rows in the companion depth
    table are both included under C in the respiration files. Figure 2B and Results
    §3.1 report no significant difference among horizons within an individual matric
    potential for respiration per gram of soil carbon. The authors reported no consistent
    response to water potential within the C horizon. Attributing the response of
    Bh soil to added nitrogen or oxygen to the deeper C material would require a separate
    experiment.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: cabeca-do-cachorro-c-horizon-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Direct C-horizon soil respiration is missing from the native graph
  description: Direct 68-day measurements quantify CO₂-C released by the sampled C
    and C2 materials across five matric potentials. The authors found no clear moisture-response
    trend. Four sample rows at each potential represent three forest profiles.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured 68-day C-horizon respiration at the five water potentials.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all previous graphs, source assertions and identity.
  - Distinguish the soil and soil-carbon denominators.
  - Preserve the field-profile count and the authors’ stated null or pooled comparison.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
limitations:
- The field locations were about 100 m apart within one Amazonian forest sampling
  area. Cultivation, community composition, taxa and landscape emissions were not
  measured.
- The archive includes two depths of o7 per potential. Four measurements represent
  three field profiles. The source gives no C-only estimate that independently assigns
  a monotonic water-potential effect.
- The quantities are cumulative CO₂-C from intact cores in the first experiment. Authors
  interpret release as organic C mineralization. The separate Bh-only mechanism and
  field extrapolation are outside the measurement.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T115318Z-san-gerardo-forest-c-horizon-pressure-and-retained-water
  relationship: follows_up
```
