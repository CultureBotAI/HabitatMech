# Prior throughfall exclusion and bacterial diversity during a second drought in rainforest soil

- Review: 20261219T111111Z-bisley-rainforest-soil-and-repeated-throughfall-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T11:08:52.943164Z
- Finished UTC: 2026-12-19T11:11:11.058883Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Bisley in Puerto Rico, newly sheltered rainforest plots had lower bacterial phylogenetic diversity after ten months than unsheltered plots. Soil from plots sheltered the preceding year retained diversity closer to the controls, although relative abundances changed. Total microbial biomass showed no significant treatment effect.

## Scope And Provenance

Soils in a Puerto Rican humid tropical forest, across three groups of plots with different rainfall histories.

Selection: The GOLD record identifies a tropical rainforest soil with two organism assertions. The independent Bisley experiment identifies the forest soil and uses whole field plots as treatment units.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b04ce6906bc30b9b7da35de9c1795ce4d5ea0f8e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2233edb538 | data/habitats/terrestrial/tropical_rainforest.yaml | generated | tropical rainforest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2233edb538 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2233edb538 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2233edb538 | The native validation passed. |

## Scientific And Domain Assessments

### Prior throughfall exclusion and bacterial diversity during a second drought in rainforest soil

evidence: supported. Targets: habitatmech:GOLD.2233edb538.

At Bisley in Puerto Rico, newly sheltered rainforest plots had lower bacterial phylogenetic diversity after ten months than unsheltered plots. Soil from plots sheltered the preceding year retained diversity closer to the controls, although relative abundances changed. Total microbial biomass showed no significant treatment effect.

## Findings

### F1: The Bisley plots provide direct evidence for effects of rainfall history on rainforest soil bacteria

minor / open / confirmed; issue key: bisley-rainforest-soil-and-repeated-throughfall-exclusion.

At Bisley in Puerto Rico, newly sheltered rainforest plots had lower bacterial phylogenetic diversity after ten months than unsheltered plots. Soil from plots sheltered the preceding year retained diversity closer to the controls, although relative abundances changed. Total microbial biomass showed no significant treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Add changes in soil moisture and bacterial diversity following first and repeated throughfall exclusion.

- Preserve the three prior graphs and the two independent forest experiments.
- Check the 2008 and 2009 plot assignments, the order of Table 1, and the test for prior versus first exposure.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_rainforest.yaml; Native identity and source attestation | supports | The GOLD record identifies a tropical rainforest soil with two organism assertions. The independent Bisley experiment identifies the forest soil and uses whole field plots as treatment units. |
| E2 | https://doi.org/10.1038/ismej.2012.113; Methods, Site description and soil sampling. | supports | Bouskill and colleagues sampled humid tropical forest soil in the Bisley Research Watershed of the Luquillo Experimental Forest. They collected soils at the start of the 2009 comparison and after three and ten months. |
| E3 | https://doi.org/10.1038/ismej.2012.113; Methods, Site description and throughfall exclusion. | supports | Five plots had been sheltered for three months in 2008 before ambient throughfall resumed. In June 2009 the authors covered those five again, covered five new plots and kept five control plots unsheltered. They returned intercepted leaf litter and did not trench the plots. |
| E4 | https://doi.org/10.1038/ismej.2012.113; Table 1 and soil chemistry results. | supports | Mean soil moisture after ten months was 76.3% in controls, 65.6% in previously sheltered plots and 59.9% in newly sheltered plots. Table 1 marks the newly sheltered soil as significantly drier than controls. Soil water potential also declined in both exclusion groups. |
| E5 | https://doi.org/10.1038/ismej.2012.113; Microbial biomass and community composition results, Figure 2 and Supplementary Figure S5. | supports | After three months, Chao1 richness averaged 1,909 (SD 311) in newly sheltered soil, 2,310 (SD 318) in controls and 2,522 (SD 230) in previously sheltered soil. The authors reported P = 0.005 for the new-versus-previous exclusion comparison. |
| E6 | https://doi.org/10.1038/ismej.2012.113; Abstract and Results, Figures 1–2. | supports | After ten months, phylogenetic diversity was approximately 40% lower with first-time exclusion than in the controls. Diversity after repeat exclusion was similar to controls and higher than after first-time exclusion (P = 0.0002). The analysis weighted by relative abundance also detected changes in previously sheltered plots. |
| E7 | https://doi.org/10.1038/ismej.2012.113; Results on microbial biomass, citing Supplementary Figure S3. | supports | Phospholipid fatty acid measurements detected no significant difference in microbial biomass between sheltered and control soils or across sampling times. This biomass result and the changes in bacterial community composition came from distinct assays. |

## Limits And Additional Notes

- Untrenched plots could exchange water and retained roots. Natural water movement continued during throughfall exclusion.
- Phylogenetic diversity, Chao1 richness and total lipid-derived microbial biomass are different endpoints.
- The two GOLD organisms were not identified as participants in the Bisley experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T111111Z-bisley-rainforest-soil-and-repeated-throughfall-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Prior throughfall exclusion and bacterial diversity during a second drought
  in rainforest soil
started_at: '2026-12-19T11:08:52.943164Z'
finished_at: '2026-12-19T11:11:11.058883Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the original publisher text and Table 1 with the full
    PDF, the shelter timeline, the reported richness estimates, the three- and ten-month
    comparisons and the biomass result.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Bisley in Puerto Rico, newly sheltered rainforest plots had lower bacterial
  phylogenetic diversity after ten months than unsheltered plots. Soil from plots
  sheltered the preceding year retained diversity closer to the controls, although
  relative abundances changed. Total microbial biomass showed no significant treatment
  effect.
