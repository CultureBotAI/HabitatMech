# Leonardite solubilization by extracellular fungal fractions and iron-binding compounds

- Review: 20261217T224001Z-leonardite-coal-solubilization-by-fungal-products
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:38:01.076710Z
- Finished UTC: 2026-12-17T22:40:01.569712Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fredrickson and colleagues tested water-soluble products released from leonardite, an oxidized low-rank coal, after contact with cell-free material from Trametes versicolor cultures. Among the ultrafiltered fractions of the fungal culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity. Little activity remained in the fractions above 5,000. Adding ferric sulfate to the fungal filtrate assay suppressed solubilization. At the lowest ferric sulfate concentration tested, activity fell by nearly a factor of ten.

## Scope And Provenance

Engineered cell-free fungal assay of leonardite and matched reference chelator assays.

Selection: A construction or engineered biotransformation system in which lignite, subbituminous, or bituminous coal is biologically depolymerized and solubilized by ligninolytic fungi and coal-degrading bacteria.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3892ec1c72 | data/habitats/engineered/microbial_solubilization_of_coal.yaml | generated | coal biosolubilization environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3892ec1c72 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3892ec1c72 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3892ec1c72 | The native validation passed. |

## Scientific And Domain Assessments

### Leonardite solubilization by extracellular fungal fractions and iron-binding compounds

evidence: supported. Targets: habitatmech:GOLD.3892ec1c72.

Fredrickson and colleagues tested water-soluble products released from leonardite, an oxidized low-rank coal, after contact with cell-free material from Trametes versicolor cultures. Among the ultrafiltered fractions of the fungal culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity. Little activity remained in the fractions above 5,000. Adding ferric sulfate to the fungal filtrate assay suppressed solubilization. At the lowest ferric sulfate concentration tested, activity fell by nearly a factor of ten. The reference iron-binding compounds desferrioxamine mesylate and EDTA each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble material. In a separate reference assay using desferrioxamine, ferric sulfate addition reduced the measured solubilization by 37%. The investigators varied ferric sulfate in the leonardite assay containing fungal filtrate and determined the mass of coal solubilized.

## Findings

### F1: Leonardite solubilization by extracellular fungal fractions and iron-binding compounds

minor / open / confirmed; issue key: leonardite-coal-solubilization-by-fungal-products.

Fredrickson and colleagues tested water-soluble products released from leonardite, an oxidized low-rank coal, after contact with cell-free material from Trametes versicolor cultures. Among the ultrafiltered fractions of the fungal culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity. Little activity remained in the fractions above 5,000. Adding ferric sulfate to the fungal filtrate assay suppressed solubilization. At the lowest ferric sulfate concentration tested, activity fell by nearly a factor of ten. The reference iron-binding compounds desferrioxamine mesylate and EDTA each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble material. In a separate reference assay using desferrioxamine, ferric sulfate addition reduced the measured solubilization by 37%. The investigators varied ferric sulfate in the leonardite assay containing fungal filtrate and determined the mass of coal solubilized.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study comparisons with their measurement conditions and evidence type.

