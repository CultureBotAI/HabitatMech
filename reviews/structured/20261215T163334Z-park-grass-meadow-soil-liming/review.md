# Chalk management and measured soil pH in the Park Grass hay meadow

- Review: 20261215T163334Z-park-grass-meadow-soil-liming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T16:31:27.241715Z
- Finished UTC: 2026-12-15T16:33:34.137799Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On the fertilized Park Grass meadow plot 11/1, soil from subplot a under a pH-targeted chalk regime had higher measured pH than soil from subplot d. The original field study reported 6.25 and 3.74. A separate March 1984 pair in the same field experiment gave 6.6 and 3.5 when the surface mat was included.

## Scope And Provenance

Soil in one fertilized hay-meadow plot under two chalk-management histories.

Selection: Plot 11/1a and 11/1d at Rothamsted, sampled to 23 cm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:00005761 | The committed meadow soil record passed schema validation. |
| Proposed overlay | passed | True | ENVO:00005761 | The existing graph and proposed field graph passed overlay validation. |
| Projected record | passed | True | ENVO:00005761 | The projected meadow soil record passed strict validation. |
| Native projection | passed | True | ENVO:00005761 | The only changed record among 3,218 was meadow soil. The path map remained stable. |

## Scientific And Domain Assessments

### Soil of a managed hay meadow

identity: supported. Targets: ENVO:00005761.

Soil from the experimental meadow matches the ENVO meadow soil owner. Historical pasture use and the acid status of some subplots do not require a further soil identity assignment.

### Plot treatment and pH endpoints

graph: supported. Targets: ENVO:00005761.

Both subplots shared the mineral fertilizer treatment. Their chalk regimes differed before and after 1965. The original paper and e-RA give comparable topsoil measurements in the same field experiment. The historical comparison selects measurements with the surface mat included on both plots.

## Findings

### F1: Long-term chalk management and measured pH at Park Grass are absent from the meadow soil record

minor / open / confirmed; issue key: envo-00005761-park-grass-chalk-and-soil-ph.

Measurements in the fertilized 11/1 field plot distinguish the pH of the chalk-managed and comparison subplots at matched sampling depths.

## Recommended Actions And Acceptance Checks

### ACT1

Append the matched Park Grass field comparison to the meadow soil overlay.

- Confirm the comparable e-RA material fields, plotted treatments and original pH values, depths and dates.
- Confirm that only the selected owner acquires the new graph and event and that the existing drought graph reproduces identically.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/meadow_soil.yaml; ENVO:00005761, source attestations and existing graph | supports | Two GOLD paths and PREGO attest meadow soil. One GOLD path has one organism assertion and PREGO reports 232 taxa. The existing drought and carbon graph addresses a different experiment. |
| E2 | reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml; Existing scientific assessment of the farm and meadow graph application | context_only | The prior assessment evaluated the meadow drought and tracer graph. The Park Grass pH measurement adds a separate field comparison. |
| E3 | https://www.jstor.org/stable/4181278; Dodd et al. (1994), abstract and field Methods, pp. 321–322 | supports | The authors identify Park Grass at Rothamsted as a long-established hay meadow. By the study period, its herbage was cut for hay. This source establishes the setting for the soil samples. |
| E4 | https://doi.org/10.1016/S0146-6380(98)00188-0; Van Bergen et al. (1998), Sample description and Table 1, p. 1780 | supports | A 2 cm auger sampled soil to 23 cm in May 1995 and May 1996. Soil pH was measured in water at a 1:2.5 soil-to-water ratio. Table 1 reports one pH per subplot: 6.25 for 11/1a and 3.74 for 11/1d under the same mineral fertilizer regime, including 144 kg N per hectare annually as ammonium sulphate. |
| E5 | https://doi.org/10.23637/rpg5-PGsoilpH-1876-2023-01; Poulton, Perryman and Glendining (2025), Park Grass Soil pH 1876–2023, soil_pH_data and liming_factor_data | supports | The March 1984 pH_soil_including_mat values are 6.6 on 11-1a and 3.5 on 11-1d. Both have the N3+PKNaMg treatment. On 11-1d the main pH_soil field is 3.4 with the surface mat excluded. The 1:2.5 water suspension was measured for this field dataset. |
| E6 | https://doi.org/10.1016/S0146-6380(98)00188-0; Van Bergen et al. (1998), Table 2, p. 1781, 1984 column | supports | The historical 1984 series reports 6.6 and 3.5 for the same subplots. These coincide with the mat-included archive fields. The May 1995/96 Table 1 measurements form a separate observation. |
| E7 | https://www.era.rothamsted.ac.uk/metadata/rpg5/LimeTreats-02.pdf; Rothamsted Park Grass liming schedule, 1903–64 treatment history and 1965-onward plot table for 11/1 | supports | In the scheme introduced in 1965, ground chalk was applied to subplot a as required to target pH 7 and omitted from subplot d. The South and North halves also had different lime histories during the previous scheme. |

