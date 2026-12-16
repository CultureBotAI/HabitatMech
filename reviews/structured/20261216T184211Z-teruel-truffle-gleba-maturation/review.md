# Seasonal spore maturity in the gleba of Teruel black truffles

- Review: 20261216T184211Z-teruel-truffle-gleba-maturation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T18:39:34.436875Z
- Finished UTC: 2026-12-16T18:42:11.560852Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Black truffles harvested later in the season had a higher fraction of asci with mature spores in the outer gleba at one Spanish orchard. The fastest rise occurred from early November to mid-December.

## Scope And Provenance

Outer gleba of individually harvested Tuber melanosporum at a Gúdar-Javalambre orchard during two fruiting seasons.

Selection: The GOLD habitat includes the glebal tissue inside a sporocarp. The investigators sampled beneath the black truffle peridium and measured structures within the gleba.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0353227a54 | data/habitats/host_associated/inner_tissue.yaml | generated | fungal fruiting body inner tissue |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0353227a54 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0353227a54 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0353227a54 | The native validation passed. |

## Scientific And Domain Assessments

### Within-season association between harvest date and spore maturity in black truffle gleba

evidence: supported. Targets: habitatmech:GOLD.0353227a54.

At an orchard in Teruel, Spain, the researchers sampled gleba 5–10 mm below the peridium in harvested Tuber melanosporum. They scored at least 50 asci per sample for mature, dark, spiny spores. The maturity analysis comprised 576 fruitbodies from digs containing a single truffle. Across the 2016–17 and 2017–18 harvests, the fraction of asci containing mature spores rose fastest from early November to mid-December and continued to rise more slowly thereafter (Holm-adjusted P &lt; 0.001). The fitted trend approached 80% late in the harvest season. The fitted maturity index did not differ detectably between peat-amended nests and bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest seasons (P = 0.21).

## Findings

### F1: Orchard harvests support a seasonal trend in measured glebal spore maturity

minor / open / confirmed; issue key: teruel-truffle-gleba-maturation.

At an orchard in Teruel, Spain, the researchers sampled gleba 5–10 mm below the peridium in harvested Tuber melanosporum. They scored at least 50 asci per sample for mature, dark, spiny spores. The maturity analysis comprised 576 fruitbodies from digs containing a single truffle. Across the 2016–17 and 2017–18 harvests, the fraction of asci containing mature spores rose fastest from early November to mid-December and continued to rise more slowly thereafter (Holm-adjusted P &lt; 0.001). The fitted trend approached 80% late in the harvest season. The fitted maturity index did not differ detectably between peat-amended nests and bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest seasons (P = 0.21).

## Recommended Actions And Acceptance Checks

### ACT1

Add the two-season association between harvest date and asci with mature spores in sampled outer gleba.

- Retain the below-peridium sampling depth and the number of fruitbodies scored.
- Describe the timing as an association across collected truffles.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/inner_tissue.yaml; Native identity and source attestation | supports | The GOLD habitat includes the glebal tissue inside a sporocarp. The investigators sampled beneath the black truffle peridium and measured structures within the gleba. |
| E2 | https://doi.org/10.1038/s41598-020-61274-x; Results, Figure 3, and Methods, Experimental design and data collection. | supports | Black truffles harvested later in the season had a higher fraction of asci with mature spores in the outer gleba at one Spanish orchard. The fastest rise occurred from early November to mid-December. |
| E3 | https://doi.org/10.1038/s41598-020-61274-x; Figure 3 and Methods, scoring fruitbodies from single-truffle digs. | supports | At an orchard in Teruel, Spain, the researchers sampled gleba 5–10 mm below the peridium in harvested Tuber melanosporum. They scored at least 50 asci per sample for mature, dark, spiny spores. The maturity analysis comprised 576 fruitbodies from digs containing a single truffle. |
| E4 | https://doi.org/10.1038/s41598-020-61274-x; Results, Figure 3, and Discussion, within-season spore maturity. | supports | Across the 2016–17 and 2017–18 harvests, the fraction of asci containing mature spores rose fastest from early November to mid-December and continued to rise more slowly thereafter (Holm-adjusted P &lt; 0.001). The fitted trend approached 80% late in the harvest season. |
| E5 | https://doi.org/10.1038/s41598-020-61274-x; Results, spore maturity model and Figure 3. | supports | The fitted maturity index did not differ detectably between peat-amended nests and bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest seasons (P = 0.21). |

## Limits And Additional Notes

- Investigators sampled different harvested truffles on successive visits to one orchard.
- The outer gleba may have lagged the center in maturity early in the season.
- The fitted maturity index did not differ detectably between peat-amended nests and bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest seasons (P = 0.21).

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T184211Z-teruel-truffle-gleba-maturation
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal spore maturity in the gleba of Teruel black truffles
started_at: '2026-12-16T18:39:34.436875Z'
finished_at: '2026-12-16T18:42:11.560852Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the sampled tissue and depth, the denominator of the
    index, the single-truffle inclusion criterion and Figure 3 against the original
    results and discussion.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Black truffles harvested later in the season had a higher fraction of asci
  with mature spores in the outer gleba at one Spanish orchard. The fastest rise occurred
  from early November to mid-December.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/inner_tissue.yaml
    sha256: 888f156617a971b1fe29a298a0277894310dc40b4f84cdf2f23a532f179ac3d7
    role: target
