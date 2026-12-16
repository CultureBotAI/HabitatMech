# Add paired soil horizon carbonate measurements from the Chełmża moraine plateau

- Review: 20261216T012356Z-chelmza-till-soil-carbonate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:20:51Z
- Finished UTC: 2026-12-16T01:23:56.155557Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Chełmża survey directly measured carbonate in paired plow and underlying horizons in mapped arable glacial till soils.

## Scope And Provenance

The Polish field profiles add a soil horizon comparison in established arable soils to the Puca field treatment.

Selection: One till-derived soil record and samples from paired horizons in 14 arable profiles on the Chełmno moraine plateau.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2629126433 | data/habitats/terrestrial/glacial_till.yaml | generated | glacial till soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed schema | passed | True | habitatmech:GOLD.2629126433 | The original glacial till soil record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.2629126433 | The complete original record passed strict validation. |
| Native candidate graph | passed | True | habitatmech:GOLD.2629126433 | The loader validated the complete two-study candidate. |
| Strict proposed record | passed | True | habitatmech:GOLD.2629126433 | The projected record passed. The Puca experimental graph and all other original content were preserved. |

## Scientific And Domain Assessments

### Selected sites and material

identity: supported. Targets: habitatmech:GOLD.2629126433.

The sampled till-consistent pedons had plow horizons in a formerly glaciated agricultural landscape. Two profiles with probable or observed fluvioglacial material were excluded.

### Paired spatial contrast

graph: supported. Targets: habitatmech:GOLD.2629126433.

The table supports paired differences in carbonate content within the 14 profiles. Selection targeted pale field soils exposed on hills and slopes. No process rate or experimentally isolated driver follows from this survey.

### Existing study and citation history

evidence: supported. Targets: habitatmech:GOLD.2629126433.

The earlier Puca experiment addresses different material and a distinct ecological response. Its graph and earlier applied findings retain their independent evidence.

## Findings

### F1: Add paired soil horizon carbonate measurements from the Chełmża moraine plateau

minor / open / confirmed; issue key: gold-2629126433-chelmza-paired-horizon-carbonate.

The Polish field profiles add a soil horizon comparison in established arable soils to the Puca field treatment.

## Recommended Actions And Acceptance Checks

### A1

Append the Chełmża horizon and carbonate observations with their field-survey evidence.

- Verify the paired horizon design, soil selection, substrate exclusions, 12 higher values and both exceptions against the original Table 2.
- Verify that the Puca graph, the native source path and the previously resolved citation findings are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacial_till.yaml; Complete native till soil record and existing Puca treatment | supports | Two GOLD nodes share one soil path and report no organism, study or biosample count. The existing Peruvian graph documents a randomized combined-fertilizer trial. |
| E2 | https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf; Matecka and Świtoniak, Study area and methods, Figures 2–5 and Discussion | supports | The authors identified calcareous glacial till as the parent material of truncated arable soils in this Weichselian moraine landscape. They distinguished probable fluvioglacial profile 13 and the sandy layer in profile 16. |
| E3 | https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf; Study area and methods, Results and Table 2, printed p. 30 | supports | Sixteen locations supplied paired horizon samples within a survey of 50 validation sites selected from more than 700 photo-identified contours. Each of the 14 selected till profiles had a 0–30 cm Apk overlying Ck or Ckg, sampled to 60 cm. |
| E4 | https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf; Original Table 2, profile rows 1–12 and 14–15, CaCO₃ percent column | supports | Underlying-horizon carbonate exceeded plow-horizon carbonate in 12 of 14 pairs. Profile 9 had 9.7% above and 6.8% below, and profile 4 had 0.4% in both at table precision. |
| E5 | reviews/structured/20261210T233219Z-glacial-till-soil-applied-fertilization/review.yaml; Previous applied review and finding lineage | supports | The previous review resolved the two citation findings and retained the Puca combined-fertilizer experiment. The sub-biocrust reviews refer to another soil owner. |

## Limits And Additional Notes

