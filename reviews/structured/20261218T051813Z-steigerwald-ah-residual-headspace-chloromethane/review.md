# Review residual headspace chloromethane above Steigerwald forest Ah soil

- Review: 20261218T051813Z-steigerwald-ah-residual-headspace-chloromethane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:15:47.770572Z
- Finished UTC: 2026-12-18T05:18:13.642745Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 2c expresses the amount detected as a percentage of the initial headspace chloromethane in the amended series. In July 2016 the diamonds decreased from approximately 100% initially to 15% at 5 hours, 6% at 17 hours and 3–4% at 28 hours. These estimates are read from the plotted points. At 17 and 28 hours the inhibited July companion bottles retained approximately 100% of the initial added chloromethane, while bottles with added gas alone retained approximately 6% and 3–4%, respectively. Bottles without added chloromethane gave signals near zero on the plotted scale.

## Scope And Provenance

On 12 July 2016 Chaignaud et al. sampled Ah soil at three locations in the beech-dominated Steigerwald forest, Germany, and pooled the material for laboratory microcosms. Gas chromatography tracked the chloromethane remaining in the headspace. The companion treatments included an inhibited group with added gas and a group without added chloromethane or inhibitor.

Selection: The first of four native temperate forest soil A-horizon studies concerns the explicitly sampled Steigerwald Ah horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7549f303eb1af726c45dc340b8240890c825abbf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Observed Ah headspace time course and inhibitor comparison

graph: concern. Targets: habitatmech:GOLD.673a4b9b7b.

The Figure 2 caption gives a fitted first-order disappearance constant of 2.00 h⁻¹ for the July 2016 Ah series. The 6.93 h⁻¹ value belongs to a separate 2013 sampling at a different initial concentration. The captioned estimates describe the laboratory assays. The July locations contributed to one soil pool. The Methods describe duplicate bottles and subsequently triplicate treatments and controls, leaving the number underlying each point uncertain. No test for an individual time-point comparison, reaction-product measurement or field gas flux is reported for these Ah bottles.

## Findings

### F1: The Ah graph assigns bottle headspace disappearance to a community process and omits a fitted constant with a stated unit

minor / open / confirmed; issue key: steigerwald-ah-residual-headspace-chloromethane.

The physical measurement is the remaining headspace gas. The native predicates imply microbial consumption and miss the actual time-matched contrasts and the captioned unit.

## Recommended Actions And Acceptance Checks

### ACT1

Point the assay and inhibitor relationships to the residual gas percentage; bind the fitted constant to its year and horizon.

- Retain the existing three edges and the three unrelated A-horizon studies.
- Compare July residual percentages and the two control series at the same times.
- Keep fitted laboratory kinetics, products and field flux distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | PMID:29991765; Materials and methods, field sampling and disappearance measurements | supports | On 12 July 2016 Chaignaud et al. sampled Ah soil at three locations in the beech-dominated Steigerwald forest, Germany, and pooled the material for laboratory microcosms. Gas chromatography tracked the chloromethane remaining in the headspace. The companion treatments included an inhibited group with added gas and a group without added chloromethane or inhibitor. The July locations contributed to one soil pool. The Methods describe duplicate bottles and subsequently triplicate treatments and controls, leaving the number underlying each point uncertain. No test for an individual time-point comparison, reaction-product measurement or field gas flux is reported for these Ah bottles. |
| E2 | PMID:29991765; Figure 2c, July 2016 Ah diamonds and controls | supports | Figure 2c expresses the amount detected as a percentage of the initial headspace chloromethane in the amended series. In July 2016 the diamonds decreased from approximately 100% initially to 15% at 5 hours, 6% at 17 hours and 3–4% at 28 hours. These estimates are read from the plotted points. At 17 and 28 hours the inhibited July companion bottles retained approximately 100% of the initial added chloromethane, while bottles with added gas alone retained approximately 6% and 3–4%, respectively. Bottles without added chloromethane gave signals near zero on the plotted scale. |
| E3 | PMID:29991765; Figure 2 caption, separate Ah series | supports | The Figure 2 caption gives a fitted first-order disappearance constant of 2.00 h⁻¹ for the July 2016 Ah series. The 6.93 h⁻¹ value belongs to a separate 2013 sampling at a different initial concentration. The captioned estimates describe the laboratory assays. |

## Limits And Additional Notes

- The July locations contributed to one soil pool. The Methods describe duplicate bottles and subsequently triplicate treatments and controls, leaving the number underlying each point uncertain. No test for an individual time-point comparison, reaction-product measurement or field gas flux is reported for these Ah bottles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T051813Z-steigerwald-ah-residual-headspace-chloromethane
kind: record
repository: CultureBotAI/HabitatMech
title: Review residual headspace chloromethane above Steigerwald forest Ah soil
started_at: '2026-12-18T05:15:47.770572Z'
finished_at: '2026-12-18T05:18:13.642745Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the source PDF, original panel and caption, verified
    three contemporaneous arms, and independently cross-read the pooled field source
    and plotted percentages.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 2c expresses the amount detected as a percentage of the initial headspace
  chloromethane in the amended series. In July 2016 the diamonds decreased from approximately
  100% initially to 15% at 5 hours, 6% at 17 hours and 3–4% at 28 hours. These estimates
  are read from the plotted points. At 17 and 28 hours the inhibited July companion
  bottles retained approximately 100% of the initial added chloromethane, while bottles
  with added gas alone retained approximately 6% and 3–4%, respectively. Bottles without
  added chloromethane gave signals near zero on the plotted scale.
