# Assayed catalytic activities in Choachí páramo soil

- Review: 20261217T111535Z-choachi-paramo-soil-assay-node-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:13:26.991196Z
- Finished UTC: 2026-12-17T11:15:35.738732Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Classify the three potential hydrolase activities assayed in Choachí soil as molecular functions. Each dependent measurement quantifies an enzyme-catalyzed reaction under the assay conditions.

## Scope And Provenance

Three existing enzyme activity nodes in one of four native páramo soil graphs.

Selection: The prior field study graph contains the three potential hydrolase activity endpoints. The other three study graphs are outside this correction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ea231d076bd6010fedb9d6922f188df280234f5a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |

## Scientific And Domain Assessments

### Representation of potential soil enzyme activity

evidence: supported. Targets: habitatmech:GOLD.f792fe3780.

Urease was assayed from substrate-derived nitrogen per gram dry soil over two hours. The β-glucosidase and alkaline phosphatase assays measured p-nitrophenol released per gram dry soil per hour. Each endpoint is a catalytic activity under laboratory conditions. The field comparison describes the land use of each soil sample. The alkaline phosphatase comparison retains its null result. These assays did not quantify field cycling rates or identify a particular enzyme-producing taxon.

## Findings

### F1: Three measured catalytic activities have the broader biological-process type

minor / open / confirmed; issue key: choachi-paramo-soil-assay-node-types.

Classify the three potential hydrolase activities assayed in Choachí soil as molecular functions. Each dependent measurement quantifies an enzyme-catalyzed reaction under the assay conditions.

## Recommended Actions And Acceptance Checks

### ACT1

Retype the three potential soil hydrolase activities as MOLECULAR_FUNCTION.

- Check that precisely the three assayed activity node types change.
- Verify all four edges, the null comparison and the remaining study graphs byte for byte.
- Run the actual one-owner canary and strict evidence validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalGraphNodeTypeEnum: MOLECULAR_FUNCTION and BIOLOGICAL_PROCESS | supports | The native enum defines MOLECULAR_FUNCTION as a molecular activity or function. Each graph endpoint directly names a catalytic activity. |
| E2 | https://doi.org/10.15446/acag.v69n2.82206; Analysis of enzymatic activities and Figure 4A, D and E | supports | Urease was assayed from substrate-derived nitrogen per gram dry soil over two hours. The β-glucosidase and alkaline phosphatase assays measured p-nitrophenol released per gram dry soil per hour. Each endpoint is a catalytic activity under laboratory conditions. The field comparison describes the land use of each soil sample. The alkaline phosphatase comparison retains its null result. These assays did not quantify field cycling rates or identify a particular enzyme-producing taxon. |
| E3 | reviews/structured/20261217T104903Z-choachi-paramo-soil-hydrolases/review.yaml; Earlier field study assessment, measurements and limitations | supports | The earlier review records three operational soil enzyme activities and an observational comparison of land use across two elevations. |

## Limits And Additional Notes

- Land use was observed at sampled field sites and enzyme activity was assayed after collection. The study provides no independent causal attribution for differences between sites or estimate of ambient soil nutrient flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111535Z-choachi-paramo-soil-assay-node-types
kind: record
repository: CultureBotAI/HabitatMech
title: Assayed catalytic activities in Choachí páramo soil
started_at: '2026-12-17T11:13:26.991196Z'
finished_at: '2026-12-17T11:15:35.738732Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original laboratory measurements, Figure 4, the prior scientific
    record and the graph-node enum definitions were checked independently of the initial
    graph classification.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Classify the three potential hydrolase activities assayed in Choachí soil
  as molecular functions. Each dependent measurement quantifies an enzyme-catalyzed
  reaction under the assay conditions.
source:
  git_revision: ea231d076bd6010fedb9d6922f188df280234f5a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: 538cb3983f769098b62bc4014fb73bc448c1ebd46c37de2a8c17cad5aaad4d29
    role: target
  - path: reviews/structured/20261217T104903Z-choachi-paramo-soil-hydrolases/review.yaml
    sha256: b678164bd93d1c65dfad4881f660273fdb4e633081e366935b8157c36ba31660
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.f792fe3780
  label: paramo soil
  path: data/habitats/terrestrial/paramo_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
scope:
  description: Three existing enzyme activity nodes in one of four native páramo soil
    graphs.
  selection: The prior field study graph contains the three potential hydrolase activity
    endpoints. The other three study graphs are outside this correction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f792fe3780
evidence:
- evidence_id: E1
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: 'CausalGraphNodeTypeEnum: MOLECULAR_FUNCTION and BIOLOGICAL_PROCESS'
  summary: The native enum defines MOLECULAR_FUNCTION as a molecular activity or function.
    Each graph endpoint directly names a catalytic activity.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-17T11:15:35.738732Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Analysis of enzymatic activities and Figure 4A, D and E
  summary: Urease was assayed from substrate-derived nitrogen per gram dry soil over
    two hours. The β-glucosidase and alkaline phosphatase assays measured p-nitrophenol
    released per gram dry soil per hour. Each endpoint is a catalytic activity under
    laboratory conditions. The field comparison describes the land use of each soil
    sample. The alkaline phosphatase comparison retains its null result. These assays
    did not quantify field cycling rates or identify a particular enzyme-producing
    taxon.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-17T11:15:35.738732Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261217T104903Z-choachi-paramo-soil-hydrolases/review.yaml
  locator: Earlier field study assessment, measurements and limitations
  summary: The earlier review records three operational soil enzyme activities and
    an observational comparison of land use across two elevations.
  snapshot_sha256: b678164bd93d1c65dfad4881f660273fdb4e633081e366935b8157c36ba31660
  accessed_at: '2026-12-17T11:15:35.738732Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paramo_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/choachi-paramo-soil-assay-node-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/choachi-paramo-soil-assay-node-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/choachi-paramo-soil-assay-node-types/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Representation of potential soil enzyme activity
  outcome: supported
  summary: Urease was assayed from substrate-derived nitrogen per gram dry soil over
    two hours. The β-glucosidase and alkaline phosphatase assays measured p-nitrophenol
    released per gram dry soil per hour. Each endpoint is a catalytic activity under
    laboratory conditions. The field comparison describes the land use of each soil
    sample. The alkaline phosphatase comparison retains its null result. These assays
    did not quantify field cycling rates or identify a particular enzyme-producing
    taxon.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: choachi-paramo-soil-assay-node-types
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Three measured catalytic activities have the broader biological-process type
  description: Classify the three potential hydrolase activities assayed in Choachí
    soil as molecular functions. Each dependent measurement quantifies an enzyme-catalyzed
    reaction under the assay conditions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retype the three potential soil hydrolase activities as MOLECULAR_FUNCTION.
  finding_ids:
  - F1
  acceptance_checks:
  - Check that precisely the three assayed activity node types change.
  - Verify all four edges, the null comparison and the remaining study graphs byte
    for byte.
  - Run the actual one-owner canary and strict evidence validation.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
limitations:
- Land use was observed at sampled field sites and enzyme activity was assayed after
  collection. The study provides no independent causal attribution for differences
  between sites or estimate of ambient soil nutrient flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T104903Z-choachi-paramo-soil-hydrolases
  relationship: Rechecks the typing of the three published enzyme assays in the earlier
    scientific graph.
```
