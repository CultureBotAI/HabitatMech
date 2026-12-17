# Review soil community richness after Stipa exudate addition at Siziwang

- Review: 20261217T144347Z-siziwang-grassland-bulk-soil-exudates
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:39:33.720710Z
- Finished UTC: 2026-12-17T14:43:47.744485Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fungal estimated richness was lower in soil incubated with Stipa root exudates. The study detected no difference between the same treatments for bacterial estimated richness or for either community’s Shannon index.

## Scope And Provenance

Assess estimated fungal and bacterial richness and diversity in the matched bulk soil incubation.

Selection: The grassland bulk soil owner retains the GOLD Grasslands &gt; Bulk soil path at ecosystem node 5870 with two organism assertions, a separate count of 354 BioSamples and a medium triad mapping to bulk soil. Stipa steppe soil came from unvegetated areas; no plant was growing in the experimental portions. The two prior graphs describe Hopland root detritus and Nilgiri warming.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 489ccb299653abc85b600e0d8fc8091a53799c33.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0455b502 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml | generated | grassland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |

## Scientific And Domain Assessments

### Root-exudate effects on fungal and bacterial diversity in Siziwang grassland bulk soil

evidence: supported. Targets: habitatmech:GOLD.af0455b502.

E and colleagues collected about 1 kg of bulk soil from unvegetated areas in a fenced desert steppe at Siziwang Banner, Inner Mongolia, in August 2018. They air-dried and sieved the soil. The authors give no separate field-plot count or depth for the bulk sample. Three portions of soil per treatment were incubated for three weeks. One treatment received exudates collected from Stipa breviflora roots, and the matched controls received an equal volume of water. The fifteen plants collected per species supplied the exudates. The soil comparisons have three laboratory replicates per treatment. In Fig. 2f the fungal Chao1 richness estimate has a median of about 6,700 under water and 5,350 under Stipa exudates. The plotted groups have distinct letters (abc and d). Fig. 2e shows fungal Shannon medians of about 4.75 and 5.01, with the same significance letter in both arms. In Fig. 2c the bacterial Chao1 index has medians of about 23,200 under water and 18,200 under Stipa exudates. The plotted groups share a letter (a and ab). Fig. 2b shows bacterial Shannon medians of about 8.07 and 8.00. The study detected no pairwise difference in either bacterial index for this comparison. These numerical values are approximate readings of the central lines in the original boxplots. The Fig. 2 caption names a Kruskal–Wallis test followed by Dunn comparisons with false-discovery-rate correction (P &lt; 0.05 for distinct letters). Methods §2.6 instead describes one-way ANOVA. The reported letters determine which pairwise differences are retained here. One source grassland supplied the bulk soil. The assay identifies an exudate-treatment effect under laboratory conditions. Richness and Shannon diversity describe sampled communities; the indices do not estimate biomass, turnover rates or in situ assemblage responses. The July 2026 correction (DOI 10.3390/microorganisms14081634) adds a missing institutional affiliation for three authors. It leaves the reported scientific conclusions unchanged.

## Findings

### F1: Siziwang grassland bulk soil exudate response is missing

minor / open / confirmed; issue key: siziwang-grassland-bulk-soil-exudates.

Fungal estimated richness was lower in soil incubated with Stipa root exudates. The study detected no difference between the same treatments for bacterial estimated richness or for either community’s Shannon index.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched Stipa exudate and water comparison and its fungal and bacterial community outcomes.

- Retain the existing Hopland and Nilgiri studies.
- Keep the one source grassland, soil versus source-plant sample counts and three-week incubation explicit.
- Use approximate boxplot medians and the source-specific letters for the positive and null results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.af0455b502; GOLD grassland bulk soil owner, counts, soil and medium. | supports | The grassland bulk soil owner retains the GOLD Grasslands &gt; Bulk soil path at ecosystem node 5870 with two organism assertions, a separate count of 354 BioSamples and a medium triad mapping to bulk soil. Stipa steppe soil came from unvegetated areas; no plant was growing in the experimental portions. The two prior graphs describe Hopland root detritus and Nilgiri warming. |
| E2 | https://doi.org/10.3390/microorganisms14050950; Methods §§2.1–2.3, soil collection and laboratory comparison. | supports | E and colleagues collected about 1 kg of bulk soil from unvegetated areas in a fenced desert steppe at Siziwang Banner, Inner Mongolia, in August 2018. They air-dried and sieved the soil. The authors give no separate field-plot count or depth for the bulk sample. Three portions of soil per treatment were incubated for three weeks. One treatment received exudates collected from Stipa breviflora roots, and the matched controls received an equal volume of water. The fifteen plants collected per species supplied the exudates. The soil comparisons have three laboratory replicates per treatment. |
| E3 | https://doi.org/10.3390/microorganisms14050950; Fig. 2b,c,e,f, caption; Results §3.1 and Methods §2.6. | supports | In Fig. 2f the fungal Chao1 richness estimate has a median of about 6,700 under water and 5,350 under Stipa exudates. The plotted groups have distinct letters (abc and d). Fig. 2e shows fungal Shannon medians of about 4.75 and 5.01, with the same significance letter in both arms. In Fig. 2c the bacterial Chao1 index has medians of about 23,200 under water and 18,200 under Stipa exudates. The plotted groups share a letter (a and ab). Fig. 2b shows bacterial Shannon medians of about 8.07 and 8.00. The study detected no pairwise difference in either bacterial index for this comparison. These numerical values are approximate readings of the central lines in the original boxplots. The Fig. 2 caption names a Kruskal–Wallis test followed by Dunn comparisons with false-discovery-rate correction (P &lt; 0.05 for distinct letters). Methods §2.6 instead describes one-way ANOVA. The reported letters determine which pairwise differences are retained here. |
| E4 | 20261216T032528Z-nilgiri-grassland-bulk-soil-respiration; Earlier study of Nilgiri soil warming. | supports | The previous Nilgiri field review added soil respiration under warming alongside the existing Hopland detritus experiment. |

