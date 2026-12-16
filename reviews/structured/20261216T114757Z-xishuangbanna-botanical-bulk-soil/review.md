# Field response to litter supply in botanical garden bulk soil

- Review: 20261216T114757Z-xishuangbanna-botanical-bulk-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:45:34.276847Z
- Finished UTC: 2026-12-16T11:47:57.416149Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

For rainforest soil incubated at the rainforest site, the mean soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars).

## Scope And Provenance

Zhang et al. studied root-excluded mesocosms buried in the seasonal rainforest and the adjacent rubber plantation at Xishuangbanna Tropical Botanical Garden, China. This comparison uses only rainforest soil incubated at its rainforest site, with local rainforest litter supplied or withheld.

Selection: The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Botanical garden &gt; Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples share a garden local context and bulk-soil medium in the separate environmental-triad inventory. The Xishuangbanna mesocosms provide independent root-excluded garden material. A link between this experiment and those GOLD samples has not been established.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4a93adc46e | data/habitats/terrestrial/bulk_soil__72bc946c.yaml | generated | botanical garden bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |

## Scientific And Domain Assessments

### Chamber-measured soil CO₂ efflux under two rainforest litter regimes

evidence: supported. Targets: habitatmech:GOLD.4a93adc46e.

Soil from 0–10 cm was sieved to remove roots before placement in field mesocosms. The researchers isolated the soil from below with two layers of 53 µm mesh. They randomly positioned six mesocosms in each of five plots per stand, one per soil-source and litter combination. Rainforest litter was added every ten days in the selected litter treatment. During measurements the researchers moved the surface litter aside and recorded CO₂ accumulation in a chamber over the soil. They sampled in November and the following February, April and August. Figure 1 summarizes the chamber measurements as mean rates with standard deviations across five plots. For rainforest soil incubated at the rainforest site, the mean soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars). The repeated-measures analysis in Figure 1 reports P = 0.002 for the litter factor across the full design and P = 0.0123 for the site-by-litter interaction. No pairwise P value is supplied for these two bars. The text’s approximately 68% is the overall comparison of litter exclusion with litter input.

## Findings

### F1: The existing inoculum comparison leaves a field response of botanical garden bulk soil undocumented

minor / open / confirmed; issue key: xishuangbanna-botanical-bulk-soil.

Zhang et al. studied root-excluded mesocosms buried in the seasonal rainforest and the adjacent rubber plantation at Xishuangbanna Tropical Botanical Garden, China. This comparison uses only rainforest soil incubated at its rainforest site, with local rainforest litter supplied or withheld. For rainforest soil incubated at the rainforest site, the mean soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars). The existing Utrecht experiment used a growth chamber and evaluated inoculum composition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Xishuangbanna rainforest litter-input comparison and the measured CO₂ efflux of root-excluded botanical garden soil.

- Preserve the resolved Utrecht graph, earlier history and all keyed GOLD inputs.
- Confirm the selected black bars share the same donor soil and rainforest incubation site, the units are rates and the original figure gives between-plot SD.
- Verify the complete projected canary and run native overlay, strict record and session history validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__72bc946c.yaml; Native soil identity and earlier Utrecht experiment | supports | The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Botanical garden &gt; Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples share a garden local context and bulk-soil medium in the separate environmental-triad inventory. The Xishuangbanna mesocosms provide independent root-excluded garden material. A link between this experiment and those GOLD samples has not been established. |
| E2 | GOLD 5867; Frozen path, corresponding BioSample and environmental-triad rows | supports | The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Botanical garden &gt; Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples share a garden local context and bulk-soil medium in the separate environmental-triad inventory. The Xishuangbanna mesocosms provide independent root-excluded garden material. A link between this experiment and those GOLD samples has not been established. |
| E3 | https://doi.org/10.1016/j.agrformet.2021.108623; Methods §§2.1–2.4, Results §3.1 and Figure 1 (black bars in SiteSR group) | supports | Soil from 0–10 cm was sieved to remove roots before placement in field mesocosms. The researchers isolated the soil from below with two layers of 53 µm mesh. They randomly positioned six mesocosms in each of five plots per stand, one per soil-source and litter combination. Rainforest litter was added every ten days in the selected litter treatment. During measurements the researchers moved the surface litter aside and recorded CO₂ accumulation in a chamber over the soil. They sampled in November and the following February, April and August. Figure 1 summarizes the chamber measurements as mean rates with standard deviations across five plots. For rainforest soil incubated at the rainforest site, the mean soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars). The repeated-measures analysis in Figure 1 reports P = 0.002 for the litter factor across the full design and P = 0.0123 for the site-by-litter interaction. No pairwise P value is supplied for these two bars. The text’s approximately 68% is the overall comparison of litter exclusion with litter input. |
| E4 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; Prior applied review, finding F5 | supports | The applied review resolved finding F5, botanical-garden-bulk-soil-inoculum-graph, for the Utrecht inoculum experiment. The Xishuangbanna field study concerns a separate process and finding. |

