# Microbial richness and community composition in frozen palsa peat of the Hudson Bay Lowlands

- Review: 20261219T053451Z-hudson-bay-wetland-permafrost-peat-and-microbial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:33:13.521046Z
- Finished UTC: 2026-12-19T05:34:51.706400Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Peat collected frozen beneath five Ontario palsa fields had a median pre-incubation Chao1 richness estimate near 340 and a median Shannon index near 4.5. The investigators also compared the frozen-source community with overlying active-layer and nearby thermokarst fen communities before and after incubation.

## Scope And Provenance

Pre-incubation field-frozen peat community in wetland permafrost, with separate active-layer and fen comparators and subsequent laboratory measurements.

Selection: The GOLD path and native definition specify permafrost beneath a wetland. The investigators directly sampled frozen peat below the thaw boundary in palsa peatlands. Existing gas-incubation and thermometry graphs provide no community diversity measurements on field-frozen wetland soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 67164b971f210f6e0d32ce021c9be9ea0e8e0a02.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d092784ef | data/habitats/terrestrial/permafrost__b91065f7.yaml | generated | wetland permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |

## Scientific And Domain Assessments

### Microbial richness and community composition in frozen palsa peat of the Hudson Bay Lowlands

evidence: supported. Targets: habitatmech:GOLD.6d092784ef.

In continuous permafrost near Hudson Bay, Ontario, Kirkwood and colleagues sampled one palsa apiece in five peatland fields about 10 km apart. In late August, the active layer was thawed to 32–45 cm. The underlying peat contained segregated ice and was cored down to mineral sediment, reaching a maximum depth of 91 cm. Figure 5 includes microbial community measurements on this field-frozen peat before incubation. Measurements in active-layer and nearby thermokarst fen peat supply the field comparators. In Fig. 5A, the median pre-incubation Chao1 estimates were approximately 340 in field-frozen palsa peat, 285 in the overlying active layer and 315 in thermokarst fen peat. In the permafrost group after 225 days of incubation, the median was approximately 330. The figure displays boxplots of the 16S marker-based estimates. The reported post-incubation ANOVA across all three materials gave F=7.06 and P=.001. The paper gives no separate before–after test for the permafrost group. In Fig. 5B, median pre-incubation Shannon diversity was approximately 4.5 for permafrost, 4.85 for active-layer and 4.9 for fen peat. The permafrost median after 225 days of incubation was also approximately 4.5. The reported before–after comparison across peat materials had P=.09. The graph uses the field group labels printed on the figure. The authors did not report the number of retained microbial profiles for each individual field material. Across the three peat materials, Bray–Curtis community composition differed by peat type (PERMANOVA R²=.16, P&lt;.001). The pre/post-incubation comparison had R²=.02 and P&lt;.001, a small share of compositional variation. The incubation-temperature comparison had R²=.013 and P=.07. Figure 6A includes pre- and post-incubation samples; Fig. 6B shows only the post-incubation communities, with clearer separation of the active layer than of the permafrost and fen groups. The ordination stress was .1569. These tests span peat classes and do not provide a permafrost-specific test or a field thaw trajectory.

## Findings

### F1: Existing wetland permafrost graphs lack community measurements from field-frozen material

minor / open / confirmed; issue key: hudson-bay-wetland-permafrost-peat-and-microbial-community.

Peat collected frozen beneath five Ontario palsa fields had a median pre-incubation Chao1 richness estimate near 340 and a median Shannon index near 4.5. The investigators also compared the frozen-source community with overlying active-layer and nearby thermokarst fen communities before and after incubation.

## Recommended Actions And Acceptance Checks

### ACT1

Add field peat microbial richness, diversity and composition, retaining the inferential scope of the reported laboratory comparisons.

