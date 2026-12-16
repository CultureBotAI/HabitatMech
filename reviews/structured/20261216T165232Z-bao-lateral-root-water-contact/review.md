# Water contact and lateral-root emergence in maize seedlings

- Review: 20261216T165232Z-bao-lateral-root-water-contact
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:51:26.452437Z
- Finished UTC: 2026-12-16T16:52:32.531023Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bao et al. scored where lateral roots emerged around the circumference of intact maize seedling primary roots. The Methods identify the maize inbred as B73. In Figure 1H one group contacted moist agar on one face while the other face was exposed to air. A separate comparison put the parent root between two moist control agar surfaces. About 94% of emerged lateral roots occurred on the control agar face in the air/control arrangement. With moist control agar on both faces the distribution was about 50% on each. The stacked bars distinguish the control face, air gap and treatment face. Total densities printed below the bars are 7.7 and 14.0 lateral roots per centimetre of primary root for air/control and mock/control, respectively. The percentages are graphical estimates.

## Scope And Provenance

Assess physical water-contact and air-facing root environments in the Fig. 1H–K comparisons on unmodified maize seedlings.

Selection: The native BTO record denotes the lateral root, a branch that develops from a parent root. PREGO records two taxon associations with that organ. The source labels and associations do not identify the maize plants in the independent physical experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0005441 | data/habitats/host_associated/lateral_root.yaml | generated | lateral root |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0005441 | The native validation passed. |
| overlay | passed | True | BTO:0005441 | The native validation passed. |
| strict | passed | True | BTO:0005441 | The native validation passed. |

## Scientific And Domain Assessments

### Position of emerged maize lateral roots in controlled agar and potted-soil comparisons

evidence: supported. Targets: BTO:0005441.

About 94% of emerged lateral roots occurred on the control agar face in the air/control arrangement. With moist control agar on both faces the distribution was about 50% on each. The stacked bars distinguish the control face, air gap and treatment face. Total densities printed below the bars are 7.7 and 14.0 lateral roots per centimetre of primary root for air/control and mock/control, respectively. The percentages are graphical estimates. Figure 1I–K shows microCT reconstructions from maize seedlings grown in pots. Lateral branches emerged preferentially from the soil-facing part of the primary root when it contacted a soil macropore wall. They emerged around the circumference in continuous soil. A root suspended within a pore showed occasional emergence in several directions. Figure 1H reports n &gt; 10 without exact per-arm counts. The bars show mean proportions and SEM. Letters distinguish how the emerged organs were distributed (Fisher’s exact test, P &lt; 0.05). The printed densities are descriptive and the paper does not give a separate test for the selected density difference. Roots growing in pots were imaged in a separate comparison. Figure 1I–K does not report a pooled soil-side percentage. Neither study arm directly measured root water uptake or field-scale branching.

## Findings

### F1: The lateral-root record lacks the physical water-contact comparison for the position of maize lateral-root emergence

minor / open / confirmed; issue key: bao-lateral-root-water-contact.

The existing two-edge graph documents a microbial colonization comparison on lateral roots. It does not describe how the position of water contact on a parent root affected where the lateral organ emerged.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured sidedness of maize lateral-root emergence under asymmetric and bilateral water contact and the separate soil-pore observation.

- Preserve the prior colonization graph, original findings, PREGO associations and all earlier history.
- Verify the treatment faces, three plotted categories, graphical proportions, per-centimetre denominator and the soil imaging comparison.
- Verify the complete native projection, forced canary, closed schema and strict evidence validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/lateral_root.yaml; BTO lateral-root organ and frozen PREGO evidence | supports | The native BTO record denotes the lateral root, a branch that develops from a parent root. PREGO records two taxon associations with that organ. The source labels and associations do not identify the maize plants in the independent physical experiment. |
| E2 | curation/causal_graphs/lateral_root.yaml; Dietel et al. legacy colonization comparison | supports | The existing two-edge graph documents a microbial colonization comparison on lateral roots. It does not describe how the position of water contact on a parent root affected where the lateral organ emerged. |
| E3 | reviews/structured/20261211T201238Z-lateral-root-colonization-comparison/review.yaml; Existing organ colonization review | supports | The earlier assessment separated direct organ observations from whole-root measurements. |
| E4 | PMID:24927545; Bao et al. (2014), original Fig. 1G–K and its caption, pp. 9319–9321 | supports | Bao et al. scored where lateral roots emerged around the circumference of intact maize seedling primary roots. The Methods identify the maize inbred as B73. In Figure 1H one group contacted moist agar on one face while the other face was exposed to air. A separate comparison put the parent root between two moist control agar surfaces. About 94% of emerged lateral roots occurred on the control agar face in the air/control arrangement. With moist control agar on both faces the distribution was about 50% on each. The stacked bars distinguish the control face, air gap and treatment face. Total densities printed below the bars are 7.7 and 14.0 lateral roots per centimetre of primary root for air/control and mock/control, respectively. The percentages are graphical estimates. Figure 1I–K shows microCT reconstructions from maize seedlings grown in pots. Lateral branches emerged preferentially from the soil-facing part of the primary root when it contacted a soil macropore wall. They emerged around the circumference in continuous soil. A root suspended within a pore showed occasional emergence in several directions. |