## Limits And Additional Notes

- One subplot per chalk regime within a single fertilized plot, with antecedent differences in liming. The measured contrast describes those subplots and cannot estimate a replicated effect of a single application.
- The May 1995/96 article values have no year-specific split; February 1995 archive measurements are a different sampling event. The field comparison measures soil pH and provides no estimate for vegetation diversity or soil carbon.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T163334Z-park-grass-meadow-soil-liming
kind: record
repository: CultureBotAI/HabitatMech
title: Chalk management and measured soil pH in the Park Grass hay meadow
started_at: '2026-12-15T16:31:27.241715Z'
finished_at: '2026-12-15T16:33:34.137799Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read original Tables 1 and 2, matched the source
    rows by subplot, month and inclusion of the surface mat, and examined the recorded
    chalk applications. A separate reader checked the treatment scheme, dates, soil
    preparation and printed plot values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On the fertilized Park Grass meadow plot 11/1, soil from subplot a under
  a pH-targeted chalk regime had higher measured pH than soil from subplot d. The
  original field study reported 6.25 and 3.74. A separate March 1984 pair in the same
  field experiment gave 6.6 and 3.5 when the surface mat was included.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/meadow_soil.yaml
    sha256: 51302430275aa8e2c38115aa250338ddf8bd4569425ba61af487e8b24388f287
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 1594df62b9ef53897a67759d3910305b57c39165733cbf6551859f1337a0458f
    role: context
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: 894f30ec5c482eafb476200afcdb330353b70b2fbe81caa8f480f5e5868a846e
    role: target
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: e8d0d1d15a642655d92d80da0533cf4c7badcd5ecb6617696731fb7a80eeb5c7
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
    sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005761
  label: meadow soil
  path: data/habitats/terrestrial/meadow_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative causal graph overlay
scope:
  description: Soil in one fertilized hay-meadow plot under two chalk-management histories.
  selection: Plot 11/1a and 11/1d at Rothamsted, sampled to 23 cm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005761
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/meadow_soil.yaml
  locator: ENVO:00005761, source attestations and existing graph
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: Two GOLD paths and PREGO attest meadow soil. One GOLD path has one organism
    assertion and PREGO reports 232 taxa. The existing drought and carbon graph addresses
    a different experiment.
  snapshot_sha256: 894f30ec5c482eafb476200afcdb330353b70b2fbe81caa8f480f5e5868a846e
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
  locator: Existing scientific assessment of the farm and meadow graph application
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: context_only
  summary: The prior assessment evaluated the meadow drought and tracer graph. The
    Park Grass pH measurement adds a separate field comparison.
  snapshot_sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
