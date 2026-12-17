# Review bulk-soil carbon fractions in the Songpan nitrogen-addition experiment

- Review: 20261217T035950Z-songpan-shrubland-bulk-soil-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:56:53.742498Z
- Finished UTC: 2026-12-17T03:59:50.046851Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After nitrogen addition to shrubland plots in Songpan County, organic carbon concentrations increased in the isolated heavy fraction. At the highest addition, the bulk soil contained more organic carbon overall and less carbon in its free light fraction.

## Scope And Provenance

Assess two measured carbon fractions in the non-adhering mineral soil of experimentally fertilized alpine shrubland plots.

Selection: The GOLD path records bulk soil in shrubland. In Songpan County on the eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine shrubland dominated by Sibiraea angustata and separated the soil that did not adhere to roots. This experiment contributes a field nitrogen treatment and two measured carbon fractions in that compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6177d6cb562178bac79cc1891b9382dedf90bb78.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7de4a8838 | data/habitats/terrestrial/bulk_soil__10935218.yaml | generated | shrubland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |

## Scientific And Domain Assessments

### Whole-soil carbon and heavy- and free-light-fraction carbon in field-treated shrubland bulk soil

evidence: supported. Targets: habitatmech:GOLD.e7de4a8838.

In May 2012 the researchers started a randomized field experiment in three blocks. Each block contained one 5 × 5 m plot per treatment, receiving 0, 50 or 100 kg N/ha/year. The control received the same amount of water. In July 2017 the researchers removed the organic horizon and collected five cores through the upper 15 cm of mineral soil per plot. They separated soil adhering to living shrub roots from the remaining bulk soil. The three plot averages per treatment were the units of analysis. The nine plot entries in the investigator archive, DATASET 1, cells G4:G12, give mean bulk-soil organic carbon concentrations of 77.40 ± 0.80, 90.82 ± 5.22 and 103.59 ± 2.40 g C/kg dry bulk soil under 0, 50 and 100 kg N/ha/year, respectively (mean ± SE across three plots). The high treatment exceeded the control by 34% (Figure 1 and Results, P = 0.04). In Table 1, carbon concentrations in the isolated heavy fraction of bulk soil were 74.99 ± 4.13, 93.11 ± 1.21 and 102.19 ± 2.93 g C/kg dry heavy fraction under 0, 50 and 100 kg N/ha/year, respectively (means ± SE, three plots per treatment). Each treatment had a different Tukey letter at P &lt; 0.05. The authors separated this denser material at 1.8 g/cm³. The three means and standard errors can also be calculated from cells D46:D54 in DATASET 1. Table 1 reports 16.67 ± 0.57, 17.07 ± 1.03 and 14.34 ± 0.12 g free-light-fraction C/kg dry bulk soil under the control, lower and higher nitrogen additions, respectively (means ± SE, three plots per treatment). The highest addition had a lower value than either other treatment. The control and lower addition shared a Tukey group at P &lt; 0.05. The density separation defines the fractions operationally. Concentration within an isolated fraction, its share of total soil carbon and its carbon content per unit dry soil are distinct quantities. Scaling to kg C/m² required assumptions about the soil volume influenced by roots. This study did not measure a carbon residence time or an annual sequestration rate. It does not establish that enzyme activity mediated these fraction differences. For heavy-fraction carbon per kilogram of bulk soil, the published control, low and high additions give 62.10, 75.06 and 89.66 g/kg. Their archived plot rows in F46:F54 instead average 65.58, 80.85 and 89.37 g/kg. The graph uses the independently reproducible concentration in the isolated heavy fraction.

## Findings

### F1: Field nitrogen responses of bulk-soil organic carbon fractions are missing

minor / open / confirmed; issue key: songpan-shrubland-bulk-soil-carbon.

The GOLD path records bulk soil in shrubland. In Songpan County on the eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine shrubland dominated by Sibiraea angustata and separated the soil that did not adhere to roots. This experiment contributes a field nitrogen treatment and two measured carbon fractions in that compartment. The native soil identity and both prior studies are preserved. The earlier laboratory rewetting finding is resolved. The separate Barton Road finding remains open in its saved scientific review, with its randomized sagebrush-removal study present in the source. Its total soil carbon endpoint included carbonates; neither earlier graph tests nitrogen addition in isolated bulk-soil organic carbon fractions.

