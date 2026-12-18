# Review the direction and denominator of the Woods County soil N₂O ratio

- Review: 20261218T010346Z-woods-county-sandy-soil-nitrous-oxide-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:02:23.555420Z
- Finished UTC: 2026-12-18T01:03:46.832649Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing response edge says the treatment decreases a lower ratio. The measured endpoint is the dimensionless ratio of two potential rates. Its direction belongs in the predicate.

## Scope And Provenance

One Oklahoma sandy-soil laboratory assay at pH 5 and 8.

Selection: The first of four native sandy grassland soil graphs. The loam sites in the same publication have different samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 136762bc8c1518b3b9852327ce0fee49e87fab27.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.71d0a34937 | data/habitats/terrestrial/sandy_grassland_soil.yaml | generated | sandy grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |

## Scientific And Domain Assessments

### Signed response, measured rates and ratio denominator

graph: concern. Targets: habitatmech:GOLD.71d0a34937.

In Figure 2, the Woods County sand has a dimensionless ratio of about 0.19 at plotted pH 5 and 0.073 at pH 8 (orange diamonds). Figure 1 gives approximate N₂O production potentials of 12 and 1.2 ng N g⁻¹ dry soil h⁻¹, respectively. Total denitrification potentials at the same plotted pH values were about 60 and 17 ng N g⁻¹ dry soil h⁻¹. Figure 1 shows means and standard deviations for triplicate laboratory assays of pooled soil.

## Findings

### F1: The response edge encodes the direction again in the name of its endpoint

minor / open / confirmed; issue key: woods-county-sandy-soil-nitrous-oxide-assay.

The edge decreases an endpoint already named lower. Consumers displaying the triple could interpret it as attenuation of a decrease. The endpoint needs its neutral measured name and the plotted ratio and constituent rate values.

## Recommended Actions And Acceptance Checks

### ACT1

Name the measured ratio, specify the pH 5 and 8 comparison and record the treatment-specific rates and ratio with their denominators.

- Check the Woods County points in Figure 2 against the separate absolute rates in Figure 1.
- Keep both treatment and outcome node identifiers and the directional predicate.
- Preserve the three other native graphs, all earlier events and source mappings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.3389/fsoil.2024.1342986; Table 1 and sections Denitrification potential assays and Statistical analysis | supports | N₂O production potential in vessels without acetylene divided by the estimated total denitrification potential in companion acetylene-blocked vessels. Each rate was derived from headspace N₂O accumulation over hours 2–5. The denominator includes the N₂O product. Dinitrogen was inferred by difference. |
| E2 | https://doi.org/10.3389/fsoil.2024.1342986; Figure 1 upper right panel, Woods County sand, wet assay at pH 5 and 8 | supports | The black segment is N₂O production potential. Full stacked heights give the total potential. The right-hand vertical axis applies to this panel. |
| E3 | https://doi.org/10.3389/fsoil.2024.1342986; Figure 2, orange diamonds at pH 5 and 8 | supports | The ratios plotted at 0.19 and 0.073 summarize the lower approximate proportion of N₂O in the high-pH assay. |

## Limits And Additional Notes

- The values are approximate readings from points or bars. Original replicate-level values were unavailable in the figures.
- The pooled material represents a single Woods County site. The study gives no site-specific pairwise test at pH 5 and 8.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T010346Z-woods-county-sandy-soil-nitrous-oxide-assay
kind: record
repository: CultureBotAI/HabitatMech
title: Review the direction and denominator of the Woods County soil N₂O ratio
started_at: '2026-12-18T01:02:23.555420Z'
finished_at: '2026-12-18T01:03:46.832649Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the frozen native-soil census, authoritative graph
    and exact source rows against the investigators’ complete article and original
    figures. I read the Woods County scale and ratio markers independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing response edge says the treatment decreases a lower ratio. The
  measured endpoint is the dimensionless ratio of two potential rates. Its direction
  belongs in the predicate.
