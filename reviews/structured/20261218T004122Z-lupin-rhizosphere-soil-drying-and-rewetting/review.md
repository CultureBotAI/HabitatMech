# Drying and rewetting of sandy rhizosphere soil near white lupin roots

- Review: 20261218T004122Z-lupin-rhizosphere-soil-drying-and-rewetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:39:31.317467Z
- Finished UTC: 2026-12-18T00:41:22.662509Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Carminati imaged six white lupins growing separately in sandy soil from the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation every other day, and four were rewatered after different drying periods. The radiographic estimate of rhizosphere water content used the first 1.5 mm of soil around roots. In the upper region of plant L4, bulk soil lost water faster during drying. The rhizosphere was wetter than bulk soil immediately before irrigation but gained water more slowly afterward. The sample’s average volumetric water content immediately before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near lower root tips had rewetted, while soil around upper roots, the taproot and proximal portions of lower roots remained drier. In the driest sample L6, the lower region rewetted quickly and the upper rhizosphere showed no immediate rise. Position and estimated root age covaried.

## Scope And Provenance

Water in soil immediately around living lupin roots, measured by neutron imaging during drying and rewetting.

Selection: A soil surrounding living plant roots and directly influenced by them.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d86a995944526ea16b964c7d32c9d0883b89e840.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.067f7f5e2a | data/habitats/host_associated/soil__1a78b418.yaml | generated | rhizosphere soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |

## Scientific And Domain Assessments

### Drying and rewetting of sandy rhizosphere soil near white lupin roots

evidence: supported. Targets: habitatmech:GOLD.067f7f5e2a.

Carminati imaged six white lupins growing separately in sandy soil from the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation every other day, and four were rewatered after different drying periods. The radiographic estimate of rhizosphere water content used the first 1.5 mm of soil around roots. In the upper region of plant L4, bulk soil lost water faster during drying. The rhizosphere was wetter than bulk soil immediately before irrigation but gained water more slowly afterward. The sample’s average volumetric water content immediately before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near lower root tips had rewetted, while soil around upper roots, the taproot and proximal portions of lower roots remained drier. In the driest sample L6, the lower region rewetted quickly and the upper rhizosphere showed no immediate rise. Position and estimated root age covaried. For plant L1 the upper-rhizosphere water content increased more slowly after successive irrigation cycles. Figure 5B follows one plant. Root age and the number of cycles advanced together.

## Findings

### F1: Drying and rewetting of sandy rhizosphere soil near white lupin roots

minor / open / confirmed; issue key: lupin-rhizosphere-soil-drying-and-rewetting.

Carminati imaged six white lupins growing separately in sandy soil from the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation every other day, and four were rewatered after different drying periods. The radiographic estimate of rhizosphere water content used the first 1.5 mm of soil around roots. In the upper region of plant L4, bulk soil lost water faster during drying. The rhizosphere was wetter than bulk soil immediately before irrigation but gained water more slowly afterward. The sample’s average volumetric water content immediately before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near lower root tips had rewetted, while soil around upper roots, the taproot and proximal portions of lower roots remained drier. In the driest sample L6, the lower region rewetted quickly and the upper rhizosphere showed no immediate rise. Position and estimated root age covaried. For plant L1 the upper-rhizosphere water content increased more slowly after successive irrigation cycles. Figure 5B follows one plant. Root age and the number of cycles advanced together.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__1a78b418.yaml; Native identity and source attestation | supports | A soil surrounding living plant roots and directly influenced by them. |
| E2 | https://doi.org/10.3389/fpls.2013.00298; Methods, sample preparation, neutron radiography and drying cycles | supports | Carminati imaged six white lupins growing separately in sandy soil from the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation every other day, and four were rewatered after different drying periods. The radiographic estimate of rhizosphere water content used the first 1.5 mm of soil around roots. |
| E3 | https://doi.org/10.3389/fpls.2013.00298; Figure 5A, L4 | supports | In the upper region of plant L4, bulk soil lost water faster during drying. The rhizosphere was wetter than bulk soil immediately before irrigation but gained water more slowly afterward. The sample’s average volumetric water content immediately before irrigation was 0.07. |
| E4 | https://doi.org/10.3389/fpls.2013.00298; Figure 3, L4, and Figure 5C–D, L6 | supports | Thirty minutes after irrigation of L4 the soil near lower root tips had rewetted, while soil around upper roots, the taproot and proximal portions of lower roots remained drier. In the driest sample L6, the lower region rewetted quickly and the upper rhizosphere showed no immediate rise. Position and estimated root age covaried. |
| E5 | https://doi.org/10.3389/fpls.2013.00298; Figure 5B, upper region of repeatedly rewetted L1 | supports | For plant L1 the upper-rhizosphere water content increased more slowly after successive irrigation cycles. Figure 5B follows one plant. Root age and the number of cycles advanced together. |

