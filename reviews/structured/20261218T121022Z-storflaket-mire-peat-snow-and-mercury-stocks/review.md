# Peat mercury concentrations and stocks after 17 years of experimental snow accumulation at Storflaket

- Review: 20261218T121022Z-storflaket-mire-peat-snow-and-mercury-stocks
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:08:36.437978Z
- Finished UTC: 2026-12-18T12:10:22.704287Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2022, soil beneath all six snow-fenced plots at Storflaket had thawed beyond a metre by September. Across the two sampling visits, neither the total mercury stock nor the methylmercury stock in the overlying peat showed a statistically resolved treatment difference. The study reports separate seasonal contrasts.

## Scope And Provenance

Haugk et al. sampled peat at the Storflaket mire in northern Sweden. In June and September 2022, they took one core per plot in each of the same 12 plots. Peat samples were collected at 5 cm intervals and analyzed by dry mass. The underlying mineral soil and the water of local ponds were separate materials.

Selection: The native record represents peat in a mire. The authors sampled peat directly on the western Storflaket plateau. The early snow study on this owner covered peat temperature, active-layer depth, surface relief and moisture through 2012. The 2022 chemistry used new cores in those original plots. The two publications describe one continuing field experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a4397193f6f3dcda3b5f3530d3b9371eede42533.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3839b46c20 | data/habitats/terrestrial/mire_peat_soil.yaml | generated | mire peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |

## Scientific And Domain Assessments

### Field snow accumulation, peat trace-element concentrations and depth-integrated stocks

evidence: supported. Targets: habitatmech:GOLD.3839b46c20.

Starting in 2005, six of twelve field plots received seasonal snow fences to accumulate additional winter snow. The other six had ambient snow. Each of the 12 plots supplied one core on June 11–12 and another on September 3, 2022. These 24 profiles represent two visits to the same plots. Peat metal stocks were estimated from depth-specific concentrations, dry bulk density and depth to mineral material. Where that interface was unreached, the calculation assumed a 0.90 m peat layer. Table 1 and Figure 2. The spring depth to frozen ground ranged from 0.22 to 0.36 m in controls and from 0.28 to 0.72 m in snow-fenced plots. In September all six fenced plots had thawed beyond the 1 m probe. Five controls reached frozen ground at 0.59–0.63 m. Additional probing in the pit gave 1.05 m in the sixth control. Thaw could extend below the peat into the underlying mineral material. Supplementary Tables S4 and S5. For the top 0–30 cm of dry peat, total mercury averaged 66 ± 17 ng/g in controls and 71 ± 33 ng/g in snow-fenced plots (mean ± SD, P = 0.67). Methylmercury averaged 0.24 ± 0.067 and 0.35 ± 0.19 ng/g, respectively (P = 0.051). These comparisons group the two 2022 sampling visits. They found no statistically resolved treatment difference at the stated 0.05 level. Table 1 and Supplementary Table S5. The mean estimated total mercury stock in peat was 7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow fencing (mean ± SD, both visits, P = 0.74). In September alone the groups differed (P = 0.037). The six rounded Table 1 entries per arm average approximately 10.1 and 7.2 mg/m², respectively. The Discussion describes the reverse direction for this seasonal contrast. The combined result does not distinguish treatment means. Table 1 and Supplementary Table S5. Mean estimated methylmercury stocks were 0.029 ± 0.012 mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD, both visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded stock values per group average approximately 0.023 and 0.053 mg/m², respectively. The September-only comparison yielded P = 0.32. The chemical measurements establish concentrations and derived stocks, without measuring a methylation rate.

## Findings

### F1: The existing snow experiment reports early physical responses but lacks the year-17 peat chemistry

minor / open / confirmed; issue key: storflaket-mire-peat-snow-and-mercury-stocks.

The native record represents peat in a mire. The authors sampled peat directly on the western Storflaket plateau. The early snow study on this owner covered peat temperature, active-layer depth, surface relief and moisture through 2012. The 2022 chemistry used new cores in those original plots. The two publications describe one continuing field experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the year-17 field chemistry and its seasonal comparisons, with the probe limit and stock assumptions.

