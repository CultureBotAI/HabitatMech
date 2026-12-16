# Warming, water content and surface CO₂ efflux in plant-free garden soil at York

- Review: 20261216T133051Z-hartley-bare-bulk-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:28:54.310061Z
- Finished UTC: 2026-12-16T13:30:51.906538Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Warming plant-free soil in the York experimental garden increased chamber-measured CO₂ efflux. Warmed soil also had lower measured water content on two growing-season dates. After warming ended, a bare-soil efflux difference persisted at the final March observation.

## Scope And Provenance

Only the plant-free sandy loam plots in the University of York field warming experiment, July 2004 to March 2005.

Selection: The source maintained bare soil without growing plants. ENVO:00005802 independently denotes bulk soil and retains its original GOLD and PREGO attestations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005802 | The native validation passed. |
| overlay | passed | True | ENVO:00005802 | The native validation passed. |
| strict | passed | True | ENVO:00005802 | The native validation passed. |

## Scientific And Domain Assessments

### In-place thermal response and soil water in bare bulk soil

evidence: supported. Targets: ENVO:00005802.

At the University of York experimental garden, sandy loam plots were left unplanted, shaded and weeded twice weekly. Each bare main plot contained a warmed and an ambient subplot. Warming began on 14 July 2004 with a target difference of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually wet near an outdoor tap and was excluded, leaving three pairs. Soil chambers measured surface CO₂ efflux. In the bare plots, the mean growing-season temperature response was Q₁₀ = 2.28. On each sampling date the authors adjusted the warmed-to-ambient efflux ratio for the pretreatment ratio on 13 July and scaled that response to a 10 °C difference using the measured subplot temperatures. Flux was initially lower in the subplots designated for warming. At 8 cm depth on 28 July, warmed and ambient bare soil had volumetric water contents of 0.12 ± 0.009 and 0.15 ± 0.006 mm³/mm³, respectively. The corresponding 22 August means were 0.20 ± 0.003 and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1 SE, three plot pairs). Both dates fell during active warming. Heating ended on 8 March 2005. On 25 March, at a common soil temperature, chamber-measured CO₂ efflux remained higher in the previously warmed bare subplots than in their ambient partners (paired comparison, P = 0.028). Figure 5b reports a ratio and Figure 6c plots the bare-soil fluxes. The paper does not quantify which carbon source produced this difference.

## Findings

### F1: The bare York plots supply a field warming comparison independent of the existing mesh-access experiment

minor / open / confirmed; issue key: hartley-bare-bulk-soil-warming.

At the University of York experimental garden, sandy loam plots were left unplanted, shaded and weeded twice weekly. Each bare main plot contained a warmed and an ambient subplot. Warming began on 14 July 2004 with a target difference of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually wet near an outdoor tap and was excluded, leaving three pairs. Soil chambers measured surface CO₂ efflux. In the bare plots, the mean growing-season temperature response was Q₁₀ = 2.28. On each sampling date the authors adjusted the warmed-to-ambient efflux ratio for the pretreatment ratio on 13 July and scaled that response to a 10 °C difference using the measured subplot temperatures. Flux was initially lower in the subplots designated for warming. At 8 cm depth on 28 July, warmed and ambient bare soil had volumetric water contents of 0.12 ± 0.009 and 0.15 ± 0.006 mm³/mm³, respectively. The corresponding 22 August means were 0.20 ± 0.003 and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1 SE, three plot pairs). Both dates fell during active warming. Heating ended on 8 March 2005. On 25 March, at a common soil temperature, chamber-measured CO₂ efflux remained higher in the previously warmed bare subplots than in their ambient partners (paired comparison, P = 0.028). Figure 5b reports a ratio and Figure 6c plots the bare-soil fluxes. The paper does not quantify which carbon source produced this difference.

## Recommended Actions And Acceptance Checks

### ACT1

Append the York bare-soil warming comparison with its measured water contents, normalized growing-season efflux response and common-temperature follow-up.

