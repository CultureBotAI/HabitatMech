# Review field root exclusion in H.J. Andrews forest mineral soil

- Review: 20261217T143552Z-andrews-mineral-soil-root-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:34:37.350210Z
- Finished UTC: 2026-12-17T14:35:52.244392Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Six years after field root exclusion, upper mineral soil had a lower fungal lipid fraction and fungal-to-bacterial marker ratio. Total extractable soil lipids varied by season, with no detected treatment effect.

## Scope And Provenance

Assess community lipid composition and total lipid concentration in the November mineral-soil samples.

Selection: GOLD ecosystem node 6013 identifies Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest &gt; Mineral soil, counts nine organism assertions, and has a separately recorded total of 354 BioSamples. The native definition specifies mineral-dominated soil beneath the organic forest floor. The Oregon experiment explicitly sampled upper mineral soil. Blodgett whole-soil warming and Coulissenhieb snow removal are independent previous studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b2106113bd9512932455132c381489306861854a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ff82e6ad1b | data/habitats/terrestrial/mineral_soil__5474c25b.yaml | generated | temperate forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |

## Scientific And Domain Assessments

### Field root exclusion and microbial lipid markers in H.J. Andrews forest mineral soil

evidence: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

Brant and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth Douglas-fir and western hemlock stand at H.J. Andrews Experimental Forest in Oregon. In November 2003, seven to ten stratified randomly located cores per plot were combined into one sample. Each field treatment had three 10 × 15 m plots. The H.J. Andrews field experiment began in 1997. Root exclusion used a 1 m trench and a barrier to further root growth. The no-roots plots continued to receive aboveground litter. The November comparison uses this treatment and the unmanipulated controls. July 2003 and April 2004 were additional visits to the same field plots. In November the fungal marker accounted for 5.4 ± 0.5 mol% of total phospholipid fatty acids in control soil and 2.5 ± 0.2 mol% in root-excluded soil (means ± SE, Table 1). The table assigns separate a and b groups. The authors report lower relative fungal marker abundance in the rootless plots across the three sampling dates. The November fungal-to-bacterial phospholipid fatty acid marker ratio was 0.11 ± 0.01 in control soil and 0.05 ± 0.01 in root-excluded soil (means ± SE, Table 1 groups a and b). The ratio uses lipid markers in a soil extract. The site analysis used repeated-measures ANOVA with planned treatment contrasts. November control and root-excluded soil contained 35.6 ± 6.9 and 28.3 ± 2.3 nmol of total extractable phospholipid fatty acids per g soil, respectively (means ± SE). The H.J. Andrews analysis detected seasonal variation in total extractable lipids but found no treatment effect. The November means therefore give a descriptive comparison for this biomass proxy. For the entire November marker profile the permutation analysis grouped the two rootless treatments and compared them with all treatments retaining roots (P = 0.04, within-group agreement A = 0.05). With the fungal marker removed the corresponding comparison gave P = 0.41. These tests compare grouped treatments across the lipid profile. The November data come from one forest stand. The cores within a plot were subsamples. Soil extract markers describe relative composition and total concentration. The experiment did not partition root carbon supply, root-associated partners and changes in soil water as explanations for the treatment contrast.

## Findings

### F1: Root exclusion effects on mineral-soil lipid composition at H.J. Andrews are missing

minor / open / confirmed; issue key: andrews-mineral-soil-root-exclusion.

Six years after field root exclusion, upper mineral soil had a lower fungal lipid fraction and fungal-to-bacterial marker ratio. Total extractable soil lipids varied by season, with no detected treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field exclusion contrast and the measured fungal fraction, marker ratio and total lipid outcome.

