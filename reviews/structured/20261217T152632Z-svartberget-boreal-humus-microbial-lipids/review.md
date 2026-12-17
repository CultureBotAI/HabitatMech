# Review nitrogen addition and lipid markers in Svartberget boreal humus

- Review: 20261217T152632Z-svartberget-boreal-humus-microbial-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:21:14.704048Z
- Finished UTC: 2026-12-17T15:26:32.554873Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 20 years of nitrogen addition, the high-input plots had lower total and fungal PLFA concentrations and higher free ergosterol than unamended plots. The corresponding low-input comparisons were nonsignificant.

## Scope And Provenance

Assess total PLFA, fungal PLFA and free ergosterol in sieved humus from the Swedish field plots.

Selection: The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Boreal forest/Taiga &gt; Humus directly attests boreal forest humus with one counted organism at node 6028. Its defined parent is ENVO:01000000 humus. The Swedish organic layer was explicitly separated from surface litter, mineral soil and sampled roots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0ee559b60d77a5ea8b657a0c1cebb488d112a0b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.68f93ab25d | data/habitats/terrestrial/humus__4ab1afcf.yaml | generated | boreal forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |

## Scientific And Domain Assessments

### Long-term nitrogen addition and contrasting lipid markers in Svartberget boreal humus

evidence: supported. Targets: habitatmech:GOLD.68f93ab25d.

Forsmark et al. sampled the organic soil layer between the intact surface litter and mineral soil at a Norway spruce stand in northern Sweden (64°14′ N, 19°46′ E). The authors of a companion field study identify the location as Svartberget Experimental Forest near Vindeln. Each plot contributed one composite of 30 cores on each visit. The investigators sieved the cores to separate humus and roots, and measured the lipid markers in the humus. A randomized complete-block experiment established in 1996 assigned annual nitrogen inputs of 0, 12.5 or 50 kg N ha⁻¹ yr⁻¹. Twelve plots represented each rate, six of 1,000 m² and six of 2,500 m². The same 36 plots were sampled on June 28–July 1 and September 20–27, 2016. The 72 field composites represent two visits to those plots. The Results give the relative differences between 50 kg N ha⁻¹ yr⁻¹ and unamended plots across the two visits. The plotted treatment means carry standard deviations. The authors found no significant low-input versus control difference for these measures. Table 2 includes block as a random factor, and gives a nitrogen-treatment P = 0.001 for each measure. The sum of 28 phospholipid fatty-acid (PLFA) markers was 25% lower in the high-input plots. Absolute PLFA abundance was normalized per gram of soil carbon. Table 2 gives F = 19.288 for nitrogen and P = 0.676 for nitrogen × season. The fungal PLFA marker 18:2ω6 was 37.5% lower in the high-input plots. Table 2 gives F = 18.884 for nitrogen and P = 0.807 for nitrogen × season. Free ergosterol in the same humus was 30.2% higher in the high-input plots. Table 2 gives F = 8.116 for nitrogen and P = 0.590 for nitrogen × season. The two fungal markers changed in opposite directions. Each is an operational measure of material in the sampled humus. Together they do not establish a unique change in fungal biomass, in carbon mineralization rate or in a taxon’s absolute abundance. The experiment used plots at one forest site.

## Findings

### F1: Boreal forest humus lacks the Svartberget nitrogen addition lipid response

minor / open / confirmed; issue key: svartberget-boreal-humus-microbial-lipids.

After 20 years of nitrogen addition, the high-input plots had lower total and fungal PLFA concentrations and higher free ergosterol than unamended plots. The corresponding low-input comparisons were nonsignificant.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three material-specific field lipid contrasts alongside the existing native studies.

