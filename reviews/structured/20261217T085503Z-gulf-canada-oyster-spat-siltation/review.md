# Added sediment reduced eastern oyster spat density on bottom shells

- Review: 20261217T085503Z-gulf-canada-oyster-spat-siltation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:53:29.799554Z
- Finished UTC: 2026-12-17T08:55:03.316665Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Sediment addition reduced the density of newly settled eastern oysters on empty bottom shells in laboratory tanks. The strongest reduction occurred on the upper shell surfaces.

## Scope And Provenance

Attached, newly settled eastern oysters on bottom shells in a controlled tank siltation comparison.

Selection: The frozen GOLD path identifies bivalve spat under molluscan larvae. Its two nodes have zero organism, biosample and study counts. The tank experiment independently documents a juvenile host-stage example within the maintained definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cfec381b0d | data/habitats/host_associated/spat.yaml | generated | bivalve spat-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cfec381b0d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cfec381b0d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cfec381b0d | The native validation passed. |

## Scientific And Domain Assessments

### Effect of tank siltation on newly settled eastern oyster spat

evidence: supported. Targets: habitatmech:GOLD.cfec381b0d.

Poirier et al. compared 30 laboratory tanks containing seawater from the Bideford River, Prince Edward Island. Fifteen tanks received the sediment treatment and 15 served as controls. The authors counted newly settled eastern oysters (Crassostrea virginica) on empty shells placed on the tank bottom. Mean density was 10.3 ± 3.5 spat per 10 cm² of bottom shell with sediment and 31.1 ± 5.4 without sediment (mean ± SE). The authors reported a significant sediment main effect on total density. The suspended collector main effect and the collector-by-sediment interaction were nonsignificant. The authors report that most of the decline in settlement on bottom shells occurred on the upper shell surface. Settlement on the underside was less affected. The published section gives this comparison qualitatively.

## Findings

### F1: A tank experiment directly measured the sediment response of newly settled oyster spat

minor / open / confirmed; issue key: gulf-canada-oyster-spat-siltation.

Poirier et al. compared 30 laboratory tanks containing seawater from the Bideford River, Prince Edward Island. Fifteen tanks received the sediment treatment and 15 served as controls. The authors counted newly settled eastern oysters (Crassostrea virginica) on empty shells placed on the tank bottom. Mean density was 10.3 ± 3.5 spat per 10 cm² of bottom shell with sediment and 31.1 ± 5.4 without sediment (mean ± SE). The authors reported a significant sediment main effect on total density. The suspended collector main effect and the collector-by-sediment interaction were nonsignificant. The authors report that most of the decline in settlement on bottom shells occurred on the upper shell surface. Settlement on the underside was less affected. The published section gives this comparison qualitatively.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured effect of siltation on attached eastern oyster spat density and the observed difference between shell surfaces.

- Preserve the frozen source path, the two GOLD nodes, the definition and existing life-stage cross-reference.
- Distinguish endpoint density, qualitative shell-side differences and proposed settlement mechanisms.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/spat.yaml; Native identity and source attestation | supports | The frozen GOLD path identifies bivalve spat under molluscan larvae. Its two nodes have zero organism, biosample and study counts. The tank experiment independently documents a juvenile host-stage example within the maintained definition. |
| E2 | https://doi.org/10.1016/j.marenvres.2021.105432; Spat settlement experiment, Fig. 1; abstract | supports | Poirier et al. compared 30 laboratory tanks containing seawater from the Bideford River, Prince Edward Island. Fifteen tanks received the sediment treatment and 15 served as controls. The authors counted newly settled eastern oysters (Crassostrea virginica) on empty shells placed on the tank bottom. |
| E3 | https://doi.org/10.1016/j.marenvres.2021.105432; Effect of collectors and sediment on total spat density on bottom shells, Fig. 2 and Table 1 | supports | Mean density was 10.3 ± 3.5 spat per 10 cm² of bottom shell with sediment and 31.1 ± 5.4 without sediment (mean ± SE). The authors reported a significant sediment main effect on total density. The suspended collector main effect and the collector-by-sediment interaction were nonsignificant. |
| E4 | https://doi.org/10.1016/j.marenvres.2021.105432; Effects of sediment and shell side on bottom shell spat density; abstract | supports | The authors report that most of the decline in settlement on bottom shells occurred on the upper shell surface. Settlement on the underside was less affected. The published section gives this comparison qualitatively. |

## Limits And Additional Notes

- Tank allocation was 15 per sediment arm. The accessible publisher Methods and Results establish the comparison and endpoint. They do not establish the exact time from exposure to counting or the randomization method. The reported units are counts per shell area.
- The treatment combined suspended and settled sediment. Reduced available shell area and altered settlement cues are authors’ interpretations. The separate adult field burial experiment involved a different life stage.
- The shell-side comparison is qualitative. The study supplies a host-stage settlement observation without measurements of associated microbial communities.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T085503Z-gulf-canada-oyster-spat-siltation
kind: record
repository: CultureBotAI/HabitatMech
title: Added sediment reduced eastern oyster spat density on bottom shells
started_at: '2026-12-17T08:53:29.799554Z'
finished_at: '2026-12-17T08:55:03.316665Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the publisher-displayed original Methods and Results
    against the source path and generated definition. A second reader independently
    confirmed the tank allocation, shell compartment, density means, error convention
    and statistical scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Sediment addition reduced the density of newly settled eastern oysters on
  empty bottom shells in laboratory tanks. The strongest reduction occurred on the
  upper shell surfaces.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/spat.yaml
    sha256: 814bf3b3f80c2b120f6a17e1ec3e33bf3ea9e1d2e2929a389342b7c6adc6382e
    role: target
