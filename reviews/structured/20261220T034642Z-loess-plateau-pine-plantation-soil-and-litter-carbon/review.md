# Leaf-litter carbon in microbial lipids and biomass responses in Chinese pine plantation soil

- Review: 20261220T034642Z-loess-plateau-pine-plantation-soil-and-litter-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T03:45:21.367303Z
- Finished UTC: 2026-12-20T03:46:42.382995Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Carbon from all three litter inputs entered microbial lipids in the upper 20 cm of Chinese pine plantation soil. Mixed litter increased the total topsoil lipid pool above the no-litter control. All three litter treatments increased total microbial biomass carbon at both depths. The study detected differences among litter types in topsoil alone.

## Scope And Provenance

Microbial assimilation of leaf-litter carbon in topsoil and total biomass responses in topsoil and deep soil from Chinese pine plantations at Huai Ping.

Selection: In September 2018 the researchers sampled mineral soil in established Chinese pine plantations on the Loess Plateau. The later laboratory treatments used litter from pine, locust or both. All experimental soil came from the pine plantations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2cedd9f30ade8e9667b6f2ac271aeb483a141408.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ef5c9d42f2 | data/habitats/terrestrial/tree_plantation.yaml | generated | tree plantation soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |

## Scientific And Domain Assessments

### How did added leaf litter contribute carbon to microbial lipids in plantation soil, and how did total microbial biomass vary at two depths?

evidence: supported. Targets: habitatmech:GOLD.ef5c9d42f2.

Carbon from all three litter inputs entered microbial lipids in the upper 20 cm of Chinese pine plantation soil. Mixed litter increased the total topsoil lipid pool above the no-litter control. All three litter treatments increased total microbial biomass carbon at both depths. The study detected differences among litter types in topsoil alone.

## Findings

### F1: The plantation soil record lacks the Huai Ping litter-carbon tracer and its depth-specific biomass results.

minor / open / confirmed; issue key: loess-plateau-pine-plantation-soil-and-litter-carbon.

Carbon from all three litter inputs entered microbial lipids in the upper 20 cm of Chinese pine plantation soil. Mixed litter increased the total topsoil lipid pool above the no-litter control. All three litter treatments increased total microbial biomass carbon at both depths. The study detected differences among litter types in topsoil alone.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Huai Ping plantation soil experiment, its topsoil lipid tracer result, its measured lipid pool and the separate biomass responses at two depths.

- Verify plantation origin, profile depths, three plot-based treatment replicates and the compositing ambiguity.
- Check day-56 Figure 5 units and the three within-lipid percentage ranges with the no-litter control.
- Verify the treatment groups for total PLFAs in Table 3 and for microbial biomass in both soil depths in Figure 8.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tree_plantation.yaml; Native identity and source attestation | supports | In September 2018 the researchers sampled mineral soil in established Chinese pine plantations on the Loess Plateau. The later laboratory treatments used litter from pine, locust or both. All experimental soil came from the pine plantations. |
| E2 | https://doi.org/10.3390/f12020170; §§2.1 and 2.3, field design, preparation and treatment allocation. | supports | Zhang and colleagues collected 0–20 cm and 60–80 cm soil from three 20 × 20 m plots in 40-year-old Chinese pine plantations at Huai Ping, Shaanxi. Three profiles were sampled per plot. At each depth, soil received carbon-13-labelled Chinese pine litter, locust litter, a mixture of both, or no litter. The authors specify three treatment replicates based on the plots. Their account of compositing within plots also reports nine composites per depth. |
| E3 | https://doi.org/10.3390/f12020170; §2.4, Eq. 1; §3.4, carbon within 16:0, 18:1ω9c and 18:1ω7c; day-56 Figure 5a–c, topsoil only. | supports | After 56 days, the 0–20 cm soil contained litter-derived carbon in microbial phospholipid fatty acids. Across the three litter treatments, estimated litter-derived shares of the carbon in 16:0, 18:1ω9c and 18:1ω7c were 66.70–86.63%, 68.04–91.38% and 53.39–64.67%, respectively. The authors compared the isotope composition of each lipid with its no-litter control. Figure 5 plots the litter- and soil-derived portions in nmol per g soil. The percentages in Results are shares within each lipid. The sample from 60–80 cm yielded insufficient lipid signal for this comparison. |
| E4 | https://doi.org/10.3390/f12020170; §§2.4 and 3.4, Table 3 total PLFAs column, CK-T/PTT/RPT/PRT. | supports | At day 56, total phospholipid fatty acids in topsoil were 64.75 ± 16.30, 92.86 ± 13.00, 95.94 ± 21.50 and 105.64 ± 22.17 nmol per g soil in the no-litter, pine, locust and mixed treatments, respectively (means ± SD). Table 3 assigns the letters b, ab, ab and a. Mixed litter therefore exceeded the control at P &lt; 0.05. The single-litter means share a letter with both. |
| E5 | https://doi.org/10.3390/f12020170; §§2.5, 3.5 and Figure 8, topsoil bars. | supports | Figure 8 gives day-56 topsoil microbial biomass carbon of approximately 102, 194, 213 and 236 mg C per kg soil under no litter, pine litter, locust litter and their mixture, respectively (letters c, b, b and a, P &lt; 0.05). The authors report 131.15% more biomass carbon with mixed litter than in the control. Fumigation-extraction estimates total microbial biomass C at harvest. |
| E6 | https://doi.org/10.3390/f12020170; §§2.5, 3.5 and Figure 8, deep-soil bars. | supports | At 60–80 cm, the corresponding day-56 microbial biomass carbon estimates were approximately 20, 86, 89 and 109 mg C per kg soil for no litter, pine, locust and mixed litter, respectively. Each litter treatment exceeded the no-litter control, and the source detected no difference among the three litter types (Figure 8 groups d, c, c and c, P &lt; 0.05). These are whole biomass C estimates in the deep soil. |

