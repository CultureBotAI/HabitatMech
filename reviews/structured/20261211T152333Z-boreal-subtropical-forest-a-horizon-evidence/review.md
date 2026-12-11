# Boreal and subtropical forest A horizons: assay response and isotope-constrained transfers

- Review: 20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:21:12.892523Z
- Finished UTC: 2026-12-11T15:23:33Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two original studies explicitly identify the required forest A horizons. The boreal graph records the operational D-malic acid respiration response. The subtropical graph labels nitrogen transfers as model-inferred from laboratory isotope data. Neither turns observational climate, vegetation or pH comparisons into causal claims.

## Scope And Provenance

Two whole records, exact native input rows, all seven proposed edges, original source methods and results, and private generated projections.

Selection: Remaining boreal and subtropical forest A-horizon owners; separate from frozen thirty-owner application.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.43959eab56 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml | generated | boreal forest soil A horizon |
| habitatmech:GOLD.224d905e99 | data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml | generated | subtropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.43959eab56 | passed | True | habitatmech:GOLD.43959eab56 | Terminal exit0; log SHA256 295a557fbc8adc11ba9236ac2177aadee876dabcdca3db1e445c56bbe5c6d10f |
| baseline-strict habitatmech:GOLD.43959eab56 | passed | True | habitatmech:GOLD.43959eab56 | Terminal exit0; log SHA256 0ef5460524d62c21dd39be94be4e6bdd8457c2f9752bb1103875e249024fae5c |
| candidate-schema habitatmech:GOLD.224d905e99 | passed | True | habitatmech:GOLD.224d905e99 | Terminal exit0; log SHA256 835b48e703ecda51c841145af9047fb997589b198714599abb9df25da6355292 |
| baseline-strict habitatmech:GOLD.224d905e99 | passed | True | habitatmech:GOLD.224d905e99 | Terminal exit0; log SHA256 c590de1fcaa68ddfa7213da896debe86541ea6c2da3886fad319b48181ae1ece |
| Native conservation proof | passed | True | habitatmech:GOLD.43959eab56, habitatmech:GOLD.224d905e99 | Only target causal_graphs change. All other concept fields and3217 other concepts are identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.43959eab56, habitatmech:GOLD.224d905e99 | Actual events/history, forced canaries, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Explicit A-horizon scope

identity: supported. Targets: habitatmech:GOLD.43959eab56, habitatmech:GOLD.224d905e99.

Both source studies explicitly designate A horizons. The subtropical example is sample12 under Cinnamomum camphora, not all southern sites. Existing soil-horizon parents and displaced-label exclusions remain intact.

### Boreal operational respiration response

graph: supported. Targets: habitatmech:GOLD.43959eab56.

The original absolute SIR column supports a positive average D-malic acid response after water-blank subtraction. Carbon-source partition, a pH-independent mechanism, unique microbial fraction, significance versus zero and field priming are not established.

### Isotope-constrained model transfers

graph: supported. Targets: habitatmech:GOLD.224d905e99.

All five subtropical edges are labeled COMPUTATIONAL. The original isotope-constrained model supports mineralization to ammonium and nitrate transfer to a conceptual organic-N pool. Direct biomass isotope recovery, microbial-versus-abiotic partition and chemical persistence of the model pool are not established.

### Replication, uncertainty and conservation

provenance: supported. Targets: habitatmech:GOLD.43959eab56, habitatmech:GOLD.224d905e99.

Five boreal stands are distinct from eight technical wells; subtropical pooled grid samples and laboratory repetitions do not create independent forests. Model parameter uncertainty is not field-site variance. All native source units and unrelated concept fields remain identical.

### Validated original sources

evidence: supported. Targets: habitatmech:GOLD.43959eab56, habitatmech:GOLD.224d905e99.

Original Klimek PDF and Zhang JATS identity and licenses were inspected. Both verified local library objects are durable; exit2 indicates pending publication, not sharing success. No restricted-source upload was retried.

## Findings

### F1: Two forest A horizons lack bounded evidence-backed graphs

