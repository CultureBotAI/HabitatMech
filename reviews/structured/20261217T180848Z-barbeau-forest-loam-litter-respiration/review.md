# Fresh litter alters surface CO₂ efflux from forest loam at Barbeau

- Review: 20261217T180848Z-barbeau-forest-loam-litter-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:07:43.174612Z
- Finished UTC: 2026-12-17T18:08:48.925737Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fresh-litter exclusion reduced total field CO₂ efflux at Barbeau and a doubled input increased it. Soil water content and the separately assayed root-free topsoil showed no detectable treatment response.

## Scope And Provenance

At Barbeau National Forest in France the authors measured 41.9% sand, 38.8% silt and 19.3% clay in the topsoil of a mature oak stand with hornbeam understory. The topsoil was classified as loam and the bottom of the profile as clay loam.

Selection: Native GOLD 4239 places forest soil in a loam context and counts 19 organisms. The French field plots are an independently documented example. The earlier BIFoR artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal tractor trial measured soil density and penetration resistance.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e1cd33a4a668439eb6b5c6f81ba613bf4f304b35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.355d101579 | data/habitats/terrestrial/forest_soil__401ebd78.yaml | generated | loam forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |

## Scientific And Domain Assessments

### Fresh-litter transfer, field surface efflux and the root-free soil assay

evidence: supported. Targets: habitatmech:GOLD.355d101579.

In four randomized complete blocks, one 1.2 × 1.2 m plot per block received each fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam litter was returned on 24 March 2006. Twelve adjacent plots occupied one stand. Four collars per plot supplied one plot-level flux estimate per monthly visit from May 2006 to March 2007. Excluding fresh litter lowered the field surface CO₂ flux by 25–45% relative to ambient input across sampling dates (paired Wilcoxon P&lt;0.001). Exclusion versus ambient means were 2.2 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.4 versus 0.5 in March 2007. These dates show the measured range; the reported test is for the series. Doubling the fresh-litter input increased field surface CO₂ flux by 60–120% relative to ambient across dates (paired Wilcoxon P&lt;0.004). Doubled versus ambient means were 5.6 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.9 versus 0.5 in March 2007. Figure 2 displays means and standard errors. Repeated measurements of soil water content at 0–10 cm ranged from 7.6 to 26.0% across plots and dates. The authors found no detectable response to litter input. Before litter was returned, the exclusion, ambient and double plots averaged 20.8, 20.4 and 21.9%, respectively (Table 1). In a separate laboratory assay, soil cores from 0–10 cm in each field plot were pooled, sieved and cleared of roots. Area-scaled heterotrophic CO₂ efflux from this soil ranged from about 0.5 to 4 µmol CO₂ m⁻² s⁻¹ in all three groups. The authors reported no significant treatment effect at the 5% threshold (Fig. 4b; 2–4 observations per mean).

## Findings

### F1: The forest-loam record lacks evidence on a manipulated fresh-litter input

minor / open / confirmed; issue key: barbeau-forest-loam-litter-respiration.

Fresh-litter exclusion reduced total field CO₂ efflux at Barbeau and a doubled input increased it. Soil water content and the separately assayed root-free topsoil showed no detectable treatment response.

## Recommended Actions And Acceptance Checks

### ACT1

Append the measured response to litter input, preserving the distinction between whole forest-floor flux, root-free topsoil and modeled partitioning.

