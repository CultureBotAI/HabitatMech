# Seasonal wetting and drying along a Houston Black clay transect

- Review: 20261218T010545Z-riesel-houston-black-clay-seasonal-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:04:25.363088Z
- Finished UTC: 2026-12-18T01:05:45.708837Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May 2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local rises and depressions known as gilgai. Laboratory water-content measurements calibrated the corrected resistivity profiles. The upper 0–0.5 m showed the largest seasonal changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed explanation. The study measured resistivity rather than flow through individual cracks. Resistivity-derived moisture declined faster beneath local rises than beneath depressions on the transect. Auger samples on 23 March 2006 supplied an independent moisture check at one high and one low position. The magnitude of the discrepancy between methods varied with location and depth.

## Scope And Provenance

Depth and microrelief differences in apparent soil moisture at a Texas site with shrink–swell clay.

Selection: Soil which is primarily composed of clay.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f4cd93fe852b28ecca45639af33eaf8e4aaaef9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002262 | The native validation passed. |
| overlay | passed | True | ENVO:00002262 | The native validation passed. |
| strict | passed | True | ENVO:00002262 | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal wetting and drying along a Houston Black clay transect

evidence: supported. Targets: ENVO:00002262.

Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May 2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local rises and depressions known as gilgai. Laboratory water-content measurements calibrated the corrected resistivity profiles. The upper 0–0.5 m showed the largest seasonal changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed explanation. The study measured resistivity rather than flow through individual cracks. Resistivity-derived moisture declined faster beneath local rises than beneath depressions on the transect. Auger samples on 23 March 2006 supplied an independent moisture check at one high and one low position. The magnitude of the discrepancy between methods varied with location and depth.

## Findings

### F1: Seasonal wetting and drying along a Houston Black clay transect

minor / open / confirmed; issue key: riesel-houston-black-clay-seasonal-moisture.

Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May 2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local rises and depressions known as gilgai. Laboratory water-content measurements calibrated the corrected resistivity profiles. The upper 0–0.5 m showed the largest seasonal changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed explanation. The study measured resistivity rather than flow through individual cracks. Resistivity-derived moisture declined faster beneath local rises than beneath depressions on the transect. Auger samples on 23 March 2006 supplied an independent moisture check at one high and one low position. The magnitude of the discrepancy between methods varied with location and depth.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_soil.yaml; Native identity and source attestation | supports | Soil which is primarily composed of clay. |
| E2 | https://doi.org/10.2136/vzj2007.0005; Methods, site description and field surveys | supports | Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May 2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local rises and depressions known as gilgai. Laboratory water-content measurements calibrated the corrected resistivity profiles. |
| E3 | https://doi.org/10.2136/vzj2007.0005; Figures 6 and 8, wetting cycles and conclusions | supports | The upper 0–0.5 m showed the largest seasonal changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed explanation. The study measured resistivity rather than flow through individual cracks. |
| E4 | https://doi.org/10.2136/vzj2007.0005; Figures 7–9 and discussion of drying and microrelief | supports | Resistivity-derived moisture declined faster beneath local rises than beneath depressions on the transect. Auger samples on 23 March 2006 supplied an independent moisture check at one high and one low position. The magnitude of the discrepancy between methods varied with location and depth. |
| E5 | https://soilseries.sc.egov.usda.gov/OSD_Docs/H/HOUSTON_BLACK.html; USDA Official Series Description, typical pedon and series textural range | supports | The USDA identifies Houston Black clay as the typical pedon of this smectitic Texas soil series. The reported series range applies to the classification and supplies no site-specific measurement. |

## Limits And Additional Notes

- The 32 surveys are repeated observations of one transect. The auger comparison was made on one day.
- Temperature-corrected and calibrated electrical resistivity provides an indirect moisture estimate. The profiles alone cannot identify a water transport pathway.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T010545Z-riesel-houston-black-clay-seasonal-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal wetting and drying along a Houston Black clay transect
started_at: '2026-12-18T01:04:25.363088Z'
finished_at: '2026-12-18T01:05:45.708837Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native habitat and its source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May
  2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local
  rises and depressions known as gilgai. Laboratory water-content measurements calibrated
  the corrected resistivity profiles. The upper 0–0.5 m showed the largest seasonal
  changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil below
  1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed
  explanation. The study measured resistivity rather than flow through individual
  cracks. Resistivity-derived moisture declined faster beneath local rises than beneath
  depressions on the transect. Auger samples on 23 March 2006 supplied an independent
  moisture check at one high and one low position. The magnitude of the discrepancy
  between methods varied with location and depth.
source:
  git_revision: f4cd93fe852b28ecca45639af33eaf8e4aaaef9b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: 4074e0b7cd6811b32be97972268afa092ff8a72fa4a1c49284cb5f55c81b0afe
    role: target
  - path: reviews/structured/20261217T225715Z-kotkanoja-clay-soil-tillage-and-microbial-communities/review.yaml
    sha256: c9b95c05fb0b30e9c3b4c4e16632e2ccfe10506d0198b74ff4fa50a2b5c535f9
    role: context