## Limits And Additional Notes

- The boxes held separate plants, with one plant per individual L3–L6 treatment. The selected time courses are within-plant comparisons.
- Root age was estimated and varied with position. Absolute water estimates depend on root segmentation and two-dimensional projection.
- The study did not directly test mucilage as the cause of the observed patterns. The model of root water uptake is separate from the measured water content.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T004122Z-lupin-rhizosphere-soil-drying-and-rewetting
kind: record
repository: CultureBotAI/HabitatMech
title: Drying and rewetting of sandy rhizosphere soil near white lupin roots
started_at: '2026-12-18T00:39:31.317467Z'
finished_at: '2026-12-18T00:41:22.662509Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native habitat and its source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Carminati imaged six white lupins growing separately in sandy soil from the
  Chicken Creek catchment near Cottbus. Two plants received bottom irrigation every
  other day, and four were rewatered after different drying periods. The radiographic
  estimate of rhizosphere water content used the first 1.5 mm of soil around roots.
  In the upper region of plant L4, bulk soil lost water faster during drying. The
  rhizosphere was wetter than bulk soil immediately before irrigation but gained water
  more slowly afterward. The sample’s average volumetric water content immediately
  before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near
  lower root tips had rewetted, while soil around upper roots, the taproot and proximal
  portions of lower roots remained drier. In the driest sample L6, the lower region
  rewetted quickly and the upper rhizosphere showed no immediate rise. Position and
  estimated root age covaried.
source:
  git_revision: d86a995944526ea16b964c7d32c9d0883b89e840
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__1a78b418.yaml
    sha256: b718bc28ad8608391cff90294576163e66615b744d3728faed813fdc8ca5b98d
    role: target
  - path: reviews/structured/20261217T010559Z-jilin-maize-rhizosphere-tillage/review.yaml
    sha256: 83a61955447b355f861d54f305b7b8414a559fcc9cee88feb6a81c42e7bec8b5
    role: context
targets:
- target_id: habitatmech:GOLD.067f7f5e2a
  label: rhizosphere soil
  path: data/habitats/host_associated/soil__1a78b418.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
