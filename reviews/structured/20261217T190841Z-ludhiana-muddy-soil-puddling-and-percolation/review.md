# How puddling intensity affected muddy soil and field water loss at Ludhiana

- Review: 20261217T190841Z-ludhiana-muddy-soil-puddling-and-percolation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T19:07:34.892903Z
- Finished UTC: 2026-12-17T19:08:41.603166Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two passes reduced mean percolation relative to the unpuddled treatment by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically detectable further decrease in field percolation compared with two passes. Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four.

## Scope And Provenance

Hydraulic properties of the puddled sandy loam and percolation in the corresponding rice field.

Selection: The study measured a soil–water suspension immediately after mechanical puddling in a field experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base feadd88d5c69ec70111ad23d90770eb0c096bda1.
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

### Ludhiana puddled field soil hydraulic properties and water loss

evidence: supported. Targets: ENVO:00005771.

The Ludhiana field experiment used sandy loam under irrigated rice in 1994–1996. The authors measured the soil–water suspension formed by puddling. Four randomized blocks compared unpuddled soil with two or four cultivator passes followed by planking. Two passes reduced mean percolation relative to the unpuddled treatment by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically detectable further decrease in field percolation compared with two passes. Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four. The shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no significant difference in water percolation losses.

## Findings

### F1: Higher puddling intensity reduced layer conductivity with no further detectable decrease in field percolation

minor / open / confirmed; issue key: ludhiana-muddy-soil-puddling-and-percolation.

The Ludhiana field experiment used sandy loam under irrigated rice in 1994–1996. The authors measured the soil–water suspension formed by puddling. Four randomized blocks compared unpuddled soil with two or four cultivator passes followed by planking. Two passes reduced mean percolation relative to the unpuddled treatment by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically detectable further decrease in field percolation compared with two passes. Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four. The shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no significant difference in water percolation losses.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field treatment contrasts and retain the scale of each hydraulic endpoint.

- Retain the unpuddled comparison and distinguish the two-pass and four-pass treatments.
- Preserve the different responses of layer conductivity, hydraulic gradient and plot-scale percolation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/muddy_soil.yaml; Native identity and source attestation | supports | The study measured a soil–water suspension immediately after mechanical puddling in a field experiment. |
| E2 | https://doi.org/10.1016/S0378-3774(02)00037-9; Public publisher preview, Materials and methods and Percolation rate | supports | The Ludhiana field experiment used sandy loam under irrigated rice in 1994–1996. The authors measured the soil–water suspension formed by puddling. Four randomized blocks compared unpuddled soil with two or four cultivator passes followed by planking. |
| E3 | https://doi.org/10.1016/S0378-3774(02)00037-9; Public publisher preview, Percolation rate by year and conclusions | supports | Two passes reduced mean percolation relative to the unpuddled treatment by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically detectable further decrease in field percolation compared with two passes. The shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no significant difference in water percolation losses. |
| E4 | https://doi.org/10.1016/S0378-3774(02)00037-9; Public publisher abstract, conductivity and gradient of puddled soil | supports | Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four. |

## Limits And Additional Notes

- The measurements concern a mechanically puddled sandy loam at one research farm. The unpuddled plots served as controls for this mud-rich treatment.
- Conductivity and hydraulic gradient describe a soil layer and its boundary. The field percolation endpoint includes additional loss pathways.
- The six GOLD organism assertions describe the native inventory. The Ludhiana field treatment is an independent example of muddy soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T190841Z-ludhiana-muddy-soil-puddling-and-percolation
kind: record
repository: CultureBotAI/HabitatMech
title: How puddling intensity affected muddy soil and field water loss at Ludhiana
started_at: '2026-12-17T19:07:34.892903Z'
finished_at: '2026-12-17T19:08:41.603166Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher preview, including the treatment design,
    percolation results, hydraulic measurements and conclusions. Verified publisher
    metadata independently and checked prior graph and source membership.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two passes reduced mean percolation relative to the unpuddled treatment by
  55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically
  detectable further decrease in field percolation compared with two passes. Hydraulic
  conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h
  after four. The hydraulic gradient between the puddled and underlying unpuddled
  layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four.
