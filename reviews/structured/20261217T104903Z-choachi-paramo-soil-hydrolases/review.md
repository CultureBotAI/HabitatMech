# Soil hydrolase activities under native vegetation and agricultural land uses at Choachí

- Review: 20261217T104903Z-choachi-paramo-soil-hydrolases
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:44:52.179602Z
- Finished UTC: 2026-12-17T10:49:03.755761Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 3,100 m, potential urease activity was highest in soil beneath native páramo vegetation. Soil from potato ground had higher potential β-glucosidase activity than soil under native vegetation at both elevations. Alkaline phosphatase activity showed no detectable difference by land use or elevation.

## Scope And Provenance

Land-use comparison in 0–30 cm soil from six mapped sites across two elevations at Choachí, Colombia.

Selection: GOLD 8530 names alpine páramo soil. The Choachí study sampled the upper 30 cm of soil at two high-Andean elevations in Colombia, including plots under native páramo vegetation and nearby plots in potato–pasture rotation. The study supplies an independent comparison of that soil setting.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1721e53eaa1faacd05c8f7b20a352bce8ef1519b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |

## Scientific And Domain Assessments

### Potential soil enzyme activity under contrasting páramo land uses

evidence: supported. Targets: habitatmech:GOLD.f792fe3780.

In July 2018 investigators sampled the upper 30 cm of soil under native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and 2,970 m in Choachí. They collected three composites of ten subsamples per land use and elevation. Each combination occupied one mapped area; grazing and potatoes were stages of a local crop–pasture rotation. At 3,100 m the potential urease activity was 78.9, 56.06 and 44.86 µg nitrogen released per g dry soil over two hours under native páramo vegetation, pasture and harvested potato ground, respectively. The Results report a land-use difference at this elevation. The comparison uses activity assayed in soil after collection. Potential β-glucosidase activity in soil from harvested potato ground and native vegetation was 18.79 and 9.01 µg p-nitrophenol per g dry soil per hour at 3,100 m, and 27.91 and 5.35 at 2,970 m. The numerical values in the Results match Figure 4E; its product and time units agree with the colorimetric method. The authors report a land-use difference and no detectable elevation difference. Potential alkaline phosphatase activity in soil from potato ground and native vegetation was approximately 1.25 and 0.7 µg p-nitrophenol per g dry soil per hour at 3,100 m and 1.5 and 1.2 at 2,970 m (Figure 4D). All six land-use and elevation bars share the same letters; the Results report no statistically detectable differences for either factor.

## Findings

### F1: The overlay lacks the soil hydrolase comparisons across páramo land uses at Choachí

minor / open / confirmed; issue key: choachi-paramo-soil-hydrolases.

At 3,100 m, potential urease activity was highest in soil beneath native páramo vegetation. Soil from potato ground had higher potential β-glucosidase activity than soil under native vegetation at both elevations. Alkaline phosphatase activity showed no detectable difference by land use or elevation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Choachí comparisons of potential urease, β-glucosidase and alkaline phosphatase activities in sampled páramo soil.

- Verify field site coverage and the year, depth and compositing unit.
- Check assay products and denominators against Figure 4 and Methods, preserving the published conflicts and statistical limits.
- Preserve the three prior graphs and all earlier owner decisions, then verify the regenerated record and exact committed input.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paramo_soil.yaml; Native GOLD soil path, definition, parents and the three existing graph titles | supports | GOLD 8530 names alpine páramo soil. The Choachí study sampled the upper 30 cm of soil at two high-Andean elevations in Colombia, including plots under native páramo vegetation and nearby plots in potato–pasture rotation. The study supplies an independent comparison of that soil setting. |
| E2 | https://doi.org/10.15446/acag.v69n2.82206; Description of the site of study; Experimental design and soil sampling; Table 1 and Figure 1 | supports | In July 2018 investigators sampled the upper 30 cm of soil under native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and 2,970 m in Choachí. They collected three composites of ten subsamples per land use and elevation. Each combination occupied one mapped area; grazing and potatoes were stages of a local crop–pasture rotation. |
| E3 | https://doi.org/10.15446/acag.v69n2.82206; Analysis of enzymatic activities, urease paragraph; Figure 4A at the higher elevation; Enzymatic analysis methods | supports | At 3,100 m the potential urease activity was 78.9, 56.06 and 44.86 µg nitrogen released per g dry soil over two hours under native páramo vegetation, pasture and harvested potato ground, respectively. The Results report a land-use difference at this elevation. The comparison uses activity assayed in soil after collection. |
| E4 | https://doi.org/10.15446/acag.v69n2.82206; Analysis of enzymatic activities, β-glucosidase paragraph; Figure 4E axes and bars; Enzymatic analysis methods | supports | Potential β-glucosidase activity in soil from harvested potato ground and native vegetation was 18.79 and 9.01 µg p-nitrophenol per g dry soil per hour at 3,100 m, and 27.91 and 5.35 at 2,970 m. The numerical values in the Results match Figure 4E; its product and time units agree with the colorimetric method. The authors report a land-use difference and no detectable elevation difference. |
| E5 | https://doi.org/10.15446/acag.v69n2.82206; Analysis of enzymatic activities, alkaline phosphatase paragraph; Figure 4D axes, bars and legend | supports | Potential alkaline phosphatase activity in soil from potato ground and native vegetation was approximately 1.25 and 0.7 µg p-nitrophenol per g dry soil per hour at 3,100 m and 1.5 and 1.2 at 2,970 m (Figure 4D). All six land-use and elevation bars share the same letters; the Results report no statistically detectable differences for either factor. |