## Recommended Actions And Acceptance Checks

### ACT1

Add whole-soil organic carbon, isolated heavy-fraction carbon concentration and free-light-fraction carbon per unit bulk soil under field nitrogen addition to the Songpan shrubland bulk soil example. Zhu et al. (2020), Table 1, DOI:10.1111/1365-2745.13417.

- Preserve both prior graphs, inherited definitions, parents, record evidence, and existing events.
- Check the three field treatment levels, operationally separated bulk compartment and five cores per plot.
- Check the original Table 1 denominators, SE and pairwise groups, and distinguish the modeled unit-area stocks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.e7de4a8838; Frozen shrubland bulk soil record, source path, definition and existing field and laboratory studies. | supports | The GOLD path records bulk soil in shrubland. In Songpan County on the eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine shrubland dominated by Sibiraea angustata and separated the soil that did not adhere to roots. This experiment contributes a field nitrogen treatment and two measured carbon fractions in that compartment. |
| E2 | https://doi.org/10.1111/1365-2745.13417; Original Table 1 bulk soil rows and Methods sections 2.1–2.3 and 2.6. | supports | In May 2012 the researchers started a randomized field experiment in three blocks. Each block contained one 5 × 5 m plot per treatment, receiving 0, 50 or 100 kg N/ha/year. The control received the same amount of water. In July 2017 the researchers removed the organic horizon and collected five cores through the upper 15 cm of mineral soil per plot. They separated soil adhering to living shrub roots from the remaining bulk soil. The three plot averages per treatment were the units of analysis. The nine plot entries in the investigator archive, DATASET 1, cells G4:G12, give mean bulk-soil organic carbon concentrations of 77.40 ± 0.80, 90.82 ± 5.22 and 103.59 ± 2.40 g C/kg dry bulk soil under 0, 50 and 100 kg N/ha/year, respectively (mean ± SE across three plots). The high treatment exceeded the control by 34% (Figure 1 and Results, P = 0.04). In Table 1, carbon concentrations in the isolated heavy fraction of bulk soil were 74.99 ± 4.13, 93.11 ± 1.21 and 102.19 ± 2.93 g C/kg dry heavy fraction under 0, 50 and 100 kg N/ha/year, respectively (means ± SE, three plots per treatment). Each treatment had a different Tukey letter at P &lt; 0.05. The authors separated this denser material at 1.8 g/cm³. The three means and standard errors can also be calculated from cells D46:D54 in DATASET 1. Table 1 reports 16.67 ± 0.57, 17.07 ± 1.03 and 14.34 ± 0.12 g free-light-fraction C/kg dry bulk soil under the control, lower and higher nitrogen additions, respectively (means ± SE, three plots per treatment). The highest addition had a lower value than either other treatment. The control and lower addition shared a Tukey group at P &lt; 0.05. |
| E3 | https://doi.org/10.5061/dryad.63xsj3v0h; Investigator archive DATASET_1, soil carbon concentration and density fractions. Independently checked against the published endpoints. | supports | Nine separate bulk-soil plot rows reproduce the published carbon concentration per kilogram of isolated heavy fraction and the published free-light-fraction carbon per kilogram of bulk soil, with their standard errors. Whole-soil plot means in G4:G12 reproduce the published 34% high-nitrogen contrast. For heavy-fraction carbon per kilogram of bulk soil, the published control, low and high additions give 62.10, 75.06 and 89.66 g/kg. Their archived plot rows in F46:F54 instead average 65.58, 80.85 and 89.37 g/kg. The graph uses the independently reproducible concentration in the isolated heavy fraction. |
| E4 | habitatmech:GOLD.e7de4a8838; Previous scientific review and independently placed shrub-removal graph. | supports | The native soil identity and both prior studies are preserved. The earlier laboratory rewetting finding is resolved. The separate Barton Road finding remains open in its saved scientific review, with its randomized sagebrush-removal study present in the source. Its total soil carbon endpoint included carbonates; neither earlier graph tests nitrogen addition in isolated bulk-soil organic carbon fractions. |