- Check repeated plots, censoring and the assumed depth of profiles.
- Confirm dry-mass concentrations against the concentration table and areal stocks against Table 1 and Supplementary Table S5.
- Preserve the early field study and prior graphs and disclose the two seasonal findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mire_peat_soil.yaml; Native mire-peat record and three prior graphs | supports | The native record represents peat in a mire. The authors sampled peat directly on the western Storflaket plateau. The early snow study on this owner covered peat temperature, active-layer depth, surface relief and moisture through 2012. The 2022 chemistry used new cores in those original plots. The two publications describe one continuing field experiment. |
| E2 | DOI:10.3389/fenvc.2025.1715512; Methods §§2.1, 2.4.1; Table 1; Figure 2 | supports | Haugk et al. sampled peat at the Storflaket mire in northern Sweden. In June and September 2022, they took one core per plot in each of the same 12 plots. Peat samples were collected at 5 cm intervals and analyzed by dry mass. The underlying mineral soil and the water of local ponds were separate materials. Starting in 2005, six of twelve field plots received seasonal snow fences to accumulate additional winter snow. The other six had ambient snow. Each of the 12 plots supplied one core on June 11–12 and another on September 3, 2022. These 24 profiles represent two visits to the same plots. Peat metal stocks were estimated from depth-specific concentrations, dry bulk density and depth to mineral material. Where that interface was unreached, the calculation assumed a 0.90 m peat layer. Table 1 and Figure 2. The spring depth to frozen ground ranged from 0.22 to 0.36 m in controls and from 0.28 to 0.72 m in snow-fenced plots. In September all six fenced plots had thawed beyond the 1 m probe. Five controls reached frozen ground at 0.59–0.63 m. Additional probing in the pit gave 1.05 m in the sixth control. Thaw could extend below the peat into the underlying mineral material. |
| E3 | DOI:10.3389/fenvc.2025.1715512.s006; Supplementary Tables S4 and S5 | supports | Supplementary Tables S4 and S5. For the top 0–30 cm of dry peat, total mercury averaged 66 ± 17 ng/g in controls and 71 ± 33 ng/g in snow-fenced plots (mean ± SD, P = 0.67). Methylmercury averaged 0.24 ± 0.067 and 0.35 ± 0.19 ng/g, respectively (P = 0.051). These comparisons group the two 2022 sampling visits. They found no statistically resolved treatment difference at the stated 0.05 level. Table 1 and Supplementary Table S5. The mean estimated total mercury stock in peat was 7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow fencing (mean ± SD, both visits, P = 0.74). In September alone the groups differed (P = 0.037). The six rounded Table 1 entries per arm average approximately 10.1 and 7.2 mg/m², respectively. The Discussion describes the reverse direction for this seasonal contrast. The combined result does not distinguish treatment means. Table 1 and Supplementary Table S5. Mean estimated methylmercury stocks were 0.029 ± 0.012 mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD, both visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded stock values per group average approximately 0.023 and 0.053 mg/m², respectively. The September-only comparison yielded P = 0.32. The chemical measurements establish concentrations and derived stocks, without measuring a methylation rate. |
| E4 | DOI:10.3389/fenvc.2025.1715512; Table 1, Results §3.2.1, Discussion §4.2 | supports | Table 1 and Supplementary Table S5. The mean estimated total mercury stock in peat was 7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow fencing (mean ± SD, both visits, P = 0.74). In September alone the groups differed (P = 0.037). The six rounded Table 1 entries per arm average approximately 10.1 and 7.2 mg/m², respectively. The Discussion describes the reverse direction for this seasonal contrast. The combined result does not distinguish treatment means. Table 1 and Supplementary Table S5. Mean estimated methylmercury stocks were 0.029 ± 0.012 mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD, both visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded stock values per group average approximately 0.023 and 0.053 mg/m², respectively. The September-only comparison yielded P = 0.32. The chemical measurements establish concentrations and derived stocks, without measuring a methylation rate. |
| E5 | reviews/structured/20261218T033604Z-victor-mire-peat-surface-headspace-carbon-dioxide/review.yaml; Victor native precursor and three maintained graphs | supports | The native record represents peat in a mire. The authors sampled peat directly on the western Storflaket plateau. The early snow study on this owner covered peat temperature, active-layer depth, surface relief and moisture through 2012. The 2022 chemistry used new cores in those original plots. The two publications describe one continuing field experiment. |

