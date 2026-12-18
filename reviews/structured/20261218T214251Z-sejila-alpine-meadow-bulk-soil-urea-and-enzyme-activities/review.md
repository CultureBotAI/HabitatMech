# Six years of nitrogen addition changed potential enzyme activities and acidity in Mount Sejila meadow bulk soil

- Review: 20261218T214251Z-sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:41:26.191239Z
- Finished UTC: 2026-12-18T21:42:51.407402Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

An intermediate addition of nitrogen increased potential β-glucosidase relative to the other three arms, while the highest urease activity occurred at a different nitrogen rate. All added-nitrogen arms had lower pH and lower N-acetylglucosaminidase activity than controls. Two other potential nitrogen-transformation assays had no detectable among-treatment difference within bulk soil.

## Scope And Provenance

Wu et al. separated bulk soil from soil adhering to roots in a single alpine meadow on the western slope of Mount Sejila, Tibet. This independent field site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships for the three earlier studies retain their own scope.

Selection: Wu et al. separated bulk soil from soil adhering to roots in a single alpine meadow on the western slope of Mount Sejila, Tibet. This independent field site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships for the three earlier studies retain their own scope.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a90df9876ecf530157db64f62203eef2cf851a4d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0ecf3c076e | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml | generated | meadow bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |

## Scientific And Domain Assessments

### Six years of nitrogen addition changed potential enzyme activities and acidity in Mount Sejila meadow bulk soil

evidence: supported. Targets: habitatmech:GOLD.0ecf3c076e.

Methods and Figure 1 locate the field trial in an alpine meadow on Mount Sejila. In August 2025 the investigators collected soil from 0–20 cm at five positions within each plot, separating bulk soil from material tightly adhering to roots. Each plot supplied one bulk-soil composite and one separate rhizosphere composite. The six-year field experiment began in 2019. In randomized blocks, three 9 m² plots per arm received annual nitrogen additions of 0, 10, 15 or 20 kg N/ha. Water was applied equally to controls. The twelve plots provided twelve bulk-soil composites. Soil figures give means ±SE across the three plots per rate. Lowercase letters compare rates within bulk soil using Tukey tests at P&lt;0.05. Figure 2 plots the water-suspension pH means at approximately 5.31, 5.02, 4.94 and 5.02 for 0, 10, 15 and 20 kg N/ha/year, respectively. The control has Tukey group a and the three added-nitrogen treatments share b. The compartment × nitrogen interaction for pH was nonsignificant. The bulk-soil means in Figure 3 are approximately 340, 670, 400 and 270 nmol/h/g dry soil in the 0, 10, 15 and 20 kg N/ha/year arms, respectively. The Tukey groups b/a/b/b distinguish the intermediate maximum from all other treatments. Nitrogen and compartment main effects were significant and their interaction was nonsignificant. Rhizosphere means shared one group. Figure 3 gives approximate bulk-soil urease means of 980, 850, 1,220 and 480 µg/day/g dry soil, ordered by increasing N addition. Their b/b/a/c groups distinguish the 15-kg peak and the 20-kg minimum. There was a significant nitrogen × compartment interaction. The rhizosphere maximum was at 10 kg N/ha/year. Figure 3 gives approximately 480, 320, 305 and 310 nmol/h/g dry soil for potential N-acetylglucosaminidase across the four rates. The bulk-soil groups are a/b/b/b. The rhizosphere series shared one group. The nitrogen × compartment interaction was significant. All four bulk-soil nitrate reductase means share Tukey group a in Figure 3. All four bulk-soil denitrifying enzyme activity means also share a. The same panels give a nitrogen × compartment interaction for each assay. The authors measured potential activity in nmol/h/g dry soil. These assays did not measure a field nitrate-removal rate or gaseous N flux. Figure 2 gives approximate bulk microbial biomass C means of 760, 1,170, 1,100 and 610 mg/kg across increasing rates, with bc/a/ab/c Tukey groups. The 10-kg arm differed from both control and the highest arm. Bulk microbial biomass N means shared a across all four treatments. Both pools were estimated by the difference between fumigated and unfumigated soil extracts, with C and N conversion factors of 0.45 and 0.54. Figure 2 gives approximately 28, 41, 39 and 19 g organic C/kg bulk soil across increasing nitrogen levels. Groups b/a/a/b distinguish both intermediate rates from control and the highest rate. These dry-soil carbon concentrations are separate from microbial biomass carbon in mg/kg. No field carbon stock or sequestration rate follows directly from the concentration measurements.