minor / open / confirmed; issue key: boreal-subtropical-a-horizon-evidence-backed-graph-gaps.

Add the boreal substrate-response example and the explicitly model-inferred subtropical nitrogen-transfer example. Preserve exact horizon identity, uncertainty type, source observations and assay limitations.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two graphs against the actual later base.

- Preserve both exact horizon identities, all other fields and existing horizon overlays.
- Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
- Inspect forced canaries with all seven edges, including computational evidence types and explicit assay limits.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole records and exact authoritative input rows | supports | Both are designated A horizons under ENVO:03600030, with one reviewed source concept each and uncounted native attestations. Subtropical raw provenance separately records 15 BioSamples and two multi-path studies; these are not summed into organism counts. Synonym exclusions and horizon identity remain intact. |
| E2 | https://doi.org/10.1007/s10342-016-0968-5; Original Methods pages732-734; Table4 page739 and rapid-response limitation | supports | Five boreal forest stands supply separately sampled A horizons. D-malic acid at8 mg/g dry soil yields a mean basal-corrected four-hour CO2 response of1.55±0.61 micrograms C/g/h. Eight wells per sample are technical replicates. No significance test against zero, isotope carbon partition or pH-only/sterile control is asserted. |
| E3 | https://doi.org/10.1038/srep02342; Original JATS Methods, Results, Tables1-3 and Figure4 caption | supports | Sample12 is a natural Cinnamomum camphora forest A horizon at southern site6. Mineral-N concentration and isotope time series constrain a process model. Fitted mineralization3.70±0.12 and nitrate immobilization0.11±0.03 mgN/kg/day are computational estimates with parameter-distribution uncertainty, not directly measured microbial uptake. |
| E4 | src/habitatmech/seed.py; Complete native-corpus isolation proof | supports | Two graphs have nine nodes and seven edges. All3217 other complete concepts and all other target fields remain identical. Four causal/strict checks and both closed-schema projected writes pass; existing B-horizon overlays are preserved. |
| E5 | reviews/structured; Ignored-inclusive prior-review traversal | supports | All4954 regular files under maintained structured reviews were searched, including hidden and ignored entries, for exact identifiers, labels and source paths. No match was found. This is not a literature-absence or independent-review claim. |
| E6 | https://doi.org/10.1007/s10342-016-0968-5; Original page739 Table4 visual inspection and source-assessment receipt | supports | The boreal D-malic acid value is in the absolute basal-corrected SIR column, not the relative-use or SIMPER contribution columns. The original page image confirms the five-stand mean and standard deviation. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner/twenty-eight-review plans. No maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw experimental data and model code were not reanalyzed.
- Boreal short-term respiration mainly represents rapid responders. No source-specific CO2 partition or matched pH-only/sterile treatment is supplied. A positive mean is not presented as a reported significance test against zero.
- Subtropical nitrogen transfers are model-inferred from measured mineral-N isotope series. The recalcitrant organic-N compartment is conceptual and is not identified with stable humus or measured microbial biomass.
- Subtropical Methods have inconsistent region-wide sample totals; the graph uses the unambiguous sample12 table row and does not infer a corrected total.
- The original PDF and JATS have CC BY4.0 and CC BY3.0 licenses respectively. Both ingests exit2 and persisted object hashes match. Publication remains pending; no upload success is claimed.
- Full clean-baseline QC remains active. Actual application checks and linked applied review remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Boreal and subtropical forest A horizons: assay response and isotope-constrained
  transfers'
started_at: '2026-12-11T15:21:12.892523Z'
finished_at: '2026-12-11T15:23:33Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two original studies explicitly identify the required forest A horizons.
  The boreal graph records the operational D-malic acid respiration response. The
  subtropical graph labels nitrogen transfers as model-inferred from laboratory isotope
  data. Neither turns observational climate, vegetation or pH comparisons into causal
  claims.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
    sha256: d962796890a806a7eea7baeb07e731f812882bb103e8850536c0622f0465d5bf
    role: target
  - path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
    sha256: 2128381e53f4969829eb64ed72e436c385f3220e034155cba6492876e686705b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.43959eab56
  path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  label: boreal forest soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.224d905e99
  path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
  label: subtropical forest soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