- Retain the existing Swedish recolonization and Finnish wood-ash studies.
- Preserve the plot composite, repeated dates and high-versus-control basis for all three percentages.
- Keep the opposite fungal marker responses and the low-input null distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.68f93ab25d; GOLD node 6028, humus parent and native graphs. | supports | The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Boreal forest/Taiga &gt; Humus directly attests boreal forest humus with one counted organism at node 6028. Its defined parent is ENVO:01000000 humus. The Swedish organic layer was explicitly separated from surface litter, mineral soil and sampled roots. |
| E2 | https://doi.org/10.1016/j.scitotenv.2024.170741; Methods §§2.1–2.3, field design and organic-layer sampling. | supports | Forsmark et al. sampled the organic soil layer between the intact surface litter and mineral soil at a Norway spruce stand in northern Sweden (64°14′ N, 19°46′ E). The authors of a companion field study identify the location as Svartberget Experimental Forest near Vindeln. Each plot contributed one composite of 30 cores on each visit. The investigators sieved the cores to separate humus and roots, and measured the lipid markers in the humus. A randomized complete-block experiment established in 1996 assigned annual nitrogen inputs of 0, 12.5 or 50 kg N ha⁻¹ yr⁻¹. Twelve plots represented each rate, six of 1,000 m² and six of 2,500 m². The same 36 plots were sampled on June 28–July 1 and September 20–27, 2016. The 72 field composites represent two visits to those plots. |
| E3 | https://doi.org/10.1016/j.scitotenv.2024.170741; Results §3.1, Figure 1A,G,H and univariate Table 2. | supports | The Results give the relative differences between 50 kg N ha⁻¹ yr⁻¹ and unamended plots across the two visits. The plotted treatment means carry standard deviations. The authors found no significant low-input versus control difference for these measures. Table 2 includes block as a random factor, and gives a nitrogen-treatment P = 0.001 for each measure. The sum of 28 phospholipid fatty-acid (PLFA) markers was 25% lower in the high-input plots. Absolute PLFA abundance was normalized per gram of soil carbon. Table 2 gives F = 19.288 for nitrogen and P = 0.676 for nitrogen × season. The fungal PLFA marker 18:2ω6 was 37.5% lower in the high-input plots. Table 2 gives F = 18.884 for nitrogen and P = 0.807 for nitrogen × season. Free ergosterol in the same humus was 30.2% higher in the high-input plots. Table 2 gives F = 8.116 for nitrogen and P = 0.590 for nitrogen × season. The two fungal markers changed in opposite directions. Each is an operational measure of material in the sampled humus. Together they do not establish a unique change in fungal biomass, in carbon mineralization rate or in a taxon’s absolute abundance. The experiment used plots at one forest site. |
| E4 | 20261216T100019Z-finnish-boreal-humus-wood-ash; Native Vuorisjärvi pine humus wood-ash review. | supports | The Sala humus recolonization experiment and the Vuorisjärvi wood-ash chemistry comparison remain separate observations. The nitrogen intervention at Svartberget adds a third field experiment with direct measurements of organic-layer lipids. |

## Limits And Additional Notes

- The two fungal markers changed in opposite directions. Each is an operational measure of material in the sampled humus. Together they do not establish a unique change in fungal biomass, in carbon mineralization rate or in a taxon’s absolute abundance. The experiment used plots at one forest site.
- The univariate treatment tests cover three rates. Figure 1 supplies Tukey pairwise comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T152632Z-svartberget-boreal-humus-microbial-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Review nitrogen addition and lipid markers in Svartberget boreal humus
started_at: '2026-12-17T15:21:14.704048Z'
finished_at: '2026-12-17T15:26:32.554873Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the investigators’ typeset article, including the field
    design, sample separation, Figure 1, Results and Table 2. An independent reviewer
    verified the compartment, sample and plot counts, all three relative differences
    and the low-dose and interaction tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 20 years of nitrogen addition, the high-input plots had lower total
  and fungal PLFA concentrations and higher free ergosterol than unamended plots.
  The corresponding low-input comparisons were nonsignificant.
