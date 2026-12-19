# Carbon mineralization in water-adjusted E-horizon cores from an Amazonian forest Podzol

- Review: 20261219T035903Z-cabeca-do-cachorro-e-horizon-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:56:54.132799Z
- Finished UTC: 2026-12-19T03:59:03.727053Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cores from two eluvial profiles released measurable CO₂ during a 68-day incubation. Respiration per gram of soil showed no clear trend with imposed water potential. The high release per gram of soil carbon differed across horizons in the pooled analysis.

## Scope And Provenance

Direct respiratory carbon release in forest E-horizon soil from the first experiment.

Selection: The prior studies characterize horizon material physically or chemically. These incubations directly measured mineralization in the identified horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bc08b4cafb191b9c67445f0b8f90f7e85bb8f9ea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cd2c75c5f4 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml | generated | tropical forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon mineralization in water-adjusted E-horizon cores from an Amazonian forest Podzol

evidence: supported. Targets: habitatmech:GOLD.cd2c75c5f4.

The investigators sampled the sandy waterlogged E horizon below the surface organic horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first referee identifies the sampling expedition as taking place in the Amazon forest. The deposited E data contain cores from p7 and o7 at 35 and 40 cm, respectively. Each of the five water-potential groups contains one E observation from each of these two profiles. The paper describes a planned three-profile design across horizons. At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, the 68-day cumulative respiration means were 0.570, 0.555, 0.270, 0.435 and 0.325 mg CO₂-C per gram of E-horizon soil. These are arithmetic means recalculated from the two profile rows per potential in Respiro_g_soil.csv. The experiment used separate intact cores at each potential. Figure 2A and Results §3.1 report no clear trend with matric potential. Using each sample’s soil-carbon denominator, the corresponding 68-day means were 261.89, 388.65, 142.18, 185.74 and 358.96 mg CO₂-C per gram of E-horizon soil carbon. These are arithmetic means from p7 and o7 in Respiro_g_soilC.csv. At −1585 kPa the individual values were 7.483 and 710.434. The two entries measure different field profiles. Across all five matric potentials, Nunan and colleagues reported significantly more carbon mineralized per unit soil carbon in the E horizon than in the other horizons (Figure 2B, P &lt; 0.001). Within any one potential, the authors found no significant difference among horizons on this basis. The E horizon had low total soil carbon, reported as 2.3 mg/g. The pooled horizon test does not establish a response to drying within the E horizon.

## Findings

### F1: Direct E-horizon soil respiration is missing from the native graph

minor / open / confirmed; issue key: cabeca-do-cachorro-e-horizon-carbon-mineralization.

Cores from two eluvial profiles released measurable CO₂ during a 68-day incubation. Respiration per gram of soil showed no clear trend with imposed water potential. The high release per gram of soil carbon differed across horizons in the pooled analysis.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured 68-day E-horizon respiration at the five water potentials.

- Preserve all previous graphs, source assertions and identity.
- Distinguish the soil and soil-carbon denominators.
- Preserve the field-profile count and the authors’ stated null or pooled comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml; Native forest horizon identity and existing graphs | supports | The prior 3 graphs characterize the named horizon. |
| E2 | DOI:10.5194/bg-23-1279-2026; Methods §§2.1–2.3 and Figure 2; author response to referee 1 on sampling; Zenodo C_N_CN_incubation_pF.csv | supports | The investigators sampled the sandy waterlogged E horizon below the surface organic horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The author response to the first referee identifies the sampling expedition as taking place in the Amazon forest. The deposited E data contain cores from p7 and o7 at 35 and 40 cm, respectively. Each of the five water-potential groups contains one E observation from each of these two profiles. The paper describes a planned three-profile design across horizons. |
| E3 | DOI:10.5281/zenodo.15824641; Respiro_g_soil.csv, E rows at pF 0, 1.7, 2.5, 3.5 and 4.2; Figure 2A | supports | At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, the 68-day cumulative respiration means were 0.570, 0.555, 0.270, 0.435 and 0.325 mg CO₂-C per gram of E-horizon soil. These are arithmetic means recalculated from the two profile rows per potential in Respiro_g_soil.csv. The experiment used separate intact cores at each potential. Figure 2A and Results §3.1 report no clear trend with matric potential. |
| E4 | DOI:10.5281/zenodo.15824641; Respiro_g_soilC.csv, E rows at the same five pF values; Figure 2B | supports | Using each sample’s soil-carbon denominator, the corresponding 68-day means were 261.89, 388.65, 142.18, 185.74 and 358.96 mg CO₂-C per gram of E-horizon soil carbon. These are arithmetic means from p7 and o7 in Respiro_g_soilC.csv. At −1585 kPa the individual values were 7.483 and 710.434. The two entries measure different field profiles. |
| E5 | DOI:10.5194/bg-23-1279-2026; Figure 2B caption and Results §3.1 | supports | Across all five matric potentials, Nunan and colleagues reported significantly more carbon mineralized per unit soil carbon in the E horizon than in the other horizons (Figure 2B, P &lt; 0.001). Within any one potential, the authors found no significant difference among horizons on this basis. The E horizon had low total soil carbon, reported as 2.3 mg/g. The pooled horizon test does not establish a response to drying within the E horizon. |
| E6 | https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf; Response to referee 1, missing-treatment rationale | supports | The investigators locate this specific Podzol coring campaign in Amazon forest. |
| E7 | DOI:10.5281/zenodo.15824641; Site, Depth and Horizon columns at all matric potentials | supports | Two E-horizon cores per matric potential, one per represented profile. The archive contains no E row for p10. Comparisons pooled over water potentials have a different denominator from the within-potential contrasts. |

