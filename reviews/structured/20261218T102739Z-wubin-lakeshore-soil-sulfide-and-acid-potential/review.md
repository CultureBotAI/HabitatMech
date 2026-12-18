# Stored sulfur and potential acidity in the shoreline soil of Green Lake near Wubin

- Review: 20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T10:26:05.222456Z
- Finished UTC: 2026-12-18T10:27:39.367311Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Chromium-reducible sulfur was greater at 5–15 cm than at 1–5 cm in the shoreline soil. The resulting acid-base calculation predicted a positive net acid generation potential in the deeper layer. Both layers had a KCl pH of 7.5 at analysis.

## Scope And Provenance

Green Lake near Wubin, Western Australia. The chemical contrast concerns two shallow layers of the lake shoreline. The separate margin dune is identified for the field pH observation.

Selection: The GOLD habitat denotes lakeshore soil. The field team sampled shore, dune and lake-bed profiles separately. This study uses the named shoreline profile for its depth-specific chemical comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f7549145f0346555dbc03202b1ed56d89c66bdc4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |

## Scientific And Domain Assessments

### Stored sulfur and potential acidity in the shoreline soil of Green Lake near Wubin

evidence: supported. Targets: habitatmech:GOLD.64aa5bc441.

The soil survey distinguished a shoreline profile, a lake-margin dune and the lake bed. The shoreline profile had a shallow water table around 15 cm. The 1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm interval was black, sulfidic silt containing organic fibers and gypsum crystals. Chromium-reducible sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15 cm. These are measurements on adjacent layers of one profile. The upper and lower layers had acid-neutralising capacities of 150 and 194 mol H⁺ per tonne, respectively. In both, the authors reported KCl pH 7.5 and total actual acidity of 0.0 mol H⁺ per tonne. Calculated acid generation potentials were 81 and 448 mol H⁺ per tonne at 1–5 and 5–15 cm, respectively. The calculation includes acidity potentially produced by sulfide oxidation. Subtracting capacities of 150 and 194 from potentials of 81 and 448 gave net values of −69 and +254 mol H⁺ per tonne. Positive potential describes possible acid generation if the sulfidic material oxidizes. The separate dune profile included a 2–7 cm sandy clay loam with jarosite and orange mottles and field pH 3.5. That pH belongs to the dune, whereas the reported KCl pH values of 7.5 belong to shoreline samples.

## Findings

### F1: The lakeshore soil record lacks depth-specific evidence distinguishing actual acidity from potential acidity stored in sulfides

minor / open / confirmed; issue key: wubin-lakeshore-soil-sulfide-and-acid-potential.

The soil survey distinguished a shoreline profile, a lake-margin dune and the lake bed. The shoreline profile had a shallow water table around 15 cm. The 1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm interval was black, sulfidic silt containing organic fibers and gypsum crystals. Chromium-reducible sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15 cm. These are measurements on adjacent layers of one profile. The upper and lower layers had acid-neutralising capacities of 150 and 194 mol H⁺ per tonne, respectively. In both, the authors reported KCl pH 7.5 and total actual acidity of 0.0 mol H⁺ per tonne. Calculated acid generation potentials were 81 and 448 mol H⁺ per tonne at 1–5 and 5–15 cm, respectively. The calculation includes acidity potentially produced by sulfide oxidation. Subtracting capacities of 150 and 194 from potentials of 81 and 448 gave net values of −69 and +254 mol H⁺ per tonne. Positive potential describes possible acid generation if the sulfidic material oxidizes. The separate dune profile included a 2–7 cm sandy clay loam with jarosite and orange mottles and field pH 3.5. That pH belongs to the dune, whereas the reported KCl pH values of 7.5 belong to shoreline samples.

## Recommended Actions And Acceptance Checks

### ACT1

Add shoreline soil measurements and show how the authors calculated net acid generation potential for adjacent layers.

