# Summit exposure, shallow soil temperature and microbial richness in the Swiss Alps

- Review: 20261215T141014Z-swiss-alpine-soil-and-summit-field-survey
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T14:04:16.859600Z
- Finished UTC: 2026-12-15T14:10:14.879702Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nine summits have warmer summer soil on the southern exposure than on the northern exposure. Across surveyed alpine soils, higher pH was associated with greater bacterial richness and higher silt content was associated with lower fungal richness.

## Scope And Provenance

Two native habitats and the different endpoints measured for each by Adamczyk et al.

Selection: The summit observations belong to peak. The measured soil properties and communities belong to alpine soil.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000480 | data/habitats/terrestrial/peak.yaml | generated | peak |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline peak | passed | True | ENVO:00000480 | The baseline record passed native validation. |
| baseline alpine_soil | passed | True | ENVO:00005741 | The baseline record passed native validation. |
| candidate peak | passed | True | ENVO:00000480 | The projected habitat overlay passed native validation. |
| candidate alpine_soil | passed | True | ENVO:00005741 | The projected habitat overlay passed native validation. |
| projected strict | passed | True | ENVO:00000480, ENVO:00005741 | Both projected records passed strict validation. |

## Scientific And Domain Assessments

### Geographic pairing and logger depth

evidence: supported. Targets: ENVO:00000480.

Supplementary Data S1 supports nine paired summer means. The paper gives two different depths, so the proposed graph preserves the section-specific values.

### Soil gradients and community-level richness

evidence: supported. Targets: ENVO:00005741.

The individual-predictor regressions describe naturally varying soils. The graph identifies markers of community richness and the physical and chemical measurements on those soils.

## Findings

### F1: Summer temperature differences across summit aspects are unrepresented

minor / open / confirmed; issue key: peak-swiss-summit-aspect-and-soil-temperature.

The first graph can represent north and south comparisons within the observed Swiss summits.

### F2: Field associations between soil properties and microbial richness are unrepresented

minor / open / confirmed; issue key: alpine-soil-swiss-gloria-ph-silt-richness.

Measured field gradients add evidence about alpine soils alongside the existing warming experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the reviewed summit exposure comparison.

- Check both logger depths against the original and the nine paired temperatures against Supplementary Data S1.
- Inspect the native canary and its measured seasonal comparison.

### ACT2

Add the reviewed soil-property and richness associations.

- Check reported model statistics, response directions and field sampling design.
- Retain the existing Zhong warming graph and events; inspect the forced canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peak.yaml; Native ENVO identity and single PREGO taxon assertion | supports | The native peak record identifies the summit of a mountain. Its source taxon assertion supplies no temperature response. |
| E2 | curation/causal_graphs/alpine_soil.yaml; Existing Zhong climate-warming experiment | supports | The current alpine soil graph describes the effect of an experimental warming treatment and its measured endpoints. |
| E3 | https://doi.org/10.3389/fmicb.2019.01080; Methods, study sites and logger placement; Results, characterisation of summit microhabitats | supports | The study sampled ten Swiss summit areas using grids five vertical metres below the highest point. The Methods section specifies 10 cm logger depth and Results specifies 5 cm for seasonal temperatures. |
| E4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6529532.1/Data_Sheet_1.CSV; Supplementary Data S1, Site, Aspect and mean summer soil temperature | supports | Nine summits have matched north and south rows. Their southern summer means exceed the northern means by 1.25 to 4.58 °C. MDG has 6.20 °C in the north and 10.78 °C in the south. |
| E5 | https://doi.org/10.3389/fmicb.2019.01080; Results, linking alpha diversity to environmental variables, Figure 3 | supports | The individual-predictor models report a positive standardized slope of 0.48 for soil pH and observed bacterial richness and a negative slope of −0.34 for silt content and fungal richness. |
| E6 | https://doi.org/10.3389/fmicb.2019.01080; Soil properties and field sampling methods | supports | The 135 soil samples cover ten summits in three regions. Reported soil pH ranged from 3.8 to 7.6. Silt ranged from 6% to 72%, with a reported mean of 42%. |

## Limits And Additional Notes

- Each exposure is a plot group within a summit. The site contrasts do not isolate solar radiation or establish temperature at the summit apex.
- Marker-based richness estimates reflect the sampled soil communities. The observational models cannot establish a direct effect of pH or silt on microbial growth.
- The existing warming-assay and node-type finding families have resolved heads. This assessment covers a different field study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
kind: batch
review_id: 20261215T141014Z-swiss-alpine-soil-and-summit-field-survey
repository: CultureBotAI/HabitatMech
title: Summit exposure, shallow soil temperature and microbial richness in the Swiss
  Alps
started_at: '2026-12-15T14:04:16.859600Z'
finished_at: '2026-12-15T14:10:14.879702Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator and a second reader independently checked the field
    paper, the two depth statements, the measured endpoints and the paired supplementary
    data.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nine summits have warmer summer soil on the southern exposure than on the
  northern exposure. Across surveyed alpine soils, higher pH was associated with greater
  bacterial richness and higher silt content was associated with lower fungal richness.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: facf951ba57b1f6c1fcff5e7529eabf7529ca40702c020196d94918dc2cdeaf2
    role: target
  - path: data/habitats/terrestrial/peak.yaml
    sha256: 3a0c3f02b58e4cb6f8b4efde95ff6b267ee6958fbc7dbe0be129f08dab32019f
    role: target
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
targets:
- target_id: ENVO:00000480
  kind: generated
  label: peak
  path: data/habitats/terrestrial/peak.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peak.yaml
    role: Authoritative habitat mechanism overlay
