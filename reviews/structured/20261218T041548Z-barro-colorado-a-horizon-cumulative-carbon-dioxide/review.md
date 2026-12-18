# Review gas measurements and cumulative carbon production in Barro Colorado forest A-horizon soil

- Review: 20261218T041548Z-barro-colorado-a-horizon-cumulative-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:13:42.758835Z
- Finished UTC: 2026-12-18T04:15:48.186752Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Linear interpolation between sampled rates and summation of daily amounts yielded cumulative CO₂-C at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg C per g oven-dry soil for forest 0–5 and 5–10 cm, respectively. Per gram initial soil C, the corresponding amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages of initial total C they are 2.6 ± 0.8% and 2.0 ± 1.0%. Both forest A strata share lowercase a in each of the three cumulative columns, so the reported within-forest tests do not distinguish those two layers. Initial total soil C itself differed between depths, at 44.7 ± 14.1 and 23.5 ± 4.7 g C per kg soil (lowercase a and b). The two depths came from the same field profiles and were not randomly assigned.

## Scope And Provenance

Schwendenmann and Pendall collected two distinct mineral A-horizon layers, 0–5 and 5–10 cm, from each of three slope-position profiles in a tropical moist forest on Barro Colorado Island in January 2004. They incubated duplicate aliquots of each profile and depth after root removal. Table 1 reports means and standard deviations across the three profiles.

Selection: The first of four graphs on the tropical forest A horizon covers two layers of root-removed A-horizon soil from three slope positions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d4a9ebcfbacdf69272565c48c4d93faddb59c333.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |

## Scientific And Domain Assessments

### Measured carbon production rates and three denominators for integrated topsoil carbon

graph: concern. Targets: habitatmech:GOLD.160a1f9808.

The authors measured CO₂ in bottle headspace repeatedly over 180 days. In Figure 1, the first forest 0–5 cm and 5–10 cm markers are approximately 1.33 and 1.15 mg CO₂-C g⁻¹ initial soil C d⁻¹, respectively. These are readings from the filled square and triangle. The figure gives one standard deviation for three profiles. It gives no test of those specific early rates. Linear interpolation between sampled rates and summation of daily amounts yielded cumulative CO₂-C at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg C per g oven-dry soil for forest 0–5 and 5–10 cm, respectively. Per gram initial soil C, the corresponding amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages of initial total C they are 2.6 ± 0.8% and 2.0 ± 1.0%. Blank jars and removal of roots did not partition the soil CO₂ signal between microbial and abiotic sources. Separate analyses of respired-carbon isotopes used only the upper 0–5 cm layer. The published erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools.

## Findings

### F1: The graph treats an integrated bulk gas measurement as chemical production by an identified community process

minor / open / confirmed; issue key: barro-colorado-a-horizon-cumulative-carbon-dioxide.

The original measured gas concentration, derived production rates and integrated them across the incubation. The graph instead assigns the gas to community mineralization and represents the cumulative carbon measurement as a chemical entity.

## Recommended Actions And Acceptance Checks

### ACT1

Connect the measured CO₂-C production rate to its 180-day cumulative estimate, retaining all three reported denominators and their within-forest comparison letters.

- Preserve the two sampled forest A layers, triplicate field profiles and duplicate aliquots.
- Distinguish the time-series rates and their integrated amount from the fitted carbon pools.
- Preserve the other three studies and earlier native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1007/s00374-008-0294-2; Materials and methods, Incubation experiment | supports | Schwendenmann and Pendall collected two distinct mineral A-horizon layers, 0–5 and 5–10 cm, from each of three slope-position profiles in a tropical moist forest on Barro Colorado Island in January 2004. They incubated duplicate aliquots of each profile and depth after root removal. Table 1 reports means and standard deviations across the three profiles. |
| E2 | DOI:10.1007/s00374-008-0294-2; Original page 1057, Figure 1, filled square and triangle for forest 0–5 and 5–10 cm, and Table 1, first two forest rows | supports | The authors measured CO₂ in bottle headspace repeatedly over 180 days. In Figure 1, the first forest 0–5 cm and 5–10 cm markers are approximately 1.33 and 1.15 mg CO₂-C g⁻¹ initial soil C d⁻¹, respectively. These are readings from the filled square and triangle. The figure gives one standard deviation for three profiles. It gives no test of those specific early rates. Linear interpolation between sampled rates and summation of daily amounts yielded cumulative CO₂-C at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg C per g oven-dry soil for forest 0–5 and 5–10 cm, respectively. Per gram initial soil C, the corresponding amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages of initial total C they are 2.6 ± 0.8% and 2.0 ± 1.0%. Both forest A strata share lowercase a in each of the three cumulative columns, so the reported within-forest tests do not distinguish those two layers. Initial total soil C itself differed between depths, at 44.7 ± 14.1 and 23.5 ± 4.7 g C per kg soil (lowercase a and b). The two depths came from the same field profiles and were not randomly assigned. |
| E3 | DOI:10.1007/s00374-008-0343-x; Published erratum concerning Equation 2, Soil carbon pool model | supports | Blank jars and removal of roots did not partition the soil CO₂ signal between microbial and abiotic sources. Separate analyses of respired-carbon isotopes used only the upper 0–5 cm layer. The published erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools. |