- Verify the number of paired main plots, weeded soil, timing, temperature observation depth and pretreatment normalization.
- Check the exact selected Table 1 values, their standard errors and the day-specific March 25 paired contrast; exclude pooled winter effects.
- Preserve prior soil graph, ontology and source attestations, prior records and findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil.yaml; Native identity and source attestation | supports | The source maintained bare soil without growing plants. ENVO:00005802 independently denotes bulk soil and retains its original GOLD and PREGO attestations. |
| E2 | https://doi.org/10.1111/j.1365-2486.2007.01454.x; Hartley et al. (2007), published Methods pp. 2655–2657; experimental design and exclusion of one bare main plot. | supports | At the University of York experimental garden, sandy loam plots were left unplanted, shaded and weeded twice weekly. Each bare main plot contained a warmed and an ambient subplot. Warming began on 14 July 2004 with a target difference of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually wet near an outdoor tap and was excluded, leaving three pairs. |
| E3 | https://doi.org/10.1111/j.1365-2486.2007.01454.x; Methods Eqs. 1–2; Results/Figures 2c–3c, pp. 2658–2659, average Q₁₀ in bare plots. | supports | Soil chambers measured surface CO₂ efflux. In the bare plots, the mean growing-season temperature response was Q₁₀ = 2.28. On each sampling date the authors adjusted the warmed-to-ambient efflux ratio for the pretreatment ratio on 13 July and scaled that response to a 10 °C difference using the measured subplot temperatures. Flux was initially lower in the subplots designated for warming. |
| E4 | https://doi.org/10.1111/j.1365-2486.2007.01454.x; Table 1, p. 2662, 28 July and 22 August, right-hand bare soil column. Probe location on p. 2656. | supports | At 8 cm depth on 28 July, warmed and ambient bare soil had volumetric water contents of 0.12 ± 0.009 and 0.15 ± 0.006 mm³/mm³, respectively. The corresponding 22 August means were 0.20 ± 0.003 and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1 SE, three plot pairs). Both dates fell during active warming. |
| E5 | https://doi.org/10.1111/j.1365-2486.2007.01454.x; Figures 5b and 6c with adjacent Results, pp. 2660–2661; March 25 bare-soil-specific comparison. | supports | Heating ended on 8 March 2005. On 25 March, at a common soil temperature, chamber-measured CO₂ efflux remained higher in the previously warmed bare subplots than in their ambient partners (paired comparison, P = 0.028). Figure 5b reports a ratio and Figure 6c plots the bare-soil fluxes. The paper does not quantify which carbon source produced this difference. |

## Limits And Additional Notes

- Two rings within each subplot were sampling locations. The bare-soil results summarize three pairs at one site. The article does not describe randomized subplot assignment. A fourth wet bare plot was discarded following local runoff.
- The authors kept the bare plots free of growing plants by weeding. They report neither a root barrier nor an underground root census for this treatment. The habitat match is to the operationally plant-free bulk-soil comparison.
- The mean Q₁₀ is a calculated response scaled to 10 °C and corrected for differences before treatment. It is not the fold change in raw efflux under 3 °C of warming. Repeated dates do not replicate the field site.
- The selected soil-moisture means apply only to the named dates. No bare-soil paired significance or effect mediated by soil water is asserted.
- The article’s winter 1.8-fold and approximate Q₁₀ of 5.7, and its pooled post-warming 35% difference, are not bare-soil-specific estimates. The March 25 test concerns the bare treatment itself. Field efflux does not identify substrate, respiring organisms or annual carbon balance.
- Both the native boreal mesh-bag nutrient study and the unrelated tree-plantation citation finding are independent of the York experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T133051Z-hartley-bare-bulk-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Warming, water content and surface CO₂ efflux in plant-free garden soil at
  York
started_at: '2026-12-16T13:28:54.310061Z'
finished_at: '2026-12-16T13:30:51.906538Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original full journal-layout article, transcribed bare-soil-specific
    values, checked depth and time against the methods and compared an independent
    reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Warming plant-free soil in the York experimental garden increased chamber-measured
  CO₂ efflux. Warmed soil also had lower measured water content on two growing-season
  dates. After warming ended, a bare-soil efflux difference persisted at the final
  March observation.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: f54cd1f402ffd56889cf06b2c5088ab6942818a39e54d711fa3b5d07090aae62
    role: target
  - path: reviews/structured/20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment/review.yaml
    sha256: ac81cbc8de1b52597a914fd2cdcaf1aa522c0cca591aeabb4ffead62ad008285
    role: context
