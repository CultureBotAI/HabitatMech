# Particulate and mineral-associated carbon beneath Chilean biocrusts

- Review: 20261218T054051Z-chilean-subcrust-particulate-and-mineral-associated-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:38:38.966211Z
- Finished UTC: 2026-12-18T05:40:51.381734Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Under combined warming and drought, the upper centimetre beneath light-grown biocrust held less particulate organic carbon per gram of soil than the matched shaded controls.

## Scope And Provenance

Dry-mass carbon measurements in the underlying 0–1 cm soil layer at harvest.

Selection: The prior study graph establishes the bulk measurement and tracer incorporation. This review checks the organic matter fractions within that same soil layer.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27441e36f66718c8bcadbf7bd997efb07e6d9648.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.10fdf7ff5a | data/habitats/terrestrial/sub_biocrust.yaml | generated | sub-biocrust soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |

## Scientific And Domain Assessments

### Particulate and mineral-associated carbon beneath Chilean biocrusts

evidence: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

After 133 days the investigators removed the crust or its bare-soil counterpart. They separated particulate organic matter and two size fractions of mineral-associated organic matter from the underlying 0–1 cm soil. Each crust was compared with the bare control under the same climate treatment. Within the warm drought treatment, particulate organic carbon averaged 1.72 ± 0.07 mg C/g soil beneath biocrust and 1.92 ± 0.04 beneath the bare control (mean ± SD, P = 0.026). Figure 4 also shows less carbon in the &gt;63 µm mineral-associated fraction beneath the warm drought biocrust than beneath the matched bare control. The figure marks this contrast at P &lt; 0.05. With ambient temperature and normal watering, the &lt;63 µm mineral-associated fraction averaged 2.12 ± 0.14 versus 1.74 ± 0.16 mg C/g soil beneath the biocrust and bare control, respectively (P = 0.090).

## Findings

### F1: The Chilean study graph omits fraction-specific contrasts below the crust

minor / open / confirmed; issue key: chilean-subcrust-particulate-and-mineral-associated-carbon.

Under combined warming and drought, the upper centimetre beneath light-grown biocrust held less particulate organic carbon per gram of soil than the matched shaded controls.

## Recommended Actions And Acceptance Checks

### ACT1

Add the fraction-specific carbon comparisons and their treatment and measurement scope.

- Preserve the original bulk and tracer edges and both neighboring graphs.
- Check the warm drought contrasts and ambient P = 0.090 against Figure 4.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/sub_biocrust.yaml; subcrust_witzgall2024_carbon_assays | supports | The existing study covers bulk carbon and tracer incorporation. |
| E2 | https://doi.org/10.1111/gcb.17519; Methods 2.6–2.7 and Results 3.4 | supports | After 133 days the investigators removed the crust or its bare-soil counterpart. They separated particulate organic matter and two size fractions of mineral-associated organic matter from the underlying 0–1 cm soil. Each crust was compared with the bare control under the same climate treatment. Within the warm drought treatment, particulate organic carbon averaged 1.72 ± 0.07 mg C/g soil beneath biocrust and 1.92 ± 0.04 beneath the bare control (mean ± SD, P = 0.026). With ambient temperature and normal watering, the &lt;63 µm mineral-associated fraction averaged 2.12 ± 0.14 versus 1.74 ± 0.16 mg C/g soil beneath the biocrust and bare control, respectively (P = 0.090). |
| E3 | https://doi.org/10.1111/gcb.17519; Figure 4, lower ambient and warming panels, legend and caption | supports | Figure 4 also shows less carbon in the &gt;63 µm mineral-associated fraction beneath the warm drought biocrust than beneath the matched bare control. The figure marks this contrast at P &lt; 0.05. With ambient temperature and normal watering, the &lt;63 µm mineral-associated fraction averaged 2.12 ± 0.14 versus 1.74 ± 0.16 mg C/g soil beneath the biocrust and bare control, respectively (P = 0.090). |
| E4 | reviews/structured/20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement/review.yaml; Earlier bulk soil carbon assessment | supports | The preceding review checked bulk concentration in the underlying soil. |

## Limits And Additional Notes

- Each temperature used one chamber. Light access and crust development differed together. Figure 4 reports three replicates per group while Methods describe pooling eight into four. The measurements quantify carbon per gram of soil at harvest.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T054051Z-chilean-subcrust-particulate-and-mineral-associated-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Particulate and mineral-associated carbon beneath Chilean biocrusts
started_at: '2026-12-18T05:38:38.966211Z'
finished_at: '2026-12-18T05:40:51.381734Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the bars and significance symbols in the lower panels
    of Figure 4 with Results 3.4, the dry mass basis and the sample depth in Methods
    2.6–2.7.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Under combined warming and drought, the upper centimetre beneath light-grown
  biocrust held less particulate organic carbon per gram of soil than the matched
  shaded controls.
