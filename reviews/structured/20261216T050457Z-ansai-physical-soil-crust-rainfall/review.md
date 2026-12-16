# Infiltration and sheet erosion after physical crust formation on Ansai silt loam

- Review: 20261216T050457Z-ansai-physical-soil-crust-rainfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T04:56:45.837784Z
- Finished UTC: 2026-12-16T05:04:57.175857Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 2, left panel, final observations. Infiltration was approximately 0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors calculated infiltration as applied rainfall minus the rate of collected runoff. Figure 2, right panel, final observations. Dry sediment carried in plot runoff gave an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent crust and 0.12 kg m⁻² min⁻¹ for the reference.

## Scope And Provenance

Silt loam from the cultivated 0–25 cm layer in Ansai County on the Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min struck one surface directly and reached the reference through a 3-mm mesh. Both antecedent runs stopped at runoff onset. About 20 h later the authors applied a common 45-minute, 1.5 mm/min storm at 15°.

Selection: Physical surface crusts induced by simulated rainfall on Ansai silt loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.e7812ea290 | The record passed closed validation. |
| Strict baseline | passed | True | habitatmech:GOLD.e7812ea290 | The existing record passed strict validation. |
| Causal overlay | passed | True | habitatmech:GOLD.e7812ea290 | The combined two-graph overlay passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.e7812ea290 | The full native projection changed one owner and passed strict validation. |

## Scientific And Domain Assessments

### Rain-induced physical surface seal

identity: supported. Targets: habitatmech:GOLD.e7812ea290.

Liu et al. produced physical surface crusts by rainfall on repacked cropland soil. Table 1 reports 2.640 mm crust thickness and 1.522 g/cm³ bulk density after direct antecedent rain at 0.5 mm/min. The screen-protected reference was tabulated at 0.000 mm and 1.200 g/cm³. Crust properties were sampled on separate plots from the erosion measurements.

### Matched soil and common final rainfall

graph: supported. Targets: habitatmech:GOLD.e7812ea290.

Silt loam from the cultivated 0–25 cm layer in Ansai County on the Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min struck one surface directly and reached the reference through a 3-mm mesh. Both antecedent runs stopped at runoff onset. About 20 h later the authors applied a common 45-minute, 1.5 mm/min storm at 15°.

### Infiltration estimate and dry sediment flux

quantity: supported. Targets: habitatmech:GOLD.e7812ea290.

Figure 2, left panel, final observations. Infiltration was approximately 0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors calculated infiltration as applied rainfall minus the rate of collected runoff. Figure 2, right panel, final observations. Dry sediment carried in plot runoff gave an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent crust and 0.12 kg m⁻² min⁻¹ for the reference.

### Laboratory and prior field evidence

scope: supported. Targets: habitatmech:GOLD.e7812ea290.

The original field carbon-export results and historic finding are retained. The new graph describes reported rain-simulation contrasts on repacked field soil.

## Findings

### F1: Infiltration and sheet erosion after physical crust formation on Ansai silt loam

minor / open / confirmed; issue key: physical-soil-crust-ansai-rainfall-comparison.

Silt loam from the cultivated 0–25 cm layer in Ansai County on the Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min struck one surface directly and reached the reference through a 3-mm mesh. Both antecedent runs stopped at runoff onset. About 20 h later the authors applied a common 45-minute, 1.5 mm/min storm at 15°.

## Recommended Actions And Acceptance Checks

### A1

Add an independent laboratory graph preserving the existing Cantón study, its identifiers and full history.

- Check the plot materials and final figure estimates against the primary Methods, Table 1 and Figure 2.
- Run the native forced canary, closed/strict checks, history and pinned evidence audit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/physical.yaml; Definition, attestation, graph and history | supports | GOLD physical soil crust has a rain-impact surface-seal definition and the existing Cantón field removal experiment. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Physical beneath Soil crust, frozen GOLD 7687 | supports | A single hierarchy node contributes zero counted occurrences. No Ansai material is identified as a GOLD member. |
| E3 | https://doi.org/10.3389/fenvs.2022.905045; Methods pp. 3–4, Fig. 1 and Table 1 | supports | Liu et al. produced physical surface crusts by rainfall on repacked cropland soil. Table 1 reports 2.640 mm crust thickness and 1.522 g/cm³ bulk density after direct antecedent rain at 0.5 mm/min. The screen-protected reference was tabulated at 0.000 mm and 1.200 g/cm³. Crust properties were sampled on separate plots from the erosion measurements. Silt loam from the cultivated 0–25 cm layer in Ansai County on the Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min struck one surface directly and reached the reference through a 3-mm mesh. Both antecedent runs stopped at runoff onset. About 20 h later the authors applied a common 45-minute, 1.5 mm/min storm at 15°. |
| E4 | https://doi.org/10.3389/fenvs.2022.905045; Figure 2 left, Measurements p. 4 and Results p. 5 | supports | Figure 2, left panel, final observations. Infiltration was approximately 0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors calculated infiltration as applied rainfall minus the rate of collected runoff. |
| E5 | https://doi.org/10.3389/fenvs.2022.905045; Figure 2 right, Measurements p. 4 and Results p. 5 | supports | Figure 2, right panel, final observations. Dry sediment carried in plot runoff gave an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent crust and 0.12 kg m⁻² min⁻¹ for the reference. |
| E6 | reviews/structured/20261211T022405Z-physical-soil-crust-applied-removal/review.yaml; Applied El Cautivo removal finding F1 | supports | The Cantón evidence corrected the former unrelated citations. Its measured carbon outcomes and resolved scientific finding remain independent of the Ansai analysis. |