- Verify topsoil particle-size fractions, the four random blocks and the three assigned amounts.
- Check both directions of field flux change and date-specific means against Figure 2 and Results.
- Keep the root-free incubation separate and preserve the regional experiment, earlier graphs and historical limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__401ebd78.yaml; Native GOLD 4239 forest soil with a loam parent; two previous studies. | supports | Native GOLD 4239 places forest soil in a loam context and counts 19 organisms. The French field plots are an independently documented example. The earlier BIFoR artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal tractor trial measured soil density and penetration resistance. |
| E2 | DOI:10.1016/j.apsoil.2010.06.004; Chemidlin Prévost-Bouré et al., Methods §§2.1–2.6, Table 1, Results §§3.2–3.6 and Figs. 2–4, pp. 27–31. | supports | Excluding fresh litter lowered the field surface CO₂ flux by 25–45% relative to ambient input across sampling dates (paired Wilcoxon P&lt;0.001). Exclusion versus ambient means were 2.2 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.4 versus 0.5 in March 2007. These dates show the measured range; the reported test is for the series. Doubling the fresh-litter input increased field surface CO₂ flux by 60–120% relative to ambient across dates (paired Wilcoxon P&lt;0.004). Doubled versus ambient means were 5.6 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.9 versus 0.5 in March 2007. Figure 2 displays means and standard errors. Repeated measurements of soil water content at 0–10 cm ranged from 7.6 to 26.0% across plots and dates. The authors found no detectable response to litter input. Before litter was returned, the exclusion, ambient and double plots averaged 20.8, 20.4 and 21.9%, respectively (Table 1). In a separate laboratory assay, soil cores from 0–10 cm in each field plot were pooled, sieved and cleared of roots. Area-scaled heterotrophic CO₂ efflux from this soil ranged from about 0.5 to 4 µmol CO₂ m⁻² s⁻¹ in all three groups. The authors reported no significant treatment effect at the 5% threshold (Fig. 4b; 2–4 observations per mean). |
| E3 | reviews/structured/20261216T130710Z-meerdaal-forest-loam-traffic/review.yaml; Meerdaal field traffic follow-up and earlier BIFoR soil study. | supports | Native GOLD 4239 places forest soil in a loam context and counts 19 organisms. The French field plots are an independently documented example. The earlier BIFoR artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal tractor trial measured soil density and penetration resistance. |
| E4 | DOI:10.1016/j.apsoil.2010.06.004; Barbeau National Forest and the randomized litter-input experiment, §§2.1–2.2. | supports | At Barbeau National Forest in France the authors measured 41.9% sand, 38.8% silt and 19.3% clay in the topsoil of a mature oak stand with hornbeam understory. The topsoil was classified as loam and the bottom of the profile as clay loam. In four randomized complete blocks, one 1.2 × 1.2 m plot per block received each fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam litter was returned on 24 March 2006. Twelve adjacent plots occupied one stand. Four collars per plot supplied one plot-level flux estimate per monthly visit from May 2006 to March 2007. |

## Limits And Additional Notes

- In four randomized complete blocks, one 1.2 × 1.2 m plot per block received each fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam litter was returned on 24 March 2006. Twelve adjacent plots occupied one stand. Four collars per plot supplied one plot-level flux estimate per monthly visit from May 2006 to March 2007.
- Field chamber flux integrates roots, litter and soil. The authors estimated a 32% contribution to the doubled-input flux by comparing measured flux with an expectation based on modeled litter decay. The direct flux measurements do not partition old soil carbon, litter or roots.
- In a separate laboratory assay, soil cores from 0–10 cm in each field plot were pooled, sieved and cleared of roots. Area-scaled heterotrophic CO₂ efflux from this soil ranged from about 0.5 to 4 µmol CO₂ m⁻² s⁻¹ in all three groups. The authors reported no significant treatment effect at the 5% threshold (Fig. 4b; 2–4 observations per mean).
- The pretreatment field means were 0.28, 0.29 and 0.31 µmol CO₂ m⁻² s⁻¹ for exclusion, ambient and doubled-input plots (Table 1). Individual June and March means are illustrative and were not given separate pairwise tests.
- Native GOLD 4239 places forest soil in a loam context and counts 19 organisms. The French field plots are an independently documented example. The earlier BIFoR artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal tractor trial measured soil density and penetration resistance.
- The local journal-layout reading and metadata are retained in the case. Elsevier API XML supplied bibliographic metadata only. Distribution rights for the journal article remain unverified. A separate curator-written factual extract was prepared for catalog registration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180848Z-barbeau-forest-loam-litter-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Fresh litter alters surface CO₂ efflux from forest loam at Barbeau
started_at: '2026-12-17T18:07:43.174612Z'
finished_at: '2026-12-17T18:08:48.925737Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original §2 sampling and allocation,
    Table 1, Results §§3.2–3.6 and Figures 2–4 and distinguished measured field efflux
    from the model-dependent attribution.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fresh-litter exclusion reduced total field CO₂ efflux at Barbeau and a doubled
  input increased it. Soil water content and the separately assayed root-free topsoil
  showed no detectable treatment response.
source:
  git_revision: e1cd33a4a668439eb6b5c6f81ba613bf4f304b35
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
    sha256: 16eb723796d0a4b29a64addd71e0015be2fb6fb50d1d3ce89d65dda8ab521e8c
    role: target
  - path: reviews/structured/20261210T160128Z-forest-texture-causal-enrichment-assessment/review.yaml
    sha256: c568295aff0746aebc5d9325a206a79bc49ce8baaed760fa76814c32768d6c3e
    role: context
  - path: reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml
    sha256: 0c59ee95ada3ddeffa6baaf32677dde0bf8c5b131d998c9a229469f1d5e976dd
    role: context
  - path: reviews/structured/20261216T130710Z-meerdaal-forest-loam-traffic/review.yaml
    sha256: 72628ecf550a66cb30d46d0b8543c8e304677701dcf346d82a55ac08675b76e3
    role: context
