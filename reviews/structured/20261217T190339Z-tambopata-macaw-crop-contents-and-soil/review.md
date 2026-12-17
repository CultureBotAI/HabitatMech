# Review soil-bearing crop contents and mineral concentrations from free-living macaw chicks

- Review: 20261217T190339Z-tambopata-macaw-crop-contents-and-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T19:01:59.642366Z
- Finished UTC: 2026-12-17T19:03:39.842337Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Macaw crop contents with visible soil had higher sodium and iron concentrations and lower phosphorus than contents without visible soil. Copper showed no detectable difference. These were observations of naturally provisioned meals.

## Scope And Provenance

From January to March 2005, Brightsmith and colleagues examined 48 samples of crop contents from 10 free-living scarlet macaw chicks (Ara macao) in seven nests at Tambopata, southeastern Peru. The chicks were 13–77 days old. The chicks’ parents provisioned the meals.

Selection: GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen inventory contains one classification node and zero organism, study or biosample assertions. The macaw study is an independent material example. The separate GOLD crop record and BTO:0000301 describe organs.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.57a0497838 | data/habitats/host_associated/crop_content.yaml | generated | Crop content |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.57a0497838 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.57a0497838 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.57a0497838 | The native validation passed. |

## Scientific And Domain Assessments

### Field association between visible adhering soil and directly measured dry-content chemistry

evidence: supported. Targets: habitatmech:GOLD.57a0497838.

Thirteen field samples were assayed individually. The other 35 contributed to 17 composites: nine combined material from nestmates sampled on the same day, and eight included chicks from different nests. Table 2 counts analytical samples; individual chicks and nests recur. The authors did not assign soil exposure or match food composition between groups. Soil was visible in 19% of the 48 field samples, often as a coating of clay-rich mud on food. The material adhered too strongly to weigh separately. The comparison used visible soil versus no visible soil, so small undetected amounts could occur in the latter group. Mean sodium was 0.057% of dry crop contents with visible soil (8 analytical samples) and 0.012% without visible soil (22 samples), P&lt;0.001. Table 2 prints an inconsistent SD of 0.970% for the latter group; only the sodium means are reported here. Iron averaged 8,286 ± 7,601 ppm in dry crop contents with visible soil (8 samples) and 236 ± 240 ppm without (21 samples), P&lt;0.001. The values are means ± SD. Acid digestion measures iron in the recovered material, including soil particles. Phosphorus averaged 0.35 ± 0.14% of dry crop contents with visible soil (8 samples) and 0.52 ± 0.10% without (21 samples), P&lt;0.001. Values are means ± SD. Copper averaged 15 ± 4 ppm in dry crop contents with visible soil (8 samples) and 15 ± 6 ppm without (21 samples), P&gt;0.05. Table 2 reports means ± SD and no detectable group difference. The study compiled available soil-mineral concentrations from earlier geophagy studies and estimated soil totals using published extraction efficiencies. It did not weigh the soil coating or directly measure the absorbed mineral dose or the fraction of each chick’s dietary mineral intake supplied by soil.

## Findings

### F1: The avian crop-content record lacks a comparison of the physical material sampled

minor / open / confirmed; issue key: tambopata-macaw-crop-contents-and-soil.

Macaw crop contents with visible soil had higher sodium and iron concentrations and lower phosphorus than contents without visible soil. Copper showed no detectable difference. These were observations of naturally provisioned meals.

## Recommended Actions And Acceptance Checks

### ACT1

Add the independent Tambopata field comparison of mineral concentrations in avian crop contents stratified by visible adhering soil.

