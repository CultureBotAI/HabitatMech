# Tillage and phosphorus export from clay cropland at Kotkanoja

- Review: 20261219T083459Z-kotkanoja-clay-cropland-tillage-and-phosphorus-discharge
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T08:33:01.633588Z
- Finished UTC: 2026-12-19T08:34:59.220363Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nine years of direct drilling without autumn plowing decreased cumulative particulate and total phosphorus loss from Finnish cereal plots and increased dissolved reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained more soil-test phosphorus in the fourth year.

## Scope And Provenance

Tillage, soil phosphorus stratification, surface runoff and subsurface drainage from a Finnish cereal field.

Selection: The GOLD path describes agricultural land on clay soil and reports 11 organism assertions. The four Finnish plots are an independent example of cultivated clay soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b0db95c104d9aa5c7b77c0ab28426b462439916.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9f684e44fb | data/habitats/terrestrial/agricultural_land__d3a12788.yaml | generated | clay-soil agricultural land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |

## Scientific And Domain Assessments

### Tillage and phosphorus export from clay cropland at Kotkanoja

evidence: supported. Targets: habitatmech:GOLD.9f684e44fb.

Nine years of direct drilling without autumn plowing decreased cumulative particulate and total phosphorus loss from Finnish cereal plots and increased dissolved reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained more soil-test phosphorus in the fourth year.

## Findings

### F1: Clay cropland has a measured tillage response with opposite changes in dissolved and particulate phosphorus

minor / open / confirmed; issue key: kotkanoja-clay-cropland-tillage-and-phosphorus-discharge.

Nine years of direct drilling without autumn plowing decreased cumulative particulate and total phosphorus loss from Finnish cereal plots and increased dissolved reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained more soil-test phosphorus in the fourth year.

## Recommended Actions And Acceptance Checks

### ACT1

Add the soil phosphorus and drainage measurements from the nine-year Kotkanoja comparison.

- Distinguish particulate, dissolved reactive and total phosphorus and the two water pathways.
- Verify topsoil texture, plot-level replication and the separate soil-test P depth measurement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__d3a12788.yaml; Native identity and source attestation | supports | The GOLD path describes agricultural land on clay soil and reports 11 organism assertions. The four Finnish plots are an independent example of cultivated clay soil. |
| E2 | https://doi.org/10.2134/jeq2018.06.0242; Study Site and Figure 1 | supports | The 2 ha cereal field at Jokioinen had about 50–60% clay in its surface soil. Four separately drained plots measured 0.5 ha each. |
| E3 | https://doi.org/10.2134/jeq2018.06.0242; Management, Figure 1, and Water Sampling and Analyses | supports | After six annual cycles of common management, two plots continued with direct drilling and two received autumn plowing to 20 cm. Each plot had separate surface runoff and subsurface drainage measurements through nine crop years. The two plot pairs had different tillage histories before the common period. |
| E4 | https://doi.org/10.2134/jeq2018.06.0242; Discussion, phosphorus stratification, report of Supplemental Figure S5 | supports | In 2012, the fourth treatment year, the upper 2.5 cm of the no-till plots had about three times the soil-test phosphorus concentration in the same layer of the plowed plots. This soil measurement is distinct from the exported phosphorus loads. |
| E5 | https://doi.org/10.2134/jeq2018.06.0242; Results, Treatment Period: Dissolved Reactive Phosphorus Concentrations and Losses, Figure 3 | supports | Across the nine years, direct-drilled versus plowed plots lost 2.2 versus 0.5 kg dissolved reactive P per hectare in surface runoff and 2.1 versus 0.9 in subsurface drainage. The combined losses were 4.3 versus 1.4 kg P per hectare. |
| E6 | https://doi.org/10.2134/jeq2018.06.0242; Water Sampling and Analyses and Results, Treatment Period: Particulate and Total Phosphorus, Figure 4 | supports | The nine-year particulate P loss through both routes was 5.6 kg P per hectare under direct drilling and 12.3 under plowing. The authors calculated particulate P as total P minus dissolved reactive P. |
| E7 | https://doi.org/10.2134/jeq2018.06.0242; Results, Treatment Period: Particulate and Total Phosphorus, Figure 5 | supports | Combined nine-year total P losses were 10.0 versus 13.7 kg P per hectare under direct drilling and plowing. The surface component was higher under direct drilling (3.9 versus 2.7), while the subsurface component was lower (6.1 versus 11.1). The rounded components and totals are reported separately. |
| E8 | https://doi.org/10.5061/dryad.5bd4fs3; Depositor abstract and usage notes for the quarterly series | supports | The deposit describes the two plots per management, the six-year common period and the nine years of surface and drainflow losses. |

## Limits And Additional Notes

- No-till plots B and D and plowed plots A and C form two fixed field replicates per treatment. Repeated drainage samples measure the same plots.
- The soil profile and the three exported phosphorus measures are different endpoints. The study did not measure a downstream algal response or the bioavailable fraction of particulate phosphorus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T083459Z-kotkanoja-clay-cropland-tillage-and-phosphorus-discharge
kind: record
repository: CultureBotAI/HabitatMech
title: Tillage and phosphorus export from clay cropland at Kotkanoja
started_at: '2026-12-19T08:33:01.633588Z'
finished_at: '2026-12-19T08:34:59.220363Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the author-hosted article and checked plot allocation,
    soil texture, cumulative loads, measured compartments and independent replication
    against the publisher full text and Dryad deposit description.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nine years of direct drilling without autumn plowing decreased cumulative
  particulate and total phosphorus loss from Finnish cereal plots and increased dissolved
  reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained more soil-test
  phosphorus in the fourth year.
