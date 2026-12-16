# Drying before reflooding increased phosphorus release from Upper Klamath lakeshore marsh soils

- Review: 20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:22:33.406729Z
- Finished UTC: 2026-12-16T09:24:27.913347Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil cores from three undrained Upper Klamath lakeshore marshes released more soluble reactive phosphorus after drying and reflooding than after remaining moist or flooded. Measurements covered an initial day and a subsequent four-day interval.

## Scope And Provenance

Aldous et al. collected 20 cm soil cores at three randomly selected locations in each of six marshes around Upper Klamath Lake, Oregon. This comparison uses the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath Lake National Wildlife Refuge. The authors report that lake levels there were managed. Within each site, nine cores were randomly allocated to three 53-day water regimes in shaded outdoor enclosures. Cores dried completely, remained saturated without standing water, or stood under 5 cm of water. The dry cores were saturated on day 54 before lake water was added on day 55.

Selection: The three intact lakeside marshes provide directly sampled soil for the existing lakeshore wetland zone record. The restored agricultural soils were analyzed separately and are outside the selected comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Prior drying and short-term phosphorus release from undrained lakeshore marsh soil

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

Aldous et al. collected 20 cm soil cores at three randomly selected locations in each of six marshes around Upper Klamath Lake, Oregon. This comparison uses the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath Lake National Wildlife Refuge. The authors report that lake levels there were managed. Within each site, nine cores were randomly allocated to three 53-day water regimes in shaded outdoor enclosures. Cores dried completely, remained saturated without standing water, or stood under 5 cm of water. The dry cores were saturated on day 54 before lake water was added on day 55. Figure 1b and the soil phosphorus flux results on page 344. At 24 hours the previously dried group had a mean net flux into the overlying water of 18.10 ± 7.61 mg soluble reactive phosphorus per square metre per day (mean ± SE). Flux in the moist and continuously flooded groups did not differ significantly from zero. The authors report greater release after drying across the two measurement intervals. After replacing the water used for the first measurement, the authors measured a separate four-day interval. Previously dried cores averaged 10.30 ± 3.55 mg soluble reactive phosphorus per square metre per day (mean ± SE). Again, flux in the moist and continuously flooded groups did not differ significantly from zero. The two intervals used the same cores and differed in length. The authors did not test a time contrast. The fluxes were estimated from changes in the overlying water after reflooding. The experiment did not identify a particular microbial or mineral mechanism or estimate whole-lake phosphorus loading.

## Findings

### F1: The Klamath marsh-core study measures a phosphorus response to prior soil drying

minor / open / confirmed; issue key: upper-klamath-lakeshore-soil-phosphorus.

Aldous et al. collected 20 cm soil cores at three randomly selected locations in each of six marshes around Upper Klamath Lake, Oregon. This comparison uses the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath Lake National Wildlife Refuge. The authors report that lake levels there were managed. Within each site, nine cores were randomly allocated to three 53-day water regimes in shaded outdoor enclosures. Cores dried completely, remained saturated without standing water, or stood under 5 cm of water. The dry cores were saturated on day 54 before lake water was added on day 55. Figure 1b and the soil phosphorus flux results on page 344. At 24 hours the previously dried group had a mean net flux into the overlying water of 18.10 ± 7.61 mg soluble reactive phosphorus per square metre per day (mean ± SE). Flux in the moist and continuously flooded groups did not differ significantly from zero. The authors report greater release after drying across the two measurement intervals. After replacing the water used for the first measurement, the authors measured a separate four-day interval. Previously dried cores averaged 10.30 ± 3.55 mg soluble reactive phosphorus per square metre per day (mean ± SE). Again, flux in the moist and continuously flooded groups did not differ significantly from zero. The two intervals used the same cores and differed in length. The authors did not test a time contrast. The fluxes were estimated from changes in the overlying water after reflooding. The experiment did not identify a particular microbial or mineral mechanism or estimate whole-lake phosphorus loading.

## Recommended Actions And Acceptance Checks

### ACT1

