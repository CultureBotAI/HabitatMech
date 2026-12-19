# Review field fertilizer and microbial community responses in Cartagena potato tuber soil

- Review: 20261219T024346Z-cartagena-potato-tuber-soil-fertilizer-and-community-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:42:19.062214Z
- Finished UTC: 2026-12-19T02:43:46.361758Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Harvest diversity indices shared the same significance group across all four treatments. One estimated bacterial marker differed among arms. Measurements are restricted to soil attached to the tuber at harvest.

## Scope And Provenance

At-harvest measurements of the microbial community in potato tuber-associated field soil under randomized fertilization histories.

Selection: GOLD ecosystem 5793 matches soil collected within a centimetre of potato tubers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 792943e085d48bab2bb823d591bbded4bd81150b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.61fa6361ee | data/habitats/host_associated/soil__ecf8b046.yaml | generated | stem tuber-associated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |

## Scientific And Domain Assessments

### Field treatment and community diversity in potato tuber-associated soil

evidence: supported. Targets: habitatmech:GOLD.61fa6361ee.

Ollio et al., Figure 6, May 2023 tuberosphere. The median observed numbers of prokaryotic amplicon sequence variants read approximately 2,030 under half mineral fertilizer and 1,980 under full mineral fertilizer. Both Shannon medians were near 9.4–9.5. At harvest all four treatment boxes share the letter a in both panels (pairwise criterion P &lt; 0.05). These are profile richness and diversity indices measured on the four soil composites per arm. The significant April Shannon comparison applies to soil on roots. Ollio et al., taxonomic profile Results, Figure 3B and Supplementary Table S4, May tuberosphere row. Estimated Devosia marker abundances for F50+BAFU, F50+BA, F50 and F100 were 897,000, 405,000, 0 and 137,000 copies g⁻¹ soil (groups a, ab, b and b). The source reports F = 3.791 and separates the first arm from both mineral-only arms. The estimate multiplies read fraction by the total marker concentration, without a per-genome copy correction. Figure 1 shows May tuber-soil total markers, while the qPCR Methods describe March–May sampling as exclusively root soil. The estimates therefore retain the paper’s compartment assignment and uncertainty about the scaling measurement; a zero estimate alone cannot establish absence.

## Findings

### F1: Tuber-associated soil is missing a randomized field test of its own microbial community

minor / open / confirmed; issue key: cartagena-potato-tuber-soil-fertilizer-and-community-diversity.

Castletownroche has observed microbial differences among soil compartments and cultivar fields. Cartagena independently sampled soil adhering to tubers from 16 randomized experimental plots.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field fertilizer comparisons of microbial diversity and estimated bacterial marker abundance in tuber soil.

- Preserve all four previous graphs and the frozen native witness.
- Verify tuber soil instead of transferring the significant April root-soil effect.
- Bind both null comparison families, plot-level replication and the scaling limitation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.61fa6361ee; GOLD ecosystem 5793, stem tuber-associated soil, and four existing graphs | supports | The field material is soil from the tuber surface. |
| E2 | DOI:10.1186/s40538-025-00836-5; Site, field design, sampling, absolute abundance calculations, and statistical analysis | supports | Ollio et al., Field experimental design, Soil sampling and Table S1. At the Tomás Ferro station in Cartagena, four randomized blocks each contained four 185 m² potato plots. The arms received full mineral fertilizer (F100), half mineral fertilizer (F50), or half fertilizer with one of two distinct microbial products (F50+BA and F50+BAFU). At the May 2023 Spunta harvest, soil adhering within 1 cm of five tubers from five plants was pooled per plot, yielding four plot composites per arm. The plots had earlier potato, broccoli and melon treatment histories. December bulk soil and March and April root soil represent different materials. |
| E3 | DOI:10.1186/s40538-025-00836-5; Figure 6A–B, May 2023 tuberosphere and paired-compartment bracket | supports | Ollio et al., Figure 6, May 2023 tuberosphere. The median observed numbers of prokaryotic amplicon sequence variants read approximately 2,030 under half mineral fertilizer and 1,980 under full mineral fertilizer. Both Shannon medians were near 9.4–9.5. At harvest all four treatment boxes share the letter a in both panels (pairwise criterion P &lt; 0.05). These are profile richness and diversity indices measured on the four soil composites per arm. The significant April Shannon comparison applies to soil on roots. |
| E4 | DOI:10.1186/s40538-025-00836-5; Figure 7A–B, May 2023 tuberosphere and paired-compartment bracket | supports | Ollio et al., Figure 7, May 2023 tuberosphere. In the half and full mineral fertilizer arms, the plotted median fungal richness was approximately 157 and 222 observed sequence variants and median fungal Shannon diversity was approximately 3.1 and 5.5, respectively. All four harvest treatments share letter a for each index at the reported P &lt; 0.05 criterion. The apparent numerical differences in the figure did not clear that test. Ollio et al., Methods, Statistics and Figures 6–7. On the same May harvest date, the Wilcoxon comparisons of root soil and tuber soil gave P = 0.518 for prokaryotic richness, 0.278 for prokaryotic Shannon diversity, 0.865 for fungal richness and 0.501 for fungal Shannon diversity. The paper separately reports differences across compartments and dates in the full dataset. The four May comparisons provide the same-date tests. |
| E5 | DOI:10.1186/s40538-025-00836-5; Supplementary Table S1 and Table S4, May tuberosphere, Devosia row; main Figure 1 and qPCR Methods qualification | supports | Ollio et al., taxonomic profile Results, Figure 3B and Supplementary Table S4, May tuberosphere row. Estimated Devosia marker abundances for F50+BAFU, F50+BA, F50 and F100 were 897,000, 405,000, 0 and 137,000 copies g⁻¹ soil (groups a, ab, b and b). The source reports F = 3.791 and separates the first arm from both mineral-only arms. The estimate multiplies read fraction by the total marker concentration, without a per-genome copy correction. Figure 1 shows May tuber-soil total markers, while the qPCR Methods describe March–May sampling as exclusively root soil. The estimates therefore retain the paper’s compartment assignment and uncertainty about the scaling measurement; a zero estimate alone cannot establish absence. |