## Limits And Additional Notes

- One source grassland supplied the bulk soil. The assay identifies an exudate-treatment effect under laboratory conditions. Richness and Shannon diversity describe sampled communities; the indices do not estimate biomass, turnover rates or in situ assemblage responses.
- These numerical values are approximate readings of the central lines in the original boxplots. The Fig. 2 caption names a Kruskal–Wallis test followed by Dunn comparisons with false-discovery-rate correction (P &lt; 0.05 for distinct letters). Methods §2.6 instead describes one-way ANOVA. The reported letters determine which pairwise differences are retained here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T144347Z-siziwang-grassland-bulk-soil-exudates
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil community richness after Stipa exudate addition at Siziwang
started_at: '2026-12-17T14:39:33.720710Z'
finished_at: '2026-12-17T14:43:47.744485Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original boxplots, their axes and letters against
    the statistical caption, Methods, Results and published correction. A second reader
    independently checked the values, scope of the tests and source of the replicates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fungal estimated richness was lower in soil incubated with Stipa root exudates.
  The study detected no difference between the same treatments for bacterial estimated
  richness or for either community’s Shannon index.
source:
  git_revision: 489ccb299653abc85b600e0d8fc8091a53799c33
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    sha256: 48b7956575c58d0e6ab9f5b57c40bff018788494c99e70bf5f747f758152fefc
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
  - path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
    sha256: 2a3ca08f0ac21ef04b09482e9313c038fe86daf232686633c38da79b01cfb836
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
  - path: reviews/structured/20261216T032528Z-nilgiri-grassland-bulk-soil-respiration/review.yaml
    sha256: ee40c72df25cfe8991fba982604ff8b2f38f29da14b0e4066696f7309fe5772e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.af0455b502
  label: grassland bulk soil
  path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