## Limits And Additional Notes

- The spring and fall cores came from the same 12 experimental plots. A probe limit censored the six September fenced thaw depths. The peat–mineral boundary was estimated in some stock calculations. The article’s fall total-mercury direction, control pond counts, and narrative on seasonal significance conflict with its tables. The graph uses the numerical stock and concentration tables and omits exact control pond incidences.
- These chemical assays do not establish a methylmercury production rate or a receiving-water flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T121022Z-storflaket-mire-peat-snow-and-mercury-stocks
kind: record
repository: CultureBotAI/HabitatMech
title: Peat mercury concentrations and stocks after 17 years of experimental snow
  accumulation at Storflaket
started_at: '2026-12-18T12:08:36.437978Z'
finished_at: '2026-12-18T12:10:22.704287Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the published original separately. The supplemental
    stock tests were compared with the stated significance threshold and the treatment
    directions independently calculated from the six printed values per arm.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2022, soil beneath all six snow-fenced plots at Storflaket had thawed
  beyond a metre by September. Across the two sampling visits, neither the total mercury
  stock nor the methylmercury stock in the overlying peat showed a statistically resolved
  treatment difference. The study reports separate seasonal contrasts.
source:
  git_revision: a4397193f6f3dcda3b5f3530d3b9371eede42533
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mire_peat_soil.yaml
    sha256: 5801c2b0e7ff6278bc281c869e47d173aa7718f2983565483a7d5ffd268cfdbc
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T033604Z-victor-mire-peat-surface-headspace-carbon-dioxide/review.yaml
    sha256: 5a7961103c5012f86a65b4fed9e943cb9d95df3cc31be49b80ee1c9d918dd792
    role: context