## Findings

### F1: The meadow bulk soil record lacks direct field evidence for potential enzyme responses to repeated nitrogen inputs

minor / open / confirmed; issue key: sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities.

An intermediate addition of nitrogen increased potential β-glucosidase relative to the other three arms, while the highest urease activity occurred at a different nitrogen rate. All added-nitrogen arms had lower pH and lower N-acetylglucosaminidase activity than controls. Two other potential nitrogen-transformation assays had no detectable among-treatment difference within bulk soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add a field study of bulk-soil potential enzyme activities and chemistry across four assigned nitrogen rates.

- Retain all existing graph and event content.
- Use each field plot as one biological replicate, with bulk and root-adherent compartments distinguished.
- Distinguish potential assay activities from field fluxes and preserve within-bulk null results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml; GOLD meadow bulk soil, node 5871 | supports | Wu et al. separated bulk soil from soil adhering to roots in a single alpine meadow on the western slope of Mount Sejila, Tibet. This independent field site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships for the three earlier studies retain their own scope. |
| E2 | https://doi.org/10.1186/s40538-026-01025-8; Wu et al., Methods, Results and Figures 2–3. | supports | The six-year field experiment began in 2019. In randomized blocks, three 9 m² plots per arm received annual nitrogen additions of 0, 10, 15 or 20 kg N/ha. Water was applied equally to controls. The twelve plots provided twelve bulk-soil composites. Soil figures give means ±SE across the three plots per rate. Lowercase letters compare rates within bulk soil using Tukey tests at P&lt;0.05. Each treatment had three independently assigned plots at one site. The figures report endpoint means and standard errors in August 2025. The enzyme assays measured potential activity per gram of dry soil. In situ decomposition fluxes and the contribution of any one organism were unmeasured. The illustrated response curves connect four assigned treatment levels. |
| E3 | https://doi.org/10.1186/s40538-026-01025-8; Original Figure 2. The publisher asset filename says Fig3. | supports | Figure 2 plots the water-suspension pH means at approximately 5.31, 5.02, 4.94 and 5.02 for 0, 10, 15 and 20 kg N/ha/year, respectively. The control has Tukey group a and the three added-nitrogen treatments share b. The compartment × nitrogen interaction for pH was nonsignificant. Figure 2 gives approximate bulk microbial biomass C means of 760, 1,170, 1,100 and 610 mg/kg across increasing rates, with bc/a/ab/c Tukey groups. The 10-kg arm differed from both control and the highest arm. Bulk microbial biomass N means shared a across all four treatments. Both pools were estimated by the difference between fumigated and unfumigated soil extracts, with C and N conversion factors of 0.45 and 0.54. Figure 2 gives approximately 28, 41, 39 and 19 g organic C/kg bulk soil across increasing nitrogen levels. Groups b/a/a/b distinguish both intermediate rates from control and the highest rate. These dry-soil carbon concentrations are separate from microbial biomass carbon in mg/kg. No field carbon stock or sequestration rate follows directly from the concentration measurements. |
| E4 | https://doi.org/10.1186/s40538-026-01025-8; Original Figure 3, β-glucosidase, urease, N-acetylglucosaminidase, nitrate reductase and denitrifying enzyme activity. | supports | The bulk-soil means in Figure 3 are approximately 340, 670, 400 and 270 nmol/h/g dry soil in the 0, 10, 15 and 20 kg N/ha/year arms, respectively. The Tukey groups b/a/b/b distinguish the intermediate maximum from all other treatments. Nitrogen and compartment main effects were significant and their interaction was nonsignificant. Rhizosphere means shared one group. Figure 3 gives approximate bulk-soil urease means of 980, 850, 1,220 and 480 µg/day/g dry soil, ordered by increasing N addition. Their b/b/a/c groups distinguish the 15-kg peak and the 20-kg minimum. There was a significant nitrogen × compartment interaction. The rhizosphere maximum was at 10 kg N/ha/year. Figure 3 gives approximately 480, 320, 305 and 310 nmol/h/g dry soil for potential N-acetylglucosaminidase across the four rates. The bulk-soil groups are a/b/b/b. The rhizosphere series shared one group. The nitrogen × compartment interaction was significant. All four bulk-soil nitrate reductase means share Tukey group a in Figure 3. All four bulk-soil denitrifying enzyme activity means also share a. The same panels give a nitrogen × compartment interaction for each assay. The authors measured potential activity in nmol/h/g dry soil. These assays did not measure a field nitrate-removal rate or gaseous N flux. |

