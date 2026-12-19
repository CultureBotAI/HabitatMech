# Soil microbial carbon and bacterial community composition in the Sky Oaks nitrogen and carbon experiment

- Review: 20261219T172345Z-sky-oaks-chaparral-soil-nitrogen-and-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:21:32.195427Z
- Finished UTC: 2026-12-19T17:23:45.703690Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Matched plot composites yielded higher microbial carbon after glucose addition in both seasons. The phylum composition shifted across treatments, while the phylum-level Shannon comparison detected no difference.

## Scope And Provenance

The Sky Oaks chaparral surface-soil experiment. Carbon assays and bacterial community outcomes from the other shrubland site were outside the selected comparison.

Selection: GOLD soil associated with chaparral vegetation. The study collected topsoil from paired Sky Oaks chaparral plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8d445b68f01467fd88128c7fbf0f52b7865ca32b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |

## Scientific And Domain Assessments

### Measured extractable microbial carbon, bacterial community composition and phylum-level alpha diversity

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Pastrana et al. (2025), §§2.1–2.2. At Sky Oaks Field Station, four 10 × 10 m chaparral plots received 50 kg N/ha each autumn starting in 2003. Each had a paired ambient-N plot. The same eight plots were sampled in April and October 2020. Two randomly located 0–10 cm cores formed one plot composite per visit. Pastrana et al. (2025), §2.2. Each plot composite supplied separate portions for glucose, lignin and no added carbon. Each substrate supplied 2 mg C/g dry soil. All portions were brought to the same gravimetric water content. The four plot pairs supplied 24 microcosms per season at Sky Oaks. The lab carbon treatments shared their field plots, and the two sampling dates revisited those plots. Pastrana et al. (2025), Methods and Results §3.3, Fig. 5b. Glucose increased the microbial carbon estimate in both seasons. The glucose–lignin difference was smaller in spring, and the three-factor analysis detected a season-by-carbon interaction. After four days, the authors estimated microbial carbon from the difference in extractable dissolved organic carbon between matched fumigated and unfumigated soil. No extraction-efficiency correction was applied. The plotted values are natural-log means with standard errors across four plots per field N arm. Pastrana et al. (2025), §3.3, Fig. 5b. The Results describe lower extractable microbial carbon in soil from N-treated plots than in paired ambient soil in spring, and higher values under field N in autumn, particularly in the lignin treatment. The Discussion instead interprets autumn lignin addition within N-treated soil as suppressing growth. These statements use different comparisons. Figure 5b measured an endpoint carbon pool. The authors reported no cell division rate or separate pairwise test for every seasonal difference. Pastrana et al. (2025), §§2.5 and 3.2, Fig. 4. Relative abundances of bacterial phyla in the incubated Sky Oaks soil differed across the carbon and nitrogen treatment combinations in each season by PERMANOVA on Euclidean dissimilarities. The spring ordination separated the ambient-N/glucose profiles. In autumn the N-added/lignin and ambient-N/glucose groups stood apart from the other treatments. The test addresses the multivariate treatment groups within season. The plotted separations do not supply individual adjusted pairwise tests. Pastrana et al. (2025), §3.2, Fig. 3, lower panels. Shannon diversity was calculated from relative abundances of bacterial phyla after the soil incubations. In the chaparral soil the analysis detected no significant treatment effects or interactions for this index. Estimates are means with standard errors over four plot-derived observations per treatment combination. This result concerns alpha diversity at phylum resolution. The same soils had detectable differences in community composition in Fig. 4.

## Findings

### F1: The chaparral soil graphs omit the matched field nitrogen and laboratory carbon experiment and community composition comparison

minor / open / confirmed; issue key: sky-oaks-chaparral-soil-nitrogen-and-carbon.

Existing studies describe field tracer, fire, wetting and respiration results. The Sky Oaks experiment measured bacterial phylum composition, alpha diversity and an operational estimate of microbial carbon across the assigned field and lab conditions.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Sky Oaks chaparral soil graph with its matched nitrogen and carbon treatments, microbial carbon estimate, multivariate profile response and phylum-level Shannon null.

