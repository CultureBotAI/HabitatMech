# Humus-horizon pH and basal respiration one year after field liming at Rájec-Němčice

- Review: 20261216T152604Z-rajec-forest-humus-liming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:24:18.754227Z
- Finished UTC: 2026-12-16T15:26:04.654353Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Rájec-Němčice, forest H-horizon samples from a subplot limed at 9 t/ha had higher mean water and KCl pH than the unlimed subplot. Laboratory basal respiration of the recovered humus was higher at 9 t/ha and lower at 26 t/ha than in the unlimed subplot. Each dose occupied a single subplot.

## Scope And Provenance

The separately collected H humus horizon in one spruce stand at Rájec-Němčice, sampled one year after field liming.

Selection: GOLD 6007 identifies humus from temperate forest soil. Rosíková et al. name the organic H horizon of humification in the Rájec-Němčice forest profile and sample it separately from the underlying organomineral A horizon. The field site was a 110-year-old Norway spruce stand at 623 m in a moderately warm and humid region of the Czech Republic.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.415be372cd | data/habitats/terrestrial/humus.yaml | generated | temperate forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |

## Scientific And Domain Assessments

### Humus pH and basal respiration across field liming subplots at Rájec-Němčice

evidence: supported. Targets: habitatmech:GOLD.415be372cd.

At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic Cambisol had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field plot was divided into seven subplots, each receiving a different dose of dolomitic limestone, including an unlimed comparison. Three H-horizon samples per subplot were collected in November 2016. The sampled subplots supplied one field unit per dose. One year after lime application, the mean pH of H-horizon material measured in water was 0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot. Figure 1a shows means of approximately 4.1 and 3.65, respectively, with standard deviations. The paper reports P = 0.0004 for this sampled contrast. One subplot received each dose. The corresponding H-horizon pH measured in KCl was 0.29 units higher in the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus 2.9 in Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid ratio for both pH measurements. The Results give inconsistent significance statements for the KCl measurement, so this edge records the measured difference only. Rosíková et al. measured basal respiration on recovered H-horizon samples from the limed and unlimed subplots. A laboratory incubation measured CO₂ released from sieved humus, expressed as carbon per unit dry soil mass and time. The study also measured soil-surface efflux in the field, which integrated across components of the soil profile. In Fig. 4a, the mean basal respiration of H-horizon samples from the 0, 9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry soil h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and the 26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the sample means. There was one field subplot per dose.

## Findings

### F1: The Czech field trial supplies independently measured H-horizon responses to liming

minor / open / confirmed; issue key: rajec-forest-humus-liming.

At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic Cambisol had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field plot was divided into seven subplots, each receiving a different dose of dolomitic limestone, including an unlimed comparison. Three H-horizon samples per subplot were collected in November 2016. The sampled subplots supplied one field unit per dose. One year after lime application, the mean pH of H-horizon material measured in water was 0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot. Figure 1a shows means of approximately 4.1 and 3.65, respectively, with standard deviations. The paper reports P = 0.0004 for this sampled contrast. One subplot received each dose. The corresponding H-horizon pH measured in KCl was 0.29 units higher in the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus 2.9 in Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid ratio for both pH measurements. The Results give inconsistent significance statements for the KCl measurement, so this edge records the measured difference only. Rosíková et al. measured basal respiration on recovered H-horizon samples from the limed and unlimed subplots. A laboratory incubation measured CO₂ released from sieved humus, expressed as carbon per unit dry soil mass and time. The study also measured soil-surface efflux in the field, which integrated across components of the soil profile. In Fig. 4a, the mean basal respiration of H-horizon samples from the 0, 9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry soil h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and the 26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the sample means. There was one field subplot per dose.

## Recommended Actions And Acceptance Checks

### ACT1

Append the one-year humus pH and basal respiration comparisons at Rájec-Němčice.