## Limits And Additional Notes

- The native BTO record denotes the lateral root, a branch that develops from a parent root. PREGO records two taxon associations with that organ. The source labels and associations do not identify the maize plants in the independent physical experiment.
- Figure 1H reports n &gt; 10 without exact per-arm counts. The bars show mean proportions and SEM. Letters distinguish how the emerged organs were distributed (Fisher’s exact test, P &lt; 0.05). The printed densities are descriptive and the paper does not give a separate test for the selected density difference. Roots growing in pots were imaged in a separate comparison. Figure 1I–K does not report a pooled soil-side percentage. Neither study arm directly measured root water uptake or field-scale branching.
- The maize seedlings in the selected comparisons were studied as intact plants. Separate mutant and molecular studies are outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T165232Z-bao-lateral-root-water-contact
kind: record
repository: CultureBotAI/HabitatMech
title: Water contact and lateral-root emergence in maize seedlings
started_at: '2026-12-16T16:51:26.452437Z'
finished_at: '2026-12-16T16:52:32.531023Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The independent reader checked the maize Figure 1H bars. In
    air/control the blue agar face accounts for about 94% of emerged lateral roots.
    In mock/control the two agar faces each account for about half. The air/control
    and mock/control treatments carry different letters, d and a. The print below
    the four bars gives densities per centimetre of primary root, not numbers per
    plant. The soil microCT series shows a primary root against a macropore wall,
    one in continuous soil, and one suspended within the pore, with distinct patterns
    of lateral root emergence.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bao et al. scored where lateral roots emerged around the circumference of
  intact maize seedling primary roots. The Methods identify the maize inbred as B73.
  In Figure 1H one group contacted moist agar on one face while the other face was
  exposed to air. A separate comparison put the parent root between two moist control
  agar surfaces. About 94% of emerged lateral roots occurred on the control agar face
  in the air/control arrangement. With moist control agar on both faces the distribution
  was about 50% on each. The stacked bars distinguish the control face, air gap and
  treatment face. Total densities printed below the bars are 7.7 and 14.0 lateral
  roots per centimetre of primary root for air/control and mock/control, respectively.
  The percentages are graphical estimates.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/lateral_root.yaml
    sha256: 5055d45a1e252dd71faa5c93422d4b00173357fdd1f2691d4802c36772bb92fb
    role: target
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261211T201238Z-lateral-root-colonization-comparison/review.yaml
    sha256: 6b74df11e2a4a926fd0c54939259ecb94422dac644c2f376140739f2996fa0c2
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: BTO:0005441
  label: lateral root
  path: data/habitats/host_associated/lateral_root.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