targets:
- target_id: ENVO:00002262
  label: clay soil
  path: data/habitats/terrestrial/clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Depth and microrelief differences in apparent soil moisture at a Texas
    site with shrink–swell clay.
  selection: Soil which is primarily composed of clay.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_soil.yaml
  locator: Native identity and source attestation
  summary: Soil which is primarily composed of clay.
  snapshot_sha256: 4074e0b7cd6811b32be97972268afa092ff8a72fa4a1c49284cb5f55c81b0afe
  accessed_at: '2026-12-18T01:05:45.708837Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/vzj2007.0005
  locator: Methods, site description and field surveys
  summary: Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May
    2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local
    rises and depressions known as gilgai. Laboratory water-content measurements calibrated
    the corrected resistivity profiles.
  snapshot_sha256: 8f5de886d274bc54bb3c6b108fd76fe0521e11365660d94ae5354d23ebbb0357
  accessed_at: '2026-12-18T01:05:45.708837Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/vzj2007.0005
  locator: Figures 6 and 8, wetting cycles and conclusions
  summary: The upper 0–0.5 m showed the largest seasonal changes. During wet periods
    the 0.5–1.1 m layer appeared wetter than the soil below 1.1 m in the surveyed
    upper 1.4 m. Water movement through cracks was a proposed explanation. The study
    measured resistivity rather than flow through individual cracks.
  snapshot_sha256: 8f5de886d274bc54bb3c6b108fd76fe0521e11365660d94ae5354d23ebbb0357
  accessed_at: '2026-12-18T01:05:45.708837Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2136/vzj2007.0005
  locator: Figures 7–9 and discussion of drying and microrelief
  summary: Resistivity-derived moisture declined faster beneath local rises than beneath
    depressions on the transect. Auger samples on 23 March 2006 supplied an independent
    moisture check at one high and one low position. The magnitude of the discrepancy
    between methods varied with location and depth.
  snapshot_sha256: 8f5de886d274bc54bb3c6b108fd76fe0521e11365660d94ae5354d23ebbb0357
  accessed_at: '2026-12-18T01:05:45.708837Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://soilseries.sc.egov.usda.gov/OSD_Docs/H/HOUSTON_BLACK.html
  locator: USDA Official Series Description, typical pedon and series textural range
  summary: The USDA identifies Houston Black clay as the typical pedon of this smectitic
    Texas soil series. The reported series range applies to the classification and
    supplies no site-specific measurement.
  snapshot_sha256: c7ab2f7c95b6b3f1aca0b0bd09815fa4071d4dda678698f232282a9cde5b1d91
  accessed_at: '2026-12-18T01:05:45.708837Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/riesel-houston-black-clay-seasonal-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/riesel-houston-black-clay-seasonal-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/riesel-houston-black-clay-seasonal-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal wetting and drying along a Houston Black clay transect
  outcome: supported
  summary: Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from May
    2005 to April 2006. The 32 repeated resistivity profiles crossed two sets of local
    rises and depressions known as gilgai. Laboratory water-content measurements calibrated
    the corrected resistivity profiles. The upper 0–0.5 m showed the largest seasonal
    changes. During wet periods the 0.5–1.1 m layer appeared wetter than the soil
    below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks was a proposed
    explanation. The study measured resistivity rather than flow through individual
    cracks. Resistivity-derived moisture declined faster beneath local rises than
    beneath depressions on the transect. Auger samples on 23 March 2006 supplied an
    independent moisture check at one high and one low position. The magnitude of
    the discrepancy between methods varied with location and depth.
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: riesel-houston-black-clay-seasonal-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Seasonal wetting and drying along a Houston Black clay transect
  description: Amidu and Dunbar followed one 17.5 m transect at Riesel, Texas, from
    May 2005 to April 2006. The 32 repeated resistivity profiles crossed two sets
    of local rises and depressions known as gilgai. Laboratory water-content measurements
    calibrated the corrected resistivity profiles. The upper 0–0.5 m showed the largest
    seasonal changes. During wet periods the 0.5–1.1 m layer appeared wetter than
    the soil below 1.1 m in the surveyed upper 1.4 m. Water movement through cracks
    was a proposed explanation. The study measured resistivity rather than flow through
    individual cracks. Resistivity-derived moisture declined faster beneath local
    rises than beneath depressions on the transect. Auger samples on 23 March 2006
    supplied an independent moisture check at one high and one low position. The magnitude
    of the discrepancy between methods varied with location and depth.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
limitations:
- The 32 surveys are repeated observations of one transect. The auger comparison was
  made on one day.
- Temperature-corrected and calibrated electrical resistivity provides an indirect
  moisture estimate. The profiles alone cannot identify a water transport pathway.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T225715Z-kotkanoja-clay-soil-tillage-and-microbial-communities
  relationship: The existing graphs concern tillage, soil traffic and litter additions.
    The Riesel study measured a separate water-content profile under seasonal rainfall.
```
