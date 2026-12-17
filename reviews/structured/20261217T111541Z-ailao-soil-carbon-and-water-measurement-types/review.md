# Classify Ailao soil microbial biomass carbon and water content as measured parameters

- Review: 20261217T111541Z-ailao-soil-carbon-and-water-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:13:12.365595Z
- Finished UTC: 2026-12-17T11:15:41.233252Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The field experiment quantified microbial carbon per gram of mineral soil and gravimetric soil water content. Both nodes represent measured soil properties. The treatment, the tree-girdling interaction and the magnitudes of the responses are retained.

## Scope And Provenance

Randomized forest-floor and litter treatment in 0–10 cm mineral soil at Ailao. The Dinghushan throughfall experiment and soil glucose-addition experiment remain independent.

Selection: The native GOLD path identifies laurel or subtropical forest soil. Two ecosystem nodes share the path, with no counted organism in this record. The Ailao soil came from a subtropical evergreen broadleaf forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2d190195f61484aee2acc9209e9fd51279bfe40e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5276c32abd | data/habitats/terrestrial/subtropical_forest_soil.yaml | generated | subtropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |

## Scientific And Domain Assessments

### Classify Ailao soil microbial biomass carbon and water content as measured parameters

evidence: supported. Targets: habitatmech:GOLD.5276c32abd.

The field experiment quantified microbial carbon per gram of mineral soil and gravimetric soil water content. Both nodes represent measured soil properties. The treatment, the tree-girdling interaction and the magnitudes of the responses are retained.

## Findings

### F1: Classify Ailao soil microbial biomass carbon and water content as measured parameters

minor / open / confirmed; issue key: ailao-soil-carbon-and-water-measurement-types.

The field experiment quantified microbial carbon per gram of mineral soil and gravimetric soil water content. Both nodes represent measured soil properties. The treatment, the tree-girdling interaction and the magnitudes of the responses are retained.

## Recommended Actions And Acceptance Checks

### ACT1

Classify Ailao soil microbial biomass carbon and water content as measured parameters.

- Check the endpoint classifications against the original study and the native schema.
- Compare every citation and numerical observation with the prior native graph.
- Preserve the existing graph IDs, all adjacent graphs and every previous curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subtropical_forest_soil.yaml; Most recent study, measured endpoints | supports | The field experiment quantified microbial carbon per gram of mineral soil and gravimetric soil water content. Both nodes represent measured soil properties. The treatment, the tree-girdling interaction and the magnitudes of the responses are retained. |
| E2 | https://doi.org/10.1016/j.soilbio.2008.10.002; Study site and Methods §§2.1–2.4, pp. 979–980 | supports | Feng and colleagues sampled the upper 10 cm of mineral soil beneath subtropical evergreen forest at the Ailao field station in Yunnan, China. Two cores from each subplot were combined at each monthly visit from July 2006 through April 2007. The experiment randomly assigned four of eight main plots to tree girdling. Within each main plot, randomly assigned subplots received litter removal, root trenching, both or neither. Litter removal stripped the existing organic layer and intercepted new litter. The ungirdled, untrenched comparison had four subplots per arm. |
| E3 | https://doi.org/10.1016/j.soilbio.2008.10.002; Abstract, Results §3.2, Table 1 and Fig. 2B, pp. 978 and 980–982 | supports | The authors report that litter removal reduced mineral-soil microbial biomass carbon by 19.0% in ungirdled plots and by 4.0% in girdled plots. At the fourth monthly sampling in Figure 2B, ungirdled, untrenched controls averaged about 3.2 mg microbial C per g soil, compared with 1.6 under litter removal. The error bars indicate one standard error for four subplots. Table 1 gives P = 0.028 for the overall litter-removal effect on mineral-soil microbial carbon and P = 0.023 for the girdling-by-litter interaction. The selected date has no separate test. |
| E4 | https://doi.org/10.1016/j.soilbio.2008.10.002; Results §3.1, Figure 1B and Table 1, pp. 980–981 | supports | Litter removal also decreased gravimetric water content in the 0–10 cm mineral layer. Table 1 gives P = 0.003 for the litter-removal effect on water content and P = 0.475 for its interaction with girdling. |

## Limits And Additional Notes

- Table 1 gives P = 0.028 for the overall litter-removal effect on mineral-soil microbial carbon and P = 0.023 for the girdling-by-litter interaction. The selected date has no separate test.
- The treatment changed both stored and incoming organic material and altered soil water. These effects limit attribution to individual carbon-supply or moisture mechanisms.
- Microbial biomass carbon is a standing pool estimated from the difference in carbon mineralization between assay and control soil aliquots. The humus layer supplied a separate endpoint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111541Z-ailao-soil-carbon-and-water-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Classify Ailao soil microbial biomass carbon and water content as measured
  parameters
started_at: '2026-12-17T11:13:12.365595Z'
finished_at: '2026-12-17T11:15:41.233252Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the reported measurements, their field design and
    the definitions of the native graph node types.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The field experiment quantified microbial carbon per gram of mineral soil
  and gravimetric soil water content. Both nodes represent measured soil properties.
  The treatment, the tree-girdling interaction and the magnitudes of the responses
  are retained.