## Limits And Additional Notes

- The values refer to one rainfall simulation design using soil collected from a tilled horizon. They represent final plotted rates, rather than storm totals or field export.
- The screen changed the antecedent raindrop impact. Treatments ended at runoff onset. The authors give no common antecedent rain duration for the two surfaces.
- Crust characterization and the later storm observations used separate plots. The three slope positions sampled for crust properties and the runoff time series do not establish the number of independent flumes. Figure 2 gives no treatment replication, pointwise uncertainty or pointwise significance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T050457Z-ansai-physical-soil-crust-rainfall
kind: record
repository: CultureBotAI/HabitatMech
title: Infiltration and sheet erosion after physical crust formation on Ansai silt
  loam
started_at: '2026-12-16T04:56:45.837784Z'
finished_at: '2026-12-16T05:04:57.175857Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/physical.yaml
    sha256: cfa3ed915108d93f47b115828a78e49f0eddc52c02d8936bc925a5b460fe84b9
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 3e06c4bde69e3578e5e139680dbaaa9c9235c4506a1f148d0fb8a0b295ea8607
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T015637Z-physical-soil-crust-removal-audit/review.yaml
    sha256: 589d89edbed4b96ca7f70f105088f23144e6705c90906d5904058072d5421dab
    role: context
  - path: reviews/structured/20261211T022405Z-physical-soil-crust-applied-removal/review.yaml
    sha256: 60edeca3576e794c7cfb872b8b88a5d013539f55ccc5af7687ae9a05298007a9
    role: context
targets:
- target_id: habitatmech:GOLD.e7812ea290
  path: data/habitats/terrestrial/physical.yaml
  kind: generated
  label: physical soil crust
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative physical soil crust graph overlay
scope:
  description: Silt loam from the cultivated 0–25 cm layer in Ansai County on the
    Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min
    struck one surface directly and reached the reference through a 3-mm mesh. Both
    antecedent runs stopped at runoff onset. About 20 h later the authors applied
    a common 45-minute, 1.5 mm/min storm at 15°.
  selection: Physical surface crusts induced by simulated rainfall on Ansai silt loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
summary: Figure 2, left panel, final observations. Infiltration was approximately
  0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors
  calculated infiltration as applied rainfall minus the rate of collected runoff.
  Figure 2, right panel, final observations. Dry sediment carried in plot runoff gave
  an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent crust and
  0.12 kg m⁻² min⁻¹ for the reference.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The record passed closed validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The existing record passed strict validation.