source:
  git_revision: 27441e36f66718c8bcadbf7bd997efb07e6d9648
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sub_biocrust.yaml
    sha256: 5a060747d1b5f56df2c1c3d2a30f8a48206ab56dcd2e89b5de54d059be6c65d1
    role: target
  - path: reviews/structured/20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement/review.yaml
    sha256: 9cbaf3b0af70a4566c2d4de4213b01198af14462ce1d3cff11a1c4cae4d29160
    role: context
targets:
- target_id: habitatmech:GOLD.10fdf7ff5a
  label: sub-biocrust soil
  path: data/habitats/terrestrial/sub_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Dry-mass carbon measurements in the underlying 0–1 cm soil layer at
    harvest.
  selection: The prior study graph establishes the bulk measurement and tracer incorporation.
    This review checks the organic matter fractions within that same soil layer.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.10fdf7ff5a
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/sub_biocrust.yaml
  locator: subcrust_witzgall2024_carbon_assays
  summary: The existing study covers bulk carbon and tracer incorporation.
  snapshot_sha256: 8dc98193c76e131ad160ed3eca34cc803e2403292bbd369b5b9a5ef2495a4b31
  accessed_at: '2026-12-18T05:40:51.381734Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17519
  locator: Methods 2.6–2.7 and Results 3.4
  summary: After 133 days the investigators removed the crust or its bare-soil counterpart.
    They separated particulate organic matter and two size fractions of mineral-associated
    organic matter from the underlying 0–1 cm soil. Each crust was compared with the
    bare control under the same climate treatment. Within the warm drought treatment,
    particulate organic carbon averaged 1.72 ± 0.07 mg C/g soil beneath biocrust and
    1.92 ± 0.04 beneath the bare control (mean ± SD, P = 0.026). With ambient temperature
    and normal watering, the <63 µm mineral-associated fraction averaged 2.12 ± 0.14
    versus 1.74 ± 0.16 mg C/g soil beneath the biocrust and bare control, respectively
    (P = 0.090).
  snapshot_sha256: 6584323893c21fde3937b0faad363258fa69d2f68e1b665ab2e0b8cc05dabaa1
  accessed_at: '2026-12-18T05:40:51.381734Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17519
  locator: Figure 4, lower ambient and warming panels, legend and caption
  summary: Figure 4 also shows less carbon in the >63 µm mineral-associated fraction
    beneath the warm drought biocrust than beneath the matched bare control. The figure
    marks this contrast at P < 0.05. With ambient temperature and normal watering,
    the <63 µm mineral-associated fraction averaged 2.12 ± 0.14 versus 1.74 ± 0.16
    mg C/g soil beneath the biocrust and bare control, respectively (P = 0.090).
  snapshot_sha256: dfc499e7e674931b21d79a96911f57cad16c940f19e41a477a1b317bb2668aa8
  accessed_at: '2026-12-18T05:40:51.381734Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement/review.yaml
  locator: Earlier bulk soil carbon assessment
  summary: The preceding review checked bulk concentration in the underlying soil.
  snapshot_sha256: 9cbaf3b0af70a4566c2d4de4213b01198af14462ce1d3cff11a1c4cae4d29160
  accessed_at: '2026-12-18T05:40:51.381734Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sub_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/chilean-subcrust-particulate-and-mineral-associated-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/chilean-subcrust-particulate-and-mineral-associated-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/chilean-subcrust-particulate-and-mineral-associated-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Particulate and mineral-associated carbon beneath Chilean biocrusts
  outcome: supported
  summary: After 133 days the investigators removed the crust or its bare-soil counterpart.
    They separated particulate organic matter and two size fractions of mineral-associated
    organic matter from the underlying 0–1 cm soil. Each crust was compared with the
    bare control under the same climate treatment. Within the warm drought treatment,
    particulate organic carbon averaged 1.72 ± 0.07 mg C/g soil beneath biocrust and
    1.92 ± 0.04 beneath the bare control (mean ± SD, P = 0.026). Figure 4 also shows
    less carbon in the >63 µm mineral-associated fraction beneath the warm drought
    biocrust than beneath the matched bare control. The figure marks this contrast
    at P < 0.05. With ambient temperature and normal watering, the <63 µm mineral-associated
    fraction averaged 2.12 ± 0.14 versus 1.74 ± 0.16 mg C/g soil beneath the biocrust
    and bare control, respectively (P = 0.090).
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: chilean-subcrust-particulate-and-mineral-associated-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Chilean study graph omits fraction-specific contrasts below the crust
  description: Under combined warming and drought, the upper centimetre beneath light-grown
    biocrust held less particulate organic carbon per gram of soil than the matched
    shaded controls.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the fraction-specific carbon comparisons and their treatment and
    measurement scope.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the original bulk and tracer edges and both neighboring graphs.
  - Check the warm drought contrasts and ambient P = 0.090 against Figure 4.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
limitations:
- Each temperature used one chamber. Light access and crust development differed together.
  Figure 4 reports three replicates per group while Methods describe pooling eight
  into four. The measurements quantify carbon per gram of soil at harvest.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement
  relationship: The earlier review established the bulk carbon result for the same
    soil layer.
```