## Limits And Additional Notes

- The density separation defines the fractions operationally. Concentration within an isolated fraction, its share of total soil carbon and its carbon content per unit dry soil are distinct quantities. Scaling to kg C/m² required assumptions about the soil volume influenced by roots. This study did not measure a carbon residence time or an annual sequestration rate. It does not establish that enzyme activity mediated these fraction differences. For heavy-fraction carbon per kilogram of bulk soil, the published control, low and high additions give 62.10, 75.06 and 89.66 g/kg. Their archived plot rows in F46:F54 instead average 65.58, 80.85 and 89.37 g/kg. The graph uses the independently reproducible concentration in the isolated heavy fraction.
- The native soil identity and both prior studies are preserved. The earlier laboratory rewetting finding is resolved. The separate Barton Road finding remains open in its saved scientific review, with its randomized sagebrush-removal study present in the source. Its total soil carbon endpoint included carbonates; neither earlier graph tests nitrogen addition in isolated bulk-soil organic carbon fractions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T035950Z-songpan-shrubland-bulk-soil-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Review bulk-soil carbon fractions in the Songpan nitrogen-addition experiment
started_at: '2026-12-17T03:56:53.742498Z'
finished_at: '2026-12-17T03:59:50.046851Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original published table, public investigator
    archive and assessment of the treatment units against an independent reading of
    the original study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After nitrogen addition to shrubland plots in Songpan County, organic carbon
  concentrations increased in the isolated heavy fraction. At the highest addition,
  the bulk soil contained more organic carbon overall and less carbon in its free
  light fraction.
source:
  git_revision: 6177d6cb562178bac79cc1891b9382dedf90bb78
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/bulk_soil__10935218.yaml
    sha256: 0f5c64917fe75a7880483a7b03d3ca442fc92619691e00bde4c6c590a8770e39
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261216T092518Z-barton-road-shrubland-bulk-carbon/review.yaml
    sha256: 5bba83bbc4e72e88b0c23c85859a679934961f97815924ec0b1daed6585e3a42
    role: context
targets:
- target_id: habitatmech:GOLD.e7de4a8838
  label: shrubland bulk soil
  path: data/habitats/terrestrial/bulk_soil__10935218.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