## Limits And Additional Notes

- The plots carried fertilizer histories through preceding crops.
- The publisher figure and qPCR Methods disagree about the compartment used for total marker concentrations.
- Community richness and marker estimates do not measure ecosystem process rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T024346Z-cartagena-potato-tuber-soil-fertilizer-and-community-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Review field fertilizer and microbial community responses in Cartagena potato
  tuber soil
started_at: '2026-12-19T02:42:19.062214Z'
finished_at: '2026-12-19T02:43:46.361758Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared original figures and supplementary field design and
    statistics against the native record and prior treatment edges.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Harvest diversity indices shared the same significance group across all four
  treatments. One estimated bacterial marker differed among arms. Measurements are
  restricted to soil attached to the tuber at harvest.
source:
  git_revision: 792943e085d48bab2bb823d591bbded4bd81150b
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__ecf8b046.yaml
    sha256: 5b30741f218b8f35d5487015438128272de3c90577f7ad503b13a2f7cddd29a0
    role: target
  - path: reviews/structured/20261218T144046Z-maragheh-irrigation-and-soil-adhering-to-potato-tubers/review.yaml
    sha256: ad0d6aa329a0dd6bf1a8df0dfc874c97c40d774bcecd786d80ee805a690720e0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.61fa6361ee
  label: stem tuber-associated soil
  path: data/habitats/host_associated/soil__ecf8b046.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
