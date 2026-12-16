# Winter snow treatments altered soil gases in a boreal Scots pine forest

- Review: 20261216T210143Z-tavivaara-boreal-snow-soil-gas
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T21:00:07.125103Z
- Finished UTC: 2026-12-16T21:01:43.637266Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding ice layers to the snowpack in a Finnish Scots pine forest raised carbon dioxide in the underlying humus above 5% for 17 consecutive days. Oxygen remained below 16% longer under ice encasement than under compacted snow.

## Scope And Provenance

The 2013–2014 snow manipulation in the Tavivaara Scots pine forest near the Arctic Circle in Finland.

Selection: Boreal forest is an exact ENVO synonym for the habitat. The field study identifies the stand, its dominant conifer and the depth of the underlying humus gas measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000250 | data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml | generated | subpolar coniferous forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000250 | The native validation passed. |
| overlay | passed | True | ENVO:01000250 | The native validation passed. |
| strict | passed | True | ENVO:01000250 | The native validation passed. |

## Scientific And Domain Assessments

### Effects of winter snow and ice treatments on boreal forest humus gases

evidence: supported. Targets: ENVO:01000250.

Martz and colleagues assigned snow treatments within ten blocks in a Scots pine forest near Rovaniemi. They sampled soil air 2 cm into the humus layer between December 2013 and May 2014. Soil carbon dioxide reached 7.3% under ice encasement. The ambient-snow plots peaked at 2.3% on April 16. Carbon dioxide exceeded 5% for 17 consecutive days in the ice treatment, one day under compacted snow and zero days under ambient snow. Oxygen in the humus fell below 16% for 41 days under ice encasement and nine days under compacted snow. The lowest ambient-snow mean was 13.7%, so low oxygen also occurred under natural snow cover.

## Findings

### F1: A randomized snow manipulation has measured soil-gas responses in boreal coniferous forest

minor / open / confirmed; issue key: tavivaara-boreal-snow-soil-gas.

Martz and colleagues assigned snow treatments within ten blocks in a Scots pine forest near Rovaniemi. They sampled soil air 2 cm into the humus layer between December 2013 and May 2014. Soil carbon dioxide reached 7.3% under ice encasement. The ambient-snow plots peaked at 2.3% on April 16. Carbon dioxide exceeded 5% for 17 consecutive days in the ice treatment, one day under compacted snow and zero days under ambient snow. Oxygen in the humus fell below 16% for 41 days under ice encasement and nine days under compacted snow. The lowest ambient-snow mean was 13.7%, so low oxygen also occurred under natural snow cover.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of humus carbon dioxide and oxygen under ice, compacted snow and ambient snow.

- Use the 2 cm humus depth and the winter actually measured.
- Keep separate the carbon dioxide maximum and the duration above 5%.
- Keep gas concentrations separate from fluxes and from any inferred biological source.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml; Native identity and source attestation | supports | Boreal forest is an exact ENVO synonym for the habitat. The field study identifies the stand, its dominant conifer and the depth of the underlying humus gas measurements. |
| E2 | https://doi.org/10.1371/journal.pone.0156620; Methods, Soil gas composition results and Figure 3. | supports | Adding ice layers to the snowpack in a Finnish Scots pine forest raised carbon dioxide in the underlying humus above 5% for 17 consecutive days. Oxygen remained below 16% longer under ice encasement than under compacted snow. |
| E3 | https://doi.org/10.1371/journal.pone.0156620; Study site and snow manipulation treatments, soil gas sampling and Figure 1. | supports | Martz and colleagues assigned snow treatments within ten blocks in a Scots pine forest near Rovaniemi. They sampled soil air 2 cm into the humus layer between December 2013 and May 2014. |
| E4 | https://doi.org/10.1371/journal.pone.0156620; Figure 3 and Results, carbon dioxide maxima and duration above 5%. | supports | Soil carbon dioxide reached 7.3% under ice encasement. The ambient-snow plots peaked at 2.3% on April 16. Carbon dioxide exceeded 5% for 17 consecutive days in the ice treatment, one day under compacted snow and zero days under ambient snow. |
| E5 | https://doi.org/10.1371/journal.pone.0156620; Figure 3 and Results, oxygen concentrations and duration below 16%. | supports | Oxygen in the humus fell below 16% for 41 days under ice encasement and nine days under compacted snow. The lowest ambient-snow mean was 13.7%, so low oxygen also occurred under natural snow cover. |

## Limits And Additional Notes

- The ten blocks were in one forest in one winter.
- Gas concentrations alone cannot separate changes in gas transport from changes in respiration.
- The study also followed seedlings. The measured soil gases alone do not establish the cause of seedling injury.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T210143Z-tavivaara-boreal-snow-soil-gas
kind: record
repository: CultureBotAI/HabitatMech
title: Winter snow treatments altered soil gases in a boreal Scots pine forest
started_at: '2026-12-16T21:00:07.125103Z'
finished_at: '2026-12-16T21:01:43.637266Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Matched the plot assignments, sampling depth and observation
    dates to the Methods. Checked Figure 3, Table 1 and the duration thresholds in
    the original Results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding ice layers to the snowpack in a Finnish Scots pine forest raised carbon
  dioxide in the underlying humus above 5% for 17 consecutive days. Oxygen remained
  below 16% longer under ice encasement than under compacted snow.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
    sha256: 3a7581dd3624b3f9f7e3e3a39a5b25104d4c401815ba1e0a51932a4d5700488d
    role: target
  - path: reviews/structured/20261210T134025Z-boreal-forest-causal-and-parent-audit/review.yaml
    sha256: 5ef3a779252d2f317497280569a09b839850573ac63a8cb88fa359259ecd7fc4
    role: context
