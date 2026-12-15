# Ammoniacal nitrogen in freshly mixed beef-cattle feces and urine

- Review: 20261215T205807Z-fresh-cattle-manure-ammoniacal-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T20:56:35.211732Z
- Finished UTC: 2026-12-15T20:58:07.231850Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A laboratory time course on authentic, recently excreted cattle feces and urine measures the rise of total ammoniacal nitrogen in manure above the initial fecal and urinary contributions.

## Scope And Provenance

The cattle fresh-manure time course in Dai and Karring (2014), Figure 3B.

Selection: A primary assay of combined feces and urine collected at excretion directly matches the native waste material and has a quantitative agricultural nitrogen endpoint.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e68bf4e281 | data/habitats/engineered/fresh_manure.yaml | generated | fresh manure |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.e68bf4e281 | Native record validation passed. |
| Proposed overlay | passed | True | habitatmech:GOLD.e68bf4e281 | The three-node, two-edge overlay passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.e68bf4e281 | Projected strict validation passed. |
| Native corpus projection | passed | True | habitatmech:GOLD.e68bf4e281 | Only this target changed across 3,218 concepts and all paths were preserved. |

## Scientific And Domain Assessments

### Directly collected excreta

identity: supported. Targets: habitatmech:GOLD.e68bf4e281.

The native habitat supplies the experimental material. The five contributors formed a pool. Three experimental replicates characterize the pooled preparation, and the experiment does not identify the source organisms.

### Concentration above the starting baseline

graph: supported. Targets: habitatmech:GOLD.e68bf4e281.

The time course supports accumulation of TAN in the manure. The plotted concentrations, five-minute rate and fitted plateau have separate meanings. The experiment did not measure gas emissions or nitrogen delivery to soil.

### Neighboring material and candidate

representation: supported. Targets: habitatmech:GOLD.e68bf4e281.

The source gives a material-level example without resolving the October ontology candidate or the source parent. The separate ENVO fresh-animal-manure graph concerns a phosphorus extraction after drying.

## Findings

### F1: Nitrogen accumulation in an identified fresh-manure preparation is missing

minor / open / confirmed; issue key: fresh-manure-cattle-excreta-ammoniacal-nitrogen.

The graphless record can represent the controlled laboratory time course of newly formed ammoniacal nitrogen in recently excreted cattle feces and urine.

## Recommended Actions And Acceptance Checks

### ACT1

Add the cattle fresh-manure time course and its measured nitrogen endpoint.

- Verify the fresh-material storage and assay timing, pooled/triplicate design, baseline, units and plotted versus fitted results.
- Preserve the native definition, parent, raw source, typed count, historical events and open October family.
- Force the native owner canary and compare the generated result with the reviewed projection and actual event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/fresh_manure.yaml; GOLD animal-waste leaf and native scope | supports | The record denotes recently excreted livestock or poultry waste. Two GOLD nodes share its path and 31 assertions use the ORGANISM unit. |
| E2 | reviews/structured/20261011T102018Z-fresh_manure/review.yaml; October F1 existing-candidate-assessment | supports | The previous review asks whether the ENVO fresh animal manure candidate carries a fertilizer-use scope that precludes equivalence with this GOLD waste material. |
| E3 | https://doi.org/10.1371/journal.pone.0110402; Dai and Karring 2014, Methods pp. 2 and 4 | supports | The authors collected beef-cattle feces and urine separately at excretion before floor contact. Each material was pooled from five animals and refrigerated. The fresh assay began within two days. The cattle preparation combined feces with cattle urine (3:2 weight/volume). |
| E4 | https://doi.org/10.1371/journal.pone.0110402; Table 1 p. 3, Methods p. 4 and Fig. 3B p. 6 | supports | The triplicate laboratory time course followed a pooled preparation at 25 °C. Its calculated baseline incorporates TAN already in feces and urine. The squares in Fig. 3B show newly formed TAN above this baseline, approximately 0.09 mol/L at 8 h and near 0.14 mol/L at later observations. |
| E5 | https://doi.org/10.1371/journal.pone.0110402; Results p. 8, fresh manure subsection and Fig. 3B | supports | The authors derived an initial cattle TAN formation rate of 0.33 mmol/L/min from the 5-minute observation. A one-phase regression gave a plateau of 0.14 mol/L. The reported observations concern TAN in the material itself. |

## Limits And Additional Notes

- There was one composition of pooled cattle excreta. There was no concurrent unmixed control for this time series.
- The pig time course, frozen material and experiments with added buffered urea are separate assays. The study does not assign the response to a particular organism.
- The record’s living curation notes still cite two unrelated bibliographic identifiers, and the exact fertilizer-use scope of the current parent remains a separate curation question. This graph supplies evidence only for the identified material and nitrogen change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T205807Z-fresh-cattle-manure-ammoniacal-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Ammoniacal nitrogen in freshly mixed beef-cattle feces and urine
started_at: '2026-12-15T20:56:35.211732Z'
finished_at: '2026-12-15T20:58:07.231850Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original methods, Table 1, Fig. 3B and
    results. A second reader checked the material, time course, units and distinction
    between observed and fitted values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A laboratory time course on authentic, recently excreted cattle feces and
  urine measures the rise of total ammoniacal nitrogen in manure above the initial
  fecal and urinary contributions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/fresh_manure.yaml
    sha256: 11cf15b255159fc49a25f0d67a569c98fc8d5a9faad672d144edeffd350620a5
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261011T102018Z-fresh_manure/review.yaml
    sha256: 0c2faa9742bb3eb94d90696db5b631b0e10559f1f8fe6046efb22169887c9182
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e68bf4e281
  label: fresh manure
  path: data/habitats/engineered/fresh_manure.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fresh_manure.yaml
    role: Authoritative graph overlay for the GOLD fresh manure record