source:
  git_revision: 2d190195f61484aee2acc9209e9fd51279bfe40e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: 7b828ee422dac35b31fd8ab2b3ef98fe5bf79995bb2fb993d17ae27335cb5707
    role: target
  - path: reviews/structured/20261217T105301Z-ailao-subtropical-forest-soil-litter-removal/review.yaml
    sha256: 82af6ece391f10c138628d993c59bfd521f61991a358523cd611f7cc95a96551
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.5276c32abd
  label: subtropical forest soil
  path: data/habitats/terrestrial/subtropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Randomized forest-floor and litter treatment in 0–10 cm mineral soil
    at Ailao. The Dinghushan throughfall experiment and soil glucose-addition experiment
    remain independent.
  selection: The native GOLD path identifies laurel or subtropical forest soil. Two
    ecosystem nodes share the path, with no counted organism in this record. The Ailao
    soil came from a subtropical evergreen broadleaf forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5276c32abd
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/subtropical_forest_soil.yaml
  locator: Most recent study, measured endpoints
  summary: The field experiment quantified microbial carbon per gram of mineral soil
    and gravimetric soil water content. Both nodes represent measured soil properties.
    The treatment, the tree-girdling interaction and the magnitudes of the responses
    are retained.
  snapshot_sha256: 7b828ee422dac35b31fd8ab2b3ef98fe5bf79995bb2fb993d17ae27335cb5707
  accessed_at: '2026-12-17T11:15:41.233252Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2008.10.002
  locator: Study site and Methods §§2.1–2.4, pp. 979–980
  summary: Feng and colleagues sampled the upper 10 cm of mineral soil beneath subtropical
    evergreen forest at the Ailao field station in Yunnan, China. Two cores from each
    subplot were combined at each monthly visit from July 2006 through April 2007.
    The experiment randomly assigned four of eight main plots to tree girdling. Within
    each main plot, randomly assigned subplots received litter removal, root trenching,
    both or neither. Litter removal stripped the existing organic layer and intercepted
    new litter. The ungirdled, untrenched comparison had four subplots per arm.
  snapshot_sha256: ce7732404cdead285379a5a5e05e4365fe07ed17dc4d93eddf269b37998df517
  accessed_at: '2026-12-17T11:15:41.233252Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2008.10.002
  locator: Abstract, Results §3.2, Table 1 and Fig. 2B, pp. 978 and 980–982
  summary: The authors report that litter removal reduced mineral-soil microbial biomass
    carbon by 19.0% in ungirdled plots and by 4.0% in girdled plots. At the fourth
    monthly sampling in Figure 2B, ungirdled, untrenched controls averaged about 3.2
    mg microbial C per g soil, compared with 1.6 under litter removal. The error bars
    indicate one standard error for four subplots. Table 1 gives P = 0.028 for the
    overall litter-removal effect on mineral-soil microbial carbon and P = 0.023 for
    the girdling-by-litter interaction. The selected date has no separate test.
  snapshot_sha256: ce7732404cdead285379a5a5e05e4365fe07ed17dc4d93eddf269b37998df517
  accessed_at: '2026-12-17T11:15:41.233252Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2008.10.002
  locator: Results §3.1, Figure 1B and Table 1, pp. 980–981
  summary: Litter removal also decreased gravimetric water content in the 0–10 cm
    mineral layer. Table 1 gives P = 0.003 for the litter-removal effect on water
    content and P = 0.475 for its interaction with girdling.
  snapshot_sha256: ce7732404cdead285379a5a5e05e4365fe07ed17dc4d93eddf269b37998df517
  accessed_at: '2026-12-17T11:15:41.233252Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subtropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ailao-soil-carbon-and-water-measurement-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ailao-soil-carbon-and-water-measurement-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ailao-soil-carbon-and-water-measurement-types/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Classify Ailao soil microbial biomass carbon and water content as measured
    parameters
  outcome: supported
  summary: The field experiment quantified microbial carbon per gram of mineral soil
    and gravimetric soil water content. Both nodes represent measured soil properties.
    The treatment, the tree-girdling interaction and the magnitudes of the responses
    are retained.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: ailao-soil-carbon-and-water-measurement-types
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify Ailao soil microbial biomass carbon and water content as measured
    parameters
  description: The field experiment quantified microbial carbon per gram of mineral
    soil and gravimetric soil water content. Both nodes represent measured soil properties.
    The treatment, the tree-girdling interaction and the magnitudes of the responses
    are retained.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify Ailao soil microbial biomass carbon and water content as measured
    parameters.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the endpoint classifications against the original study and the native schema.
  - Compare every citation and numerical observation with the prior native graph.
  - Preserve the existing graph IDs, all adjacent graphs and every previous curation
    event.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Table 1 gives P = 0.028 for the overall litter-removal effect on mineral-soil microbial
  carbon and P = 0.023 for the girdling-by-litter interaction. The selected date has
  no separate test.
- The treatment changed both stored and incoming organic material and altered soil
  water. These effects limit attribution to individual carbon-supply or moisture mechanisms.
- Microbial biomass carbon is a standing pool estimated from the difference in carbon
  mineralization between assay and control soil aliquots. The humus layer supplied
  a separate endpoint.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T105301Z-ailao-subtropical-forest-soil-litter-removal
  relationship: follows_up
```
