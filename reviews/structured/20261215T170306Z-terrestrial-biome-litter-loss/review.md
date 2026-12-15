# Early litter mass loss in soils across nine terrestrial biomes

- Review: 20261215T170306Z-terrestrial-biome-litter-loss
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T17:00:02.312544Z
- Finished UTC: 2026-12-15T17:03:06.906521Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Green tea retained less dry mass than rooibos in each biome group. The authors standardized the field observations to 90 days.

## Scope And Provenance

Paired plant litter deployments in surface soils at 336 sites across terrestrial biomes.

Selection: The comparison spans all nine study biome groups.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000446 | data/habitats/terrestrial/terrestrial_biome.yaml | generated | terrestrial biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000446 | The native check passed. |
| candidate | passed | True | ENVO:00000446 | The native check passed. |
| projected | passed | True | ENVO:00000446 | The native check passed. |

## Scientific And Domain Assessments

### Paired substrates, response and replication

evidence: supported. Targets: ENVO:00000446.

The same comparison was available within field sites. Biome means consistently order the two materials, and the fitted effect varies by biome.

## Findings

### F1: The terrestrial biome graph lacks the paired multi-biome litter comparison

minor / open / confirmed; issue key: terrestrial-biome-djukic-paired-litter-mass.

A standardized field experiment supplies a measured comparison across the nine biome groups.

## Recommended Actions And Acceptance Checks

### ACT1

Add the multi-biome field comparison to the existing terrestrial biome overlay.

- Check all nine paired means and the overall substrate test in Figure 3.
- Regenerate the record and preserve its earlier graph and curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/terrestrial_biome.yaml; Existing root and litter graph | supports | The existing graph describes plant inputs, wetting and soil processes. It has no paired field comparison of early litter mass loss across biomes. |
| E2 | https://doi.org/10.1016/j.scitotenv.2018.01.012; Sections 2.1–2.4.1 and Table 1 | supports | Of the 570 sites in the initiative, 336 contributed to this analysis. At each site both litter types were buried in surface soil. Only control plots were included at sites with additional treatments. |
| E3 | https://doi.org/10.1016/j.scitotenv.2018.01.012; Figure 3 and its caption, article-in-press page 9 | supports | Every biome has a lower plotted mean for green tea than for rooibos. The reported overall litter-type test has F = 9802 and P &lt; 0.01. The plotted uncertainty is standard error and the counts in parentheses refer to bags. |
| E4 | https://doi.org/10.1016/j.scitotenv.2018.01.012; Results 3.1 and Discussion of early loss | supports | The study distinguishes remaining mass from decomposition mechanisms. Sites differ in climate and land use. Loss of soluble material can contribute during the initial interval. |

## Limits And Additional Notes

- Mass lost from litter bags includes leaching. The comparison does not identify the contribution of microbial mineralization.
- The authors report overall mass remaining of 78% for rooibos and 38% for green tea in the text. The graph records the ordering observed in every group and the reported test. No global mean was reconstructed from the figure.
- The experiment compared two entire substrates. Their multiple chemical and physical differences prevent attribution to any one constituent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T170306Z-terrestrial-biome-litter-loss
kind: record
repository: CultureBotAI/HabitatMech
title: Early litter mass loss in soils across nine terrestrial biomes
started_at: '2026-12-15T17:00:02.312544Z'
finished_at: '2026-12-15T17:03:06.906521Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original study, inspected the plotted means
    by biome and checked the design and outcome.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Green tea retained less dry mass than rooibos in each biome group. The authors
  standardized the field observations to 90 days.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/terrestrial_biome.yaml
    sha256: e97f1f471190588ed437607fb23b4526ebe85416dd5e7d4bb13b8b5681b07a2d
    role: context
  - path: data/habitats/terrestrial/terrestrial_biome.yaml
    sha256: a7a87c1b9efb0a3ef41ed1709e221c481b1768c4c9168f9763c0c382d89fc0c1
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
targets:
- target_id: ENVO:00000446
  label: terrestrial biome
  path: data/habitats/terrestrial/terrestrial_biome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative mechanism overlay
scope:
  description: Paired plant litter deployments in surface soils at 336 sites across
    terrestrial biomes.
  selection: The comparison spans all nine study biome groups.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000446
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/terrestrial_biome.yaml
  locator: Existing root and litter graph
  summary: The existing graph describes plant inputs, wetting and soil processes.
    It has no paired field comparison of early litter mass loss across biomes.
  snapshot_sha256: e97f1f471190588ed437607fb23b4526ebe85416dd5e7d4bb13b8b5681b07a2d
  accessed_at: '2026-12-15T17:03:06.906521Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2018.01.012
  locator: Sections 2.1–2.4.1 and Table 1
  summary: Of the 570 sites in the initiative, 336 contributed to this analysis. At
    each site both litter types were buried in surface soil. Only control plots were
    included at sites with additional treatments.
  snapshot_sha256: 7e163c262b8b1ccc76fd8c2881dcf2d1a50addf50cbe1d8563251f0ccaa35331
  accessed_at: '2026-12-15T17:03:06.906521Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2018.01.012
  locator: Figure 3 and its caption, article-in-press page 9
  summary: Every biome has a lower plotted mean for green tea than for rooibos. The
    reported overall litter-type test has F = 9802 and P < 0.01. The plotted uncertainty
    is standard error and the counts in parentheses refer to bags.
  snapshot_sha256: 7fbd9190a980b2cd6b791cf885b3dbeac3f66e2f269408d1644d9b2224da1dcd
  accessed_at: '2026-12-15T17:03:06.906521Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2018.01.012
  locator: Results 3.1 and Discussion of early loss
  summary: The study distinguishes remaining mass from decomposition mechanisms. Sites
    differ in climate and land use. Loss of soluble material can contribute during
    the initial interval.
  snapshot_sha256: 7e163c262b8b1ccc76fd8c2881dcf2d1a50addf50cbe1d8563251f0ccaa35331
  accessed_at: '2026-12-15T17:03:06.906521Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/terrestrial_biome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native check passed.
- check_id: C2
  name: candidate
  command: just validate-causal .temp/multibiome-litter/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native check passed.
- check_id: C3
  name: projected
  command: just validate-strict .temp/multibiome-litter/projected.yaml --out .temp/multibiome-litter/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native check passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Paired substrates, response and replication
  outcome: supported
  summary: The same comparison was available within field sites. Biome means consistently
    order the two materials, and the fitted effect varies by biome.
  target_ids:
  - ENVO:00000446
  evidence_ids:
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: terrestrial-biome-djukic-paired-litter-mass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The terrestrial biome graph lacks the paired multi-biome litter comparison
  description: A standardized field experiment supplies a measured comparison across
    the nine biome groups.
  target_ids:
  - ENVO:00000446
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative mechanism overlay
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Add the multi-biome field comparison to the existing terrestrial biome
    overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000446
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative mechanism overlay
  acceptance_checks:
  - Check all nine paired means and the overall substrate test in Figure 3.
  - Regenerate the record and preserve its earlier graph and curation history.
limitations:
- Mass lost from litter bags includes leaching. The comparison does not identify the
  contribution of microbial mineralization.
- The authors report overall mass remaining of 78% for rooibos and 38% for green tea
  in the text. The graph records the ordering observed in every group and the reported
  test. No global mean was reconstructed from the figure.
- The experiment compared two entire substrates. Their multiple chemical and physical
  differences prevent attribution to any one constituent.
```