- Keep the sampled frozen peat distinct from the thawed active layer and adjacent fen.
- Bind the approximate permafrost medians to the original Figure 5 boxes.
- Retain reported significant and nonsignificant whole-community comparisons with their pooled scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost__b91065f7.yaml; GOLD ecosystem 4234, wetland permafrost definition and prior graphs | supports | The two prior graphs measure Barrow soil headspace gas and Kursflaket field temperatures and estimated permafrost thickness. |
| E2 | https://doi.org/10.1029/2021GB006954; Sections 2.1–2.2 and 2.5, five palsa fields, frozen core and separate active-layer and fen samples; Fig. 5 | supports | In continuous permafrost near Hudson Bay, Ontario, Kirkwood and colleagues sampled one palsa apiece in five peatland fields about 10 km apart. In late August, the active layer was thawed to 32–45 cm. The underlying peat contained segregated ice and was cored down to mineral sediment, reaching a maximum depth of 91 cm. Figure 5 includes microbial community measurements on this field-frozen peat before incubation. Measurements in active-layer and nearby thermokarst fen peat supply the field comparators. |
| E3 | https://doi.org/10.1029/2021GB006954; Fig. 5A boxplot medians before and after incubation; Results §3.3.1 ANOVA across post-incubation peat types | supports | In Fig. 5A, the median pre-incubation Chao1 estimates were approximately 340 in field-frozen palsa peat, 285 in the overlying active layer and 315 in thermokarst fen peat. In the permafrost group after 225 days of incubation, the median was approximately 330. The figure displays boxplots of the 16S marker-based estimates. The reported post-incubation ANOVA across all three materials gave F=7.06 and P=.001. The paper gives no separate before–after test for the permafrost group. |
| E4 | https://doi.org/10.1029/2021GB006954; Fig. 5B, Shannon boxplots by material and sampling time; §3.3.1 before–after comparison | supports | In Fig. 5B, median pre-incubation Shannon diversity was approximately 4.5 for permafrost, 4.85 for active-layer and 4.9 for fen peat. The permafrost median after 225 days of incubation was also approximately 4.5. The reported before–after comparison across peat materials had P=.09. The graph uses the field group labels printed on the figure. The authors did not report the number of retained microbial profiles for each individual field material. |
| E5 | https://doi.org/10.1029/2021GB006954; Fig. 6A–B captions, Results §3.3.2, whole-community dissimilarity, three PERMANOVA effects and their scope | supports | Across the three peat materials, Bray–Curtis community composition differed by peat type (PERMANOVA R²=.16, P&lt;.001). The pre/post-incubation comparison had R²=.02 and P&lt;.001, a small share of compositional variation. The incubation-temperature comparison had R²=.013 and P=.07. Figure 6A includes pre- and post-incubation samples; Fig. 6B shows only the post-incubation communities, with clearer separation of the active layer than of the permafrost and fen groups. The ordination stress was .1569. These tests span peat classes and do not provide a permafrost-specific test or a field thaw trajectory. |

## Limits And Additional Notes

- Natural material contrasts span five fields. Core depth intervals are nested within fields. The investigators give no permafrost-only test or retained community sample size by peat class.
- The Chao1 and Shannon medians are approximate readings of the original boxplots. The workbook lacks a link from the community codes to field sites and depths, so its ten chemically identified permafrost intervals cannot establish an independent sample count for this plot.
- The published PERMANOVAs cover all three materials. These marker-based measurements describe community structure and diversity. The incubation contrasts describe field-derived samples after 225 days in the laboratory.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T053451Z-hudson-bay-wetland-permafrost-peat-and-microbial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial richness and community composition in frozen palsa peat of the Hudson
  Bay Lowlands
started_at: '2026-12-19T05:33:13.521046Z'
finished_at: '2026-12-19T05:34:51.706400Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked field-frozen material, Figure
    5 permafrost boxplot medians, Figure 6 statistics and the missing sample-to-site
    key in the archived community sheets.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Peat collected frozen beneath five Ontario palsa fields had a median pre-incubation
  Chao1 richness estimate near 340 and a median Shannon index near 4.5. The investigators
  also compared the frozen-source community with overlying active-layer and nearby
  thermokarst fen communities before and after incubation.
source:
  git_revision: 67164b971f210f6e0d32ce021c9be9ea0e8e0a02
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__b91065f7.yaml
    sha256: 6d95ae98903d73364915734315faa3e35c5320dfd432b21f8ef02e846b2fe080
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T095753Z-kursflaket-wetland-permafrost/review.yaml
    sha256: 7dabc74746a7cd66d222eeec5a3cfb6adde212a250a6455d1dbf7d22b7444930
    role: context