scope:
  description: Two whole records, exact native input rows, all seven proposed edges,
    original source methods and results, and private generated projections.
  selection: Remaining boreal and subtropical forest A-horizon owners; separate from
    frozen thirty-owner application.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  exclusions:
  - target: Other forest horizons, regional comparisons and field nitrogen retention
    reason: These distinct contexts and causal claims are not established by the selected
      experimental arms.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole records and exact authoritative input rows
  summary: Both are designated A horizons under ENVO:03600030, with one reviewed source
    concept each and uncounted native attestations. Subtropical raw provenance separately
    records 15 BioSamples and two multi-path studies; these are not summed into organism
    counts. Synonym exclusions and horizon identity remain intact.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: bd30b2e5dfc109aa0872128512f1e8c758845efe13f9197ffba1d7a816ff6c15
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10342-016-0968-5
  locator: Original Methods pages732-734; Table4 page739 and rapid-response limitation
  summary: Five boreal forest stands supply separately sampled A horizons. D-malic
    acid at8 mg/g dry soil yields a mean basal-corrected four-hour CO2 response of1.55±0.61
    micrograms C/g/h. Eight wells per sample are technical replicates. No significance
    test against zero, isotope carbon partition or pH-only/sterile control is asserted.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: e60ae072a99450f0598bec1b4c11c432fb66f6a4aa690335c1d178a296f53093
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/srep02342
  locator: Original JATS Methods, Results, Tables1-3 and Figure4 caption
  summary: Sample12 is a natural Cinnamomum camphora forest A horizon at southern
    site6. Mineral-N concentration and isotope time series constrain a process model.
    Fitted mineralization3.70±0.12 and nitrate immobilization0.11±0.03 mgN/kg/day
    are computational estimates with parameter-distribution uncertainty, not directly
    measured microbial uptake.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: af34795df0f0eb7bbf3039099ae99c30e802fd9a06619e05a60babf08e5b3695
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete native-corpus isolation proof
  summary: Two graphs have nine nodes and seven edges. All3217 other complete concepts
    and all other target fields remain identical. Four causal/strict checks and both
    closed-schema projected writes pass; existing B-horizon overlays are preserved.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: deb099052ef77334579aeaa1d33115f0ad1a5061b801d8e7a726695e64cc195b
- evidence_id: E5
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review traversal
  summary: All4954 regular files under maintained structured reviews were searched,
    including hidden and ignored entries, for exact identifiers, labels and source
    paths. No match was found. This is not a literature-absence or independent-review
    claim.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: bf12d26f7035b03391e201384a0a6ebfd9158e735312fb64b7f9bafefcdd7573
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10342-016-0968-5
  locator: Original page739 Table4 visual inspection and source-assessment receipt
  summary: The boreal D-malic acid value is in the absolute basal-corrected SIR column,
    not the relative-use or SIMPER contribution columns. The original page image confirms
    the five-stand mean and standard deviation.
  accessed_at: '2026-12-11T15:23:33Z'
  support: supports
  snapshot_sha256: 2053722e9399b24b771d6a0941b2fca5877df8ce553a2fdbb84eebcdcf88ee30
findings:
- finding_id: F1
  issue_key: boreal-subtropical-a-horizon-evidence-backed-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Two forest A horizons lack bounded evidence-backed graphs
  description: Add the boreal substrate-response example and the explicitly model-inferred
    subtropical nitrogen-transfer example. Preserve exact horizon identity, uncertainty
    type, source observations and assay limitations.
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.43959eab56
  command: just validate-causal .temp/soil-causal-20261210/remaining-forest-a-drafts/boreal_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: Terminal exit0; log SHA256 295a557fbc8adc11ba9236ac2177aadee876dabcdca3db1e445c56bbe5c6d10f