- Retain the two earlier studies and the corrected Blodgett extract node.
- Match the studied upper mineral soil and distinguish plot replicates from composited cores.
- Keep marker fractions, ratios, total concentrations and grouped profile tests on their own scales.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.ff82e6ad1b; Native GOLD leaf, forest mineral horizon and existing studies. | supports | GOLD ecosystem node 6013 identifies Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest &gt; Mineral soil, counts nine organism assertions, and has a separately recorded total of 354 BioSamples. The native definition specifies mineral-dominated soil beneath the organic forest floor. The Oregon experiment explicitly sampled upper mineral soil. Blodgett whole-soil warming and Coulissenhieb snow removal are independent previous studies. |
| E2 | https://doi.org/10.1007/s00442-006-0402-7; Study site, experimental manipulations and PLFA sampling. | supports | Brant and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth Douglas-fir and western hemlock stand at H.J. Andrews Experimental Forest in Oregon. In November 2003, seven to ten stratified randomly located cores per plot were combined into one sample. Each field treatment had three 10 × 15 m plots. The H.J. Andrews field experiment began in 1997. Root exclusion used a 1 m trench and a barrier to further root growth. The no-roots plots continued to receive aboveground litter. The November comparison uses this treatment and the unmanipulated controls. July 2003 and April 2004 were additional visits to the same field plots. |
| E3 | https://doi.org/10.1007/s00442-006-0402-7; Table 1 (AND November, CO and NR), Figure 3b and adjoining Results. | supports | In November the fungal marker accounted for 5.4 ± 0.5 mol% of total phospholipid fatty acids in control soil and 2.5 ± 0.2 mol% in root-excluded soil (means ± SE, Table 1). The table assigns separate a and b groups. The authors report lower relative fungal marker abundance in the rootless plots across the three sampling dates. The November fungal-to-bacterial phospholipid fatty acid marker ratio was 0.11 ± 0.01 in control soil and 0.05 ± 0.01 in root-excluded soil (means ± SE, Table 1 groups a and b). The ratio uses lipid markers in a soil extract. The site analysis used repeated-measures ANOVA with planned treatment contrasts. November control and root-excluded soil contained 35.6 ± 6.9 and 28.3 ± 2.3 nmol of total extractable phospholipid fatty acids per g soil, respectively (means ± SE). The H.J. Andrews analysis detected seasonal variation in total extractable lipids but found no treatment effect. The November means therefore give a descriptive comparison for this biomass proxy. For the entire November marker profile the permutation analysis grouped the two rootless treatments and compared them with all treatments retaining roots (P = 0.04, within-group agreement A = 0.05). With the fungal marker removed the corresponding comparison gave P = 0.41. These tests compare grouped treatments across the lipid profile. |
| E4 | 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio; Blodgett mineral-soil extract lipid ratio correction. | supports | The preceding Blodgett review corrected the type and label of the lipid ratio measured in a mineral-soil extract. The Coulissenhieb snow-removal study is also retained. |

## Limits And Additional Notes

- The November data come from one forest stand. The cores within a plot were subsamples. Soil extract markers describe relative composition and total concentration. The experiment did not partition root carbon supply, root-associated partners and changes in soil water as explanations for the treatment contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T143552Z-andrews-mineral-soil-root-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Review field root exclusion in H.J. Andrews forest mineral soil
started_at: '2026-12-17T14:34:37.350210Z'
finished_at: '2026-12-17T14:35:52.244392Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the Oregon sampling design, the November control and
    no-roots rows of Table 1 and the scope of the tests. A second reader independently
    confirmed the marker fractions, ratios and total lipid means against the original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Six years after field root exclusion, upper mineral soil had a lower fungal
  lipid fraction and fungal-to-bacterial marker ratio. Total extractable soil lipids
  varied by season, with no detected treatment effect.
source:
  git_revision: b2106113bd9512932455132c381489306861854a
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    sha256: 350a2ccfc22cbc6208d5a02fee8c09271b14c6344f01df9c8793d9b6712bd486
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
  - path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
    sha256: 7263d6ea7934d9c1cd48e5f278c27d2a516d580aa4b1224d00b0688ab9013b94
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
  - path: reviews/structured/20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio/review.yaml
    sha256: 6fed53ebe6ba28bca07aaa171f451292c2348c1391135f9009768df715416ede
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.ff82e6ad1b
  label: temperate forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