- Preserve the sole GOLD path and the October esophagus-parent exclusion.
- Identify the macaw crop contents, the nested and pooled observations, and the dry-mass endpoints.
- Keep the comparisons observational, record the copper null and separate total contents from estimated availability.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/crop_content.yaml; Exact avian crop-content GOLD path | supports | GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen inventory contains one classification node and zero organism, study or biosample assertions. The macaw study is an independent material example. The separate GOLD crop record and BTO:0000301 describe organs. |
| E2 | reviews/structured/20261016T062932Z-crop_content-remediation/review.yaml; October parent-scope assessment | supports | GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen inventory contains one classification node and zero organism, study or biosample assertions. The macaw study is an independent material example. The separate GOLD crop record and BTO:0000301 describe organs. |
| E3 | gold.ecosystem:7426; Frozen KGX membership and classification node | supports | GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen inventory contains one classification node and zero organism, study or biosample assertions. The macaw study is an independent material example. The separate GOLD crop record and BTO:0000301 describe organs. |
| E4 | PMID:20496602; Brightsmith et al. 2010, pp. 10–13 and Table 2; discussion on pp. 19–20 | supports | Thirteen field samples were assayed individually. The other 35 contributed to 17 composites: nine combined material from nestmates sampled on the same day, and eight included chicks from different nests. Table 2 counts analytical samples; individual chicks and nests recur. The authors did not assign soil exposure or match food composition between groups. Soil was visible in 19% of the 48 field samples, often as a coating of clay-rich mud on food. The material adhered too strongly to weigh separately. The comparison used visible soil versus no visible soil, so small undetected amounts could occur in the latter group. Mean sodium was 0.057% of dry crop contents with visible soil (8 analytical samples) and 0.012% without visible soil (22 samples), P&lt;0.001. Table 2 prints an inconsistent SD of 0.970% for the latter group; only the sodium means are reported here. Iron averaged 8,286 ± 7,601 ppm in dry crop contents with visible soil (8 samples) and 236 ± 240 ppm without (21 samples), P&lt;0.001. The values are means ± SD. Acid digestion measures iron in the recovered material, including soil particles. Phosphorus averaged 0.35 ± 0.14% of dry crop contents with visible soil (8 samples) and 0.52 ± 0.10% without (21 samples), P&lt;0.001. Values are means ± SD. Copper averaged 15 ± 4 ppm in dry crop contents with visible soil (8 samples) and 15 ± 6 ppm without (21 samples), P&gt;0.05. Table 2 reports means ± SD and no detectable group difference. The study compiled available soil-mineral concentrations from earlier geophagy studies and estimated soil totals using published extraction efficiencies. It did not weigh the soil coating or directly measure the absorbed mineral dose or the fraction of each chick’s dietary mineral intake supplied by soil. |

## Limits And Additional Notes

- GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen inventory contains one classification node and zero organism, study or biosample assertions. The macaw study is an independent material example. The separate GOLD crop record and BTO:0000301 describe organs.
- Thirteen field samples were assayed individually. The other 35 contributed to 17 composites: nine combined material from nestmates sampled on the same day, and eight included chicks from different nests. Table 2 counts analytical samples; individual chicks and nests recur. The authors did not assign soil exposure or match food composition between groups.
- The study compiled available soil-mineral concentrations from earlier geophagy studies and estimated soil totals using published extraction efficiencies. It did not weigh the soil coating or directly measure the absorbed mineral dose or the fraction of each chick’s dietary mineral intake supplied by soil.
- The complete 15-page journal original, provided by the author’s institution, was retained for private verification. The index reports no open-access license. The original PDF, its extracted text and the local scientific reading remain local.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T190339Z-tambopata-macaw-crop-contents-and-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil-bearing crop contents and mineral concentrations from free-living
  macaw chicks
started_at: '2026-12-17T19:01:59.642366Z'
finished_at: '2026-12-17T19:03:39.842337Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original paper, sampling
    and pooling design, Tables 2–4, and contribution estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Macaw crop contents with visible soil had higher sodium and iron concentrations
  and lower phosphorus than contents without visible soil. Copper showed no detectable
  difference. These were observations of naturally provisioned meals.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/crop.yaml
    sha256: d9e6d9c35b061472b6bfcfb0d5d03b373ab26471d9f399a01a09eb44cf75bb2f
    role: context
  - path: data/habitats/host_associated/crop__3de61c58.yaml
    sha256: dbb1a5bdc809fc404d0247cd72f1a25a9fd0341a253a9afee44ae81a2115bead
    role: context
  - path: data/habitats/host_associated/crop_content.yaml
    sha256: 1b4c941f48431eab23f187b119b5779f78e72ec5cfbfbae33df8303c74f4a0e4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261016T062932Z-crop_content-remediation/review.yaml
    sha256: 9963b498f1af70e046fc7e671396582608f6454bfbfce678a8f42b41e06e81c8
    role: context
