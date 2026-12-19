# Fungal community composition across a reindeer pasture fence in the Ráisduoddar organic horizon

- Review: 20261219T051038Z-raisduoddar-pasture-o-horizon-and-fungal-community-structure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:08:38.850478Z
- Finished UTC: 2026-12-19T05:10:38.589735Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fungal communities sampled from the Ráisduoddar pasture organic horizon differed in composition, dispersion and diversity across the grazing fence. The whole-data treatment analysis and the lightly grazed subset gave different results. A later assay in this pasture found no detectable grazing or chamber effect on the concentration of soil ergosterol.

## Scope And Provenance

The GOLD path names the organic horizon of pasture soil, with no frozen assertion count. The Norwegian study sampled the full organic soil horizon on the two sides of a reindeer pasture fence. The investigators removed litter and mineral horizons before pooling the organic material. The field studies supply independent literature examples for this habitat. The grazing sides were not independently replicated pastures. Community composition and dispersion both differed between sides. Relative fungal markers characterize community structure, and ergosterol is a bulk fungal biomass indicator. The 2014 plots and assays provide separately dated observations from the same pasture system. Neither publication measures soil fungal biomass production or grazing-driven turnover of individual taxa.

Selection: The GOLD path names the organic horizon of pasture soil, with no frozen assertion count. The Norwegian study sampled the full organic soil horizon on the two sides of a reindeer pasture fence. The investigators removed litter and mineral horizons before pooling the organic material. The field studies supply independent literature examples for this habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2845fc63b3957ee83c3e91acbd5994e6f9f184ec.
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

### Fungal community composition across a reindeer pasture fence in the Ráisduoddar organic horizon

evidence: supported. Targets: habitatmech:GOLD.b220a9866e.

Ahonen et al., field methods, pp. 789–790. Eight blocks spanned one reindeer pasture fence. In July 2013 three or four cores per plot supplied one organic-horizon composite, after removal of litter and mineral soil. The mean thickness was 4.5 cm on the lightly grazed side and 4.3 cm on the heavily grazed side. The four treatments on each side gave 64 plots. Whole-community Results and Fig. 2. Fungal marker profiles differed across the heavy and light grazing histories (PERMANOVA F₁,₆₃ = 6.807, P &lt; 0.001 as printed). The endpoint is community composition in the sampled O horizon. Vegetation and soil conditions also differed across this one fence. The dispersion test also detected a difference. Ahonen et al., Results accompanying Fig. 2. Heavy-side communities were more dispersed than light-side communities (F₁,₆₂ = 13.619, P &lt; 0.001). This tests variation among plot-level communities around their respective group centers. It limits attributing the PERMANOVA result solely to a change of group center. Ahonen et al., Results on diversity, citing Figs. 2 and S1–S2. Heavy-side soil had higher Pielou evenness and higher Shannon, Simpson and inverse Simpson indices. The number of OTUs unique to each grazing history was similar. The 5,223 retained OTUs describe all community profiles combined and do not give per-plot richness. Ahonen et al., Results on warming and fertilization and Fig. 4. Across the full data the investigators detected no clear community-wide PERMANOVA effect of warming or fertilization and no effect on diversity indices. Tests performed separately on the two sides detected treatment-related composition differences only under light grazing. Fig. 4 represents eight plots per grazing-history and treatment cell. Its constrained ordination is a separate analysis. Tyvijärvi et al., 2014 organic-horizon samples, Fig. 3c and Table 1. Soil ergosterol in the unchambered plots was approximately 0.054 and 0.049 mg/g dry soil under light and heavy grazing. The chamber means were about 0.050 and 0.032 mg/g, respectively (bars ± SE). The grazing, chamber and interaction F values were 2.72, 2.30 and 0.55, all nonsignificant. The separate significant grazing contrast in root ergosterol (F = 12.97, P &lt; 0.01) applies to the removed roots. This assay sampled the same pasture system in a later year.

## Findings

### F1: Community-level composition and diversity in the pasture organic horizon are absent from its four existing graphs

minor / open / confirmed; issue key: raisduoddar-pasture-o-horizon-and-fungal-community-structure.

Prior graphs cover inorganic nitrogen, carbon fractions, the Dutch organic layer and temperature-dependent whole-soil respiration. The retained respiration assay does not partition the source of headspace carbon dioxide. Add measured whole-soil fungal diversity, composition and dispersion under long-standing grazing and assigned field treatments, and a later soil ergosterol comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured whole-soil fungal diversity, composition and dispersion under long-standing grazing and assigned field treatments, and a later soil ergosterol comparison.

