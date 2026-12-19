# Review fungal community structure and enzyme activity in temperate forest humus

- Review: 20261219T053837Z-xaverovsky-haj-temperate-humus-and-fungal-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:37:24.384305Z
- Finished UTC: 2026-12-19T05:38:37.240767Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four field plots supplied H-horizon humus over four seasons. N-acetylglucosaminidase activity peaked in winter, while the study detected no seasonal difference in H-horizon ergosterol or fungal diversity. The humus fungal assemblage shared more members with the underlying Ah than with the surface litter.

## Scope And Provenance

Four field plots supplied H-horizon humus over four seasons. N-acetylglucosaminidase activity peaked in winter, while the study detected no seasonal difference in H-horizon ergosterol or fungal diversity. The humus fungal assemblage shared more members with the underlying Ah than with the surface litter.

Selection: GOLD places this humus under temperate forest soil. The oak-forest investigators separated the humified H material from fresh litter and the upper mineral soil on each field visit. GOLD 6007 is a classification entry and does not identify an individual Czech sample.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c76b6adadef98c0143e12f50145fd7214c76925c.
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

### Replicated seasonal fungal community measurements on a separately sampled forest H horizon

evidence: supported. Targets: habitatmech:GOLD.415be372cd.

Voříšková et al., Figs. 1–2 and Results, pp. 271–273. Mean ergosterol in L, H and Ah was 188.1 ± 18.4, 31.9 ± 2.9 and 8.1 ± 1.1 µg per gram dry material, respectively (SE, 16 plot-by-visit composites per horizon, three distinct significance letters). For H the authors also give 76 µg per gram of organic matter. The four seasonal H means read approximately 32, 42, 26 and 30 µg/g dry material in Fig. 1, with no seasonal separation reported. The Results give a range of 26–36 µg/g, which omits the plotted July value. Ergosterol serves as a fungal biomass marker. Voříšková et al., Fig. 1, p. 271. H-horizon extracts showed mean N-acetylglucosaminidase activities of approximately 6, 11, 14 and 33 U/g in May, July, October and February, respectively. The figure gives SE across the four plots. The first three means share the letter b and February carries a. This assay measures potential extracellular enzyme activity in the collected humus. The seasonal observations do not isolate a temperature or litter-input effect.

## Findings

### F1: Seasonal measurements of humified H-horizon fungal communities and enzyme activity are missing

minor / open / confirmed; issue key: xaverovsky-haj-temperate-humus-and-fungal-community.

The earlier humus graphs address porewater chemistry, one field subplot per lime dose, and soluble phosphorus. Replicated H-horizon plot composites support a separate set of fungal community and extracellular-enzyme observations.

## Recommended Actions And Acceptance Checks

### ACT1

Add replicated H-horizon measurements with separate mass bases, observed seasonal contrasts and matched neighboring horizons.

- Verify the four field plots, one forest and independently separated humified H horizon.
- Check the point estimates against the original H curves, their different significance letters and the prose discrepancy.
- Verify the separate dry-mass and organic-matter denominators and the scope of the fungal diversity and Jaccard tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.415be372cd; GOLD ecosystem:6007, Temperate forest &gt; Humus. | supports | GOLD places this humus under temperate forest soil. The oak-forest investigators separated the humified H material from fresh litter and the upper mineral soil on each field visit. GOLD 6007 is a classification entry and does not identify an individual Czech sample. |
| E2 | DOI:10.1111/nph.12481; Published pp. 269–274. Materials and Methods, Figs. 1–2 and Results. | supports | Voříšková et al., Materials and Methods, pp. 269–270. In the Xaverovský Háj Natural Reserve near Prague, the investigators sampled the humic H horizon (described as approximately 1–3 cm) separately from surface litter (L) and upper mineral soil (Ah). Four 10 m² plots about 100 m apart were visited in May, July, October and February. Six cores from each plot and visit furnished one composite per horizon. Each horizon therefore supplied 16 plot-by-visit observations from four plots in one sessile oak forest. Voříšková et al., Figs. 1–2 and Results, pp. 271–273. Mean ergosterol in L, H and Ah was 188.1 ± 18.4, 31.9 ± 2.9 and 8.1 ± 1.1 µg per gram dry material, respectively (SE, 16 plot-by-visit composites per horizon, three distinct significance letters). For H the authors also give 76 µg per gram of organic matter. The four seasonal H means read approximately 32, 42, 26 and 30 µg/g dry material in Fig. 1, with no seasonal separation reported. The Results give a range of 26–36 µg/g, which omits the plotted July value. Ergosterol serves as a fungal biomass marker. |
| E3 | DOI:10.1111/nph.12481; Seasonal humus markers digitized in Fig. 1, p. 271. Horizon comparisons tabulated in Fig. 2, p. 273, and in Results on p. 274. | supports | Voříšková et al., Fig. 1, p. 271. H-horizon extracts showed mean N-acetylglucosaminidase activities of approximately 6, 11, 14 and 33 U/g in May, July, October and February, respectively. The figure gives SE across the four plots. The first three means share the letter b and February carries a. This assay measures potential extracellular enzyme activity in the collected humus. The seasonal observations do not isolate a temperature or litter-input effect. Voříšková et al., Results, p. 274. At 1,800 fungal sequence reads per sample, the reported fungal Shannon–Wiener estimates were 4.51 ± 0.49 in L, 4.05 ± 0.36 in H and 3.43 ± 0.40 in Ah. The L–H comparison gave P = 0.003 and H–Ah gave P &lt; 0.0001. The study detected no seasonal difference in H diversity. The figures for adjacent horizons are paired environmental comparisons in the same sampled forest. Voříšková et al., Results, p. 274. In samples matched by plot and season, H and Ah had a mean Jaccard similarity of 0.513 for fungal community membership, compared with 0.451 for L and H (P = 0.013). Within H alone the mean similarity between plots in a given season was 0.402, and between seasons within a given plot it was 0.422. The P value concerns the two neighboring-horizon comparisons. Each index describes overlap in observed community membership. |