Add the randomized Upper Klamath marsh-soil drying experiment and its two measured phosphorus flux intervals.

- Compare the site descriptions, assignment of cores, water replacement, statistical tests and Figure 1b against the original.
- Verify both flux intervals, preserve the earlier Poyang submergence graph and inspect the regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_zone.yaml; Native identity and source attestation | supports | The three intact lakeside marshes provide directly sampled soil for the existing lakeshore wetland zone record. The restored agricultural soils were analyzed separately and are outside the selected comparison. |
| E2 | https://doi.org/10.1111/j.1526-100X.2005.00043.x; Study sites and Table 1, pp. 342–343; P flux study and statistical analysis, pp. 343–344; results and Figure 1b, p. 344. | supports | The original study identifies which sites were never drained, distinguishes 20 cm experimental cores from 10 cm chemistry cores, and reports means with standard errors for each duration. |

## Limits And Additional Notes

- The two intervals used the same cores and differed in length. The authors did not test a time contrast. The fluxes were estimated from changes in the overlying water after reflooding. The experiment did not identify a particular microbial or mineral mechanism or estimate whole-lake phosphorus loading.
- This graph covers three undrained lakeside marshes. Previously farmed restoration sites showed a different treatment response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Drying before reflooding increased phosphorus release from Upper Klamath lakeshore
  marsh soils