scope:
  description: At-harvest measurements of the microbial community in potato tuber-associated
    field soil under randomized fertilization histories.
  selection: GOLD ecosystem 5793 matches soil collected within a centimetre of potato
    tubers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.61fa6361ee
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.61fa6361ee
  locator: GOLD ecosystem 5793, stem tuber-associated soil, and four existing graphs
  summary: The field material is soil from the tuber surface.
  snapshot_sha256: 5b30741f218b8f35d5487015438128272de3c90577f7ad503b13a2f7cddd29a0
  accessed_at: '2026-12-19T02:43:46.361758Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1186/s40538-025-00836-5
  locator: Site, field design, sampling, absolute abundance calculations, and statistical
    analysis
  summary: Ollio et al., Field experimental design, Soil sampling and Table S1. At
    the Tomás Ferro station in Cartagena, four randomized blocks each contained four
    185 m² potato plots. The arms received full mineral fertilizer (F100), half mineral
    fertilizer (F50), or half fertilizer with one of two distinct microbial products
    (F50+BA and F50+BAFU). At the May 2023 Spunta harvest, soil adhering within 1
    cm of five tubers from five plants was pooled per plot, yielding four plot composites
    per arm. The plots had earlier potato, broccoli and melon treatment histories.
    December bulk soil and March and April root soil represent different materials.
  snapshot_sha256: 583f91af5c293ddd69fc4312bc9181d870f5b5a931c85bfc6f6ac458707b134f
  accessed_at: '2026-12-19T02:43:46.361758Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1186/s40538-025-00836-5
  locator: Figure 6A–B, May 2023 tuberosphere and paired-compartment bracket
  summary: Ollio et al., Figure 6, May 2023 tuberosphere. The median observed numbers
    of prokaryotic amplicon sequence variants read approximately 2,030 under half
    mineral fertilizer and 1,980 under full mineral fertilizer. Both Shannon medians
    were near 9.4–9.5. At harvest all four treatment boxes share the letter a in both
    panels (pairwise criterion P < 0.05). These are profile richness and diversity
    indices measured on the four soil composites per arm. The significant April Shannon
    comparison applies to soil on roots.
  snapshot_sha256: 72f6a3761ae197accbaa095ed893efd5fbcf4d98dc57a9f0f922898e2ef9b20a
  accessed_at: '2026-12-19T02:43:46.361758Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1186/s40538-025-00836-5
  locator: Figure 7A–B, May 2023 tuberosphere and paired-compartment bracket
  summary: Ollio et al., Figure 7, May 2023 tuberosphere. In the half and full mineral
    fertilizer arms, the plotted median fungal richness was approximately 157 and
    222 observed sequence variants and median fungal Shannon diversity was approximately
    3.1 and 5.5, respectively. All four harvest treatments share letter a for each
    index at the reported P < 0.05 criterion. The apparent numerical differences in
    the figure did not clear that test. Ollio et al., Methods, Statistics and Figures
    6–7. On the same May harvest date, the Wilcoxon comparisons of root soil and tuber
    soil gave P = 0.518 for prokaryotic richness, 0.278 for prokaryotic Shannon diversity,
    0.865 for fungal richness and 0.501 for fungal Shannon diversity. The paper separately
    reports differences across compartments and dates in the full dataset. The four
    May comparisons provide the same-date tests.
  snapshot_sha256: db6a7b7b4168bf5c83f5cab6538af1c7486fd47a4535ea98465f5992de313053
  accessed_at: '2026-12-19T02:43:46.361758Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1186/s40538-025-00836-5
  locator: Supplementary Table S1 and Table S4, May tuberosphere, Devosia row; main
    Figure 1 and qPCR Methods qualification
  summary: Ollio et al., taxonomic profile Results, Figure 3B and Supplementary Table
    S4, May tuberosphere row. Estimated Devosia marker abundances for F50+BAFU, F50+BA,
    F50 and F100 were 897,000, 405,000, 0 and 137,000 copies g⁻¹ soil (groups a, ab,
    b and b). The source reports F = 3.791 and separates the first arm from both mineral-only
    arms. The estimate multiplies read fraction by the total marker concentration,
    without a per-genome copy correction. Figure 1 shows May tuber-soil total markers,
    while the qPCR Methods describe March–May sampling as exclusively root soil. The
    estimates therefore retain the paper’s compartment assignment and uncertainty
    about the scaling measurement; a zero estimate alone cannot establish absence.
  snapshot_sha256: fd91d4e20e24cafafc04e6f37cd63199ef584526ce43d72d675caca57b88a2dc
  accessed_at: '2026-12-19T02:43:46.361758Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__ecf8b046.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/cartagena-potato-tuber-soil-fertilizer-and-community-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/cartagena-potato-tuber-soil-fertilizer-and-community-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/cartagena-potato-tuber-soil-fertilizer-and-community-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field treatment and community diversity in potato tuber-associated soil
  outcome: supported
  summary: Ollio et al., Figure 6, May 2023 tuberosphere. The median observed numbers
    of prokaryotic amplicon sequence variants read approximately 2,030 under half
    mineral fertilizer and 1,980 under full mineral fertilizer. Both Shannon medians
    were near 9.4–9.5. At harvest all four treatment boxes share the letter a in both
    panels (pairwise criterion P < 0.05). These are profile richness and diversity
    indices measured on the four soil composites per arm. The significant April Shannon
    comparison applies to soil on roots. Ollio et al., taxonomic profile Results,
    Figure 3B and Supplementary Table S4, May tuberosphere row. Estimated Devosia
    marker abundances for F50+BAFU, F50+BA, F50 and F100 were 897,000, 405,000, 0
    and 137,000 copies g⁻¹ soil (groups a, ab, b and b). The source reports F = 3.791
    and separates the first arm from both mineral-only arms. The estimate multiplies
    read fraction by the total marker concentration, without a per-genome copy correction.
    Figure 1 shows May tuber-soil total markers, while the qPCR Methods describe March–May
    sampling as exclusively root soil. The estimates therefore retain the paper’s
    compartment assignment and uncertainty about the scaling measurement; a zero estimate
    alone cannot establish absence.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cartagena-potato-tuber-soil-fertilizer-and-community-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tuber-associated soil is missing a randomized field test of its own microbial
    community
  description: Castletownroche has observed microbial differences among soil compartments
    and cultivar fields. Cartagena independently sampled soil adhering to tubers from
    16 randomized experimental plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field fertilizer comparisons of microbial diversity and
    estimated bacterial marker abundance in tuber soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all four previous graphs and the frozen native witness.
  - Verify tuber soil instead of transferring the significant April root-soil effect.
  - Bind both null comparison families, plot-level replication and the scaling limitation.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
limitations:
- The plots carried fertilizer histories through preceding crops.
- The publisher figure and qPCR Methods disagree about the compartment used for total
  marker concentrations.
- Community richness and marker estimates do not measure ecosystem process rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T144046Z-maragheh-irrigation-and-soil-adhering-to-potato-tubers
  relationship: The earlier Maragheh trial measured soil water content and soil removal
    on harvested potato tubers.
```