- Match the material to the named organic horizon of humification with separate H and A sampling.
- Verify pH contrasts in water and KCl and the original KCl significance discrepancy.
- Read actual Fig. 4a, its units and error bars, distinguish one subplot per dose and subsamples, and preserve the previous Maryland graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/humus.yaml; Native identity and source attestation | supports | GOLD 6007 identifies humus from temperate forest soil. Rosíková et al. name the organic H horizon of humification in the Rájec-Němčice forest profile and sample it separately from the underlying organomineral A horizon. The field site was a 110-year-old Norway spruce stand at 623 m in a moderately warm and humid region of the Czech Republic. |
| E2 | https://doi.org/10.3832/ifor2894-012; Rosíková et al. (2019), pp. 358–359. Site description, experimental design, soil sampling and laboratory determination of soil properties. | supports | At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic Cambisol had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field plot was divided into seven subplots, each receiving a different dose of dolomitic limestone, including an unlimed comparison. Three H-horizon samples per subplot were collected in November 2016. The sampled subplots supplied one field unit per dose. |
| E3 | https://doi.org/10.3832/ifor2894-012; Figure 1a, white bars (pH in water), November 2016; Results pp. 359–360. | supports | One year after lime application, the mean pH of H-horizon material measured in water was 0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot. Figure 1a shows means of approximately 4.1 and 3.65, respectively, with standard deviations. The paper reports P = 0.0004 for this sampled contrast. One subplot received each dose. |
| E4 | https://doi.org/10.3832/ifor2894-012; Figure 1a, dark bars (pH in KCl); Methods p. 359 and Results pp. 359–360. | supports | The corresponding H-horizon pH measured in KCl was 0.29 units higher in the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus 2.9 in Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid ratio for both pH measurements. The Results give inconsistent significance statements for the KCl measurement, so this edge records the measured difference only. |
| E5 | https://doi.org/10.3832/ifor2894-012; Laboratory determination of soil properties on p. 359 and soil characteristics after liming on pp. 361–362. | supports | Rosíková et al. measured basal respiration on recovered H-horizon samples from the limed and unlimed subplots. A laboratory incubation measured CO₂ released from sieved humus, expressed as carbon per unit dry soil mass and time. The study also measured soil-surface efflux in the field, which integrated across components of the soil profile. |
| E6 | https://doi.org/10.3832/ifor2894-012; Figure 4a on p. 362, H-horizon basal respiration; 0, 9, and 26 t/ha. | supports | In Fig. 4a, the mean basal respiration of H-horizon samples from the 0, 9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry soil h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and the 26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the sample means. There was one field subplot per dose. |

## Limits And Additional Notes

- Each of the seven doses was applied to one 5 × 20 m subplot within one 35 × 20 m stand plot. The paper does not describe randomized allocation. Three samples of the H horizon within each subplot are subsamples. Treatment differences may include pre-existing spatial differences between subplots.
- The initial November 2015 survey reports 13 H samples for the stand. Its pooled pH does not supply the pretreatment mean for each subplot. The comparisons in the graph use the November 2016 unlimed subplot as the contemporaneous reference.
- The two pH measurements used different liquids. Fig. 1 gives standard deviations. The published Results assign both significant and nonsignificant language to H-horizon KCl pH; they give specific comparison P values for water pH. No statistical conclusion about KCl is encoded.
- The basal respiration values are approximate Fig. 4a means from recovered H-horizon samples. Its confidence intervals concern observations inside the sampled subplots. The field surface chambers and their seasonal normalized CO₂ flux describe another measurement and do not measure humus-specific field respiration. No taxon or enzyme was assigned the CO₂ release.
- GOLD 6007 identifies humus from temperate forest soil. Rosíková et al. name the organic H horizon of humification in the Rájec-Němčice forest profile and sample it separately from the underlying organomineral A horizon. The field site was a 110-year-old Norway spruce stand at 623 m in a moderately warm and humid region of the Czech Republic.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T152604Z-rajec-forest-humus-liming
kind: record
repository: CultureBotAI/HabitatMech
title: Humus-horizon pH and basal respiration one year after field liming at Rájec-Němčice
started_at: '2026-12-16T15:24:18.754227Z'
finished_at: '2026-12-16T15:26:04.654353Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original plot allocation, sampling horizon, Figures
    1a and 4a and their captions against the published Results and a second scientific
    reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Rájec-Němčice, forest H-horizon samples from a subplot limed at 9 t/ha
  had higher mean water and KCl pH than the unlimed subplot. Laboratory basal respiration
  of the recovered humus was higher at 9 t/ha and lower at 26 t/ha than in the unlimed
  subplot. Each dose occupied a single subplot.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/humus.yaml
    sha256: 19ae031d3e5939e26f42419ca26a5cfdbbec1fecbf6e4ec189916b083156f61f
    role: target
  - path: reviews/structured/20261211T132652Z-forest-humus-evidence-gaps/review.yaml
    sha256: 5699429485dfe57e553c4f833a657dd6afa20f4e44f7a388988665e06a19292e
    role: context
  - path: reviews/structured/20261211T181916Z-temperate-humus-water-regime-responses/review.yaml
    sha256: 787a0a546c3589b21200b760d20cfaeb47c8d5d6ecf1029f052680c1d30ebd2f
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.415be372cd
  label: temperate forest humus
  path: data/habitats/terrestrial/humus.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