scope:
  description: The cattle fresh-manure time course in Dai and Karring (2014), Figure
    3B.
  selection: A primary assay of combined feces and urine collected at excretion directly
    matches the native waste material and has a quantitative agricultural nitrogen
    endpoint.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e68bf4e281
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/fresh_manure.yaml
  locator: GOLD animal-waste leaf and native scope
  accessed_at: '2026-12-15T20:58:07.231850Z'
  support: supports
  summary: The record denotes recently excreted livestock or poultry waste. Two GOLD
    nodes share its path and 31 assertions use the ORGANISM unit.
  snapshot_sha256: 11cf15b255159fc49a25f0d67a569c98fc8d5a9faad672d144edeffd350620a5
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261011T102018Z-fresh_manure/review.yaml
  locator: October F1 existing-candidate-assessment
  accessed_at: '2026-12-15T20:58:07.231850Z'
  support: supports
  summary: The previous review asks whether the ENVO fresh animal manure candidate
    carries a fertilizer-use scope that precludes equivalence with this GOLD waste
    material.
  snapshot_sha256: 0c2faa9742bb3eb94d90696db5b631b0e10559f1f8fe6046efb22169887c9182
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0110402
  locator: Dai and Karring 2014, Methods pp. 2 and 4
  accessed_at: '2026-12-15T20:58:07.231850Z'
  support: supports
  summary: The authors collected beef-cattle feces and urine separately at excretion
    before floor contact. Each material was pooled from five animals and refrigerated.
    The fresh assay began within two days. The cattle preparation combined feces with
    cattle urine (3:2 weight/volume).
  snapshot_sha256: 4495e6d28ed28fce055516f572a0ee52c711040258d25742a1f4520a77ec882b
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0110402
  locator: Table 1 p. 3, Methods p. 4 and Fig. 3B p. 6
  accessed_at: '2026-12-15T20:58:07.231850Z'
  support: supports
  summary: The triplicate laboratory time course followed a pooled preparation at
    25 °C. Its calculated baseline incorporates TAN already in feces and urine. The
    squares in Fig. 3B show newly formed TAN above this baseline, approximately 0.09
    mol/L at 8 h and near 0.14 mol/L at later observations.
  snapshot_sha256: 4495e6d28ed28fce055516f572a0ee52c711040258d25742a1f4520a77ec882b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0110402
  locator: Results p. 8, fresh manure subsection and Fig. 3B
  accessed_at: '2026-12-15T20:58:07.231850Z'
  support: supports
  summary: The authors derived an initial cattle TAN formation rate of 0.33 mmol/L/min
    from the 5-minute observation. A one-phase regression gave a plateau of 0.14 mol/L.
    The reported observations concern TAN in the material itself.
  snapshot_sha256: 4495e6d28ed28fce055516f572a0ee52c711040258d25742a1f4520a77ec882b
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/engineered/fresh_manure.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  summary: Native record validation passed.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/dai-manure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  summary: The three-node, two-edge overlay passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/dai-manure/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  summary: Projected strict validation passed.
- check_id: C4
  name: Native corpus projection
  command: python .temp/dai-manure/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  summary: Only this target changed across 3,218 concepts and all paths were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Directly collected excreta
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  evidence_ids:
  - E1
  - E3
  summary: The native habitat supplies the experimental material. The five contributors
    formed a pool. Three experimental replicates characterize the pooled preparation,
    and the experiment does not identify the source organisms.
- assessment_id: A2
  area: graph
  topic: Concentration above the starting baseline
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The time course supports accumulation of TAN in the manure. The plotted
    concentrations, five-minute rate and fitted plateau have separate meanings. The
    experiment did not measure gas emissions or nitrogen delivery to soil.
- assessment_id: A3
  area: representation
  topic: Neighboring material and candidate
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The source gives a material-level example without resolving the October
    ontology candidate or the source parent. The separate ENVO fresh-animal-manure
    graph concerns a phosphorus extraction after drying.
findings:
- finding_id: F1
  issue_key: fresh-manure-cattle-excreta-ammoniacal-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Nitrogen accumulation in an identified fresh-manure preparation is missing
  description: The graphless record can represent the controlled laboratory time course
    of newly formed ammoniacal nitrogen in recently excreted cattle feces and urine.
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fresh_manure.yaml
    role: Authoritative graph overlay for the GOLD fresh manure record
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add the cattle fresh-manure time course and its measured nitrogen endpoint.
  target_ids:
  - habitatmech:GOLD.e68bf4e281
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fresh_manure.yaml
    role: Authoritative graph overlay for the GOLD fresh manure record
  acceptance_checks:
  - Verify the fresh-material storage and assay timing, pooled/triplicate design,
    baseline, units and plotted versus fitted results.
  - Preserve the native definition, parent, raw source, typed count, historical events
    and open October family.
  - Force the native owner canary and compare the generated result with the reviewed
    projection and actual event.
limitations:
- There was one composition of pooled cattle excreta. There was no concurrent unmixed
  control for this time series.
- The pig time course, frozen material and experiments with added buffered urea are
  separate assays. The study does not assign the response to a particular organism.
- The record’s living curation notes still cite two unrelated bibliographic identifiers,
  and the exact fertilizer-use scope of the current parent remains a separate curation
  question. This graph supplies evidence only for the identified material and nitrogen
  change.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T102018Z-fresh_manure
  relationship: Existing open assessment of the fertilizer-use scope of the ENVO candidate.
```
