# Long-term litter addition changed organic carbon concentration and subsequent respiration in shallow tropical mineral soil

- Review: 20261216T093852Z-gigante-tropical-mineral-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:36:15.662119Z
- Finished UTC: 2026-12-16T09:38:52.017787Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 15 years of augmented litter inputs, organic carbon concentration was higher in the top 10 cm of the soil, with no significant gain in density-adjusted carbon content. Mineral soil collected after 13 years respired faster early in a laboratory incubation and more slowly than controls after the first two weeks.

## Scope And Provenance

In mature lowland tropical forest on the Gigante Peninsula, Panama, Sayer and colleagues transferred fallen litter monthly from removal plots to addition plots beginning in 2003. The baseline design included five plots per treatment, each 45 m square. Figures 1 and 2 report four addition and four control plots for the selected comparisons. The soil is a kaolinite-dominated Oxisol.

Selection: The native record denotes tropical forest mineral soil. The authors explicitly identify the mineral soil in the incubation and describe their field cores and sites in the same Oxisol.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6b897bb191 | data/habitats/terrestrial/mineral_soil.yaml | generated | tropical forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |

## Scientific And Domain Assessments

### Long-term surface litter addition, mineral-soil carbon concentration and subsequent respiration at Gigante

evidence: supported. Targets: habitatmech:GOLD.6b897bb191.

In mature lowland tropical forest on the Gigante Peninsula, Panama, Sayer and colleagues transferred fallen litter monthly from removal plots to addition plots beginning in 2003. The baseline design included five plots per treatment, each 45 m square. Figures 1 and 2 report four addition and four control plots for the selected comparisons. The soil is a kaolinite-dominated Oxisol. Figure 1 and the first results paragraph. After 15 years the addition plots contained about 17% more organic carbon per unit soil mass at 0–10 cm than controls. The 10–20 and 20–30 cm intervals showed no concentration difference. After correcting for bulk density, the authors detected no significant increase in organic carbon content at any of the three depth intervals. Figure 2a. A separate September 2016 collection after 13 years provided upper mineral soil from 0–10 cm. Six cores were pooled per plot. During the first 10 days of a 360-day incubation without further carbon inputs, carbon dioxide efflux from addition-plot soil averaged about 13% above control-plot soil. Figure 2b. After the first two weeks of incubation, carbon dioxide efflux from the addition-plot soil fell below the control-plot soil over the remainder of the experiment (χ² = 24.0, P &lt; 0.001). This is respiration by the collected soil under common incubation conditions. Initial concentration, density-adjusted soil carbon content and laboratory efflux are separate outcomes. The 2016 and 2018 collections are different, and repeated assay measurements are not field replication. Exchange of particular compounds on mineral surfaces was proposed rather than directly tracked.

## Findings

### F1: The Gigante forest study separates a change in mineral-soil carbon concentration from carbon storage and laboratory respiration

minor / open / confirmed; issue key: gigante-tropical-mineral-soil.

In mature lowland tropical forest on the Gigante Peninsula, Panama, Sayer and colleagues transferred fallen litter monthly from removal plots to addition plots beginning in 2003. The baseline design included five plots per treatment, each 45 m square. Figures 1 and 2 report four addition and four control plots for the selected comparisons. The soil is a kaolinite-dominated Oxisol. Figure 1 and the first results paragraph. After 15 years the addition plots contained about 17% more organic carbon per unit soil mass at 0–10 cm than controls. The 10–20 and 20–30 cm intervals showed no concentration difference. After correcting for bulk density, the authors detected no significant increase in organic carbon content at any of the three depth intervals. Figure 2a. A separate September 2016 collection after 13 years provided upper mineral soil from 0–10 cm. Six cores were pooled per plot. During the first 10 days of a 360-day incubation without further carbon inputs, carbon dioxide efflux from addition-plot soil averaged about 13% above control-plot soil. Figure 2b. After the first two weeks of incubation, carbon dioxide efflux from the addition-plot soil fell below the control-plot soil over the remainder of the experiment (χ² = 24.0, P &lt; 0.001). This is respiration by the collected soil under common incubation conditions. Initial concentration, density-adjusted soil carbon content and laboratory efflux are separate outcomes. The 2016 and 2018 collections are different, and repeated assay measurements are not field replication. Exchange of particular compounds on mineral surfaces was proposed rather than directly tracked.