scope:
  description: The separately collected H humus horizon in one spruce stand at Rájec-Němčice,
    sampled one year after field liming.
  selection: GOLD 6007 identifies humus from temperate forest soil. Rosíková et al.
    name the organic H horizon of humification in the Rájec-Němčice forest profile
    and sample it separately from the underlying organomineral A horizon. The field
    site was a 110-year-old Norway spruce stand at 623 m in a moderately warm and
    humid region of the Czech Republic.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.415be372cd
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/humus.yaml
  locator: Native identity and source attestation
  summary: GOLD 6007 identifies humus from temperate forest soil. Rosíková et al.
    name the organic H horizon of humification in the Rájec-Němčice forest profile
    and sample it separately from the underlying organomineral A horizon. The field
    site was a 110-year-old Norway spruce stand at 623 m in a moderately warm and
    humid region of the Czech Republic.
  snapshot_sha256: 19ae031d3e5939e26f42419ca26a5cfdbbec1fecbf6e4ec189916b083156f61f
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3832/ifor2894-012
  locator: Rosíková et al. (2019), pp. 358–359. Site description, experimental design,
    soil sampling and laboratory determination of soil properties.
  summary: At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic Cambisol
    had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field plot was
    divided into seven subplots, each receiving a different dose of dolomitic limestone,
    including an unlimed comparison. Three H-horizon samples per subplot were collected
    in November 2016. The sampled subplots supplied one field unit per dose.
  snapshot_sha256: bcdae90c3a63d2b54f5b01d9e84d96739ceb15f535dd5f92e451eb8311c3e4e8
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3832/ifor2894-012
  locator: Figure 1a, white bars (pH in water), November 2016; Results pp. 359–360.
  summary: One year after lime application, the mean pH of H-horizon material measured
    in water was 0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot.
    Figure 1a shows means of approximately 4.1 and 3.65, respectively, with standard
    deviations. The paper reports P = 0.0004 for this sampled contrast. One subplot
    received each dose.
  snapshot_sha256: 28b833076e9ff2bb082066e4257dc6aef41760678a7b8233d397f21ad401042f
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3832/ifor2894-012
  locator: Figure 1a, dark bars (pH in KCl); Methods p. 359 and Results pp. 359–360.
  summary: The corresponding H-horizon pH measured in KCl was 0.29 units higher in
    the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus 2.9 in
    Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid ratio
    for both pH measurements. The Results give inconsistent significance statements
    for the KCl measurement, so this edge records the measured difference only.
  snapshot_sha256: 28b833076e9ff2bb082066e4257dc6aef41760678a7b8233d397f21ad401042f
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3832/ifor2894-012
  locator: Laboratory determination of soil properties on p. 359 and soil characteristics
    after liming on pp. 361–362.
  summary: Rosíková et al. measured basal respiration on recovered H-horizon samples
    from the limed and unlimed subplots. A laboratory incubation measured CO₂ released
    from sieved humus, expressed as carbon per unit dry soil mass and time. The study
    also measured soil-surface efflux in the field, which integrated across components
    of the soil profile.
  snapshot_sha256: bcdae90c3a63d2b54f5b01d9e84d96739ceb15f535dd5f92e451eb8311c3e4e8
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3832/ifor2894-012
  locator: Figure 4a on p. 362, H-horizon basal respiration; 0, 9, and 26 t/ha.
  summary: In Fig. 4a, the mean basal respiration of H-horizon samples from the 0,
    9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry soil
    h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and the
    26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the sample
    means. There was one field subplot per dose.
  snapshot_sha256: e764c2ea35e149091509f2e34802f4f61163aa0a7a28518377a73bed5b691239
  accessed_at: '2026-12-16T15:26:04.654353Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/humus.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rajec-forest-humus-liming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rajec-forest-humus-liming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rajec-forest-humus-liming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Humus pH and basal respiration across field liming subplots at Rájec-Němčice
  outcome: supported
  summary: At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic Cambisol
    had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field plot was
    divided into seven subplots, each receiving a different dose of dolomitic limestone,
    including an unlimed comparison. Three H-horizon samples per subplot were collected
    in November 2016. The sampled subplots supplied one field unit per dose. One year
    after lime application, the mean pH of H-horizon material measured in water was
    0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot. Figure
    1a shows means of approximately 4.1 and 3.65, respectively, with standard deviations.
    The paper reports P = 0.0004 for this sampled contrast. One subplot received each
    dose. The corresponding H-horizon pH measured in KCl was 0.29 units higher in
    the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus 2.9 in
    Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid ratio
    for both pH measurements. The Results give inconsistent significance statements
    for the KCl measurement, so this edge records the measured difference only. Rosíková
    et al. measured basal respiration on recovered H-horizon samples from the limed
    and unlimed subplots. A laboratory incubation measured CO₂ released from sieved
    humus, expressed as carbon per unit dry soil mass and time. The study also measured
    soil-surface efflux in the field, which integrated across components of the soil
    profile. In Fig. 4a, the mean basal respiration of H-horizon samples from the
    0, 9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry
    soil h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and
    the 26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the
    sample means. There was one field subplot per dose.
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: rajec-forest-humus-liming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Czech field trial supplies independently measured H-horizon responses
    to liming
  description: At Rájec-Němčice in the Czech Republic, one spruce stand on a Haplic
    Cambisol had a 3.0–4.5 cm thick H humus horizon. In November 2015 a single field
    plot was divided into seven subplots, each receiving a different dose of dolomitic
    limestone, including an unlimed comparison. Three H-horizon samples per subplot
    were collected in November 2016. The sampled subplots supplied one field unit
    per dose. One year after lime application, the mean pH of H-horizon material measured
    in water was 0.46 pH units higher in the 9 t/ha subplot than in the unlimed subplot.
    Figure 1a shows means of approximately 4.1 and 3.65, respectively, with standard
    deviations. The paper reports P = 0.0004 for this sampled contrast. One subplot
    received each dose. The corresponding H-horizon pH measured in KCl was 0.29 units
    higher in the 9 t/ha subplot than in the unlimed subplot, approximately 3.2 versus
    2.9 in Fig. 1a. The investigators used air-dried soil and a 1:5 soil-to-liquid
    ratio for both pH measurements. The Results give inconsistent significance statements
    for the KCl measurement, so this edge records the measured difference only. Rosíková
    et al. measured basal respiration on recovered H-horizon samples from the limed
    and unlimed subplots. A laboratory incubation measured CO₂ released from sieved
    humus, expressed as carbon per unit dry soil mass and time. The study also measured
    soil-surface efflux in the field, which integrated across components of the soil
    profile. In Fig. 4a, the mean basal respiration of H-horizon samples from the
    0, 9 and 26 t/ha subplots was approximately 2.55, 3.7 and 1.7 µg CO₂-C g⁻¹ dry
    soil h⁻¹, respectively. The 9 t/ha subplot had the highest plotted response and
    the 26 t/ha subplot the lowest. Figure 4 gives 95% confidence intervals for the
    sample means. There was one field subplot per dose.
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
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the one-year humus pH and basal respiration comparisons at Rájec-Němčice.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the material to the named organic horizon of humification with separate
    H and A sampling.
  - Verify pH contrasts in water and KCl and the original KCl significance discrepancy.
  - Read actual Fig. 4a, its units and error bars, distinguish one subplot per dose
    and subsamples, and preserve the previous Maryland graph.
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
limitations:
- Each of the seven doses was applied to one 5 × 20 m subplot within one 35 × 20 m
  stand plot. The paper does not describe randomized allocation. Three samples of
  the H horizon within each subplot are subsamples. Treatment differences may include
  pre-existing spatial differences between subplots.
