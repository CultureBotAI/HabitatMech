# Mineral association, enzymatic glucose release and dissolved carbon mobilization in soil materials

- Review: 20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:28:49.409899Z
- Finished UTC: 2026-12-18T12:30:24.819962Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Enzymatic hydrolysis released glucose from forest soil solutions. Release differed among mineral-associated and dissolved fractions of beech-litter material, with a statistically unresolved comparison for the two soil solutions. Active enzyme addition increased dissolved carbon in peat filtrates relative to an inactivated enzyme control.

## Scope And Provenance

Two edges in the soil pore and organic matter graph concern the access of enzymes to organic matter and their contribution to carbon turnover.

Selection: The mineral-access edge cites an aggregate crushing assay. The enzyme-turnover edge cites a synthesis. Primary observations on field-derived substrates provide measured magnitudes and limits for each.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 957dd6c04ae69ee82f4de5453aaac95c5e3ae4b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Experiments measuring carbon released by added enzymes from forest-derived dissolved material and peat

evidence: supported. Targets: ENVO:00001998.

Lenhardt et al., Table 1. In material derived from beech litter, glucose release was 18.0 mg per g C from the initial dissolved material and 5.2 mg per g C from material co-precipitated with short-range ordered aluminosilicates. The fractions differed in the within-source Tukey comparison (P &lt; 0.05). For solutions collected at two depths in one forest Cambisol, topsoil and subsoil means were 1.4 and 5.1 mg per g C for the initial material and zero for both co-precipitates. The respective soil fractions shared a test letter. Dissolved and co-precipitated fractions were assayed for two and four hours, respectively, in triplicate. Mineral formation also changed the composition of the recovered fractions. The measured endpoint was glucose accessible to the added enzyme. Lenhardt et al., Table 1 and Results. After β-glucosidase addition, dissolved organic matter from forest topsoil solution released 1.4 mg glucose per g C in two hours and 13.8 mg per g C in four hours. Subsoil solution released 5.1 mg per g C at two hours. Both initial soil solutions contained less than 0.4 mg glucose/L in enzyme-free controls. The authors corrected release for background glucose and glucose loss in spiked controls. Triplicate assays used soil solutions from one forest Cambisol. These measurements quantify hydrolysis of extracted dissolved material. Kang et al., Fig. 5. After 18 hours, peat slurries receiving active phenol oxidase at the highest tested level had approximately 9.6 µg dissolved organic C per g soil in the filtrate, compared with 5.0 after the same amount of heat-inactivated enzyme and near zero with water alone. All three had different DOC significance letters. The lower active treatments shared the inactivated-enzyme letter. The study used three laboratory replicates per treatment. Its figure leaves the error-bar statistic and the moisture basis of soil mass unspecified. The endpoint measures mobilized dissolved carbon. Conversion of this carbon to CO₂ was outside this comparison.

## Findings

### F1: The soil synthesis lacks measured enzymatic release and a tested mineral-association contrast

minor / open / confirmed; issue key: root-soil-mineral-association-and-peat-enzyme-responses.

Measurements of hydrolysis in recovered mineral-associated fractions and carbon mobilization in peat constrain two steps in the synthesis. The evidence needs the different substrate sources, assay times and controls.

## Recommended Actions And Acceptance Checks

### ACT1

Add the primary mineral-association and enzyme-addition results to the two existing edges, retaining their conditional directions and distinguishing measured carbon release from downstream mineralization.

- Preserve all graph and edge identifiers, all nodes and all earlier evidence.
- Verify glucose and dissolved-carbon units, assay times, treatment-specific comparators, source materials and significance letters in the two originals.
- Verify the changes in the authoritative input and regenerated record and validate all cited evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; Soil pore organic-matter microhabitats, mineral-access and enzyme-turnover edges | supports | The eight-edge graph assigns review evidence to enzyme action and distinguishes the earlier aggregate respiration study from mineral sorption. |
| E2 | reviews/structured/20261218T120246Z-bunny-field-soil-pore-water-distribution/review.yaml; Preceding Bunny field soil review | supports | The previous review documented pore-water occupancy. Its contribution and all prior synthesis evidence are retained. |
| E3 | DOI:10.1111/ejss.13421; Lenhardt et al. (2023), Table 1 and Results §§2–3 | supports | Lenhardt et al., Table 1. In material derived from beech litter, glucose release was 18.0 mg per g C from the initial dissolved material and 5.2 mg per g C from material co-precipitated with short-range ordered aluminosilicates. The fractions differed in the within-source Tukey comparison (P &lt; 0.05). For solutions collected at two depths in one forest Cambisol, topsoil and subsoil means were 1.4 and 5.1 mg per g C for the initial material and zero for both co-precipitates. The respective soil fractions shared a test letter. Dissolved and co-precipitated fractions were assayed for two and four hours, respectively, in triplicate. Mineral formation also changed the composition of the recovered fractions. The measured endpoint was glucose accessible to the added enzyme. |
| E4 | PMID:30228259; Kang et al. (2018), Fig. 5 and laboratory enzyme-manipulation Results and Methods | supports | Kang et al., Fig. 5. After 18 hours, peat slurries receiving active phenol oxidase at the highest tested level had approximately 9.6 µg dissolved organic C per g soil in the filtrate, compared with 5.0 after the same amount of heat-inactivated enzyme and near zero with water alone. All three had different DOC significance letters. The lower active treatments shared the inactivated-enzyme letter. The study used three laboratory replicates per treatment. Its figure leaves the error-bar statistic and the moisture basis of soil mass unspecified. The endpoint measures mobilized dissolved carbon. Conversion of this carbon to CO₂ was outside this comparison. |