## Limits And Additional Notes

- Blank jars and removal of roots did not partition the soil CO₂ signal between microbial and abiotic sources. Separate analyses of respired-carbon isotopes used only the upper 0–5 cm layer. The published erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools.
- Both forest A strata share lowercase a in each of the three cumulative columns, so the reported within-forest tests do not distinguish those two layers. Initial total soil C itself differed between depths, at 44.7 ± 14.1 and 23.5 ± 4.7 g C per kg soil (lowercase a and b). The two depths came from the same field profiles and were not randomly assigned.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T041548Z-barro-colorado-a-horizon-cumulative-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review gas measurements and cumulative carbon production in Barro Colorado
  forest A-horizon soil
started_at: '2026-12-18T04:13:42.758835Z'
finished_at: '2026-12-18T04:15:48.186752Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the measured soil horizons and sampling units to the
    original Methods, Figure 1 and Table 1. Independently checked the published erratum
    and the depth-specific comparison letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Linear interpolation between sampled rates and summation of daily amounts
  yielded cumulative CO₂-C at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg
  C per g oven-dry soil for forest 0–5 and 5–10 cm, respectively. Per gram initial
  soil C, the corresponding amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages
  of initial total C they are 2.6 ± 0.8% and 2.0 ± 1.0%. Both forest A strata share
  lowercase a in each of the three cumulative columns, so the reported within-forest
  tests do not distinguish those two layers. Initial total soil C itself differed
  between depths, at 44.7 ± 14.1 and 23.5 ± 4.7 g C per kg soil (lowercase a and b).
  The two depths came from the same field profiles and were not randomly assigned.
