# Sulfate reduction through the peat profile of an intertidal Cape Cod salt marsh

- Review: 20261220T015257Z-great-sippewissett-intertidal-peat-sulfate-reduction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T01:46:37.935226Z
- Finished UTC: 2026-12-20T01:52:57.767562Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Radiolabelled sulfate entered reduced sulfur fractions throughout the upper peat. The authors measured a subsurface maximum, compared tracer conversion with sulfate depletion, and estimated annual sulfate reduction for the sampled stand.

## Scope And Provenance

Sulfur tracer transformation in root-bearing peat of the intertidal short-cordgrass stand at Great Sippewissett Salt Marsh.

Selection: The main sampling stand was rooted peat exposed to a tidal water-table cycle. Comparisons from creek bottoms, unvegetated pans and other marshes do not characterize this stand.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 49fffe122f3c6531f19820a4cbeb66901c2dc7ed.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.22385a9b81 | data/habitats/terrestrial/salt_marsh__3c0519d1.yaml | generated | intertidal salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |

## Scientific And Domain Assessments

### How did sulfate reduction vary through rooted intertidal peat, and where did the reduced label accumulate?

evidence: supported. Targets: habitatmech:GOLD.22385a9b81.

Radiolabelled sulfate entered reduced sulfur fractions throughout the upper peat. The authors measured a subsurface maximum, compared tracer conversion with sulfate depletion, and estimated annual sulfate reduction for the sampled stand. The reported pyrite fraction can include refractory organic sulfur.

## Findings

### F1: The intertidal marsh soil record can show measured sulfate conversion in rooted peat

minor / open / confirmed; issue key: great-sippewissett-intertidal-peat-sulfate-reduction.

Radiolabelled sulfate entered reduced sulfur fractions throughout the upper peat. The authors measured a subsurface maximum, compared tracer conversion with sulfate depletion, and estimated annual sulfate reduction for the sampled stand. The reported pyrite fraction can include refractory organic sulfur.

## Recommended Actions And Acceptance Checks

### ACT1

Add the sulfate transformation, measured depth profile, integrated site estimate and reduced-label fate.

- Check the plant stand, tide and sampling interval.
- Distinguish Table 1 summer rates from the depth-integrated seasonal series.
- Verify the direction of the sulfur tracer and operational fraction caveat.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh__3c0519d1.yaml; Native identity and source attestation | supports | The main sampling stand was rooted peat exposed to a tidal water-table cycle. Comparisons from creek bottoms, unvegetated pans and other marshes do not characterize this stand. |
| E2 | https://doi.org/10.4319/lo.1979.24.6.0999; Methods, p. 1000, core series; sulfate infiltration at high and low tide, pp. 1004–1005 | supports | Howarth and Teal sampled root-bearing peat every one to two months in one stand of dwarf Spartina alterniflora at Great Sippewissett Salt Marsh, Cape Cod. They observed a water table usually 2–4 cm below the peat surface at low tide and described infiltration at high tide. The depth and seasonal series refer to this intertidal stand. |
| E3 | https://doi.org/10.4319/lo.1979.24.6.0999; Table 1 and Results, p. 1002, summer radiotracer and sulfate-depletion assays | supports | Sulfur-35 supplied as sulfate appeared in reduced sulfur fractions of incubated peat. Table 1 gives summer sulfate reduction rates of 0.25–6.0 µmol sulfate per cm³ peat per day. An independent estimate from sulfate depletion in sealed, unhomogenized cores was about 1.4 µmol per cm³ per day. These are two assays on marsh material. |
| E4 | https://doi.org/10.4319/lo.1979.24.6.0999; Figure 1 and depth-profile Results, pp. 1002–1003 | supports | The pooled depth profiles in Figure 1 show the highest sulfate reduction rates at approximately 4–18 cm and a sharp decrease below about 22 cm. Rates varied widely at the same depth. Root distribution and organic inputs were proposed explanations for the profile. |
| E5 | https://doi.org/10.4319/lo.1979.24.6.0999; Figure 2, p. 1003, and time integration in Discussion, p. 1008 | supports | Figure 2 integrates the core assays by depth and shows seasonal variation from 1976 to 1978. Integration over time yielded about 75 mol sulfate reduced per square metre per year for the short-grass stand. The value is an estimate derived from sampled dates and depths. |
| E6 | https://doi.org/10.4319/lo.1979.24.6.0999; Discussion of fraction recovery and refractory organic sulfur, p. 1005 | supports | The authors usually recovered at least 70% of the reduced sulfur-35 in the fraction operationally assigned to pyrite; acid-volatile and dissolved sulfides contributed less. The extraction could also retain refractory organic sulfur. Recovery in this fraction cannot distinguish the route of mineral formation. |

