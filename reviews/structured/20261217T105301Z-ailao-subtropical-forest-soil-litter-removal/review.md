# Forest-floor removal lowered microbial biomass carbon in Ailao subtropical forest soil

- Review: 20261217T105301Z-ailao-subtropical-forest-soil-litter-removal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:51:00.962595Z
- Finished UTC: 2026-12-17T10:53:01.877066Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Removing the forest-floor organic layer and intercepting incoming litter lowered microbial biomass carbon and water content in mineral soil at Ailao. The microbial carbon response was larger under ungirdled trees.

## Scope And Provenance

Randomized forest-floor and litter treatment in 0–10 cm mineral soil at Ailao. The Dinghushan throughfall experiment and soil glucose-addition experiment remain independent.

Selection: The native GOLD path identifies laurel or subtropical forest soil. Two ecosystem nodes share the path, with no counted organism in this record. The Ailao soil came from a subtropical evergreen broadleaf forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 82aa2c3e2dfd60d4da274c963596962432226dd6.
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

### Plant litter inputs, microbial biomass carbon and water under subtropical evergreen forest

evidence: supported. Targets: habitatmech:GOLD.5276c32abd.

Feng and colleagues sampled the upper 10 cm of mineral soil beneath subtropical evergreen forest at the Ailao field station in Yunnan, China. Two cores from each subplot were combined at each monthly visit from July 2006 through April 2007. The experiment randomly assigned four of eight main plots to tree girdling. Within each main plot, randomly assigned subplots received litter removal, root trenching, both or neither. Litter removal stripped the existing organic layer and intercepted new litter. The ungirdled, untrenched comparison had four subplots per arm. The authors report that litter removal reduced mineral-soil microbial biomass carbon by 19.0% in ungirdled plots and by 4.0% in girdled plots. At the fourth monthly sampling in Figure 2B, ungirdled, untrenched controls averaged about 3.2 mg microbial C per g soil, compared with 1.6 under litter removal. The error bars indicate one standard error for four subplots. Litter removal also decreased gravimetric water content in the 0–10 cm mineral layer. Table 1 gives P = 0.003 for the litter-removal effect on water content and P = 0.475 for its interaction with girdling.

## Findings

### F1: Forest-floor manipulation altered the microbial biomass carbon pool in subtropical mineral soil

minor / open / confirmed; issue key: ailao-subtropical-forest-soil-litter-removal.

Feng and colleagues sampled the upper 10 cm of mineral soil beneath subtropical evergreen forest at the Ailao field station in Yunnan, China. Two cores from each subplot were combined at each monthly visit from July 2006 through April 2007. The experiment randomly assigned four of eight main plots to tree girdling. Within each main plot, randomly assigned subplots received litter removal, root trenching, both or neither. Litter removal stripped the existing organic layer and intercepted new litter. The ungirdled, untrenched comparison had four subplots per arm. The authors report that litter removal reduced mineral-soil microbial biomass carbon by 19.0% in ungirdled plots and by 4.0% in girdled plots. At the fourth monthly sampling in Figure 2B, ungirdled, untrenched controls averaged about 3.2 mg microbial C per g soil, compared with 1.6 under litter removal. The error bars indicate one standard error for four subplots. Litter removal also decreased gravimetric water content in the 0–10 cm mineral layer. Table 1 gives P = 0.003 for the litter-removal effect on water content and P = 0.475 for its interaction with girdling.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Ailao split-plot field experiment to the subtropical forest soil record.

- Preserve both older graphs, the native source rows and prior findings.
- Check the nested field allocation and mineral soil sampling layer.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subtropical_forest_soil.yaml; Native identity and source attestation | supports | The native GOLD path identifies laurel or subtropical forest soil. Two ecosystem nodes share the path, with no counted organism in this record. The Ailao soil came from a subtropical evergreen broadleaf forest. |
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
review_id: 20261217T105301Z-ailao-subtropical-forest-soil-litter-removal
kind: record
repository: CultureBotAI/HabitatMech
title: Forest-floor removal lowered microbial biomass carbon in Ailao subtropical
  forest soil
started_at: '2026-12-17T10:51:00.962595Z'
finished_at: '2026-12-17T10:53:01.877066Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the institute-hosted journal original, Table 1 and Figures
    1–2, and cross-checked the component interventions, soil denominator, reported
    relative changes and plotted values with an independent reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Removing the forest-floor organic layer and intercepting incoming litter
  lowered microbial biomass carbon and water content in mineral soil at Ailao. The
  microbial carbon response was larger under ungirdled trees.