source:
  git_revision: 136762bc8c1518b3b9852327ce0fee49e87fab27
  state: git_commit
  inputs:
  - path: curation/causal_graphs/sandy_grassland_soil.yaml
    sha256: b5b3283602e2d46b395561870657b3df5520531f5697e932954db4d5492779f9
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
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: 19e2db73986358743d037acea3ba84330500331fd6923cf6aaa7732926f39d4e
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
  - path: reviews/structured/20261211T145056Z-texture-qualified-soil-experiments/review.yaml
    sha256: e4bc4534d24f326d2ad00be2c98f91a34b080a773a32a22bece6f8a5828a6832
    role: context
  - path: reviews/structured/20261218T002227Z-bugac-sandy-grassland-soil-root-and-hyphal-exclusion/review.yaml
    sha256: 986f72e6bd53160830e5934e8df20c6923685d5bba0739db384608b5deaf8293
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.71d0a34937
  label: sandy grassland soil
  path: data/habitats/terrestrial/sandy_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: One Oklahoma sandy-soil laboratory assay at pH 5 and 8.
  selection: The first of four native sandy grassland soil graphs. The loam sites
    in the same publication have different samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.71d0a34937
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Table 1 and sections Denitrification potential assays and Statistical analysis
  summary: N₂O production potential in vessels without acetylene divided by the estimated
    total denitrification potential in companion acetylene-blocked vessels. Each rate
    was derived from headspace N₂O accumulation over hours 2–5. The denominator includes
    the N₂O product. Dinitrogen was inferred by difference.
  snapshot_sha256: a1a7500132e630770545d058ca18ca2eca5d1f4e8390e6c85dc2a963b2a91863
  accessed_at: '2026-12-18T01:03:46.832649Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Figure 1 upper right panel, Woods County sand, wet assay at pH 5 and 8
  summary: The black segment is N₂O production potential. Full stacked heights give
    the total potential. The right-hand vertical axis applies to this panel.
  snapshot_sha256: 4a3cd5f5860b8c248de3e9c1731167b5ed2fd6e73721455cae9d5020c8a99b82
  accessed_at: '2026-12-18T01:03:46.832649Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Figure 2, orange diamonds at pH 5 and 8
  summary: The ratios plotted at 0.19 and 0.073 summarize the lower approximate proportion
    of N₂O in the high-pH assay.
  snapshot_sha256: 70a06a550f11e81b9bbf0acdcda6bb158067e36f3783c35fea70eb06f5bdb125
  accessed_at: '2026-12-18T01:03:46.832649Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sandy_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/woods-county-sandy-soil-nitrous-oxide-assay/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/woods-county-sandy-soil-nitrous-oxide-assay/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/woods-county-sandy-soil-nitrous-oxide-assay/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Signed response, measured rates and ratio denominator
  outcome: concern
  summary: In Figure 2, the Woods County sand has a dimensionless ratio of about 0.19
    at plotted pH 5 and 0.073 at pH 8 (orange diamonds). Figure 1 gives approximate
    N₂O production potentials of 12 and 1.2 ng N g⁻¹ dry soil h⁻¹, respectively. Total
    denitrification potentials at the same plotted pH values were about 60 and 17
    ng N g⁻¹ dry soil h⁻¹. Figure 1 shows means and standard deviations for triplicate
    laboratory assays of pooled soil.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: woods-county-sandy-soil-nitrous-oxide-assay
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The response edge encodes the direction again in the name of its endpoint
  description: The edge decreases an endpoint already named lower. Consumers displaying
    the triple could interpret it as attenuation of a decrease. The endpoint needs
    its neutral measured name and the plotted ratio and constituent rate values.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Name the measured ratio, specify the pH 5 and 8 comparison and record
    the treatment-specific rates and ratio with their denominators.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the Woods County points in Figure 2 against the separate absolute rates
    in Figure 1.
  - Keep both treatment and outcome node identifiers and the directional predicate.
  - Preserve the three other native graphs, all earlier events and source mappings.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- The values are approximate readings from points or bars. Original replicate-level
  values were unavailable in the figures.
- The pooled material represents a single Woods County site. The study gives no site-specific
  pairwise test at pH 5 and 8.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T002227Z-bugac-sandy-grassland-soil-root-and-hyphal-exclusion
  relationship: Preserves the three other independently curated studies, including
    the most recent Bugac field study.
```
