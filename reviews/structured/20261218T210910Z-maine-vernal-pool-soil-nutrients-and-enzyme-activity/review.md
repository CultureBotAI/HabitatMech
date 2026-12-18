# Nutrient addition and potential enzyme activity in soils from three Maine vernal pools

- Review: 20261218T210910Z-maine-vernal-pool-soil-nutrients-and-enzyme-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:06:26.662757Z
- Finished UTC: 2026-12-18T21:09:10.671952Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Joint carbon and nitrogen addition increased headspace nitrous oxide accumulation in soil from three Maine vernal pools and their adjacent forest. The potential phosphatase activity of intermittently flooded edge soils exceeded both center and adjacent forest soils.

## Scope And Provenance

Joint nutrient addition to soil collected from three forest vernal pools, with potential enzyme activities measured across field positions and dates.

Selection: Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center and edge locations in three vernal pools and adjacent unflooded forest soil (terra firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling while their edges had dried before the June visit. These field positions supplied the soils for the laboratory assays.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 72460bd56fad4e6180cc294fa590c5775a059d46.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.30027d024a | data/habitats/terrestrial/vernal_pools.yaml | generated | vernal pool wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |

## Scientific And Domain Assessments

### Measured headspace N₂O accumulation following joint C and N addition and enzyme activity in field-sampled soil

evidence: supported. Targets: habitatmech:GOLD.30027d024a.

Fig. 7A and Results. For center, edge and adjacent terra firme soils, respectively, plotted mean rates rose from approximately 0.0035, 0.003 and 0.012 under ambient conditions to 0.116, 0.126 and 0.052 with added C and N (overall treatment P &lt; 0.0001, bars ±1 SE). Most ambient measurements were below detection. The figure axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods specify µg N₂O–N on the same basis. These are the plotted numbers. The study did not measure field N₂ flux. Fig. 6A and extracellular enzyme Methods. Soil phosphatase activity averaged approximately 20,000, 38,000 and 18,000 nmol per g per hour for center, edge and adjacent terra firme, respectively. The edge exceeded terra firme (Tukey-adjusted P = 0.01) and center (P = 0.05). Figure axes and Methods specify dry mass (DM), while the caption specifies ash-free dry mass. These are approximate readings of mean activity on the logarithmic axis, with bars showing ±1 SE.

## Findings

### F1: The vernal pool wetland soil record lacks the paired nutrient response measured in Maine soils

minor / open / confirmed; issue key: maine-vernal-pool-soil-nutrients-and-enzyme-activity.

Fig. 7A and Results. For center, edge and adjacent terra firme soils, respectively, plotted mean rates rose from approximately 0.0035, 0.003 and 0.012 under ambient conditions to 0.116, 0.126 and 0.052 with added C and N (overall treatment P &lt; 0.0001, bars ±1 SE). Most ambient measurements were below detection. The figure axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods specify µg N₂O–N on the same basis. These are the plotted numbers. The study did not measure field N₂ flux. Fig. 6A and extracellular enzyme Methods. Soil phosphatase activity averaged approximately 20,000, 38,000 and 18,000 nmol per g per hour for center, edge and adjacent terra firme, respectively. The edge exceeded terra firme (Tukey-adjusted P = 0.01) and center (P = 0.05). Figure axes and Methods specify dry mass (DM), while the caption specifies ash-free dry mass. These are approximate readings of mean activity on the logarithmic axis, with bars showing ±1 SE.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled joint nutrient comparison and soil enzyme measurements, preserving the original mass-unit discrepancies and the ambient-site null.

- Verify all three amended and ambient figure means and the direct headspace endpoint.
- Compare each plotted mass and gas basis to the Methods.
- Keep laboratory treatment, in-field hydrology, duplicate assays and the three pools distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vernal_pools.yaml; Native identity and source attestation | supports | Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center and edge locations in three vernal pools and adjacent unflooded forest soil (terra firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling while their edges had dried before the June visit. These field positions supplied the soils for the laboratory assays. |
| E2 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 1 and Fig. 2, Field Methods and hydroperiod results | supports | Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center and edge locations in three vernal pools and adjacent unflooded forest soil (terra firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling while their edges had dried before the June visit. These field positions supplied the soils for the laboratory assays. |
| E3 | https://doi.org/10.1007/s10021-014-9807-z; p. 1459, soil and nutrient comparison | supports | Methods, Denitrification. The May and July collections included three cores combined at each sampling location. The authors describe three field replications and two laboratory replicates of each ambient or joint carbon and nitrogen (+CN) treatment. They calculated the rate of headspace N₂O accumulation from 30- and 90-minute gas readings. Both additions were made together, so the experiment gives a treatment effect for their combination. |
| E4 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 7A, Results pp. 1461–1462 and Discussion p. 1465 | supports | Fig. 7A and Results. For center, edge and adjacent terra firme soils, respectively, plotted mean rates rose from approximately 0.0035, 0.003 and 0.012 under ambient conditions to 0.116, 0.126 and 0.052 with added C and N (overall treatment P &lt; 0.0001, bars ±1 SE). Most ambient measurements were below detection. The figure axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods specify µg N₂O–N on the same basis. These are the plotted numbers. The study did not measure field N₂ flux. |
| E5 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 7A–C and Results pp. 1461–1462 | supports | Fig. 7A–C and Results. Under joint C and N addition the contrast of center and edge soils against adjacent terra firme soil showed greater headspace accumulation (P = 0.0088). The ambient site comparison was nonsignificant (P = 0.1582). Pool identity (P = 0.6749) and sample date (P = 0.5431) were nonsignificant within the amended arm. The three pools and their original positions were observed in the field. Hydroperiod was not experimentally assigned. |
| E6 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 6A, Results pp. 1460–1461, and Methods p. 1459 | supports | Fig. 6A and extracellular enzyme Methods. Soil phosphatase activity averaged approximately 20,000, 38,000 and 18,000 nmol per g per hour for center, edge and adjacent terra firme, respectively. The edge exceeded terra firme (Tukey-adjusted P = 0.01) and center (P = 0.05). Figure axes and Methods specify dry mass (DM), while the caption specifies ash-free dry mass. These are approximate readings of mean activity on the logarithmic axis, with bars showing ±1 SE. |
| E7 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 6A and Results pp. 1460–1461 | supports | Fig. 6A and Results. Center, edge and terra firme assay means were approximately 1,500, 4,000 and 2,100 for β-D-glucosidase and 700, 2,300 and 1,500 for β-N-acetylglucosaminidase, in nmol per g per hour. Despite the higher edge means, the adjusted comparisons of edge to center and terra firme were nonsignificant for both enzymes (respectively P = 0.09 and 0.26 for glucosidase, 0.06 and 0.96 for acetylglucosaminidase). The axis and Methods use dry soil mass while the caption specifies ash-free dry mass. |
| E8 | https://doi.org/10.1007/s10021-014-9807-z; Fig. 6B and Results p. 1461 | supports | Fig. 6B and Results. Across center, edge and terra firme soils of the three pools, May, June and July phosphatase means were approximately 10,000, 48,000 and 21,000 nmol per g per hour. June activity exceeded May at all sites (adjusted P &lt; 0.005). July did not differ significantly from either month (adjusted P &gt; 0.05). These repeated field visits supplied soil for the potential activity assay. The figure axis and Methods use dry soil mass while the caption specifies ash-free dry mass. |

## Limits And Additional Notes

- Methods, Denitrification. The May and July collections included three cores combined at each sampling location. The authors describe three field replications and two laboratory replicates of each ambient or joint carbon and nitrogen (+CN) treatment. They calculated the rate of headspace N₂O accumulation from 30- and 90-minute gas readings. Both additions were made together, so the experiment gives a treatment effect for their combination.
- Fig. 7A–C and Results. Under joint C and N addition the contrast of center and edge soils against adjacent terra firme soil showed greater headspace accumulation (P = 0.0088). The ambient site comparison was nonsignificant (P = 0.1582). Pool identity (P = 0.6749) and sample date (P = 0.5431) were nonsignificant within the amended arm. The three pools and their original positions were observed in the field. Hydroperiod was not experimentally assigned.
- Fig. 6A and Results. Center, edge and terra firme assay means were approximately 1,500, 4,000 and 2,100 for β-D-glucosidase and 700, 2,300 and 1,500 for β-N-acetylglucosaminidase, in nmol per g per hour. Despite the higher edge means, the adjusted comparisons of edge to center and terra firme were nonsignificant for both enzymes (respectively P = 0.09 and 0.26 for glucosidase, 0.06 and 0.96 for acetylglucosaminidase). The axis and Methods use dry soil mass while the caption specifies ash-free dry mass.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T210910Z-maine-vernal-pool-soil-nutrients-and-enzyme-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Nutrient addition and potential enzyme activity in soils from three Maine vernal
  pools
started_at: '2026-12-18T21:06:26.662757Z'
finished_at: '2026-12-18T21:09:10.671952Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article and inspected the printed graphs separately
    from the statistical comparisons. Checked the field and assay replication, both
    incompatible mass labels and the prior native owner graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Joint carbon and nitrogen addition increased headspace nitrous oxide accumulation
  in soil from three Maine vernal pools and their adjacent forest. The potential phosphatase
  activity of intermittently flooded edge soils exceeded both center and adjacent
  forest soils.
source:
  git_revision: 72460bd56fad4e6180cc294fa590c5775a059d46
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: 1402086397ccc6e6cd1134b4b7a4c09f77558d848b84553343b4a40e2294c4ef
    role: target
  - path: reviews/structured/20261218T133439Z-central-valley-clay-rich-and-hardpan-vernal-pool-soils/review.yaml
    sha256: bfa46b0970191d96d2777885f2a5b56c826e7f15c961f9cccf01b90e0ba7a146
    role: context
targets:
- target_id: habitatmech:GOLD.30027d024a
  label: vernal pool wetland soil
  path: data/habitats/terrestrial/vernal_pools.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
scope:
  description: Joint nutrient addition to soil collected from three forest vernal
    pools, with potential enzyme activities measured across field positions and dates.
  selection: Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center
    and edge locations in three vernal pools and adjacent unflooded forest soil (terra
    firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried
    by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling
    while their edges had dried before the June visit. These field positions supplied
    the soils for the laboratory assays.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.30027d024a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vernal_pools.yaml
  locator: Native identity and source attestation
  summary: Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center
    and edge locations in three vernal pools and adjacent unflooded forest soil (terra
    firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried
    by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling
    while their edges had dried before the June visit. These field positions supplied
    the soils for the laboratory assays.
  snapshot_sha256: 1402086397ccc6e6cd1134b4b7a4c09f77558d848b84553343b4a40e2294c4ef
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 1 and Fig. 2, Field Methods and hydroperiod results
  summary: Field Methods and Figs. 1–2. Capps and colleagues sampled fixed center
    and edge locations in three vernal pools and adjacent unflooded forest soil (terra
    firme) in the Demeritt Forest Preserve, Old Town, Maine, in 2013. Pool 1 dried
    by mid-June. The centers of pools 2 and 3 remained flooded through the July sampling
    while their edges had dried before the June visit. These field positions supplied
    the soils for the laboratory assays.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: p. 1459, soil and nutrient comparison
  summary: Methods, Denitrification. The May and July collections included three cores
    combined at each sampling location. The authors describe three field replications
    and two laboratory replicates of each ambient or joint carbon and nitrogen (+CN)
    treatment. They calculated the rate of headspace N₂O accumulation from 30- and
    90-minute gas readings. Both additions were made together, so the experiment gives
    a treatment effect for their combination.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 7A, Results pp. 1461–1462 and Discussion p. 1465
  summary: Fig. 7A and Results. For center, edge and adjacent terra firme soils, respectively,
    plotted mean rates rose from approximately 0.0035, 0.003 and 0.012 under ambient
    conditions to 0.116, 0.126 and 0.052 with added C and N (overall treatment P <
    0.0001, bars ±1 SE). Most ambient measurements were below detection. The figure
    axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods specify µg
    N₂O–N on the same basis. These are the plotted numbers. The study did not measure
    field N₂ flux.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 7A–C and Results pp. 1461–1462
  summary: Fig. 7A–C and Results. Under joint C and N addition the contrast of center
    and edge soils against adjacent terra firme soil showed greater headspace accumulation
    (P = 0.0088). The ambient site comparison was nonsignificant (P = 0.1582). Pool
    identity (P = 0.6749) and sample date (P = 0.5431) were nonsignificant within
    the amended arm. The three pools and their original positions were observed in
    the field. Hydroperiod was not experimentally assigned.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 6A, Results pp. 1460–1461, and Methods p. 1459
  summary: Fig. 6A and extracellular enzyme Methods. Soil phosphatase activity averaged
    approximately 20,000, 38,000 and 18,000 nmol per g per hour for center, edge and
    adjacent terra firme, respectively. The edge exceeded terra firme (Tukey-adjusted
    P = 0.01) and center (P = 0.05). Figure axes and Methods specify dry mass (DM),
    while the caption specifies ash-free dry mass. These are approximate readings
    of mean activity on the logarithmic axis, with bars showing ±1 SE.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 6A and Results pp. 1460–1461
  summary: Fig. 6A and Results. Center, edge and terra firme assay means were approximately
    1,500, 4,000 and 2,100 for β-D-glucosidase and 700, 2,300 and 1,500 for β-N-acetylglucosaminidase,
    in nmol per g per hour. Despite the higher edge means, the adjusted comparisons
    of edge to center and terra firme were nonsignificant for both enzymes (respectively
    P = 0.09 and 0.26 for glucosidase, 0.06 and 0.96 for acetylglucosaminidase). The
    axis and Methods use dry soil mass while the caption specifies ash-free dry mass.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-014-9807-z
  locator: Fig. 6B and Results p. 1461
  summary: Fig. 6B and Results. Across center, edge and terra firme soils of the three
    pools, May, June and July phosphatase means were approximately 10,000, 48,000
    and 21,000 nmol per g per hour. June activity exceeded May at all sites (adjusted
    P < 0.005). July did not differ significantly from either month (adjusted P >
    0.05). These repeated field visits supplied soil for the potential activity assay.
    The figure axis and Methods use dry soil mass while the caption specifies ash-free
    dry mass.
  snapshot_sha256: c8a6b0aa844da2c373bf2d65be750cc9875002afb17e3aaa8bcbe37fe252b11c
  accessed_at: '2026-12-18T21:09:10.671952Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vernal_pools.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/maine-vernal-pool-soil-nutrients-and-enzyme-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/maine-vernal-pool-soil-nutrients-and-enzyme-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/maine-vernal-pool-soil-nutrients-and-enzyme-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured headspace N₂O accumulation following joint C and N addition and
    enzyme activity in field-sampled soil
  outcome: supported
  summary: Fig. 7A and Results. For center, edge and adjacent terra firme soils, respectively,
    plotted mean rates rose from approximately 0.0035, 0.003 and 0.012 under ambient
    conditions to 0.116, 0.126 and 0.052 with added C and N (overall treatment P <
    0.0001, bars ±1 SE). Most ambient measurements were below detection. The figure
    axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods specify µg
    N₂O–N on the same basis. These are the plotted numbers. The study did not measure
    field N₂ flux. Fig. 6A and extracellular enzyme Methods. Soil phosphatase activity
    averaged approximately 20,000, 38,000 and 18,000 nmol per g per hour for center,
    edge and adjacent terra firme, respectively. The edge exceeded terra firme (Tukey-adjusted
    P = 0.01) and center (P = 0.05). Figure axes and Methods specify dry mass (DM),
    while the caption specifies ash-free dry mass. These are approximate readings
    of mean activity on the logarithmic axis, with bars showing ±1 SE.
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: maine-vernal-pool-soil-nutrients-and-enzyme-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The vernal pool wetland soil record lacks the paired nutrient response measured
    in Maine soils
  description: Fig. 7A and Results. For center, edge and adjacent terra firme soils,
    respectively, plotted mean rates rose from approximately 0.0035, 0.003 and 0.012
    under ambient conditions to 0.116, 0.126 and 0.052 with added C and N (overall
    treatment P < 0.0001, bars ±1 SE). Most ambient measurements were below detection.
    The figure axis gives µg N₂O per g ash-free dry mass per hour, whereas Methods
    specify µg N₂O–N on the same basis. These are the plotted numbers. The study did
    not measure field N₂ flux. Fig. 6A and extracellular enzyme Methods. Soil phosphatase
    activity averaged approximately 20,000, 38,000 and 18,000 nmol per g per hour
    for center, edge and adjacent terra firme, respectively. The edge exceeded terra
    firme (Tukey-adjusted P = 0.01) and center (P = 0.05). Figure axes and Methods
    specify dry mass (DM), while the caption specifies ash-free dry mass. These are
    approximate readings of mean activity on the logarithmic axis, with bars showing
    ±1 SE.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled joint nutrient comparison and soil enzyme measurements,
    preserving the original mass-unit discrepancies and the ambient-site null.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify all three amended and ambient figure means and the direct headspace endpoint.
  - Compare each plotted mass and gas basis to the Methods.
  - Keep laboratory treatment, in-field hydrology, duplicate assays and the three
    pools distinct.
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
limitations:
- Methods, Denitrification. The May and July collections included three cores combined
  at each sampling location. The authors describe three field replications and two
  laboratory replicates of each ambient or joint carbon and nitrogen (+CN) treatment.
  They calculated the rate of headspace N₂O accumulation from 30- and 90-minute gas
  readings. Both additions were made together, so the experiment gives a treatment
  effect for their combination.
- Fig. 7A–C and Results. Under joint C and N addition the contrast of center and edge
  soils against adjacent terra firme soil showed greater headspace accumulation (P
  = 0.0088). The ambient site comparison was nonsignificant (P = 0.1582). Pool identity
  (P = 0.6749) and sample date (P = 0.5431) were nonsignificant within the amended
  arm. The three pools and their original positions were observed in the field. Hydroperiod
  was not experimentally assigned.
- Fig. 6A and Results. Center, edge and terra firme assay means were approximately
  1,500, 4,000 and 2,100 for β-D-glucosidase and 700, 2,300 and 1,500 for β-N-acetylglucosaminidase,
  in nmol per g per hour. Despite the higher edge means, the adjusted comparisons
  of edge to center and terra firme were nonsignificant for both enzymes (respectively
  P = 0.09 and 0.26 for glucosidase, 0.06 and 0.96 for acetylglucosaminidase). The
  axis and Methods use dry soil mass while the caption specifies ash-free dry mass.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T133439Z-central-valley-clay-rich-and-hardpan-vernal-pool-soils
  relationship: The previous review concerns independent Sacramento Valley vernal
    pool materials and their soil water properties.
```