targets:
- target_id: habitatmech:GOLD.57a0497838
  label: Crop content
  path: data/habitats/host_associated/crop_content.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crop_content.yaml
    role: Authoritative study graph
scope:
  description: From January to March 2005, Brightsmith and colleagues examined 48
    samples of crop contents from 10 free-living scarlet macaw chicks (Ara macao)
    in seven nests at Tambopata, southeastern Peru. The chicks were 13–77 days old.
    The chicks’ parents provisioned the meals.
  selection: GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop.
    Its frozen inventory contains one classification node and zero organism, study
    or biosample assertions. The macaw study is an independent material example. The
    separate GOLD crop record and BTO:0000301 describe organs.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.57a0497838
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/crop_content.yaml
  locator: Exact avian crop-content GOLD path
  summary: GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop.
    Its frozen inventory contains one classification node and zero organism, study
    or biosample assertions. The macaw study is an independent material example. The
    separate GOLD crop record and BTO:0000301 describe organs.
  snapshot_sha256: 1b4c941f48431eab23f187b119b5779f78e72ec5cfbfbae33df8303c74f4a0e4
  accessed_at: '2026-12-17T19:03:39.842337Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261016T062932Z-crop_content-remediation/review.yaml
  locator: October parent-scope assessment
  summary: GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop.
    Its frozen inventory contains one classification node and zero organism, study
    or biosample assertions. The macaw study is an independent material example. The
    separate GOLD crop record and BTO:0000301 describe organs.
  snapshot_sha256: 9963b498f1af70e046fc7e671396582608f6454bfbfce678a8f42b41e06e81c8
  accessed_at: '2026-12-17T19:03:39.842337Z'
  support: supports