source:
  git_revision: 82aa2c3e2dfd60d4da274c963596962432226dd6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: 8ea5a6ad279f9f8e72386a0c9ebce70976d7cccb6c297b51dec1972318022b12
    role: target
  - path: reviews/structured/20261216T012532Z-dinghushan-subtropical-forest-soil/review.yaml
    sha256: 166f91d69b09ce0f06676c9f9e1fa561fb9c91fd04778321f1cc78014cbe5031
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
  locator: Native identity and source attestation
  summary: The native GOLD path identifies laurel or subtropical forest soil. Two
    ecosystem nodes share the path, with no counted organism in this record. The Ailao
    soil came from a subtropical evergreen broadleaf forest.
  snapshot_sha256: 8ea5a6ad279f9f8e72386a0c9ebce70976d7cccb6c297b51dec1972318022b12
  accessed_at: '2026-12-17T10:53:01.877066Z'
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
  accessed_at: '2026-12-17T10:53:01.877066Z'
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
  accessed_at: '2026-12-17T10:53:01.877066Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2008.10.002
  locator: Results §3.1, Figure 1B and Table 1, pp. 980–981
  summary: Litter removal also decreased gravimetric water content in the 0–10 cm
    mineral layer. Table 1 gives P = 0.003 for the litter-removal effect on water
    content and P = 0.475 for its interaction with girdling.
  snapshot_sha256: ce7732404cdead285379a5a5e05e4365fe07ed17dc4d93eddf269b37998df517
  accessed_at: '2026-12-17T10:53:01.877066Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/ailao-subtropical-forest-soil-litter-removal/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/ailao-subtropical-forest-soil-litter-removal/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/ailao-subtropical-forest-soil-litter-removal/projected.tsv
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
  topic: Plant litter inputs, microbial biomass carbon and water under subtropical
    evergreen forest
  outcome: supported
  summary: Feng and colleagues sampled the upper 10 cm of mineral soil beneath subtropical
    evergreen forest at the Ailao field station in Yunnan, China. Two cores from each
    subplot were combined at each monthly visit from July 2006 through April 2007.
    The experiment randomly assigned four of eight main plots to tree girdling. Within
    each main plot, randomly assigned subplots received litter removal, root trenching,
    both or neither. Litter removal stripped the existing organic layer and intercepted
    new litter. The ungirdled, untrenched comparison had four subplots per arm. The
    authors report that litter removal reduced mineral-soil microbial biomass carbon
    by 19.0% in ungirdled plots and by 4.0% in girdled plots. At the fourth monthly
    sampling in Figure 2B, ungirdled, untrenched controls averaged about 3.2 mg microbial
    C per g soil, compared with 1.6 under litter removal. The error bars indicate
    one standard error for four subplots. Litter removal also decreased gravimetric
    water content in the 0–10 cm mineral layer. Table 1 gives P = 0.003 for the litter-removal
    effect on water content and P = 0.475 for its interaction with girdling.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: ailao-subtropical-forest-soil-litter-removal
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Forest-floor manipulation altered the microbial biomass carbon pool in subtropical
    mineral soil
  description: Feng and colleagues sampled the upper 10 cm of mineral soil beneath
    subtropical evergreen forest at the Ailao field station in Yunnan, China. Two
    cores from each subplot were combined at each monthly visit from July 2006 through
    April 2007. The experiment randomly assigned four of eight main plots to tree
    girdling. Within each main plot, randomly assigned subplots received litter removal,
    root trenching, both or neither. Litter removal stripped the existing organic
    layer and intercepted new litter. The ungirdled, untrenched comparison had four
    subplots per arm. The authors report that litter removal reduced mineral-soil
    microbial biomass carbon by 19.0% in ungirdled plots and by 4.0% in girdled plots.
    At the fourth monthly sampling in Figure 2B, ungirdled, untrenched controls averaged
    about 3.2 mg microbial C per g soil, compared with 1.6 under litter removal. The
    error bars indicate one standard error for four subplots. Litter removal also
    decreased gravimetric water content in the 0–10 cm mineral layer. Table 1 gives
    P = 0.003 for the litter-removal effect on water content and P = 0.475 for its
    interaction with girdling.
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
  description: Add the Ailao split-plot field experiment to the subtropical forest
    soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both older graphs, the native source rows and prior findings.
  - Check the nested field allocation and mineral soil sampling layer.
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
  review_id: 20261216T012532Z-dinghushan-subtropical-forest-soil
  relationship: follows_up
```