## Limits And Additional Notes

- The experiment describes three plot-based replicates for each treatment. It also describes compositing within the three plots and reports nine composites per depth, leaving the mapping of the individual field samples to jars unresolved.
- The lipid fractions apply to individual fatty acids after 56 days in topsoil. Carbon may pass among community members, and lipid-marker overlap limits attribution to a particular microbial group. The source did not report a deep-soil isotope comparison.
- Equation 1 identifies its labelled endmember as carbon dioxide while interpreting the result as the litter contribution. Table 1 reports the litter isotope compositions. The published fractions are retained without independent recalculation or a claim that the full litter input was recovered.
- Fig. 5 gives no test of differences between individual litter-derived percentages. Total microbial biomass C measured at both depths includes carbon from multiple sources.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T034642Z-loess-plateau-pine-plantation-soil-and-litter-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Leaf-litter carbon in microbial lipids and biomass responses in Chinese pine
  plantation soil
started_at: '2026-12-20T03:45:21.367303Z'
finished_at: '2026-12-20T03:46:42.382995Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers compared the published field design, isotope mixing
    model, Table 3 and plotted treatment values in Figures 5 and 8. The three named
    lipid ranges were checked against the journal original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Carbon from all three litter inputs entered microbial lipids in the upper
  20 cm of Chinese pine plantation soil. Mixed litter increased the total topsoil
  lipid pool above the no-litter control. All three litter treatments increased total
  microbial biomass carbon at both depths. The study detected differences among litter
  types in topsoil alone.
source:
  git_revision: 2cedd9f30ade8e9667b6f2ac271aeb483a141408
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tree_plantation.yaml
    sha256: 581828b11e333ac6d5a67ff7aee67c7d634f3488785a30384f482569f6051f14
    role: target
  - path: reviews/structured/20261218T193304Z-rabbit-island-plantation-soil-and-processed-biosolids/review.yaml
    sha256: b3aff3cac3d32d2ef5fc4323f53d1d571e73a7fd266c1628a2db1599e9d531d5
    role: context
targets:
- target_id: habitatmech:GOLD.ef5c9d42f2
  label: tree plantation soil
  path: data/habitats/terrestrial/tree_plantation.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
