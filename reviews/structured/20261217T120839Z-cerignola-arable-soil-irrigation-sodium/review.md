# Soil sodium during two years of vegetable cultivation at Cerignola

- Review: 20261217T120839Z-cerignola-arable-soil-irrigation-sodium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:06:56.068181Z
- Finished UTC: 2026-12-17T12:08:39.742321Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil sodium and the sodium adsorption ratio increased between June 2000 and December 2001 in plots irrigated with either well water or membrane-filtered effluent. The study followed both groups through the same crop rotation.

## Scope And Provenance

Repeated chemistry measurements on composite 0–80 cm field soil from an irrigated vegetable rotation in Apulia, Italy.

Selection: The arable soil record covers soil capable of crop production. The studied plots grew tomato and fennel during the observation period.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6aee12d23f84412c8acc28db9c30953c5e2a1ea9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005742 | The native validation passed. |
| overlay | passed | True | ENVO:00005742 | The native validation passed. |
| strict | passed | True | ENVO:00005742 | The native validation passed. |

## Scientific And Domain Assessments

### Soil sodium concentration and sodium adsorption ratio in two irrigation groups

evidence: supported. Targets: ENVO:00005742.

At Cerignola, four randomized blocks contained plots irrigated with well water or membrane-filtered municipal secondary effluent. Processing tomato and fennel were grown in rotation. Each plot sample for soil chemistry combined material from four depth intervals spanning 0–80 cm. In the well-water plots, mean soil sodium was 6.3 meq/kg in June 2000 and 9.4 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 7. In the membrane-permeate plots, mean soil sodium was 7.3 meq/kg in June 2000 and 11.1 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 8. The paper reports start and end means for both water sources. Cultivation, elapsed time and irrigation occurred together. These comparisons establish changes within each group but do not isolate the effect of substituting one water source for the other.

## Findings

### F1: A field trial measured soil sodium under two irrigation sources

minor / open / confirmed; issue key: cerignola-arable-soil-irrigation-sodium.

At Cerignola, four randomized blocks contained plots irrigated with well water or membrane-filtered municipal secondary effluent. Processing tomato and fennel were grown in rotation. Each plot sample for soil chemistry combined material from four depth intervals spanning 0–80 cm. In the well-water plots, mean soil sodium was 6.3 meq/kg in June 2000 and 9.4 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 7. In the membrane-permeate plots, mean soil sodium was 7.3 meq/kg in June 2000 and 11.1 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 8. The paper reports start and end means for both water sources. Cultivation, elapsed time and irrigation occurred together. These comparisons establish changes within each group but do not isolate the effect of substituting one water source for the other.

## Recommended Actions And Acceptance Checks

### ACT1

Add the before-and-after soil sodium measurements for both irrigation groups, with the sampled depth and comparison dates.

- Verify the four sodium values and the four sodium adsorption ratios against the rows and column order of Table 4.
- Preserve the depth-integrated sampling unit and distinguish within-group changes from a between-treatment effect.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; Native identity and source attestation | supports | The arable soil record covers soil capable of crop production. The studied plots grew tomato and fennel during the observation period. |
| E2 | https://doi.org/10.1016/j.scitotenv.2003.10.018; Methods §2.2, field design, and Results §3.2, chemistry sampling intervals | supports | At Cerignola, four randomized blocks contained plots irrigated with well water or membrane-filtered municipal secondary effluent. Processing tomato and fennel were grown in rotation. Each plot sample for soil chemistry combined material from four depth intervals spanning 0–80 cm. |
| E3 | https://doi.org/10.1016/j.scitotenv.2003.10.018; Table 4, Well columns for June 2000 and December 2001 | supports | In the well-water plots, mean soil sodium was 6.3 meq/kg in June 2000 and 9.4 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 7. |
| E4 | https://doi.org/10.1016/j.scitotenv.2003.10.018; Table 4, WW columns for June 2000 and December 2001 | supports | In the membrane-permeate plots, mean soil sodium was 7.3 meq/kg in June 2000 and 11.1 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5 and 8. |

## Limits And Additional Notes

- The paper reports start and end means for both water sources. Cultivation, elapsed time and irrigation occurred together. These comparisons establish changes within each group but do not isolate the effect of substituting one water source for the other.
- Four depth intervals were combined in each chemistry sample. Table 4 cannot resolve a depth-specific response or establish a trend beyond the two sampling dates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T120839Z-cerignola-arable-soil-irrigation-sodium
kind: record
repository: CultureBotAI/HabitatMech
title: Soil sodium during two years of vegetable cultivation at Cerignola
started_at: '2026-12-17T12:06:56.068181Z'
finished_at: '2026-12-17T12:08:39.742321Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the original Table 4 headers, dates, sodium row and
    sodium adsorption ratios, the field design and the composite sample depth. Compared
    the study with all four existing soil graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil sodium and the sodium adsorption ratio increased between June 2000 and
  December 2001 in plots irrigated with either well water or membrane-filtered effluent.
  The study followed both groups through the same crop rotation.