- Read shoreline strata in Table 6-3 and match samples R8NM 5.2 and 5.3 in Table 6-4.
- Recalculate both net values as acid generation potential minus neutralising capacity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/lakeshore_soil.yaml; Native identity and source attestation | supports | The GOLD habitat denotes lakeshore soil. The field team sampled shore, dune and lake-bed profiles separately. This study uses the named shoreline profile for its depth-specific chemical comparison. |
| E2 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Section 6.2 and Table 6-3 | supports | The soil survey distinguished a shoreline profile, a lake-margin dune and the lake bed. The shoreline profile had a shallow water table around 15 cm. |
| E3 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Table 6-3, Green Lake shoreline | supports | The 1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm interval was black, sulfidic silt containing organic fibers and gypsum crystals. |
| E4 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Table 6-4, margin samples R8NM 5.2 and 5.3 | supports | Chromium-reducible sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15 cm. These are measurements on adjacent layers of one profile. |
| E5 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Table 6-4, margin samples R8NM 5.2 and 5.3 | supports | The upper and lower layers had acid-neutralising capacities of 150 and 194 mol H⁺ per tonne, respectively. In both, the authors reported KCl pH 7.5 and total actual acidity of 0.0 mol H⁺ per tonne. |
| E6 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Section 6.3.3 and Table 6-4 | supports | Calculated acid generation potentials were 81 and 448 mol H⁺ per tonne at 1–5 and 5–15 cm, respectively. The calculation includes acidity potentially produced by sulfide oxidation. |
| E7 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Table 6-4, margin samples R8NM 5.2 and 5.3 | supports | Subtracting capacities of 150 and 194 from potentials of 81 and 448 gave net values of −69 and +254 mol H⁺ per tonne. Positive potential describes possible acid generation if the sulfidic material oxidizes. |
| E8 | https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF; Figure 6-3 and Table 6-3, lake-margin dune | supports | The separate dune profile included a 2–7 cm sandy clay loam with jarosite and orange mottles and field pH 3.5. That pH belongs to the dune, whereas the reported KCl pH values of 7.5 belong to shoreline samples. |

## Limits And Additional Notes

- The survey sampled one shoreline profile. The depth comparison is spatial and the report does not provide uncertainty for the two layer values.
- Net acid generation potential assumes oxidation of the reduced sulfur. It gives no observed acid release rate.
- Field pH in the dune and KCl pH in samples from the shoreline use different methods and materials.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T102739Z-wubin-lakeshore-soil-sulfide-and-acid-potential
kind: record
repository: CultureBotAI/HabitatMech
title: Stored sulfur and potential acidity in the shoreline soil of Green Lake near
  Wubin
started_at: '2026-12-18T10:26:05.222456Z'
finished_at: '2026-12-18T10:27:39.367311Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I inspected the shoreline and adjacent dune profiles, matched
    analytical samples to survey depths and checked the acid-base calculation against
    Table 6-4.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Chromium-reducible sulfur was greater at 5–15 cm than at 1–5 cm in the shoreline
  soil. The resulting acid-base calculation predicted a positive net acid generation
  potential in the deeper layer. Both layers had a KCl pH of 7.5 at analysis.