## Limits And Additional Notes

- The field locations were about 100 m apart within one Amazonian forest sampling area. Cultivation, community composition, taxa and landscape emissions were not measured.
- Two E-horizon cores per matric potential, one per represented profile. The archive contains no E row for p10. Comparisons pooled over water potentials have a different denominator from the within-potential contrasts.
- The quantities are cumulative CO₂-C from intact cores in the first experiment. Authors interpret release as organic C mineralization. The separate Bh-only mechanism and field extrapolation are outside the measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035903Z-cabeca-do-cachorro-e-horizon-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon mineralization in water-adjusted E-horizon cores from an Amazonian forest
  Podzol
started_at: '2026-12-19T03:56:54.132799Z'
finished_at: '2026-12-19T03:59:03.727053Z'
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
summary: Cores from two eluvial profiles released measurable CO₂ during a 68-day incubation.
  Respiration per gram of soil showed no clear trend with imposed water potential.
  The high release per gram of soil carbon differed across horizons in the pooled
  analysis.
source:
  git_revision: bc08b4cafb191b9c67445f0b8f90f7e85bb8f9ea
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
    sha256: 94d4e54571da973325e2e7b13920287922113b0ef63d14541f1b6bf1a1d21f30
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T082143Z-ilha-comprida-tropical-e-horizon-dissolved-carbon/review.yaml
    sha256: f0d37664dd36033d33d3cd6db3e32a9d2b65d718cd5cc9013b0734a6986a3c45
    role: context
targets:
- target_id: habitatmech:GOLD.cd2c75c5f4
  label: tropical forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
