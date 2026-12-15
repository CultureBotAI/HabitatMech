# Wind shear and particle saltation on gibber plain soil near Pernatty

- Review: 20261215T224414Z-arcoona-gibber-soil-field-saltation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:43:03.494988Z
- Finished UTC: 2026-12-15T22:44:14.049811Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a field wind-erosion chamber near Pernatty, optical sensors detected particle saltation on gibber plain soil. Table 3 reports mean threshold wind equivalents of 16.3 m/s for sandy background surfaces and 12.7 m/s for rocky background surfaces.

## Scope And Provenance

The imposed wind shear and optical saltation thresholds in the background gibber soil groups near Pernatty.

Selection: The Methods explicitly locate the measured surfaces in natural gibber plain bushland on the eastern Arcoona Plateau, outside the tailings footprint.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1ae8ae7f23 | data/habitats/terrestrial/gibber_plain.yaml | generated | gibber plain desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.1ae8ae7f23 | The existing record passed native validation. |
| Candidate overlay | passed | True | habitatmech:GOLD.1ae8ae7f23 | Both graphs passed overlay validation. |
| Projected record | passed | True | habitatmech:GOLD.1ae8ae7f23 | Strict validation passed for the projected record. |
| Full native projection | passed | True | habitatmech:GOLD.1ae8ae7f23 | Only this owner changed among 3,218 records. All assigned paths, the prior graph and events were preserved. |

## Scientific And Domain Assessments

### Field material on the Arcoona Plateau

identity: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

The field team explicitly identified the four sampled background locations as local gibber plain bushland. GOLD identifies a habitat class and gives no specimen tie to those locations.

### Direct field response to chamber shear

graph: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

The optical gates recorded particle movement under applied wind shear. The two Table 3 rows provide local threshold wind equivalents. Their difference has no reported uncertainty or statistical test.

### Independent field measurement alongside the existing hydration assay

completeness: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

The new measurement directly concerns the physical surface soil. It is independent of the original laboratory hydrogen study. F13 from the prior application review remains resolved.

## Findings

### F1: In-situ particle saltation is missing from the gibber plain soil evidence

minor / open / confirmed; issue key: gold-1ae8ae7f23-arcoona-field-saltation.

The present record covers lab hydration of a soil composite. The Arcoona Plateau study separately measured a physical response to increasing wind shear applied directly to natural gibber plain soil surfaces.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field study, a native graph event and a session history.

- Verify the natural background location, optical endpoint, wind-equivalent units and the separate sandy and rocky rows against the original.
- Require the forced owner canary to reproduce the projected graph plus its event while preserving the entire earlier graph and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/gibber_plain.yaml; GOLD ecosystem 8082 and the existing Jordaan hydration study | supports | GOLD places this soil in a desert gibber plain. The existing experiment monitored hydrogen depletion after wetting a pooled soil sample from near Roxby Downs. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F13, gibber-soil-definition-reference-mismatch | supports | The earlier review resolved the mismatched definition references after checking the corrected notes and the habitat definition. The present addition has no bearing on that finding. |
| E3 | https://doi.org/10.36487/ACG_repo/2415_11; McNaughton et al. 2024, pp. 165–166, 170–172, §§2.1, 2.3.1 and Figure 3 | supports | In August 2023 four natural bushland locations on the local gibber plain near Pernatty provided background soil measurements outside the mine tailings footprint. The ground had no previous mining disturbance. Researchers applied progressively increasing wind shear in a portable chamber directly on the field surface. |
| E4 | https://doi.org/10.36487/ACG_repo/2415_11; Methods §2.3.2, pp. 172–173, and Results §3.5, p. 176 | supports | The response was the onset of saltation, with each of two optical gate sensors registering more than ten particles per second. Rotor speed was converted to friction speed assuming dry silt-clay lakebed roughness, then to a wind equivalent at 10 m. Each test lasted 10–12 minutes. |
| E5 | https://doi.org/10.36487/ACG_repo/2415_11; Original Table 3 on p. 176, Background rows BK1 and BK2, last two columns | supports | Table 3 marks saltation as observed in both groups. The reported mean onset velocities were 16.3 m/s for BK1 sandy and 12.7 m/s for BK2 rocky, with N=2 in each group. The separate column for fine dust reports 8.9 m/s in each group. |

## Limits And Additional Notes

- Both groups are local to one field study. The reported numbers describe chamber threshold speeds converted to 10-m wind equivalents. The study gives no ambient storm thresholds or test of a rock-cover effect.
- The authors document cobble removal for a separate particle-size sample. The field experiment supplies no paired comparison after cobble removal.
- Methods §2.3.2 and Discussion §4.1 give different mass units for the separate fine-dust threshold. This review uses the optical saltation endpoint only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T224414Z-arcoona-gibber-soil-field-saltation
kind: record
repository: CultureBotAI/HabitatMech
title: Wind shear and particle saltation on gibber plain soil near Pernatty
started_at: '2026-12-15T22:43:03.494988Z'
finished_at: '2026-12-15T22:44:14.049811Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the publisher original and visually checked
    the background rows and saltation column in Table 3. A second reader independently
    checked the field locations, endpoint, wind-speed conversion and separate fine-dust
    criteria.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a field wind-erosion chamber near Pernatty, optical sensors detected particle
  saltation on gibber plain soil. Table 3 reports mean threshold wind equivalents
  of 16.3 m/s for sandy background surfaces and 12.7 m/s for rocky background surfaces.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/gibber_plain.yaml
    sha256: b51973e498c231c444839cc3bc196d90472cf7087fa70d9421170d483ae2756c
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/gibber_plain.yaml
    sha256: a9634f6c27b470322b3e81a9426a431224f92d73b3f3e3b0162765e7aab3ede4
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T184403Z-gibber-soil-citation-hydration-repair/review.yaml
    sha256: fefb45c48c2f0cf948fc472a626d8b15d4c433bf84f78afe8e63a1ef1af58a82
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1ae8ae7f23
  label: gibber plain desert soil
  path: data/habitats/terrestrial/gibber_plain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Gibber plain desert soil causal graph overlay