- check_id: C2
  name: baseline-strict habitatmech:GOLD.43959eab56
  command: just validate-strict data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: Terminal exit0; log SHA256 0ef5460524d62c21dd39be94be4e6bdd8457c2f9752bb1103875e249024fae5c
- check_id: C3
  name: candidate-schema habitatmech:GOLD.224d905e99
  command: just validate-causal .temp/soil-causal-20261210/remaining-forest-a-drafts/subtropical_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: Terminal exit0; log SHA256 835b48e703ecda51c841145af9047fb997589b198714599abb9df25da6355292
- check_id: C4
  name: baseline-strict habitatmech:GOLD.224d905e99
  command: just validate-strict data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: Terminal exit0; log SHA256 c590de1fcaa68ddfa7213da896debe86541ea6c2da3886fad319b48181ae1ece
- check_id: C5
  name: Native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_remaining_forest_a_horizons.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  summary: Only target causal_graphs change. All other concept fields and3217 other
    concepts are identical.
- check_id: C6
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  summary: Actual events/history, forced canaries, regeneration and applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Explicit A-horizon scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Both source studies explicitly designate A horizons. The subtropical example
    is sample12 under Cinnamomum camphora, not all southern sites. Existing soil-horizon
    parents and displaced-label exclusions remain intact.
- assessment_id: A2
  area: graph
  topic: Boreal operational respiration response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.43959eab56
  evidence_ids:
  - E2
  - E6
  summary: The original absolute SIR column supports a positive average D-malic acid
    response after water-blank subtraction. Carbon-source partition, a pH-independent
    mechanism, unique microbial fraction, significance versus zero and field priming
    are not established.
- assessment_id: A3
  area: graph
  topic: Isotope-constrained model transfers
  outcome: supported
  target_ids:
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E3
  summary: All five subtropical edges are labeled COMPUTATIONAL. The original isotope-constrained
    model supports mineralization to ammonium and nitrate transfer to a conceptual
    organic-N pool. Direct biomass isotope recovery, microbial-versus-abiotic partition
    and chemical persistence of the model pool are not established.
- assessment_id: A4
  area: provenance
  topic: Replication, uncertainty and conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Five boreal stands are distinct from eight technical wells; subtropical
    pooled grid samples and laboratory repetitions do not create independent forests.
    Model parameter uncertainty is not field-site variance. All native source units
    and unrelated concept fields remain identical.
- assessment_id: A5
  area: evidence
  topic: Validated original sources
  outcome: supported
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E2
  - E3
  - E6
  summary: Original Klimek PDF and Zhang JATS identity and licenses were inspected.
    Both verified local library objects are durable; exit2 indicates pending publication,
    not sharing success. No restricted-source upload was retried.
actions:
- action_id: A1
  description: Re-prove and apply the two graphs against the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.43959eab56
  - habitatmech:GOLD.224d905e99
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve both exact horizon identities, all other fields and existing horizon
    overlays.
  - Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
  - Inspect forced canaries with all seven edges, including computational evidence
    types and explicit assay limits.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates, then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner/twenty-eight-review plans. No
  maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw experimental data and model
  code were not reanalyzed.
- Boreal short-term respiration mainly represents rapid responders. No source-specific
  CO2 partition or matched pH-only/sterile treatment is supplied. A positive mean
  is not presented as a reported significance test against zero.
- Subtropical nitrogen transfers are model-inferred from measured mineral-N isotope
  series. The recalcitrant organic-N compartment is conceptual and is not identified
  with stable humus or measured microbial biomass.
- Subtropical Methods have inconsistent region-wide sample totals; the graph uses
  the unambiguous sample12 table row and does not infer a corrected total.
- The original PDF and JATS have CC BY4.0 and CC BY3.0 licenses respectively. Both
  ingests exit2 and persisted object hashes match. Publication remains pending; no
  upload success is claimed.
- Full clean-baseline QC remains active. Actual application checks and linked applied
  review remain pending.
links:
- https://doi.org/10.1007/s10342-016-0968-5
- https://doi.org/10.1038/srep02342
- https://pubmed.ncbi.nlm.nih.gov/23907561/
```