started_at: '2026-12-16T09:22:33.406729Z'
finished_at: '2026-12-16T09:24:27.913347Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original paper against its USGS publication record.
    Verified site history, randomization, timing and the Figure 1b means. Distinguished
    the flux experiment from the separate phosphorus fractionation cores.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil cores from three undrained Upper Klamath lakeshore marshes released
  more soluble reactive phosphorus after drying and reflooding than after remaining
  moist or flooded. Measurements covered an initial day and a subsequent four-day
  interval.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 597fd47a3c7bc3ea53146d58558afc06b842c6fe26ca3979dfa98fb80449c4db
    role: target
  - path: reviews/structured/20261210T220727Z-lakeshore-wetland-soil-applied-submergence/review.yaml
    sha256: 8a0548929902b2cfeff979cbda837f0927d96e10153c15ed5b4055d9194669d9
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
  description: 'Aldous et al. collected 20 cm soil cores at three randomly selected
    locations in each of six marshes around Upper Klamath Lake, Oregon. This comparison
    uses the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath
    Lake National Wildlife Refuge. The authors report that lake levels there were
    managed. Within each site, nine cores were randomly allocated to three 53-day
    water regimes in shaded outdoor enclosures. Cores dried completely, remained saturated
    without standing water, or stood under 5 cm of water. The dry cores were saturated
    on day 54 before lake water was added on day 55.'
  selection: The three intact lakeside marshes provide directly sampled soil for the
    existing lakeshore wetland zone record. The restored agricultural soils were analyzed
    separately and are outside the selected comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_zone.yaml
  locator: Native identity and source attestation
  summary: The three intact lakeside marshes provide directly sampled soil for the
    existing lakeshore wetland zone record. The restored agricultural soils were analyzed
    separately and are outside the selected comparison.
  snapshot_sha256: 597fd47a3c7bc3ea53146d58558afc06b842c6fe26ca3979dfa98fb80449c4db
  accessed_at: '2026-12-16T09:24:27.913347Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1526-100X.2005.00043.x
  locator: Study sites and Table 1, pp. 342–343; P flux study and statistical analysis,
    pp. 343–344; results and Figure 1b, p. 344.
  summary: The original study identifies which sites were never drained, distinguishes
    20 cm experimental cores from 10 cm chemistry cores, and reports means with standard
    errors for each duration.
  snapshot_sha256: 592ae0394c8989ea55010f7e59cc37195c23c8c4ebeb4d58669d921e57d2cb91
  accessed_at: '2026-12-16T09:24:27.913347Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/upper-klamath-lakeshore-soil-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/upper-klamath-lakeshore-soil-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/upper-klamath-lakeshore-soil-phosphorus/projected.tsv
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
  topic: Prior drying and short-term phosphorus release from undrained lakeshore marsh
    soil
  outcome: supported
  summary: 'Aldous et al. collected 20 cm soil cores at three randomly selected locations
    in each of six marshes around Upper Klamath Lake, Oregon. This comparison uses
    the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath Lake
    National Wildlife Refuge. The authors report that lake levels there were managed.
    Within each site, nine cores were randomly allocated to three 53-day water regimes
    in shaded outdoor enclosures. Cores dried completely, remained saturated without
    standing water, or stood under 5 cm of water. The dry cores were saturated on
    day 54 before lake water was added on day 55. Figure 1b and the soil phosphorus
    flux results on page 344. At 24 hours the previously dried group had a mean net
    flux into the overlying water of 18.10 ± 7.61 mg soluble reactive phosphorus per
    square metre per day (mean ± SE). Flux in the moist and continuously flooded groups
    did not differ significantly from zero. The authors report greater release after
    drying across the two measurement intervals. After replacing the water used for
    the first measurement, the authors measured a separate four-day interval. Previously
    dried cores averaged 10.30 ± 3.55 mg soluble reactive phosphorus per square metre
    per day (mean ± SE). Again, flux in the moist and continuously flooded groups
    did not differ significantly from zero. The two intervals used the same cores
    and differed in length. The authors did not test a time contrast. The fluxes were
    estimated from changes in the overlying water after reflooding. The experiment
    did not identify a particular microbial or mineral mechanism or estimate whole-lake
    phosphorus loading.'
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: upper-klamath-lakeshore-soil-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Klamath marsh-core study measures a phosphorus response to prior soil
    drying
  description: 'Aldous et al. collected 20 cm soil cores at three randomly selected
    locations in each of six marshes around Upper Klamath Lake, Oregon. This comparison
    uses the three never-drained marshes: Hank’s Marsh, Squaw Point and Upper Klamath
    Lake National Wildlife Refuge. The authors report that lake levels there were
    managed. Within each site, nine cores were randomly allocated to three 53-day
    water regimes in shaded outdoor enclosures. Cores dried completely, remained saturated
    without standing water, or stood under 5 cm of water. The dry cores were saturated
    on day 54 before lake water was added on day 55. Figure 1b and the soil phosphorus
    flux results on page 344. At 24 hours the previously dried group had a mean net
    flux into the overlying water of 18.10 ± 7.61 mg soluble reactive phosphorus per
    square metre per day (mean ± SE). Flux in the moist and continuously flooded groups
    did not differ significantly from zero. The authors report greater release after
    drying across the two measurement intervals. After replacing the water used for
    the first measurement, the authors measured a separate four-day interval. Previously
    dried cores averaged 10.30 ± 3.55 mg soluble reactive phosphorus per square metre
    per day (mean ± SE). Again, flux in the moist and continuously flooded groups
    did not differ significantly from zero. The two intervals used the same cores
    and differed in length. The authors did not test a time contrast. The fluxes were
    estimated from changes in the overlying water after reflooding. The experiment
    did not identify a particular microbial or mineral mechanism or estimate whole-lake
    phosphorus loading.'
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the randomized Upper Klamath marsh-soil drying experiment and its
    two measured phosphorus flux intervals.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the site descriptions, assignment of cores, water replacement, statistical
    tests and Figure 1b against the original.
  - Verify both flux intervals, preserve the earlier Poyang submergence graph and
    inspect the regenerated record.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- The two intervals used the same cores and differed in length. The authors did not
  test a time contrast. The fluxes were estimated from changes in the overlying water
  after reflooding. The experiment did not identify a particular microbial or mineral
  mechanism or estimate whole-lake phosphorus loading.
- This graph covers three undrained lakeside marshes. Previously farmed restoration
  sites showed a different treatment response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T220727Z-lakeshore-wetland-soil-applied-submergence
  relationship: The earlier resolved review covered ammonium and nitrate pools in
    Poyang Lake wetland mesocosms. This independent study measures phosphorus moving
    from intact marsh soil to refill water.
```