source:
  git_revision: 4b0db95c104d9aa5c7b77c0ab28426b462439916
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    sha256: a640cc11e53f6939f86a00601a58a01a02620207b9ef8f6c0ae8c016c57e8d70
    role: context
  - path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
    sha256: fea8ba2ebf1e18fe2da6f0a6e2ff0d5fdf3b776a2346b8a927172f2f397942b7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T120413Z-hermitage-clay-soil-agricultural-land/review.yaml
    sha256: faec0271b5608f38e1036bd02b15f9d1741d3decb23282fd3b2182c1bb111e00
    role: context
targets:
- target_id: habitatmech:GOLD.9f684e44fb
  label: clay-soil agricultural land
  path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
scope:
  description: Tillage, soil phosphorus stratification, surface runoff and subsurface
    drainage from a Finnish cereal field.
  selection: The GOLD path describes agricultural land on clay soil and reports 11
    organism assertions. The four Finnish plots are an independent example of cultivated
    clay soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9f684e44fb
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  locator: Native identity and source attestation
  summary: The GOLD path describes agricultural land on clay soil and reports 11 organism
    assertions. The four Finnish plots are an independent example of cultivated clay
    soil.
  snapshot_sha256: fea8ba2ebf1e18fe2da6f0a6e2ff0d5fdf3b776a2346b8a927172f2f397942b7
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: Study Site and Figure 1
  summary: The 2 ha cereal field at Jokioinen had about 50–60% clay in its surface
    soil. Four separately drained plots measured 0.5 ha each.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: Management, Figure 1, and Water Sampling and Analyses
  summary: After six annual cycles of common management, two plots continued with
    direct drilling and two received autumn plowing to 20 cm. Each plot had separate
    surface runoff and subsurface drainage measurements through nine crop years. The
    two plot pairs had different tillage histories before the common period.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: Discussion, phosphorus stratification, report of Supplemental Figure S5
  summary: In 2012, the fourth treatment year, the upper 2.5 cm of the no-till plots
    had about three times the soil-test phosphorus concentration in the same layer
    of the plowed plots. This soil measurement is distinct from the exported phosphorus
    loads.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: 'Results, Treatment Period: Dissolved Reactive Phosphorus Concentrations
    and Losses, Figure 3'
  summary: Across the nine years, direct-drilled versus plowed plots lost 2.2 versus
    0.5 kg dissolved reactive P per hectare in surface runoff and 2.1 versus 0.9 in
    subsurface drainage. The combined losses were 4.3 versus 1.4 kg P per hectare.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: 'Water Sampling and Analyses and Results, Treatment Period: Particulate
    and Total Phosphorus, Figure 4'
  summary: The nine-year particulate P loss through both routes was 5.6 kg P per hectare
    under direct drilling and 12.3 under plowing. The authors calculated particulate
    P as total P minus dissolved reactive P.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2018.06.0242
  locator: 'Results, Treatment Period: Particulate and Total Phosphorus, Figure 5'
  summary: Combined nine-year total P losses were 10.0 versus 13.7 kg P per hectare
    under direct drilling and plowing. The surface component was higher under direct
    drilling (3.9 versus 2.7), while the subsurface component was lower (6.1 versus
    11.1). The rounded components and totals are reported separately.
  snapshot_sha256: 851d6dedda7701a68ca929cf51219d5f8487ad1a7c801c6d168812b5286ddcf9
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.5bd4fs3
  locator: Depositor abstract and usage notes for the quarterly series
  summary: The deposit describes the two plots per management, the six-year common
    period and the nine years of surface and drainflow losses.
  snapshot_sha256: 4a73e0fff002647f6617b3988f00b5acc8160fc611679f7e5a132c363f206fca
  accessed_at: '2026-12-19T08:34:59.220363Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/kotkanoja-clay-cropland-tillage-and-phosphorus-discharge/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/kotkanoja-clay-cropland-tillage-and-phosphorus-discharge/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/kotkanoja-clay-cropland-tillage-and-phosphorus-discharge/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tillage and phosphorus export from clay cropland at Kotkanoja
  outcome: supported
  summary: Nine years of direct drilling without autumn plowing decreased cumulative
    particulate and total phosphorus loss from Finnish cereal plots and increased
    dissolved reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained
    more soil-test phosphorus in the fourth year.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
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
  issue_key: kotkanoja-clay-cropland-tillage-and-phosphorus-discharge
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Clay cropland has a measured tillage response with opposite changes in dissolved
    and particulate phosphorus
  description: Nine years of direct drilling without autumn plowing decreased cumulative
    particulate and total phosphorus loss from Finnish cereal plots and increased
    dissolved reactive phosphorus loss. The upper 2.5 cm of the no-till soil contained
    more soil-test phosphorus in the fourth year.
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
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the soil phosphorus and drainage measurements from the nine-year
    Kotkanoja comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish particulate, dissolved reactive and total phosphorus and the two water
    pathways.
  - Verify topsoil texture, plot-level replication and the separate soil-test P depth
    measurement.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
limitations:
- No-till plots B and D and plowed plots A and C form two fixed field replicates per
  treatment. Repeated drainage samples measure the same plots.
- The soil profile and the three exported phosphorus measures are different endpoints.
  The study did not measure a downstream algal response or the bioavailable fraction
  of particulate phosphorus.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T120413Z-hermitage-clay-soil-agricultural-land
  relationship: The previous Hermitage review examined microbial carbon responses
    to Australian clay-soil management.
```