- Retain the experimental distinction between fungal filtrate and reference chelators.
- Keep the chemical identity of the fungal component open.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/microbial_solubilization_of_coal.yaml; Native identity and source attestation | supports | A construction or engineered biotransformation system in which lignite, subbituminous, or bituminous coal is biologically depolymerized and solubilized by ligninolytic fungi and coal-degrading bacteria. |
| E2 | https://doi.org/10.1007/BF01578100; Methods, coal identity and gravimetric solubilization assay | supports | Fredrickson and colleagues tested water-soluble products released from leonardite, an oxidized low-rank coal, after contact with cell-free material from Trametes versicolor cultures. |
| E3 | https://doi.org/10.1007/BF01578100; Results, ultrafiltration fractions and Figure 2 | supports | Among the ultrafiltered fractions of the fungal culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity. Little activity remained in the fractions above 5,000. |
| E4 | https://doi.org/10.1007/BF01578100; Results, ferric sulfate addition and Figure 3 | supports | Adding ferric sulfate to the fungal filtrate assay suppressed solubilization. At the lowest ferric sulfate concentration tested, activity fell by nearly a factor of ten. |
| E5 | https://doi.org/10.1007/BF01578100; Results and Figure 4, comparison of iron-binding compounds | supports | The reference iron-binding compounds desferrioxamine mesylate and EDTA each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble material. |
| E6 | https://doi.org/10.1007/BF01578100; Results following Figure 4, ferric sulfate in the desferrioxamine comparison | supports | In a separate reference assay using desferrioxamine, ferric sulfate addition reduced the measured solubilization by 37%. |
| E7 | https://doi.org/10.1007/BF01578100; Figure 3, filtrate comparison across ferric sulfate concentrations | supports | The investigators varied ferric sulfate in the leonardite assay containing fungal filtrate and determined the mass of coal solubilized. |

## Limits And Additional Notes

- Leonardite is an oxidized lignite. The experiment does not establish equivalent rates in other coal classes.
- The chemical identity of the active fungal material was unresolved. The evidence supports a size fraction and an iron effect.
- The independent laboratory system provides study evidence. GOLD lists three hierarchy nodes with zero direct organism, study or BioSample assertions for this path.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T224001Z-leonardite-coal-solubilization-by-fungal-products
kind: record
repository: CultureBotAI/HabitatMech
title: Leonardite solubilization by extracellular fungal fractions and iron-binding
  compounds
started_at: '2026-12-17T22:38:01.076710Z'
finished_at: '2026-12-17T22:40:01.569712Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the original figures, reported direction, study material
    and experimental or observational design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fredrickson and colleagues tested water-soluble products released from leonardite,
  an oxidized low-rank coal, after contact with cell-free material from Trametes versicolor
  cultures. Among the ultrafiltered fractions of the fungal culture filtrate, the
  nominal 500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity.
  Little activity remained in the fractions above 5,000. Adding ferric sulfate to
  the fungal filtrate assay suppressed solubilization. At the lowest ferric sulfate
  concentration tested, activity fell by nearly a factor of ten.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/microbial_solubilization_of_coal.yaml
    sha256: d70297a2c6cf2e5874a26c6ee0ebb569b75231d67e1d29dbf531aff7af6234dd
    role: target
targets:
- target_id: habitatmech:GOLD.3892ec1c72
  label: coal biosolubilization environment
  path: data/habitats/engineered/microbial_solubilization_of_coal.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_solubilization_of_coal.yaml
    role: Authoritative study graph
