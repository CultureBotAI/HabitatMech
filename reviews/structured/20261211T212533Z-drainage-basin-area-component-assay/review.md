# Drainage basin: component-soil denitrification assay

- Review: 20261211T212533Z-drainage-basin-area-component-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T21:24:25.582284Z
- Finished UTC: 2026-12-11T21:25:33Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph places a supported laboratory soil response within its explicitly described drainage-basin area. It preserves separate soil and divide identities and does not infer a catchment-wide treatment effect.

## Scope And Provenance

Whole area record and exact native rows, distinct maintained soil record; original sampling/assay Methods, selected Results and visually inspected Figure 4a; complete private projection.

Selection: One area owner in the frozen soil-route inventory, separate from the conservative thirty and seventy-six earlier private graph owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000291 | data/habitats/terrestrial/drainage_basin.yaml | generated | drainage basin |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000291 | Observed terminal exit 0; log SHA256 be7d47b3a700a7999a1619b0b86cb2fa1a2feaa988210fb0cdae9a5daa3d7455 |
| baseline-strict | passed | True | ENVO:00000291 | Observed terminal exit 0; log SHA256 848494f21c4fb5f9164b06408b8a70ea226266ce7d0c756c86533d9b4ece7aec |
| Complete concept/document conservation | passed | True | ENVO:00000291 | All 3218 other complete concepts and every non-graph target field unchanged. |
| Actual application gates | skipped | True | ENVO:00000291 | Actual application, event/history, forced canary and full applied gates remain pending. |

## Scientific And Domain Assessments

### Catchment area versus its component soil

identity: supported. Targets: ENVO:00000291.

The paper explicitly describes the catchment. The area context does not merge it with soil material or the drainage divide.

### Compound treatment and operational response

graph: supported. Targets: ENVO:00000291.

Within-date water additions increase the stated assay endpoint. Preserve site-composite replication, treatment-package scope and assay/date limitations.

### Source observations and shared experimental evidence

provenance: supported. Targets: ENVO:00000291.

All PREGO observations, taxa, source scopes and status remain unchanged. Reuse across overlapping habitat owners is not independent experimental replication.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded drainage-basin-area graph on the actual later base.