source:
  git_revision: 7549f303eb1af726c45dc340b8240890c825abbf
  state: git_commit
  inputs:
  - path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    sha256: 185dfe73b9f9e45b4ab110c63eea05bb8a88f7e9643edda4b32a7ee027fa5fe5
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: 582cbdac197cdf857aae67593b5e463810385ba220e4a406e66461b0811c787b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T223552Z-oak-ridge-forest-a-horizon-and-dissolved-carbon/review.yaml
    sha256: 7fb8cc33ab2fa85a3f1b8d059fc7469a4750240a13b4e2b98f1c8e6cb3179132
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: On 12 July 2016 Chaignaud et al. sampled Ah soil at three locations
    in the beech-dominated Steigerwald forest, Germany, and pooled the material for
    laboratory microcosms. Gas chromatography tracked the chloromethane remaining
    in the headspace. The companion treatments included an inhibited group with added
    gas and a group without added chloromethane or inhibitor.
  selection: The first of four native temperate forest soil A-horizon studies concerns
    the explicitly sampled Steigerwald Ah horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: primary_source
  reference: PMID:29991765
  locator: Materials and methods, field sampling and disappearance measurements
  summary: On 12 July 2016 Chaignaud et al. sampled Ah soil at three locations in
    the beech-dominated Steigerwald forest, Germany, and pooled the material for laboratory
    microcosms. Gas chromatography tracked the chloromethane remaining in the headspace.
    The companion treatments included an inhibited group with added gas and a group
    without added chloromethane or inhibitor. The July locations contributed to one
    soil pool. The Methods describe duplicate bottles and subsequently triplicate
    treatments and controls, leaving the number underlying each point uncertain. No
    test for an individual time-point comparison, reaction-product measurement or
    field gas flux is reported for these Ah bottles.
  snapshot_sha256: 66deb74956aac28fc0e3768c4c5aebb53f58b9175f111a2bdb443d4f2803ae95
  accessed_at: '2026-12-18T05:18:13.642745Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:29991765
  locator: Figure 2c, July 2016 Ah diamonds and controls
  summary: Figure 2c expresses the amount detected as a percentage of the initial
    headspace chloromethane in the amended series. In July 2016 the diamonds decreased
    from approximately 100% initially to 15% at 5 hours, 6% at 17 hours and 3–4% at
    28 hours. These estimates are read from the plotted points. At 17 and 28 hours
    the inhibited July companion bottles retained approximately 100% of the initial
    added chloromethane, while bottles with added gas alone retained approximately
    6% and 3–4%, respectively. Bottles without added chloromethane gave signals near
    zero on the plotted scale.
  snapshot_sha256: c5cc5de14b3ee4162ba4ca29e0a0002455552b9009d81fa70d7c9f729cdadd00
  accessed_at: '2026-12-18T05:18:13.642745Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:29991765
  locator: Figure 2 caption, separate Ah series
  summary: The Figure 2 caption gives a fitted first-order disappearance constant
    of 2.00 h⁻¹ for the July 2016 Ah series. The 6.93 h⁻¹ value belongs to a separate
    2013 sampling at a different initial concentration. The captioned estimates describe
    the laboratory assays.
  snapshot_sha256: 66deb74956aac28fc0e3768c4c5aebb53f58b9175f111a2bdb443d4f2803ae95
  accessed_at: '2026-12-18T05:18:13.642745Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/steigerwald-ah-residual-headspace-chloromethane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/steigerwald-ah-residual-headspace-chloromethane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/steigerwald-ah-residual-headspace-chloromethane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Observed Ah headspace time course and inhibitor comparison
  outcome: concern
  summary: The Figure 2 caption gives a fitted first-order disappearance constant
    of 2.00 h⁻¹ for the July 2016 Ah series. The 6.93 h⁻¹ value belongs to a separate
    2013 sampling at a different initial concentration. The captioned estimates describe
    the laboratory assays. The July locations contributed to one soil pool. The Methods
    describe duplicate bottles and subsequently triplicate treatments and controls,
    leaving the number underlying each point uncertain. No test for an individual
    time-point comparison, reaction-product measurement or field gas flux is reported
    for these Ah bottles.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: steigerwald-ah-residual-headspace-chloromethane
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The Ah graph assigns bottle headspace disappearance to a community process
    and omits a fitted constant with a stated unit
  description: The physical measurement is the remaining headspace gas. The native
    predicates imply microbial consumption and miss the actual time-matched contrasts
    and the captioned unit.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Point the assay and inhibitor relationships to the residual gas percentage;
    bind the fitted constant to its year and horizon.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the existing three edges and the three unrelated A-horizon studies.
  - Compare July residual percentages and the two control series at the same times.
  - Keep fitted laboratory kinetics, products and field flux distinct.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The July locations contributed to one soil pool. The Methods describe duplicate
  bottles and subsequently triplicate treatments and controls, leaving the number
  underlying each point uncertain. No test for an individual time-point comparison,
  reaction-product measurement or field gas flux is reported for these Ah bottles.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T223552Z-oak-ridge-forest-a-horizon-and-dissolved-carbon
  relationship: Preserves the earlier Oak Ridge dissolved carbon study and the Chippewa
    and Allegheny comparisons.
```