scope:
  description: Assess physical water-contact and air-facing root environments in the
    Fig. 1H–K comparisons on unmodified maize seedlings.
  selection: The native BTO record denotes the lateral root, a branch that develops
    from a parent root. PREGO records two taxon associations with that organ. The
    source labels and associations do not identify the maize plants in the independent
    physical experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0005441
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/lateral_root.yaml
  locator: BTO lateral-root organ and frozen PREGO evidence
  summary: The native BTO record denotes the lateral root, a branch that develops
    from a parent root. PREGO records two taxon associations with that organ. The
    source labels and associations do not identify the maize plants in the independent
    physical experiment.
  snapshot_sha256: 5055d45a1e252dd71faa5c93422d4b00173357fdd1f2691d4802c36772bb92fb
  accessed_at: '2026-12-16T16:52:32.531023Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/lateral_root.yaml
  locator: Dietel et al. legacy colonization comparison
  summary: The existing two-edge graph documents a microbial colonization comparison
    on lateral roots. It does not describe how the position of water contact on a
    parent root affected where the lateral organ emerged.
  snapshot_sha256: 12af4520407a701750e69e2d735309750aede96efd288312721c104f46e4acac
  accessed_at: '2026-12-16T16:52:32.531023Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261211T201238Z-lateral-root-colonization-comparison/review.yaml
  locator: Existing organ colonization review
  summary: The earlier assessment separated direct organ observations from whole-root
    measurements.
  snapshot_sha256: 6b74df11e2a4a926fd0c54939259ecb94422dac644c2f376140739f2996fa0c2
  accessed_at: '2026-12-16T16:52:32.531023Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:24927545
  locator: Bao et al. (2014), original Fig. 1G–K and its caption, pp. 9319–9321
  summary: Bao et al. scored where lateral roots emerged around the circumference
    of intact maize seedling primary roots. The Methods identify the maize inbred
    as B73. In Figure 1H one group contacted moist agar on one face while the other
    face was exposed to air. A separate comparison put the parent root between two
    moist control agar surfaces. About 94% of emerged lateral roots occurred on the
    control agar face in the air/control arrangement. With moist control agar on both
    faces the distribution was about 50% on each. The stacked bars distinguish the
    control face, air gap and treatment face. Total densities printed below the bars
    are 7.7 and 14.0 lateral roots per centimetre of primary root for air/control
    and mock/control, respectively. The percentages are graphical estimates. Figure
    1I–K shows microCT reconstructions from maize seedlings grown in pots. Lateral
    branches emerged preferentially from the soil-facing part of the primary root
    when it contacted a soil macropore wall. They emerged around the circumference
    in continuous soil. A root suspended within a pore showed occasional emergence
    in several directions.
  snapshot_sha256: 86e0d03ff13562d03a9202eb7a310c3faa2abc074266b5bf6dae9cedb63db2d4
  accessed_at: '2026-12-16T16:52:32.531023Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/lateral_root.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bao-lateral-root-water-contact/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bao-lateral-root-water-contact/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bao-lateral-root-water-contact/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Position of emerged maize lateral roots in controlled agar and potted-soil
    comparisons
  outcome: supported
  summary: About 94% of emerged lateral roots occurred on the control agar face in
    the air/control arrangement. With moist control agar on both faces the distribution
    was about 50% on each. The stacked bars distinguish the control face, air gap
    and treatment face. Total densities printed below the bars are 7.7 and 14.0 lateral
    roots per centimetre of primary root for air/control and mock/control, respectively.
    The percentages are graphical estimates. Figure 1I–K shows microCT reconstructions
    from maize seedlings grown in pots. Lateral branches emerged preferentially from
    the soil-facing part of the primary root when it contacted a soil macropore wall.
    They emerged around the circumference in continuous soil. A root suspended within
    a pore showed occasional emergence in several directions. Figure 1H reports n
    > 10 without exact per-arm counts. The bars show mean proportions and SEM. Letters
    distinguish how the emerged organs were distributed (Fisher’s exact test, P <
    0.05). The printed densities are descriptive and the paper does not give a separate
    test for the selected density difference. Roots growing in pots were imaged in
    a separate comparison. Figure 1I–K does not report a pooled soil-side percentage.
    Neither study arm directly measured root water uptake or field-scale branching.
  target_ids:
  - BTO:0005441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bao-lateral-root-water-contact
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lateral-root record lacks the physical water-contact comparison for the
    position of maize lateral-root emergence
  description: The existing two-edge graph documents a microbial colonization comparison
    on lateral roots. It does not describe how the position of water contact on a
    parent root affected where the lateral organ emerged.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - BTO:0005441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured sidedness of maize lateral-root emergence under asymmetric
    and bilateral water contact and the separate soil-pore observation.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the prior colonization graph, original findings, PREGO associations and
    all earlier history.
  - Verify the treatment faces, three plotted categories, graphical proportions, per-centimetre
    denominator and the soil imaging comparison.
  - Verify the complete native projection, forced canary, closed schema and strict
    evidence validation.
  target_ids:
  - BTO:0005441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
limitations:
- The native BTO record denotes the lateral root, a branch that develops from a parent
  root. PREGO records two taxon associations with that organ. The source labels and
  associations do not identify the maize plants in the independent physical experiment.
- Figure 1H reports n > 10 without exact per-arm counts. The bars show mean proportions
  and SEM. Letters distinguish how the emerged organs were distributed (Fisher’s exact
  test, P < 0.05). The printed densities are descriptive and the paper does not give
  a separate test for the selected density difference. Roots growing in pots were
  imaged in a separate comparison. Figure 1I–K does not report a pooled soil-side
  percentage. Neither study arm directly measured root water uptake or field-scale
  branching.
- The maize seedlings in the selected comparisons were studied as intact plants. Separate
  mutant and molecular studies are outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T201238Z-lateral-root-colonization-comparison
  relationship: The earlier review assessed the independent microbial colonization
    comparison. This assessment addresses the emergence of the lateral organ from
    its parent root.
```