scope:
  description: Direct respiratory carbon release in forest E-horizon soil from the
    first experiment.
  selection: The prior studies characterize horizon material physically or chemically.
    These incubations directly measured mineralization in the identified horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cd2c75c5f4
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  locator: Native forest horizon identity and existing graphs
  summary: The prior 3 graphs characterize the named horizon.
  snapshot_sha256: 94d4e54571da973325e2e7b13920287922113b0ef63d14541f1b6bf1a1d21f30
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/bg-23-1279-2026
  locator: Methods §§2.1–2.3 and Figure 2; author response to referee 1 on sampling;
    Zenodo C_N_CN_incubation_pF.csv
  summary: The investigators sampled the sandy waterlogged E horizon below the surface
    organic horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The
    author response to the first referee identifies the sampling expedition as taking
    place in the Amazon forest. The deposited E data contain cores from p7 and o7
    at 35 and 40 cm, respectively. Each of the five water-potential groups contains
    one E observation from each of these two profiles. The paper describes a planned
    three-profile design across horizons.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Respiro_g_soil.csv, E rows at pF 0, 1.7, 2.5, 3.5 and 4.2; Figure 2A
  summary: At matric potentials of 0, −5, −31.6, −316 and −1585 kPa, the 68-day cumulative
    respiration means were 0.570, 0.555, 0.270, 0.435 and 0.325 mg CO₂-C per gram
    of E-horizon soil. These are arithmetic means recalculated from the two profile
    rows per potential in Respiro_g_soil.csv. The experiment used separate intact
    cores at each potential. Figure 2A and Results §3.1 report no clear trend with
    matric potential.
  snapshot_sha256: c3cdd227cb3c05d09d7ff96083538dd7e12e3250e33b926da53c97989956a38d
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Respiro_g_soilC.csv, E rows at the same five pF values; Figure 2B
  summary: Using each sample’s soil-carbon denominator, the corresponding 68-day means
    were 261.89, 388.65, 142.18, 185.74 and 358.96 mg CO₂-C per gram of E-horizon
    soil carbon. These are arithmetic means from p7 and o7 in Respiro_g_soilC.csv.
    At −1585 kPa the individual values were 7.483 and 710.434. The two entries measure
    different field profiles.
  snapshot_sha256: d0794749334cd28488fdff1f19c0ea197abce53421493679aed19417cbe7597f
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.5194/bg-23-1279-2026
  locator: Figure 2B caption and Results §3.1
  summary: Across all five matric potentials, Nunan and colleagues reported significantly
    more carbon mineralized per unit soil carbon in the E horizon than in the other
    horizons (Figure 2B, P < 0.001). Within any one potential, the authors found no
    significant difference among horizons on this basis. The E horizon had low total
    soil carbon, reported as 2.3 mg/g. The pooled horizon test does not establish
    a response to drying within the E horizon.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf
  locator: Response to referee 1, missing-treatment rationale
  summary: The investigators locate this specific Podzol coring campaign in Amazon
    forest.
  snapshot_sha256: be94918405bbb1f50f26b04775a49db21a0d23c369c7396a83330b701730308a
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: DOI:10.5281/zenodo.15824641
  locator: Site, Depth and Horizon columns at all matric potentials
  summary: Two E-horizon cores per matric potential, one per represented profile.
    The archive contains no E row for p10. Comparisons pooled over water potentials
    have a different denominator from the within-potential contrasts.
  snapshot_sha256: 58b1492dac56bccd52afd2e0d893f6f488e0625d350882a4812a862b74b8194d
  accessed_at: '2026-12-19T03:59:03.727053Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-amazon-e/.temp/cabeca-do-cachorro-e-horizon-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-amazon-e/.temp/cabeca-do-cachorro-e-horizon-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-amazon-e/.temp/cabeca-do-cachorro-e-horizon-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon mineralization in water-adjusted E-horizon cores from an Amazonian
    forest Podzol
  outcome: supported
  summary: The investigators sampled the sandy waterlogged E horizon below the surface
    organic horizon in forest Podzols near São Gabriel da Cachoeira, Amazonas. The
    author response to the first referee identifies the sampling expedition as taking
    place in the Amazon forest. The deposited E data contain cores from p7 and o7
    at 35 and 40 cm, respectively. Each of the five water-potential groups contains
    one E observation from each of these two profiles. The paper describes a planned
    three-profile design across horizons. At matric potentials of 0, −5, −31.6, −316
    and −1585 kPa, the 68-day cumulative respiration means were 0.570, 0.555, 0.270,
    0.435 and 0.325 mg CO₂-C per gram of E-horizon soil. These are arithmetic means
    recalculated from the two profile rows per potential in Respiro_g_soil.csv. The
    experiment used separate intact cores at each potential. Figure 2A and Results
    §3.1 report no clear trend with matric potential. Using each sample’s soil-carbon
    denominator, the corresponding 68-day means were 261.89, 388.65, 142.18, 185.74
    and 358.96 mg CO₂-C per gram of E-horizon soil carbon. These are arithmetic means
    from p7 and o7 in Respiro_g_soilC.csv. At −1585 kPa the individual values were
    7.483 and 710.434. The two entries measure different field profiles. Across all
    five matric potentials, Nunan and colleagues reported significantly more carbon
    mineralized per unit soil carbon in the E horizon than in the other horizons (Figure
    2B, P < 0.001). Within any one potential, the authors found no significant difference
    among horizons on this basis. The E horizon had low total soil carbon, reported
    as 2.3 mg/g. The pooled horizon test does not establish a response to drying within
    the E horizon.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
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
  issue_key: cabeca-do-cachorro-e-horizon-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Direct E-horizon soil respiration is missing from the native graph
  description: Cores from two eluvial profiles released measurable CO₂ during a 68-day
    incubation. Respiration per gram of soil showed no clear trend with imposed water
    potential. The high release per gram of soil carbon differed across horizons in
    the pooled analysis.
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
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured 68-day E-horizon respiration at the five water potentials.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all previous graphs, source assertions and identity.
  - Distinguish the soil and soil-carbon denominators.
  - Preserve the field-profile count and the authors’ stated null or pooled comparison.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
limitations:
- The field locations were about 100 m apart within one Amazonian forest sampling
  area. Cultivation, community composition, taxa and landscape emissions were not
  measured.
- Two E-horizon cores per matric potential, one per represented profile. The archive
  contains no E row for p10. Comparisons pooled over water potentials have a different
  denominator from the within-potential contrasts.
- The quantities are cumulative CO₂-C from intact cores in the first experiment. Authors
  interpret release as organic C mineralization. The separate Bh-only mechanism and
  field extrapolation are outside the measurement.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T082143Z-ilha-comprida-tropical-e-horizon-dissolved-carbon
  relationship: follows_up
```