## Limits And Additional Notes

- The study sampled one mapped area per land use and elevation. The three composites per area describe within-area variation. Land uses were established before the study; vegetation history, cultivation, amendments and grazing could covary. Land-use assignment was observational.
- The selected measurements are potential activities in recovered soil with assay substrates. The values do not measure field turnover rates or determine whether plants, microorganisms or stabilized extracellular enzymes supplied a particular fraction of the activity.
- Figure 4A marks conflicting land-use letters at the lower elevation compared with the prose. Only the agreed higher-elevation urease contrast is used. For β-glucosidase the prose repeats the urease unit; the product and hourly time basis are given by Figure 4E and its analytical method.
- Figure 4 does not define its error bars. The reported tests concern land use and elevation, and exact pairwise P values are unavailable. The reported alkaline phosphatase result is a failure to detect a difference, without an equivalence test. The inconsistent acid phosphatase text and its numerical direction were excluded.
- The Sumapaz warming and litter experiment, Queseras field water retention and southern Ecuador low-severity burn chemistry remain separate. The Choachí study supplies no new identity or occurrence claim for the GOLD source.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T104903Z-choachi-paramo-soil-hydrolases
kind: record
repository: CultureBotAI/HabitatMech
title: Soil hydrolase activities under native vegetation and agricultural land uses
  at Choachí
started_at: '2026-12-17T10:44:52.179602Z'
finished_at: '2026-12-17T10:49:03.755761Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original analytical methods, Figure 4 image, Table 1 site
    codes and numerical Results were checked against one another. A second reader
    independently checked the assays, axes, site groupings and statistical limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 3,100 m, potential urease activity was highest in soil beneath native
  páramo vegetation. Soil from potato ground had higher potential β-glucosidase activity
  than soil under native vegetation at both elevations. Alkaline phosphatase activity
  showed no detectable difference by land use or elevation.
source:
  git_revision: 1721e53eaa1faacd05c8f7b20a352bce8ef1519b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: 8c1f2ac7b3899d0171602947161eca7601aa6a803e0f3a98235306429f028140
    role: target
  - path: reviews/structured/20261211T123648Z-alpine-paramo-graphs-rebased/review.yaml
    sha256: fe040bd14fdf12bcf8be917f96215fdba01d147bdc190d4814016eda4cb9725c
    role: context
  - path: reviews/structured/20261216T084839Z-queseras-paramo-soil-water-retention/review.yaml
    sha256: d92f753efaf9b8b74ddf1efd0c37e07eea5ca9489c879c757b7049b44e9b5d36
    role: context
  - path: reviews/structured/20261217T085839Z-southern-ecuador-paramo-topsoil-after-fire/review.yaml
    sha256: 5cf3e8a481bd765ac64986d94afd9d0d0457e088a257b33b44c748f3e3e22c3f
    role: context
targets:
- target_id: habitatmech:GOLD.f792fe3780
  label: paramo soil
  path: data/habitats/terrestrial/paramo_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
