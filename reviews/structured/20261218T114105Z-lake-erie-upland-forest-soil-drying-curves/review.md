# Air-drying and water retention in three Lake Erie upland forest soils

- Review: 20261218T114105Z-lake-erie-upland-forest-soil-drying-curves
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:39:15.617011Z
- Finished UTC: 2026-12-18T11:41:05.464293Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In soil from three mapped Lake Erie upland forests, controlled air-drying lowered volumetric water content as measured suction rose. Crane Creek soil held the most water of the three at the readings near 1, 10 and 20 kPa. The observations characterize the drying curves of sampled soils.

## Scope And Provenance

Patel et al. designated the forested upland end of each of three Lake Erie transects in Ohio: Crane Creek, Old Woman Creek and Portage River. These soils were sampled in December 2021. The field design separated healthy upland forest with relatively deep water tables from transitional forest and marsh.

Selection: The native GOLD leaf names lakeshore upland soil without a counted source specimen. Patel and colleagues explicitly identify separate upland forest zones at all three sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c83db2ae0e4604a11c4d60d97826e7606c186dce.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |

## Scientific And Domain Assessments

### Water content and suction measured during air-drying of intact soil

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

The researchers saturated intact soil cores and let them air-dry at room temperature, recording weight and tension with the HYPROP apparatus. Separate dry-end readings used a WP4C sensor. Their archive distinguishes measured water-potential magnitudes (kpa_eval) from fitted values (kpa_fit). As drying progressed between the measured points nearest 1 and 10 kPa suction, volumetric water content fell from 42.83% to 36.75% at Crane Creek, 30.61% to 24.34% at Old Woman Creek and 33.70% to 27.16% at Portage River. The suction magnitudes at those two observations were 1.03 and 9.89 kPa at Crane Creek, 1.04 and 10.16 kPa at Old Woman Creek, and 1.04 and 10.07 kPa at Portage River. At the measured points nearest 20 kPa the corresponding water contents were 34.37% at 20.18 kPa, 22.43% at 19.45 kPa and 25.63% at 18.97 kPa.

## Findings

### F1: The Lake Erie upland forest soil drying response is missing from the lakeshore upland soil record

minor / open / confirmed; issue key: lake-erie-upland-forest-soil-drying-curves.

In soil from three mapped Lake Erie upland forests, controlled air-drying lowered volumetric water content as measured suction rose. Crane Creek soil held the most water of the three at the readings near 1, 10 and 20 kPa. The observations characterize the drying curves of sampled soils.

## Recommended Actions And Acceptance Checks

### ACT1

Append the laboratory drying response from mapped Ohio upland forest soils.

- Match all moisture and suction pairs to measured columns at the three upland positions.
- Preserve the four existing graphs and their original evidence qualifications.
- Verify the native overlay and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/upland_zone.yaml; native GOLD attestation and four earlier graphs | supports | The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft upslope of a wooded buffer provide partial geographic evidence for their respective examples. At Geneva, applied water increased water content at one probe, from 18.77% to 40.71% at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments lack new evidence independently delineating an upland boundary at those sites. |
| E2 | DOI:10.1029/2025JG008978; Patel et al. §§2.1.1, 2.2 and 2.3, Figure 1b and Appendix A2, physical analyses of intact soil | supports | Patel et al. designated the forested upland end of each of three Lake Erie transects in Ohio: Crane Creek, Old Woman Creek and Portage River. These soils were sampled in December 2021. The field design separated healthy upland forest with relatively deep water tables from transitional forest and marsh. The researchers saturated intact soil cores and let them air-dry at room temperature, recording weight and tension with the HYPROP apparatus. Separate dry-end readings used a WP4C sensor. Their archive distinguishes measured water-potential magnitudes (kpa_eval) from fitted values (kpa_fit). |
| E3 | DOI:10.15485/2583150; physics-water_retention_curve_data.csv: Erie, upland, CRC/OWC/PTR, nonmissing kpa_eval; corresponding volumetric water percent | supports | As drying progressed between the measured points nearest 1 and 10 kPa suction, volumetric water content fell from 42.83% to 36.75% at Crane Creek, 30.61% to 24.34% at Old Woman Creek and 33.70% to 27.16% at Portage River. The suction magnitudes at those two observations were 1.03 and 9.89 kPa at Crane Creek, 1.04 and 10.16 kPa at Old Woman Creek, and 1.04 and 10.07 kPa at Portage River. At the measured points nearest 20 kPa the corresponding water contents were 34.37% at 20.18 kPa, 22.43% at 19.45 kPa and 25.63% at 18.97 kPa. |
| E4 | DOI:10.15485/2583150; physics-water_retention_curve_data_dd.csv: experimental water-content and water-potential definitions | supports | The repository provides 89, 103 and 102 measured points in the Crane Creek, Old Woman Creek and Portage River curves. Its retention table gives no core identifiers or count of independent cores. The 8–9 locations per transect zone describe the wider field collection. These laboratory measurements cannot establish a site-level texture effect or seasonal field drying rate. The Old Woman Creek upland table contains an anomalous −1.06% water content at 879.02 kPa. The reported contrasts use positive water contents in the approximately 1–20 kPa range. Relative wetness at comparable suction is a descriptive site comparison. |
| E5 | reviews/structured/20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil/review.yaml; Tuktoyaktuk habitat and study review | supports | The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft upslope of a wooded buffer provide partial geographic evidence for their respective examples. At Geneva, applied water increased water content at one probe, from 18.77% to 40.71% at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments lack new evidence independently delineating an upland boundary at those sites. |