- The study sampled paired horizons within profiles for a spatial contrast. The hillslope contours were selected for exposed pale plow horizons. The authors did not establish a population-wide carbonate difference or isolate transport by erosion, cultivation or leaching.
- The last glaciation dates the regional deposits. The individual soils were not dated, and the field study did not follow the profiles through time.
- The field survey used 50 validation sites and laboratory samples from 16 locations. The analysis here covers 14 profiles with comparable glacial till.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T012356Z-chelmza-till-soil-carbonate
kind: record
repository: CultureBotAI/HabitatMech
title: Add paired soil horizon carbonate measurements from the Chełmża moraine plateau
started_at: '2026-12-16T01:20:51Z'
finished_at: '2026-12-16T01:23:56.155557Z'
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
  - path: curation/causal_graphs/glacial_till.yaml
    sha256: e23dca3856dd5a2ef69cb8b39f499db9b80d83a63846edc283a09aed1967c9ed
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
  - path: data/habitats/terrestrial/glacial_till.yaml
    sha256: fb45d9eb469279f248c66c165c5f07b5f8754930304b9fc68e917a2d132668d9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T230756Z-sub-biocrust-soil-carbon-audit/review.yaml
    sha256: 875730db4bcbd6f0d0b2fb43e5264ee67709140dac4c91454f54dbc4c877aa3c
    role: context
  - path: reviews/structured/20261210T231707Z-sub-biocrust-soil-applied-carbon/review.yaml
    sha256: e7c8b17bce5f3cf841345fda597797d2f2cfaa1cc5b7637d79ed202ca3ee2c4f
    role: context
  - path: reviews/structured/20261210T232158Z-glacial-till-soil-fertilization-audit/review.yaml
    sha256: 24092a2c7c3f603d8d8e396859568ab22d27d93bc38e68d0ddb6e8b3a60171c2
    role: context
  - path: reviews/structured/20261210T233219Z-glacial-till-soil-applied-fertilization/review.yaml
    sha256: 3a7cfb29ec1f41f8a7f2b32626c1fe87655b2ecdc947ce6b8481a3aed7d6c6c7
    role: context
targets:
- target_id: habitatmech:GOLD.2629126433
  path: data/habitats/terrestrial/glacial_till.yaml
  kind: generated
  label: glacial till soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Native causal overlay for glacial till soil
scope:
  description: The Polish field profiles add a soil horizon comparison in established
    arable soils to the Puca field treatment.
  selection: One till-derived soil record and samples from paired horizons in 14 arable
    profiles on the Chełmno moraine plateau.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2629126433
summary: The Chełmża survey directly measured carbonate in paired plow and underlying
  horizons in mapped arable glacial till soils.
checks:
- check_id: C1
  name: Current closed schema
  command: just validate data/habitats/terrestrial/glacial_till.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The original glacial till soil record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/glacial_till.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The complete original record passed strict validation.
- check_id: C3
  name: Native candidate graph
  command: just validate-causal .temp/chelmza-glacial-till-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The loader validated the complete two-study candidate.
- check_id: C4
  name: Strict proposed record
  command: just validate-strict .temp/chelmza-glacial-till-soil/glacial_till.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The projected record passed. The Puca experimental graph and all other
    original content were preserved.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacial_till.yaml
  locator: Complete native till soil record and existing Puca treatment
  summary: Two GOLD nodes share one soil path and report no organism, study or biosample
    count. The existing Peruvian graph documents a randomized combined-fertilizer
    trial.
  support: supports
  accessed_at: '2026-12-16T01:23:56.012908Z'
  snapshot_sha256: fb45d9eb469279f248c66c165c5f07b5f8754930304b9fc68e917a2d132668d9
- evidence_id: E2
  kind: primary_source
  reference: https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf
  locator: Matecka and Świtoniak, Study area and methods, Figures 2–5 and Discussion
  summary: The authors identified calcareous glacial till as the parent material of
    truncated arable soils in this Weichselian moraine landscape. They distinguished
    probable fluvioglacial profile 13 and the sandy layer in profile 16.
  support: supports
  accessed_at: '2026-12-16T01:23:56.012908Z'
  snapshot_sha256: bf7ceb95266990c44c87efdebbf52050678f3c1ae2b56c4323458c2f4f557e5d