scope:
  description: Microbial assimilation of leaf-litter carbon in topsoil and total biomass
    responses in topsoil and deep soil from Chinese pine plantations at Huai Ping.
  selection: In September 2018 the researchers sampled mineral soil in established
    Chinese pine plantations on the Loess Plateau. The later laboratory treatments
    used litter from pine, locust or both. All experimental soil came from the pine
    plantations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ef5c9d42f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tree_plantation.yaml
  locator: Native identity and source attestation
  summary: In September 2018 the researchers sampled mineral soil in established Chinese
    pine plantations on the Loess Plateau. The later laboratory treatments used litter
    from pine, locust or both. All experimental soil came from the pine plantations.
  snapshot_sha256: 581828b11e333ac6d5a67ff7aee67c7d634f3488785a30384f482569f6051f14
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/f12020170
  locator: §§2.1 and 2.3, field design, preparation and treatment allocation.
  summary: Zhang and colleagues collected 0–20 cm and 60–80 cm soil from three 20
    × 20 m plots in 40-year-old Chinese pine plantations at Huai Ping, Shaanxi. Three
    profiles were sampled per plot. At each depth, soil received carbon-13-labelled
    Chinese pine litter, locust litter, a mixture of both, or no litter. The authors
    specify three treatment replicates based on the plots. Their account of compositing
    within plots also reports nine composites per depth.
  snapshot_sha256: e973c70938a0437653a7d560771e8fb208c1f7e8a0b6d606a218659fbac8a557
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f12020170
  locator: §2.4, Eq. 1; §3.4, carbon within 16:0, 18:1ω9c and 18:1ω7c; day-56 Figure
    5a–c, topsoil only.
  summary: After 56 days, the 0–20 cm soil contained litter-derived carbon in microbial
    phospholipid fatty acids. Across the three litter treatments, estimated litter-derived
    shares of the carbon in 16:0, 18:1ω9c and 18:1ω7c were 66.70–86.63%, 68.04–91.38%
    and 53.39–64.67%, respectively. The authors compared the isotope composition of
    each lipid with its no-litter control. Figure 5 plots the litter- and soil-derived
    portions in nmol per g soil. The percentages in Results are shares within each
    lipid. The sample from 60–80 cm yielded insufficient lipid signal for this comparison.
  snapshot_sha256: e973c70938a0437653a7d560771e8fb208c1f7e8a0b6d606a218659fbac8a557
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/f12020170
  locator: §§2.4 and 3.4, Table 3 total PLFAs column, CK-T/PTT/RPT/PRT.
  summary: At day 56, total phospholipid fatty acids in topsoil were 64.75 ± 16.30,
    92.86 ± 13.00, 95.94 ± 21.50 and 105.64 ± 22.17 nmol per g soil in the no-litter,
    pine, locust and mixed treatments, respectively (means ± SD). Table 3 assigns
    the letters b, ab, ab and a. Mixed litter therefore exceeded the control at P
    < 0.05. The single-litter means share a letter with both.
  snapshot_sha256: e973c70938a0437653a7d560771e8fb208c1f7e8a0b6d606a218659fbac8a557
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/f12020170
  locator: §§2.5, 3.5 and Figure 8, topsoil bars.
  summary: Figure 8 gives day-56 topsoil microbial biomass carbon of approximately
    102, 194, 213 and 236 mg C per kg soil under no litter, pine litter, locust litter
    and their mixture, respectively (letters c, b, b and a, P < 0.05). The authors
    report 131.15% more biomass carbon with mixed litter than in the control. Fumigation-extraction
    estimates total microbial biomass C at harvest.
  snapshot_sha256: e973c70938a0437653a7d560771e8fb208c1f7e8a0b6d606a218659fbac8a557
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/f12020170
  locator: §§2.5, 3.5 and Figure 8, deep-soil bars.
  summary: At 60–80 cm, the corresponding day-56 microbial biomass carbon estimates
    were approximately 20, 86, 89 and 109 mg C per kg soil for no litter, pine, locust
    and mixed litter, respectively. Each litter treatment exceeded the no-litter control,
    and the source detected no difference among the three litter types (Figure 8 groups
    d, c, c and c, P < 0.05). These are whole biomass C estimates in the deep soil.
  snapshot_sha256: e973c70938a0437653a7d560771e8fb208c1f7e8a0b6d606a218659fbac8a557
  accessed_at: '2026-12-20T03:46:42.382995Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tree_plantation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/loess-plateau-pine-plantation-soil-and-litter-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/loess-plateau-pine-plantation-soil-and-litter-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/loess-plateau-pine-plantation-soil-and-litter-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did added leaf litter contribute carbon to microbial lipids in plantation
    soil, and how did total microbial biomass vary at two depths?
  outcome: supported
  summary: Carbon from all three litter inputs entered microbial lipids in the upper
    20 cm of Chinese pine plantation soil. Mixed litter increased the total topsoil
    lipid pool above the no-litter control. All three litter treatments increased
    total microbial biomass carbon at both depths. The study detected differences
    among litter types in topsoil alone.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: loess-plateau-pine-plantation-soil-and-litter-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The plantation soil record lacks the Huai Ping litter-carbon tracer and its
    depth-specific biomass results.
  description: Carbon from all three litter inputs entered microbial lipids in the
    upper 20 cm of Chinese pine plantation soil. Mixed litter increased the total
    topsoil lipid pool above the no-litter control. All three litter treatments increased
    total microbial biomass carbon at both depths. The study detected differences
    among litter types in topsoil alone.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Huai Ping plantation soil experiment, its topsoil lipid tracer
    result, its measured lipid pool and the separate biomass responses at two depths.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify plantation origin, profile depths, three plot-based treatment replicates
    and the compositing ambiguity.
  - Check day-56 Figure 5 units and the three within-lipid percentage ranges with
    the no-litter control.
  - Verify the treatment groups for total PLFAs in Table 3 and for microbial biomass
    in both soil depths in Figure 8.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
limitations:
- The experiment describes three plot-based replicates for each treatment. It also
  describes compositing within the three plots and reports nine composites per depth,
  leaving the mapping of the individual field samples to jars unresolved.
- The lipid fractions apply to individual fatty acids after 56 days in topsoil. Carbon
  may pass among community members, and lipid-marker overlap limits attribution to
  a particular microbial group. The source did not report a deep-soil isotope comparison.
- Equation 1 identifies its labelled endmember as carbon dioxide while interpreting
  the result as the litter contribution. Table 1 reports the litter isotope compositions.
  The published fractions are retained without independent recalculation or a claim
  that the full litter input was recovered.
- Fig. 5 gives no test of differences between individual litter-derived percentages.
  Total microbial biomass C measured at both depths includes carbon from multiple
  sources.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T193304Z-rabbit-island-plantation-soil-and-processed-biosolids
  relationship: follows_up
```