source:
  git_revision: feadd88d5c69ec70111ad23d90770eb0c096bda1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/muddy_soil.yaml
    sha256: 21a2d957e91831b2e88be06da9ab87a46e3281223ca7f5535f72115f163dea02
    role: target
  - path: reviews/structured/20261216T061810Z-puddled-field-muddy-soil/review.yaml
    sha256: d7d9aeb6188819fd385efbfb6dc734e5fed9d9ab73d4bbd3c0d2a382c5af967a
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
  description: Hydraulic properties of the puddled sandy loam and percolation in the
    corresponding rice field.
  selection: The study measured a soil–water suspension immediately after mechanical
    puddling in a field experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005771
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/muddy_soil.yaml
  locator: Native identity and source attestation
  summary: The study measured a soil–water suspension immediately after mechanical
    puddling in a field experiment.
  snapshot_sha256: 21a2d957e91831b2e88be06da9ab87a46e3281223ca7f5535f72115f163dea02
  accessed_at: '2026-12-17T19:08:41.603166Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/S0378-3774(02)00037-9
  locator: Public publisher preview, Materials and methods and Percolation rate
  summary: The Ludhiana field experiment used sandy loam under irrigated rice in 1994–1996.
    The authors measured the soil–water suspension formed by puddling. Four randomized
    blocks compared unpuddled soil with two or four cultivator passes followed by
    planking.
  snapshot_sha256: 118edc94d5c8b52a9ac453426f119e15ca0322df3e10dbf4891eaae64c783828
  accessed_at: '2026-12-17T19:08:41.603166Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0378-3774(02)00037-9
  locator: Public publisher preview, Percolation rate by year and conclusions
  summary: Two passes reduced mean percolation relative to the unpuddled treatment
    by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically
    detectable further decrease in field percolation compared with two passes. The
    shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no significant
    difference in water percolation losses.
  snapshot_sha256: 118edc94d5c8b52a9ac453426f119e15ca0322df3e10dbf4891eaae64c783828
  accessed_at: '2026-12-17T19:08:41.603166Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0378-3774(02)00037-9
  locator: Public publisher abstract, conductivity and gradient of puddled soil
  summary: Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes
    and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying
    unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after
    four.
  snapshot_sha256: 118edc94d5c8b52a9ac453426f119e15ca0322df3e10dbf4891eaae64c783828
  accessed_at: '2026-12-17T19:08:41.603166Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ludhiana-muddy-soil-puddling-and-percolation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ludhiana-muddy-soil-puddling-and-percolation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ludhiana-muddy-soil-puddling-and-percolation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ludhiana puddled field soil hydraulic properties and water loss
  outcome: supported
  summary: The Ludhiana field experiment used sandy loam under irrigated rice in 1994–1996.
    The authors measured the soil–water suspension formed by puddling. Four randomized
    blocks compared unpuddled soil with two or four cultivator passes followed by
    planking. Two passes reduced mean percolation relative to the unpuddled treatment
    by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no statistically
    detectable further decrease in field percolation compared with two passes. Hydraulic
    conductivity of the puddled layer was 0.064 cm/h after two passes and 0.009 cm/h
    after four. The hydraulic gradient between the puddled and underlying unpuddled
    layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after four. The
    shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no significant
    difference in water percolation losses.
  target_ids:
  - ENVO:00005771
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: ludhiana-muddy-soil-puddling-and-percolation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Higher puddling intensity reduced layer conductivity with no further detectable
    decrease in field percolation
  description: The Ludhiana field experiment used sandy loam under irrigated rice
    in 1994–1996. The authors measured the soil–water suspension formed by puddling.
    Four randomized blocks compared unpuddled soil with two or four cultivator passes
    followed by planking. Two passes reduced mean percolation relative to the unpuddled
    treatment by 55% in 1994, 54% in 1995 and 58% in 1996. Four passes produced no
    statistically detectable further decrease in field percolation compared with two
    passes. Hydraulic conductivity of the puddled layer was 0.064 cm/h after two passes
    and 0.009 cm/h after four. The hydraulic gradient between the puddled and underlying
    unpuddled layers increased from 0.84 cm/cm after two passes to 1.86 cm/cm after
    four. The shallow (5–6 cm) and deeper (10–12 cm) puddling treatments showed no
    significant difference in water percolation losses.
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
  description: Add the measured field treatment contrasts and retain the scale of
    each hydraulic endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the unpuddled comparison and distinguish the two-pass and four-pass treatments.
  - Preserve the different responses of layer conductivity, hydraulic gradient and
    plot-scale percolation.
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
limitations:
- The measurements concern a mechanically puddled sandy loam at one research farm.
  The unpuddled plots served as controls for this mud-rich treatment.
- Conductivity and hydraulic gradient describe a soil layer and its boundary. The
  field percolation endpoint includes additional loss pathways.
- The six GOLD organism assertions describe the native inventory. The Ludhiana field
  treatment is an independent example of muddy soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T061810Z-puddled-field-muddy-soil
  relationship: The earlier Behera graph reports mechanical resistance and suspension
    properties at another site. Kukal and Aggarwal tested hydraulic properties and
    field percolation.
```
