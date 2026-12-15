# Soil macroporosity under dairy grazing and cut-and-carry management at Brydone

- Review: 20261215T222746Z-brydone-dairy-pasture-soil-macroporosity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:23:54.101026Z
- Finished UTC: 2026-12-15T22:27:46.900492Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing and 15.8% under cut-and-carry management in December 1995. In December 1996 the corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9% in 1995, and 5.5% and 12.5% in 1996.

## Scope And Provenance

The current pasture soil graph documents an ex situ wetting assay. A separate randomized field management study measured pasture soil macroporosity in each of two December samplings.

Selection: One exact pasture soil material owner with its existing wetting experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | ENVO:00005773 | The record with its existing wetting graph passed. |
| Strict baseline | passed | True | ENVO:00005773 | The native record passed. |
| Proposed two-graph overlay | passed | True | ENVO:00005773 | The native graph validator accepted both graphs. |
| Strict owner-only projection | passed | True | ENVO:00005773 | Only the pasture soil record changed and passed strict validation. |

## Scientific And Domain Assessments

### Dairy pasture soil and its sampling depth

identity: supported. Targets: ENVO:00005773.

The sampled material was topsoil from pasture that supported dairy forage before the field exclusion began. Both sampled depths were in the pasture soil.

### Macroporosity under the field management comparison

graph: supported. Targets: ENVO:00005773.

At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing and 15.8% under cut-and-carry management in December 1995. In December 1996 the corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9% in 1995, and 5.5% and 12.5% in 1996.

### Management unit and full treatment

evidence: supported. Targets: ENVO:00005773.

Management was assigned in single plots within three site blocks, and replicate cores were subsamples. The field effect concerns the complete grazing or cut-and-carry management. The existing California assay has a separate treatment, measured endpoint and source.

## Findings

### F1: Soil macroporosity under dairy grazing and cut-and-carry management at Brydone

minor / open / confirmed; issue key: brydone-pasture-soil-macroporosity.

The current pasture soil graph documents an ex situ wetting assay. A separate randomized field management study measured pasture soil macroporosity in each of two December samplings.

## Recommended Actions And Acceptance Checks

### A1

Append the Brydone physical comparison with two sampling depths and two years.

- Check the two treatment means at each depth and time against the original tables and distinguish block replication from core subsamples.
- Preserve the existing wetting graph and event bytes, run the forced canary, and verify both new evidence items.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture_soil.yaml; Complete native pasture soil record and its existing Ryals et al. laboratory graph | supports | The pasture soil record has two independent GOLD path attestations with six and two organism assertions, respectively. The prior graph describes a California rewetting assay. |
| E2 | https://doi.org/10.1080/00288233.2000.9513438; Site details, Grazing treatments, Measurements, and Design and statistical analysis, pp. 378–380 | supports | One Southland dairy farm at Brydone. Three silt-loam sites used as blocks in a randomized-block experiment, with one plot of each grazing treatment per site. Three intact cores per treatment and depth for each measurement type supplied subsamples. Conventional grazing had winter rest. The permanently fenced treatment was mown with clippings removed after each rotation and nitrogen supplied to replace export. |
| E3 | https://doi.org/10.1080/00288233.2000.9513438; Results on soil physical properties in years 1 and 2. Tables 2 and 3, pp. 380–381 | supports | At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing and 15.8% under cut-and-carry management in December 1995. In December 1996 the corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9% in 1995, and 5.5% and 12.5% in 1996. |
| E4 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F32 and its predecessor links, the resolved joint soil wetting finding | supports | The prior wetting assay finding for the pasture and ranch owners is resolved. This field trial adds a distinct material endpoint to the pasture owner. |

## Limits And Additional Notes

- The three soil sites were the blocks on a single dairy farm. Three cores of each type at a given treatment and depth were subsamples. The two December samplings revisited the trial plots.
- The ungrazed treatment combined exclusion, mowing, clipping removal and nitrogen replacement. The field comparison does not separate hoof pressure, defoliation, nutrient return or other components.
- The tabulated probability values are overall treatment ANOVA results for each depth. The report also states that the ungrazed plots had greater macroporosity than the control.
- Macroporosity is the fraction of core volume in pores above 30 µm equivalent diameter. It is not a direct measurement of runoff or a microbial response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T222746Z-brydone-dairy-pasture-soil-macroporosity
kind: record
repository: CultureBotAI/HabitatMech
title: Soil macroporosity under dairy grazing and cut-and-carry management at Brydone
started_at: '2026-12-15T22:23:54.101026Z'
finished_at: '2026-12-15T22:27:46.900492Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original study design and field measurements,
    retained the earlier joint finding and checked the native projection. A second
    reader verified the means, treatment design, sampling dates and limits in the
    primary paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/pasture_soil.yaml
    sha256: 3c7218f4a049a63f9f9e67973dfb81fe6a8a7ccd90430b722257229ed5154b09
    role: context
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: e8d0d1d15a642655d92d80da0533cf4c7badcd5ecb6617696731fb7a80eeb5c7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T123149Z-pasture-bulk-soil-graph-rebased/review.yaml
    sha256: 2860a95c7ea479d9b961e24f23a6e16762174535778c0e7674fbfc05a87ad5ec
    role: context
  - path: reviews/structured/20261211T140627Z-pasture-ranch-soil-wetting-responses/review.yaml
    sha256: 753e024459678e8b81ba05dcdefb08ec50af3987eabc04d2dd613c301c1f74cc
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:00005773
  path: data/habitats/terrestrial/pasture_soil.yaml
  kind: generated
  label: pasture soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative pasture soil graph overlay