## Limits And Additional Notes

- One stand supplied the main time series. The measured range describes summer samples, while the annual estimate integrates samples from multiple seasons.
- A sulfur tracer measures sulfate transformation in these peat incubations. The authors did not directly measure carbon oxidation with a carbon isotope in this experiment.
- The pyrite fraction is operational and can retain a small amount of refractory organic sulfur. The source does not resolve the responsible taxa.
- Depth and seasonal patterns are observational. The proposed effects of plant substrates, temperature and tidal supply were not independently manipulated.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T015257Z-great-sippewissett-intertidal-peat-sulfate-reduction
kind: record
repository: CultureBotAI/HabitatMech
title: Sulfate reduction through the peat profile of an intertidal Cape Cod salt marsh
started_at: '2026-12-20T01:46:37.935226Z'
finished_at: '2026-12-20T01:52:57.767562Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read original Methods, Table 1, Figures 1–2 and interpretation
    of sulfur fractions. Checked the distinct depletion assay, seasonal extrapolation
    and tidal setting.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Radiolabelled sulfate entered reduced sulfur fractions throughout the upper
  peat. The authors measured a subsurface maximum, compared tracer conversion with
  sulfate depletion, and estimated annual sulfate reduction for the sampled stand.
source:
  git_revision: 49fffe122f3c6531f19820a4cbeb66901c2dc7ed
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
    sha256: d92b8134017a0e0350fb31f61dd0d6fa6c67f8576fc53175989a6db06b862718
    role: target
  - path: reviews/structured/20261218T074809Z-noord-friesland-salt-marsh-soil-compaction/review.yaml
    sha256: ed09456db9ed0300d84de6c4894d51cc835c84a880c287a957e50e5bb9f7efce
    role: context
targets:
- target_id: habitatmech:GOLD.22385a9b81
  label: intertidal salt marsh soil
  path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