- target_id: ENVO:00005741
  kind: generated
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative habitat mechanism overlay
scope:
  description: Two native habitats and the different endpoints measured for each by
    Adamczyk et al.
  selection: The summit observations belong to peak. The measured soil properties
    and communities belong to alpine soil.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - ENVO:00000480
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peak.yaml
  locator: Native ENVO identity and single PREGO taxon assertion
  summary: The native peak record identifies the summit of a mountain. Its source
    taxon assertion supplies no temperature response.
  snapshot_sha256: 3a0c3f02b58e4cb6f8b4efde95ff6b267ee6958fbc7dbe0be129f08dab32019f
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/alpine_soil.yaml
  locator: Existing Zhong climate-warming experiment
  summary: The current alpine soil graph describes the effect of an experimental warming
    treatment and its measured endpoints.
  snapshot_sha256: c1df7ace12623410aeb1656d0638aa8c5d96199ed6e2496e59afc42a68e253ad
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01080
  locator: Methods, study sites and logger placement; Results, characterisation of
    summit microhabitats
  summary: The study sampled ten Swiss summit areas using grids five vertical metres
    below the highest point. The Methods section specifies 10 cm logger depth and
    Results specifies 5 cm for seasonal temperatures.
  snapshot_sha256: 7e7cc81b5bee36eb34f681421fa4ba53efc23ea480f3c2d79949854bf9955a8b
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6529532.1/Data_Sheet_1.CSV
  locator: Supplementary Data S1, Site, Aspect and mean summer soil temperature
  summary: Nine summits have matched north and south rows. Their southern summer means
    exceed the northern means by 1.25 to 4.58 °C. MDG has 6.20 °C in the north and
    10.78 °C in the south.
  snapshot_sha256: 5bc240e3e2f79c126686d81e3188fdbc8640e5ad082dbde9f8d168bfd0a85c57
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01080
  locator: Results, linking alpha diversity to environmental variables, Figure 3
  summary: The individual-predictor models report a positive standardized slope of
    0.48 for soil pH and observed bacterial richness and a negative slope of −0.34
    for silt content and fungal richness.
  snapshot_sha256: 7e7cc81b5bee36eb34f681421fa4ba53efc23ea480f3c2d79949854bf9955a8b
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01080
  locator: Soil properties and field sampling methods
  summary: The 135 soil samples cover ten summits in three regions. Reported soil
    pH ranged from 3.8 to 7.6. Silt ranged from 6% to 72%, with a reported mean of
    42%.
  snapshot_sha256: 7e7cc81b5bee36eb34f681421fa4ba53efc23ea480f3c2d79949854bf9955a8b
  accessed_at: '2026-12-15T14:10:14.879702Z'
  support: supports
checks:
- check_id: C1
  name: baseline peak
  command: just validate data/habitats/terrestrial/peak.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000480
  summary: The baseline record passed native validation.
- check_id: C2
  name: baseline alpine_soil
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The baseline record passed native validation.
- check_id: C3
  name: candidate peak
  command: just validate-causal .temp/swiss-gloria-soils/peak-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000480
  summary: The projected habitat overlay passed native validation.
- check_id: C4
  name: candidate alpine_soil
  command: just validate-causal .temp/swiss-gloria-soils/alpine_soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The projected habitat overlay passed native validation.
- check_id: C5
  name: projected strict
  command: just validate-strict .temp/swiss-gloria-soils/peak-projected.yaml .temp/swiss-gloria-soils/alpine_soil-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000480
  - ENVO:00005741
  summary: Both projected records passed strict validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Geographic pairing and logger depth
  outcome: supported
  summary: Supplementary Data S1 supports nine paired summer means. The paper gives
    two different depths, so the proposed graph preserves the section-specific values.
  target_ids:
  - ENVO:00000480
  evidence_ids:
  - E3
  - E4
- assessment_id: A2
  area: evidence
  topic: Soil gradients and community-level richness
  outcome: supported
  summary: The individual-predictor regressions describe naturally varying soils.
    The graph identifies markers of community richness and the physical and chemical
    measurements on those soils.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E2
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: peak-swiss-summit-aspect-and-soil-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Summer temperature differences across summit aspects are unrepresented
  description: The first graph can represent north and south comparisons within the
    observed Swiss summits.
  target_ids:
  - ENVO:00000480
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peak.yaml
    role: Authoritative habitat mechanism overlay
- finding_id: F2
  issue_key: alpine-soil-swiss-gloria-ph-silt-richness
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field associations between soil properties and microbial richness are unrepresented
  description: Measured field gradients add evidence about alpine soils alongside
    the existing warming experiment.
  target_ids:
  - ENVO:00005741
  field_paths:
  - causal_graphs
  evidence_ids:
  - E2
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative habitat mechanism overlay
actions:
- action_id: ACT1
  description: Add the reviewed summit exposure comparison.
  target_ids:
  - ENVO:00000480
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peak.yaml
    role: Authoritative habitat mechanism overlay
  acceptance_checks:
  - Check both logger depths against the original and the nine paired temperatures
    against Supplementary Data S1.
  - Inspect the native canary and its measured seasonal comparison.
- action_id: ACT2
  description: Add the reviewed soil-property and richness associations.
  target_ids:
  - ENVO:00005741
  finding_ids:
  - F2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative habitat mechanism overlay
  acceptance_checks:
  - Check reported model statistics, response directions and field sampling design.
  - Retain the existing Zhong warming graph and events; inspect the forced canary.
limitations:
- Each exposure is a plot group within a summit. The site contrasts do not isolate
  solar radiation or establish temperature at the summit apex.
- Marker-based richness estimates reflect the sampled soil communities. The observational
  models cannot establish a direct effect of pH or silt on microbial growth.
- The existing warming-assay and node-type finding families have resolved heads. This
  assessment covers a different field study.
```
