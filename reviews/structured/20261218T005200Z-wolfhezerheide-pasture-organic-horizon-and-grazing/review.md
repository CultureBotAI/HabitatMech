# Organic horizon thickness and nutrient stocks in grazed and fenced grass-dominated patches at Wolfhezerheide

- Review: 20261218T005200Z-wolfhezerheide-pasture-organic-horizon-and-grazing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:45:00.081587Z
- Finished UTC: 2026-12-18T00:52:00.709631Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Wolfhezerheide, the organic horizon in grass-dominated plots on plaggen soil was thicker inside cattle exclosures than in grazed plots. The authors detected no difference in organic matter per hectare between these groups. Grazed plots on podzol and plaggen soils differed in phosphorus stock in the organic horizon.

## Scope And Provenance

Review organic horizon thickness and nutrient stocks in grazed and exclosed patches on two soil types.

Selection: GOLD node 8077 names the organic horizon of pasture soil. Its frozen classification has no counted members. The field study supplies a separately documented example from cattle-grazed grass-dominated heathland. The authors defined the organic layer as litter, fermentation and humus and sampled the mineral soil separately.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e777dedca40ec7d4a769239a62771a8c8eeacb64.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b220a9866e | data/habitats/terrestrial/o_horizen_organic_layer.yaml | generated | pasture soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b220a9866e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b220a9866e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b220a9866e | The native validation passed. |

## Scientific And Domain Assessments

### Organic horizon thickness and nutrient stocks in grazed and fenced grass-dominated patches at Wolfhezerheide

evidence: supported. Targets: habitatmech:GOLD.b220a9866e.

Bokdam and Gleichman measured the combined litter, fermentation and humus layers above the mineral soil in winter 1987–88. On plaggen soil two grazed grass-dominated plots and two fenced plots supplied the reported soil means. The April 1984 exclosures were deliberately placed in grass-dominated areas. One further grazed plot affected by supplementary feeding was omitted. The grazed grass-dominated comparison included seven plots on podzol and two on plaggen soil. The investigators sampled sods at 50 random positions within 5 m of each plot and measured the organic layer on four sides. Plot history and soil type differed between the groups. Mean organic horizon thickness was 1.97 cm with cattle access and 3.07 cm in exclosures on plaggen soil. The means carry different letters (b and c) in the one-way analysis across habitat groups with the Student–Newman–Keuls test at P &lt; 0.05. The grazed and fenced plaggen groups had organic matter stocks of 37.8 and 40.2 tonnes per hectare, respectively. The two means share a significance letter in Table 2. The organic layer pH measured in potassium chloride was 3.14 for both grazed and fenced grass-dominated plots on plaggen soil. Table 2 supplies group means without an uncertainty estimate or comparison letters for these two entries. On grazed podzol the organic horizon contained 0.04 tonne P per hectare. On grazed plaggen soil it contained 0.06 tonne P per hectare. The two means carry different letters (a and b). The fenced plaggen group had 0.03 tonne P per hectare and shared a letter with each grazed group.

## Findings

### F1: The Dutch pasture organic layer has directly measured thickness and nutrient stocks

minor / open / confirmed; issue key: wolfhezerheide-pasture-organic-horizon-and-grazing.

Bokdam and Gleichman measured the combined litter, fermentation and humus layers above the mineral soil in winter 1987–88. On plaggen soil two grazed grass-dominated plots and two fenced plots supplied the reported soil means. The April 1984 exclosures were deliberately placed in grass-dominated areas. One further grazed plot affected by supplementary feeding was omitted. The grazed grass-dominated comparison included seven plots on podzol and two on plaggen soil. The investigators sampled sods at 50 random positions within 5 m of each plot and measured the organic layer on four sides. Plot history and soil type differed between the groups. Mean organic horizon thickness was 1.97 cm with cattle access and 3.07 cm in exclosures on plaggen soil. The means carry different letters (b and c) in the one-way analysis across habitat groups with the Student–Newman–Keuls test at P &lt; 0.05. The grazed and fenced plaggen groups had organic matter stocks of 37.8 and 40.2 tonnes per hectare, respectively. The two means share a significance letter in Table 2. The organic layer pH measured in potassium chloride was 3.14 for both grazed and fenced grass-dominated plots on plaggen soil. Table 2 supplies group means without an uncertainty estimate or comparison letters for these two entries. On grazed podzol the organic horizon contained 0.04 tonne P per hectare. On grazed plaggen soil it contained 0.06 tonne P per hectare. The two means carry different letters (a and b). The fenced plaggen group had 0.03 tonne P per hectare and shared a letter with each grazed group.