- Preserve the five previous graphs and existing source assertions and history.
- Verify the two cores per plot composite, seasonal repeat sampling, four field plot pairs and 24 lab units per season.
- Preserve the different carbon pool and community endpoints and their respective tests and scaling.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1016/j.apsoil.2025.106360; Methods §§2.1–2.2; four paired plots per arm and the lab split | supports | Pastrana et al. (2025), §§2.1–2.2. At Sky Oaks Field Station, four 10 × 10 m chaparral plots received 50 kg N/ha each autumn starting in 2003. Each had a paired ambient-N plot. The same eight plots were sampled in April and October 2020. Two randomly located 0–10 cm cores formed one plot composite per visit. Pastrana et al. (2025), §2.2. Each plot composite supplied separate portions for glucose, lignin and no added carbon. Each substrate supplied 2 mg C/g dry soil. All portions were brought to the same gravimetric water content. The four plot pairs supplied 24 microcosms per season at Sky Oaks. The lab carbon treatments shared their field plots, and the two sampling dates revisited those plots. |
| E2 | https://doi.org/10.1016/j.apsoil.2025.106360; Methods soil biomass assay; §3.3 and Fig. 5b | supports | Pastrana et al. (2025), Methods and Results §3.3, Fig. 5b. Glucose increased the microbial carbon estimate in both seasons. The glucose–lignin difference was smaller in spring, and the three-factor analysis detected a season-by-carbon interaction. After four days, the authors estimated microbial carbon from the difference in extractable dissolved organic carbon between matched fumigated and unfumigated soil. No extraction-efficiency correction was applied. The plotted values are natural-log means with standard errors across four plots per field N arm. Pastrana et al. (2025), §3.3, Fig. 5b. The Results describe lower extractable microbial carbon in soil from N-treated plots than in paired ambient soil in spring, and higher values under field N in autumn, particularly in the lignin treatment. The Discussion instead interprets autumn lignin addition within N-treated soil as suppressing growth. These statements use different comparisons. Figure 5b measured an endpoint carbon pool. The authors reported no cell division rate or separate pairwise test for every seasonal difference. |
| E3 | https://doi.org/10.1016/j.apsoil.2025.106360; §§2.5 and 3.2, Figs. 3–4 and captions | supports | Pastrana et al. (2025), §§2.5 and 3.2, Fig. 4. Relative abundances of bacterial phyla in the incubated Sky Oaks soil differed across the carbon and nitrogen treatment combinations in each season by PERMANOVA on Euclidean dissimilarities. The spring ordination separated the ambient-N/glucose profiles. In autumn the N-added/lignin and ambient-N/glucose groups stood apart from the other treatments. The test addresses the multivariate treatment groups within season. The plotted separations do not supply individual adjusted pairwise tests. Pastrana et al. (2025), §3.2, Fig. 3, lower panels. Shannon diversity was calculated from relative abundances of bacterial phyla after the soil incubations. In the chaparral soil the analysis detected no significant treatment effects or interactions for this index. Estimates are means with standard errors over four plot-derived observations per treatment combination. This result concerns alpha diversity at phylum resolution. The same soils had detectable differences in community composition in Fig. 4. |

## Limits And Additional Notes

- The field experiment was at one chaparral site. Laboratory portions from one composite and two seasons on one plot do not independently replicate field exposure.
- The uncorrected fumigation carbon estimate does not identify absolute biomass or a growth rate. The seasons were sampled on two dates.
- The indexed original provides the results and captions. No unverified ordinate values, original mass units, or individual F or P statistics were recovered from the images.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T172345Z-sky-oaks-chaparral-soil-nitrogen-and-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Soil microbial carbon and bacterial community composition in the Sky Oaks nitrogen
  and carbon experiment
started_at: '2026-12-19T17:21:32.195427Z'
finished_at: '2026-12-19T17:23:45.703690Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher’s study design, carbon assay, seasonal
    field and laboratory contrasts, fixed effects and taxonomic level of both diversity
    outcomes. A second reader checked the seasonal effects and replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Matched plot composites yielded higher microbial carbon after glucose addition
  in both seasons. The phylum composition shifted across treatments, while the phylum-level
  Shannon comparison detected no difference.