## Limits And Additional Notes

- Wu et al. separated bulk soil from soil adhering to roots in a single alpine meadow on the western slope of Mount Sejila, Tibet. This independent field site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships for the three earlier studies retain their own scope.
- Each treatment had three independently assigned plots at one site. The figures report endpoint means and standard errors in August 2025. The enzyme assays measured potential activity per gram of dry soil. In situ decomposition fluxes and the contribution of any one organism were unmeasured. The illustrated response curves connect four assigned treatment levels.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T214251Z-sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities
kind: record
repository: CultureBotAI/HabitatMech
title: Six years of nitrogen addition changed potential enzyme activities and acidity
  in Mount Sejila meadow bulk soil
started_at: '2026-12-18T21:41:26.191239Z'
finished_at: '2026-12-18T21:42:51.407402Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article, plotted means and letters, treatment
    design, bulk-soil identity and independent reading of enzyme effects.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: An intermediate addition of nitrogen increased potential β-glucosidase relative
  to the other three arms, while the highest urease activity occurred at a different
  nitrogen rate. All added-nitrogen arms had lower pH and lower N-acetylglucosaminidase
  activity than controls. Two other potential nitrogen-transformation assays had no
  detectable among-treatment difference within bulk soil.
source:
  git_revision: a90df9876ecf530157db64f62203eef2cf851a4d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
    sha256: e0dcd97b37b50f71cd03ad7238ac60c1e4546f3cdc60597469fbe1ce1a794430
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T045536Z-haibei-meadow-aggregate-ammonium-and-weekly-nitrate/review.yaml
    sha256: d69c3cc6b20a01a7817c42896de9fbc5b91a86718dce696de14277627162cb0b
    role: context
targets:
- target_id: habitatmech:GOLD.0ecf3c076e
  label: meadow bulk soil
  path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
