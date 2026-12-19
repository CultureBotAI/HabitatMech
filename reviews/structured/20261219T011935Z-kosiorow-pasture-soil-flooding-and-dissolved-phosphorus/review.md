# Flooding raised soil-water iron and phosphorus in Polish pasture sods

- Review: 20261219T011935Z-kosiorow-pasture-soil-flooding-and-dissolved-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T01:18:27.906023Z
- Finished UTC: 2026-12-19T01:19:35.099955Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Banach and colleagues followed soil-water iron and soluble reactive phosphorus in intact sods from a grazed floodplain pasture near Kosiorów. Both concentrations rose in the flooded sods and remained low in moist controls. One week after drawdown, both concentrations in the river-water analogue treatment remained above their week-four values.

## Scope And Provenance

Assigned flooding and subsequent drawdown in intact sods from one Kosiorów pasture, with comparison to moist sods.

Selection: The four previous soil graphs cover gas exchange and treading. These observations add manipulated flooding and the resulting directly measured soil-water chemistry.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd0795b2d9220faa8989469e1255086c36ed4fce.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Flooding raised soil-water iron and phosphorus in Polish pasture sods

evidence: supported. Targets: habitatmech:GOLD.b43776b642.

One lightly fertilized, unmown pasture grazed at about one animal per hectare supplied 20 vegetated soil sods. The pasture lay near the Chodelka River in the former Vistula floodplain near Kosiorów, Poland. An adjacent mown hay meadow supplied a separate set of 20 sods. The pasture comparison represents one field site. The investigators randomly distributed the 20 pasture sods among five water treatments in separate containers, four sods per treatment. The moist control had a water table 10 cm below the soil surface. The other treatments flooded the sods for five weeks with artificial water matching river chemistry or containing additional nitrate, sulphate or both. Each porewater measurement pooled two samples collected at 5–10 cm in a sod. Drawdown followed flooding. In the river-water analogue treatment, pasture soil-water iron reached about 230 µmol/L at week 4, 390 µmol/L one week after drawdown (week 6) and 13 µmol/L at week 11. The moist-control means stayed near 10 µmol/L at these visits. Figure 2e shows means and standard errors across four sods per treatment. The reported flooded versus moist test (P &lt; 0.001) applies to the last sampling during inundation. The same pasture treatment reached about 100 µmol/L soluble reactive phosphorus in soil water at week 4 and 135 µmol/L at week 6, then returned near baseline by week 11. The authors report about 1–3 µmol/L in moist controls. Figure 2g shows means and standard errors across four sods per treatment. Across both meadows, the authors report P = 0.10 for the effect of floodwater composition on soil-water soluble reactive phosphorus.

## Findings

### F1: The pasture soil record lacks these measured porewater solute responses to flooding

minor / open / confirmed; issue key: kosiorow-pasture-soil-flooding-and-dissolved-phosphorus.

Banach and colleagues followed soil-water iron and soluble reactive phosphorus in intact sods from a grazed floodplain pasture near Kosiorów. Both concentrations rose in the flooded sods and remained low in moist controls. One week after drawdown, both concentrations in the river-water analogue treatment remained above their week-four values.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured iron and soluble reactive phosphorus time series in pasture porewater under assigned flooding and moist conditions.

- Retain the pasture agricultural soil identity and its four earlier graphs.
- Verify pasture-specific Fe and SRP against Figure 2e and 2g.
- Preserve hydrological phase, porewater sample pooling, repeated visits and statistical scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml; Pasture agricultural soil source, parent and four earlier graphs | supports | The frozen path identifies a soil under pasture on agricultural land. Later triad annotations include pasture soil as the sample medium. |
| E2 | DOI:10.1007/s10533-009-9291-2; Pages 248–250, Site description, Table 1 and Experimental design, pasture and hay meadow field materials | supports | One lightly fertilized, unmown pasture grazed at about one animal per hectare supplied 20 vegetated soil sods. The pasture lay near the Chodelka River in the former Vistula floodplain near Kosiorów, Poland. An adjacent mown hay meadow supplied a separate set of 20 sods. The pasture comparison represents one field site. |
| E3 | DOI:10.1007/s10533-009-9291-2; Pages 250–252, Experimental design, sampling and statistics, Table 2, five assigned exposures and pooled porewater | supports | The investigators randomly distributed the 20 pasture sods among five water treatments in separate containers, four sods per treatment. The moist control had a water table 10 cm below the soil surface. The other treatments flooded the sods for five weeks with artificial water matching river chemistry or containing additional nitrate, sulphate or both. Each porewater measurement pooled two samples collected at 5–10 cm in a sod. Drawdown followed flooding. |
| E4 | DOI:10.1007/s10533-009-9291-2; Pages 252–254, Figure 2e (pasture), iron Results and final-inundation statistical comparison | supports | In the river-water analogue treatment, pasture soil-water iron reached about 230 µmol/L at week 4, 390 µmol/L one week after drawdown (week 6) and 13 µmol/L at week 11. The moist-control means stayed near 10 µmol/L at these visits. Figure 2e shows means and standard errors across four sods per treatment. The reported flooded versus moist test (P &lt; 0.001) applies to the last sampling during inundation. |
| E5 | DOI:10.1007/s10533-009-9291-2; Pages 253–255, Figure 2g (pasture), soluble reactive phosphorus Results and Table 3 soil-water row | supports | The same pasture treatment reached about 100 µmol/L soluble reactive phosphorus in soil water at week 4 and 135 µmol/L at week 6, then returned near baseline by week 11. The authors report about 1–3 µmol/L in moist controls. Figure 2g shows means and standard errors across four sods per treatment. Across both meadows, the authors report P = 0.10 for the effect of floodwater composition on soil-water soluble reactive phosphorus. |