- Preserve the four earlier pasture graphs and the frozen GOLD identity.
- Verify the 64 plots, one fence, soil horizon and the whole-data and within-side tests.
- Retain the dispersion test, pooled diversity distinction and soil ergosterol null.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.b220a9866e; Source attestations and preceding field comparisons. | supports | The GOLD path names the organic horizon of pasture soil, with no frozen assertion count. The Norwegian study sampled the full organic soil horizon on the two sides of a reindeer pasture fence. The investigators removed litter and mineral horizons before pooling the organic material. The field studies supply independent literature examples for this habitat. |
| E2 | DOI:10.1111/nph.17623; Field design, organic horizon, aggregate fungal results and Figs. 2 and 4. | supports | Whole-community Results and Fig. 2. Fungal marker profiles differed across the heavy and light grazing histories (PERMANOVA F₁,₆₃ = 6.807, P &lt; 0.001 as printed). The endpoint is community composition in the sampled O horizon. Vegetation and soil conditions also differed across this one fence. The dispersion test also detected a difference. Ahonen et al., Results on warming and fertilization and Fig. 4. Across the full data the investigators detected no clear community-wide PERMANOVA effect of warming or fertilization and no effect on diversity indices. Tests performed separately on the two sides detected treatment-related composition differences only under light grazing. Fig. 4 represents eight plots per grazing-history and treatment cell. Its constrained ordination is a separate analysis. |
| E3 | DOI:10.1016/j.soilbio.2024.109441; Sections 2.1 and 3.2, Table 1 and Fig. 3c, organic-horizon and root measurements. | supports | Tyvijärvi et al., 2014 organic-horizon samples, Fig. 3c and Table 1. Soil ergosterol in the unchambered plots was approximately 0.054 and 0.049 mg/g dry soil under light and heavy grazing. The chamber means were about 0.050 and 0.032 mg/g, respectively (bars ± SE). The grazing, chamber and interaction F values were 2.72, 2.30 and 0.55, all nonsignificant. The separate significant grazing contrast in root ergosterol (F = 12.97, P &lt; 0.01) applies to the removed roots. This assay sampled the same pasture system in a later year. |
| E4 | reviews/structured/20261219T022445Z-raisduoddar-reindeer-pasture-organic-soil-temperature-and-carbon-release/review.yaml; Previous reviewed field experiment. | supports | Prior graphs cover inorganic nitrogen, carbon fractions, the Dutch organic layer and temperature-dependent whole-soil respiration. The retained respiration assay does not partition the source of headspace carbon dioxide. |

## Limits And Additional Notes

- Eight spatial blocks crossed one pasture rotation fence. Each grazing side contained four field treatment plots per block (control, warming, fertilization, both), giving 64 plots. The July 2013 marker analysis used a composite of three or four cores per plot. Grazing history covaried with vegetation and location. A further publication used organic soil from the same named pasture system in 2014.
- The grazing sides were not independently replicated pastures. Community composition and dispersion both differed between sides. Relative fungal markers characterize community structure, and ergosterol is a bulk fungal biomass indicator. The 2014 plots and assays provide separately dated observations from the same pasture system. Neither publication measures soil fungal biomass production or grazing-driven turnover of individual taxa.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T051038Z-raisduoddar-pasture-o-horizon-and-fungal-community-structure
kind: record
repository: CultureBotAI/HabitatMech
title: Fungal community composition across a reindeer pasture fence in the Ráisduoddar
  organic horizon
started_at: '2026-12-19T05:08:38.850478Z'
finished_at: '2026-12-19T05:10:38.589735Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original whole-community
    analyses, the pastoral field layout, organic-horizon removal boundaries and plot
    replication. The later soil ergosterol means and null effects were read from the
    published figure and table, separately from the root result.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fungal communities sampled from the Ráisduoddar pasture organic horizon differed
  in composition, dispersion and diversity across the grazing fence. The whole-data
  treatment analysis and the lightly grazed subset gave different results. A later
  assay in this pasture found no detectable grazing or chamber effect on the concentration
  of soil ergosterol.