## Recommended Actions And Acceptance Checks

### ACT1

Add the plot-level organic horizon grazing and soil contrasts at Wolfhezerheide.

- Check horizon identity, plot counts, thickness and units against the original Methods and Table 2.
- Read the original comparison letters, plot selection and subsampling units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizen_organic_layer.yaml; Native identity and source attestation | supports | GOLD node 8077 names the organic horizon of pasture soil. Its frozen classification has no counted members. The field study supplies a separately documented example from cattle-grazed grass-dominated heathland. The authors defined the organic layer as litter, fermentation and humus and sampled the mineral soil separately. |
| E2 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Methods, permanent plots and soil sampling, and Table 2 footnote | supports | Bokdam and Gleichman measured the combined litter, fermentation and humus layers above the mineral soil in winter 1987–88. On plaggen soil two grazed grass-dominated plots and two fenced plots supplied the reported soil means. The April 1984 exclosures were deliberately placed in grass-dominated areas. One further grazed plot affected by supplementary feeding was omitted. |
| E3 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Methods on soil sampling and Tables 1 and 2 | supports | The grazed grass-dominated comparison included seven plots on podzol and two on plaggen soil. The investigators sampled sods at 50 random positions within 5 m of each plot and measured the organic layer on four sides. Plot history and soil type differed between the groups. |
| E4 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Table 2, grazed and ungrazed plaggen soil, organic horizon thickness in Deschampsia plots | supports | Mean organic horizon thickness was 1.97 cm with cattle access and 3.07 cm in exclosures on plaggen soil. The means carry different letters (b and c) in the one-way analysis across habitat groups with the Student–Newman–Keuls test at P &lt; 0.05. |
| E5 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Table 2, grazed and ungrazed plaggen soil, organic horizon organic matter | supports | The grazed and fenced plaggen groups had organic matter stocks of 37.8 and 40.2 tonnes per hectare, respectively. The two means share a significance letter in Table 2. |
| E6 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Table 2, grazed and ungrazed plaggen soil, organic horizon pH | supports | The organic layer pH measured in potassium chloride was 3.14 for both grazed and fenced grass-dominated plots on plaggen soil. Table 2 supplies group means without an uncertainty estimate or comparison letters for these two entries. |
| E7 | https://doi.org/10.1046/j.1365-2664.2000.00507.x; Table 2, organic horizon total phosphorus in grazed podzol, grazed plaggen and exclosed plaggen Deschampsia plots | supports | On grazed podzol the organic horizon contained 0.04 tonne P per hectare. On grazed plaggen soil it contained 0.06 tonne P per hectare. The two means carry different letters (a and b). The fenced plaggen group had 0.03 tonne P per hectare and shared a letter with each grazed group. |

## Limits And Additional Notes

- The study sampled one Dutch heathland. Selection of grass-dominated exclosures and differences in land-use history limit causal inference. The field team measured soil in a single winter. Sampling positions and four thickness readings per sod describe subsampling.
- The stock and thickness measurements apply to the combined above-mineral organic layer. The paper separately reports extractable nutrients from combined organic and upper mineral soil. The archived pasture-horizon path supplies the compartment identity, and the field plots supply the ecological comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T005200Z-wolfhezerheide-pasture-organic-horizon-and-grazing
kind: record
repository: CultureBotAI/HabitatMech
title: Organic horizon thickness and nutrient stocks in grazed and fenced grass-dominated
  patches at Wolfhezerheide
started_at: '2026-12-18T00:45:00.081587Z'
finished_at: '2026-12-18T00:52:00.709631Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the primary Methods and Table 2, including
    the organic horizon definition, plot counts, comparison letters, thicknesses,
    nutrient stocks and the exclusion of a supplementary-fed plot.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Wolfhezerheide, the organic horizon in grass-dominated plots on plaggen
  soil was thicker inside cattle exclosures than in grazed plots. The authors detected
  no difference in organic matter per hectare between these groups. Grazed plots on
  podzol and plaggen soils differed in phosphorus stock in the organic horizon.
