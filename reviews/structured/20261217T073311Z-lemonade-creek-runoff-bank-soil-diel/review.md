# Time of day and polar metabolites in the surface soil bordering Lemonade Creek

- Review: 20261217T073311Z-lemonade-creek-runoff-bank-soil-diel
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:31:04.975397Z
- Finished UTC: 2026-12-17T07:33:11.422772Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface soil collected at early dusk and after dark at Lemonade Creek differed in the relative abundance of polar metabolites. The study compared field sampling times and reported separate measurements for the pellet and supernatant.

## Scope And Provenance

Polar metabolites measured in material collected from the algal surface layer of bank soil at Lemonade Creek, Yellowstone.

Selection: The GOLD record denotes soil bordering a thermal spring runoff channel. The investigators sampled that soil separately from the submerged biofilm and nearby rock.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc8838b427aa23edbda76e09ea4b0b306a660efc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.245555f695 | data/habitats/aquatic/adjacent_soil.yaml | generated | thermal spring runoff channel adjacent soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |

## Scientific And Domain Assessments

### Field measurements of variation in polar metabolites by time of day at the soil surface

evidence: supported. Targets: habitatmech:GOLD.245555f695.

The investigators sampled soil bordering Lemonade Creek in Yellowstone separately from the submerged biofilm. The field sampling design used four replicates at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50 and 19:25. The soil metabolomics samples came from the algal layer in the upper approximately 0.5 cm of bank soil. The team separated a pellet and supernatant from a suspension of each sample. The supplementary results report missing sunrise soil metabolomics data. In targeted analyses of soil supernatants, three metabolites had greater abundance at 19:25 than at 12:50. Three also had greater abundance at 19:25 than at 16:50. The table reports a separate count for each comparison. In untargeted analyses of soil pellets, 30 features had lower abundance and three had higher abundance at 19:25 than at 16:50. These are counts of mass spectrometric features.

## Findings

### F1: Adjacent soil samples show changes in polar metabolite abundance from dusk to darkness

minor / open / confirmed; issue key: lemonade-creek-runoff-bank-soil-diel.

The investigators sampled soil bordering Lemonade Creek in Yellowstone separately from the submerged biofilm. The field sampling design used four replicates at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50 and 19:25. The soil metabolomics samples came from the algal layer in the upper approximately 0.5 cm of bank soil. The team separated a pellet and supernatant from a suspension of each sample. The supplementary results report missing sunrise soil metabolomics data. In targeted analyses of soil supernatants, three metabolites had greater abundance at 19:25 than at 12:50. Three also had greater abundance at 19:25 than at 16:50. The table reports a separate count for each comparison. In untargeted analyses of soil pellets, 30 features had lower abundance and three had higher abundance at 19:25 than at 16:50. These are counts of mass spectrometric features.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparisons from the bank soil and preserve the analytical fraction, observed sampling times and direction of each comparison.

- Verify the soil sampling layer and four design times against Methods and the supplement.
- Verify the reported direction, fraction and counts in Table S5 rows 9, 10, 20 and 21.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/adjacent_soil.yaml; Native identity and source attestation | supports | The GOLD record denotes soil bordering a thermal spring runoff channel. The investigators sampled that soil separately from the submerged biofilm and nearby rock. |
| E2 | https://doi.org/10.1093/ismeco/ycae151; Methods on sampling of the separate creek and adjacent soil environments | supports | The investigators sampled soil bordering Lemonade Creek in Yellowstone separately from the submerged biofilm. The field sampling design used four replicates at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50 and 19:25. |
| E3 | https://doi.org/10.1093/ismeco/ycae151; Supplementary information, Soil metabolomics and untargeted and targeted metabolomic data | supports | The soil metabolomics samples came from the algal layer in the upper approximately 0.5 cm of bank soil. The team separated a pellet and supernatant from a suspension of each sample. The supplementary results report missing sunrise soil metabolomics data. |
| E4 | https://doi.org/10.1093/ismeco/ycae151; Supplemental Table 5, Targeted Soil rows 9–10, columns B–F | supports | In targeted analyses of soil supernatants, three metabolites had greater abundance at 19:25 than at 12:50. Three also had greater abundance at 19:25 than at 16:50. The table reports a separate count for each comparison. |
| E5 | https://doi.org/10.1093/ismeco/ycae151; Supplemental Table 5, Untargeted Soil rows 20–21, columns B–F | supports | In untargeted analyses of soil pellets, 30 features had lower abundance and three had higher abundance at 19:25 than at 16:50. These are counts of mass spectrometric features. |