scope:
  description: Assess estimated fungal and bacterial richness and diversity in the
    matched bulk soil incubation.
  selection: The grassland bulk soil owner retains the GOLD Grasslands > Bulk soil
    path at ecosystem node 5870 with two organism assertions, a separate count of
    354 BioSamples and a medium triad mapping to bulk soil. Stipa steppe soil came
    from unvegetated areas; no plant was growing in the experimental portions. The
    two prior graphs describe Hopland root detritus and Nilgiri warming.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0455b502
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.af0455b502
  locator: GOLD grassland bulk soil owner, counts, soil and medium.
  summary: The grassland bulk soil owner retains the GOLD Grasslands > Bulk soil path
    at ecosystem node 5870 with two organism assertions, a separate count of 354 BioSamples
    and a medium triad mapping to bulk soil. Stipa steppe soil came from unvegetated
    areas; no plant was growing in the experimental portions. The two prior graphs
    describe Hopland root detritus and Nilgiri warming.
  snapshot_sha256: 2a3ca08f0ac21ef04b09482e9313c038fe86daf232686633c38da79b01cfb836
  accessed_at: '2026-12-17T14:43:47.744485Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14050950
  locator: Methods §§2.1–2.3, soil collection and laboratory comparison.
  summary: E and colleagues collected about 1 kg of bulk soil from unvegetated areas
    in a fenced desert steppe at Siziwang Banner, Inner Mongolia, in August 2018.
    They air-dried and sieved the soil. The authors give no separate field-plot count
    or depth for the bulk sample. Three portions of soil per treatment were incubated
    for three weeks. One treatment received exudates collected from Stipa breviflora
    roots, and the matched controls received an equal volume of water. The fifteen
    plants collected per species supplied the exudates. The soil comparisons have
    three laboratory replicates per treatment.
  snapshot_sha256: 58bbe04c07feada5d74377ae962b8b4f0cc211c8d925ca0b46440d7d8f633199
  accessed_at: '2026-12-17T14:43:47.744485Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14050950
  locator: Fig. 2b,c,e,f, caption; Results §3.1 and Methods §2.6.
  summary: In Fig. 2f the fungal Chao1 richness estimate has a median of about 6,700
    under water and 5,350 under Stipa exudates. The plotted groups have distinct letters
    (abc and d). Fig. 2e shows fungal Shannon medians of about 4.75 and 5.01, with
    the same significance letter in both arms. In Fig. 2c the bacterial Chao1 index
    has medians of about 23,200 under water and 18,200 under Stipa exudates. The plotted
    groups share a letter (a and ab). Fig. 2b shows bacterial Shannon medians of about
    8.07 and 8.00. The study detected no pairwise difference in either bacterial index
    for this comparison. These numerical values are approximate readings of the central
    lines in the original boxplots. The Fig. 2 caption names a Kruskal–Wallis test
    followed by Dunn comparisons with false-discovery-rate correction (P < 0.05 for
    distinct letters). Methods §2.6 instead describes one-way ANOVA. The reported
    letters determine which pairwise differences are retained here.
  snapshot_sha256: e44b298497e10a14bf0d574625831cd45afe2fcac3bee0dc71e1c729f2cc85e8
  accessed_at: '2026-12-17T14:43:47.744485Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T032528Z-nilgiri-grassland-bulk-soil-respiration
  locator: Earlier study of Nilgiri soil warming.
  summary: The previous Nilgiri field review added soil respiration under warming
    alongside the existing Hopland detritus experiment.
  snapshot_sha256: ee40c72df25cfe8991fba982604ff8b2f38f29da14b0e4066696f7309fe5772e
  accessed_at: '2026-12-17T14:43:47.744485Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/siziwang-grassland-bulk-soil-exudates/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/siziwang-grassland-bulk-soil-exudates/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/siziwang-grassland-bulk-soil-exudates/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root-exudate effects on fungal and bacterial diversity in Siziwang grassland
    bulk soil
  outcome: supported
  summary: E and colleagues collected about 1 kg of bulk soil from unvegetated areas
    in a fenced desert steppe at Siziwang Banner, Inner Mongolia, in August 2018.
    They air-dried and sieved the soil. The authors give no separate field-plot count
    or depth for the bulk sample. Three portions of soil per treatment were incubated
    for three weeks. One treatment received exudates collected from Stipa breviflora
    roots, and the matched controls received an equal volume of water. The fifteen
    plants collected per species supplied the exudates. The soil comparisons have
    three laboratory replicates per treatment. In Fig. 2f the fungal Chao1 richness
    estimate has a median of about 6,700 under water and 5,350 under Stipa exudates.
    The plotted groups have distinct letters (abc and d). Fig. 2e shows fungal Shannon
    medians of about 4.75 and 5.01, with the same significance letter in both arms.
    In Fig. 2c the bacterial Chao1 index has medians of about 23,200 under water and
    18,200 under Stipa exudates. The plotted groups share a letter (a and ab). Fig.
    2b shows bacterial Shannon medians of about 8.07 and 8.00. The study detected
    no pairwise difference in either bacterial index for this comparison. These numerical
    values are approximate readings of the central lines in the original boxplots.
    The Fig. 2 caption names a Kruskal–Wallis test followed by Dunn comparisons with
    false-discovery-rate correction (P < 0.05 for distinct letters). Methods §2.6
    instead describes one-way ANOVA. The reported letters determine which pairwise
    differences are retained here. One source grassland supplied the bulk soil. The
    assay identifies an exudate-treatment effect under laboratory conditions. Richness
    and Shannon diversity describe sampled communities; the indices do not estimate
    biomass, turnover rates or in situ assemblage responses. The July 2026 correction
    (DOI 10.3390/microorganisms14081634) adds a missing institutional affiliation
    for three authors. It leaves the reported scientific conclusions unchanged.
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: siziwang-grassland-bulk-soil-exudates
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Siziwang grassland bulk soil exudate response is missing
  description: Fungal estimated richness was lower in soil incubated with Stipa root
    exudates. The study detected no difference between the same treatments for bacterial
    estimated richness or for either community’s Shannon index.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched Stipa exudate and water comparison and its fungal and
    bacterial community outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the existing Hopland and Nilgiri studies.
  - Keep the one source grassland, soil versus source-plant sample counts and three-week
    incubation explicit.
  - Use approximate boxplot medians and the source-specific letters for the positive
    and null results.
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
limitations:
- One source grassland supplied the bulk soil. The assay identifies an exudate-treatment
  effect under laboratory conditions. Richness and Shannon diversity describe sampled
  communities; the indices do not estimate biomass, turnover rates or in situ assemblage
  responses.
- These numerical values are approximate readings of the central lines in the original
  boxplots. The Fig. 2 caption names a Kruskal–Wallis test followed by Dunn comparisons
  with false-discovery-rate correction (P < 0.05 for distinct letters). Methods §2.6
  instead describes one-way ANOVA. The reported letters determine which pairwise differences
  are retained here.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T032528Z-nilgiri-grassland-bulk-soil-respiration
  relationship: The previous Nilgiri field review added soil respiration under warming
    alongside the existing Hopland detritus experiment.
```