## Limits And Additional Notes

- The repository provides 89, 103 and 102 measured points in the Crane Creek, Old Woman Creek and Portage River curves. Its retention table gives no core identifiers or count of independent cores. The 8–9 locations per transect zone describe the wider field collection. These laboratory measurements cannot establish a site-level texture effect or seasonal field drying rate.
- The Old Woman Creek upland table contains an anomalous −1.06% water content at 879.02 kPa. The reported contrasts use positive water contents in the approximately 1–20 kPa range. Relative wetness at comparable suction is a descriptive site comparison.
- The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft upslope of a wooded buffer provide partial geographic evidence for their respective examples. At Geneva, applied water increased water content at one probe, from 18.77% to 40.71% at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments lack new evidence independently delineating an upland boundary at those sites.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T114105Z-lake-erie-upland-forest-soil-drying-curves
kind: record
repository: CultureBotAI/HabitatMech
title: Air-drying and water retention in three Lake Erie upland forest soils
started_at: '2026-12-18T11:39:15.617011Z'
finished_at: '2026-12-18T11:41:05.464293Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator verified the study methods, transect definitions,
    original archive, and all nine selected measurement pairs. A separate reader independently
    checked the six observations nearest 1 and 10 kPa.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In soil from three mapped Lake Erie upland forests, controlled air-drying
  lowered volumetric water content as measured suction rose. Crane Creek soil held
  the most water of the three at the readings near 1, 10 and 20 kPa. The observations
  characterize the drying curves of sampled soils.
source:
  git_revision: c83db2ae0e4604a11c4d60d97826e7606c186dce
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: 1f4029fc96945435b04817428b177064c7391eb3c215262e0d02abe882d86397
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil/review.yaml
    sha256: 3d802f3613cca67b20159f663129a5bb6756c88e1a343e2ee72294e59a3bb60f
    role: context
targets:
- target_id: habitatmech:GOLD.16ef0500e1
  label: lakeshore upland zone soil
  path: data/habitats/terrestrial/upland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
