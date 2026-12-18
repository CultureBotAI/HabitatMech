# Water removal limits estimated phosphorus release from flooded Upper Klamath marsh cores

- Review: 20261218T134529Z-upper-klamath-marsh-soil-water-removal-and-phosphorus-flux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:44:31.567018Z
- Finished UTC: 2026-12-18T13:45:29.874244Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors obtained positive net soluble reactive phosphorus fluxes after soil drying. The flooded-treatment estimates could be low because phosphorus removed on day 18 was omitted from the final flux calculation.

## Scope And Provenance

Check the existing three-edge Aldous graph for the water volumes, phosphorus accounting and timing of the two reported fluxes from the three never-drained lakeshore marshes.

Selection: The existing notes report two interval rates and null comparisons while omitting phosphorus removed before those measurements and the volume exception for expanded cores.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d38a5cb07d8834d6a623f1a06cb10ce600a6645e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### Water removal, replacement and the interpretation of two soluble reactive phosphorus flux estimates

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

Day-18 standing-water concentrations were 0.025, 0.036 and 0.039 mg SRP/L for the three undrained marshes, each from one pooled sample. Half the Hank’s Marsh cores expanded and took 100 mL in place of the usual 300 mL. At 24 hours and over the next four days, previously dried cores released 18.10 ± 7.61 and 10.30 ± 3.55 mg SRP m⁻² d⁻¹, respectively (mean ± SE).

## Findings

### F1: The existing flooded-treatment comparisons omit phosphorus removed during conditioning and the exception to the usual refill volume

minor / open / confirmed; issue key: upper-klamath-marsh-soil-water-removal-and-phosphorus-flux.

The existing graph does not tell readers that phosphorus carried off in the day-18 standing water could lower both reported flooded-treatment estimates. Core expansion also limited the volume available in part of one undrained site.

## Recommended Actions And Acceptance Checks

### ACT1

Qualify the three existing Upper Klamath evidence notes with day-18 water removal, site-composite concentrations, refill volumes and the scope of the two final rates.

- Verify the three site-composite concentrations against Table 1, and 100 mL versus 300 mL against the water-balance Methods.
- Retain the three original comparisons, their single citation per edge, the two means with standard errors and the two flooded-treatment null comparisons.
- Retain the Poyang and Okeechobee graphs, all source rows and the original records of prior curation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/wetland_zone.yaml; upper_klamath_undrained_shore_marsh_soil_drying_and_phosphorus_flux | supports | The current three evidence items contain the treatment design and two positive fluxes. |
| E2 | reviews/structured/20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus/review.yaml; Original native Klamath evidence review | supports | The initial review verified the two rates and preserved the distinction between undrained and restored marshes. |
| E3 | DOI:10.1111/j.1526-100X.2005.00043.x; Aldous et al. (2005), pp. 342–344, Table 1 and footnote, P Flux Study, Soil P Fluxes and Figure 1b. | supports | Water had been removed from the flooded arms on day 18 and half the Hank’s Marsh cores accepted a smaller refill. Day-18 estimates are concentrations in pooled samples. The published final estimates are interval fluxes. |

## Limits And Additional Notes

- The investigators reported one pooled day-18 concentration per site and no recovered phosphorus mass for that removal.
- Half the Hank’s Marsh cores expanded. The publication does not identify which treatment each expanded core received.
- The final phosphorus estimates concern two separate observation intervals on the same cores, and the authors did not compare them statistically.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T134529Z-upper-klamath-marsh-soil-water-removal-and-phosphorus-flux
kind: record
repository: CultureBotAI/HabitatMech
title: Water removal limits estimated phosphorus release from flooded Upper Klamath
  marsh cores
started_at: '2026-12-18T13:44:31.567018Z'
finished_at: '2026-12-18T13:45:29.874244Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the article and original table against two independent
    readings of the methods, measured rates and their water-balance limitations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors obtained positive net soluble reactive phosphorus fluxes after
  soil drying. The flooded-treatment estimates could be low because phosphorus removed
  on day 18 was omitted from the final flux calculation.
