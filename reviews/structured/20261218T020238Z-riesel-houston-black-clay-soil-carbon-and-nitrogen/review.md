# Review matched grass-litter, moisture and drying contrasts in Riesel clay soil

- Review: 20261218T020238Z-riesel-houston-black-clay-soil-carbon-and-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:54:45.687352Z
- Finished UTC: 2026-12-18T02:02:38.280683Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing carbon node omits its carbon mass and duration. The article also reports a moisture-specific reversal in the litter contrast for extractable nitrogen that the two-edge graph does not represent.

## Scope And Provenance

Jin et al. collected Houston Black Vertisol from 0–15 cm at the USDA-ARS watershed network in Riesel, Texas, in spring 2008. The harvested soil was air-dried, sieved and distributed among incubation vessels. Three vessels per treatment combination entered the experiment. The authors pooled the three litter origins after testing litter quality, yielding nine amended and three unamended vessels per moisture schedule.

Selection: The grassland-clay incubation is the first of five studies on the exact ENVO clay soil owner. The native clay grassland owner records this same laboratory experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 78dd5805ca4d2ee4dfef01efdf6bd598f8a55ada.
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

### Soil mass, time interval and water regime for laboratory carbon and nitrogen measurements

graph: concern. Targets: ENVO:00002262.

The total carbon endpoint is mg CO₂–C per kg dry soil over 112 days. In the Houston Black soil, the net mineral nitrogen contrast for added litter reversed between zero and two dry–rewet events at 35% mean WHC. Its denominator is the initial dry soil mass. The percentage panel uses each matched unamended control as its denominator.

## Findings

### F1: The carbon endpoint lacks its mass basis and the matched nitrogen contrast depends on drying frequency

minor / open / confirmed; issue key: riesel-houston-black-clay-soil-carbon-and-nitrogen.

The clay soil graph expresses accumulated carbon only as higher total CO₂, and its graph omits the signed, moisture-specific nitrogen response despite the paired amended and unamended measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Specify cumulative carbon as CO₂–C per kg dry soil over 112 days and represent matched net mineral nitrogen contrasts across drying schedules.

- Check the Vertisol series and distinguish water treatments within amended soil from amended-versus-unamended comparisons.
- Compare the directions of Figure 3b/e with the matched-control percentages in Figure 3h.
- Verify the mass, time and replicate denominators and preserve all four other studies and all prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1016/j.soilbio.2012.11.024; Methods §§2.1–2.4 and Results §§3.2–3.3 | supports | Jin et al. collected Houston Black Vertisol from 0–15 cm at the USDA-ARS watershed network in Riesel, Texas, in spring 2008. The harvested soil was air-dried, sieved and distributed among incubation vessels. Three vessels per treatment combination entered the experiment. The authors pooled the three litter origins after testing litter quality, yielding nine amended and three unamended vessels per moisture schedule. |
| E2 | https://doi.org/10.1016/j.soilbio.2012.11.024; Figure 2a–c, Vertisol squares in the litter-amended panels | supports | Section 3.2 reports that litter increased cumulative CO₂–C compared with no litter at matched moisture and drying frequency. Figure 2a–c plots the amended arms only. At four dry–rewet events, Houston Black means were approximately 6,200 and 9,250 mg CO₂–C per kg dry soil over 112 days at 35% and 50% mean water-holding capacity, respectively. Those two numbers compare moisture in litter-amended soil. The reported four-way interaction covers all three soils (F₁₆,₄₈₀ = 2.40, P = 0.002). The carbon sources were not independently traced. |
| E3 | https://doi.org/10.1016/j.soilbio.2012.11.024; Figure 3b,e,h, Vertisol squares at 35% WHC | supports | At 35% mean water-holding capacity, unamended and litter-amended Houston Black soils accumulated approximately 112 and 85 mg inorganic N per kg dry soil with zero dry–rewet events, and 78 and 86 mg N per kg with two events. In Figure 3h the litter contrasts are approximately −24% and +10% of the matched unamended value. Means and standard errors are plotted for three controls and nine amended vessels per schedule. The soil × litter (P = 0.043) and moisture × litter (P = 0.004) tests span the experiment. The paper gives no separate pairwise inference for the plotted Houston Black means. |

## Limits And Additional Notes

- All three litter origins were pooled. The carbon figure displays only amended vessels, and its moisture contrasts cannot quantify the litter effect.
- The authors report no separate P values for the individual Houston Black treatment pairs. The carbon sources and gross N transformations were not independently partitioned.
- The principal branch additionally resolves an independent finding about the Swedish field traffic study. Its two review files are preserved at placement and independently verified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T020238Z-riesel-houston-black-clay-soil-carbon-and-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Review matched grass-litter, moisture and drying contrasts in Riesel clay soil
started_at: '2026-12-18T01:54:45.687352Z'
finished_at: '2026-12-18T02:02:38.280683Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original study and the publisher’s Figures 2–3 and
    compared the Vertisol symbols against the existing graph. A second reader independently
    checked the soil-specific panel assignments, pooling, units and interaction tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing carbon node omits its carbon mass and duration. The article
  also reports a moisture-specific reversal in the litter contrast for extractable
  nitrogen that the two-edge graph does not represent.