- evidence_id: E3
  kind: primary_source
  reference: https://www.jstor.org/stable/4181278
  locator: Dodd et al. (1994), abstract and field Methods, pp. 321–322
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: The authors identify Park Grass at Rothamsted as a long-established hay
    meadow. By the study period, its herbage was cut for hay. This source establishes
    the setting for the soil samples.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0146-6380(98)00188-0
  locator: Van Bergen et al. (1998), Sample description and Table 1, p. 1780
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: 'A 2 cm auger sampled soil to 23 cm in May 1995 and May 1996. Soil pH was
    measured in water at a 1:2.5 soil-to-water ratio. Table 1 reports one pH per subplot:
    6.25 for 11/1a and 3.74 for 11/1d under the same mineral fertilizer regime, including
    144 kg N per hectare annually as ammonium sulphate.'
  snapshot_sha256: 1728fb5aa5e42c794c954b50a49c9703a1d8a33bdf0cf43c09cc428e10f63d75
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.23637/rpg5-PGsoilpH-1876-2023-01
  locator: Poulton, Perryman and Glendining (2025), Park Grass Soil pH 1876–2023,
    soil_pH_data and liming_factor_data
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: The March 1984 pH_soil_including_mat values are 6.6 on 11-1a and 3.5 on
    11-1d. Both have the N3+PKNaMg treatment. On 11-1d the main pH_soil field is 3.4
    with the surface mat excluded. The 1:2.5 water suspension was measured for this
    field dataset.
  snapshot_sha256: 821482000f8dc0550685f0b92f766ea35e7ce7f93ad0951b616e75841a1c47c8
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/S0146-6380(98)00188-0
  locator: Van Bergen et al. (1998), Table 2, p. 1781, 1984 column
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: The historical 1984 series reports 6.6 and 3.5 for the same subplots. These
    coincide with the mat-included archive fields. The May 1995/96 Table 1 measurements
    form a separate observation.
  snapshot_sha256: 1728fb5aa5e42c794c954b50a49c9703a1d8a33bdf0cf43c09cc428e10f63d75
- evidence_id: E7
  kind: primary_source
  reference: https://www.era.rothamsted.ac.uk/metadata/rpg5/LimeTreats-02.pdf
  locator: Rothamsted Park Grass liming schedule, 1903–64 treatment history and 1965-onward
    plot table for 11/1
  accessed_at: '2026-12-15T16:33:34.137799Z'
  support: supports
  summary: In the scheme introduced in 1965, ground chalk was applied to subplot a
    as required to target pH 7 and omitted from subplot d. The South and North halves
    also had different lime histories during the previous scheme.
  snapshot_sha256: 4b7936b25639d5e8a887c8fc4be4c805a525529c0093731d64ac8dbbdd4782b7
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/meadow_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The committed meadow soil record passed schema validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/parkgrass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The existing graph and proposed field graph passed overlay validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/parkgrass/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The projected meadow soil record passed strict validation.
- check_id: C4
  name: Native projection
  command: python .temp/parkgrass/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The only changed record among 3,218 was meadow soil. The path map remained
    stable.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil of a managed hay meadow
  outcome: supported
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Soil from the experimental meadow matches the ENVO meadow soil owner. Historical
    pasture use and the acid status of some subplots do not require a further soil
    identity assignment.
- assessment_id: A2
  area: graph
  topic: Plot treatment and pH endpoints
  outcome: supported
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: Both subplots shared the mineral fertilizer treatment. Their chalk regimes
    differed before and after 1965. The original paper and e-RA give comparable topsoil
    measurements in the same field experiment. The historical comparison selects measurements
    with the surface mat included on both plots.
findings:
- finding_id: F1
  issue_key: envo-00005761-park-grass-chalk-and-soil-ph
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Long-term chalk management and measured pH at Park Grass are absent from
    the meadow soil record
  description: Measurements in the fertilized 11/1 field plot distinguish the pH of
    the chalk-managed and comparison subplots at matched sampling depths.
  target_ids:
  - ENVO:00005761
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: ACT1
  description: Append the matched Park Grass field comparison to the meadow soil overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005761
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Confirm the comparable e-RA material fields, plotted treatments and original pH
    values, depths and dates.
  - Confirm that only the selected owner acquires the new graph and event and that
    the existing drought graph reproduces identically.
limitations:
- One subplot per chalk regime within a single fertilized plot, with antecedent differences
  in liming. The measured contrast describes those subplots and cannot estimate a
  replicated effect of a single application.
- The May 1995/96 article values have no year-specific split; February 1995 archive
  measurements are a different sampling event. The field comparison measures soil
  pH and provides no estimate for vegetation diversity or soil carbon.
```