scope:
  description: 'Patel et al. designated the forested upland end of each of three Lake
    Erie transects in Ohio: Crane Creek, Old Woman Creek and Portage River. These
    soils were sampled in December 2021. The field design separated healthy upland
    forest with relatively deep water tables from transitional forest and marsh.'
  selection: The native GOLD leaf names lakeshore upland soil without a counted source
    specimen. Patel and colleagues explicitly identify separate upland forest zones
    at all three sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/upland_zone.yaml
  locator: native GOLD attestation and four earlier graphs
  summary: The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft
    upslope of a wooded buffer provide partial geographic evidence for their respective
    examples. At Geneva, applied water increased water content at one probe, from
    18.77% to 40.71% at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments
    lack new evidence independently delineating an upland boundary at those sites.
  snapshot_sha256: 1f4029fc96945435b04817428b177064c7391eb3c215262e0d02abe882d86397
  accessed_at: '2026-12-18T11:41:05.464293Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1029/2025JG008978
  locator: Patel et al. §§2.1.1, 2.2 and 2.3, Figure 1b and Appendix A2, physical
    analyses of intact soil
  summary: 'Patel et al. designated the forested upland end of each of three Lake
    Erie transects in Ohio: Crane Creek, Old Woman Creek and Portage River. These
    soils were sampled in December 2021. The field design separated healthy upland
    forest with relatively deep water tables from transitional forest and marsh. The
    researchers saturated intact soil cores and let them air-dry at room temperature,
    recording weight and tension with the HYPROP apparatus. Separate dry-end readings
    used a WP4C sensor. Their archive distinguishes measured water-potential magnitudes
    (kpa_eval) from fitted values (kpa_fit).'
  snapshot_sha256: 152961385401c913636acda7c0e4efdefb3eff909a706813de9387dfd15deab1
  accessed_at: '2026-12-18T11:41:05.464293Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.15485/2583150
  locator: 'physics-water_retention_curve_data.csv: Erie, upland, CRC/OWC/PTR, nonmissing
    kpa_eval; corresponding volumetric water percent'
  summary: As drying progressed between the measured points nearest 1 and 10 kPa suction,
    volumetric water content fell from 42.83% to 36.75% at Crane Creek, 30.61% to
    24.34% at Old Woman Creek and 33.70% to 27.16% at Portage River. The suction magnitudes
    at those two observations were 1.03 and 9.89 kPa at Crane Creek, 1.04 and 10.16
    kPa at Old Woman Creek, and 1.04 and 10.07 kPa at Portage River. At the measured
    points nearest 20 kPa the corresponding water contents were 34.37% at 20.18 kPa,
    22.43% at 19.45 kPa and 25.63% at 18.97 kPa.
  snapshot_sha256: 6bc2bf87a5ed4f7ebde1730a12060c4f595d2557eb6f349ae0c4d4b1bf54790d
  accessed_at: '2026-12-18T11:41:05.464293Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.15485/2583150
  locator: 'physics-water_retention_curve_data_dd.csv: experimental water-content
    and water-potential definitions'
  summary: The repository provides 89, 103 and 102 measured points in the Crane Creek,
    Old Woman Creek and Portage River curves. Its retention table gives no core identifiers
    or count of independent cores. The 8–9 locations per transect zone describe the
    wider field collection. These laboratory measurements cannot establish a site-level
    texture effect or seasonal field drying rate. The Old Woman Creek upland table
    contains an anomalous −1.06% water content at 879.02 kPa. The reported contrasts
    use positive water contents in the approximately 1–20 kPa range. Relative wetness
    at comparable suction is a descriptive site comparison.
  snapshot_sha256: 073e7f23968675f66dd2ff1ce5775db7ad8dcba6ff61475d2f74939b380adc99
  accessed_at: '2026-12-18T11:41:05.464293Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil/review.yaml
  locator: Tuktoyaktuk habitat and study review
  summary: The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft
    upslope of a wooded buffer provide partial geographic evidence for their respective
    examples. At Geneva, applied water increased water content at one probe, from
    18.77% to 40.71% at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments
    lack new evidence independently delineating an upland boundary at those sites.
  snapshot_sha256: 3d802f3613cca67b20159f663129a5bb6756c88e1a343e2ee72294e59a3bb60f
  accessed_at: '2026-12-18T11:41:05.464293Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lake-erie-upland-forest-soil-drying-curves/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lake-erie-upland-forest-soil-drying-curves/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lake-erie-upland-forest-soil-drying-curves/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water content and suction measured during air-drying of intact soil
  outcome: supported
  summary: The researchers saturated intact soil cores and let them air-dry at room
    temperature, recording weight and tension with the HYPROP apparatus. Separate
    dry-end readings used a WP4C sensor. Their archive distinguishes measured water-potential
    magnitudes (kpa_eval) from fitted values (kpa_fit). As drying progressed between
    the measured points nearest 1 and 10 kPa suction, volumetric water content fell
    from 42.83% to 36.75% at Crane Creek, 30.61% to 24.34% at Old Woman Creek and
    33.70% to 27.16% at Portage River. The suction magnitudes at those two observations
    were 1.03 and 9.89 kPa at Crane Creek, 1.04 and 10.16 kPa at Old Woman Creek,
    and 1.04 and 10.07 kPa at Portage River. At the measured points nearest 20 kPa
    the corresponding water contents were 34.37% at 20.18 kPa, 22.43% at 19.45 kPa
    and 25.63% at 18.97 kPa.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: lake-erie-upland-forest-soil-drying-curves
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Lake Erie upland forest soil drying response is missing from the lakeshore
    upland soil record
  description: In soil from three mapped Lake Erie upland forests, controlled air-drying
    lowered volumetric water content as measured suction rose. Crane Creek soil held
    the most water of the three at the readings near 1, 10 and 20 kPa. The observations
    characterize the drying curves of sampled soils.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the laboratory drying response from mapped Ohio upland forest
    soils.
  finding_ids:
  - F1
  acceptance_checks:
  - Match all moisture and suction pairs to measured columns at the three upland positions.
  - Preserve the four existing graphs and their original evidence qualifications.
  - Verify the native overlay and regenerated record.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
limitations:
- The repository provides 89, 103 and 102 measured points in the Crane Creek, Old
  Woman Creek and Portage River curves. Its retention table gives no core identifiers
  or count of independent cores. The 8–9 locations per transect zone describe the
  wider field collection. These laboratory measurements cannot establish a site-level
  texture effect or seasonal field drying rate.
- The Old Woman Creek upland table contains an anomalous −1.06% water content at 879.02
  kPa. The reported contrasts use positive water contents in the approximately 1–20
  kPa range. Relative wetness at comparable suction is a descriptive site comparison.
- The Lake Syltran-Kel slope photograph and the Geneva lawn position 25 ft upslope
  of a wooded buffer provide partial geographic evidence for their respective examples.
  At Geneva, applied water increased water content at one probe, from 18.77% to 40.71%
  at 10 cm and from 14.21% to 30.21% at 30 cm. Both experiments lack new evidence
  independently delineating an upland boundary at those sites.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil
  relationship: Adds controlled air-drying to the previously reviewed Arctic field
    observations. The existing Lake Erie 2024 study assayed oxygen in flooded soils.
```