## Limits And Additional Notes

- The field comparison spans a single sequence of daylight and darkness. Light, temperature and other covarying factors were uncontrolled.
- No sunrise soil metabolomics data were available. The design replication describes sample collection. The published table gives counts for each contrast and does not identify whether the two targeted comparisons share the same metabolites.
- A pellet and supernatant are operational sample fractions. The measurements describe relative abundance in surface material. They do not quantify production, exchange, absolute concentration or deeper soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T073311Z-lemonade-creek-runoff-bank-soil-diel
kind: record
repository: CultureBotAI/HabitatMech
title: Time of day and polar metabolites in the surface soil bordering Lemonade Creek
started_at: '2026-12-17T07:31:04.975397Z'
finished_at: '2026-12-17T07:33:11.422772Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the bank location, actual sampling layer, sampling times,
    missing sunrise observations and four soil rows against the article, supplementary
    methods and original workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface soil collected at early dusk and after dark at Lemonade Creek differed
  in the relative abundance of polar metabolites. The study compared field sampling
  times and reported separate measurements for the pellet and supernatant.
source:
  git_revision: dc8838b427aa23edbda76e09ea4b0b306a660efc
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/adjacent_soil.yaml
    sha256: 9445c1f89e3346d7b25086f00d45a7841d209d8d6f67bd6944f58e608bcdf250
    role: target
  - path: reviews/structured/20261216T141318Z-dragon-spring-bank-moisture/review.yaml
    sha256: bb0d67648751216946c0dc8851e2c12a77fba83629294eb018213f8681db3333
    role: context
targets:
- target_id: habitatmech:GOLD.245555f695
  label: thermal spring runoff channel adjacent soil
  path: data/habitats/aquatic/adjacent_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