scope:
  description: The current pasture soil graph documents an ex situ wetting assay.
    A separate randomized field management study measured pasture soil macroporosity
    in each of two December samplings.
  selection: One exact pasture soil material owner with its existing wetting experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005773
summary: At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing
  and 15.8% under cut-and-carry management in December 1995. In December 1996 the
  corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9%
  in 1995, and 5.5% and 12.5% in 1996.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The record with its existing wetting graph passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native record passed.
- check_id: C3
  name: Proposed two-graph overlay
  command: just validate-causal .temp/southland-pasture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native graph validator accepted both graphs.
- check_id: C4
  name: Strict owner-only projection
  command: just validate-strict .temp/southland-pasture/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: Only the pasture soil record changed and passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture_soil.yaml
  locator: Complete native pasture soil record and its existing Ryals et al. laboratory
    graph
  summary: The pasture soil record has two independent GOLD path attestations with
    six and two organism assertions, respectively. The prior graph describes a California
    rewetting assay.
  support: supports
  accessed_at: '2026-12-15T22:27:46.895483Z'
  snapshot_sha256: e8d0d1d15a642655d92d80da0533cf4c7badcd5ecb6617696731fb7a80eeb5c7
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.2000.9513438
  locator: Site details, Grazing treatments, Measurements, and Design and statistical
    analysis, pp. 378–380
  summary: One Southland dairy farm at Brydone. Three silt-loam sites used as blocks
    in a randomized-block experiment, with one plot of each grazing treatment per
    site. Three intact cores per treatment and depth for each measurement type supplied
    subsamples. Conventional grazing had winter rest. The permanently fenced treatment
    was mown with clippings removed after each rotation and nitrogen supplied to replace
    export.
  support: supports
  accessed_at: '2026-12-15T22:27:46.895483Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.2000.9513438
  locator: Results on soil physical properties in years 1 and 2. Tables 2 and 3, pp.
    380–381
  summary: At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing
    and 15.8% under cut-and-carry management in December 1995. In December 1996 the
    corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9%
    in 1995, and 5.5% and 12.5% in 1996.
  support: supports
  accessed_at: '2026-12-15T22:27:46.895483Z'
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F32 and its predecessor links, the resolved joint soil wetting finding
  summary: The prior wetting assay finding for the pasture and ranch owners is resolved.
    This field trial adds a distinct material endpoint to the pasture owner.
  support: supports
  accessed_at: '2026-12-15T22:27:46.895483Z'
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
assessments:
- assessment_id: A1
  area: identity
  topic: Dairy pasture soil and its sampling depth
  outcome: supported
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E1
  - E2
  summary: The sampled material was topsoil from pasture that supported dairy forage
    before the field exclusion began. Both sampled depths were in the pasture soil.
- assessment_id: A2
  area: graph
  topic: Macroporosity under the field management comparison
  outcome: supported
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E2
  - E3
  summary: At 0–5 cm depth, mean macroporosity was 8.4% under conventional dairy grazing
    and 15.8% under cut-and-carry management in December 1995. In December 1996 the
    corresponding values were 8.5% and 15.0%. At 5–10 cm the means were 7.4% and 10.9%
    in 1995, and 5.5% and 12.5% in 1996.
- assessment_id: A3
  area: evidence
  topic: Management unit and full treatment
  outcome: supported
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Management was assigned in single plots within three site blocks, and replicate
    cores were subsamples. The field effect concerns the complete grazing or cut-and-carry
    management. The existing California assay has a separate treatment, measured endpoint
    and source.
findings:
- finding_id: F1
  issue_key: brydone-pasture-soil-macroporosity
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Soil macroporosity under dairy grazing and cut-and-carry management at Brydone
  description: The current pasture soil graph documents an ex situ wetting assay.
    A separate randomized field management study measured pasture soil macroporosity
    in each of two December samplings.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative pasture soil graph overlay
actions:
- action_id: A1
  description: Append the Brydone physical comparison with two sampling depths and
    two years.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative pasture soil graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the two treatment means at each depth and time against the original tables
    and distinguish block replication from core subsamples.
  - Preserve the existing wetting graph and event bytes, run the forced canary, and
    verify both new evidence items.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Carries forward the resolved joint pasture and ranch wetting finding.
limitations:
- The three soil sites were the blocks on a single dairy farm. Three cores of each
  type at a given treatment and depth were subsamples. The two December samplings
  revisited the trial plots.
- The ungrazed treatment combined exclusion, mowing, clipping removal and nitrogen
  replacement. The field comparison does not separate hoof pressure, defoliation,
  nutrient return or other components.
- The tabulated probability values are overall treatment ANOVA results for each depth.
  The report also states that the ungrazed plots had greater macroporosity than the
  control.
- Macroporosity is the fraction of core volume in pores above 30 µm equivalent diameter.
  It is not a direct measurement of runoff or a microbial response.
```