## Limits And Additional Notes

- Soil was removed, sieved and reinstalled in field mesocosms. The published result applies to this disturbed, root-excluded soil in one stand.
- The chamber records surface CO₂ efflux. Microbial decomposition is the authors’ interpretation. The experiment did not partition soil-derived from litter-derived CO₂ or identify a responsible organism. The four visits do not provide a continuous annual flux integral.
- The plotted treatment means are approximate. The authors report no pairwise significance test for this within-stand contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T114757Z-xishuangbanna-botanical-bulk-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Field response to litter supply in botanical garden bulk soil
started_at: '2026-12-16T11:45:34.276847Z'
finished_at: '2026-12-16T11:47:57.416149Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native definition and original source counts,
    the prior resolved Utrecht experiment and the full institute-hosted journal article.
    I read the two rainforest-soil bars against the original Figure 1 axis and checked
    the sampling calendar and analysis against the Methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: For rainforest soil incubated at the rainforest site, the mean soil CO₂ efflux
  was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻²
  s⁻¹ with litter withheld (Figure 1, black bars).
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
    sha256: 7a11e56ff7d2b1c446b095a53283c3ff7614e6f6ff0bd833b599fd03a94469c3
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
targets:
- target_id: habitatmech:GOLD.4a93adc46e
  label: botanical garden bulk soil
  path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