source:
  git_revision: d4a9ebcfbacdf69272565c48c4d93faddb59c333
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    sha256: 6e56b94b5fb2b5a6b8f43776a554bf469fc6d723a2e58fa62b3b1b556462ce38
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
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 3ac65a1ef99ec609bfb0c934a84cdf92f81fab5bd32de6d150699f09c39d4df5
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
  - path: reviews/structured/20261217T170237Z-uaupes-tropical-a-horizon-respiration/review.yaml
    sha256: 93c45ee60b0a450fa9ac922fffd71f74a8d1a2f34fb1b90690607780c33b42ce
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.160a1f9808
  label: tropical forest soil A horizon
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Schwendenmann and Pendall collected two distinct mineral A-horizon
    layers, 0–5 and 5–10 cm, from each of three slope-position profiles in a tropical
    moist forest on Barro Colorado Island in January 2004. They incubated duplicate
    aliquots of each profile and depth after root removal. Table 1 reports means and
    standard deviations across the three profiles.
  selection: The first of four graphs on the tropical forest A horizon covers two
    layers of root-removed A-horizon soil from three slope positions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.160a1f9808
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0294-2
  locator: Materials and methods, Incubation experiment
  summary: Schwendenmann and Pendall collected two distinct mineral A-horizon layers,
    0–5 and 5–10 cm, from each of three slope-position profiles in a tropical moist
    forest on Barro Colorado Island in January 2004. They incubated duplicate aliquots
    of each profile and depth after root removal. Table 1 reports means and standard
    deviations across the three profiles.
  snapshot_sha256: 39cf9e10ca36d175c4ef78fd4845b0a0de1777bdc95c4fbdd5b6528896192151
  accessed_at: '2026-12-18T04:15:48.186752Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0294-2
  locator: Original page 1057, Figure 1, filled square and triangle for forest 0–5
    and 5–10 cm, and Table 1, first two forest rows
  summary: The authors measured CO₂ in bottle headspace repeatedly over 180 days.
    In Figure 1, the first forest 0–5 cm and 5–10 cm markers are approximately 1.33
    and 1.15 mg CO₂-C g⁻¹ initial soil C d⁻¹, respectively. These are readings from
    the filled square and triangle. The figure gives one standard deviation for three
    profiles. It gives no test of those specific early rates. Linear interpolation
    between sampled rates and summation of daily amounts yielded cumulative CO₂-C
    at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg C per g oven-dry soil for
    forest 0–5 and 5–10 cm, respectively. Per gram initial soil C, the corresponding
    amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages of initial total C
    they are 2.6 ± 0.8% and 2.0 ± 1.0%. Both forest A strata share lowercase a in
    each of the three cumulative columns, so the reported within-forest tests do not
    distinguish those two layers. Initial total soil C itself differed between depths,
    at 44.7 ± 14.1 and 23.5 ± 4.7 g C per kg soil (lowercase a and b). The two depths
    came from the same field profiles and were not randomly assigned.
  snapshot_sha256: f1855d0ec82e51a2bb0fd2fe5c963a42ff3ec2e59610b2fc0caac110db7b83c5
  accessed_at: '2026-12-18T04:15:48.186752Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0343-x
  locator: Published erratum concerning Equation 2, Soil carbon pool model
  summary: Blank jars and removal of roots did not partition the soil CO₂ signal between
    microbial and abiotic sources. Separate analyses of respired-carbon isotopes used
    only the upper 0–5 cm layer. The published erratum (DOI:10.1007/s00374-008-0343-x)
    corrected Equation 2 for the fitted carbon pools.
  snapshot_sha256: 69292daeb64a176dc601681806aa2266acfbf9851c6cd1fd3dfc9c51b7db8bb3
  accessed_at: '2026-12-18T04:15:48.186752Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/barro-colorado-a-horizon-cumulative-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/barro-colorado-a-horizon-cumulative-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/barro-colorado-a-horizon-cumulative-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Measured carbon production rates and three denominators for integrated topsoil
    carbon
  outcome: concern
  summary: The authors measured CO₂ in bottle headspace repeatedly over 180 days.
    In Figure 1, the first forest 0–5 cm and 5–10 cm markers are approximately 1.33
    and 1.15 mg CO₂-C g⁻¹ initial soil C d⁻¹, respectively. These are readings from
    the filled square and triangle. The figure gives one standard deviation for three
    profiles. It gives no test of those specific early rates. Linear interpolation
    between sampled rates and summation of daily amounts yielded cumulative CO₂-C
    at 180 days. Table 1 gives 1151 ± 479 and 480 ± 196 µg C per g oven-dry soil for
    forest 0–5 and 5–10 cm, respectively. Per gram initial soil C, the corresponding
    amounts are 28.5 ± 14.4 and 21.3 ± 8.5 mg C. As percentages of initial total C
    they are 2.6 ± 0.8% and 2.0 ± 1.0%. Blank jars and removal of roots did not partition
    the soil CO₂ signal between microbial and abiotic sources. Separate analyses of
    respired-carbon isotopes used only the upper 0–5 cm layer. The published erratum
    (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: barro-colorado-a-horizon-cumulative-carbon-dioxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph treats an integrated bulk gas measurement as chemical production
    by an identified community process
  description: The original measured gas concentration, derived production rates and
    integrated them across the incubation. The graph instead assigns the gas to community
    mineralization and represents the cumulative carbon measurement as a chemical
    entity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Connect the measured CO₂-C production rate to its 180-day cumulative
    estimate, retaining all three reported denominators and their within-forest comparison
    letters.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two sampled forest A layers, triplicate field profiles and duplicate
    aliquots.
  - Distinguish the time-series rates and their integrated amount from the fitted
    carbon pools.
  - Preserve the other three studies and earlier native history.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- Blank jars and removal of roots did not partition the soil CO₂ signal between microbial
  and abiotic sources. Separate analyses of respired-carbon isotopes used only the
  upper 0–5 cm layer. The published erratum (DOI:10.1007/s00374-008-0343-x) corrected
  Equation 2 for the fitted carbon pools.
- Both forest A strata share lowercase a in each of the three cumulative columns,
  so the reported within-forest tests do not distinguish those two layers. Initial
  total soil C itself differed between depths, at 44.7 ± 14.1 and 23.5 ± 4.7 g C per
  kg soil (lowercase a and b). The two depths came from the same field profiles and
  were not randomly assigned.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T170237Z-uaupes-tropical-a-horizon-respiration
  relationship: Preserves the independently measured Uaupés A-horizon respiration
    study and the two other previous forest topsoil studies.
```