scope:
  description: Assess two measured carbon fractions in the non-adhering mineral soil
    of experimentally fertilized alpine shrubland plots.
  selection: The GOLD path records bulk soil in shrubland. In Songpan County on the
    eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine shrubland
    dominated by Sibiraea angustata and separated the soil that did not adhere to
    roots. This experiment contributes a field nitrogen treatment and two measured
    carbon fractions in that compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7de4a8838
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.e7de4a8838
  locator: Frozen shrubland bulk soil record, source path, definition and existing
    field and laboratory studies.
  summary: The GOLD path records bulk soil in shrubland. In Songpan County on the
    eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine shrubland
    dominated by Sibiraea angustata and separated the soil that did not adhere to
    roots. This experiment contributes a field nitrogen treatment and two measured
    carbon fractions in that compartment.
  snapshot_sha256: 0f5c64917fe75a7880483a7b03d3ca442fc92619691e00bde4c6c590a8770e39
  accessed_at: '2026-12-17T03:59:50.046851Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2745.13417
  locator: Original Table 1 bulk soil rows and Methods sections 2.1–2.3 and 2.6.
  summary: In May 2012 the researchers started a randomized field experiment in three
    blocks. Each block contained one 5 × 5 m plot per treatment, receiving 0, 50 or
    100 kg N/ha/year. The control received the same amount of water. In July 2017
    the researchers removed the organic horizon and collected five cores through the
    upper 15 cm of mineral soil per plot. They separated soil adhering to living shrub
    roots from the remaining bulk soil. The three plot averages per treatment were
    the units of analysis. The nine plot entries in the investigator archive, DATASET
    1, cells G4:G12, give mean bulk-soil organic carbon concentrations of 77.40 ±
    0.80, 90.82 ± 5.22 and 103.59 ± 2.40 g C/kg dry bulk soil under 0, 50 and 100
    kg N/ha/year, respectively (mean ± SE across three plots). The high treatment
    exceeded the control by 34% (Figure 1 and Results, P = 0.04). In Table 1, carbon
    concentrations in the isolated heavy fraction of bulk soil were 74.99 ± 4.13,
    93.11 ± 1.21 and 102.19 ± 2.93 g C/kg dry heavy fraction under 0, 50 and 100 kg
    N/ha/year, respectively (means ± SE, three plots per treatment). Each treatment
    had a different Tukey letter at P < 0.05. The authors separated this denser material
    at 1.8 g/cm³. The three means and standard errors can also be calculated from
    cells D46:D54 in DATASET 1. Table 1 reports 16.67 ± 0.57, 17.07 ± 1.03 and 14.34
    ± 0.12 g free-light-fraction C/kg dry bulk soil under the control, lower and higher
    nitrogen additions, respectively (means ± SE, three plots per treatment). The
    highest addition had a lower value than either other treatment. The control and
    lower addition shared a Tukey group at P < 0.05.
  snapshot_sha256: 25c2f5556313772a4fa8f262ea97f32a460bec22f931b7a9a5639d50253b46b1
  accessed_at: '2026-12-17T03:59:50.046851Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.63xsj3v0h
  locator: Investigator archive DATASET_1, soil carbon concentration and density fractions.
    Independently checked against the published endpoints.
  summary: Nine separate bulk-soil plot rows reproduce the published carbon concentration
    per kilogram of isolated heavy fraction and the published free-light-fraction
    carbon per kilogram of bulk soil, with their standard errors. Whole-soil plot
    means in G4:G12 reproduce the published 34% high-nitrogen contrast. For heavy-fraction
    carbon per kilogram of bulk soil, the published control, low and high additions
    give 62.10, 75.06 and 89.66 g/kg. Their archived plot rows in F46:F54 instead
    average 65.58, 80.85 and 89.37 g/kg. The graph uses the independently reproducible
    concentration in the isolated heavy fraction.
  snapshot_sha256: 1d3c9fa752bce4732e9468236200e4bd77410d25564fcaa1c85b8ef863c15b47
  accessed_at: '2026-12-17T03:59:50.046851Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: habitatmech:GOLD.e7de4a8838
  locator: Previous scientific review and independently placed shrub-removal graph.
  summary: The native soil identity and both prior studies are preserved. The earlier
    laboratory rewetting finding is resolved. The separate Barton Road finding remains
    open in its saved scientific review, with its randomized sagebrush-removal study
    present in the source. Its total soil carbon endpoint included carbonates; neither
    earlier graph tests nitrogen addition in isolated bulk-soil organic carbon fractions.
  snapshot_sha256: 5bba83bbc4e72e88b0c23c85859a679934961f97815924ec0b1daed6585e3a42
  accessed_at: '2026-12-17T03:59:50.046851Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__10935218.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/songpan-shrubland-bulk-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/songpan-shrubland-bulk-soil-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/songpan-shrubland-bulk-soil-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Whole-soil carbon and heavy- and free-light-fraction carbon in field-treated
    shrubland bulk soil
  outcome: supported
  summary: In May 2012 the researchers started a randomized field experiment in three
    blocks. Each block contained one 5 × 5 m plot per treatment, receiving 0, 50 or
    100 kg N/ha/year. The control received the same amount of water. In July 2017
    the researchers removed the organic horizon and collected five cores through the
    upper 15 cm of mineral soil per plot. They separated soil adhering to living shrub
    roots from the remaining bulk soil. The three plot averages per treatment were
    the units of analysis. The nine plot entries in the investigator archive, DATASET
    1, cells G4:G12, give mean bulk-soil organic carbon concentrations of 77.40 ±
    0.80, 90.82 ± 5.22 and 103.59 ± 2.40 g C/kg dry bulk soil under 0, 50 and 100
    kg N/ha/year, respectively (mean ± SE across three plots). The high treatment
    exceeded the control by 34% (Figure 1 and Results, P = 0.04). In Table 1, carbon
    concentrations in the isolated heavy fraction of bulk soil were 74.99 ± 4.13,
    93.11 ± 1.21 and 102.19 ± 2.93 g C/kg dry heavy fraction under 0, 50 and 100 kg
    N/ha/year, respectively (means ± SE, three plots per treatment). Each treatment
    had a different Tukey letter at P < 0.05. The authors separated this denser material
    at 1.8 g/cm³. The three means and standard errors can also be calculated from
    cells D46:D54 in DATASET 1. Table 1 reports 16.67 ± 0.57, 17.07 ± 1.03 and 14.34
    ± 0.12 g free-light-fraction C/kg dry bulk soil under the control, lower and higher
    nitrogen additions, respectively (means ± SE, three plots per treatment). The
    highest addition had a lower value than either other treatment. The control and
    lower addition shared a Tukey group at P < 0.05. The density separation defines
    the fractions operationally. Concentration within an isolated fraction, its share
    of total soil carbon and its carbon content per unit dry soil are distinct quantities.
    Scaling to kg C/m² required assumptions about the soil volume influenced by roots.
    This study did not measure a carbon residence time or an annual sequestration
    rate. It does not establish that enzyme activity mediated these fraction differences.
    For heavy-fraction carbon per kilogram of bulk soil, the published control, low
    and high additions give 62.10, 75.06 and 89.66 g/kg. Their archived plot rows
    in F46:F54 instead average 65.58, 80.85 and 89.37 g/kg. The graph uses the independently
    reproducible concentration in the isolated heavy fraction.
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: songpan-shrubland-bulk-soil-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field nitrogen responses of bulk-soil organic carbon fractions are missing
  description: The GOLD path records bulk soil in shrubland. In Songpan County on
    the eastern Tibetan Plateau, the authors sampled mineral topsoil in an alpine
    shrubland dominated by Sibiraea angustata and separated the soil that did not
    adhere to roots. This experiment contributes a field nitrogen treatment and two
    measured carbon fractions in that compartment. The native soil identity and both
    prior studies are preserved. The earlier laboratory rewetting finding is resolved.
    The separate Barton Road finding remains open in its saved scientific review,
    with its randomized sagebrush-removal study present in the source. Its total soil
    carbon endpoint included carbonates; neither earlier graph tests nitrogen addition
    in isolated bulk-soil organic carbon fractions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add whole-soil organic carbon, isolated heavy-fraction carbon concentration
    and free-light-fraction carbon per unit bulk soil under field nitrogen addition
    to the Songpan shrubland bulk soil example. Zhu et al. (2020), Table 1, DOI:10.1111/1365-2745.13417.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both prior graphs, inherited definitions, parents, record evidence, and
    existing events.
  - Check the three field treatment levels, operationally separated bulk compartment
    and five cores per plot.
  - Check the original Table 1 denominators, SE and pairwise groups, and distinguish
    the modeled unit-area stocks.
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
limitations:
- The density separation defines the fractions operationally. Concentration within
  an isolated fraction, its share of total soil carbon and its carbon content per
  unit dry soil are distinct quantities. Scaling to kg C/m² required assumptions about
  the soil volume influenced by roots. This study did not measure a carbon residence
  time or an annual sequestration rate. It does not establish that enzyme activity
  mediated these fraction differences. For heavy-fraction carbon per kilogram of bulk
  soil, the published control, low and high additions give 62.10, 75.06 and 89.66
  g/kg. Their archived plot rows in F46:F54 instead average 65.58, 80.85 and 89.37
  g/kg. The graph uses the independently reproducible concentration in the isolated
  heavy fraction.
- The native soil identity and both prior studies are preserved. The earlier laboratory
  rewetting finding is resolved. The separate Barton Road finding remains open in
  its saved scientific review, with its randomized sagebrush-removal study present
  in the source. Its total soil carbon endpoint included carbonates; neither earlier
  graph tests nitrogen addition in isolated bulk-soil organic carbon fractions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T092518Z-barton-road-shrubland-bulk-carbon
  relationship: The native soil identity and both prior studies are preserved. The
    earlier laboratory rewetting finding is resolved. The separate Barton Road finding
    remains open in its saved scientific review, with its randomized sagebrush-removal
    study present in the source. Its total soil carbon endpoint included carbonates;
    neither earlier graph tests nitrogen addition in isolated bulk-soil organic carbon
    fractions.
```