## Limits And Additional Notes

- One forest supplied four spatial plots revisited over four seasons. Plot-by-visit composites from the three horizons were matched in space and time.
- The H-horizon seasonal ergosterol series in Fig. 1 disagrees with the top of the range in the Results. The H dry-mass and organic-matter concentrations have different denominators.
- All seasonal contrasts are observations. The enzyme measurement is an extract activity, ergosterol is a biomass marker and community diversity and similarity summarize the observed assemblage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T053837Z-xaverovsky-haj-temperate-humus-and-fungal-community
kind: record
repository: CultureBotAI/HabitatMech
title: Review fungal community structure and enzyme activity in temperate forest humus
started_at: '2026-12-19T05:37:24.384305Z'
finished_at: '2026-12-19T05:38:37.240767Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the licensed original, measured H markers against their
    own axes and compared the reported fungal community statistics with Fig. 2 and
    the Results. An independent reader corroborated the July discrepancy, seasonal
    activity and sample hierarchy.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four field plots supplied H-horizon humus over four seasons. N-acetylglucosaminidase
  activity peaked in winter, while the study detected no seasonal difference in H-horizon
  ergosterol or fungal diversity. The humus fungal assemblage shared more members
  with the underlying Ah than with the surface litter.
source:
  git_revision: c76b6adadef98c0143e12f50145fd7214c76925c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/humus.yaml
    sha256: ded5308df854b9834ca445c0ca59334bf87727649bf25c09ce24de686096ce46
    role: target
  - path: reviews/structured/20261218T213630Z-fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus/review.yaml
    sha256: 3121e445592b739bc164e13791a47edbaffa70cf3bad92607f34ab99e2b6c620
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Four field plots supplied H-horizon humus over four seasons. N-acetylglucosaminidase
    activity peaked in winter, while the study detected no seasonal difference in
    H-horizon ergosterol or fungal diversity. The humus fungal assemblage shared more
    members with the underlying Ah than with the surface litter.
  selection: GOLD places this humus under temperate forest soil. The oak-forest investigators
    separated the humified H material from fresh litter and the upper mineral soil
    on each field visit. GOLD 6007 is a classification entry and does not identify
    an individual Czech sample.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.415be372cd
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.415be372cd
  locator: GOLD ecosystem:6007, Temperate forest > Humus.
  summary: GOLD places this humus under temperate forest soil. The oak-forest investigators
    separated the humified H material from fresh litter and the upper mineral soil
    on each field visit. GOLD 6007 is a classification entry and does not identify
    an individual Czech sample.
  snapshot_sha256: ded5308df854b9834ca445c0ca59334bf87727649bf25c09ce24de686096ce46
  accessed_at: '2026-12-19T05:38:37.240767Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/nph.12481
  locator: Published pp. 269–274. Materials and Methods, Figs. 1–2 and Results.
  summary: Voříšková et al., Materials and Methods, pp. 269–270. In the Xaverovský
    Háj Natural Reserve near Prague, the investigators sampled the humic H horizon
    (described as approximately 1–3 cm) separately from surface litter (L) and upper
    mineral soil (Ah). Four 10 m² plots about 100 m apart were visited in May, July,
    October and February. Six cores from each plot and visit furnished one composite
    per horizon. Each horizon therefore supplied 16 plot-by-visit observations from
    four plots in one sessile oak forest. Voříšková et al., Figs. 1–2 and Results,
    pp. 271–273. Mean ergosterol in L, H and Ah was 188.1 ± 18.4, 31.9 ± 2.9 and 8.1
    ± 1.1 µg per gram dry material, respectively (SE, 16 plot-by-visit composites
    per horizon, three distinct significance letters). For H the authors also give
    76 µg per gram of organic matter. The four seasonal H means read approximately
    32, 42, 26 and 30 µg/g dry material in Fig. 1, with no seasonal separation reported.
    The Results give a range of 26–36 µg/g, which omits the plotted July value. Ergosterol
    serves as a fungal biomass marker.
  snapshot_sha256: fa198e8fe4dc9fcc1c728ef6d2d2a93fe75205fd81eef87f81702069dad94dbb
  accessed_at: '2026-12-19T05:38:37.240767Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/nph.12481
  locator: Seasonal humus markers digitized in Fig. 1, p. 271. Horizon comparisons
    tabulated in Fig. 2, p. 273, and in Results on p. 274.
  summary: Voříšková et al., Fig. 1, p. 271. H-horizon extracts showed mean N-acetylglucosaminidase
    activities of approximately 6, 11, 14 and 33 U/g in May, July, October and February,
    respectively. The figure gives SE across the four plots. The first three means
    share the letter b and February carries a. This assay measures potential extracellular
    enzyme activity in the collected humus. The seasonal observations do not isolate
    a temperature or litter-input effect. Voříšková et al., Results, p. 274. At 1,800
    fungal sequence reads per sample, the reported fungal Shannon–Wiener estimates
    were 4.51 ± 0.49 in L, 4.05 ± 0.36 in H and 3.43 ± 0.40 in Ah. The L–H comparison
    gave P = 0.003 and H–Ah gave P < 0.0001. The study detected no seasonal difference
    in H diversity. The figures for adjacent horizons are paired environmental comparisons
    in the same sampled forest. Voříšková et al., Results, p. 274. In samples matched
    by plot and season, H and Ah had a mean Jaccard similarity of 0.513 for fungal
    community membership, compared with 0.451 for L and H (P = 0.013). Within H alone
    the mean similarity between plots in a given season was 0.402, and between seasons
    within a given plot it was 0.422. The P value concerns the two neighboring-horizon
    comparisons. Each index describes overlap in observed community membership.
  snapshot_sha256: 819f910cea6b9369d894cd8c2172a8ad50df08690656aa74fd1fcdb84614dd57
  accessed_at: '2026-12-19T05:38:37.240767Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/xaverovsky-haj-temperate-humus-and-fungal-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/xaverovsky-haj-temperate-humus-and-fungal-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/xaverovsky-haj-temperate-humus-and-fungal-community/projected.tsv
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
  topic: Replicated seasonal fungal community measurements on a separately sampled
    forest H horizon
  outcome: supported
  summary: Voříšková et al., Figs. 1–2 and Results, pp. 271–273. Mean ergosterol in
    L, H and Ah was 188.1 ± 18.4, 31.9 ± 2.9 and 8.1 ± 1.1 µg per gram dry material,
    respectively (SE, 16 plot-by-visit composites per horizon, three distinct significance
    letters). For H the authors also give 76 µg per gram of organic matter. The four
    seasonal H means read approximately 32, 42, 26 and 30 µg/g dry material in Fig.
    1, with no seasonal separation reported. The Results give a range of 26–36 µg/g,
    which omits the plotted July value. Ergosterol serves as a fungal biomass marker.
    Voříšková et al., Fig. 1, p. 271. H-horizon extracts showed mean N-acetylglucosaminidase
    activities of approximately 6, 11, 14 and 33 U/g in May, July, October and February,
    respectively. The figure gives SE across the four plots. The first three means
    share the letter b and February carries a. This assay measures potential extracellular
    enzyme activity in the collected humus. The seasonal observations do not isolate
    a temperature or litter-input effect.
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: xaverovsky-haj-temperate-humus-and-fungal-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Seasonal measurements of humified H-horizon fungal communities and enzyme
    activity are missing
  description: The earlier humus graphs address porewater chemistry, one field subplot
    per lime dose, and soluble phosphorus. Replicated H-horizon plot composites support
    a separate set of fungal community and extracellular-enzyme observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add replicated H-horizon measurements with separate mass bases, observed
    seasonal contrasts and matched neighboring horizons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the four field plots, one forest and independently separated humified H
    horizon.
  - Check the point estimates against the original H curves, their different significance
    letters and the prose discrepancy.
  - Verify the separate dry-mass and organic-matter denominators and the scope of
    the fungal diversity and Jaccard tests.
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
limitations:
- One forest supplied four spatial plots revisited over four seasons. Plot-by-visit
  composites from the three horizons were matched in space and time.
- The H-horizon seasonal ergosterol series in Fig. 1 disagrees with the top of the
  range in the Results. The H dry-mass and organic-matter concentrations have different
  denominators.
- All seasonal contrasts are observations. The enzyme measurement is an extract activity,
  ergosterol is a biomass marker and community diversity and similarity summarize
  the observed assemblage.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T213630Z-fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus
  relationship: The earlier spruce-humus study measured extractable phosphorus. The
    independent oak-forest study measured community markers, diversity and extracellular
    activity on four repeatedly sampled field plots.
```