source:
  git_revision: 2845fc63b3957ee83c3e91acbd5994e6f9f184ec
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
    sha256: ff6703f6d2d3a84beebc6a296c7c585ffc1872b60a07966a802fcd6cabb1f3d7
    role: target
  - path: reviews/structured/20261219T022445Z-raisduoddar-reindeer-pasture-organic-soil-temperature-and-carbon-release/review.yaml
    sha256: 401affe2b19b645dceefe9b24583c404a1a403d07d241f6fcc4596d7430598c1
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
  description: The GOLD path names the organic horizon of pasture soil, with no frozen
    assertion count. The Norwegian study sampled the full organic soil horizon on
    the two sides of a reindeer pasture fence. The investigators removed litter and
    mineral horizons before pooling the organic material. The field studies supply
    independent literature examples for this habitat. The grazing sides were not independently
    replicated pastures. Community composition and dispersion both differed between
    sides. Relative fungal markers characterize community structure, and ergosterol
    is a bulk fungal biomass indicator. The 2014 plots and assays provide separately
    dated observations from the same pasture system. Neither publication measures
    soil fungal biomass production or grazing-driven turnover of individual taxa.
  selection: The GOLD path names the organic horizon of pasture soil, with no frozen
    assertion count. The Norwegian study sampled the full organic soil horizon on
    the two sides of a reindeer pasture fence. The investigators removed litter and
    mineral horizons before pooling the organic material. The field studies supply
    independent literature examples for this habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b220a9866e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.b220a9866e
  locator: Source attestations and preceding field comparisons.
  summary: The GOLD path names the organic horizon of pasture soil, with no frozen
    assertion count. The Norwegian study sampled the full organic soil horizon on
    the two sides of a reindeer pasture fence. The investigators removed litter and
    mineral horizons before pooling the organic material. The field studies supply
    independent literature examples for this habitat.
  snapshot_sha256: ff6703f6d2d3a84beebc6a296c7c585ffc1872b60a07966a802fcd6cabb1f3d7
  accessed_at: '2026-12-19T05:10:38.589735Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/nph.17623
  locator: Field design, organic horizon, aggregate fungal results and Figs. 2 and
    4.
  summary: Whole-community Results and Fig. 2. Fungal marker profiles differed across
    the heavy and light grazing histories (PERMANOVA F₁,₆₃ = 6.807, P < 0.001 as printed).
    The endpoint is community composition in the sampled O horizon. Vegetation and
    soil conditions also differed across this one fence. The dispersion test also
    detected a difference. Ahonen et al., Results on warming and fertilization and
    Fig. 4. Across the full data the investigators detected no clear community-wide
    PERMANOVA effect of warming or fertilization and no effect on diversity indices.
    Tests performed separately on the two sides detected treatment-related composition
    differences only under light grazing. Fig. 4 represents eight plots per grazing-history
    and treatment cell. Its constrained ordination is a separate analysis.
  snapshot_sha256: a1060a8a5771d6f4515534ae0000e312af51bf93f7da7eaad87484253f8e938e
  accessed_at: '2026-12-19T05:10:38.589735Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2024.109441
  locator: Sections 2.1 and 3.2, Table 1 and Fig. 3c, organic-horizon and root measurements.
  summary: Tyvijärvi et al., 2014 organic-horizon samples, Fig. 3c and Table 1. Soil
    ergosterol in the unchambered plots was approximately 0.054 and 0.049 mg/g dry
    soil under light and heavy grazing. The chamber means were about 0.050 and 0.032
    mg/g, respectively (bars ± SE). The grazing, chamber and interaction F values
    were 2.72, 2.30 and 0.55, all nonsignificant. The separate significant grazing
    contrast in root ergosterol (F = 12.97, P < 0.01) applies to the removed roots.
    This assay sampled the same pasture system in a later year.
  snapshot_sha256: 1858ecf56fa84fe5d51dac64c57f6e092dc51b34d0bb22581ef2c1039f20cc46
  accessed_at: '2026-12-19T05:10:38.589735Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261219T022445Z-raisduoddar-reindeer-pasture-organic-soil-temperature-and-carbon-release/review.yaml
  locator: Previous reviewed field experiment.
  summary: Prior graphs cover inorganic nitrogen, carbon fractions, the Dutch organic
    layer and temperature-dependent whole-soil respiration. The retained respiration
    assay does not partition the source of headspace carbon dioxide.
  snapshot_sha256: 401affe2b19b645dceefe9b24583c404a1a403d07d241f6fcc4596d7430598c1
  accessed_at: '2026-12-19T05:10:38.589735Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/raisduoddar-pasture-o-horizon-and-fungal-community-structure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/raisduoddar-pasture-o-horizon-and-fungal-community-structure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/raisduoddar-pasture-o-horizon-and-fungal-community-structure/projected.tsv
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
  topic: Fungal community composition across a reindeer pasture fence in the Ráisduoddar
    organic horizon
  outcome: supported
  summary: Ahonen et al., field methods, pp. 789–790. Eight blocks spanned one reindeer
    pasture fence. In July 2013 three or four cores per plot supplied one organic-horizon
    composite, after removal of litter and mineral soil. The mean thickness was 4.5
    cm on the lightly grazed side and 4.3 cm on the heavily grazed side. The four
    treatments on each side gave 64 plots. Whole-community Results and Fig. 2. Fungal
    marker profiles differed across the heavy and light grazing histories (PERMANOVA
    F₁,₆₃ = 6.807, P < 0.001 as printed). The endpoint is community composition in
    the sampled O horizon. Vegetation and soil conditions also differed across this
    one fence. The dispersion test also detected a difference. Ahonen et al., Results
    accompanying Fig. 2. Heavy-side communities were more dispersed than light-side
    communities (F₁,₆₂ = 13.619, P < 0.001). This tests variation among plot-level
    communities around their respective group centers. It limits attributing the PERMANOVA
    result solely to a change of group center. Ahonen et al., Results on diversity,
    citing Figs. 2 and S1–S2. Heavy-side soil had higher Pielou evenness and higher
    Shannon, Simpson and inverse Simpson indices. The number of OTUs unique to each
    grazing history was similar. The 5,223 retained OTUs describe all community profiles
    combined and do not give per-plot richness. Ahonen et al., Results on warming
    and fertilization and Fig. 4. Across the full data the investigators detected
    no clear community-wide PERMANOVA effect of warming or fertilization and no effect
    on diversity indices. Tests performed separately on the two sides detected treatment-related
    composition differences only under light grazing. Fig. 4 represents eight plots
    per grazing-history and treatment cell. Its constrained ordination is a separate
    analysis. Tyvijärvi et al., 2014 organic-horizon samples, Fig. 3c and Table 1.
    Soil ergosterol in the unchambered plots was approximately 0.054 and 0.049 mg/g
    dry soil under light and heavy grazing. The chamber means were about 0.050 and
    0.032 mg/g, respectively (bars ± SE). The grazing, chamber and interaction F values
    were 2.72, 2.30 and 0.55, all nonsignificant. The separate significant grazing
    contrast in root ergosterol (F = 12.97, P < 0.01) applies to the removed roots.
    This assay sampled the same pasture system in a later year.
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: raisduoddar-pasture-o-horizon-and-fungal-community-structure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Community-level composition and diversity in the pasture organic horizon
    are absent from its four existing graphs
  description: Prior graphs cover inorganic nitrogen, carbon fractions, the Dutch
    organic layer and temperature-dependent whole-soil respiration. The retained respiration
    assay does not partition the source of headspace carbon dioxide. Add measured
    whole-soil fungal diversity, composition and dispersion under long-standing grazing
    and assigned field treatments, and a later soil ergosterol comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured whole-soil fungal diversity, composition and dispersion
    under long-standing grazing and assigned field treatments, and a later soil ergosterol
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four earlier pasture graphs and the frozen GOLD identity.
  - Verify the 64 plots, one fence, soil horizon and the whole-data and within-side
    tests.
  - Retain the dispersion test, pooled diversity distinction and soil ergosterol null.
  target_ids:
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Authoritative study graph
limitations:
- Eight spatial blocks crossed one pasture rotation fence. Each grazing side contained
  four field treatment plots per block (control, warming, fertilization, both), giving
  64 plots. The July 2013 marker analysis used a composite of three or four cores
  per plot. Grazing history covaried with vegetation and location. A further publication
  used organic soil from the same named pasture system in 2014.
- The grazing sides were not independently replicated pastures. Community composition
  and dispersion both differed between sides. Relative fungal markers characterize
  community structure, and ergosterol is a bulk fungal biomass indicator. The 2014
  plots and assays provide separately dated observations from the same pasture system.
  Neither publication measures soil fungal biomass production or grazing-driven turnover
  of individual taxa.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T022445Z-raisduoddar-reindeer-pasture-organic-soil-temperature-and-carbon-release
  relationship: Prior graphs cover inorganic nitrogen, carbon fractions, the Dutch
    organic layer and temperature-dependent whole-soil respiration. The retained respiration
    assay does not partition the source of headspace carbon dioxide.
```