scope:
  description: Land-use comparison in 0–30 cm soil from six mapped sites across two
    elevations at Choachí, Colombia.
  selection: GOLD 8530 names alpine páramo soil. The Choachí study sampled the upper
    30 cm of soil at two high-Andean elevations in Colombia, including plots under
    native páramo vegetation and nearby plots in potato–pasture rotation. The study
    supplies an independent comparison of that soil setting.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f792fe3780
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paramo_soil.yaml
  locator: Native GOLD soil path, definition, parents and the three existing graph
    titles
  summary: GOLD 8530 names alpine páramo soil. The Choachí study sampled the upper
    30 cm of soil at two high-Andean elevations in Colombia, including plots under
    native páramo vegetation and nearby plots in potato–pasture rotation. The study
    supplies an independent comparison of that soil setting.
  snapshot_sha256: 8c1f2ac7b3899d0171602947161eca7601aa6a803e0f3a98235306429f028140
  accessed_at: '2026-12-17T10:49:03.755761Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Description of the site of study; Experimental design and soil sampling;
    Table 1 and Figure 1
  summary: In July 2018 investigators sampled the upper 30 cm of soil under native
    páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and
    2,970 m in Choachí. They collected three composites of ten subsamples per land
    use and elevation. Each combination occupied one mapped area; grazing and potatoes
    were stages of a local crop–pasture rotation.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-17T10:49:03.755761Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Analysis of enzymatic activities, urease paragraph; Figure 4A at the higher
    elevation; Enzymatic analysis methods
  summary: At 3,100 m the potential urease activity was 78.9, 56.06 and 44.86 µg nitrogen
    released per g dry soil over two hours under native páramo vegetation, pasture
    and harvested potato ground, respectively. The Results report a land-use difference
    at this elevation. The comparison uses activity assayed in soil after collection.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-17T10:49:03.755761Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Analysis of enzymatic activities, β-glucosidase paragraph; Figure 4E axes
    and bars; Enzymatic analysis methods
  summary: Potential β-glucosidase activity in soil from harvested potato ground and
    native vegetation was 18.79 and 9.01 µg p-nitrophenol per g dry soil per hour
    at 3,100 m, and 27.91 and 5.35 at 2,970 m. The numerical values in the Results
    match Figure 4E; its product and time units agree with the colorimetric method.
    The authors report a land-use difference and no detectable elevation difference.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-17T10:49:03.755761Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Analysis of enzymatic activities, alkaline phosphatase paragraph; Figure
    4D axes, bars and legend
  summary: Potential alkaline phosphatase activity in soil from potato ground and
    native vegetation was approximately 1.25 and 0.7 µg p-nitrophenol per g dry soil
    per hour at 3,100 m and 1.5 and 1.2 at 2,970 m (Figure 4D). All six land-use and
    elevation bars share the same letters; the Results report no statistically detectable
    differences for either factor.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-17T10:49:03.755761Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paramo_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/choachi-paramo-soil-hydrolases/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/choachi-paramo-soil-hydrolases/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/choachi-paramo-soil-hydrolases/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Potential soil enzyme activity under contrasting páramo land uses
  outcome: supported
  summary: In July 2018 investigators sampled the upper 30 cm of soil under native
    páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and
    2,970 m in Choachí. They collected three composites of ten subsamples per land
    use and elevation. Each combination occupied one mapped area; grazing and potatoes
    were stages of a local crop–pasture rotation. At 3,100 m the potential urease
    activity was 78.9, 56.06 and 44.86 µg nitrogen released per g dry soil over two
    hours under native páramo vegetation, pasture and harvested potato ground, respectively.
    The Results report a land-use difference at this elevation. The comparison uses
    activity assayed in soil after collection. Potential β-glucosidase activity in
    soil from harvested potato ground and native vegetation was 18.79 and 9.01 µg
    p-nitrophenol per g dry soil per hour at 3,100 m, and 27.91 and 5.35 at 2,970
    m. The numerical values in the Results match Figure 4E; its product and time units
    agree with the colorimetric method. The authors report a land-use difference and
    no detectable elevation difference. Potential alkaline phosphatase activity in
    soil from potato ground and native vegetation was approximately 1.25 and 0.7 µg
    p-nitrophenol per g dry soil per hour at 3,100 m and 1.5 and 1.2 at 2,970 m (Figure
    4D). All six land-use and elevation bars share the same letters; the Results report
    no statistically detectable differences for either factor.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: choachi-paramo-soil-hydrolases
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The overlay lacks the soil hydrolase comparisons across páramo land uses
    at Choachí
  description: At 3,100 m, potential urease activity was highest in soil beneath native
    páramo vegetation. Soil from potato ground had higher potential β-glucosidase
    activity than soil under native vegetation at both elevations. Alkaline phosphatase
    activity showed no detectable difference by land use or elevation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Choachí comparisons of potential urease, β-glucosidase and
    alkaline phosphatase activities in sampled páramo soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field site coverage and the year, depth and compositing unit.
  - Check assay products and denominators against Figure 4 and Methods, preserving
    the published conflicts and statistical limits.
  - Preserve the three prior graphs and all earlier owner decisions, then verify the
    regenerated record and exact committed input.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
limitations:
- The study sampled one mapped area per land use and elevation. The three composites
  per area describe within-area variation. Land uses were established before the study;
  vegetation history, cultivation, amendments and grazing could covary. Land-use assignment
  was observational.
- The selected measurements are potential activities in recovered soil with assay
  substrates. The values do not measure field turnover rates or determine whether
  plants, microorganisms or stabilized extracellular enzymes supplied a particular
  fraction of the activity.
- Figure 4A marks conflicting land-use letters at the lower elevation compared with
  the prose. Only the agreed higher-elevation urease contrast is used. For β-glucosidase
  the prose repeats the urease unit; the product and hourly time basis are given by
  Figure 4E and its analytical method.
- Figure 4 does not define its error bars. The reported tests concern land use and
  elevation, and exact pairwise P values are unavailable. The reported alkaline phosphatase
  result is a failure to detect a difference, without an equivalence test. The inconsistent
  acid phosphatase text and its numerical direction were excluded.
- The Sumapaz warming and litter experiment, Queseras field water retention and southern
  Ecuador low-severity burn chemistry remain separate. The Choachí study supplies
  no new identity or occurrence claim for the GOLD source.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T085839Z-southern-ecuador-paramo-topsoil-after-fire
  relationship: The southern Ecuador experiment tested low-severity fire and soil
    chemistry. Queseras compared retention properties and Sumapaz tested chamber warming
    and litter decay. Choachí sampled separate Colombian fields and assayed a different
    set of soil properties.
```