- check_id: C3
  name: Causal overlay
  command: just validate-causal .temp/loess-physical-soil-crust/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The combined two-graph overlay passed native validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/loess-physical-soil-crust/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The full native projection changed one owner and passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/physical.yaml
  locator: Definition, attestation, graph and history
  summary: GOLD physical soil crust has a rain-impact surface-seal definition and
    the existing Cantón field removal experiment.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
  snapshot_sha256: 3e06c4bde69e3578e5e139680dbaaa9c9235c4506a1f148d0fb8a0b295ea8607
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Physical beneath Soil crust, frozen GOLD 7687
  summary: A single hierarchy node contributes zero counted occurrences. No Ansai
    material is identified as a GOLD member.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.905045
  locator: Methods pp. 3–4, Fig. 1 and Table 1
  summary: Liu et al. produced physical surface crusts by rainfall on repacked cropland
    soil. Table 1 reports 2.640 mm crust thickness and 1.522 g/cm³ bulk density after
    direct antecedent rain at 0.5 mm/min. The screen-protected reference was tabulated
    at 0.000 mm and 1.200 g/cm³. Crust properties were sampled on separate plots from
    the erosion measurements. Silt loam from the cultivated 0–25 cm layer in Ansai
    County on the Loess Plateau was repacked in laboratory plots. Antecedent rain
    at 0.5 mm/min struck one surface directly and reached the reference through a
    3-mm mesh. Both antecedent runs stopped at runoff onset. About 20 h later the
    authors applied a common 45-minute, 1.5 mm/min storm at 15°.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.905045
  locator: Figure 2 left, Measurements p. 4 and Results p. 5
  summary: Figure 2, left panel, final observations. Infiltration was approximately
    0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors
    calculated infiltration as applied rainfall minus the rate of collected runoff.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.905045
  locator: Figure 2 right, Measurements p. 4 and Results p. 5
  summary: Figure 2, right panel, final observations. Dry sediment carried in plot
    runoff gave an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent
    crust and 0.12 kg m⁻² min⁻¹ for the reference.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261211T022405Z-physical-soil-crust-applied-removal/review.yaml
  locator: Applied El Cautivo removal finding F1
  summary: The Cantón evidence corrected the former unrelated citations. Its measured
    carbon outcomes and resolved scientific finding remain independent of the Ansai
    analysis.
  support: supports
  accessed_at: '2026-12-16T05:04:57.151778Z'
  snapshot_sha256: 60edeca3576e794c7cfb872b8b88a5d013539f55ccc5af7687ae9a05298007a9
assessments:
- assessment_id: A1
  area: identity
  topic: Rain-induced physical surface seal
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Liu et al. produced physical surface crusts by rainfall on repacked cropland
    soil. Table 1 reports 2.640 mm crust thickness and 1.522 g/cm³ bulk density after
    direct antecedent rain at 0.5 mm/min. The screen-protected reference was tabulated
    at 0.000 mm and 1.200 g/cm³. Crust properties were sampled on separate plots from
    the erosion measurements.
- assessment_id: A2
  area: graph
  topic: Matched soil and common final rainfall
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Silt loam from the cultivated 0–25 cm layer in Ansai County on the Loess
    Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min struck
    one surface directly and reached the reference through a 3-mm mesh. Both antecedent
    runs stopped at runoff onset. About 20 h later the authors applied a common 45-minute,
    1.5 mm/min storm at 15°.
- assessment_id: A3
  area: quantity
  topic: Infiltration estimate and dry sediment flux
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E4
  - E5
  summary: Figure 2, left panel, final observations. Infiltration was approximately
    0.81 mm/min with the antecedent crust and 0.97 mm/min for the reference. The authors
    calculated infiltration as applied rainfall minus the rate of collected runoff.
    Figure 2, right panel, final observations. Dry sediment carried in plot runoff
    gave an erosion rate of approximately 0.04 kg m⁻² min⁻¹ with the antecedent crust
    and 0.12 kg m⁻² min⁻¹ for the reference.
- assessment_id: A4
  area: scope
  topic: Laboratory and prior field evidence
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The original field carbon-export results and historic finding are retained.
    The new graph describes reported rain-simulation contrasts on repacked field soil.
findings:
- finding_id: F1
  issue_key: physical-soil-crust-ansai-rainfall-comparison
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Infiltration and sheet erosion after physical crust formation on Ansai silt
    loam
  description: Silt loam from the cultivated 0–25 cm layer in Ansai County on the
    Loess Plateau was repacked in laboratory plots. Antecedent rain at 0.5 mm/min
    struck one surface directly and reached the reference through a 3-mm mesh. Both
    antecedent runs stopped at runoff onset. About 20 h later the authors applied
    a common 45-minute, 1.5 mm/min storm at 15°.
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
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative physical soil crust graph overlay
actions:
- action_id: A1
  description: Add an independent laboratory graph preserving the existing Cantón
    study, its identifiers and full history.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative physical soil crust graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the plot materials and final figure estimates against the primary Methods,
    Table 1 and Figure 2.
  - Run the native forced canary, closed/strict checks, history and pinned evidence
    audit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T015637Z-physical-soil-crust-removal-audit
  relationship: Initial Cantón physical-crust review, F1.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T022405Z-physical-soil-crust-applied-removal
  relationship: Applied Cantón follow-up, resolved finding F1.
limitations:
- The values refer to one rainfall simulation design using soil collected from a tilled
  horizon. They represent final plotted rates, rather than storm totals or field export.
- The screen changed the antecedent raindrop impact. Treatments ended at runoff onset.
  The authors give no common antecedent rain duration for the two surfaces.
- Crust characterization and the later storm observations used separate plots. The
  three slope positions sampled for crust properties and the runoff time series do
  not establish the number of independent flumes. Figure 2 gives no treatment replication,
  pointwise uncertainty or pointwise significance.
```