scope:
  description: Water in soil immediately around living lupin roots, measured by neutron
    imaging during drying and rewetting.
  selection: A soil surrounding living plant roots and directly influenced by them.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.067f7f5e2a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__1a78b418.yaml
  locator: Native identity and source attestation
  summary: A soil surrounding living plant roots and directly influenced by them.
  snapshot_sha256: b718bc28ad8608391cff90294576163e66615b744d3728faed813fdc8ca5b98d
  accessed_at: '2026-12-18T00:41:22.662509Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2013.00298
  locator: Methods, sample preparation, neutron radiography and drying cycles
  summary: Carminati imaged six white lupins growing separately in sandy soil from
    the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation
    every other day, and four were rewatered after different drying periods. The radiographic
    estimate of rhizosphere water content used the first 1.5 mm of soil around roots.
  snapshot_sha256: f77dc555973944117fabe6342c79acad2c020114af91efdb166bb85e319396db
  accessed_at: '2026-12-18T00:41:22.662509Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2013.00298
  locator: Figure 5A, L4
  summary: In the upper region of plant L4, bulk soil lost water faster during drying.
    The rhizosphere was wetter than bulk soil immediately before irrigation but gained
    water more slowly afterward. The sample’s average volumetric water content immediately
    before irrigation was 0.07.
  snapshot_sha256: f77dc555973944117fabe6342c79acad2c020114af91efdb166bb85e319396db
  accessed_at: '2026-12-18T00:41:22.662509Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2013.00298
  locator: Figure 3, L4, and Figure 5C–D, L6
  summary: Thirty minutes after irrigation of L4 the soil near lower root tips had
    rewetted, while soil around upper roots, the taproot and proximal portions of
    lower roots remained drier. In the driest sample L6, the lower region rewetted
    quickly and the upper rhizosphere showed no immediate rise. Position and estimated
    root age covaried.
  snapshot_sha256: f77dc555973944117fabe6342c79acad2c020114af91efdb166bb85e319396db
  accessed_at: '2026-12-18T00:41:22.662509Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2013.00298
  locator: Figure 5B, upper region of repeatedly rewetted L1
  summary: For plant L1 the upper-rhizosphere water content increased more slowly
    after successive irrigation cycles. Figure 5B follows one plant. Root age and
    the number of cycles advanced together.
  snapshot_sha256: f77dc555973944117fabe6342c79acad2c020114af91efdb166bb85e319396db
  accessed_at: '2026-12-18T00:41:22.662509Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__1a78b418.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lupin-rhizosphere-soil-drying-and-rewetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lupin-rhizosphere-soil-drying-and-rewetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lupin-rhizosphere-soil-drying-and-rewetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Drying and rewetting of sandy rhizosphere soil near white lupin roots
  outcome: supported
  summary: Carminati imaged six white lupins growing separately in sandy soil from
    the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation
    every other day, and four were rewatered after different drying periods. The radiographic
    estimate of rhizosphere water content used the first 1.5 mm of soil around roots.
    In the upper region of plant L4, bulk soil lost water faster during drying. The
    rhizosphere was wetter than bulk soil immediately before irrigation but gained
    water more slowly afterward. The sample’s average volumetric water content immediately
    before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near
    lower root tips had rewetted, while soil around upper roots, the taproot and proximal
    portions of lower roots remained drier. In the driest sample L6, the lower region
    rewetted quickly and the upper rhizosphere showed no immediate rise. Position
    and estimated root age covaried. For plant L1 the upper-rhizosphere water content
    increased more slowly after successive irrigation cycles. Figure 5B follows one
    plant. Root age and the number of cycles advanced together.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: lupin-rhizosphere-soil-drying-and-rewetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Drying and rewetting of sandy rhizosphere soil near white lupin roots
  description: Carminati imaged six white lupins growing separately in sandy soil
    from the Chicken Creek catchment near Cottbus. Two plants received bottom irrigation
    every other day, and four were rewatered after different drying periods. The radiographic
    estimate of rhizosphere water content used the first 1.5 mm of soil around roots.
    In the upper region of plant L4, bulk soil lost water faster during drying. The
    rhizosphere was wetter than bulk soil immediately before irrigation but gained
    water more slowly afterward. The sample’s average volumetric water content immediately
    before irrigation was 0.07. Thirty minutes after irrigation of L4 the soil near
    lower root tips had rewetted, while soil around upper roots, the taproot and proximal
    portions of lower roots remained drier. In the driest sample L6, the lower region
    rewetted quickly and the upper rhizosphere showed no immediate rise. Position
    and estimated root age covaried. For plant L1 the upper-rhizosphere water content
    increased more slowly after successive irrigation cycles. Figure 5B follows one
    plant. Root age and the number of cycles advanced together.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
limitations:
- The boxes held separate plants, with one plant per individual L3–L6 treatment. The
  selected time courses are within-plant comparisons.
- Root age was estimated and varied with position. Absolute water estimates depend
  on root segmentation and two-dimensional projection.
- The study did not directly test mucilage as the cause of the observed patterns.
  The model of root water uptake is separate from the measured water content.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T010559Z-jilin-maize-rhizosphere-tillage
  relationship: The ryegrass and maize studies concern root-derived carbon and phosphorus
    measurements. These radiographs compare water in the rhizosphere and bulk soil.
```
