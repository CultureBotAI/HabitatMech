# Bacterial communities and enzyme activity across the sand at Biloxi East Beach

- Review: 20261219T051313Z-biloxi-sea-coast-sand-and-bacterial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:11:18.611361Z
- Finished UTC: 2026-12-19T05:13:13.085180Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On four transects from the upper beach to submerged sand, overall bacterial composition differed with surface position and with depth at the middle of the beach. The adjusted tests did not distinguish any individual pair of positions or depths. Richness varied across the beach and showed no detectable depth difference.

## Scope And Provenance

Whole-community measurements in the dry and intertidal sand of a documented sea coast, including submerged sand as a comparator.

Selection: The native ENVO term covers the coastal region from the sea inland. Figure 1 places the dry and mid-beach samples in its landward sandy beach. Existing graphs treat a separate oxygen-consumption experiment and hurricane beach erosion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 14e33a152ce6072cbc131446725ac183c6b17102.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000303 | data/habitats/terrestrial/sea_coast.yaml | generated | sea coast |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000303 | The native validation passed. |
| overlay | passed | True | ENVO:00000303 | The native validation passed. |
| strict | passed | True | ENVO:00000303 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial communities and enzyme activity across the sand at Biloxi East Beach

evidence: supported. Targets: ENVO:00000303.

Basha and colleagues sampled four parallel transects 5 m apart at one Mississippi Gulf Coast beach on 7 August 2024. Each transect started on the dry upper beach and ended in fully submerged sand 10 m seaward. They collected 20 surface samples at five positions and 16 additional samples at depths of 0.1 to 0.4 m below the central position. The same 5 m surface samples appear in the horizontal and vertical comparisons. The landward beach sand locates this study in the sea coast. The submerged endpoint is an adjacent comparison. Bray–Curtis community composition differed among the five surface positions (PERMANOVA F(4,14)=9.33, R²=.73, P&lt;.001) and across five depths at the 5 m position (F(4,15)=5.06, R²=.57, P&lt;.001). No individual pair of positions or depths had adjusted P≤.05. The combined comparison gave F(8,23)=8.28, R²=.70, P&lt;.001, with no detected transect difference. These are spatial associations on one visit. At 0, 5 and 10 m, the approximate median inverse Simpson index was 95, 435 and 400, and observed richness was about 1,170, 1,800 and 1,720 bacterial sequence variants per 6,773 reads. Both varied among surface positions (F(4,14)=34.3 and 10.2, both P&lt;.001). The central depth series had median inverse Simpson values near 435 at the surface and 310 at 0.4 m (depth F(4,15)=15.9, P&lt;.001). Depth differences in richness and differences among transects in either index were nonsignificant. The plotted central lines are medians with interquartile boxes. Mean potential phenol oxidase activity in surface sand at 0, 5 and 10 m was approximately 4, 38 and 13 nmol substrate consumed per hour per gram dry sand. At the central position, the mean declined to about 8 at 0.4 m depth. The position and depth tests gave F(4,14)=36.9 and F(4,15)=23.9, both P&lt;.001. Figure 3 shows standard errors. The linear tests of activity against measured sand moisture were nonsignificant for each assayed enzyme. The activity assay uses the bulk sand and does not distinguish contributing organisms.

## Findings

### F1: The existing sea coast graphs lack a whole-community field measurement across a sampled beach

minor / open / confirmed; issue key: biloxi-sea-coast-sand-and-bacterial-community.

On four transects from the upper beach to submerged sand, overall bacterial composition differed with surface position and with depth at the middle of the beach. The adjusted tests did not distinguish any individual pair of positions or depths. Richness varied across the beach and showed no detectable depth difference.

## Recommended Actions And Acceptance Checks

### ACT1

Add field sand community composition, observed diversity and bulk enzyme activity along the beach transects.