targets:
- target_id: habitatmech:GOLD.6d092784ef
  label: wetland permafrost
  path: data/habitats/terrestrial/permafrost__b91065f7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
scope:
  description: Pre-incubation field-frozen peat community in wetland permafrost, with
    separate active-layer and fen comparators and subsequent laboratory measurements.
  selection: The GOLD path and native definition specify permafrost beneath a wetland.
    The investigators directly sampled frozen peat below the thaw boundary in palsa
    peatlands. Existing gas-incubation and thermometry graphs provide no community
    diversity measurements on field-frozen wetland soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d092784ef
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost__b91065f7.yaml
  locator: GOLD ecosystem 4234, wetland permafrost definition and prior graphs
  summary: The two prior graphs measure Barrow soil headspace gas and Kursflaket field
    temperatures and estimated permafrost thickness.
  snapshot_sha256: 6d95ae98903d73364915734315faa3e35c5320dfd432b21f8ef02e846b2fe080
  accessed_at: '2026-12-19T05:34:51.706400Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2021GB006954
  locator: Sections 2.1–2.2 and 2.5, five palsa fields, frozen core and separate active-layer
    and fen samples; Fig. 5
  summary: In continuous permafrost near Hudson Bay, Ontario, Kirkwood and colleagues
    sampled one palsa apiece in five peatland fields about 10 km apart. In late August,
    the active layer was thawed to 32–45 cm. The underlying peat contained segregated
    ice and was cored down to mineral sediment, reaching a maximum depth of 91 cm.
    Figure 5 includes microbial community measurements on this field-frozen peat before
    incubation. Measurements in active-layer and nearby thermokarst fen peat supply
    the field comparators.
  snapshot_sha256: 7e951383ccc4d35caf0bba62818770a359d9144365e0dd31c123df7f09330c13
  accessed_at: '2026-12-19T05:34:51.706400Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2021GB006954
  locator: Fig. 5A boxplot medians before and after incubation; Results §3.3.1 ANOVA
    across post-incubation peat types
  summary: In Fig. 5A, the median pre-incubation Chao1 estimates were approximately
    340 in field-frozen palsa peat, 285 in the overlying active layer and 315 in thermokarst
    fen peat. In the permafrost group after 225 days of incubation, the median was
    approximately 330. The figure displays boxplots of the 16S marker-based estimates.
    The reported post-incubation ANOVA across all three materials gave F=7.06 and
    P=.001. The paper gives no separate before–after test for the permafrost group.
  snapshot_sha256: 7e951383ccc4d35caf0bba62818770a359d9144365e0dd31c123df7f09330c13
  accessed_at: '2026-12-19T05:34:51.706400Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2021GB006954
  locator: Fig. 5B, Shannon boxplots by material and sampling time; §3.3.1 before–after
    comparison
  summary: In Fig. 5B, median pre-incubation Shannon diversity was approximately 4.5
    for permafrost, 4.85 for active-layer and 4.9 for fen peat. The permafrost median
    after 225 days of incubation was also approximately 4.5. The reported before–after
    comparison across peat materials had P=.09. The graph uses the field group labels
    printed on the figure. The authors did not report the number of retained microbial
    profiles for each individual field material.
  snapshot_sha256: 7e951383ccc4d35caf0bba62818770a359d9144365e0dd31c123df7f09330c13
  accessed_at: '2026-12-19T05:34:51.706400Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2021GB006954
  locator: Fig. 6A–B captions, Results §3.3.2, whole-community dissimilarity, three
    PERMANOVA effects and their scope
  summary: Across the three peat materials, Bray–Curtis community composition differed
    by peat type (PERMANOVA R²=.16, P<.001). The pre/post-incubation comparison had
    R²=.02 and P<.001, a small share of compositional variation. The incubation-temperature
    comparison had R²=.013 and P=.07. Figure 6A includes pre- and post-incubation
    samples; Fig. 6B shows only the post-incubation communities, with clearer separation
    of the active layer than of the permafrost and fen groups. The ordination stress
    was .1569. These tests span peat classes and do not provide a permafrost-specific
    test or a field thaw trajectory.
  snapshot_sha256: 7e951383ccc4d35caf0bba62818770a359d9144365e0dd31c123df7f09330c13
  accessed_at: '2026-12-19T05:34:51.706400Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__b91065f7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hudson-bay-wetland-permafrost-peat-and-microbial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hudson-bay-wetland-permafrost-peat-and-microbial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hudson-bay-wetland-permafrost-peat-and-microbial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial richness and community composition in frozen palsa peat of the
    Hudson Bay Lowlands
  outcome: supported
  summary: In continuous permafrost near Hudson Bay, Ontario, Kirkwood and colleagues
    sampled one palsa apiece in five peatland fields about 10 km apart. In late August,
    the active layer was thawed to 32–45 cm. The underlying peat contained segregated
    ice and was cored down to mineral sediment, reaching a maximum depth of 91 cm.
    Figure 5 includes microbial community measurements on this field-frozen peat before
    incubation. Measurements in active-layer and nearby thermokarst fen peat supply
    the field comparators. In Fig. 5A, the median pre-incubation Chao1 estimates were
    approximately 340 in field-frozen palsa peat, 285 in the overlying active layer
    and 315 in thermokarst fen peat. In the permafrost group after 225 days of incubation,
    the median was approximately 330. The figure displays boxplots of the 16S marker-based
    estimates. The reported post-incubation ANOVA across all three materials gave
    F=7.06 and P=.001. The paper gives no separate before–after test for the permafrost
    group. In Fig. 5B, median pre-incubation Shannon diversity was approximately 4.5
    for permafrost, 4.85 for active-layer and 4.9 for fen peat. The permafrost median
    after 225 days of incubation was also approximately 4.5. The reported before–after
    comparison across peat materials had P=.09. The graph uses the field group labels
    printed on the figure. The authors did not report the number of retained microbial
    profiles for each individual field material. Across the three peat materials,
    Bray–Curtis community composition differed by peat type (PERMANOVA R²=.16, P<.001).
    The pre/post-incubation comparison had R²=.02 and P<.001, a small share of compositional
    variation. The incubation-temperature comparison had R²=.013 and P=.07. Figure
    6A includes pre- and post-incubation samples; Fig. 6B shows only the post-incubation
    communities, with clearer separation of the active layer than of the permafrost
    and fen groups. The ordination stress was .1569. These tests span peat classes
    and do not provide a permafrost-specific test or a field thaw trajectory.
  target_ids:
  - habitatmech:GOLD.6d092784ef
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hudson-bay-wetland-permafrost-peat-and-microbial-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Existing wetland permafrost graphs lack community measurements from field-frozen
    material
  description: Peat collected frozen beneath five Ontario palsa fields had a median
    pre-incubation Chao1 richness estimate near 340 and a median Shannon index near
    4.5. The investigators also compared the frozen-source community with overlying
    active-layer and nearby thermokarst fen communities before and after incubation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.6d092784ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field peat microbial richness, diversity and composition, retaining
    the inferential scope of the reported laboratory comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the sampled frozen peat distinct from the thawed active layer and adjacent
    fen.
  - Bind the approximate permafrost medians to the original Figure 5 boxes.
  - Retain reported significant and nonsignificant whole-community comparisons with
    their pooled scope.
  target_ids:
  - habitatmech:GOLD.6d092784ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
limitations:
- Natural material contrasts span five fields. Core depth intervals are nested within
  fields. The investigators give no permafrost-only test or retained community sample
  size by peat class.
- The Chao1 and Shannon medians are approximate readings of the original boxplots.
  The workbook lacks a link from the community codes to field sites and depths, so
  its ten chemically identified permafrost intervals cannot establish an independent
  sample count for this plot.
- The published PERMANOVAs cover all three materials. These marker-based measurements
  describe community structure and diversity. The incubation contrasts describe field-derived
  samples after 225 days in the laboratory.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T095753Z-kursflaket-wetland-permafrost
  relationship: follows_up
```