scope:
  description: Assess community lipid composition and total lipid concentration in
    the November mineral-soil samples.
  selection: GOLD ecosystem node 6013 identifies Environmental > Terrestrial > Soil
    > Temperate forest > Mineral soil, counts nine organism assertions, and has a
    separately recorded total of 354 BioSamples. The native definition specifies mineral-dominated
    soil beneath the organic forest floor. The Oregon experiment explicitly sampled
    upper mineral soil. Blodgett whole-soil warming and Coulissenhieb snow removal
    are independent previous studies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ff82e6ad1b
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.ff82e6ad1b
  locator: Native GOLD leaf, forest mineral horizon and existing studies.
  summary: GOLD ecosystem node 6013 identifies Environmental > Terrestrial > Soil
    > Temperate forest > Mineral soil, counts nine organism assertions, and has a
    separately recorded total of 354 BioSamples. The native definition specifies mineral-dominated
    soil beneath the organic forest floor. The Oregon experiment explicitly sampled
    upper mineral soil. Blodgett whole-soil warming and Coulissenhieb snow removal
    are independent previous studies.
  snapshot_sha256: 7263d6ea7934d9c1cd48e5f278c27d2a516d580aa4b1224d00b0688ab9013b94
  accessed_at: '2026-12-17T14:35:52.244392Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s00442-006-0402-7
  locator: Study site, experimental manipulations and PLFA sampling.
  summary: Brant and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth
    Douglas-fir and western hemlock stand at H.J. Andrews Experimental Forest in Oregon.
    In November 2003, seven to ten stratified randomly located cores per plot were
    combined into one sample. Each field treatment had three 10 × 15 m plots. The
    H.J. Andrews field experiment began in 1997. Root exclusion used a 1 m trench
    and a barrier to further root growth. The no-roots plots continued to receive
    aboveground litter. The November comparison uses this treatment and the unmanipulated
    controls. July 2003 and April 2004 were additional visits to the same field plots.
  snapshot_sha256: 862d2eb30488b878857b2243e447c0833f1c2ba192b54689397fcfdf1b3bea54
  accessed_at: '2026-12-17T14:35:52.244392Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s00442-006-0402-7
  locator: Table 1 (AND November, CO and NR), Figure 3b and adjoining Results.
  summary: In November the fungal marker accounted for 5.4 ± 0.5 mol% of total phospholipid
    fatty acids in control soil and 2.5 ± 0.2 mol% in root-excluded soil (means ±
    SE, Table 1). The table assigns separate a and b groups. The authors report lower
    relative fungal marker abundance in the rootless plots across the three sampling
    dates. The November fungal-to-bacterial phospholipid fatty acid marker ratio was
    0.11 ± 0.01 in control soil and 0.05 ± 0.01 in root-excluded soil (means ± SE,
    Table 1 groups a and b). The ratio uses lipid markers in a soil extract. The site
    analysis used repeated-measures ANOVA with planned treatment contrasts. November
    control and root-excluded soil contained 35.6 ± 6.9 and 28.3 ± 2.3 nmol of total
    extractable phospholipid fatty acids per g soil, respectively (means ± SE). The
    H.J. Andrews analysis detected seasonal variation in total extractable lipids
    but found no treatment effect. The November means therefore give a descriptive
    comparison for this biomass proxy. For the entire November marker profile the
    permutation analysis grouped the two rootless treatments and compared them with
    all treatments retaining roots (P = 0.04, within-group agreement A = 0.05). With
    the fungal marker removed the corresponding comparison gave P = 0.41. These tests
    compare grouped treatments across the lipid profile.
  snapshot_sha256: cd1231455f532776598d9c331ef0405d6d837f2f0018de9fd18302a5ca9cb551
  accessed_at: '2026-12-17T14:35:52.244392Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio
  locator: Blodgett mineral-soil extract lipid ratio correction.
  summary: The preceding Blodgett review corrected the type and label of the lipid
    ratio measured in a mineral-soil extract. The Coulissenhieb snow-removal study
    is also retained.
  snapshot_sha256: 6fed53ebe6ba28bca07aaa171f451292c2348c1391135f9009768df715416ede
  accessed_at: '2026-12-17T14:35:52.244392Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/andrews-mineral-soil-root-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/andrews-mineral-soil-root-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/andrews-mineral-soil-root-exclusion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field root exclusion and microbial lipid markers in H.J. Andrews forest mineral
    soil
  outcome: supported
  summary: Brant and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth
    Douglas-fir and western hemlock stand at H.J. Andrews Experimental Forest in Oregon.
    In November 2003, seven to ten stratified randomly located cores per plot were
    combined into one sample. Each field treatment had three 10 × 15 m plots. The
    H.J. Andrews field experiment began in 1997. Root exclusion used a 1 m trench
    and a barrier to further root growth. The no-roots plots continued to receive
    aboveground litter. The November comparison uses this treatment and the unmanipulated
    controls. July 2003 and April 2004 were additional visits to the same field plots.
    In November the fungal marker accounted for 5.4 ± 0.5 mol% of total phospholipid
    fatty acids in control soil and 2.5 ± 0.2 mol% in root-excluded soil (means ±
    SE, Table 1). The table assigns separate a and b groups. The authors report lower
    relative fungal marker abundance in the rootless plots across the three sampling
    dates. The November fungal-to-bacterial phospholipid fatty acid marker ratio was
    0.11 ± 0.01 in control soil and 0.05 ± 0.01 in root-excluded soil (means ± SE,
    Table 1 groups a and b). The ratio uses lipid markers in a soil extract. The site
    analysis used repeated-measures ANOVA with planned treatment contrasts. November
    control and root-excluded soil contained 35.6 ± 6.9 and 28.3 ± 2.3 nmol of total
    extractable phospholipid fatty acids per g soil, respectively (means ± SE). The
    H.J. Andrews analysis detected seasonal variation in total extractable lipids
    but found no treatment effect. The November means therefore give a descriptive
    comparison for this biomass proxy. For the entire November marker profile the
    permutation analysis grouped the two rootless treatments and compared them with
    all treatments retaining roots (P = 0.04, within-group agreement A = 0.05). With
    the fungal marker removed the corresponding comparison gave P = 0.41. These tests
    compare grouped treatments across the lipid profile. The November data come from
    one forest stand. The cores within a plot were subsamples. Soil extract markers
    describe relative composition and total concentration. The experiment did not
    partition root carbon supply, root-associated partners and changes in soil water
    as explanations for the treatment contrast.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: andrews-mineral-soil-root-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Root exclusion effects on mineral-soil lipid composition at H.J. Andrews
    are missing
  description: Six years after field root exclusion, upper mineral soil had a lower
    fungal lipid fraction and fungal-to-bacterial marker ratio. Total extractable
    soil lipids varied by season, with no detected treatment effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field exclusion contrast and the measured fungal fraction,
    marker ratio and total lipid outcome.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two earlier studies and the corrected Blodgett extract node.
  - Match the studied upper mineral soil and distinguish plot replicates from composited
    cores.
  - Keep marker fractions, ratios, total concentrations and grouped profile tests
    on their own scales.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
limitations:
- The November data come from one forest stand. The cores within a plot were subsamples.
  Soil extract markers describe relative composition and total concentration. The
  experiment did not partition root carbon supply, root-associated partners and changes
  in soil water as explanations for the treatment contrast.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio
  relationship: The preceding Blodgett review corrected the type and label of the
    lipid ratio measured in a mineral-soil extract. The Coulissenhieb snow-removal
    study is also retained.
```