## Limits And Additional Notes

- Each land use has one source meadow. The four separately held sods per treatment are experimental replicates. The two pooled samples within each sod and repeated visits are subsamples.
- The values describe plotted soil-water means (± SEM). Surface water and bulk-soil phosphorus extractions had separate measurements. Neither receiving-river phosphorus loads nor independent effects of iron on phosphorus were tested.
- Floodwater composition was tested across the flooded treatments during inundation. The comparison with moist controls used the final inundation sampling. Table 3 marks the SRP time-by-land-use term with two stars (P &lt; 0.01), while the Results give P &lt; 0.001. Neither supplies a test for an individual week-six pasture point.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T011935Z-kosiorow-pasture-soil-flooding-and-dissolved-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Flooding raised soil-water iron and phosphorus in Polish pasture sods
started_at: '2026-12-19T01:18:27.906023Z'
finished_at: '2026-12-19T01:19:35.099955Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original pasture sampling design and vector figure
    means and checked the separate statistical contrasts. An independent reader verified
    the figure symbols, treatment replication and timing.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Banach and colleagues followed soil-water iron and soluble reactive phosphorus
  in intact sods from a grazed floodplain pasture near Kosiorów. Both concentrations
  rose in the flooded sods and remained low in moist controls. One week after drawdown,
  both concentrations in the river-water analogue treatment remained above their week-four
  values.
