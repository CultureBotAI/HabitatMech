# Review net methane accumulation and oxidizable carbon across five biochar rates in prepared paddy clay

- Review: 20261218T081505Z-thai-muddy-clay-amendment-and-net-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:13:34.363606Z
- Finished UTC: 2026-12-18T08:15:05.499717Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The researchers measured bottle headspace methane by gas chromatography after a 24 h accumulation interval each week. Figure 1a gives their cumulative estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil mass. The authors cite an earlier calculation without printing the integration equation. These observations resolve net headspace accumulation. Gross production, methane consumption and field emissions remain unresolved. In Figure 1a the five clay means were approximately 1.3, 19.4, 4.3, 5.6 and 7.5 mg CH₄-C kg⁻¹ soil in ascending amendment order. The largest estimate occurred at 6.25 t ha⁻¹. It fell at 12.50 and rose over the last two rates. Lowercase letters e, a, d, c and b distinguish all five means at P &lt; 0.01 (Duncan’s test, bars ± SE). The Results give 5.63 as the amended clay minimum. The plotted 12.50 t ha⁻¹ mean is near 4.3.

## Scope And Provenance

Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand. Their clay material contained 80.26% clay (Table 1). They air-dried the soil before preparing the submerged muddy-soil model. The separate rice-paddy-environment graph cites the same experiment.

Selection: Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand. Their clay material contained 80.26% clay (Table 1). They air-dried the soil before preparing the submerged muddy-soil model. The separate rice-paddy-environment graph cites the same experiment. The researchers randomly allocated three laboratory bottles per amendment rate and texture. The clay comparison used field-equivalent rates of 0, 6.25, 12.50, 18.75 and 25.00 t biochar ha⁻¹. The paper reports no independent field replicates for this clay.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3351140f86c04000f99282df8ed7131f566f988f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005771 | data/habitats/terrestrial/muddy_soil.yaml | generated | muddy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005771 | The native validation passed. |
| overlay | passed | True | ENVO:00005771 | The native validation passed. |
| strict | passed | True | ENVO:00005771 | The native validation passed. |

## Scientific And Domain Assessments

### Clay-soil methane and carbon at day 28

graph: concern. Targets: ENVO:00005771.

The clay control and 6.25 t ha⁻¹ treatment gave approximately 1.3 and 19.4 mg CH₄-C kg⁻¹ soil by day 28 (Figure 1a). Their lowercase letters e and a differed at P &lt; 0.01 by Duncan’s test. The bars show means ± SE of three laboratory bottles. Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report no detected treatment effect on this clay endpoint. Uppercase A in each group describes the comparison across textures at that amendment rate. These measurements do not establish a carbon mediator for the methane response.

## Findings

### F1: A direction embedded in the methane endpoint obscures the nonmonotonic amendment response and the cumulative headspace estimate

minor / open / confirmed; issue key: thai-muddy-clay-amendment-and-net-methane.

In Figure 1a the five clay means were approximately 1.3, 19.4, 4.3, 5.6 and 7.5 mg CH₄-C kg⁻¹ soil in ascending amendment order. The largest estimate occurred at 6.25 t ha⁻¹. It fell at 12.50 and rose over the last two rates. Lowercase letters e, a, d, c and b distinguish all five means at P &lt; 0.01 (Duncan’s test, bars ± SE). The Results give 5.63 as the amended clay minimum. The plotted 12.50 t ha⁻¹ mean is near 4.3. The researchers measured bottle headspace methane by gas chromatography after a 24 h accumulation interval each week. Figure 1a gives their cumulative estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil mass. The authors cite an earlier calculation without printing the integration equation. These observations resolve net headspace accumulation. Gross production, methane consumption and field emissions remain unresolved.

## Recommended Actions And Acceptance Checks

### ACT1

Use a neutral methane accumulation endpoint, retain the supported low-rate comparison and add the full dose response alongside the separate oxidizable-carbon measurement.