targets:
- target_id: ENVO:00005802
  label: bulk soil
  path: data/habitats/terrestrial/bulk_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
scope:
  description: Only the plant-free sandy loam plots in the University of York field
    warming experiment, July 2004 to March 2005.
  selection: The source maintained bare soil without growing plants. ENVO:00005802
    independently denotes bulk soil and retains its original GOLD and PREGO attestations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005802
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil.yaml
  locator: Native identity and source attestation
  summary: The source maintained bare soil without growing plants. ENVO:00005802 independently
    denotes bulk soil and retains its original GOLD and PREGO attestations.
  snapshot_sha256: f54cd1f402ffd56889cf06b2c5088ab6942818a39e54d711fa3b5d07090aae62
  accessed_at: '2026-12-16T13:30:51.906538Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01454.x
  locator: Hartley et al. (2007), published Methods pp. 2655–2657; experimental design
    and exclusion of one bare main plot.
  summary: At the University of York experimental garden, sandy loam plots were left
    unplanted, shaded and weeded twice weekly. Each bare main plot contained a warmed
    and an ambient subplot. Warming began on 14 July 2004 with a target difference
    of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually
    wet near an outdoor tap and was excluded, leaving three pairs.
  snapshot_sha256: 6630781940592281401ef32440f08295a6b2609934400cd980f0ae4343883d6f
  accessed_at: '2026-12-16T13:30:51.906538Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01454.x
  locator: Methods Eqs. 1–2; Results/Figures 2c–3c, pp. 2658–2659, average Q₁₀ in
    bare plots.
  summary: Soil chambers measured surface CO₂ efflux. In the bare plots, the mean
    growing-season temperature response was Q₁₀ = 2.28. On each sampling date the
    authors adjusted the warmed-to-ambient efflux ratio for the pretreatment ratio
    on 13 July and scaled that response to a 10 °C difference using the measured subplot
    temperatures. Flux was initially lower in the subplots designated for warming.
  snapshot_sha256: 02cdc1350b5f1280fbb74d97c08c58bebf95594a21e856885d86ce22c1848599
  accessed_at: '2026-12-16T13:30:51.906538Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01454.x
  locator: Table 1, p. 2662, 28 July and 22 August, right-hand bare soil column. Probe
    location on p. 2656.
  summary: At 8 cm depth on 28 July, warmed and ambient bare soil had volumetric water
    contents of 0.12 ± 0.009 and 0.15 ± 0.006 mm³/mm³, respectively. The corresponding
    22 August means were 0.20 ± 0.003 and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1
    SE, three plot pairs). Both dates fell during active warming.
  snapshot_sha256: 6630781940592281401ef32440f08295a6b2609934400cd980f0ae4343883d6f
  accessed_at: '2026-12-16T13:30:51.906538Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01454.x
  locator: Figures 5b and 6c with adjacent Results, pp. 2660–2661; March 25 bare-soil-specific
    comparison.
  summary: Heating ended on 8 March 2005. On 25 March, at a common soil temperature,
    chamber-measured CO₂ efflux remained higher in the previously warmed bare subplots
    than in their ambient partners (paired comparison, P = 0.028). Figure 5b reports
    a ratio and Figure 6c plots the bare-soil fluxes. The paper does not quantify
    which carbon source produced this difference.
  snapshot_sha256: 02cdc1350b5f1280fbb74d97c08c58bebf95594a21e856885d86ce22c1848599
  accessed_at: '2026-12-16T13:30:51.906538Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hartley-bare-bulk-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hartley-bare-bulk-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hartley-bare-bulk-soil-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: In-place thermal response and soil water in bare bulk soil
  outcome: supported
  summary: At the University of York experimental garden, sandy loam plots were left
    unplanted, shaded and weeded twice weekly. Each bare main plot contained a warmed
    and an ambient subplot. Warming began on 14 July 2004 with a target difference
    of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually
    wet near an outdoor tap and was excluded, leaving three pairs. Soil chambers measured
    surface CO₂ efflux. In the bare plots, the mean growing-season temperature response
    was Q₁₀ = 2.28. On each sampling date the authors adjusted the warmed-to-ambient
    efflux ratio for the pretreatment ratio on 13 July and scaled that response to
    a 10 °C difference using the measured subplot temperatures. Flux was initially
    lower in the subplots designated for warming. At 8 cm depth on 28 July, warmed
    and ambient bare soil had volumetric water contents of 0.12 ± 0.009 and 0.15 ±
    0.006 mm³/mm³, respectively. The corresponding 22 August means were 0.20 ± 0.003
    and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1 SE, three plot pairs). Both dates
    fell during active warming. Heating ended on 8 March 2005. On 25 March, at a common
    soil temperature, chamber-measured CO₂ efflux remained higher in the previously
    warmed bare subplots than in their ambient partners (paired comparison, P = 0.028).
    Figure 5b reports a ratio and Figure 6c plots the bare-soil fluxes. The paper
    does not quantify which carbon source produced this difference.
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hartley-bare-bulk-soil-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bare York plots supply a field warming comparison independent of the
    existing mesh-access experiment
  description: At the University of York experimental garden, sandy loam plots were
    left unplanted, shaded and weeded twice weekly. Each bare main plot contained
    a warmed and an ambient subplot. Warming began on 14 July 2004 with a target difference
    of 3 °C at 4 cm depth. Four bare plot pairs were established. One became unusually
    wet near an outdoor tap and was excluded, leaving three pairs. Soil chambers measured
    surface CO₂ efflux. In the bare plots, the mean growing-season temperature response
    was Q₁₀ = 2.28. On each sampling date the authors adjusted the warmed-to-ambient
    efflux ratio for the pretreatment ratio on 13 July and scaled that response to
    a 10 °C difference using the measured subplot temperatures. Flux was initially
    lower in the subplots designated for warming. At 8 cm depth on 28 July, warmed
    and ambient bare soil had volumetric water contents of 0.12 ± 0.009 and 0.15 ±
    0.006 mm³/mm³, respectively. The corresponding 22 August means were 0.20 ± 0.003
    and 0.24 ± 0.017 mm³/mm³ (Table 1, means ± 1 SE, three plot pairs). Both dates
    fell during active warming. Heating ended on 8 March 2005. On 25 March, at a common
    soil temperature, chamber-measured CO₂ efflux remained higher in the previously
    warmed bare subplots than in their ambient partners (paired comparison, P = 0.028).
    Figure 5b reports a ratio and Figure 6c plots the bare-soil fluxes. The paper
    does not quantify which carbon source produced this difference.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the York bare-soil warming comparison with its measured water
    contents, normalized growing-season efflux response and common-temperature follow-up.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the number of paired main plots, weeded soil, timing, temperature observation
    depth and pretreatment normalization.
  - Check the exact selected Table 1 values, their standard errors and the day-specific
    March 25 paired contrast; exclude pooled winter effects.
  - Preserve prior soil graph, ontology and source attestations, prior records and
    findings.
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
limitations:
- Two rings within each subplot were sampling locations. The bare-soil results summarize
  three pairs at one site. The article does not describe randomized subplot assignment.
  A fourth wet bare plot was discarded following local runoff.
- The authors kept the bare plots free of growing plants by weeding. They report neither
  a root barrier nor an underground root census for this treatment. The habitat match
  is to the operationally plant-free bulk-soil comparison.
- The mean Q₁₀ is a calculated response scaled to 10 °C and corrected for differences
  before treatment. It is not the fold change in raw efflux under 3 °C of warming.
  Repeated dates do not replicate the field site.
- The selected soil-moisture means apply only to the named dates. No bare-soil paired
  significance or effect mediated by soil water is asserted.
- The article’s winter 1.8-fold and approximate Q₁₀ of 5.7, and its pooled post-warming
  35% difference, are not bare-soil-specific estimates. The March 25 test concerns
  the bare treatment itself. Field efflux does not identify substrate, respiring organisms
  or annual carbon balance.
- Both the native boreal mesh-bag nutrient study and the unrelated tree-plantation
  citation finding are independent of the York experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment
  relationship: The earlier assessment documents the boreal mesh-access experiment.
    This study adds independent evidence from maintained bare soil.
```