scope:
  description: Sulfur tracer transformation in root-bearing peat of the intertidal
    short-cordgrass stand at Great Sippewissett Salt Marsh.
  selection: The main sampling stand was rooted peat exposed to a tidal water-table
    cycle. Comparisons from creek bottoms, unvegetated pans and other marshes do not
    characterize this stand.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.22385a9b81
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  locator: Native identity and source attestation
  summary: The main sampling stand was rooted peat exposed to a tidal water-table
    cycle. Comparisons from creek bottoms, unvegetated pans and other marshes do not
    characterize this stand.
  snapshot_sha256: d92b8134017a0e0350fb31f61dd0d6fa6c67f8576fc53175989a6db06b862718
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1979.24.6.0999
  locator: Methods, p. 1000, core series; sulfate infiltration at high and low tide,
    pp. 1004–1005
  summary: Howarth and Teal sampled root-bearing peat every one to two months in one
    stand of dwarf Spartina alterniflora at Great Sippewissett Salt Marsh, Cape Cod.
    They observed a water table usually 2–4 cm below the peat surface at low tide
    and described infiltration at high tide. The depth and seasonal series refer to
    this intertidal stand.
  snapshot_sha256: 2dd1f82f89de2068d702285e71cfd4305e39a557865de41504dde07abd9de18c
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1979.24.6.0999
  locator: Table 1 and Results, p. 1002, summer radiotracer and sulfate-depletion
    assays
  summary: Sulfur-35 supplied as sulfate appeared in reduced sulfur fractions of incubated
    peat. Table 1 gives summer sulfate reduction rates of 0.25–6.0 µmol sulfate per
    cm³ peat per day. An independent estimate from sulfate depletion in sealed, unhomogenized
    cores was about 1.4 µmol per cm³ per day. These are two assays on marsh material.
  snapshot_sha256: 2dd1f82f89de2068d702285e71cfd4305e39a557865de41504dde07abd9de18c
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1979.24.6.0999
  locator: Figure 1 and depth-profile Results, pp. 1002–1003
  summary: The pooled depth profiles in Figure 1 show the highest sulfate reduction
    rates at approximately 4–18 cm and a sharp decrease below about 22 cm. Rates varied
    widely at the same depth. Root distribution and organic inputs were proposed explanations
    for the profile.
  snapshot_sha256: 2dd1f82f89de2068d702285e71cfd4305e39a557865de41504dde07abd9de18c
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1979.24.6.0999
  locator: Figure 2, p. 1003, and time integration in Discussion, p. 1008
  summary: Figure 2 integrates the core assays by depth and shows seasonal variation
    from 1976 to 1978. Integration over time yielded about 75 mol sulfate reduced
    per square metre per year for the short-grass stand. The value is an estimate
    derived from sampled dates and depths.
  snapshot_sha256: 2dd1f82f89de2068d702285e71cfd4305e39a557865de41504dde07abd9de18c
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1979.24.6.0999
  locator: Discussion of fraction recovery and refractory organic sulfur, p. 1005
  summary: The authors usually recovered at least 70% of the reduced sulfur-35 in
    the fraction operationally assigned to pyrite; acid-volatile and dissolved sulfides
    contributed less. The extraction could also retain refractory organic sulfur.
    Recovery in this fraction cannot distinguish the route of mineral formation.
  snapshot_sha256: 2dd1f82f89de2068d702285e71cfd4305e39a557865de41504dde07abd9de18c
  accessed_at: '2026-12-20T01:52:57.767562Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-quebec-thaw-pond-activity/.temp/great-sippewissett-intertidal-peat-sulfate-reduction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-quebec-thaw-pond-activity/.temp/great-sippewissett-intertidal-peat-sulfate-reduction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-quebec-thaw-pond-activity/.temp/great-sippewissett-intertidal-peat-sulfate-reduction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did sulfate reduction vary through rooted intertidal peat, and where
    did the reduced label accumulate?
  outcome: supported
  summary: Radiolabelled sulfate entered reduced sulfur fractions throughout the upper
    peat. The authors measured a subsurface maximum, compared tracer conversion with
    sulfate depletion, and estimated annual sulfate reduction for the sampled stand.
    The reported pyrite fraction can include refractory organic sulfur.
  target_ids:
  - habitatmech:GOLD.22385a9b81
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: great-sippewissett-intertidal-peat-sulfate-reduction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The intertidal marsh soil record can show measured sulfate conversion in
    rooted peat
  description: Radiolabelled sulfate entered reduced sulfur fractions throughout the
    upper peat. The authors measured a subsurface maximum, compared tracer conversion
    with sulfate depletion, and estimated annual sulfate reduction for the sampled
    stand. The reported pyrite fraction can include refractory organic sulfur.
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
  - habitatmech:GOLD.22385a9b81
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the sulfate transformation, measured depth profile, integrated
    site estimate and reduced-label fate.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the plant stand, tide and sampling interval.
  - Distinguish Table 1 summer rates from the depth-integrated seasonal series.
  - Verify the direction of the sulfur tracer and operational fraction caveat.
  target_ids:
  - habitatmech:GOLD.22385a9b81
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
limitations:
- One stand supplied the main time series. The measured range describes summer samples,
  while the annual estimate integrates samples from multiple seasons.
- A sulfur tracer measures sulfate transformation in these peat incubations. The authors
  did not directly measure carbon oxidation with a carbon isotope in this experiment.
- The pyrite fraction is operational and can retain a small amount of refractory organic
  sulfur. The source does not resolve the responsible taxa.
- Depth and seasonal patterns are observational. The proposed effects of plant substrates,
  temperature and tidal supply were not independently manipulated.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T074809Z-noord-friesland-salt-marsh-soil-compaction
  relationship: follows_up
```