## Recommended Actions And Acceptance Checks

### ACT1

Add mineral-soil carbon concentration and the two time-dependent respiration contrasts after long-term litter transfer in Panama.

- Verify four plots per treatment, both sampling years, the depth-dependent field result and density adjustment in Figure 1.
- Read the short and long incubation responses in Figure 2 and preserve the existing Paracou experimental graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil.yaml; Native identity and source attestation | supports | The native record denotes tropical forest mineral soil. The authors explicitly identify the mineral soil in the incubation and describe their field cores and sites in the same Oxisol. |
| E2 | https://doi.org/10.1038/s41598-019-54487-2; Methods on the litter manipulation, sampling, incubation and bulk density. Results accompanying Figures 1 and 2. | supports | The primary study gives separate collection years, depth intervals, means for addition and control, replication, density-adjusted content and early and late incubation responses. |

## Limits And Additional Notes

- Initial concentration, density-adjusted soil carbon content and laboratory efflux are separate outcomes. The 2016 and 2018 collections are different, and repeated assay measurements are not field replication. Exchange of particular compounds on mineral surfaces was proposed rather than directly tracked.
- The earlier Gigante record for the broader tropical forest soil covers field chamber respiration during the first treatment years. This graph covers mineral-core carbon and laboratory measurements collected more than a decade later.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T093852Z-gigante-tropical-mineral-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Long-term litter addition changed organic carbon concentration and subsequent
  respiration in shallow tropical mineral soil
started_at: '2026-12-16T09:36:15.662119Z'
finished_at: '2026-12-16T09:38:52.017787Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ full article and matched each outcome to its
    sample date, depth and analytical basis. Checked the parent-site study for duplicate
    field outcomes and the prior native record review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 15 years of augmented litter inputs, organic carbon concentration was
  higher in the top 10 cm of the soil, with no significant gain in density-adjusted
  carbon content. Mineral soil collected after 13 years respired faster early in a
  laboratory incubation and more slowly than controls after the first two weeks.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil.yaml
    sha256: e6f240ea40a00edcaccd2288fa38d87fbf2af29758a89ec7ae27d13a03d702d8
    role: target
  - path: reviews/structured/20261212T090301Z-mineral-soil-fanin-applied-assessment/review.yaml
    sha256: bc7f95fb5c7e8b5520c0dd14fdacc3e73a0085a112c2915a2e9761cd04a9b9f6
    role: context
targets:
- target_id: habitatmech:GOLD.6b897bb191
  label: tropical forest mineral soil
  path: data/habitats/terrestrial/mineral_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
