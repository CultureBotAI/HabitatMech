# Review soil biofilms and aggregate stability in the La Cage light experiment

- Review: 20261217T155615Z-la-cage-soil-aggregate-biofilms
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:53:31.340742Z
- Finished UTC: 2026-12-17T15:56:15.821186Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 50 days, aggregates from organically managed soil at La Cage had visible photosynthetic films under light, more chlorophyll and higher aggregate-associated hydrolytic activity than aggregates kept in darkness. The illuminated aggregates also retained a larger fraction of their dry mass above 2 mm in the slow-wetting test.

## Scope And Provenance

Assess the organic field-soil aggregate light and dark comparison at day fifty.

Selection: GOLD records seven organism associations for Environmental &gt; Terrestrial &gt; Soil &gt; Biofilm. Its first source node is gold.ecosystem:5433. The native definition is a biofilm on soil particles or aggregates and its parent is ENVO:00002034. The photographed films on the La Cage soil aggregates match this definition. The GOLD organisms have no specimen-level link to this experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3b810bde8b81e4725fd4aa377a872f1d27ffaaee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.331b32cbb4 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml | generated | soil biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |

## Scientific And Domain Assessments

### Light exposure, photosynthetic films and aggregate stability in French agricultural topsoil

evidence: supported. Targets: habitatmech:GOLD.331b32cbb4.

In March 2015 Crouzet and colleagues collected 0–2 cm soil from winter-wheat interrows at La Cage, Versailles, France. The source plots had about 20 years of cropping-system history. Within each plot the authors combined samples from multiple locations. This comparison uses the 3.15–5 mm aggregates from the organically managed soil. The day-zero reference aggregates had minimal visible photosynthetic crust. For the organic field soil, three replicate microcosms per condition received a daily light period or continuous darkness. After 50 days, the authors sampled the upper centimetre of aggregates in each microcosm. The 50 days describe the experimental exposure. The field ages of individual films and the number of source plots represented in each treatment mean were unspecified. At day 50, photosynthetic films were visible on illuminated organic-soil aggregates in Figure 1A, while dark-incubated aggregates had no visible algal growth in Figure 1C. In Figure 2A the pale bars labelled organic soil read approximately 0.1 and 6.2 µg chlorophyll a per g dry soil for dark and light treatments. The patterned conventional light bar reads about 5.2. The Results reverse the two cropping-system light values, assigning 5.2 to organic and 6.2 to conventional. The authors described the dark measurements as close to the quantification limit. Developing moss rhizoids also occurred on the aggregates. In Figure 2C the organic-soil means for fluorescein diacetate hydrolysis are approximately 0.41 mU per g dry soil under darkness and 0.63 under light at day 50 (means ± SD across three microcosms, different significance letters). The Results give a 62.2% increase for the organic soil. The plotted bars imply roughly 54% when their approximate heights are used. The assay measures aggregate-associated hydrolytic activity. The incubation-condition × cropping-system interaction across the full study had P = 0.206. After slow wetting on day 50, aggregates larger than 2 mm accounted for 2.3 ± 0.7% of the initial dry aggregate mass for dark-exposed organic soil and 21.5 ± 4.8% for light-exposed soil (Table 2). Means ± SD across three microcosms. The authors tested three subsamples per microcosm per breakdown method. Mean weight diameter after slow wetting was 0.68 ± 0.03 mm for the dark treatment and 1.24 ± 0.11 mm for light. After fast wetting the corresponding values were 0.31 ± 0.02 and 0.75 ± 0.09 mm. Separate measurements after mechanical breakdown were 0.56 ± 0.04 and 1.02 ± 0.09 mm (Table 2, mean ± SD, three microcosms per condition). The authors reported distinct letter groups for the organic-soil light and dark contrasts in Table 2. Its footnote names a Tukey comparison and the general Methods names Bonferroni adjustment. Aggregate size and pigment were measured on material from the same experiment. The experiment leaves contributions of particular organisms or matrix constituents to the change in stability unresolved. The earlier Hu inoculation and water-sorption graph and the Gurbantunggut particle hydration and pore-space graph describe other experiments. Their graphs and prior curation events were verified against the source record.

## Findings

### F1: The soil biofilm record lacks the La Cage aggregate light experiment