targets:
- target_id: habitatmech:GOLD.355d101579
  label: loam forest soil
  path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
scope:
  description: At Barbeau National Forest in France the authors measured 41.9% sand,
    38.8% silt and 19.3% clay in the topsoil of a mature oak stand with hornbeam understory.
    The topsoil was classified as loam and the bottom of the profile as clay loam.
  selection: Native GOLD 4239 places forest soil in a loam context and counts 19 organisms.
    The French field plots are an independently documented example. The earlier BIFoR
    artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal
    tractor trial measured soil density and penetration resistance.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.355d101579
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__401ebd78.yaml
  locator: Native GOLD 4239 forest soil with a loam parent; two previous studies.
  summary: Native GOLD 4239 places forest soil in a loam context and counts 19 organisms.
    The French field plots are an independently documented example. The earlier BIFoR
    artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal
    tractor trial measured soil density and penetration resistance.
  snapshot_sha256: 16eb723796d0a4b29a64addd71e0015be2fb6fb50d1d3ce89d65dda8ab521e8c
  accessed_at: '2026-12-17T18:08:48.925737Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.apsoil.2010.06.004
  locator: Chemidlin Prévost-Bouré et al., Methods §§2.1–2.6, Table 1, Results §§3.2–3.6
    and Figs. 2–4, pp. 27–31.
  summary: Excluding fresh litter lowered the field surface CO₂ flux by 25–45% relative
    to ambient input across sampling dates (paired Wilcoxon P<0.001). Exclusion versus
    ambient means were 2.2 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.4 versus
    0.5 in March 2007. These dates show the measured range; the reported test is for
    the series. Doubling the fresh-litter input increased field surface CO₂ flux by
    60–120% relative to ambient across dates (paired Wilcoxon P<0.004). Doubled versus
    ambient means were 5.6 versus 3.0 µmol CO₂ m⁻² s⁻¹ in June 2006 and 0.9 versus
    0.5 in March 2007. Figure 2 displays means and standard errors. Repeated measurements
    of soil water content at 0–10 cm ranged from 7.6 to 26.0% across plots and dates.
    The authors found no detectable response to litter input. Before litter was returned,
    the exclusion, ambient and double plots averaged 20.8, 20.4 and 21.9%, respectively
    (Table 1). In a separate laboratory assay, soil cores from 0–10 cm in each field
    plot were pooled, sieved and cleared of roots. Area-scaled heterotrophic CO₂ efflux
    from this soil ranged from about 0.5 to 4 µmol CO₂ m⁻² s⁻¹ in all three groups.
    The authors reported no significant treatment effect at the 5% threshold (Fig.
    4b; 2–4 observations per mean).
  snapshot_sha256: 86d822ff9c0ccdf2ad79b527974b0c61bb4989f9faaa9eddccb33e15c54385a3
  accessed_at: '2026-12-17T18:08:48.925737Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261216T130710Z-meerdaal-forest-loam-traffic/review.yaml
  locator: Meerdaal field traffic follow-up and earlier BIFoR soil study.
  summary: Native GOLD 4239 places forest soil in a loam context and counts 19 organisms.
    The French field plots are an independently documented example. The earlier BIFoR
    artificial-exudate trial measured nitrogen pools and mineralization; the Meerdaal
    tractor trial measured soil density and penetration resistance.
  snapshot_sha256: 72628ecf550a66cb30d46d0b8543c8e304677701dcf346d82a55ac08675b76e3
  accessed_at: '2026-12-17T18:08:48.925737Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.apsoil.2010.06.004
  locator: Barbeau National Forest and the randomized litter-input experiment, §§2.1–2.2.
  summary: 'At Barbeau National Forest in France the authors measured 41.9% sand,
    38.8% silt and 19.3% clay in the topsoil of a mature oak stand with hornbeam understory.
    The topsoil was classified as loam and the bottom of the profile as clay loam.
    In four randomized complete blocks, one 1.2 × 1.2 m plot per block received each
    fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam litter
    was returned on 24 March 2006. Twelve adjacent plots occupied one stand. Four
    collars per plot supplied one plot-level flux estimate per monthly visit from
    May 2006 to March 2007.'
  snapshot_sha256: a413085de2a004de437581db48e2583256ccc38a57fddc0f053397bac25bf8fe
  accessed_at: '2026-12-17T18:08:48.925737Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__401ebd78.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/barbeau-forest-loam-litter-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/barbeau-forest-loam-litter-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/barbeau-forest-loam-litter-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fresh-litter transfer, field surface efflux and the root-free soil assay
  outcome: supported
  summary: 'In four randomized complete blocks, one 1.2 × 1.2 m plot per block received
    each fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam
    litter was returned on 24 March 2006. Twelve adjacent plots occupied one stand.
    Four collars per plot supplied one plot-level flux estimate per monthly visit
    from May 2006 to March 2007. Excluding fresh litter lowered the field surface
    CO₂ flux by 25–45% relative to ambient input across sampling dates (paired Wilcoxon
    P<0.001). Exclusion versus ambient means were 2.2 versus 3.0 µmol CO₂ m⁻² s⁻¹
    in June 2006 and 0.4 versus 0.5 in March 2007. These dates show the measured range;
    the reported test is for the series. Doubling the fresh-litter input increased
    field surface CO₂ flux by 60–120% relative to ambient across dates (paired Wilcoxon
    P<0.004). Doubled versus ambient means were 5.6 versus 3.0 µmol CO₂ m⁻² s⁻¹ in
    June 2006 and 0.9 versus 0.5 in March 2007. Figure 2 displays means and standard
    errors. Repeated measurements of soil water content at 0–10 cm ranged from 7.6
    to 26.0% across plots and dates. The authors found no detectable response to litter
    input. Before litter was returned, the exclusion, ambient and double plots averaged
    20.8, 20.4 and 21.9%, respectively (Table 1). In a separate laboratory assay,
    soil cores from 0–10 cm in each field plot were pooled, sieved and cleared of
    roots. Area-scaled heterotrophic CO₂ efflux from this soil ranged from about 0.5
    to 4 µmol CO₂ m⁻² s⁻¹ in all three groups. The authors reported no significant
    treatment effect at the 5% threshold (Fig. 4b; 2–4 observations per mean).'
  target_ids:
  - habitatmech:GOLD.355d101579
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: barbeau-forest-loam-litter-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest-loam record lacks evidence on a manipulated fresh-litter input
  description: Fresh-litter exclusion reduced total field CO₂ efflux at Barbeau and
    a doubled input increased it. Soil water content and the separately assayed root-free
    topsoil showed no detectable treatment response.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the measured response to litter input, preserving the distinction
    between whole forest-floor flux, root-free topsoil and modeled partitioning.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify topsoil particle-size fractions, the four random blocks and the three assigned
    amounts.
  - Check both directions of field flux change and date-specific means against Figure
    2 and Results.
  - Keep the root-free incubation separate and preserve the regional experiment, earlier
    graphs and historical limits.
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
limitations:
- 'In four randomized complete blocks, one 1.2 × 1.2 m plot per block received each
  fresh-litter input: exclusion, 486 or 972 g dry litter/m². The oak–hornbeam litter
  was returned on 24 March 2006. Twelve adjacent plots occupied one stand. Four collars
  per plot supplied one plot-level flux estimate per monthly visit from May 2006 to
  March 2007.'