- evidence_id: E3
  kind: primary_source
  reference: https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf
  locator: Study area and methods, Results and Table 2, printed p. 30
  summary: Sixteen locations supplied paired horizon samples within a survey of 50
    validation sites selected from more than 700 photo-identified contours. Each of
    the 14 selected till profiles had a 0–30 cm Apk overlying Ck or Ckg, sampled to
    60 cm.
  support: supports
  accessed_at: '2026-12-16T01:23:56.012908Z'
  snapshot_sha256: bf7ceb95266990c44c87efdebbf52050678f3c1ae2b56c4323458c2f4f557e5d
- evidence_id: E4
  kind: primary_source
  reference: https://www.soilsa.com/pdf-121489-51922?filename=Delimitacja-konturow--wla.pdf
  locator: Original Table 2, profile rows 1–12 and 14–15, CaCO₃ percent column
  summary: Underlying-horizon carbonate exceeded plow-horizon carbonate in 12 of 14
    pairs. Profile 9 had 9.7% above and 6.8% below, and profile 4 had 0.4% in both
    at table precision.
  support: supports
  accessed_at: '2026-12-16T01:23:56.012908Z'
  snapshot_sha256: bf7ceb95266990c44c87efdebbf52050678f3c1ae2b56c4323458c2f4f557e5d
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261210T233219Z-glacial-till-soil-applied-fertilization/review.yaml
  locator: Previous applied review and finding lineage
  summary: The previous review resolved the two citation findings and retained the
    Puca combined-fertilizer experiment. The sub-biocrust reviews refer to another
    soil owner.
  support: supports
  accessed_at: '2026-12-16T01:23:56.012908Z'
  snapshot_sha256: 3a7cfb29ec1f41f8a7f2b32626c1fe87655b2ecdc947ce6b8481a3aed7d6c6c7
assessments:
- assessment_id: A1
  area: identity
  topic: Selected sites and material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E2
  summary: The sampled till-consistent pedons had plow horizons in a formerly glaciated
    agricultural landscape. Two profiles with probable or observed fluvioglacial material
    were excluded.
- assessment_id: A2
  area: graph
  topic: Paired spatial contrast
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The table supports paired differences in carbonate content within the 14
    profiles. Selection targeted pale field soils exposed on hills and slopes. No
    process rate or experimentally isolated driver follows from this survey.
- assessment_id: A3
  area: evidence
  topic: Existing study and citation history
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E5
  summary: The earlier Puca experiment addresses different material and a distinct
    ecological response. Its graph and earlier applied findings retain their independent
    evidence.
findings:
- finding_id: F1
  issue_key: gold-2629126433-chelmza-paired-horizon-carbonate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add paired soil horizon carbonate measurements from the Chełmża moraine plateau
  description: The Polish field profiles add a soil horizon comparison in established
    arable soils to the Puca field treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Native causal overlay for glacial till soil
actions:
- action_id: A1
  description: Append the Chełmża horizon and carbonate observations with their field-survey
    evidence.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Native causal overlay for glacial till soil
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the paired horizon design, soil selection, substrate exclusions, 12 higher
    values and both exceptions against the original Table 2.
  - Verify that the Puca graph, the native source path and the previously resolved
    citation findings are preserved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T233219Z-glacial-till-soil-applied-fertilization
  relationship: The previous review checked the Puca field fertilization graph and
    resolved two earlier citation-note findings. The Polish soil profiles add an independent
    field survey.
limitations:
- The study sampled paired horizons within profiles for a spatial contrast. The hillslope
  contours were selected for exposed pale plow horizons. The authors did not establish
  a population-wide carbonate difference or isolate transport by erosion, cultivation
  or leaching.
- The last glaciation dates the regional deposits. The individual soils were not dated,
  and the field study did not follow the profiles through time.
- The field survey used 50 validation sites and laboratory samples from 16 locations.
  The analysis here covers 14 profiles with comparable glacial till.
```