minor / open / confirmed; issue key: la-cage-soil-aggregate-biofilms.

After 50 days, aggregates from organically managed soil at La Cage had visible photosynthetic films under light, more chlorophyll and higher aggregate-associated hydrolytic activity than aggregates kept in darkness. The illuminated aggregates also retained a larger fraction of their dry mass above 2 mm in the slow-wetting test.

## Recommended Actions And Acceptance Checks

### ACT1

Add the La Cage field source, laboratory light comparison, film and pigment, hydrolytic activity and two aggregate stability outcomes.

- Keep the field source and the 50-day laboratory exposure explicit. Document the reversal of cropping-system chlorophyll means between Figure 2A and the Results.
- Retain separate indicators of pigment, hydrolytic activity and aggregate stability with the sampling denominator.
- Preserve both earlier studies, their history and the native GOLD source count.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.331b32cbb4; Native material definition, GOLD ecosystem 5433 and both prior studies. | supports | GOLD records seven organism associations for Environmental &gt; Terrestrial &gt; Soil &gt; Biofilm. Its first source node is gold.ecosystem:5433. The native definition is a biofilm on soil particles or aggregates and its parent is ENVO:00002034. The photographed films on the La Cage soil aggregates match this definition. The GOLD organisms have no specimen-level link to this experiment. |
| E2 | https://doi.org/10.3389/fmicb.2019.01319; Materials and Methods and Figures 1–2, organic soil before and after the 50-day laboratory treatments. | supports | In March 2015 Crouzet and colleagues collected 0–2 cm soil from winter-wheat interrows at La Cage, Versailles, France. The source plots had about 20 years of cropping-system history. Within each plot the authors combined samples from multiple locations. This comparison uses the 3.15–5 mm aggregates from the organically managed soil. The day-zero reference aggregates had minimal visible photosynthetic crust. For the organic field soil, three replicate microcosms per condition received a daily light period or continuous darkness. After 50 days, the authors sampled the upper centimetre of aggregates in each microcosm. The 50 days describe the experimental exposure. The field ages of individual films and the number of source plots represented in each treatment mean were unspecified. At day 50, photosynthetic films were visible on illuminated organic-soil aggregates in Figure 1A, while dark-incubated aggregates had no visible algal growth in Figure 1C. In Figure 2A the pale bars labelled organic soil read approximately 0.1 and 6.2 µg chlorophyll a per g dry soil for dark and light treatments. The patterned conventional light bar reads about 5.2. The Results reverse the two cropping-system light values, assigning 5.2 to organic and 6.2 to conventional. The authors described the dark measurements as close to the quantification limit. Developing moss rhizoids also occurred on the aggregates. In Figure 2C the organic-soil means for fluorescein diacetate hydrolysis are approximately 0.41 mU per g dry soil under darkness and 0.63 under light at day 50 (means ± SD across three microcosms, different significance letters). The Results give a 62.2% increase for the organic soil. The plotted bars imply roughly 54% when their approximate heights are used. The assay measures aggregate-associated hydrolytic activity. The incubation-condition × cropping-system interaction across the full study had P = 0.206. |
| E3 | https://doi.org/10.3389/fmicb.2019.01319; Table 2, organic soil rows, dark and light, mean weight diameter and retained dry mass. | supports | After slow wetting on day 50, aggregates larger than 2 mm accounted for 2.3 ± 0.7% of the initial dry aggregate mass for dark-exposed organic soil and 21.5 ± 4.8% for light-exposed soil (Table 2). Means ± SD across three microcosms. The authors tested three subsamples per microcosm per breakdown method. Mean weight diameter after slow wetting was 0.68 ± 0.03 mm for the dark treatment and 1.24 ± 0.11 mm for light. After fast wetting the corresponding values were 0.31 ± 0.02 and 0.75 ± 0.09 mm. Separate measurements after mechanical breakdown were 0.56 ± 0.04 and 1.02 ± 0.09 mm (Table 2, mean ± SD, three microcosms per condition). The authors reported distinct letter groups for the organic-soil light and dark contrasts in Table 2. Its footnote names a Tukey comparison and the general Methods names Bonferroni adjustment. Aggregate size and pigment were measured on material from the same experiment. The experiment leaves contributions of particular organisms or matrix constituents to the change in stability unresolved. |
| E4 | 20261216T204719Z-gurbantunggut-soil-particle-biofilm; Previous natural soil-particle hydration study. | supports | The earlier Hu inoculation and water-sorption graph and the Gurbantunggut particle hydration and pore-space graph describe other experiments. Their graphs and prior curation events were verified against the source record. |