- Preserve area/material/divide distinctions and all source units, taxa and lifecycle.
- Retain assay scope, sampling units, compound intervention and temporal discrepancy.
- Append actual event/history, inspect forced canary and complete generated diff, then pass required validation and full QC.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/drainage_basin.yaml; Whole maintained area record and exact PREGO, decision, ontology and separate soil-owner inputs | supports | The EXACT/REVIEWED area retains two ontology parents and 27 PREGO TAXON assertions, 27 direct assertions and 25 displayed associations. The GOLD drainage-basin soil owner is already unmerged; its bare area label is excluded as an exact soil synonym. Drainage divide is a distinct ontology concept despite lexical overlap. |
| E2 | https://doi.org/10.1029/2012JG001950; Original Methods 2.1-2.2 and 2.4, pages 3-5 | supports | Shatto Ditch drains a catchment with more than 80% tile-drained row crops. Constructed lateral floodplain soil supplies the selected experiment. Five site composites each pool fifteen 5-cm cores. Dry and stream-water additions are compared in redox-optimized acetylene/chloramphenicol assays. |
| E3 | https://doi.org/10.1029/2012JG001950; Results 3.2 paragraph 39 and Figure 4a on page 9, visually re-inspected | supports | Stream-water addition increases the denitrification assay endpoint relative to Dry at both base-flow sampling dates. The text reports within-date P &lt; 0.02, while the figure caption uses P &lt; 0.01; distinct letter groups agree on direction and significance. No exact bar heights are inferred. |
| E4 | https://doi.org/10.1029/2012JG001950; Methods 2.2 and 2.4 versus Figure 4a caption | supports | Acetylene blocks N2O reduction and chloramphenicol suppresses new enzyme synthesis. The compound water addition does not isolate a mediator. Methods say one month after the May flood whereas Figure 4 labels July; no exact elapsed-time claim is made. |
| E5 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only the area causal_graphs field changes. All 3218 other complete concepts and every other target field are unchanged. |
| E6 | curation/causal_graphs; Separate catchment-soil private preparation and related existing habitat examples | supports | This graph reuses the Roley experiment already attached to overlapping soil and riparian habitat classes. The area context is a distinct owner, not an independent replication or a reason to merge those classes. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- A component-soil experiment inside a catchment is not a whole-catchment treatment or a measurement of catchment-wide nitrogen removal.
- Five pooled site composites are sampling units. Fifteen pooled cores per site and multiple bottles are not independent field replicates.
- The unfiltered water addition changes several factors together. No specific nutrient, redox condition, taxon or protein is assigned as mediator.
- The acetylene/chloramphenicol assay measures an operational denitrification endpoint, not natural field N2O emissions or new enzyme synthesis.
- The Methods and Figure 4 disagree on the post-flood interval. Figure and text also use different significance cutoffs; both support the selected direction, without an exact elapsed-time claim.
- The same experiment is used for several overlapping habitat owners. These are distinct scope attachments rather than independent replication.
- Native PREGO association rows were read and preserved, but original taxon-isolation membership and current ontology synonym scopes were not independently verified. Taxon names alone do not establish that they belong to this experimental community; no new full-record status promotion is claimed.
- An ignored/hidden-inclusive structured-review identifier/slug search returned only a related drainage-bulk-soil assessment. This bounded search is not a global absence certification.
- The existing all-rights-reserved Roley PDF remains private under its established local-only handling. Its SHA256 and selected original Methods, Results and Figure were rechecked. No new acquisition, registration or shared-publication claim is made.
- Actual application gates remain pending, and inputs must be re-proved after the frozen thirty-owner batch.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T212533Z-drainage-basin-area-component-assay
kind: record
repository: CultureBotAI/HabitatMech
title: 'Drainage basin: component-soil denitrification assay'
started_at: '2026-12-11T21:24:25.582284Z'
finished_at: '2026-12-11T21:25:33Z'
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
summary: One private graph places a supported laboratory soil response within its
  explicitly described drainage-basin area. It preserves separate soil and divide
  identities and does not infer a catchment-wide treatment effect.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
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
  - path: data/habitats/terrestrial/drainage_basin.yaml
    sha256: 67c55a290b6222d9958a8a1011e5cec3a0e40eb2cdcd3fb83778f717b59d58af
    role: target
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 06668a2389b86032e32ab1732a26f01f92f69ac4d82fe51de2c4097c4797f1b9
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000291
  path: data/habitats/terrestrial/drainage_basin.yaml
  label: drainage basin
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Native causal overlay to create
scope:
  description: Whole area record and exact native rows, distinct maintained soil record;
    original sampling/assay Methods, selected Results and visually inspected Figure
    4a; complete private projection.
  selection: One area owner in the frozen soil-route inventory, separate from the
    conservative thirty and seventy-six earlier private graph owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000291
  exclusions:
  - target: Original PREGO taxon-to-occurrence evidence and synonym-scope re-audit
    reason: The source associations are preserved, without assigning them the experiment
      or newly certifying their underlying occurrence evidence.
  - target: Catchment-wide nitrogen export and isolated nutrient or redox mediation
    reason: The soil assay does not directly establish these effects.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin.yaml
  locator: Whole maintained area record and exact PREGO, decision, ontology and separate
    soil-owner inputs
  summary: The EXACT/REVIEWED area retains two ontology parents and 27 PREGO TAXON
    assertions, 27 direct assertions and 25 displayed associations. The GOLD drainage-basin
    soil owner is already unmerged; its bare area label is excluded as an exact soil
    synonym. Drainage divide is a distinct ontology concept despite lexical overlap.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: fdcdfc25853ce5cf034936484257807f3b54b528672e7261849b1f88caa98634
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.1-2.2 and 2.4, pages 3-5
  summary: Shatto Ditch drains a catchment with more than 80% tile-drained row crops.
    Constructed lateral floodplain soil supplies the selected experiment. Five site
    composites each pool fifteen 5-cm cores. Dry and stream-water additions are compared
    in redox-optimized acetylene/chloramphenicol assays.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Results 3.2 paragraph 39 and Figure 4a on page 9, visually re-inspected
  summary: Stream-water addition increases the denitrification assay endpoint relative
    to Dry at both base-flow sampling dates. The text reports within-date P < 0.02,
    while the figure caption uses P < 0.01; distinct letter groups agree on direction
    and significance. No exact bar heights are inferred.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Methods 2.2 and 2.4 versus Figure 4a caption
  summary: Acetylene blocks N2O reduction and chloramphenicol suppresses new enzyme
    synthesis. The compound water addition does not isolate a mediator. Methods say
    one month after the May flood whereas Figure 4 labels July; no exact elapsed-time
    claim is made.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only the area causal_graphs field changes. All 3218 other complete concepts
    and every other target field are unchanged.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: fa70716f222888e78eae60556232bd380b1365f5867000f967580900bc2efe6d
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs
  locator: Separate catchment-soil private preparation and related existing habitat
    examples
  summary: This graph reuses the Roley experiment already attached to overlapping
    soil and riparian habitat classes. The area context is a distinct owner, not an
    independent replication or a reason to merge those classes.
  accessed_at: '2026-12-11T21:25:33Z'
  support: supports
  snapshot_sha256: 0a7ccd2cd1ad7012cc111af992631180b82f512bef5c75a10950d4de341544b2
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/drainage-basin-area-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: Observed terminal exit 0; log SHA256 be7d47b3a700a7999a1619b0b86cb2fa1a2feaa988210fb0cdae9a5daa3d7455
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/drainage_basin.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: Observed terminal exit 0; log SHA256 848494f21c4fb5f9164b06408b8a70ea226266ce7d0c756c86533d9b4ece7aec
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: All 3218 other complete concepts and every non-graph target field unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000291
  summary: Actual application, event/history, forced canary and full applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Catchment area versus its component soil
  outcome: supported
  target_ids:
  - ENVO:00000291
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The paper explicitly describes the catchment. The area context does not
    merge it with soil material or the drainage divide.