scope:
  description: In mature lowland tropical forest on the Gigante Peninsula, Panama,
    Sayer and colleagues transferred fallen litter monthly from removal plots to addition
    plots beginning in 2003. The baseline design included five plots per treatment,
    each 45 m square. Figures 1 and 2 report four addition and four control plots
    for the selected comparisons. The soil is a kaolinite-dominated Oxisol.
  selection: The native record denotes tropical forest mineral soil. The authors explicitly
    identify the mineral soil in the incubation and describe their field cores and
    sites in the same Oxisol.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6b897bb191
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil.yaml
  locator: Native identity and source attestation
  summary: The native record denotes tropical forest mineral soil. The authors explicitly
    identify the mineral soil in the incubation and describe their field cores and
    sites in the same Oxisol.
  snapshot_sha256: e6f240ea40a00edcaccd2288fa38d87fbf2af29758a89ec7ae27d13a03d702d8
  accessed_at: '2026-12-16T09:38:52.017787Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-54487-2
  locator: Methods on the litter manipulation, sampling, incubation and bulk density.
    Results accompanying Figures 1 and 2.
  summary: The primary study gives separate collection years, depth intervals, means
    for addition and control, replication, density-adjusted content and early and
    late incubation responses.
  snapshot_sha256: 41dd62a955f26542a9f25982380edfcd2f0fa1b59e55f9c96c7da5dedeab9658
  accessed_at: '2026-12-16T09:38:52.017787Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-tropical-mineral-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-tropical-mineral-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-tropical-mineral-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Long-term surface litter addition, mineral-soil carbon concentration and
    subsequent respiration at Gigante
  outcome: supported
  summary: In mature lowland tropical forest on the Gigante Peninsula, Panama, Sayer
    and colleagues transferred fallen litter monthly from removal plots to addition
    plots beginning in 2003. The baseline design included five plots per treatment,
    each 45 m square. Figures 1 and 2 report four addition and four control plots
    for the selected comparisons. The soil is a kaolinite-dominated Oxisol. Figure
    1 and the first results paragraph. After 15 years the addition plots contained
    about 17% more organic carbon per unit soil mass at 0–10 cm than controls. The
    10–20 and 20–30 cm intervals showed no concentration difference. After correcting
    for bulk density, the authors detected no significant increase in organic carbon
    content at any of the three depth intervals. Figure 2a. A separate September 2016
    collection after 13 years provided upper mineral soil from 0–10 cm. Six cores
    were pooled per plot. During the first 10 days of a 360-day incubation without
    further carbon inputs, carbon dioxide efflux from addition-plot soil averaged
    about 13% above control-plot soil. Figure 2b. After the first two weeks of incubation,
    carbon dioxide efflux from the addition-plot soil fell below the control-plot
    soil over the remainder of the experiment (χ² = 24.0, P < 0.001). This is respiration
    by the collected soil under common incubation conditions. Initial concentration,
    density-adjusted soil carbon content and laboratory efflux are separate outcomes.
    The 2016 and 2018 collections are different, and repeated assay measurements are
    not field replication. Exchange of particular compounds on mineral surfaces was
    proposed rather than directly tracked.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: gigante-tropical-mineral-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Gigante forest study separates a change in mineral-soil carbon concentration
    from carbon storage and laboratory respiration
  description: In mature lowland tropical forest on the Gigante Peninsula, Panama,
    Sayer and colleagues transferred fallen litter monthly from removal plots to addition
    plots beginning in 2003. The baseline design included five plots per treatment,
    each 45 m square. Figures 1 and 2 report four addition and four control plots
    for the selected comparisons. The soil is a kaolinite-dominated Oxisol. Figure
    1 and the first results paragraph. After 15 years the addition plots contained
    about 17% more organic carbon per unit soil mass at 0–10 cm than controls. The
    10–20 and 20–30 cm intervals showed no concentration difference. After correcting
    for bulk density, the authors detected no significant increase in organic carbon
    content at any of the three depth intervals. Figure 2a. A separate September 2016
    collection after 13 years provided upper mineral soil from 0–10 cm. Six cores
    were pooled per plot. During the first 10 days of a 360-day incubation without
    further carbon inputs, carbon dioxide efflux from addition-plot soil averaged
    about 13% above control-plot soil. Figure 2b. After the first two weeks of incubation,
    carbon dioxide efflux from the addition-plot soil fell below the control-plot
    soil over the remainder of the experiment (χ² = 24.0, P < 0.001). This is respiration
    by the collected soil under common incubation conditions. Initial concentration,
    density-adjusted soil carbon content and laboratory efflux are separate outcomes.
    The 2016 and 2018 collections are different, and repeated assay measurements are
    not field replication. Exchange of particular compounds on mineral surfaces was
    proposed rather than directly tracked.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add mineral-soil carbon concentration and the two time-dependent respiration
    contrasts after long-term litter transfer in Panama.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify four plots per treatment, both sampling years, the depth-dependent field
    result and density adjustment in Figure 1.
  - Read the short and long incubation responses in Figure 2 and preserve the existing
    Paracou experimental graph.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
limitations:
- Initial concentration, density-adjusted soil carbon content and laboratory efflux
  are separate outcomes. The 2016 and 2018 collections are different, and repeated
  assay measurements are not field replication. Exchange of particular compounds on
  mineral surfaces was proposed rather than directly tracked.
- The earlier Gigante record for the broader tropical forest soil covers field chamber
  respiration during the first treatment years. This graph covers mineral-core carbon
  and laboratory measurements collected more than a decade later.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T090301Z-mineral-soil-fanin-applied-assessment
  relationship: The existing mineral-soil graph reports the French Guiana fertilizer
    trial and substrate-induced respiration. These Panama data concern litter transfer,
    mineral-soil carbon and respiration during incubation.
```