- Field chamber flux integrates roots, litter and soil. The authors estimated a 32%
  contribution to the doubled-input flux by comparing measured flux with an expectation
  based on modeled litter decay. The direct flux measurements do not partition old
  soil carbon, litter or roots.
- In a separate laboratory assay, soil cores from 0–10 cm in each field plot were
  pooled, sieved and cleared of roots. Area-scaled heterotrophic CO₂ efflux from this
  soil ranged from about 0.5 to 4 µmol CO₂ m⁻² s⁻¹ in all three groups. The authors
  reported no significant treatment effect at the 5% threshold (Fig. 4b; 2–4 observations
  per mean).
- The pretreatment field means were 0.28, 0.29 and 0.31 µmol CO₂ m⁻² s⁻¹ for exclusion,
  ambient and doubled-input plots (Table 1). Individual June and March means are illustrative
  and were not given separate pairwise tests.
- Native GOLD 4239 places forest soil in a loam context and counts 19 organisms. The
  French field plots are an independently documented example. The earlier BIFoR artificial-exudate
  trial measured nitrogen pools and mineralization; the Meerdaal tractor trial measured
  soil density and penetration resistance.
- The local journal-layout reading and metadata are retained in the case. Elsevier
  API XML supplied bibliographic metadata only. Distribution rights for the journal
  article remain unverified. A separate curator-written factual extract was prepared
  for catalog registration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T130710Z-meerdaal-forest-loam-traffic
  relationship: Preserves the independently documented Meerdaal machinery trial, BIFoR
    exudate trial and earlier source-scope findings.
```