scope:
  description: Wu et al. separated bulk soil from soil adhering to roots in a single
    alpine meadow on the western slope of Mount Sejila, Tibet. This independent field
    site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships
    for the three earlier studies retain their own scope.
  selection: Wu et al. separated bulk soil from soil adhering to roots in a single
    alpine meadow on the western slope of Mount Sejila, Tibet. This independent field
    site exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships
    for the three earlier studies retain their own scope.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0ecf3c076e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  locator: GOLD meadow bulk soil, node 5871
  summary: Wu et al. separated bulk soil from soil adhering to roots in a single alpine
    meadow on the western slope of Mount Sejila, Tibet. This independent field site
    exemplifies GOLD’s meadow bulk-soil path. The source counts and relationships
    for the three earlier studies retain their own scope.
  snapshot_sha256: e0dcd97b37b50f71cd03ad7238ac60c1e4546f3cdc60597469fbe1ce1a794430
  accessed_at: '2026-12-18T21:42:51.407402Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1186/s40538-026-01025-8
  locator: Wu et al., Methods, Results and Figures 2–3.
  summary: The six-year field experiment began in 2019. In randomized blocks, three
    9 m² plots per arm received annual nitrogen additions of 0, 10, 15 or 20 kg N/ha.
    Water was applied equally to controls. The twelve plots provided twelve bulk-soil
    composites. Soil figures give means ±SE across the three plots per rate. Lowercase
    letters compare rates within bulk soil using Tukey tests at P<0.05. Each treatment
    had three independently assigned plots at one site. The figures report endpoint
    means and standard errors in August 2025. The enzyme assays measured potential
    activity per gram of dry soil. In situ decomposition fluxes and the contribution
    of any one organism were unmeasured. The illustrated response curves connect four
    assigned treatment levels.
  snapshot_sha256: 1640d3d1338eedaec9f200c797d1c360e9b236b108a13ba42a8489aaddde9ed8
  accessed_at: '2026-12-18T21:42:51.407402Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1186/s40538-026-01025-8
  locator: Original Figure 2. The publisher asset filename says Fig3.
  summary: Figure 2 plots the water-suspension pH means at approximately 5.31, 5.02,
    4.94 and 5.02 for 0, 10, 15 and 20 kg N/ha/year, respectively. The control has
    Tukey group a and the three added-nitrogen treatments share b. The compartment
    × nitrogen interaction for pH was nonsignificant. Figure 2 gives approximate bulk
    microbial biomass C means of 760, 1,170, 1,100 and 610 mg/kg across increasing
    rates, with bc/a/ab/c Tukey groups. The 10-kg arm differed from both control and
    the highest arm. Bulk microbial biomass N means shared a across all four treatments.
    Both pools were estimated by the difference between fumigated and unfumigated
    soil extracts, with C and N conversion factors of 0.45 and 0.54. Figure 2 gives
    approximately 28, 41, 39 and 19 g organic C/kg bulk soil across increasing nitrogen
    levels. Groups b/a/a/b distinguish both intermediate rates from control and the
    highest rate. These dry-soil carbon concentrations are separate from microbial
    biomass carbon in mg/kg. No field carbon stock or sequestration rate follows directly
    from the concentration measurements.
  snapshot_sha256: 2ffd1afe36d9a2baebde491f5959aa886633436a51610d75bdce40b2f20fe578
  accessed_at: '2026-12-18T21:42:51.407402Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1186/s40538-026-01025-8
  locator: Original Figure 3, β-glucosidase, urease, N-acetylglucosaminidase, nitrate
    reductase and denitrifying enzyme activity.
  summary: The bulk-soil means in Figure 3 are approximately 340, 670, 400 and 270
    nmol/h/g dry soil in the 0, 10, 15 and 20 kg N/ha/year arms, respectively. The
    Tukey groups b/a/b/b distinguish the intermediate maximum from all other treatments.
    Nitrogen and compartment main effects were significant and their interaction was
    nonsignificant. Rhizosphere means shared one group. Figure 3 gives approximate
    bulk-soil urease means of 980, 850, 1,220 and 480 µg/day/g dry soil, ordered by
    increasing N addition. Their b/b/a/c groups distinguish the 15-kg peak and the
    20-kg minimum. There was a significant nitrogen × compartment interaction. The
    rhizosphere maximum was at 10 kg N/ha/year. Figure 3 gives approximately 480,
    320, 305 and 310 nmol/h/g dry soil for potential N-acetylglucosaminidase across
    the four rates. The bulk-soil groups are a/b/b/b. The rhizosphere series shared
    one group. The nitrogen × compartment interaction was significant. All four bulk-soil
    nitrate reductase means share Tukey group a in Figure 3. All four bulk-soil denitrifying
    enzyme activity means also share a. The same panels give a nitrogen × compartment
    interaction for each assay. The authors measured potential activity in nmol/h/g
    dry soil. These assays did not measure a field nitrate-removal rate or gaseous
    N flux.
  snapshot_sha256: 1d361c09e20c84d30c06add51b5f563d224cd12a5136cf497bcdbb7085354c47
  accessed_at: '2026-12-18T21:42:51.407402Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Six years of nitrogen addition changed potential enzyme activities and acidity
    in Mount Sejila meadow bulk soil
  outcome: supported
  summary: Methods and Figure 1 locate the field trial in an alpine meadow on Mount
    Sejila. In August 2025 the investigators collected soil from 0–20 cm at five positions
    within each plot, separating bulk soil from material tightly adhering to roots.
    Each plot supplied one bulk-soil composite and one separate rhizosphere composite.
    The six-year field experiment began in 2019. In randomized blocks, three 9 m²
    plots per arm received annual nitrogen additions of 0, 10, 15 or 20 kg N/ha. Water
    was applied equally to controls. The twelve plots provided twelve bulk-soil composites.
    Soil figures give means ±SE across the three plots per rate. Lowercase letters
    compare rates within bulk soil using Tukey tests at P<0.05. Figure 2 plots the
    water-suspension pH means at approximately 5.31, 5.02, 4.94 and 5.02 for 0, 10,
    15 and 20 kg N/ha/year, respectively. The control has Tukey group a and the three
    added-nitrogen treatments share b. The compartment × nitrogen interaction for
    pH was nonsignificant. The bulk-soil means in Figure 3 are approximately 340,
    670, 400 and 270 nmol/h/g dry soil in the 0, 10, 15 and 20 kg N/ha/year arms,
    respectively. The Tukey groups b/a/b/b distinguish the intermediate maximum from
    all other treatments. Nitrogen and compartment main effects were significant and
    their interaction was nonsignificant. Rhizosphere means shared one group. Figure
    3 gives approximate bulk-soil urease means of 980, 850, 1,220 and 480 µg/day/g
    dry soil, ordered by increasing N addition. Their b/b/a/c groups distinguish the
    15-kg peak and the 20-kg minimum. There was a significant nitrogen × compartment
    interaction. The rhizosphere maximum was at 10 kg N/ha/year. Figure 3 gives approximately
    480, 320, 305 and 310 nmol/h/g dry soil for potential N-acetylglucosaminidase
    across the four rates. The bulk-soil groups are a/b/b/b. The rhizosphere series
    shared one group. The nitrogen × compartment interaction was significant. All
    four bulk-soil nitrate reductase means share Tukey group a in Figure 3. All four
    bulk-soil denitrifying enzyme activity means also share a. The same panels give
    a nitrogen × compartment interaction for each assay. The authors measured potential
    activity in nmol/h/g dry soil. These assays did not measure a field nitrate-removal
    rate or gaseous N flux. Figure 2 gives approximate bulk microbial biomass C means
    of 760, 1,170, 1,100 and 610 mg/kg across increasing rates, with bc/a/ab/c Tukey
    groups. The 10-kg arm differed from both control and the highest arm. Bulk microbial
    biomass N means shared a across all four treatments. Both pools were estimated
    by the difference between fumigated and unfumigated soil extracts, with C and
    N conversion factors of 0.45 and 0.54. Figure 2 gives approximately 28, 41, 39
    and 19 g organic C/kg bulk soil across increasing nitrogen levels. Groups b/a/a/b
    distinguish both intermediate rates from control and the highest rate. These dry-soil
    carbon concentrations are separate from microbial biomass carbon in mg/kg. No
    field carbon stock or sequestration rate follows directly from the concentration
    measurements.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sejila-alpine-meadow-bulk-soil-urea-and-enzyme-activities
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The meadow bulk soil record lacks direct field evidence for potential enzyme
    responses to repeated nitrogen inputs
  description: An intermediate addition of nitrogen increased potential β-glucosidase
    relative to the other three arms, while the highest urease activity occurred at
    a different nitrogen rate. All added-nitrogen arms had lower pH and lower N-acetylglucosaminidase
    activity than controls. Two other potential nitrogen-transformation assays had
    no detectable among-treatment difference within bulk soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add a field study of bulk-soil potential enzyme activities and chemistry
    across four assigned nitrogen rates.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all existing graph and event content.
  - Use each field plot as one biological replicate, with bulk and root-adherent compartments
    distinguished.
  - Distinguish potential assay activities from field fluxes and preserve within-bulk
    null results.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
limitations:
- Wu et al. separated bulk soil from soil adhering to roots in a single alpine meadow
  on the western slope of Mount Sejila, Tibet. This independent field site exemplifies
  GOLD’s meadow bulk-soil path. The source counts and relationships for the three
  earlier studies retain their own scope.
- Each treatment had three independently assigned plots at one site. The figures report
  endpoint means and standard errors in August 2025. The enzyme assays measured potential
  activity per gram of dry soil. In situ decomposition fluxes and the contribution
  of any one organism were unmeasured. The illustrated response curves connect four
  assigned treatment levels.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T045536Z-haibei-meadow-aggregate-ammonium-and-weekly-nitrate
  relationship: The previous Haibei assessment refined the weekly nitrate response
    of incubated soil aggregates. The present study used independently assigned Sejila
    field plots.
```