- The initial November 2015 survey reports 13 H samples for the stand. Its pooled
  pH does not supply the pretreatment mean for each subplot. The comparisons in the
  graph use the November 2016 unlimed subplot as the contemporaneous reference.
- The two pH measurements used different liquids. Fig. 1 gives standard deviations.
  The published Results assign both significant and nonsignificant language to H-horizon
  KCl pH; they give specific comparison P values for water pH. No statistical conclusion
  about KCl is encoded.
- The basal respiration values are approximate Fig. 4a means from recovered H-horizon
  samples. Its confidence intervals concern observations inside the sampled subplots.
  The field surface chambers and their seasonal normalized CO₂ flux describe another
  measurement and do not measure humus-specific field respiration. No taxon or enzyme
  was assigned the CO₂ release.
- GOLD 6007 identifies humus from temperate forest soil. Rosíková et al. name the
  organic H horizon of humification in the Rájec-Němčice forest profile and sample
  it separately from the underlying organomineral A horizon. The field site was a
  110-year-old Norway spruce stand at 623 m in a moderately warm and humid region
  of the Czech Republic.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The previous Maryland humus drying and rewetting study and its resolved
    F39 graph-gap disposition are retained. The new trial concerns an independent
    spruce stand, a field limestone treatment and H-horizon pH and basal respiration.
```