scope:
  description: Zhang et al. studied root-excluded mesocosms buried in the seasonal
    rainforest and the adjacent rubber plantation at Xishuangbanna Tropical Botanical
    Garden, China. This comparison uses only rainforest soil incubated at its rainforest
    site, with local rainforest litter supplied or withheld.
  selection: The frozen GOLD path Environmental > Terrestrial > Soil > Botanical garden
    > Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples
    share a garden local context and bulk-soil medium in the separate environmental-triad
    inventory. The Xishuangbanna mesocosms provide independent root-excluded garden
    material. A link between this experiment and those GOLD samples has not been established.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4a93adc46e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  locator: Native soil identity and earlier Utrecht experiment
  summary: The frozen GOLD path Environmental > Terrestrial > Soil > Botanical garden
    > Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples
    share a garden local context and bulk-soil medium in the separate environmental-triad
    inventory. The Xishuangbanna mesocosms provide independent root-excluded garden
    material. A link between this experiment and those GOLD samples has not been established.
  snapshot_sha256: 7a11e56ff7d2b1c446b095a53283c3ff7614e6f6ff0bd833b599fd03a94469c3
  accessed_at: '2026-12-16T11:47:57.416149Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD 5867
  locator: Frozen path, corresponding BioSample and environmental-triad rows
  summary: The frozen GOLD path Environmental > Terrestrial > Soil > Botanical garden
    > Bulk soil is attributed to one organism (ecosystem node 5867). Six GOLD BioSamples
    share a garden local context and bulk-soil medium in the separate environmental-triad
    inventory. The Xishuangbanna mesocosms provide independent root-excluded garden
    material. A link between this experiment and those GOLD samples has not been established.
  snapshot_sha256: ce40c1469242efe3a9b23d64a9f2bba06fc922d9d632dc59f56454d05f31bb14
  accessed_at: '2026-12-16T11:47:57.416149Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Methods §§2.1–2.4, Results §3.1 and Figure 1 (black bars in SiteSR group)
  summary: Soil from 0–10 cm was sieved to remove roots before placement in field
    mesocosms. The researchers isolated the soil from below with two layers of 53
    µm mesh. They randomly positioned six mesocosms in each of five plots per stand,
    one per soil-source and litter combination. Rainforest litter was added every
    ten days in the selected litter treatment. During measurements the researchers
    moved the surface litter aside and recorded CO₂ accumulation in a chamber over
    the soil. They sampled in November and the following February, April and August.
    Figure 1 summarizes the chamber measurements as mean rates with standard deviations
    across five plots. For rainforest soil incubated at the rainforest site, the mean
    soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs
    and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars). The repeated-measures
    analysis in Figure 1 reports P = 0.002 for the litter factor across the full design
    and P = 0.0123 for the site-by-litter interaction. No pairwise P value is supplied
    for these two bars. The text’s approximately 68% is the overall comparison of
    litter exclusion with litter input.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-16T11:47:57.416149Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: Prior applied review, finding F5
  summary: The applied review resolved finding F5, botanical-garden-bulk-soil-inoculum-graph,
    for the Utrecht inoculum experiment. The Xishuangbanna field study concerns a
    separate process and finding.
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
  accessed_at: '2026-12-16T11:47:57.416149Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-botanical-bulk-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-botanical-bulk-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-botanical-bulk-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Chamber-measured soil CO₂ efflux under two rainforest litter regimes
  outcome: supported
  summary: Soil from 0–10 cm was sieved to remove roots before placement in field
    mesocosms. The researchers isolated the soil from below with two layers of 53
    µm mesh. They randomly positioned six mesocosms in each of five plots per stand,
    one per soil-source and litter combination. Rainforest litter was added every
    ten days in the selected litter treatment. During measurements the researchers
    moved the surface litter aside and recorded CO₂ accumulation in a chamber over
    the soil. They sampled in November and the following February, April and August.
    Figure 1 summarizes the chamber measurements as mean rates with standard deviations
    across five plots. For rainforest soil incubated at the rainforest site, the mean
    soil CO₂ efflux was approximately 6.0 µmol m⁻² s⁻¹ with rainforest litter inputs
    and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure 1, black bars). The repeated-measures
    analysis in Figure 1 reports P = 0.002 for the litter factor across the full design
    and P = 0.0123 for the site-by-litter interaction. No pairwise P value is supplied
    for these two bars. The text’s approximately 68% is the overall comparison of
    litter exclusion with litter input.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: xishuangbanna-botanical-bulk-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing inoculum comparison leaves a field response of botanical garden
    bulk soil undocumented
  description: Zhang et al. studied root-excluded mesocosms buried in the seasonal
    rainforest and the adjacent rubber plantation at Xishuangbanna Tropical Botanical
    Garden, China. This comparison uses only rainforest soil incubated at its rainforest
    site, with local rainforest litter supplied or withheld. For rainforest soil incubated
    at the rainforest site, the mean soil CO₂ efflux was approximately 6.0 µmol m⁻²
    s⁻¹ with rainforest litter inputs and 3.9 µmol m⁻² s⁻¹ with litter withheld (Figure
    1, black bars). The existing Utrecht experiment used a growth chamber and evaluated
    inoculum composition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Xishuangbanna rainforest litter-input comparison and the measured
    CO₂ efflux of root-excluded botanical garden soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the resolved Utrecht graph, earlier history and all keyed GOLD inputs.
  - Confirm the selected black bars share the same donor soil and rainforest incubation
    site, the units are rates and the original figure gives between-plot SD.
  - Verify the complete projected canary and run native overlay, strict record and
    session history validation.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
limitations:
- Soil was removed, sieved and reinstalled in field mesocosms. The published result
  applies to this disturbed, root-excluded soil in one stand.
- The chamber records surface CO₂ efflux. Microbial decomposition is the authors’
  interpretation. The experiment did not partition soil-derived from litter-derived
  CO₂ or identify a responsible organism. The four visits do not provide a continuous
  annual flux integral.
- The plotted treatment means are approximate. The authors report no pairwise significance
  test for this within-stand contrast.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The applied review resolved finding F5, botanical-garden-bulk-soil-inoculum-graph,
    for the Utrecht inoculum experiment. The Xishuangbanna field study concerns a
    separate process and finding.
```