targets:
- target_id: habitatmech:GOLD.cfec381b0d
  label: bivalve spat-associated environment
  path: data/habitats/host_associated/spat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spat.yaml
    role: Authoritative study graph
scope:
  description: Attached, newly settled eastern oysters on bottom shells in a controlled
    tank siltation comparison.
  selection: The frozen GOLD path identifies bivalve spat under molluscan larvae.
    Its two nodes have zero organism, biosample and study counts. The tank experiment
    independently documents a juvenile host-stage example within the maintained definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cfec381b0d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/spat.yaml
  locator: Native identity and source attestation
  summary: The frozen GOLD path identifies bivalve spat under molluscan larvae. Its
    two nodes have zero organism, biosample and study counts. The tank experiment
    independently documents a juvenile host-stage example within the maintained definition.
  snapshot_sha256: 814bf3b3f80c2b120f6a17e1ec3e33bf3ea9e1d2e2929a389342b7c6adc6382e
  accessed_at: '2026-12-17T08:55:03.316665Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.marenvres.2021.105432
  locator: Spat settlement experiment, Fig. 1; abstract
  summary: Poirier et al. compared 30 laboratory tanks containing seawater from the
    Bideford River, Prince Edward Island. Fifteen tanks received the sediment treatment
    and 15 served as controls. The authors counted newly settled eastern oysters (Crassostrea
    virginica) on empty shells placed on the tank bottom.
  snapshot_sha256: 7f4fdda246ff1e9695b00698edb77c4d031570284be3d47e87511c15a9d136e6
  accessed_at: '2026-12-17T08:55:03.316665Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.marenvres.2021.105432
  locator: Effect of collectors and sediment on total spat density on bottom shells,
    Fig. 2 and Table 1
  summary: Mean density was 10.3 ± 3.5 spat per 10 cm² of bottom shell with sediment
    and 31.1 ± 5.4 without sediment (mean ± SE). The authors reported a significant
    sediment main effect on total density. The suspended collector main effect and
    the collector-by-sediment interaction were nonsignificant.
  snapshot_sha256: 7f4fdda246ff1e9695b00698edb77c4d031570284be3d47e87511c15a9d136e6
  accessed_at: '2026-12-17T08:55:03.316665Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.marenvres.2021.105432
  locator: Effects of sediment and shell side on bottom shell spat density; abstract
  summary: The authors report that most of the decline in settlement on bottom shells
    occurred on the upper shell surface. Settlement on the underside was less affected.
    The published section gives this comparison qualitatively.
  snapshot_sha256: 7f4fdda246ff1e9695b00698edb77c4d031570284be3d47e87511c15a9d136e6
  accessed_at: '2026-12-17T08:55:03.316665Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/spat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gulf-canada-oyster-spat-siltation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gulf-canada-oyster-spat-siltation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gulf-canada-oyster-spat-siltation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effect of tank siltation on newly settled eastern oyster spat
  outcome: supported
  summary: Poirier et al. compared 30 laboratory tanks containing seawater from the
    Bideford River, Prince Edward Island. Fifteen tanks received the sediment treatment
    and 15 served as controls. The authors counted newly settled eastern oysters (Crassostrea
    virginica) on empty shells placed on the tank bottom. Mean density was 10.3 ±
    3.5 spat per 10 cm² of bottom shell with sediment and 31.1 ± 5.4 without sediment
    (mean ± SE). The authors reported a significant sediment main effect on total
    density. The suspended collector main effect and the collector-by-sediment interaction
    were nonsignificant. The authors report that most of the decline in settlement
    on bottom shells occurred on the upper shell surface. Settlement on the underside
    was less affected. The published section gives this comparison qualitatively.
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: gulf-canada-oyster-spat-siltation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A tank experiment directly measured the sediment response of newly settled
    oyster spat
  description: Poirier et al. compared 30 laboratory tanks containing seawater from
    the Bideford River, Prince Edward Island. Fifteen tanks received the sediment
    treatment and 15 served as controls. The authors counted newly settled eastern
    oysters (Crassostrea virginica) on empty shells placed on the tank bottom. Mean
    density was 10.3 ± 3.5 spat per 10 cm² of bottom shell with sediment and 31.1
    ± 5.4 without sediment (mean ± SE). The authors reported a significant sediment
    main effect on total density. The suspended collector main effect and the collector-by-sediment
    interaction were nonsignificant. The authors report that most of the decline in
    settlement on bottom shells occurred on the upper shell surface. Settlement on
    the underside was less affected. The published section gives this comparison qualitatively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spat.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured effect of siltation on attached eastern oyster spat
    density and the observed difference between shell surfaces.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the frozen source path, the two GOLD nodes, the definition and existing
    life-stage cross-reference.
  - Distinguish endpoint density, qualitative shell-side differences and proposed
    settlement mechanisms.
  target_ids:
  - habitatmech:GOLD.cfec381b0d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spat.yaml
    role: Authoritative study graph
limitations:
- Tank allocation was 15 per sediment arm. The accessible publisher Methods and Results
  establish the comparison and endpoint. They do not establish the exact time from
  exposure to counting or the randomization method. The reported units are counts
  per shell area.
- The treatment combined suspended and settled sediment. Reduced available shell area
  and altered settlement cues are authors’ interpretations. The separate adult field
  burial experiment involved a different life stage.
- The shell-side comparison is qualitative. The study supplies a host-stage settlement
  observation without measurements of associated microbial communities.
related_reviews: []
```