targets:
- target_id: habitatmech:GOLD.3839b46c20
  label: mire peat soil
  path: data/habitats/terrestrial/mire_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: Haugk et al. sampled peat at the Storflaket mire in northern Sweden.
    In June and September 2022, they took one core per plot in each of the same 12
    plots. Peat samples were collected at 5 cm intervals and analyzed by dry mass.
    The underlying mineral soil and the water of local ponds were separate materials.
  selection: The native record represents peat in a mire. The authors sampled peat
    directly on the western Storflaket plateau. The early snow study on this owner
    covered peat temperature, active-layer depth, surface relief and moisture through
    2012. The 2022 chemistry used new cores in those original plots. The two publications
    describe one continuing field experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3839b46c20
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mire_peat_soil.yaml
  locator: Native mire-peat record and three prior graphs
  summary: The native record represents peat in a mire. The authors sampled peat directly
    on the western Storflaket plateau. The early snow study on this owner covered
    peat temperature, active-layer depth, surface relief and moisture through 2012.
    The 2022 chemistry used new cores in those original plots. The two publications
    describe one continuing field experiment.
  snapshot_sha256: 5801c2b0e7ff6278bc281c869e47d173aa7718f2983565483a7d5ffd268cfdbc
  accessed_at: '2026-12-18T12:10:22.704287Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fenvc.2025.1715512
  locator: Methods §§2.1, 2.4.1; Table 1; Figure 2
  summary: Haugk et al. sampled peat at the Storflaket mire in northern Sweden. In
    June and September 2022, they took one core per plot in each of the same 12 plots.
    Peat samples were collected at 5 cm intervals and analyzed by dry mass. The underlying
    mineral soil and the water of local ponds were separate materials. Starting in
    2005, six of twelve field plots received seasonal snow fences to accumulate additional
    winter snow. The other six had ambient snow. Each of the 12 plots supplied one
    core on June 11–12 and another on September 3, 2022. These 24 profiles represent
    two visits to the same plots. Peat metal stocks were estimated from depth-specific
    concentrations, dry bulk density and depth to mineral material. Where that interface
    was unreached, the calculation assumed a 0.90 m peat layer. Table 1 and Figure
    2. The spring depth to frozen ground ranged from 0.22 to 0.36 m in controls and
    from 0.28 to 0.72 m in snow-fenced plots. In September all six fenced plots had
    thawed beyond the 1 m probe. Five controls reached frozen ground at 0.59–0.63
    m. Additional probing in the pit gave 1.05 m in the sixth control. Thaw could
    extend below the peat into the underlying mineral material.
  snapshot_sha256: 53c2f6564340a2716b972af7761c5ff5ef870fcb6cd02fc17f2cf086e3179ae0
  accessed_at: '2026-12-18T12:10:22.704287Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fenvc.2025.1715512.s006
  locator: Supplementary Tables S4 and S5
  summary: Supplementary Tables S4 and S5. For the top 0–30 cm of dry peat, total
    mercury averaged 66 ± 17 ng/g in controls and 71 ± 33 ng/g in snow-fenced plots
    (mean ± SD, P = 0.67). Methylmercury averaged 0.24 ± 0.067 and 0.35 ± 0.19 ng/g,
    respectively (P = 0.051). These comparisons group the two 2022 sampling visits.
    They found no statistically resolved treatment difference at the stated 0.05 level.
    Table 1 and Supplementary Table S5. The mean estimated total mercury stock in
    peat was 7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow fencing
    (mean ± SD, both visits, P = 0.74). In September alone the groups differed (P
    = 0.037). The six rounded Table 1 entries per arm average approximately 10.1 and
    7.2 mg/m², respectively. The Discussion describes the reverse direction for this
    seasonal contrast. The combined result does not distinguish treatment means. Table
    1 and Supplementary Table S5. Mean estimated methylmercury stocks were 0.029 ±
    0.012 mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD,
    both visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded
    stock values per group average approximately 0.023 and 0.053 mg/m², respectively.
    The September-only comparison yielded P = 0.32. The chemical measurements establish
    concentrations and derived stocks, without measuring a methylation rate.
  snapshot_sha256: 9481525c8567fe5a475e88e6edf32911d428a4c6c4358b7110b636dafdefe9a8
  accessed_at: '2026-12-18T12:10:22.704287Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3389/fenvc.2025.1715512
  locator: Table 1, Results §3.2.1, Discussion §4.2
  summary: Table 1 and Supplementary Table S5. The mean estimated total mercury stock
    in peat was 7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow
    fencing (mean ± SD, both visits, P = 0.74). In September alone the groups differed
    (P = 0.037). The six rounded Table 1 entries per arm average approximately 10.1
    and 7.2 mg/m², respectively. The Discussion describes the reverse direction for
    this seasonal contrast. The combined result does not distinguish treatment means.
    Table 1 and Supplementary Table S5. Mean estimated methylmercury stocks were 0.029
    ± 0.012 mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD,
    both visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded
    stock values per group average approximately 0.023 and 0.053 mg/m², respectively.
    The September-only comparison yielded P = 0.32. The chemical measurements establish
    concentrations and derived stocks, without measuring a methylation rate.
  snapshot_sha256: 53c2f6564340a2716b972af7761c5ff5ef870fcb6cd02fc17f2cf086e3179ae0
  accessed_at: '2026-12-18T12:10:22.704287Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T033604Z-victor-mire-peat-surface-headspace-carbon-dioxide/review.yaml
  locator: Victor native precursor and three maintained graphs
  summary: The native record represents peat in a mire. The authors sampled peat directly
    on the western Storflaket plateau. The early snow study on this owner covered
    peat temperature, active-layer depth, surface relief and moisture through 2012.
    The 2022 chemistry used new cores in those original plots. The two publications
    describe one continuing field experiment.
  snapshot_sha256: 5a7961103c5012f86a65b4fed9e943cb9d95df3cc31be49b80ee1c9d918dd792
  accessed_at: '2026-12-18T12:10:22.704287Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mire_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/storflaket-mire-peat-snow-and-mercury-stocks/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/storflaket-mire-peat-snow-and-mercury-stocks/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/storflaket-mire-peat-snow-and-mercury-stocks/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field snow accumulation, peat trace-element concentrations and depth-integrated
    stocks
  outcome: supported
  summary: Starting in 2005, six of twelve field plots received seasonal snow fences
    to accumulate additional winter snow. The other six had ambient snow. Each of
    the 12 plots supplied one core on June 11–12 and another on September 3, 2022.
    These 24 profiles represent two visits to the same plots. Peat metal stocks were
    estimated from depth-specific concentrations, dry bulk density and depth to mineral
    material. Where that interface was unreached, the calculation assumed a 0.90 m
    peat layer. Table 1 and Figure 2. The spring depth to frozen ground ranged from
    0.22 to 0.36 m in controls and from 0.28 to 0.72 m in snow-fenced plots. In September
    all six fenced plots had thawed beyond the 1 m probe. Five controls reached frozen
    ground at 0.59–0.63 m. Additional probing in the pit gave 1.05 m in the sixth
    control. Thaw could extend below the peat into the underlying mineral material.
    Supplementary Tables S4 and S5. For the top 0–30 cm of dry peat, total mercury
    averaged 66 ± 17 ng/g in controls and 71 ± 33 ng/g in snow-fenced plots (mean
    ± SD, P = 0.67). Methylmercury averaged 0.24 ± 0.067 and 0.35 ± 0.19 ng/g, respectively
    (P = 0.051). These comparisons group the two 2022 sampling visits. They found
    no statistically resolved treatment difference at the stated 0.05 level. Table
    1 and Supplementary Table S5. The mean estimated total mercury stock in peat was
    7.9 ± 3.4 mg/m² under ambient snow and 7.4 ± 2.7 mg/m² under snow fencing (mean
    ± SD, both visits, P = 0.74). In September alone the groups differed (P = 0.037).
    The six rounded Table 1 entries per arm average approximately 10.1 and 7.2 mg/m²,
    respectively. The Discussion describes the reverse direction for this seasonal
    contrast. The combined result does not distinguish treatment means. Table 1 and
    Supplementary Table S5. Mean estimated methylmercury stocks were 0.029 ± 0.012
    mg/m² in control peat and 0.059 ± 0.048 mg/m² in fenced peat (mean ± SD, both
    visits, P = 0.057). The June-only comparison yielded P = 0.032. The six rounded
    stock values per group average approximately 0.023 and 0.053 mg/m², respectively.
    The September-only comparison yielded P = 0.32. The chemical measurements establish
    concentrations and derived stocks, without measuring a methylation rate.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: storflaket-mire-peat-snow-and-mercury-stocks
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing snow experiment reports early physical responses but lacks the
    year-17 peat chemistry
  description: The native record represents peat in a mire. The authors sampled peat
    directly on the western Storflaket plateau. The early snow study on this owner
    covered peat temperature, active-layer depth, surface relief and moisture through
    2012. The 2022 chemistry used new cores in those original plots. The two publications
    describe one continuing field experiment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3839b46c20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the year-17 field chemistry and its seasonal comparisons, with
    the probe limit and stock assumptions.
  finding_ids:
  - F1
  acceptance_checks:
  - Check repeated plots, censoring and the assumed depth of profiles.
  - Confirm dry-mass concentrations against the concentration table and areal stocks
    against Table 1 and Supplementary Table S5.
  - Preserve the early field study and prior graphs and disclose the two seasonal
    findings.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
limitations:
- The spring and fall cores came from the same 12 experimental plots. A probe limit
  censored the six September fenced thaw depths. The peat–mineral boundary was estimated
  in some stock calculations. The article’s fall total-mercury direction, control
  pond counts, and narrative on seasonal significance conflict with its tables. The
  graph uses the numerical stock and concentration tables and omits exact control
  pond incidences.
- These chemical assays do not establish a methylmercury production rate or a receiving-water
  flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T033604Z-victor-mire-peat-surface-headspace-carbon-dioxide
  relationship: The preceding Victor review corrected a separate surface-peat respiration
    study. The earlier snow manipulation on this owner supplies the experimental context
    through 2012.
```