- evidence_id: E3
  kind: database
  reference: gold.ecosystem:7426
  locator: Frozen KGX membership and classification node
  summary: GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop.
    Its frozen inventory contains one classification node and zero organism, study
    or biosample assertions. The macaw study is an independent material example. The
    separate GOLD crop record and BTO:0000301 describe organs.
  snapshot_sha256: 5b871797e0a10aa1fc1ce6d6edf98d104fd4fe6e7b2ab09d19c510af06bd37ff
  accessed_at: '2026-12-17T19:03:39.842337Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:20496602
  locator: Brightsmith et al. 2010, pp. 10–13 and Table 2; discussion on pp. 19–20
  summary: 'Thirteen field samples were assayed individually. The other 35 contributed
    to 17 composites: nine combined material from nestmates sampled on the same day,
    and eight included chicks from different nests. Table 2 counts analytical samples;
    individual chicks and nests recur. The authors did not assign soil exposure or
    match food composition between groups. Soil was visible in 19% of the 48 field
    samples, often as a coating of clay-rich mud on food. The material adhered too
    strongly to weigh separately. The comparison used visible soil versus no visible
    soil, so small undetected amounts could occur in the latter group. Mean sodium
    was 0.057% of dry crop contents with visible soil (8 analytical samples) and 0.012%
    without visible soil (22 samples), P<0.001. Table 2 prints an inconsistent SD
    of 0.970% for the latter group; only the sodium means are reported here. Iron
    averaged 8,286 ± 7,601 ppm in dry crop contents with visible soil (8 samples)
    and 236 ± 240 ppm without (21 samples), P<0.001. The values are means ± SD. Acid
    digestion measures iron in the recovered material, including soil particles. Phosphorus
    averaged 0.35 ± 0.14% of dry crop contents with visible soil (8 samples) and 0.52
    ± 0.10% without (21 samples), P<0.001. Values are means ± SD. Copper averaged
    15 ± 4 ppm in dry crop contents with visible soil (8 samples) and 15 ± 6 ppm without
    (21 samples), P>0.05. Table 2 reports means ± SD and no detectable group difference.
    The study compiled available soil-mineral concentrations from earlier geophagy
    studies and estimated soil totals using published extraction efficiencies. It
    did not weigh the soil coating or directly measure the absorbed mineral dose or
    the fraction of each chick’s dietary mineral intake supplied by soil.'
  snapshot_sha256: c83620f762cec504ca7dfe2c4cbc205da40f3d042f119c098a54fb9e735a5547
  accessed_at: '2026-12-17T19:03:39.842337Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/crop_content.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.57a0497838
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-tambopata-macaw-crop/.temp/tambopata-macaw-crop-contents-and-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.57a0497838
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-tambopata-macaw-crop/.temp/tambopata-macaw-crop-contents-and-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-tambopata-macaw-crop/.temp/tambopata-macaw-crop-contents-and-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.57a0497838
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field association between visible adhering soil and directly measured dry-content
    chemistry
  outcome: supported
  summary: 'Thirteen field samples were assayed individually. The other 35 contributed
    to 17 composites: nine combined material from nestmates sampled on the same day,
    and eight included chicks from different nests. Table 2 counts analytical samples;
    individual chicks and nests recur. The authors did not assign soil exposure or
    match food composition between groups. Soil was visible in 19% of the 48 field
    samples, often as a coating of clay-rich mud on food. The material adhered too
    strongly to weigh separately. The comparison used visible soil versus no visible
    soil, so small undetected amounts could occur in the latter group. Mean sodium
    was 0.057% of dry crop contents with visible soil (8 analytical samples) and 0.012%
    without visible soil (22 samples), P<0.001. Table 2 prints an inconsistent SD
    of 0.970% for the latter group; only the sodium means are reported here. Iron
    averaged 8,286 ± 7,601 ppm in dry crop contents with visible soil (8 samples)
    and 236 ± 240 ppm without (21 samples), P<0.001. The values are means ± SD. Acid
    digestion measures iron in the recovered material, including soil particles. Phosphorus
    averaged 0.35 ± 0.14% of dry crop contents with visible soil (8 samples) and 0.52
    ± 0.10% without (21 samples), P<0.001. Values are means ± SD. Copper averaged
    15 ± 4 ppm in dry crop contents with visible soil (8 samples) and 15 ± 6 ppm without
    (21 samples), P>0.05. Table 2 reports means ± SD and no detectable group difference.
    The study compiled available soil-mineral concentrations from earlier geophagy
    studies and estimated soil totals using published extraction efficiencies. It
    did not weigh the soil coating or directly measure the absorbed mineral dose or
    the fraction of each chick’s dietary mineral intake supplied by soil.'
  target_ids:
  - habitatmech:GOLD.57a0497838
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: tambopata-macaw-crop-contents-and-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The avian crop-content record lacks a comparison of the physical material
    sampled
  description: Macaw crop contents with visible soil had higher sodium and iron concentrations
    and lower phosphorus than contents without visible soil. Copper showed no detectable
    difference. These were observations of naturally provisioned meals.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.57a0497838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crop_content.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the independent Tambopata field comparison of mineral concentrations
    in avian crop contents stratified by visible adhering soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the sole GOLD path and the October esophagus-parent exclusion.
  - Identify the macaw crop contents, the nested and pooled observations, and the
    dry-mass endpoints.
  - Keep the comparisons observational, record the copper null and separate total
    contents from estimated availability.
  target_ids:
  - habitatmech:GOLD.57a0497838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crop_content.yaml
    role: Authoritative study graph
limitations:
- GOLD ecosystem 7426 identifies the contents of a bird’s esophageal crop. Its frozen
  inventory contains one classification node and zero organism, study or biosample
  assertions. The macaw study is an independent material example. The separate GOLD
  crop record and BTO:0000301 describe organs.
- 'Thirteen field samples were assayed individually. The other 35 contributed to 17
  composites: nine combined material from nestmates sampled on the same day, and eight
  included chicks from different nests. Table 2 counts analytical samples; individual
  chicks and nests recur. The authors did not assign soil exposure or match food composition
  between groups.'
- The study compiled available soil-mineral concentrations from earlier geophagy studies
  and estimated soil totals using published extraction efficiencies. It did not weigh
  the soil coating or directly measure the absorbed mineral dose or the fraction of
  each chick’s dietary mineral intake supplied by soil.
- The complete 15-page journal original, provided by the author’s institution, was
  retained for private verification. The index reports no open-access license. The
  original PDF, its extracted text and the local scientific reading remain local.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T062932Z-crop_content-remediation
  relationship: Preserves the October exclusion of the esophagus parent, and keeps
    the crop organs separate from their lumen contents.
```