source:
  git_revision: 8d445b68f01467fd88128c7fbf0f52b7865ca32b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 8b8db43cdbbc7c6089276fa2a7fec0af09dba5038221f99497491fc8aa24f991
    role: target
  - path: reviews/structured/20261219T021547Z-elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization/review.yaml
    sha256: b1694e9628d957ee27e2900bbe1af7461fdbfe1a131de9ca3fd8c7803cc85217
    role: context
targets:
- target_id: habitatmech:GOLD.0d8c6b3ef1
  label: chaparral soil
  path: data/habitats/terrestrial/chaparral.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
scope:
  description: The Sky Oaks chaparral surface-soil experiment. Carbon assays and bacterial
    community outcomes from the other shrubland site were outside the selected comparison.
  selection: GOLD soil associated with chaparral vegetation. The study collected topsoil
    from paired Sky Oaks chaparral plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2025.106360
  locator: Methods §§2.1–2.2; four paired plots per arm and the lab split
  summary: Pastrana et al. (2025), §§2.1–2.2. At Sky Oaks Field Station, four 10 ×
    10 m chaparral plots received 50 kg N/ha each autumn starting in 2003. Each had
    a paired ambient-N plot. The same eight plots were sampled in April and October
    2020. Two randomly located 0–10 cm cores formed one plot composite per visit.
    Pastrana et al. (2025), §2.2. Each plot composite supplied separate portions for
    glucose, lignin and no added carbon. Each substrate supplied 2 mg C/g dry soil.
    All portions were brought to the same gravimetric water content. The four plot
    pairs supplied 24 microcosms per season at Sky Oaks. The lab carbon treatments
    shared their field plots, and the two sampling dates revisited those plots.
  snapshot_sha256: 7a28d80952afbc43e21a48907adc679777b9a742aa58e7c31f90b679a8d8f98e
  accessed_at: '2026-12-19T17:23:45.703690Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2025.106360
  locator: Methods soil biomass assay; §3.3 and Fig. 5b
  summary: Pastrana et al. (2025), Methods and Results §3.3, Fig. 5b. Glucose increased
    the microbial carbon estimate in both seasons. The glucose–lignin difference was
    smaller in spring, and the three-factor analysis detected a season-by-carbon interaction.
    After four days, the authors estimated microbial carbon from the difference in
    extractable dissolved organic carbon between matched fumigated and unfumigated
    soil. No extraction-efficiency correction was applied. The plotted values are
    natural-log means with standard errors across four plots per field N arm. Pastrana
    et al. (2025), §3.3, Fig. 5b. The Results describe lower extractable microbial
    carbon in soil from N-treated plots than in paired ambient soil in spring, and
    higher values under field N in autumn, particularly in the lignin treatment. The
    Discussion instead interprets autumn lignin addition within N-treated soil as
    suppressing growth. These statements use different comparisons. Figure 5b measured
    an endpoint carbon pool. The authors reported no cell division rate or separate
    pairwise test for every seasonal difference.
  snapshot_sha256: 7a28d80952afbc43e21a48907adc679777b9a742aa58e7c31f90b679a8d8f98e
  accessed_at: '2026-12-19T17:23:45.703690Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2025.106360
  locator: §§2.5 and 3.2, Figs. 3–4 and captions
  summary: Pastrana et al. (2025), §§2.5 and 3.2, Fig. 4. Relative abundances of bacterial
    phyla in the incubated Sky Oaks soil differed across the carbon and nitrogen treatment
    combinations in each season by PERMANOVA on Euclidean dissimilarities. The spring
    ordination separated the ambient-N/glucose profiles. In autumn the N-added/lignin
    and ambient-N/glucose groups stood apart from the other treatments. The test addresses
    the multivariate treatment groups within season. The plotted separations do not
    supply individual adjusted pairwise tests. Pastrana et al. (2025), §3.2, Fig.
    3, lower panels. Shannon diversity was calculated from relative abundances of
    bacterial phyla after the soil incubations. In the chaparral soil the analysis
    detected no significant treatment effects or interactions for this index. Estimates
    are means with standard errors over four plot-derived observations per treatment
    combination. This result concerns alpha diversity at phylum resolution. The same
    soils had detectable differences in community composition in Fig. 4.
  snapshot_sha256: 7a28d80952afbc43e21a48907adc679777b9a742aa58e7c31f90b679a8d8f98e
  accessed_at: '2026-12-19T17:23:45.703690Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/chaparral.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/sky-oaks-chaparral-soil-nitrogen-and-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/sky-oaks-chaparral-soil-nitrogen-and-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/sky-oaks-chaparral-soil-nitrogen-and-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured extractable microbial carbon, bacterial community composition and
    phylum-level alpha diversity
  outcome: supported
  summary: Pastrana et al. (2025), §§2.1–2.2. At Sky Oaks Field Station, four 10 ×
    10 m chaparral plots received 50 kg N/ha each autumn starting in 2003. Each had
    a paired ambient-N plot. The same eight plots were sampled in April and October
    2020. Two randomly located 0–10 cm cores formed one plot composite per visit.
    Pastrana et al. (2025), §2.2. Each plot composite supplied separate portions for
    glucose, lignin and no added carbon. Each substrate supplied 2 mg C/g dry soil.
    All portions were brought to the same gravimetric water content. The four plot
    pairs supplied 24 microcosms per season at Sky Oaks. The lab carbon treatments
    shared their field plots, and the two sampling dates revisited those plots. Pastrana
    et al. (2025), Methods and Results §3.3, Fig. 5b. Glucose increased the microbial
    carbon estimate in both seasons. The glucose–lignin difference was smaller in
    spring, and the three-factor analysis detected a season-by-carbon interaction.
    After four days, the authors estimated microbial carbon from the difference in
    extractable dissolved organic carbon between matched fumigated and unfumigated
    soil. No extraction-efficiency correction was applied. The plotted values are
    natural-log means with standard errors across four plots per field N arm. Pastrana
    et al. (2025), §3.3, Fig. 5b. The Results describe lower extractable microbial
    carbon in soil from N-treated plots than in paired ambient soil in spring, and
    higher values under field N in autumn, particularly in the lignin treatment. The
    Discussion instead interprets autumn lignin addition within N-treated soil as
    suppressing growth. These statements use different comparisons. Figure 5b measured
    an endpoint carbon pool. The authors reported no cell division rate or separate
    pairwise test for every seasonal difference. Pastrana et al. (2025), §§2.5 and
    3.2, Fig. 4. Relative abundances of bacterial phyla in the incubated Sky Oaks
    soil differed across the carbon and nitrogen treatment combinations in each season
    by PERMANOVA on Euclidean dissimilarities. The spring ordination separated the
    ambient-N/glucose profiles. In autumn the N-added/lignin and ambient-N/glucose
    groups stood apart from the other treatments. The test addresses the multivariate
    treatment groups within season. The plotted separations do not supply individual
    adjusted pairwise tests. Pastrana et al. (2025), §3.2, Fig. 3, lower panels. Shannon
    diversity was calculated from relative abundances of bacterial phyla after the
    soil incubations. In the chaparral soil the analysis detected no significant treatment
    effects or interactions for this index. Estimates are means with standard errors
    over four plot-derived observations per treatment combination. This result concerns
    alpha diversity at phylum resolution. The same soils had detectable differences
    in community composition in Fig. 4.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: sky-oaks-chaparral-soil-nitrogen-and-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The chaparral soil graphs omit the matched field nitrogen and laboratory
    carbon experiment and community composition comparison
  description: Existing studies describe field tracer, fire, wetting and respiration
    results. The Sky Oaks experiment measured bacterial phylum composition, alpha
    diversity and an operational estimate of microbial carbon across the assigned
    field and lab conditions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Sky Oaks chaparral soil graph with its matched nitrogen
    and carbon treatments, microbial carbon estimate, multivariate profile response
    and phylum-level Shannon null.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five previous graphs and existing source assertions and history.
  - Verify the two cores per plot composite, seasonal repeat sampling, four field
    plot pairs and 24 lab units per season.
  - Preserve the different carbon pool and community endpoints and their respective
    tests and scaling.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
limitations:
- The field experiment was at one chaparral site. Laboratory portions from one composite
  and two seasons on one plot do not independently replicate field exposure.
- The uncorrected fumigation carbon estimate does not identify absolute biomass or
  a growth rate. The seasons were sampled on two dates.
- The indexed original provides the results and captions. No unverified ordinate values,
  original mass units, or individual F or P statistics were recovered from the images.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T021547Z-elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization
  relationship: follows_up
```