- Place the landward beach sand and the submerged comparator explicitly in the shore cross-section.
- Retain the significant omnibus terms and the nonsignificant adjusted comparisons.
- Check the directly plotted diversity and activity estimates, denominator, and independent field units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sea_coast.yaml; ENVO sea coast definition, 79 PREGO taxon assertions and two existing graphs | supports | The two preceding studies address an experimental oxygen response and the physical storm response of a coast. |
| E2 | https://doi.org/10.3390/coasts5030034; Section 2.1 and Fig. 1B, coastal study footprint, transects, surface material and central depth series | supports | Basha and colleagues sampled four parallel transects 5 m apart at one Mississippi Gulf Coast beach on 7 August 2024. Each transect started on the dry upper beach and ended in fully submerged sand 10 m seaward. They collected 20 surface samples at five positions and 16 additional samples at depths of 0.1 to 0.4 m below the central position. The same 5 m surface samples appear in the horizontal and vertical comparisons. The landward beach sand locates this study in the sea coast. The submerged endpoint is an adjacent comparison. |
| E3 | https://doi.org/10.3390/coasts5030034; Section 3 and Fig. 4, Bray–Curtis PERMANOVA across position and depth, and adjusted pairwise results | supports | Bray–Curtis community composition differed among the five surface positions (PERMANOVA F(4,14)=9.33, R²=.73, P&lt;.001) and across five depths at the 5 m position (F(4,15)=5.06, R²=.57, P&lt;.001). No individual pair of positions or depths had adjusted P≤.05. The combined comparison gave F(8,23)=8.28, R²=.70, P&lt;.001, with no detected transect difference. These are spatial associations on one visit. |
| E4 | https://doi.org/10.3390/coasts5030034; Fig. 6A–D and associated Results, within-sample diversity and richness by position and depth; section 2.3 for normalized read depth | supports | At 0, 5 and 10 m, the approximate median inverse Simpson index was 95, 435 and 400, and observed richness was about 1,170, 1,800 and 1,720 bacterial sequence variants per 6,773 reads. Both varied among surface positions (F(4,14)=34.3 and 10.2, both P&lt;.001). The central depth series had median inverse Simpson values near 435 at the surface and 310 at 0.4 m (depth F(4,15)=15.9, P&lt;.001). Depth differences in richness and differences among transects in either index were nonsignificant. The plotted central lines are medians with interquartile boxes. |
| E5 | https://doi.org/10.3390/coasts5030034; Fig. 3A–B, phenol oxidase mean and SE, section 2.2 for dry-sand denominator, and section 3 for omnibus and moisture tests | supports | Mean potential phenol oxidase activity in surface sand at 0, 5 and 10 m was approximately 4, 38 and 13 nmol substrate consumed per hour per gram dry sand. At the central position, the mean declined to about 8 at 0.4 m depth. The position and depth tests gave F(4,14)=36.9 and F(4,15)=23.9, both P&lt;.001. Figure 3 shows standard errors. The linear tests of activity against measured sand moisture were nonsignificant for each assayed enzyme. The activity assay uses the bulk sand and does not distinguish contributing organisms. |

## Limits And Additional Notes

- Four nearby transects were sampled once at one beach. The submerged endpoint is a comparator to the landward sea coast. The shared central surface positions enter both comparisons.
- PERMANOVA establishes an overall difference. Every adjusted pairwise community-composition comparison was nonsignificant. The surface and depth omnibus tests retain their printed denominator degrees of freedom.
- Medians and enzyme means read from figures are approximate. Richness counts are observed variants at a standardized read depth. Substrate activity is a whole-sand assay, and the study did not isolate a causal effect of water content.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T051313Z-biloxi-sea-coast-sand-and-bacterial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial communities and enzyme activity across the sand at Biloxi East Beach
started_at: '2026-12-19T05:11:18.611361Z'
finished_at: '2026-12-19T05:13:13.085180Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readings of the original figures, location, composition
    tests and depth-specific diversity measurements agreed on the individual and omnibus
    tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On four transects from the upper beach to submerged sand, overall bacterial
  composition differed with surface position and with depth at the middle of the beach.
  The adjusted tests did not distinguish any individual pair of positions or depths.
  Richness varied across the beach and showed no detectable depth difference.