source:
  git_revision: dd0795b2d9220faa8989469e1255086c36ed4fce
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 74abbe860f0a045e1f1c2216c1d563c79cd1bdd0a7f873d15f9b4162e03ea8bd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261218T162450Z-tussock-creek-pasture-agricultural-soil-winter-sheep-treading/review.yaml
    sha256: 8b70910d01a0f4ba844047dd46e2c7c684ff22f8ae0e56b037a50eba91a05a39
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: Assigned flooding and subsequent drawdown in intact sods from one Kosiorów
    pasture, with comparison to moist sods.
  selection: The four previous soil graphs cover gas exchange and treading. These
    observations add manipulated flooding and the resulting directly measured soil-water
    chemistry.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  locator: Pasture agricultural soil source, parent and four earlier graphs
  summary: The frozen path identifies a soil under pasture on agricultural land. Later
    triad annotations include pasture soil as the sample medium.
  snapshot_sha256: 74abbe860f0a045e1f1c2216c1d563c79cd1bdd0a7f873d15f9b4162e03ea8bd
  accessed_at: '2026-12-19T01:19:35.099955Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s10533-009-9291-2
  locator: Pages 248–250, Site description, Table 1 and Experimental design, pasture
    and hay meadow field materials
  summary: One lightly fertilized, unmown pasture grazed at about one animal per hectare
    supplied 20 vegetated soil sods. The pasture lay near the Chodelka River in the
    former Vistula floodplain near Kosiorów, Poland. An adjacent mown hay meadow supplied
    a separate set of 20 sods. The pasture comparison represents one field site.
  snapshot_sha256: 60a751bea4ae13ea15d0589ad937213d3347a1ee14848ce76c30adeee5a2d827
  accessed_at: '2026-12-19T01:19:35.099955Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s10533-009-9291-2
  locator: Pages 250–252, Experimental design, sampling and statistics, Table 2, five
    assigned exposures and pooled porewater
  summary: The investigators randomly distributed the 20 pasture sods among five water
    treatments in separate containers, four sods per treatment. The moist control
    had a water table 10 cm below the soil surface. The other treatments flooded the
    sods for five weeks with artificial water matching river chemistry or containing
    additional nitrate, sulphate or both. Each porewater measurement pooled two samples
    collected at 5–10 cm in a sod. Drawdown followed flooding.
  snapshot_sha256: 60a751bea4ae13ea15d0589ad937213d3347a1ee14848ce76c30adeee5a2d827
  accessed_at: '2026-12-19T01:19:35.099955Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s10533-009-9291-2
  locator: Pages 252–254, Figure 2e (pasture), iron Results and final-inundation statistical
    comparison
  summary: In the river-water analogue treatment, pasture soil-water iron reached
    about 230 µmol/L at week 4, 390 µmol/L one week after drawdown (week 6) and 13
    µmol/L at week 11. The moist-control means stayed near 10 µmol/L at these visits.
    Figure 2e shows means and standard errors across four sods per treatment. The
    reported flooded versus moist test (P < 0.001) applies to the last sampling during
    inundation.
  snapshot_sha256: 60a751bea4ae13ea15d0589ad937213d3347a1ee14848ce76c30adeee5a2d827
  accessed_at: '2026-12-19T01:19:35.099955Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1007/s10533-009-9291-2
  locator: Pages 253–255, Figure 2g (pasture), soluble reactive phosphorus Results
    and Table 3 soil-water row
  summary: The same pasture treatment reached about 100 µmol/L soluble reactive phosphorus
    in soil water at week 4 and 135 µmol/L at week 6, then returned near baseline
    by week 11. The authors report about 1–3 µmol/L in moist controls. Figure 2g shows
    means and standard errors across four sods per treatment. Across both meadows,
    the authors report P = 0.10 for the effect of floodwater composition on soil-water
    soluble reactive phosphorus.
  snapshot_sha256: 60a751bea4ae13ea15d0589ad937213d3347a1ee14848ce76c30adeee5a2d827
  accessed_at: '2026-12-19T01:19:35.099955Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/kosiorow-pasture-soil-flooding-and-dissolved-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/kosiorow-pasture-soil-flooding-and-dissolved-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/kosiorow-pasture-soil-flooding-and-dissolved-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Flooding raised soil-water iron and phosphorus in Polish pasture sods
  outcome: supported
  summary: One lightly fertilized, unmown pasture grazed at about one animal per hectare
    supplied 20 vegetated soil sods. The pasture lay near the Chodelka River in the
    former Vistula floodplain near Kosiorów, Poland. An adjacent mown hay meadow supplied
    a separate set of 20 sods. The pasture comparison represents one field site. The
    investigators randomly distributed the 20 pasture sods among five water treatments
    in separate containers, four sods per treatment. The moist control had a water
    table 10 cm below the soil surface. The other treatments flooded the sods for
    five weeks with artificial water matching river chemistry or containing additional
    nitrate, sulphate or both. Each porewater measurement pooled two samples collected
    at 5–10 cm in a sod. Drawdown followed flooding. In the river-water analogue treatment,
    pasture soil-water iron reached about 230 µmol/L at week 4, 390 µmol/L one week
    after drawdown (week 6) and 13 µmol/L at week 11. The moist-control means stayed
    near 10 µmol/L at these visits. Figure 2e shows means and standard errors across
    four sods per treatment. The reported flooded versus moist test (P < 0.001) applies
    to the last sampling during inundation. The same pasture treatment reached about
    100 µmol/L soluble reactive phosphorus in soil water at week 4 and 135 µmol/L
    at week 6, then returned near baseline by week 11. The authors report about 1–3
    µmol/L in moist controls. Figure 2g shows means and standard errors across four
    sods per treatment. Across both meadows, the authors report P = 0.10 for the effect
    of floodwater composition on soil-water soluble reactive phosphorus.
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kosiorow-pasture-soil-flooding-and-dissolved-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pasture soil record lacks these measured porewater solute responses to
    flooding
  description: Banach and colleagues followed soil-water iron and soluble reactive
    phosphorus in intact sods from a grazed floodplain pasture near Kosiorów. Both
    concentrations rose in the flooded sods and remained low in moist controls. One
    week after drawdown, both concentrations in the river-water analogue treatment
    remained above their week-four values.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured iron and soluble reactive phosphorus time series in
    pasture porewater under assigned flooding and moist conditions.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the pasture agricultural soil identity and its four earlier graphs.
  - Verify pasture-specific Fe and SRP against Figure 2e and 2g.
  - Preserve hydrological phase, porewater sample pooling, repeated visits and statistical
    scope.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- Each land use has one source meadow. The four separately held sods per treatment
  are experimental replicates. The two pooled samples within each sod and repeated
  visits are subsamples.
- The values describe plotted soil-water means (± SEM). Surface water and bulk-soil
  phosphorus extractions had separate measurements. Neither receiving-river phosphorus
  loads nor independent effects of iron on phosphorus were tested.
- Floodwater composition was tested across the flooded treatments during inundation.
  The comparison with moist controls used the final inundation sampling. Table 3 marks
  the SRP time-by-land-use term with two stars (P < 0.01), while the Results give
  P < 0.001. Neither supplies a test for an individual week-six pasture point.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T162450Z-tussock-creek-pasture-agricultural-soil-winter-sheep-treading
  relationship: follows_up
```