source:
  git_revision: b04ce6906bc30b9b7da35de9c1795ce4d5ea0f8e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_rainforest.yaml
    sha256: aa2195815510ff16ebc68be6a0d8400a472a4faa34f1efdac67530992d314713
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T134750Z-luquillo-rainforest-soil-warming/review.yaml
    sha256: e765fef06e2f0d2e9719fc7595323e3ec48d3c5e78d62ef84acc910390c944c5
    role: context
targets:
- target_id: habitatmech:GOLD.2233edb538
  label: tropical rainforest soil
  path: data/habitats/terrestrial/tropical_rainforest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_rainforest.yaml
    role: Authoritative study graph
scope:
  description: Soils in a Puerto Rican humid tropical forest, across three groups
    of plots with different rainfall histories.
  selection: The GOLD record identifies a tropical rainforest soil with two organism
    assertions. The independent Bisley experiment identifies the forest soil and uses
    whole field plots as treatment units.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2233edb538
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_rainforest.yaml
  locator: Native identity and source attestation
  summary: The GOLD record identifies a tropical rainforest soil with two organism
    assertions. The independent Bisley experiment identifies the forest soil and uses
    whole field plots as treatment units.
  snapshot_sha256: aa2195815510ff16ebc68be6a0d8400a472a4faa34f1efdac67530992d314713
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Methods, Site description and soil sampling.
  summary: Bouskill and colleagues sampled humid tropical forest soil in the Bisley
    Research Watershed of the Luquillo Experimental Forest. They collected soils at
    the start of the 2009 comparison and after three and ten months.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Methods, Site description and throughfall exclusion.
  summary: Five plots had been sheltered for three months in 2008 before ambient throughfall
    resumed. In June 2009 the authors covered those five again, covered five new plots
    and kept five control plots unsheltered. They returned intercepted leaf litter
    and did not trench the plots.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Table 1 and soil chemistry results.
  summary: Mean soil moisture after ten months was 76.3% in controls, 65.6% in previously
    sheltered plots and 59.9% in newly sheltered plots. Table 1 marks the newly sheltered
    soil as significantly drier than controls. Soil water potential also declined
    in both exclusion groups.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Microbial biomass and community composition results, Figure 2 and Supplementary
    Figure S5.
  summary: After three months, Chao1 richness averaged 1,909 (SD 311) in newly sheltered
    soil, 2,310 (SD 318) in controls and 2,522 (SD 230) in previously sheltered soil.
    The authors reported P = 0.005 for the new-versus-previous exclusion comparison.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Abstract and Results, Figures 1–2.
  summary: After ten months, phylogenetic diversity was approximately 40% lower with
    first-time exclusion than in the controls. Diversity after repeat exclusion was
    similar to controls and higher than after first-time exclusion (P = 0.0002). The
    analysis weighted by relative abundance also detected changes in previously sheltered
    plots.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.113
  locator: Results on microbial biomass, citing Supplementary Figure S3.
  summary: Phospholipid fatty acid measurements detected no significant difference
    in microbial biomass between sheltered and control soils or across sampling times.
    This biomass result and the changes in bacterial community composition came from
    distinct assays.
  snapshot_sha256: da9616a90d28b7b653954f9d2efc098425d470ac580d6d8dedfe67c6a746141c
  accessed_at: '2026-12-19T11:11:11.058883Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_rainforest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2233edb538
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/bisley-rainforest-soil-and-repeated-throughfall-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2233edb538
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/bisley-rainforest-soil-and-repeated-throughfall-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/bisley-rainforest-soil-and-repeated-throughfall-exclusion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2233edb538
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Prior throughfall exclusion and bacterial diversity during a second drought
    in rainforest soil
  outcome: supported
  summary: At Bisley in Puerto Rico, newly sheltered rainforest plots had lower bacterial
    phylogenetic diversity after ten months than unsheltered plots. Soil from plots
    sheltered the preceding year retained diversity closer to the controls, although
    relative abundances changed. Total microbial biomass showed no significant treatment
    effect.
  target_ids:
  - habitatmech:GOLD.2233edb538
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: bisley-rainforest-soil-and-repeated-throughfall-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Bisley plots provide direct evidence for effects of rainfall history
    on rainforest soil bacteria
  description: At Bisley in Puerto Rico, newly sheltered rainforest plots had lower
    bacterial phylogenetic diversity after ten months than unsheltered plots. Soil
    from plots sheltered the preceding year retained diversity closer to the controls,
    although relative abundances changed. Total microbial biomass showed no significant
    treatment effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.2233edb538
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_rainforest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add changes in soil moisture and bacterial diversity following first
    and repeated throughfall exclusion.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three prior graphs and the two independent forest experiments.
  - Check the 2008 and 2009 plot assignments, the order of Table 1, and the test for
    prior versus first exposure.
  target_ids:
  - habitatmech:GOLD.2233edb538
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_rainforest.yaml
    role: Authoritative study graph
limitations:
- Untrenched plots could exchange water and retained roots. Natural water movement
  continued during throughfall exclusion.
- Phylogenetic diversity, Chao1 richness and total lipid-derived microbial biomass
  are different endpoints.
- The two GOLD organisms were not identified as participants in the Bisley experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T134750Z-luquillo-rainforest-soil-warming
  relationship: The Bisley drought-history comparison differs from the Luquillo warming
    experiment and the Golfo Dulce throughfall respiration comparison already present
    on the record.
```