targets:
- target_id: ENVO:01000250
  label: subpolar coniferous forest biome
  path: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative study graph
scope:
  description: The 2013–2014 snow manipulation in the Tavivaara Scots pine forest
    near the Arctic Circle in Finland.
  selection: Boreal forest is an exact ENVO synonym for the habitat. The field study
    identifies the stand, its dominant conifer and the depth of the underlying humus
    gas measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000250
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  locator: Native identity and source attestation
  summary: Boreal forest is an exact ENVO synonym for the habitat. The field study
    identifies the stand, its dominant conifer and the depth of the underlying humus
    gas measurements.
  snapshot_sha256: 3a7581dd3624b3f9f7e3e3a39a5b25104d4c401815ba1e0a51932a4d5700488d
  accessed_at: '2026-12-16T21:01:43.637266Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0156620
  locator: Methods, Soil gas composition results and Figure 3.
  summary: Adding ice layers to the snowpack in a Finnish Scots pine forest raised
    carbon dioxide in the underlying humus above 5% for 17 consecutive days. Oxygen
    remained below 16% longer under ice encasement than under compacted snow.
  snapshot_sha256: c93171f2202cf4acf228d959cf2ee2055329a52ce7d78b24d5f51a1df32ffa62
  accessed_at: '2026-12-16T21:01:43.637266Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0156620
  locator: Study site and snow manipulation treatments, soil gas sampling and Figure
    1.
  summary: Martz and colleagues assigned snow treatments within ten blocks in a Scots
    pine forest near Rovaniemi. They sampled soil air 2 cm into the humus layer between
    December 2013 and May 2014.
  snapshot_sha256: c93171f2202cf4acf228d959cf2ee2055329a52ce7d78b24d5f51a1df32ffa62
  accessed_at: '2026-12-16T21:01:43.637266Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0156620
  locator: Figure 3 and Results, carbon dioxide maxima and duration above 5%.
  summary: Soil carbon dioxide reached 7.3% under ice encasement. The ambient-snow
    plots peaked at 2.3% on April 16. Carbon dioxide exceeded 5% for 17 consecutive
    days in the ice treatment, one day under compacted snow and zero days under ambient
    snow.
  snapshot_sha256: c93171f2202cf4acf228d959cf2ee2055329a52ce7d78b24d5f51a1df32ffa62
  accessed_at: '2026-12-16T21:01:43.637266Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0156620
  locator: Figure 3 and Results, oxygen concentrations and duration below 16%.
  summary: Oxygen in the humus fell below 16% for 41 days under ice encasement and
    nine days under compacted snow. The lowest ambient-snow mean was 13.7%, so low
    oxygen also occurred under natural snow cover.
  snapshot_sha256: c93171f2202cf4acf228d959cf2ee2055329a52ce7d78b24d5f51a1df32ffa62
  accessed_at: '2026-12-16T21:01:43.637266Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/tavivaara-boreal-snow-soil-gas/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/tavivaara-boreal-snow-soil-gas/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/tavivaara-boreal-snow-soil-gas/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of winter snow and ice treatments on boreal forest humus gases
  outcome: supported
  summary: Martz and colleagues assigned snow treatments within ten blocks in a Scots
    pine forest near Rovaniemi. They sampled soil air 2 cm into the humus layer between
    December 2013 and May 2014. Soil carbon dioxide reached 7.3% under ice encasement.
    The ambient-snow plots peaked at 2.3% on April 16. Carbon dioxide exceeded 5%
    for 17 consecutive days in the ice treatment, one day under compacted snow and
    zero days under ambient snow. Oxygen in the humus fell below 16% for 41 days under
    ice encasement and nine days under compacted snow. The lowest ambient-snow mean
    was 13.7%, so low oxygen also occurred under natural snow cover.
  target_ids:
  - ENVO:01000250
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tavivaara-boreal-snow-soil-gas
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A randomized snow manipulation has measured soil-gas responses in boreal
    coniferous forest
  description: Martz and colleagues assigned snow treatments within ten blocks in
    a Scots pine forest near Rovaniemi. They sampled soil air 2 cm into the humus
    layer between December 2013 and May 2014. Soil carbon dioxide reached 7.3% under
    ice encasement. The ambient-snow plots peaked at 2.3% on April 16. Carbon dioxide
    exceeded 5% for 17 consecutive days in the ice treatment, one day under compacted
    snow and zero days under ambient snow. Oxygen in the humus fell below 16% for
    41 days under ice encasement and nine days under compacted snow. The lowest ambient-snow
    mean was 13.7%, so low oxygen also occurred under natural snow cover.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000250
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison of humus carbon dioxide and oxygen under ice,
    compacted snow and ambient snow.
  finding_ids:
  - F1
  acceptance_checks:
  - Use the 2 cm humus depth and the winter actually measured.
  - Keep separate the carbon dioxide maximum and the duration above 5%.
  - Keep gas concentrations separate from fluxes and from any inferred biological
    source.
  target_ids:
  - ENVO:01000250
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative study graph
limitations:
- The ten blocks were in one forest in one winter.
- Gas concentrations alone cannot separate changes in gas transport from changes in
  respiration.
- The study also followed seedlings. The measured soil gases alone do not establish
  the cause of seedling injury.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T134025Z-boreal-forest-causal-and-parent-audit
  relationship: The preceding review examined a separate study of fungal oxidation
    in boreal humus.
```