source:
  git_revision: 6aee12d23f84412c8acc28db9c30953c5e2a1ea9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: 241a30dbc559553dff9f5319b2b3b93151e57ab18fa95b52cc4c0d4aba55f2c0
    role: target
  - path: reviews/structured/20261217T075839Z-therwil-silt-loam-aggregate-stability/review.yaml
    sha256: 389edcfd1362bed3ea58242962371293d4ed60608f8e487441808d90ff573580
    role: context
targets:
- target_id: ENVO:00005742
  label: arable soil
  path: data/habitats/terrestrial/arable_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
scope:
  description: Repeated chemistry measurements on composite 0–80 cm field soil from
    an irrigated vegetable rotation in Apulia, Italy.
  selection: The arable soil record covers soil capable of crop production. The studied
    plots grew tomato and fennel during the observation period.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: Native identity and source attestation
  summary: The arable soil record covers soil capable of crop production. The studied
    plots grew tomato and fennel during the observation period.
  snapshot_sha256: 241a30dbc559553dff9f5319b2b3b93151e57ab18fa95b52cc4c0d4aba55f2c0
  accessed_at: '2026-12-17T12:08:39.742321Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2003.10.018
  locator: Methods §2.2, field design, and Results §3.2, chemistry sampling intervals
  summary: At Cerignola, four randomized blocks contained plots irrigated with well
    water or membrane-filtered municipal secondary effluent. Processing tomato and
    fennel were grown in rotation. Each plot sample for soil chemistry combined material
    from four depth intervals spanning 0–80 cm.
  snapshot_sha256: 860bb74496d0ba7251cd7db79a642b5146fd7a615405d5dfcd005f7a181cd869
  accessed_at: '2026-12-17T12:08:39.742321Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2003.10.018
  locator: Table 4, Well columns for June 2000 and December 2001
  summary: In the well-water plots, mean soil sodium was 6.3 meq/kg in June 2000 and
    9.4 meq/kg in December 2001. The corresponding sodium adsorption ratios were 5
    and 7.
  snapshot_sha256: 860bb74496d0ba7251cd7db79a642b5146fd7a615405d5dfcd005f7a181cd869
  accessed_at: '2026-12-17T12:08:39.742321Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2003.10.018
  locator: Table 4, WW columns for June 2000 and December 2001
  summary: In the membrane-permeate plots, mean soil sodium was 7.3 meq/kg in June
    2000 and 11.1 meq/kg in December 2001. The corresponding sodium adsorption ratios
    were 5 and 8.
  snapshot_sha256: 860bb74496d0ba7251cd7db79a642b5146fd7a615405d5dfcd005f7a181cd869
  accessed_at: '2026-12-17T12:08:39.742321Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/cerignola-arable-soil-irrigation-sodium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/cerignola-arable-soil-irrigation-sodium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/cerignola-arable-soil-irrigation-sodium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil sodium concentration and sodium adsorption ratio in two irrigation groups
  outcome: supported
  summary: At Cerignola, four randomized blocks contained plots irrigated with well
    water or membrane-filtered municipal secondary effluent. Processing tomato and
    fennel were grown in rotation. Each plot sample for soil chemistry combined material
    from four depth intervals spanning 0–80 cm. In the well-water plots, mean soil
    sodium was 6.3 meq/kg in June 2000 and 9.4 meq/kg in December 2001. The corresponding
    sodium adsorption ratios were 5 and 7. In the membrane-permeate plots, mean soil
    sodium was 7.3 meq/kg in June 2000 and 11.1 meq/kg in December 2001. The corresponding
    sodium adsorption ratios were 5 and 8. The paper reports start and end means for
    both water sources. Cultivation, elapsed time and irrigation occurred together.
    These comparisons establish changes within each group but do not isolate the effect
    of substituting one water source for the other.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cerignola-arable-soil-irrigation-sodium
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field trial measured soil sodium under two irrigation sources
  description: At Cerignola, four randomized blocks contained plots irrigated with
    well water or membrane-filtered municipal secondary effluent. Processing tomato
    and fennel were grown in rotation. Each plot sample for soil chemistry combined
    material from four depth intervals spanning 0–80 cm. In the well-water plots,
    mean soil sodium was 6.3 meq/kg in June 2000 and 9.4 meq/kg in December 2001.
    The corresponding sodium adsorption ratios were 5 and 7. In the membrane-permeate
    plots, mean soil sodium was 7.3 meq/kg in June 2000 and 11.1 meq/kg in December
    2001. The corresponding sodium adsorption ratios were 5 and 8. The paper reports
    start and end means for both water sources. Cultivation, elapsed time and irrigation
    occurred together. These comparisons establish changes within each group but do
    not isolate the effect of substituting one water source for the other.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the before-and-after soil sodium measurements for both irrigation
    groups, with the sampled depth and comparison dates.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the four sodium values and the four sodium adsorption ratios against the
    rows and column order of Table 4.
  - Preserve the depth-integrated sampling unit and distinguish within-group changes
    from a between-treatment effect.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- The paper reports start and end means for both water sources. Cultivation, elapsed
  time and irrigation occurred together. These comparisons establish changes within
  each group but do not isolate the effect of substituting one water source for the
  other.
- Four depth intervals were combined in each chemistry sample. Table 4 cannot resolve
  a depth-specific response or establish a trend beyond the two sampling dates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T075839Z-therwil-silt-loam-aggregate-stability
  relationship: follows_up
```