source:
  git_revision: 14e33a152ce6072cbc131446725ac183c6b17102
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sea_coast.yaml
    sha256: 89335f5eb7f6a4634f374ca95658018e7fd51834a0556a0d002f08c0cf11d4c8
    role: target
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T083009Z-fire-island-sea-coast-storm-surveys/review.yaml
    sha256: 7e19cd94948b4c1046cbdab140d82c26785f3a3b7c5077e0e10da05e3afe54a3
    role: context
targets:
- target_id: ENVO:00000303
  label: sea coast
  path: data/habitats/terrestrial/sea_coast.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
scope:
  description: Whole-community measurements in the dry and intertidal sand of a documented
    sea coast, including submerged sand as a comparator.
  selection: The native ENVO term covers the coastal region from the sea inland. Figure
    1 places the dry and mid-beach samples in its landward sandy beach. Existing graphs
    treat a separate oxygen-consumption experiment and hurricane beach erosion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000303
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sea_coast.yaml
  locator: ENVO sea coast definition, 79 PREGO taxon assertions and two existing graphs
  summary: The two preceding studies address an experimental oxygen response and the
    physical storm response of a coast.
  snapshot_sha256: 89335f5eb7f6a4634f374ca95658018e7fd51834a0556a0d002f08c0cf11d4c8
  accessed_at: '2026-12-19T05:13:13.085180Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/coasts5030034
  locator: Section 2.1 and Fig. 1B, coastal study footprint, transects, surface material
    and central depth series
  summary: Basha and colleagues sampled four parallel transects 5 m apart at one Mississippi
    Gulf Coast beach on 7 August 2024. Each transect started on the dry upper beach
    and ended in fully submerged sand 10 m seaward. They collected 20 surface samples
    at five positions and 16 additional samples at depths of 0.1 to 0.4 m below the
    central position. The same 5 m surface samples appear in the horizontal and vertical
    comparisons. The landward beach sand locates this study in the sea coast. The
    submerged endpoint is an adjacent comparison.
  snapshot_sha256: 133bf934d26e77b7708a1353dfdd1d553d1e2864d0a74ba9797087614cdb5f37
  accessed_at: '2026-12-19T05:13:13.085180Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/coasts5030034
  locator: Section 3 and Fig. 4, Bray–Curtis PERMANOVA across position and depth,
    and adjusted pairwise results
  summary: Bray–Curtis community composition differed among the five surface positions
    (PERMANOVA F(4,14)=9.33, R²=.73, P<.001) and across five depths at the 5 m position
    (F(4,15)=5.06, R²=.57, P<.001). No individual pair of positions or depths had
    adjusted P≤.05. The combined comparison gave F(8,23)=8.28, R²=.70, P<.001, with
    no detected transect difference. These are spatial associations on one visit.
  snapshot_sha256: 133bf934d26e77b7708a1353dfdd1d553d1e2864d0a74ba9797087614cdb5f37
  accessed_at: '2026-12-19T05:13:13.085180Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/coasts5030034
  locator: Fig. 6A–D and associated Results, within-sample diversity and richness
    by position and depth; section 2.3 for normalized read depth
  summary: At 0, 5 and 10 m, the approximate median inverse Simpson index was 95,
    435 and 400, and observed richness was about 1,170, 1,800 and 1,720 bacterial
    sequence variants per 6,773 reads. Both varied among surface positions (F(4,14)=34.3
    and 10.2, both P<.001). The central depth series had median inverse Simpson values
    near 435 at the surface and 310 at 0.4 m (depth F(4,15)=15.9, P<.001). Depth differences
    in richness and differences among transects in either index were nonsignificant.
    The plotted central lines are medians with interquartile boxes.
  snapshot_sha256: a0d007e114e586f27c1e25edd40fa15648cc5b57607f9433e3c6ea5ad7020cdd
  accessed_at: '2026-12-19T05:13:13.085180Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/coasts5030034
  locator: Fig. 3A–B, phenol oxidase mean and SE, section 2.2 for dry-sand denominator,
    and section 3 for omnibus and moisture tests
  summary: Mean potential phenol oxidase activity in surface sand at 0, 5 and 10 m
    was approximately 4, 38 and 13 nmol substrate consumed per hour per gram dry sand.
    At the central position, the mean declined to about 8 at 0.4 m depth. The position
    and depth tests gave F(4,14)=36.9 and F(4,15)=23.9, both P<.001. Figure 3 shows
    standard errors. The linear tests of activity against measured sand moisture were
    nonsignificant for each assayed enzyme. The activity assay uses the bulk sand
    and does not distinguish contributing organisms.
  snapshot_sha256: e39db479245dc38e956459ee55d55d0f5894541a8e28ede3227226a8d4a3435e
  accessed_at: '2026-12-19T05:13:13.085180Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/biloxi-sea-coast-sand-and-bacterial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/biloxi-sea-coast-sand-and-bacterial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/biloxi-sea-coast-sand-and-bacterial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial communities and enzyme activity across the sand at Biloxi East
    Beach
  outcome: supported
  summary: Basha and colleagues sampled four parallel transects 5 m apart at one Mississippi
    Gulf Coast beach on 7 August 2024. Each transect started on the dry upper beach
    and ended in fully submerged sand 10 m seaward. They collected 20 surface samples
    at five positions and 16 additional samples at depths of 0.1 to 0.4 m below the
    central position. The same 5 m surface samples appear in the horizontal and vertical
    comparisons. The landward beach sand locates this study in the sea coast. The
    submerged endpoint is an adjacent comparison. Bray–Curtis community composition
    differed among the five surface positions (PERMANOVA F(4,14)=9.33, R²=.73, P<.001)
    and across five depths at the 5 m position (F(4,15)=5.06, R²=.57, P<.001). No
    individual pair of positions or depths had adjusted P≤.05. The combined comparison
    gave F(8,23)=8.28, R²=.70, P<.001, with no detected transect difference. These
    are spatial associations on one visit. At 0, 5 and 10 m, the approximate median
    inverse Simpson index was 95, 435 and 400, and observed richness was about 1,170,
    1,800 and 1,720 bacterial sequence variants per 6,773 reads. Both varied among
    surface positions (F(4,14)=34.3 and 10.2, both P<.001). The central depth series
    had median inverse Simpson values near 435 at the surface and 310 at 0.4 m (depth
    F(4,15)=15.9, P<.001). Depth differences in richness and differences among transects
    in either index were nonsignificant. The plotted central lines are medians with
    interquartile boxes. Mean potential phenol oxidase activity in surface sand at
    0, 5 and 10 m was approximately 4, 38 and 13 nmol substrate consumed per hour
    per gram dry sand. At the central position, the mean declined to about 8 at 0.4
    m depth. The position and depth tests gave F(4,14)=36.9 and F(4,15)=23.9, both
    P<.001. Figure 3 shows standard errors. The linear tests of activity against measured
    sand moisture were nonsignificant for each assayed enzyme. The activity assay
    uses the bulk sand and does not distinguish contributing organisms.
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: biloxi-sea-coast-sand-and-bacterial-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing sea coast graphs lack a whole-community field measurement across
    a sampled beach
  description: On four transects from the upper beach to submerged sand, overall bacterial
    composition differed with surface position and with depth at the middle of the
    beach. The adjusted tests did not distinguish any individual pair of positions
    or depths. Richness varied across the beach and showed no detectable depth difference.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field sand community composition, observed diversity and bulk enzyme
    activity along the beach transects.
  finding_ids:
  - F1
  acceptance_checks:
  - Place the landward beach sand and the submerged comparator explicitly in the shore
    cross-section.
  - Retain the significant omnibus terms and the nonsignificant adjusted comparisons.
  - Check the directly plotted diversity and activity estimates, denominator, and
    independent field units.
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
limitations:
- Four nearby transects were sampled once at one beach. The submerged endpoint is
  a comparator to the landward sea coast. The shared central surface positions enter
  both comparisons.
- PERMANOVA establishes an overall difference. Every adjusted pairwise community-composition
  comparison was nonsignificant. The surface and depth omnibus tests retain their
  printed denominator degrees of freedom.
- Medians and enzyme means read from figures are approximate. Richness counts are
  observed variants at a standardized read depth. Substrate activity is a whole-sand
  assay, and the study did not isolate a causal effect of water content.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T083009Z-fire-island-sea-coast-storm-surveys
  relationship: follows_up
```