## Limits And Additional Notes

- Samples came from one forest Cambisol and the assays used three laboratory replicates. Initial and co-precipitated fractions had different incubation lengths and compositions. The direct soil-fraction test was inconclusive.
- The 18-hour peat assay used three laboratory replicates. The published panel leaves the source-core count, soil moisture basis and error-bar definition unspecified. Carbon fate after mobilization was not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses
kind: record
repository: CultureBotAI/HabitatMech
title: Mineral association, enzymatic glucose release and dissolved carbon mobilization
  in soil materials
started_at: '2026-12-18T12:28:49.409899Z'
finished_at: '2026-12-18T12:30:24.819962Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the numerical contrasts, treatment
    units, source material, null comparisons and separation of dissolved-carbon release
    from mineralization.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Enzymatic hydrolysis released glucose from forest soil solutions. Release
  differed among mineral-associated and dissolved fractions of beech-litter material,
  with a statistically unresolved comparison for the two soil solutions. Active enzyme
  addition increased dissolved carbon in peat filtrates relative to an inactivated
  enzyme control.
source:
  git_revision: 957dd6c04ae69ee82f4de5453aaac95c5e3ae4b4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 0e3476552a6dbaa8d539ffd911f1e28b26635f434f2034a1c32cf4830c9ab4f3
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T120246Z-bunny-field-soil-pore-water-distribution/review.yaml
    sha256: 0ecaaeba0a5fc7f7bbb4272ca8a98c339c7ad4ddcfab402b9b56c7dbe62c3c09
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: Two edges in the soil pore and organic matter graph concern the access
    of enzymes to organic matter and their contribution to carbon turnover.
  selection: The mineral-access edge cites an aggregate crushing assay. The enzyme-turnover
    edge cites a synthesis. Primary observations on field-derived substrates provide
    measured magnitudes and limits for each.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: Soil pore organic-matter microhabitats, mineral-access and enzyme-turnover
    edges
  summary: The eight-edge graph assigns review evidence to enzyme action and distinguishes
    the earlier aggregate respiration study from mineral sorption.
  snapshot_sha256: 618b27c73ecd591f31dac444638c838f151c5ebb654f6a566cdbb0644fdbe1ad
  accessed_at: '2026-12-18T12:30:24.819962Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T120246Z-bunny-field-soil-pore-water-distribution/review.yaml
  locator: Preceding Bunny field soil review
  summary: The previous review documented pore-water occupancy. Its contribution and
    all prior synthesis evidence are retained.
  snapshot_sha256: 0ecaaeba0a5fc7f7bbb4272ca8a98c339c7ad4ddcfab402b9b56c7dbe62c3c09
  accessed_at: '2026-12-18T12:30:24.819962Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/ejss.13421
  locator: Lenhardt et al. (2023), Table 1 and Results §§2–3
  summary: Lenhardt et al., Table 1. In material derived from beech litter, glucose
    release was 18.0 mg per g C from the initial dissolved material and 5.2 mg per
    g C from material co-precipitated with short-range ordered aluminosilicates. The
    fractions differed in the within-source Tukey comparison (P < 0.05). For solutions
    collected at two depths in one forest Cambisol, topsoil and subsoil means were
    1.4 and 5.1 mg per g C for the initial material and zero for both co-precipitates.
    The respective soil fractions shared a test letter. Dissolved and co-precipitated
    fractions were assayed for two and four hours, respectively, in triplicate. Mineral
    formation also changed the composition of the recovered fractions. The measured
    endpoint was glucose accessible to the added enzyme.
  snapshot_sha256: 2ed9aefd4e80c823beff8df239ca4d45a4bc4152c305e4f2d2ff6c7a2ef14e89
  accessed_at: '2026-12-18T12:30:24.819962Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:30228259
  locator: Kang et al. (2018), Fig. 5 and laboratory enzyme-manipulation Results and
    Methods
  summary: Kang et al., Fig. 5. After 18 hours, peat slurries receiving active phenol
    oxidase at the highest tested level had approximately 9.6 µg dissolved organic
    C per g soil in the filtrate, compared with 5.0 after the same amount of heat-inactivated
    enzyme and near zero with water alone. All three had different DOC significance
    letters. The lower active treatments shared the inactivated-enzyme letter. The
    study used three laboratory replicates per treatment. Its figure leaves the error-bar
    statistic and the moisture basis of soil mass unspecified. The endpoint measures
    mobilized dissolved carbon. Conversion of this carbon to CO₂ was outside this
    comparison.
  snapshot_sha256: 4005b0f9adbf4f5d096d12aa71e69a2163b25940b618caa9dd87fea57e7ffe13
  accessed_at: '2026-12-18T12:30:24.819962Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/root-soil-mineral-association-and-peat-enzyme-responses/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/root-soil-mineral-association-and-peat-enzyme-responses/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/root-soil-mineral-association-and-peat-enzyme-responses/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Experiments measuring carbon released by added enzymes from forest-derived
    dissolved material and peat
  outcome: supported
  summary: Lenhardt et al., Table 1. In material derived from beech litter, glucose
    release was 18.0 mg per g C from the initial dissolved material and 5.2 mg per
    g C from material co-precipitated with short-range ordered aluminosilicates. The
    fractions differed in the within-source Tukey comparison (P < 0.05). For solutions
    collected at two depths in one forest Cambisol, topsoil and subsoil means were
    1.4 and 5.1 mg per g C for the initial material and zero for both co-precipitates.
    The respective soil fractions shared a test letter. Dissolved and co-precipitated
    fractions were assayed for two and four hours, respectively, in triplicate. Mineral
    formation also changed the composition of the recovered fractions. The measured
    endpoint was glucose accessible to the added enzyme. Lenhardt et al., Table 1
    and Results. After β-glucosidase addition, dissolved organic matter from forest
    topsoil solution released 1.4 mg glucose per g C in two hours and 13.8 mg per
    g C in four hours. Subsoil solution released 5.1 mg per g C at two hours. Both
    initial soil solutions contained less than 0.4 mg glucose/L in enzyme-free controls.
    The authors corrected release for background glucose and glucose loss in spiked
    controls. Triplicate assays used soil solutions from one forest Cambisol. These
    measurements quantify hydrolysis of extracted dissolved material. Kang et al.,
    Fig. 5. After 18 hours, peat slurries receiving active phenol oxidase at the highest
    tested level had approximately 9.6 µg dissolved organic C per g soil in the filtrate,
    compared with 5.0 after the same amount of heat-inactivated enzyme and near zero
    with water alone. All three had different DOC significance letters. The lower
    active treatments shared the inactivated-enzyme letter. The study used three laboratory
    replicates per treatment. Its figure leaves the error-bar statistic and the moisture
    basis of soil mass unspecified. The endpoint measures mobilized dissolved carbon.
    Conversion of this carbon to CO₂ was outside this comparison.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: root-soil-mineral-association-and-peat-enzyme-responses
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The soil synthesis lacks measured enzymatic release and a tested mineral-association
    contrast
  description: Measurements of hydrolysis in recovered mineral-associated fractions
    and carbon mobilization in peat constrain two steps in the synthesis. The evidence
    needs the different substrate sources, assay times and controls.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the primary mineral-association and enzyme-addition results to
    the two existing edges, retaining their conditional directions and distinguishing
    measured carbon release from downstream mineralization.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all graph and edge identifiers, all nodes and all earlier evidence.
  - Verify glucose and dissolved-carbon units, assay times, treatment-specific comparators,
    source materials and significance letters in the two originals.
  - Verify the changes in the authoritative input and regenerated record and validate
    all cited evidence.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- Samples came from one forest Cambisol and the assays used three laboratory replicates.
  Initial and co-precipitated fractions had different incubation lengths and compositions.
  The direct soil-fraction test was inconclusive.
- The 18-hour peat assay used three laboratory replicates. The published panel leaves
  the source-core count, soil moisture basis and error-bar definition unspecified.
  Carbon fate after mobilization was not measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T120246Z-bunny-field-soil-pore-water-distribution
  relationship: The prior revision linked drainage to measured pore-water geometry.
    This review addresses the mineral-access and extracellular-enzyme edges.
```