source:
  git_revision: f7549145f0346555dbc03202b1ed56d89c66bdc4
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: a0e85f22280a75fb6155e7f2482eca85f8f501b140c92d47ceb2f9a172f69e59
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T053649Z-daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide/review.yaml
    sha256: 79502b89514a28a5372eef612bac746379ef0e9d1685c99ce3c02f9c23b75f00
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  label: lakeshore soil
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
scope:
  description: Green Lake near Wubin, Western Australia. The chemical contrast concerns
    two shallow layers of the lake shoreline. The separate margin dune is identified
    for the field pH observation.
  selection: The GOLD habitat denotes lakeshore soil. The field team sampled shore,
    dune and lake-bed profiles separately. This study uses the named shoreline profile
    for its depth-specific chemical comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/lakeshore_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD habitat denotes lakeshore soil. The field team sampled shore,
    dune and lake-bed profiles separately. This study uses the named shoreline profile
    for its depth-specific chemical comparison.
  snapshot_sha256: a0e85f22280a75fb6155e7f2482eca85f8f501b140c92d47ceb2f9a172f69e59
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Section 6.2 and Table 6-3
  summary: The soil survey distinguished a shoreline profile, a lake-margin dune and
    the lake bed. The shoreline profile had a shallow water table around 15 cm.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Table 6-3, Green Lake shoreline
  summary: The 1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm
    interval was black, sulfidic silt containing organic fibers and gypsum crystals.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Table 6-4, margin samples R8NM 5.2 and 5.3
  summary: Chromium-reducible sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15
    cm. These are measurements on adjacent layers of one profile.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Table 6-4, margin samples R8NM 5.2 and 5.3
  summary: The upper and lower layers had acid-neutralising capacities of 150 and
    194 mol H⁺ per tonne, respectively. In both, the authors reported KCl pH 7.5 and
    total actual acidity of 0.0 mol H⁺ per tonne.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Section 6.3.3 and Table 6-4
  summary: Calculated acid generation potentials were 81 and 448 mol H⁺ per tonne
    at 1–5 and 5–15 cm, respectively. The calculation includes acidity potentially
    produced by sulfide oxidation.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Table 6-4, margin samples R8NM 5.2 and 5.3
  summary: Subtracting capacities of 150 and 194 from potentials of 81 and 448 gave
    net values of −69 and +254 mol H⁺ per tonne. Positive potential describes possible
    acid generation if the sulfidic material oxidizes.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://www.wa.gov.au/system/files/2023-03/Assessment-of-acidic-saline-groundwater-hazard-in-the-WA-Wheatbelt.PDF
  locator: Figure 6-3 and Table 6-3, lake-margin dune
  summary: The separate dune profile included a 2–7 cm sandy clay loam with jarosite
    and orange mottles and field pH 3.5. That pH belongs to the dune, whereas the
    reported KCl pH values of 7.5 belong to shoreline samples.
  snapshot_sha256: 4b71386088c3b1d09e9401b077b39d68a0c4e19b70da0ecba9df51d2913d7cfe
  accessed_at: '2026-12-18T10:27:39.367311Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lakeshore_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/wubin-lakeshore-soil-sulfide-and-acid-potential/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/wubin-lakeshore-soil-sulfide-and-acid-potential/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/wubin-lakeshore-soil-sulfide-and-acid-potential/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Stored sulfur and potential acidity in the shoreline soil of Green Lake near
    Wubin
  outcome: supported
  summary: The soil survey distinguished a shoreline profile, a lake-margin dune and
    the lake bed. The shoreline profile had a shallow water table around 15 cm. The
    1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm interval was
    black, sulfidic silt containing organic fibers and gypsum crystals. Chromium-reducible
    sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15 cm. These are measurements
    on adjacent layers of one profile. The upper and lower layers had acid-neutralising
    capacities of 150 and 194 mol H⁺ per tonne, respectively. In both, the authors
    reported KCl pH 7.5 and total actual acidity of 0.0 mol H⁺ per tonne. Calculated
    acid generation potentials were 81 and 448 mol H⁺ per tonne at 1–5 and 5–15 cm,
    respectively. The calculation includes acidity potentially produced by sulfide
    oxidation. Subtracting capacities of 150 and 194 from potentials of 81 and 448
    gave net values of −69 and +254 mol H⁺ per tonne. Positive potential describes
    possible acid generation if the sulfidic material oxidizes. The separate dune
    profile included a 2–7 cm sandy clay loam with jarosite and orange mottles and
    field pH 3.5. That pH belongs to the dune, whereas the reported KCl pH values
    of 7.5 belong to shoreline samples.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: wubin-lakeshore-soil-sulfide-and-acid-potential
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lakeshore soil record lacks depth-specific evidence distinguishing actual
    acidity from potential acidity stored in sulfides
  description: The soil survey distinguished a shoreline profile, a lake-margin dune
    and the lake bed. The shoreline profile had a shallow water table around 15 cm.
    The 1–5 cm shoreline interval was a pale, sticky silt gel. The 5–15 cm interval
    was black, sulfidic silt containing organic fibers and gypsum crystals. Chromium-reducible
    sulfur rose from 0.130% at 1–5 cm to 0.719% at 5–15 cm. These are measurements
    on adjacent layers of one profile. The upper and lower layers had acid-neutralising
    capacities of 150 and 194 mol H⁺ per tonne, respectively. In both, the authors
    reported KCl pH 7.5 and total actual acidity of 0.0 mol H⁺ per tonne. Calculated
    acid generation potentials were 81 and 448 mol H⁺ per tonne at 1–5 and 5–15 cm,
    respectively. The calculation includes acidity potentially produced by sulfide
    oxidation. Subtracting capacities of 150 and 194 from potentials of 81 and 448
    gave net values of −69 and +254 mol H⁺ per tonne. Positive potential describes
    possible acid generation if the sulfidic material oxidizes. The separate dune
    profile included a 2–7 cm sandy clay loam with jarosite and orange mottles and
    field pH 3.5. That pH belongs to the dune, whereas the reported KCl pH values
    of 7.5 belong to shoreline samples.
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
  - E8
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add shoreline soil measurements and show how the authors calculated
    net acid generation potential for adjacent layers.
  finding_ids:
  - F1
  acceptance_checks:
  - Read shoreline strata in Table 6-3 and match samples R8NM 5.2 and 5.3 in Table
    6-4.
  - Recalculate both net values as acid generation potential minus neutralising capacity.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
limitations:
- The survey sampled one shoreline profile. The depth comparison is spatial and the
  report does not provide uncertainty for the two layer values.
- Net acid generation potential assumes oxidation of the reduced sulfur. It gives
  no observed acid release rate.
- Field pH in the dune and KCl pH in samples from the shoreline use different methods
  and materials.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T053649Z-daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide
  relationship: follows_up
```