scope:
  description: Polar metabolites measured in material collected from the algal surface
    layer of bank soil at Lemonade Creek, Yellowstone.
  selection: The GOLD record denotes soil bordering a thermal spring runoff channel.
    The investigators sampled that soil separately from the submerged biofilm and
    nearby rock.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.245555f695
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/adjacent_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD record denotes soil bordering a thermal spring runoff channel.
    The investigators sampled that soil separately from the submerged biofilm and
    nearby rock.
  snapshot_sha256: 9445c1f89e3346d7b25086f00d45a7841d209d8d6f67bd6944f58e608bcdf250
  accessed_at: '2026-12-17T07:33:11.422772Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/ismeco/ycae151
  locator: Methods on sampling of the separate creek and adjacent soil environments
  summary: The investigators sampled soil bordering Lemonade Creek in Yellowstone
    separately from the submerged biofilm. The field sampling design used four replicates
    at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50
    and 19:25.
  snapshot_sha256: 8bb69714e2d065d1034c9fe4e46bf3b699622eb5851fdb3b609707a7f74817c5
  accessed_at: '2026-12-17T07:33:11.422772Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/ismeco/ycae151
  locator: Supplementary information, Soil metabolomics and untargeted and targeted
    metabolomic data
  summary: The soil metabolomics samples came from the algal layer in the upper approximately
    0.5 cm of bank soil. The team separated a pellet and supernatant from a suspension
    of each sample. The supplementary results report missing sunrise soil metabolomics
    data.
  snapshot_sha256: 560a7747b8f7720f47d7281d21db4c0460b84f039b0092502aa2155fdadbe58d
  accessed_at: '2026-12-17T07:33:11.422772Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/ismeco/ycae151
  locator: Supplemental Table 5, Targeted Soil rows 9–10, columns B–F
  summary: In targeted analyses of soil supernatants, three metabolites had greater
    abundance at 19:25 than at 12:50. Three also had greater abundance at 19:25 than
    at 16:50. The table reports a separate count for each comparison.
  snapshot_sha256: 5855464519dc6e1d028ede9e7296d280eb5eb3efb4ce21c0f315126f459cf162
  accessed_at: '2026-12-17T07:33:11.422772Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/ismeco/ycae151
  locator: Supplemental Table 5, Untargeted Soil rows 20–21, columns B–F
  summary: In untargeted analyses of soil pellets, 30 features had lower abundance
    and three had higher abundance at 19:25 than at 16:50. These are counts of mass
    spectrometric features.
  snapshot_sha256: 5855464519dc6e1d028ede9e7296d280eb5eb3efb4ce21c0f315126f459cf162
  accessed_at: '2026-12-17T07:33:11.422772Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/lemonade-creek-runoff-bank-soil-diel/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/lemonade-creek-runoff-bank-soil-diel/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/lemonade-creek-runoff-bank-soil-diel/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field measurements of variation in polar metabolites by time of day at the
    soil surface
  outcome: supported
  summary: The investigators sampled soil bordering Lemonade Creek in Yellowstone
    separately from the submerged biofilm. The field sampling design used four replicates
    at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50
    and 19:25. The soil metabolomics samples came from the algal layer in the upper
    approximately 0.5 cm of bank soil. The team separated a pellet and supernatant
    from a suspension of each sample. The supplementary results report missing sunrise
    soil metabolomics data. In targeted analyses of soil supernatants, three metabolites
    had greater abundance at 19:25 than at 12:50. Three also had greater abundance
    at 19:25 than at 16:50. The table reports a separate count for each comparison.
    In untargeted analyses of soil pellets, 30 features had lower abundance and three
    had higher abundance at 19:25 than at 16:50. These are counts of mass spectrometric
    features.
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: lemonade-creek-runoff-bank-soil-diel
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Adjacent soil samples show changes in polar metabolite abundance from dusk
    to darkness
  description: The investigators sampled soil bordering Lemonade Creek in Yellowstone
    separately from the submerged biofilm. The field sampling design used four replicates
    at each time point. Midday, early dusk and darkness corresponded to 12:50, 16:50
    and 19:25. The soil metabolomics samples came from the algal layer in the upper
    approximately 0.5 cm of bank soil. The team separated a pellet and supernatant
    from a suspension of each sample. The supplementary results report missing sunrise
    soil metabolomics data. In targeted analyses of soil supernatants, three metabolites
    had greater abundance at 19:25 than at 12:50. Three also had greater abundance
    at 19:25 than at 16:50. The table reports a separate count for each comparison.
    In untargeted analyses of soil pellets, 30 features had lower abundance and three
    had higher abundance at 19:25 than at 16:50. These are counts of mass spectrometric
    features.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparisons from the bank soil and preserve the analytical
    fraction, observed sampling times and direction of each comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the soil sampling layer and four design times against Methods and the supplement.
  - Verify the reported direction, fraction and counts in Table S5 rows 9, 10, 20
    and 21.
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
limitations:
- The field comparison spans a single sequence of daylight and darkness. Light, temperature
  and other covarying factors were uncontrolled.
- No sunrise soil metabolomics data were available. The design replication describes
  sample collection. The published table gives counts for each contrast and does not
  identify whether the two targeted comparisons share the same metabolites.
- A pellet and supernatant are operational sample fractions. The measurements describe
  relative abundance in surface material. They do not quantify production, exchange,
  absolute concentration or deeper soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T141318Z-dragon-spring-bank-moisture
  relationship: The Dragon Spring transect measured soil moisture. At Lemonade Creek,
    repeated field samples document changes in metabolite abundance within the surface
    algal layer.
```