scope:
  description: Engineered cell-free fungal assay of leonardite and matched reference
    chelator assays.
  selection: A construction or engineered biotransformation system in which lignite,
    subbituminous, or bituminous coal is biologically depolymerized and solubilized
    by ligninolytic fungi and coal-degrading bacteria.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3892ec1c72
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/microbial_solubilization_of_coal.yaml
  locator: Native identity and source attestation
  summary: A construction or engineered biotransformation system in which lignite,
    subbituminous, or bituminous coal is biologically depolymerized and solubilized
    by ligninolytic fungi and coal-degrading bacteria.
  snapshot_sha256: d70297a2c6cf2e5874a26c6ee0ebb569b75231d67e1d29dbf531aff7af6234dd
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Methods, coal identity and gravimetric solubilization assay
  summary: Fredrickson and colleagues tested water-soluble products released from
    leonardite, an oxidized low-rank coal, after contact with cell-free material from
    Trametes versicolor cultures.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Results, ultrafiltration fractions and Figure 2
  summary: Among the ultrafiltered fractions of the fungal culture filtrate, the nominal
    500–1,000 molecular-weight fraction had the greatest coal-solubilizing activity.
    Little activity remained in the fractions above 5,000.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Results, ferric sulfate addition and Figure 3
  summary: Adding ferric sulfate to the fungal filtrate assay suppressed solubilization.
    At the lowest ferric sulfate concentration tested, activity fell by nearly a factor
    of ten.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Results and Figure 4, comparison of iron-binding compounds
  summary: The reference iron-binding compounds desferrioxamine mesylate and EDTA
    each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble
    material.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Results following Figure 4, ferric sulfate in the desferrioxamine comparison
  summary: In a separate reference assay using desferrioxamine, ferric sulfate addition
    reduced the measured solubilization by 37%.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/BF01578100
  locator: Figure 3, filtrate comparison across ferric sulfate concentrations
  summary: The investigators varied ferric sulfate in the leonardite assay containing
    fungal filtrate and determined the mass of coal solubilized.
  snapshot_sha256: 9e768eadf60d1bea6d834906d523e6419f6c959ebc94ed4fbb1bef38880e2514
  accessed_at: '2026-12-17T22:40:01.569712Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/microbial_solubilization_of_coal.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/leonardite-coal-solubilization-by-fungal-products/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/leonardite-coal-solubilization-by-fungal-products/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/leonardite-coal-solubilization-by-fungal-products/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Leonardite solubilization by extracellular fungal fractions and iron-binding
    compounds
  outcome: supported
  summary: Fredrickson and colleagues tested water-soluble products released from
    leonardite, an oxidized low-rank coal, after contact with cell-free material from
    Trametes versicolor cultures. Among the ultrafiltered fractions of the fungal
    culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest
    coal-solubilizing activity. Little activity remained in the fractions above 5,000.
    Adding ferric sulfate to the fungal filtrate assay suppressed solubilization.
    At the lowest ferric sulfate concentration tested, activity fell by nearly a factor
    of ten. The reference iron-binding compounds desferrioxamine mesylate and EDTA
    each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble
    material. In a separate reference assay using desferrioxamine, ferric sulfate
    addition reduced the measured solubilization by 37%. The investigators varied
    ferric sulfate in the leonardite assay containing fungal filtrate and determined
    the mass of coal solubilized.
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: leonardite-coal-solubilization-by-fungal-products
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Leonardite solubilization by extracellular fungal fractions and iron-binding
    compounds
  description: Fredrickson and colleagues tested water-soluble products released from
    leonardite, an oxidized low-rank coal, after contact with cell-free material from
    Trametes versicolor cultures. Among the ultrafiltered fractions of the fungal
    culture filtrate, the nominal 500–1,000 molecular-weight fraction had the greatest
    coal-solubilizing activity. Little activity remained in the fractions above 5,000.
    Adding ferric sulfate to the fungal filtrate assay suppressed solubilization.
    At the lowest ferric sulfate concentration tested, activity fell by nearly a factor
    of ten. The reference iron-binding compounds desferrioxamine mesylate and EDTA
    each solubilized leonardite. The 8-hydroxyquinoline comparison produced less soluble
    material. In a separate reference assay using desferrioxamine, ferric sulfate
    addition reduced the measured solubilization by 37%. The investigators varied
    ferric sulfate in the leonardite assay containing fungal filtrate and determined
    the mass of coal solubilized.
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
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_solubilization_of_coal.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study comparisons with their measurement conditions and evidence
    type.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the experimental distinction between fungal filtrate and reference chelators.
  - Keep the chemical identity of the fungal component open.
  target_ids:
  - habitatmech:GOLD.3892ec1c72
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_solubilization_of_coal.yaml
    role: Authoritative study graph
limitations:
- Leonardite is an oxidized lignite. The experiment does not establish equivalent
  rates in other coal classes.
- The chemical identity of the active fungal material was unresolved. The evidence
  supports a size fraction and an iron effect.
- The independent laboratory system provides study evidence. GOLD lists three hierarchy
  nodes with zero direct organism, study or BioSample assertions for this path.
related_reviews: []
```