## Limits And Additional Notes

- For the organic field soil, three replicate microcosms per condition received a daily light period or continuous darkness. After 50 days, the authors sampled the upper centimetre of aggregates in each microcosm. The 50 days describe the experimental exposure. The field ages of individual films and the number of source plots represented in each treatment mean were unspecified.
- The authors reported distinct letter groups for the organic-soil light and dark contrasts in Table 2. Its footnote names a Tukey comparison and the general Methods names Bonferroni adjustment. Aggregate size and pigment were measured on material from the same experiment. The experiment leaves contributions of particular organisms or matrix constituents to the change in stability unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T155615Z-la-cage-soil-aggregate-biofilms
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil biofilms and aggregate stability in the La Cage light experiment
started_at: '2026-12-17T15:53:31.340742Z'
finished_at: '2026-12-17T15:56:15.821186Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field collection and the original images of Figures
    1 and 2, including the cropping-system legend and the conflicting chlorophyll
    assignments in the text. I checked Table 2, including its denominator and the
    units of mean weight diameter. A second reader independently confirmed the six
    dark and light diameter means and their standard deviations, the retained dry-mass
    fractions, sample counts and multiple-comparison reporting discrepancy.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 50 days, aggregates from organically managed soil at La Cage had visible
  photosynthetic films under light, more chlorophyll and higher aggregate-associated
  hydrolytic activity than aggregates kept in darkness. The illuminated aggregates
  also retained a larger fraction of their dry mass above 2 mm in the slow-wetting
  test.
source:
  git_revision: 3b810bde8b81e4725fd4aa377a872f1d27ffaaee
  state: git_commit
  inputs:
  - path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    sha256: ba54b9dd334dbbaf2eeb3404cf3e63f7e1c2a12859e0d88c39a056d5569fb447
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
    sha256: 97f75ff9b20e8d18d26711a99d88c0978ffae9f70a2ab5a7606658fca666a7ea
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T204719Z-gurbantunggut-soil-particle-biofilm/review.yaml
    sha256: 2b792e578b754d6d36d2f6998adcc0064c5df49f14a92ef025cda0bf474d3d34
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.331b32cbb4
  label: soil biofilm
  path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