targets:
- target_id: habitatmech:GOLD.0353227a54
  label: fungal fruiting body inner tissue
  path: data/habitats/host_associated/inner_tissue.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/inner_tissue.yaml
    role: Authoritative study graph
scope:
  description: Outer gleba of individually harvested Tuber melanosporum at a Gúdar-Javalambre
    orchard during two fruiting seasons.
  selection: The GOLD habitat includes the glebal tissue inside a sporocarp. The investigators
    sampled beneath the black truffle peridium and measured structures within the
    gleba.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0353227a54
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/inner_tissue.yaml
  locator: Native identity and source attestation
  summary: The GOLD habitat includes the glebal tissue inside a sporocarp. The investigators
    sampled beneath the black truffle peridium and measured structures within the
    gleba.
  snapshot_sha256: 888f156617a971b1fe29a298a0277894310dc40b4f84cdf2f23a532f179ac3d7
  accessed_at: '2026-12-16T18:42:11.560852Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-61274-x
  locator: Results, Figure 3, and Methods, Experimental design and data collection.
  summary: Black truffles harvested later in the season had a higher fraction of asci
    with mature spores in the outer gleba at one Spanish orchard. The fastest rise
    occurred from early November to mid-December.
  snapshot_sha256: e91d12f4bdb135f1a0078bbd06bc69a58d4314ba695f0491cd99691db5bcecb3
  accessed_at: '2026-12-16T18:42:11.560852Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-61274-x
  locator: Figure 3 and Methods, scoring fruitbodies from single-truffle digs.
  summary: At an orchard in Teruel, Spain, the researchers sampled gleba 5–10 mm below
    the peridium in harvested Tuber melanosporum. They scored at least 50 asci per
    sample for mature, dark, spiny spores. The maturity analysis comprised 576 fruitbodies
    from digs containing a single truffle.
  snapshot_sha256: e91d12f4bdb135f1a0078bbd06bc69a58d4314ba695f0491cd99691db5bcecb3
  accessed_at: '2026-12-16T18:42:11.560852Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-61274-x
  locator: Results, Figure 3, and Discussion, within-season spore maturity.
  summary: Across the 2016–17 and 2017–18 harvests, the fraction of asci containing
    mature spores rose fastest from early November to mid-December and continued to
    rise more slowly thereafter (Holm-adjusted P < 0.001). The fitted trend approached
    80% late in the harvest season.
  snapshot_sha256: e91d12f4bdb135f1a0078bbd06bc69a58d4314ba695f0491cd99691db5bcecb3
  accessed_at: '2026-12-16T18:42:11.560852Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-61274-x
  locator: Results, spore maturity model and Figure 3.
  summary: The fitted maturity index did not differ detectably between peat-amended
    nests and bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P =
    0.79) or between harvest seasons (P = 0.21).
  snapshot_sha256: e91d12f4bdb135f1a0078bbd06bc69a58d4314ba695f0491cd99691db5bcecb3
  accessed_at: '2026-12-16T18:42:11.560852Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/inner_tissue.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0353227a54
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/teruel-truffle-gleba-maturation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0353227a54
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/teruel-truffle-gleba-maturation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/teruel-truffle-gleba-maturation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0353227a54
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-season association between harvest date and spore maturity in black
    truffle gleba
  outcome: supported
  summary: At an orchard in Teruel, Spain, the researchers sampled gleba 5–10 mm below
    the peridium in harvested Tuber melanosporum. They scored at least 50 asci per
    sample for mature, dark, spiny spores. The maturity analysis comprised 576 fruitbodies
    from digs containing a single truffle. Across the 2016–17 and 2017–18 harvests,
    the fraction of asci containing mature spores rose fastest from early November
    to mid-December and continued to rise more slowly thereafter (Holm-adjusted P
    < 0.001). The fitted trend approached 80% late in the harvest season. The fitted
    maturity index did not differ detectably between peat-amended nests and bulk soil
    (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest
    seasons (P = 0.21).
  target_ids:
  - habitatmech:GOLD.0353227a54
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: teruel-truffle-gleba-maturation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Orchard harvests support a seasonal trend in measured glebal spore maturity
  description: At an orchard in Teruel, Spain, the researchers sampled gleba 5–10
    mm below the peridium in harvested Tuber melanosporum. They scored at least 50
    asci per sample for mature, dark, spiny spores. The maturity analysis comprised
    576 fruitbodies from digs containing a single truffle. Across the 2016–17 and
    2017–18 harvests, the fraction of asci containing mature spores rose fastest from
    early November to mid-December and continued to rise more slowly thereafter (Holm-adjusted
    P < 0.001). The fitted trend approached 80% late in the harvest season. The fitted
    maturity index did not differ detectably between peat-amended nests and bulk soil
    (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between harvest
    seasons (P = 0.21).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.0353227a54
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/inner_tissue.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two-season association between harvest date and asci with mature
    spores in sampled outer gleba.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the below-peridium sampling depth and the number of fruitbodies scored.
  - Describe the timing as an association across collected truffles.
  target_ids:
  - habitatmech:GOLD.0353227a54
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/inner_tissue.yaml
    role: Authoritative study graph
limitations:
- Investigators sampled different harvested truffles on successive visits to one orchard.
- The outer gleba may have lagged the center in maturity early in the season.
- The fitted maturity index did not differ detectably between peat-amended nests and
  bulk soil (Holm-adjusted P = 0.96), among the three soil blocks (P = 0.79) or between
  harvest seasons (P = 0.21).
related_reviews: []
```