- Verify the five clay estimates, Duncan letters, and discrepancy between the figure and prose at the intermediate rate.
- Verify the extraction endpoint, soil denominator, laboratory replication and duration.
- Reproduce the two independent field studies and all existing events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.32115/ijerd.5.1_58; Methods p. 59, Table 1, field material and design | supports | Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand. Their clay material contained 80.26% clay (Table 1). They air-dried the soil before preparing the submerged muddy-soil model. The separate rice-paddy-environment graph cites the same experiment. The researchers randomly allocated three laboratory bottles per amendment rate and texture. The clay comparison used field-equivalent rates of 0, 6.25, 12.50, 18.75 and 25.00 t biochar ha⁻¹. The paper reports no independent field replicates for this clay. |
| E2 | DOI:10.32115/ijerd.5.1_58; Methods pp. 59–60, weekly headspace measurements and cumulative calculation | supports | The researchers measured bottle headspace methane by gas chromatography after a 24 h accumulation interval each week. Figure 1a gives their cumulative estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil mass. The authors cite an earlier calculation without printing the integration equation. These observations resolve net headspace accumulation. Gross production, methane consumption and field emissions remain unresolved. |
| E3 | DOI:10.32115/ijerd.5.1_58; Results p. 60 and Figure 1a p. 61, clay treatment means and lowercase groups | supports | The clay control and 6.25 t ha⁻¹ treatment gave approximately 1.3 and 19.4 mg CH₄-C kg⁻¹ soil by day 28 (Figure 1a). Their lowercase letters e and a differed at P &lt; 0.01 by Duncan’s test. The bars show means ± SE of three laboratory bottles. In Figure 1a the five clay means were approximately 1.3, 19.4, 4.3, 5.6 and 7.5 mg CH₄-C kg⁻¹ soil in ascending amendment order. The largest estimate occurred at 6.25 t ha⁻¹. It fell at 12.50 and rose over the last two rates. Lowercase letters e, a, d, c and b distinguish all five means at P &lt; 0.01 (Duncan’s test, bars ± SE). The Results give 5.63 as the amended clay minimum. The plotted 12.50 t ha⁻¹ mean is near 4.3. |
| E4 | DOI:10.32115/ijerd.5.1_58; Results p. 60 and Figure 1b p. 61, permanganate-oxidizable carbon at 28 days | supports | Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report no detected treatment effect on this clay endpoint. Uppercase A in each group describes the comparison across textures at that amendment rate. These measurements do not establish a carbon mediator for the methane response. |

## Limits And Additional Notes

- The researchers measured bottle headspace methane by gas chromatography after a 24 h accumulation interval each week. Figure 1a gives their cumulative estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil mass. The authors cite an earlier calculation without printing the integration equation. These observations resolve net headspace accumulation. Gross production, methane consumption and field emissions remain unresolved.
- Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report no detected treatment effect on this clay endpoint. Uppercase A in each group describes the comparison across textures at that amendment rate. These measurements do not establish a carbon mediator for the methane response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T081505Z-thai-muddy-clay-amendment-and-net-methane
kind: record
repository: CultureBotAI/HabitatMech
title: Review net methane accumulation and oxidizable carbon across five biochar rates
  in prepared paddy clay
started_at: '2026-12-18T08:13:34.363606Z'
finished_at: '2026-12-18T08:15:05.499717Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently read both Figure 1 panels and checked
    the text, Duncan groups, vessel replication and mass denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The researchers measured bottle headspace methane by gas chromatography after
  a 24 h accumulation interval each week. Figure 1a gives their cumulative estimate
  over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil
  mass. The authors cite an earlier calculation without printing the integration equation.
  These observations resolve net headspace accumulation. Gross production, methane
  consumption and field emissions remain unresolved. In Figure 1a the five clay means
  were approximately 1.3, 19.4, 4.3, 5.6 and 7.5 mg CH₄-C kg⁻¹ soil in ascending amendment
  order. The largest estimate occurred at 6.25 t ha⁻¹. It fell at 12.50 and rose over
  the last two rates. Lowercase letters e, a, d, c and b distinguish all five means
  at P < 0.01 (Duncan’s test, bars ± SE). The Results give 5.63 as the amended clay
  minimum. The plotted 12.50 t ha⁻¹ mean is near 4.3.