source:
  git_revision: 0ee559b60d77a5ea8b657a0c1cebb488d112a0b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/humus__4ab1afcf.yaml
    sha256: 6916caf45d50b3e2b79ecf126e04144d3bf47218947e4d85ade8ea000d477e17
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
  - path: data/habitats/terrestrial/humus__4ab1afcf.yaml
    sha256: ba7f3bf617d4ae83fa917b4f9c1cd4d2616155c83f5db98e398e4667cdbdfaa5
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
  - path: reviews/structured/20261216T100019Z-finnish-boreal-humus-wood-ash/review.yaml
    sha256: b32e9d31717ced00b45e91637597cb4656ab23660d14aff3b685225ebee7a5ca
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.68f93ab25d
  label: boreal forest humus
  path: data/habitats/terrestrial/humus__4ab1afcf.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
scope:
  description: Assess total PLFA, fungal PLFA and free ergosterol in sieved humus
    from the Swedish field plots.
  selection: The GOLD path Environmental > Terrestrial > Soil > Boreal forest/Taiga
    > Humus directly attests boreal forest humus with one counted organism at node
    6028. Its defined parent is ENVO:01000000 humus. The Swedish organic layer was
    explicitly separated from surface litter, mineral soil and sampled roots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.68f93ab25d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.68f93ab25d
  locator: GOLD node 6028, humus parent and native graphs.
  summary: The GOLD path Environmental > Terrestrial > Soil > Boreal forest/Taiga
    > Humus directly attests boreal forest humus with one counted organism at node
    6028. Its defined parent is ENVO:01000000 humus. The Swedish organic layer was
    explicitly separated from surface litter, mineral soil and sampled roots.
  snapshot_sha256: ba7f3bf617d4ae83fa917b4f9c1cd4d2616155c83f5db98e398e4667cdbdfaa5
  accessed_at: '2026-12-17T15:26:32.554873Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.170741
  locator: Methods §§2.1–2.3, field design and organic-layer sampling.
  summary: Forsmark et al. sampled the organic soil layer between the intact surface
    litter and mineral soil at a Norway spruce stand in northern Sweden (64°14′ N,
    19°46′ E). The authors of a companion field study identify the location as Svartberget
    Experimental Forest near Vindeln. Each plot contributed one composite of 30 cores
    on each visit. The investigators sieved the cores to separate humus and roots,
    and measured the lipid markers in the humus. A randomized complete-block experiment
    established in 1996 assigned annual nitrogen inputs of 0, 12.5 or 50 kg N ha⁻¹
    yr⁻¹. Twelve plots represented each rate, six of 1,000 m² and six of 2,500 m².
    The same 36 plots were sampled on June 28–July 1 and September 20–27, 2016. The
    72 field composites represent two visits to those plots.
  snapshot_sha256: 721249f50d8a34b5dac165c05b11bcec4c5e212b9e83ede7d3ef243f1ad1026d
  accessed_at: '2026-12-17T15:26:32.554873Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.170741
  locator: Results §3.1, Figure 1A,G,H and univariate Table 2.
  summary: The Results give the relative differences between 50 kg N ha⁻¹ yr⁻¹ and
    unamended plots across the two visits. The plotted treatment means carry standard
    deviations. The authors found no significant low-input versus control difference
    for these measures. Table 2 includes block as a random factor, and gives a nitrogen-treatment
    P = 0.001 for each measure. The sum of 28 phospholipid fatty-acid (PLFA) markers
    was 25% lower in the high-input plots. Absolute PLFA abundance was normalized
    per gram of soil carbon. Table 2 gives F = 19.288 for nitrogen and P = 0.676 for
    nitrogen × season. The fungal PLFA marker 18:2ω6 was 37.5% lower in the high-input
    plots. Table 2 gives F = 18.884 for nitrogen and P = 0.807 for nitrogen × season.
    Free ergosterol in the same humus was 30.2% higher in the high-input plots. Table
    2 gives F = 8.116 for nitrogen and P = 0.590 for nitrogen × season. The two fungal
    markers changed in opposite directions. Each is an operational measure of material
    in the sampled humus. Together they do not establish a unique change in fungal
    biomass, in carbon mineralization rate or in a taxon’s absolute abundance. The
    experiment used plots at one forest site.
  snapshot_sha256: d400e7b6103021d447791dc257dce863329e10c09312a8b9036ea6750fa8ce1c
  accessed_at: '2026-12-17T15:26:32.554873Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T100019Z-finnish-boreal-humus-wood-ash
  locator: Native Vuorisjärvi pine humus wood-ash review.
  summary: The Sala humus recolonization experiment and the Vuorisjärvi wood-ash chemistry
    comparison remain separate observations. The nitrogen intervention at Svartberget
    adds a third field experiment with direct measurements of organic-layer lipids.
  snapshot_sha256: b32e9d31717ced00b45e91637597cb4656ab23660d14aff3b685225ebee7a5ca
  accessed_at: '2026-12-17T15:26:32.554873Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/humus__4ab1afcf.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/svartberget-boreal-humus-microbial-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/svartberget-boreal-humus-microbial-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/svartberget-boreal-humus-microbial-lipids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Long-term nitrogen addition and contrasting lipid markers in Svartberget
    boreal humus
  outcome: supported
  summary: Forsmark et al. sampled the organic soil layer between the intact surface
    litter and mineral soil at a Norway spruce stand in northern Sweden (64°14′ N,
    19°46′ E). The authors of a companion field study identify the location as Svartberget
    Experimental Forest near Vindeln. Each plot contributed one composite of 30 cores
    on each visit. The investigators sieved the cores to separate humus and roots,
    and measured the lipid markers in the humus. A randomized complete-block experiment
    established in 1996 assigned annual nitrogen inputs of 0, 12.5 or 50 kg N ha⁻¹
    yr⁻¹. Twelve plots represented each rate, six of 1,000 m² and six of 2,500 m².
    The same 36 plots were sampled on June 28–July 1 and September 20–27, 2016. The
    72 field composites represent two visits to those plots. The Results give the
    relative differences between 50 kg N ha⁻¹ yr⁻¹ and unamended plots across the
    two visits. The plotted treatment means carry standard deviations. The authors
    found no significant low-input versus control difference for these measures. Table
    2 includes block as a random factor, and gives a nitrogen-treatment P = 0.001
    for each measure. The sum of 28 phospholipid fatty-acid (PLFA) markers was 25%
    lower in the high-input plots. Absolute PLFA abundance was normalized per gram
    of soil carbon. Table 2 gives F = 19.288 for nitrogen and P = 0.676 for nitrogen
    × season. The fungal PLFA marker 18:2ω6 was 37.5% lower in the high-input plots.
    Table 2 gives F = 18.884 for nitrogen and P = 0.807 for nitrogen × season. Free
    ergosterol in the same humus was 30.2% higher in the high-input plots. Table 2
    gives F = 8.116 for nitrogen and P = 0.590 for nitrogen × season. The two fungal
    markers changed in opposite directions. Each is an operational measure of material
    in the sampled humus. Together they do not establish a unique change in fungal
    biomass, in carbon mineralization rate or in a taxon’s absolute abundance. The
    experiment used plots at one forest site.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: svartberget-boreal-humus-microbial-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Boreal forest humus lacks the Svartberget nitrogen addition lipid response
  description: After 20 years of nitrogen addition, the high-input plots had lower
    total and fungal PLFA concentrations and higher free ergosterol than unamended
    plots. The corresponding low-input comparisons were nonsignificant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three material-specific field lipid contrasts alongside the
    existing native studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the existing Swedish recolonization and Finnish wood-ash studies.
  - Preserve the plot composite, repeated dates and high-versus-control basis for
    all three percentages.
  - Keep the opposite fungal marker responses and the low-input null distinct.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
limitations:
- The two fungal markers changed in opposite directions. Each is an operational measure
  of material in the sampled humus. Together they do not establish a unique change
  in fungal biomass, in carbon mineralization rate or in a taxon’s absolute abundance.
  The experiment used plots at one forest site.
- The univariate treatment tests cover three rates. Figure 1 supplies Tukey pairwise
  comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T100019Z-finnish-boreal-humus-wood-ash
  relationship: The Sala humus recolonization experiment and the Vuorisjärvi wood-ash
    chemistry comparison remain separate observations. The nitrogen intervention at
    Svartberget adds a third field experiment with direct measurements of organic-layer
    lipids.
```