scope:
  description: The imposed wind shear and optical saltation thresholds in the background
    gibber soil groups near Pernatty.
  selection: The Methods explicitly locate the measured surfaces in natural gibber
    plain bushland on the eastern Arcoona Plateau, outside the tailings footprint.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1ae8ae7f23
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/gibber_plain.yaml
  locator: GOLD ecosystem 8082 and the existing Jordaan hydration study
  accessed_at: '2026-12-15T22:44:14.049811Z'
  support: supports
  summary: GOLD places this soil in a desert gibber plain. The existing experiment
    monitored hydrogen depletion after wetting a pooled soil sample from near Roxby
    Downs.
  snapshot_sha256: a9634f6c27b470322b3e81a9426a431224f92d73b3f3e3b0162765e7aab3ede4
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F13, gibber-soil-definition-reference-mismatch
  accessed_at: '2026-12-15T22:44:14.049811Z'
  support: supports
  summary: The earlier review resolved the mismatched definition references after
    checking the corrected notes and the habitat definition. The present addition
    has no bearing on that finding.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.36487/ACG_repo/2415_11
  locator: McNaughton et al. 2024, pp. 165–166, 170–172, §§2.1, 2.3.1 and Figure 3
  accessed_at: '2026-12-15T22:44:14.049811Z'
  support: supports
  summary: In August 2023 four natural bushland locations on the local gibber plain
    near Pernatty provided background soil measurements outside the mine tailings
    footprint. The ground had no previous mining disturbance. Researchers applied
    progressively increasing wind shear in a portable chamber directly on the field
    surface.
  snapshot_sha256: 0620db2d3611a8368cbc88b29718d7a59b54163970d3806df6df64f936fb5f2a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.36487/ACG_repo/2415_11
  locator: Methods §2.3.2, pp. 172–173, and Results §3.5, p. 176
  accessed_at: '2026-12-15T22:44:14.049811Z'
  support: supports
  summary: The response was the onset of saltation, with each of two optical gate
    sensors registering more than ten particles per second. Rotor speed was converted
    to friction speed assuming dry silt-clay lakebed roughness, then to a wind equivalent
    at 10 m. Each test lasted 10–12 minutes.
  snapshot_sha256: 0620db2d3611a8368cbc88b29718d7a59b54163970d3806df6df64f936fb5f2a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.36487/ACG_repo/2415_11
  locator: Original Table 3 on p. 176, Background rows BK1 and BK2, last two columns
  accessed_at: '2026-12-15T22:44:14.049811Z'
  support: supports
  summary: Table 3 marks saltation as observed in both groups. The reported mean onset
    velocities were 16.3 m/s for BK1 sandy and 12.7 m/s for BK2 rocky, with N=2 in
    each group. The separate column for fine dust reports 8.9 m/s in each group.
  snapshot_sha256: 0620db2d3611a8368cbc88b29718d7a59b54163970d3806df6df64f936fb5f2a
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/gibber_plain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: The existing record passed native validation.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/gibberfield/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Both graphs passed overlay validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/gibberfield/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Strict validation passed for the projected record.
- check_id: C4
  name: Full native projection
  command: python .temp/gibberfield/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Only this owner changed among 3,218 records. All assigned paths, the prior
    graph and events were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Field material on the Arcoona Plateau
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E1
  - E3
  summary: The field team explicitly identified the four sampled background locations
    as local gibber plain bushland. GOLD identifies a habitat class and gives no specimen
    tie to those locations.
- assessment_id: A2
  area: graph
  topic: Direct field response to chamber shear
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The optical gates recorded particle movement under applied wind shear.
    The two Table 3 rows provide local threshold wind equivalents. Their difference
    has no reported uncertainty or statistical test.
- assessment_id: A3
  area: completeness
  topic: Independent field measurement alongside the existing hydration assay
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The new measurement directly concerns the physical surface soil. It is
    independent of the original laboratory hydrogen study. F13 from the prior application
    review remains resolved.
findings:
- finding_id: F1
  issue_key: gold-1ae8ae7f23-arcoona-field-saltation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: In-situ particle saltation is missing from the gibber plain soil evidence
  description: The present record covers lab hydration of a soil composite. The Arcoona
    Plateau study separately measured a physical response to increasing wind shear
    applied directly to natural gibber plain soil surfaces.
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Gibber plain desert soil causal graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the field study, a native graph event and a session history.
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Gibber plain desert soil causal graph overlay
  acceptance_checks:
  - Verify the natural background location, optical endpoint, wind-equivalent units
    and the separate sandy and rocky rows against the original.
  - Require the forced owner canary to reproduce the projected graph plus its event
    while preserving the entire earlier graph and history.
limitations:
- Both groups are local to one field study. The reported numbers describe chamber
  threshold speeds converted to 10-m wind equivalents. The study gives no ambient
  storm thresholds or test of a rock-cover effect.
- The authors document cobble removal for a separate particle-size sample. The field
  experiment supplies no paired comparison after cobble removal.
- Methods §2.3.2 and Discussion §4.1 give different mass units for the separate fine-dust
  threshold. This review uses the optical saltation endpoint only.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T184403Z-gibber-soil-citation-hydration-repair
  relationship: Prior review of the definition references and laboratory hydration
    evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Applied review with the resolved gibber soil citation finding F13.
```