- assessment_id: A2
  area: graph
  topic: Compound treatment and operational response
  outcome: supported
  target_ids:
  - ENVO:00000291
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Within-date water additions increase the stated assay endpoint. Preserve
    site-composite replication, treatment-package scope and assay/date limitations.
- assessment_id: A3
  area: provenance
  topic: Source observations and shared experimental evidence
  outcome: supported
  target_ids:
  - ENVO:00000291
  evidence_ids:
  - E1
  - E5
  - E6
  summary: All PREGO observations, taxa, source scopes and status remain unchanged.
    Reuse across overlapping habitat owners is not independent experimental replication.
actions:
- action_id: A1
  description: Re-prove and apply the bounded drainage-basin-area graph on the actual
    later base.
  finding_ids: []
  target_ids:
  - ENVO:00000291
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve area/material/divide distinctions and all source units, taxa and lifecycle.
  - Retain assay scope, sampling units, compound intervention and temporal discrepancy.
  - Append actual event/history, inspect forced canary and complete generated diff,
    then pass required validation and full QC.
limitations:
- Private preparation only; no maintained application, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- A component-soil experiment inside a catchment is not a whole-catchment treatment
  or a measurement of catchment-wide nitrogen removal.
- Five pooled site composites are sampling units. Fifteen pooled cores per site and
  multiple bottles are not independent field replicates.
- The unfiltered water addition changes several factors together. No specific nutrient,
  redox condition, taxon or protein is assigned as mediator.
- The acetylene/chloramphenicol assay measures an operational denitrification endpoint,
  not natural field N2O emissions or new enzyme synthesis.
- The Methods and Figure 4 disagree on the post-flood interval. Figure and text also
  use different significance cutoffs; both support the selected direction, without
  an exact elapsed-time claim.
- The same experiment is used for several overlapping habitat owners. These are distinct
  scope attachments rather than independent replication.
- Native PREGO association rows were read and preserved, but original taxon-isolation
  membership and current ontology synonym scopes were not independently verified.
  Taxon names alone do not establish that they belong to this experimental community;
  no new full-record status promotion is claimed.
- An ignored/hidden-inclusive structured-review identifier/slug search returned only
  a related drainage-bulk-soil assessment. This bounded search is not a global absence
  certification.
- The existing all-rights-reserved Roley PDF remains private under its established
  local-only handling. Its SHA256 and selected original Methods, Results and Figure
  were rechecked. No new acquisition, registration or shared-publication claim is
  made.
- Actual application gates remain pending, and inputs must be re-proved after the
  frozen thirty-owner batch.
links:
- https://doi.org/10.1029/2012JG001950
related_reviews: []
```