source:
  git_revision: 78dd5805ca4d2ee4dfef01efdf6bd598f8a55ada
  state: git_commit
  inputs:
  - path: curation/causal_graphs/clay_soil.yaml
    sha256: 4fa4afbe470b986e2aa0211df34dc22477132bfbb009395fcbb81709d51d7f06
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: b642e192fc378be640f3297d2ed324e5c812fcde022a0cf767ba11da56759544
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T144145Z-clay-litter-co2-response/review.yaml
    sha256: 5eb828067991a62081c8a3e71a33702e586e487b6244b28314accf2f1562cf07
    role: context
  - path: reviews/structured/20261218T010545Z-riesel-houston-black-clay-seasonal-moisture/review.yaml
    sha256: 2627f48ef21474a0520bdb856f59b9483fcd6cd35f8869c4b438e761e5fa08a4
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Jin et al. collected Houston Black Vertisol from 0–15 cm at the USDA-ARS
    watershed network in Riesel, Texas, in spring 2008. The harvested soil was air-dried,
    sieved and distributed among incubation vessels. Three vessels per treatment combination
    entered the experiment. The authors pooled the three litter origins after testing
    litter quality, yielding nine amended and three unamended vessels per moisture
    schedule.
  selection: The grassland-clay incubation is the first of five studies on the exact
    ENVO clay soil owner. The native clay grassland owner records this same laboratory
    experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.11.024
  locator: Methods §§2.1–2.4 and Results §§3.2–3.3
  summary: Jin et al. collected Houston Black Vertisol from 0–15 cm at the USDA-ARS
    watershed network in Riesel, Texas, in spring 2008. The harvested soil was air-dried,
    sieved and distributed among incubation vessels. Three vessels per treatment combination
    entered the experiment. The authors pooled the three litter origins after testing
    litter quality, yielding nine amended and three unamended vessels per moisture
    schedule.
  snapshot_sha256: 8f85bb312935a7df6c82d7d7358c51111dc41bd5c55a21c865d7b272bb35bf87
  accessed_at: '2026-12-18T02:02:38.280683Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.11.024
  locator: Figure 2a–c, Vertisol squares in the litter-amended panels
  summary: Section 3.2 reports that litter increased cumulative CO₂–C compared with
    no litter at matched moisture and drying frequency. Figure 2a–c plots the amended
    arms only. At four dry–rewet events, Houston Black means were approximately 6,200
    and 9,250 mg CO₂–C per kg dry soil over 112 days at 35% and 50% mean water-holding
    capacity, respectively. Those two numbers compare moisture in litter-amended soil.
    The reported four-way interaction covers all three soils (F₁₆,₄₈₀ = 2.40, P =
    0.002). The carbon sources were not independently traced.
  snapshot_sha256: c664171276a1c0bc9d95aa8c61736a07f773ff574505c20a11900aa690d9acc0
  accessed_at: '2026-12-18T02:02:38.280683Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.11.024
  locator: Figure 3b,e,h, Vertisol squares at 35% WHC
  summary: At 35% mean water-holding capacity, unamended and litter-amended Houston
    Black soils accumulated approximately 112 and 85 mg inorganic N per kg dry soil
    with zero dry–rewet events, and 78 and 86 mg N per kg with two events. In Figure
    3h the litter contrasts are approximately −24% and +10% of the matched unamended
    value. Means and standard errors are plotted for three controls and nine amended
    vessels per schedule. The soil × litter (P = 0.043) and moisture × litter (P =
    0.004) tests span the experiment. The paper gives no separate pairwise inference
    for the plotted Houston Black means.
  snapshot_sha256: d6c53ad7b93b33252870cf3d545db615631b4424234d06702e71dde266819c94
  accessed_at: '2026-12-18T02:02:38.280683Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/riesel-houston-black-clay-soil-carbon-and-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/riesel-houston-black-clay-soil-carbon-and-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/riesel-houston-black-clay-soil-carbon-and-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Soil mass, time interval and water regime for laboratory carbon and nitrogen
    measurements
  outcome: concern
  summary: The total carbon endpoint is mg CO₂–C per kg dry soil over 112 days. In
    the Houston Black soil, the net mineral nitrogen contrast for added litter reversed
    between zero and two dry–rewet events at 35% mean WHC. Its denominator is the
    initial dry soil mass. The percentage panel uses each matched unamended control
    as its denominator.
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: riesel-houston-black-clay-soil-carbon-and-nitrogen
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The carbon endpoint lacks its mass basis and the matched nitrogen contrast
    depends on drying frequency
  description: The clay soil graph expresses accumulated carbon only as higher total
    CO₂, and its graph omits the signed, moisture-specific nitrogen response despite
    the paired amended and unamended measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Specify cumulative carbon as CO₂–C per kg dry soil over 112 days and
    represent matched net mineral nitrogen contrasts across drying schedules.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the Vertisol series and distinguish water treatments within amended soil
    from amended-versus-unamended comparisons.
  - Compare the directions of Figure 3b/e with the matched-control percentages in
    Figure 3h.
  - Verify the mass, time and replicate denominators and preserve all four other studies
    and all prior history.
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
limitations:
- All three litter origins were pooled. The carbon figure displays only amended vessels,
  and its moisture contrasts cannot quantify the litter effect.
- The authors report no separate P values for the individual Houston Black treatment
  pairs. The carbon sources and gross N transformations were not independently partitioned.
- The principal branch additionally resolves an independent finding about the Swedish
  field traffic study. Its two review files are preserved at placement and independently
  verified.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T144145Z-clay-litter-co2-response
  relationship: Adds quantitative clay-soil outcomes to the original study while retaining
    its field-source limit.
```