source:
  git_revision: e777dedca40ec7d4a769239a62771a8c8eeacb64
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
    sha256: 321ecce8ccbe87107336bf302e7b10c8a9ed400e912cc8650ad88c2c511bf5ac
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T160107Z-raisduoddar-pasture-o-horizon/review.yaml
    sha256: 76753ba6e6c7af55425c9ce38552f72df9b56c097217e61c0cea99a3130b07d9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b220a9866e
  label: pasture soil O horizon
  path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Review organic horizon thickness and nutrient stocks in grazed and
    exclosed patches on two soil types.
  selection: GOLD node 8077 names the organic horizon of pasture soil. Its frozen
    classification has no counted members. The field study supplies a separately documented
    example from cattle-grazed grass-dominated heathland. The authors defined the
    organic layer as litter, fermentation and humus and sampled the mineral soil separately.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b220a9866e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  locator: Native identity and source attestation
  summary: GOLD node 8077 names the organic horizon of pasture soil. Its frozen classification
    has no counted members. The field study supplies a separately documented example
    from cattle-grazed grass-dominated heathland. The authors defined the organic
    layer as litter, fermentation and humus and sampled the mineral soil separately.
  snapshot_sha256: 321ecce8ccbe87107336bf302e7b10c8a9ed400e912cc8650ad88c2c511bf5ac
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Methods, permanent plots and soil sampling, and Table 2 footnote
  summary: Bokdam and Gleichman measured the combined litter, fermentation and humus
    layers above the mineral soil in winter 1987–88. On plaggen soil two grazed grass-dominated
    plots and two fenced plots supplied the reported soil means. The April 1984 exclosures
    were deliberately placed in grass-dominated areas. One further grazed plot affected
    by supplementary feeding was omitted.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Methods on soil sampling and Tables 1 and 2
  summary: The grazed grass-dominated comparison included seven plots on podzol and
    two on plaggen soil. The investigators sampled sods at 50 random positions within
    5 m of each plot and measured the organic layer on four sides. Plot history and
    soil type differed between the groups.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Table 2, grazed and ungrazed plaggen soil, organic horizon thickness in
    Deschampsia plots
  summary: Mean organic horizon thickness was 1.97 cm with cattle access and 3.07
    cm in exclosures on plaggen soil. The means carry different letters (b and c)
    in the one-way analysis across habitat groups with the Student–Newman–Keuls test
    at P < 0.05.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Table 2, grazed and ungrazed plaggen soil, organic horizon organic matter
  summary: The grazed and fenced plaggen groups had organic matter stocks of 37.8
    and 40.2 tonnes per hectare, respectively. The two means share a significance
    letter in Table 2.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Table 2, grazed and ungrazed plaggen soil, organic horizon pH
  summary: The organic layer pH measured in potassium chloride was 3.14 for both grazed
    and fenced grass-dominated plots on plaggen soil. Table 2 supplies group means
    without an uncertainty estimate or comparison letters for these two entries.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2664.2000.00507.x
  locator: Table 2, organic horizon total phosphorus in grazed podzol, grazed plaggen
    and exclosed plaggen Deschampsia plots
  summary: On grazed podzol the organic horizon contained 0.04 tonne P per hectare.
    On grazed plaggen soil it contained 0.06 tonne P per hectare. The two means carry
    different letters (a and b). The fenced plaggen group had 0.03 tonne P per hectare
    and shared a letter with each grazed group.
  snapshot_sha256: 1daeb50a002f3a2e712df1464a89ce79834bf78bc5898cb3c3135cd58fa00b30
  accessed_at: '2026-12-18T00:52:00.709631Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizen_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wolfhezerheide-pasture-organic-horizon-and-grazing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wolfhezerheide-pasture-organic-horizon-and-grazing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wolfhezerheide-pasture-organic-horizon-and-grazing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Organic horizon thickness and nutrient stocks in grazed and fenced grass-dominated
    patches at Wolfhezerheide
  outcome: supported
  summary: Bokdam and Gleichman measured the combined litter, fermentation and humus
    layers above the mineral soil in winter 1987–88. On plaggen soil two grazed grass-dominated
    plots and two fenced plots supplied the reported soil means. The April 1984 exclosures
    were deliberately placed in grass-dominated areas. One further grazed plot affected
    by supplementary feeding was omitted. The grazed grass-dominated comparison included
    seven plots on podzol and two on plaggen soil. The investigators sampled sods
    at 50 random positions within 5 m of each plot and measured the organic layer
    on four sides. Plot history and soil type differed between the groups. Mean organic
    horizon thickness was 1.97 cm with cattle access and 3.07 cm in exclosures on
    plaggen soil. The means carry different letters (b and c) in the one-way analysis
    across habitat groups with the Student–Newman–Keuls test at P < 0.05. The grazed
    and fenced plaggen groups had organic matter stocks of 37.8 and 40.2 tonnes per
    hectare, respectively. The two means share a significance letter in Table 2. The
    organic layer pH measured in potassium chloride was 3.14 for both grazed and fenced
    grass-dominated plots on plaggen soil. Table 2 supplies group means without an
    uncertainty estimate or comparison letters for these two entries. On grazed podzol
    the organic horizon contained 0.04 tonne P per hectare. On grazed plaggen soil
    it contained 0.06 tonne P per hectare. The two means carry different letters (a
    and b). The fenced plaggen group had 0.03 tonne P per hectare and shared a letter
    with each grazed group.
  target_ids:
  - habitatmech:GOLD.b220a9866e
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
  issue_key: wolfhezerheide-pasture-organic-horizon-and-grazing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Dutch pasture organic layer has directly measured thickness and nutrient
    stocks
  description: Bokdam and Gleichman measured the combined litter, fermentation and
    humus layers above the mineral soil in winter 1987–88. On plaggen soil two grazed
    grass-dominated plots and two fenced plots supplied the reported soil means. The
    April 1984 exclosures were deliberately placed in grass-dominated areas. One further
    grazed plot affected by supplementary feeding was omitted. The grazed grass-dominated
    comparison included seven plots on podzol and two on plaggen soil. The investigators
    sampled sods at 50 random positions within 5 m of each plot and measured the organic
    layer on four sides. Plot history and soil type differed between the groups. Mean
    organic horizon thickness was 1.97 cm with cattle access and 3.07 cm in exclosures
    on plaggen soil. The means carry different letters (b and c) in the one-way analysis
    across habitat groups with the Student–Newman–Keuls test at P < 0.05. The grazed
    and fenced plaggen groups had organic matter stocks of 37.8 and 40.2 tonnes per
    hectare, respectively. The two means share a significance letter in Table 2. The
    organic layer pH measured in potassium chloride was 3.14 for both grazed and fenced
    grass-dominated plots on plaggen soil. Table 2 supplies group means without an
    uncertainty estimate or comparison letters for these two entries. On grazed podzol
    the organic horizon contained 0.04 tonne P per hectare. On grazed plaggen soil
    it contained 0.06 tonne P per hectare. The two means carry different letters (a
    and b). The fenced plaggen group had 0.03 tonne P per hectare and shared a letter
    with each grazed group.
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
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the plot-level organic horizon grazing and soil contrasts at Wolfhezerheide.
  finding_ids:
  - F1
  acceptance_checks:
  - Check horizon identity, plot counts, thickness and units against the original
    Methods and Table 2.
  - Read the original comparison letters, plot selection and subsampling units.
  target_ids:
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Authoritative study graph
limitations:
- The study sampled one Dutch heathland. Selection of grass-dominated exclosures and
  differences in land-use history limit causal inference. The field team measured
  soil in a single winter. Sampling positions and four thickness readings per sod
  describe subsampling.
- The stock and thickness measurements apply to the combined above-mineral organic
  layer. The paper separately reports extractable nutrients from combined organic
  and upper mineral soil. The archived pasture-horizon path supplies the compartment
  identity, and the field plots supply the ecological comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T160107Z-raisduoddar-pasture-o-horizon
  relationship: follows_up
```