source:
  git_revision: d38a5cb07d8834d6a623f1a06cb10ce600a6645e
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 67a9365c2dbc07b31e3a502e98bfcf00a50be137a2284241ce9f1192c7328cda
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus/review.yaml
    sha256: 9c5f11b9a6043beddf72afcb3dc14417af17a6bc84e82873916dd07bb7441da5
    role: context
  - path: reviews/structured/20261217T004315Z-okeechobee-lakeshore-wetland-soil-tillage/review.yaml
    sha256: 5614818df007d35a9d72834fc840f696358cc4f570aa9be7b14df25b1481ec50
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: Check the existing three-edge Aldous graph for the water volumes, phosphorus
    accounting and timing of the two reported fluxes from the three never-drained
    lakeshore marshes.
  selection: The existing notes report two interval rates and null comparisons while
    omitting phosphorus removed before those measurements and the volume exception
    for expanded cores.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/wetland_zone.yaml
  locator: upper_klamath_undrained_shore_marsh_soil_drying_and_phosphorus_flux
  summary: The current three evidence items contain the treatment design and two positive
    fluxes.
  snapshot_sha256: 8fa2f6589594085e47562f9028a7e2b7a1c3be7d72142aa7c2936393b3f8c766
  accessed_at: '2026-12-18T13:45:29.874244Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus/review.yaml
  locator: Original native Klamath evidence review
  summary: The initial review verified the two rates and preserved the distinction
    between undrained and restored marshes.
  snapshot_sha256: 9c5f11b9a6043beddf72afcb3dc14417af17a6bc84e82873916dd07bb7441da5
  accessed_at: '2026-12-18T13:45:29.874244Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/j.1526-100X.2005.00043.x
  locator: Aldous et al. (2005), pp. 342–344, Table 1 and footnote, P Flux Study,
    Soil P Fluxes and Figure 1b.
  summary: Water had been removed from the flooded arms on day 18 and half the Hank’s
    Marsh cores accepted a smaller refill. Day-18 estimates are concentrations in
    pooled samples. The published final estimates are interval fluxes.
  snapshot_sha256: 592ae0394c8989ea55010f7e59cc37195c23c8c4ebeb4d58669d921e57d2cb91
  accessed_at: '2026-12-18T13:45:29.874244Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/upper-klamath-marsh-soil-water-removal-and-phosphorus-flux/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/upper-klamath-marsh-soil-water-removal-and-phosphorus-flux/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/upper-klamath-marsh-soil-water-removal-and-phosphorus-flux/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water removal, replacement and the interpretation of two soluble reactive
    phosphorus flux estimates
  outcome: supported
  summary: Day-18 standing-water concentrations were 0.025, 0.036 and 0.039 mg SRP/L
    for the three undrained marshes, each from one pooled sample. Half the Hank’s
    Marsh cores expanded and took 100 mL in place of the usual 300 mL. At 24 hours
    and over the next four days, previously dried cores released 18.10 ± 7.61 and
    10.30 ± 3.55 mg SRP m⁻² d⁻¹, respectively (mean ± SE).
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: upper-klamath-marsh-soil-water-removal-and-phosphorus-flux
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The existing flooded-treatment comparisons omit phosphorus removed during
    conditioning and the exception to the usual refill volume
  description: The existing graph does not tell readers that phosphorus carried off
    in the day-18 standing water could lower both reported flooded-treatment estimates.
    Core expansion also limited the volume available in part of one undrained site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Qualify the three existing Upper Klamath evidence notes with day-18
    water removal, site-composite concentrations, refill volumes and the scope of
    the two final rates.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three site-composite concentrations against Table 1, and 100 mL versus
    300 mL against the water-balance Methods.
  - Retain the three original comparisons, their single citation per edge, the two
    means with standard errors and the two flooded-treatment null comparisons.
  - Retain the Poyang and Okeechobee graphs, all source rows and the original records
    of prior curation.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- The investigators reported one pooled day-18 concentration per site and no recovered
  phosphorus mass for that removal.
- Half the Hank’s Marsh cores expanded. The publication does not identify which treatment
  each expanded core received.
- The final phosphorus estimates concern two separate observation intervals on the
  same cores, and the authors did not compare them statistically.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus
  relationship: This review qualifies the water balance in the original three-edge
    Upper Klamath soil comparison.
```