source:
  git_revision: 3351140f86c04000f99282df8ed7131f566f988f
  state: git_commit
  inputs:
  - path: curation/causal_graphs/muddy_soil.yaml
    sha256: 7827d36847a96856d81a2259cc236bfedc52991fe0c92382a9a7538bc6165ccb
    role: context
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
  - path: data/habitats/terrestrial/muddy_soil.yaml
    sha256: 3649dce2129012b3c11968ea2eedc31cac65a45d36641e26cc5e22247c3af5e3
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T193513Z-muddy-paddy-biochar-methane/review.yaml
    sha256: 08017be6bd728717df245947fe5115cec4a344652af4a32f14c3de729685a512
    role: context
  - path: reviews/structured/20261217T190841Z-ludhiana-muddy-soil-puddling-and-percolation/review.yaml
    sha256: cfff256971cd8c5e5737478787bd069781e2c65b7c7ab378f92a3d0ad4db7376
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005771
  label: muddy soil
  path: data/habitats/terrestrial/muddy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
scope:
  description: Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand.
    Their clay material contained 80.26% clay (Table 1). They air-dried the soil before
    preparing the submerged muddy-soil model. The separate rice-paddy-environment
    graph cites the same experiment.
  selection: Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand.
    Their clay material contained 80.26% clay (Table 1). They air-dried the soil before
    preparing the submerged muddy-soil model. The separate rice-paddy-environment
    graph cites the same experiment. The researchers randomly allocated three laboratory
    bottles per amendment rate and texture. The clay comparison used field-equivalent
    rates of 0, 6.25, 12.50, 18.75 and 25.00 t biochar ha⁻¹. The paper reports no
    independent field replicates for this clay.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005771
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.32115/ijerd.5.1_58
  locator: Methods p. 59, Table 1, field material and design
  summary: Phy et al. collected paddy soil from 0–15 cm in northeastern Thailand.
    Their clay material contained 80.26% clay (Table 1). They air-dried the soil before
    preparing the submerged muddy-soil model. The separate rice-paddy-environment
    graph cites the same experiment. The researchers randomly allocated three laboratory
    bottles per amendment rate and texture. The clay comparison used field-equivalent
    rates of 0, 6.25, 12.50, 18.75 and 25.00 t biochar ha⁻¹. The paper reports no
    independent field replicates for this clay.
  snapshot_sha256: 8d9069bed891d41d739b82ffac4f99f426e91785f2246d1d0cccbb68d82bae2b
  accessed_at: '2026-12-18T08:15:05.499717Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.32115/ijerd.5.1_58
  locator: Methods pp. 59–60, weekly headspace measurements and cumulative calculation
  summary: The researchers measured bottle headspace methane by gas chromatography
    after a 24 h accumulation interval each week. Figure 1a gives their cumulative
    estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent
    soil mass. The authors cite an earlier calculation without printing the integration
    equation. These observations resolve net headspace accumulation. Gross production,
    methane consumption and field emissions remain unresolved.
  snapshot_sha256: 8d9069bed891d41d739b82ffac4f99f426e91785f2246d1d0cccbb68d82bae2b
  accessed_at: '2026-12-18T08:15:05.499717Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.32115/ijerd.5.1_58
  locator: Results p. 60 and Figure 1a p. 61, clay treatment means and lowercase groups
  summary: The clay control and 6.25 t ha⁻¹ treatment gave approximately 1.3 and 19.4
    mg CH₄-C kg⁻¹ soil by day 28 (Figure 1a). Their lowercase letters e and a differed
    at P < 0.01 by Duncan’s test. The bars show means ± SE of three laboratory bottles.
    In Figure 1a the five clay means were approximately 1.3, 19.4, 4.3, 5.6 and 7.5
    mg CH₄-C kg⁻¹ soil in ascending amendment order. The largest estimate occurred
    at 6.25 t ha⁻¹. It fell at 12.50 and rose over the last two rates. Lowercase letters
    e, a, d, c and b distinguish all five means at P < 0.01 (Duncan’s test, bars ±
    SE). The Results give 5.63 as the amended clay minimum. The plotted 12.50 t ha⁻¹
    mean is near 4.3.
  snapshot_sha256: 8d9069bed891d41d739b82ffac4f99f426e91785f2246d1d0cccbb68d82bae2b
  accessed_at: '2026-12-18T08:15:05.499717Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.32115/ijerd.5.1_58
  locator: Results p. 60 and Figure 1b p. 61, permanganate-oxidizable carbon at 28
    days
  summary: Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable
    C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report
    no detected treatment effect on this clay endpoint. Uppercase A in each group
    describes the comparison across textures at that amendment rate. These measurements
    do not establish a carbon mediator for the methane response.
  snapshot_sha256: 8d9069bed891d41d739b82ffac4f99f426e91785f2246d1d0cccbb68d82bae2b
  accessed_at: '2026-12-18T08:15:05.499717Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/muddy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/thai-muddy-clay-amendment-and-net-methane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/thai-muddy-clay-amendment-and-net-methane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/thai-muddy-clay-amendment-and-net-methane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Clay-soil methane and carbon at day 28
  outcome: concern
  summary: The clay control and 6.25 t ha⁻¹ treatment gave approximately 1.3 and 19.4
    mg CH₄-C kg⁻¹ soil by day 28 (Figure 1a). Their lowercase letters e and a differed
    at P < 0.01 by Duncan’s test. The bars show means ± SE of three laboratory bottles.
    Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable
    C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report
    no detected treatment effect on this clay endpoint. Uppercase A in each group
    describes the comparison across textures at that amendment rate. These measurements
    do not establish a carbon mediator for the methane response.
  target_ids:
  - ENVO:00005771
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: thai-muddy-clay-amendment-and-net-methane
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A direction embedded in the methane endpoint obscures the nonmonotonic amendment
    response and the cumulative headspace estimate
  description: In Figure 1a the five clay means were approximately 1.3, 19.4, 4.3,
    5.6 and 7.5 mg CH₄-C kg⁻¹ soil in ascending amendment order. The largest estimate
    occurred at 6.25 t ha⁻¹. It fell at 12.50 and rose over the last two rates. Lowercase
    letters e, a, d, c and b distinguish all five means at P < 0.01 (Duncan’s test,
    bars ± SE). The Results give 5.63 as the amended clay minimum. The plotted 12.50
    t ha⁻¹ mean is near 4.3. The researchers measured bottle headspace methane by
    gas chromatography after a 24 h accumulation interval each week. Figure 1a gives
    their cumulative estimate over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held
    a known dry-equivalent soil mass. The authors cite an earlier calculation without
    printing the integration equation. These observations resolve net headspace accumulation.
    Gross production, methane consumption and field emissions remain unresolved.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Use a neutral methane accumulation endpoint, retain the supported low-rate
    comparison and add the full dose response alongside the separate oxidizable-carbon
    measurement.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the five clay estimates, Duncan letters, and discrepancy between the figure
    and prose at the intermediate rate.
  - Verify the extraction endpoint, soil denominator, laboratory replication and duration.
  - Reproduce the two independent field studies and all existing events.
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
limitations:
- The researchers measured bottle headspace methane by gas chromatography after a
  24 h accumulation interval each week. Figure 1a gives their cumulative estimate
  over four weeks in mg CH₄-C kg⁻¹ soil. Each bottle held a known dry-equivalent soil
  mass. The authors cite an earlier calculation without printing the integration equation.
  These observations resolve net headspace accumulation. Gross production, methane
  consumption and field emissions remain unresolved.
- Figure 1b gives approximately 1,800, 1,700, 1,780, 1,890 and 1,850 mg permanganate-oxidizable
  C kg⁻¹ soil across the five clay groups at day 28 (means ± SE). The Results report
  no detected treatment effect on this clay endpoint. Uppercase A in each group describes
  the comparison across textures at that amendment rate. These measurements do not
  establish a carbon mediator for the methane response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T193513Z-muddy-paddy-biochar-methane
  relationship: Reassesses the clay-only observations originally reviewed for the
    muddy-soil record.
```