scope:
  description: Assess the organic field-soil aggregate light and dark comparison at
    day fifty.
  selection: GOLD records seven organism associations for Environmental > Terrestrial
    > Soil > Biofilm. Its first source node is gold.ecosystem:5433. The native definition
    is a biofilm on soil particles or aggregates and its parent is ENVO:00002034.
    The photographed films on the La Cage soil aggregates match this definition. The
    GOLD organisms have no specimen-level link to this experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.331b32cbb4
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.331b32cbb4
  locator: Native material definition, GOLD ecosystem 5433 and both prior studies.
  summary: GOLD records seven organism associations for Environmental > Terrestrial
    > Soil > Biofilm. Its first source node is gold.ecosystem:5433. The native definition
    is a biofilm on soil particles or aggregates and its parent is ENVO:00002034.
    The photographed films on the La Cage soil aggregates match this definition. The
    GOLD organisms have no specimen-level link to this experiment.
  snapshot_sha256: 97f75ff9b20e8d18d26711a99d88c0978ffae9f70a2ab5a7606658fca666a7ea
  accessed_at: '2026-12-17T15:56:15.821186Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01319
  locator: Materials and Methods and Figures 1–2, organic soil before and after the
    50-day laboratory treatments.
  summary: In March 2015 Crouzet and colleagues collected 0–2 cm soil from winter-wheat
    interrows at La Cage, Versailles, France. The source plots had about 20 years
    of cropping-system history. Within each plot the authors combined samples from
    multiple locations. This comparison uses the 3.15–5 mm aggregates from the organically
    managed soil. The day-zero reference aggregates had minimal visible photosynthetic
    crust. For the organic field soil, three replicate microcosms per condition received
    a daily light period or continuous darkness. After 50 days, the authors sampled
    the upper centimetre of aggregates in each microcosm. The 50 days describe the
    experimental exposure. The field ages of individual films and the number of source
    plots represented in each treatment mean were unspecified. At day 50, photosynthetic
    films were visible on illuminated organic-soil aggregates in Figure 1A, while
    dark-incubated aggregates had no visible algal growth in Figure 1C. In Figure
    2A the pale bars labelled organic soil read approximately 0.1 and 6.2 µg chlorophyll
    a per g dry soil for dark and light treatments. The patterned conventional light
    bar reads about 5.2. The Results reverse the two cropping-system light values,
    assigning 5.2 to organic and 6.2 to conventional. The authors described the dark
    measurements as close to the quantification limit. Developing moss rhizoids also
    occurred on the aggregates. In Figure 2C the organic-soil means for fluorescein
    diacetate hydrolysis are approximately 0.41 mU per g dry soil under darkness and
    0.63 under light at day 50 (means ± SD across three microcosms, different significance
    letters). The Results give a 62.2% increase for the organic soil. The plotted
    bars imply roughly 54% when their approximate heights are used. The assay measures
    aggregate-associated hydrolytic activity. The incubation-condition × cropping-system
    interaction across the full study had P = 0.206.
  snapshot_sha256: cd032a0fd8d66daf6c6bf4c9d5c2a9b1d4789294cc8a6f1c852acd86f9921443
  accessed_at: '2026-12-17T15:56:15.821186Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01319
  locator: Table 2, organic soil rows, dark and light, mean weight diameter and retained
    dry mass.
  summary: After slow wetting on day 50, aggregates larger than 2 mm accounted for
    2.3 ± 0.7% of the initial dry aggregate mass for dark-exposed organic soil and
    21.5 ± 4.8% for light-exposed soil (Table 2). Means ± SD across three microcosms.
    The authors tested three subsamples per microcosm per breakdown method. Mean weight
    diameter after slow wetting was 0.68 ± 0.03 mm for the dark treatment and 1.24
    ± 0.11 mm for light. After fast wetting the corresponding values were 0.31 ± 0.02
    and 0.75 ± 0.09 mm. Separate measurements after mechanical breakdown were 0.56
    ± 0.04 and 1.02 ± 0.09 mm (Table 2, mean ± SD, three microcosms per condition).
    The authors reported distinct letter groups for the organic-soil light and dark
    contrasts in Table 2. Its footnote names a Tukey comparison and the general Methods
    names Bonferroni adjustment. Aggregate size and pigment were measured on material
    from the same experiment. The experiment leaves contributions of particular organisms
    or matrix constituents to the change in stability unresolved.
  snapshot_sha256: 181aa13e945f780db8581fc460d67e7605ebf32fc7bccb3599f660a9fa68bbb8
  accessed_at: '2026-12-17T15:56:15.821186Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T204719Z-gurbantunggut-soil-particle-biofilm
  locator: Previous natural soil-particle hydration study.
  summary: The earlier Hu inoculation and water-sorption graph and the Gurbantunggut
    particle hydration and pore-space graph describe other experiments. Their graphs
    and prior curation events were verified against the source record.
  snapshot_sha256: 2b792e578b754d6d36d2f6998adcc0064c5df49f14a92ef025cda0bf474d3d34
  accessed_at: '2026-12-17T15:56:15.821186Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/la-cage-soil-aggregate-biofilms/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/la-cage-soil-aggregate-biofilms/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/la-cage-soil-aggregate-biofilms/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Light exposure, photosynthetic films and aggregate stability in French agricultural
    topsoil
  outcome: supported
  summary: In March 2015 Crouzet and colleagues collected 0–2 cm soil from winter-wheat
    interrows at La Cage, Versailles, France. The source plots had about 20 years
    of cropping-system history. Within each plot the authors combined samples from
    multiple locations. This comparison uses the 3.15–5 mm aggregates from the organically
    managed soil. The day-zero reference aggregates had minimal visible photosynthetic
    crust. For the organic field soil, three replicate microcosms per condition received
    a daily light period or continuous darkness. After 50 days, the authors sampled
    the upper centimetre of aggregates in each microcosm. The 50 days describe the
    experimental exposure. The field ages of individual films and the number of source
    plots represented in each treatment mean were unspecified. At day 50, photosynthetic
    films were visible on illuminated organic-soil aggregates in Figure 1A, while
    dark-incubated aggregates had no visible algal growth in Figure 1C. In Figure
    2A the pale bars labelled organic soil read approximately 0.1 and 6.2 µg chlorophyll
    a per g dry soil for dark and light treatments. The patterned conventional light
    bar reads about 5.2. The Results reverse the two cropping-system light values,
    assigning 5.2 to organic and 6.2 to conventional. The authors described the dark
    measurements as close to the quantification limit. Developing moss rhizoids also
    occurred on the aggregates. In Figure 2C the organic-soil means for fluorescein
    diacetate hydrolysis are approximately 0.41 mU per g dry soil under darkness and
    0.63 under light at day 50 (means ± SD across three microcosms, different significance
    letters). The Results give a 62.2% increase for the organic soil. The plotted
    bars imply roughly 54% when their approximate heights are used. The assay measures
    aggregate-associated hydrolytic activity. The incubation-condition × cropping-system
    interaction across the full study had P = 0.206. After slow wetting on day 50,
    aggregates larger than 2 mm accounted for 2.3 ± 0.7% of the initial dry aggregate
    mass for dark-exposed organic soil and 21.5 ± 4.8% for light-exposed soil (Table
    2). Means ± SD across three microcosms. The authors tested three subsamples per
    microcosm per breakdown method. Mean weight diameter after slow wetting was 0.68
    ± 0.03 mm for the dark treatment and 1.24 ± 0.11 mm for light. After fast wetting
    the corresponding values were 0.31 ± 0.02 and 0.75 ± 0.09 mm. Separate measurements
    after mechanical breakdown were 0.56 ± 0.04 and 1.02 ± 0.09 mm (Table 2, mean
    ± SD, three microcosms per condition). The authors reported distinct letter groups
    for the organic-soil light and dark contrasts in Table 2. Its footnote names a
    Tukey comparison and the general Methods names Bonferroni adjustment. Aggregate
    size and pigment were measured on material from the same experiment. The experiment
    leaves contributions of particular organisms or matrix constituents to the change
    in stability unresolved. The earlier Hu inoculation and water-sorption graph and
    the Gurbantunggut particle hydration and pore-space graph describe other experiments.
    Their graphs and prior curation events were verified against the source record.
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: la-cage-soil-aggregate-biofilms
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil biofilm record lacks the La Cage aggregate light experiment
  description: After 50 days, aggregates from organically managed soil at La Cage
    had visible photosynthetic films under light, more chlorophyll and higher aggregate-associated
    hydrolytic activity than aggregates kept in darkness. The illuminated aggregates
    also retained a larger fraction of their dry mass above 2 mm in the slow-wetting
    test.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the La Cage field source, laboratory light comparison, film and
    pigment, hydrolytic activity and two aggregate stability outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the field source and the 50-day laboratory exposure explicit. Document the
    reversal of cropping-system chlorophyll means between Figure 2A and the Results.
  - Retain separate indicators of pigment, hydrolytic activity and aggregate stability
    with the sampling denominator.
  - Preserve both earlier studies, their history and the native GOLD source count.
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
limitations:
- For the organic field soil, three replicate microcosms per condition received a
  daily light period or continuous darkness. After 50 days, the authors sampled the
  upper centimetre of aggregates in each microcosm. The 50 days describe the experimental
  exposure. The field ages of individual films and the number of source plots represented
  in each treatment mean were unspecified.
- The authors reported distinct letter groups for the organic-soil light and dark
  contrasts in Table 2. Its footnote names a Tukey comparison and the general Methods
  names Bonferroni adjustment. Aggregate size and pigment were measured on material
  from the same experiment. The experiment leaves contributions of particular organisms
  or matrix constituents to the change in stability unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T204719Z-gurbantunggut-soil-particle-biofilm
  relationship: The earlier Hu inoculation and water-sorption graph and the Gurbantunggut
    particle hydration and pore-space graph describe other experiments. Their graphs
    and prior curation events were verified against the source record.
```
