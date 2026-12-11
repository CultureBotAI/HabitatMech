# Compost soil: isolate-derived preparation and retained-biofilm staining

- Review: 20261211T194027Z-compost-soil-isolate-biofilm-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:37:58.584605Z
- Finished UTC: 2026-12-11T19:40:27Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph connects compost-soil isolate provenance to two measured laboratory responses after an extracellular amylase preparation was applied. The endpoint is retained crystal-violet signal; neither cell killing nor in situ biofilm removal is asserted.

## Scope And Provenance

Whole maintained record and exact PREGO/ontology/decision rows; primary fermentation, purification, biofilm and statistical Methods and selected Results; Figure5; complete private projection.

Selection: One compost-soil owner outside frozen30 and future61.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00005747 | Terminal exit0; log SHA256 f11230e1f89a3e5ea67b2e1bc7840e070bae9360415074e7d30273ca75bf751a |
| baseline-strict | passed | True | ENVO:00005747 | Terminal exit0; log SHA256 d83e66acf8f0855a8f6268f970be26fa612e29a73e88edbbd1d1c09b6f1e41e8 |
| Complete concept/document conservation | passed | True | ENVO:00005747 | One-owner graph-only proof passes;3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | ENVO:00005747 | No maintained graph, actual graph event/history or forced canary yet. |

## Scientific And Domain Assessments

### Compost-soil provenance

identity: supported. Targets: ENVO:00005747.

The paper explicitly identifies a compost-soil isolate; its cultured extracellular preparation is the laboratory treatment. Native ontology identity remains unchanged.

### Measured response and causal scope

graph: supported. Targets: ENVO:00005747.

A preparation-versus-control comparison supports lower retained staining in two laboratory assays. The graph does not isolate enzyme catalysis, a specific extracellular-matrix substrate or cell death.

### Native source conservation

provenance: supported. Targets: ENVO:00005747.

All25 taxa remain source associations. The study isolate and assay organisms are not silently added as native characteristic taxa.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded compost-soil isolate-preparation graph on the later actual base.

- Preserve exact compost-soil grounding, soil parent,105 taxon assertions and25 displayed taxa.
- Retain source provenance and preparation-level laboratory scope.
- Do not substitute viability, field biofilm removal, beta-amylase sequence identity or an unsupported UniProt accession.
- Append actual events/history; inspect forced canary and complete generated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/prego_habitats.tsv; Whole record and exact native PREGO, ontology and decision rows | supports | Compost soil is exactly grounded and reviewed, with 105 PREGO taxon assertions and 25 displayed taxa. Soil amended with compost is not treated as automatically equivalent. |
| E2 | https://doi.org/10.1128/Spectrum.00647-21; Optimization, purification, biofilm and statistical Methods; selected Results | supports | The source explicitly identifies compost-soil isolate B1U/1 and a later extracellular preparation comparison in laboratory biofilms. |
| E3 | https://doi.org/10.1128/Spectrum.00647-21; Figure5A-B, visually inspected | supports | The selected 1000 micrograms-per-milliliter preparation gives lower crystal-violet absorbance in both assay organisms than their controls. |
| E4 | src/habitatmech/seed.py; Complete one-owner private projection | supports | Only causal_graphs changes; all3218 unrelated complete concepts, all25 target taxa and all other target fields are unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual events/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The study supplies isolate provenance and an in vitro assay, not evidence for native expression or an ecological interaction in compost soil.
- The factor is an applied extracellular preparation. A no-enzyme comparison does not establish a sequence-specific catalytic mechanism or exclude every possible preparation component.
- The paper infers beta-amylase type from product and staining tests. No enzyme gene or protein accession was verified; no UniProt reference or protein_examples entry is invented.
- Crystal-violet absorbance reflects retained stained material after washing. It is not a viable-cell count and does not distinguish detachment, altered growth and killing.
- Figure5 uses genus-level organism labels; Methods name Pseudomonas aeruginosa and Staphylococcus aureus. No unverified strain database mapping is added.
- Methods report triplicates and paired t tests, but Figure5 supplies no contrast-specific P value. Only the clear directional response is imported.
- The separate Congo-red procedure uses a different enzyme concentration; it is not merged with the selected quantitative assay.
- The CC BY4 XML and figure are validated originals. Initial unprivileged library imports failed before any verified catalog record; authorized registration is tracked separately. No publication is claimed without a verified receipt.
- Initial candidate schema check correctly rejected a missing required curation_history field. The private draft was corrected to an empty list, preserving the failed log and without fabricating a curation event.
- Full applied gates remain pending after the baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T194027Z-compost-soil-isolate-biofilm-assay
kind: record
repository: CultureBotAI/HabitatMech
title: 'Compost soil: isolate-derived preparation and retained-biofilm staining'
started_at: '2026-12-11T19:37:58.584605Z'
finished_at: '2026-12-11T19:40:27Z'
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
summary: A private graph connects compost-soil isolate provenance to two measured
  laboratory responses after an extracellular amylase preparation was applied. The
  endpoint is retained crystal-violet signal; neither cell killing nor in situ biofilm
  removal is asserted.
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
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 83ee744253ead43746004aa7432ac6077923e22f166618d928aa7868fbe6be1a
    role: target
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
- target_id: ENVO:00005747
  path: data/habitats/terrestrial/compost_soil.yaml
  label: compost soil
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
    path: curation/causal_graphs/compost_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record and exact PREGO/ontology/decision rows; primary
    fermentation, purification, biofilm and statistical Methods and selected Results;
    Figure5; complete private projection.
  selection: One compost-soil owner outside frozen30 and future61.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
  exclusions:
  - target: Protein sequence identity, native soil activity and clinical efficacy
    reason: These are not established by the selected preparation assay.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: Whole record and exact native PREGO, ontology and decision rows
  summary: Compost soil is exactly grounded and reviewed, with 105 PREGO taxon assertions
    and 25 displayed taxa. Soil amended with compost is not treated as automatically
    equivalent.
  accessed_at: '2026-12-11T19:40:27Z'
  support: supports
  snapshot_sha256: 44b3eefdd5fa1b6085dcc3ed39d9bdd544d43f89769baf42047250040ba3272e
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/Spectrum.00647-21
  locator: Optimization, purification, biofilm and statistical Methods; selected Results
  summary: The source explicitly identifies compost-soil isolate B1U/1 and a later
    extracellular preparation comparison in laboratory biofilms.
  accessed_at: '2026-12-11T19:40:27Z'
  support: supports
  snapshot_sha256: 8819d4db5d418bf4fb261d091c6064e0091a27149d0feef901a0d4f519e6377e
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/Spectrum.00647-21
  locator: Figure5A-B, visually inspected
  summary: The selected 1000 micrograms-per-milliliter preparation gives lower crystal-violet
    absorbance in both assay organisms than their controls.
  accessed_at: '2026-12-11T19:40:27Z'
  support: supports
  snapshot_sha256: 6024b1b188b87866ce6ae7ddb6bd2befae24c4a26628ecb74a83d0f56ba6a280
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete one-owner private projection
  summary: Only causal_graphs changes; all3218 unrelated complete concepts, all25
    target taxa and all other target fields are unchanged.
  accessed_at: '2026-12-11T19:40:27Z'
  support: supports
  snapshot_sha256: eddd43150abf9ff7cf393731c6349a2fa0abb5e285b4cb37efea85d7e9551fe9
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/compost-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: Terminal exit0; log SHA256 f11230e1f89a3e5ea67b2e1bc7840e070bae9360415074e7d30273ca75bf751a
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/compost_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: Terminal exit0; log SHA256 d83e66acf8f0855a8f6268f970be26fa612e29a73e88edbbd1d1c09b6f1e41e8
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: One-owner graph-only proof passes;3218 other complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00005747
  summary: No maintained graph, actual graph event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Compost-soil provenance
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  summary: The paper explicitly identifies a compost-soil isolate; its cultured extracellular
    preparation is the laboratory treatment. Native ontology identity remains unchanged.
- assessment_id: A2
  area: graph
  topic: Measured response and causal scope
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E2
  - E3
  summary: A preparation-versus-control comparison supports lower retained staining
    in two laboratory assays. The graph does not isolate enzyme catalysis, a specific
    extracellular-matrix substrate or cell death.
- assessment_id: A3
  area: provenance
  topic: Native source conservation
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E4
  summary: All25 taxa remain source associations. The study isolate and assay organisms
    are not silently added as native characteristic taxa.
actions:
- action_id: A1
  description: Re-prove and apply the bounded compost-soil isolate-preparation graph
    on the later actual base.
  finding_ids: []
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve exact compost-soil grounding, soil parent,105 taxon assertions and25
    displayed taxa.
  - Retain source provenance and preparation-level laboratory scope.
  - Do not substitute viability, field biofilm removal, beta-amylase sequence identity
    or an unsupported UniProt accession.
  - Append actual events/history; inspect forced canary and complete generated diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save applied assessment.
limitations:
- Private preparation only; no maintained application, actual events/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The study supplies isolate provenance and an in vitro assay, not evidence for native
  expression or an ecological interaction in compost soil.
- The factor is an applied extracellular preparation. A no-enzyme comparison does
  not establish a sequence-specific catalytic mechanism or exclude every possible
  preparation component.
- The paper infers beta-amylase type from product and staining tests. No enzyme gene
  or protein accession was verified; no UniProt reference or protein_examples entry
  is invented.
- Crystal-violet absorbance reflects retained stained material after washing. It is
  not a viable-cell count and does not distinguish detachment, altered growth and
  killing.
- Figure5 uses genus-level organism labels; Methods name Pseudomonas aeruginosa and
  Staphylococcus aureus. No unverified strain database mapping is added.
- Methods report triplicates and paired t tests, but Figure5 supplies no contrast-specific
  P value. Only the clear directional response is imported.
- The separate Congo-red procedure uses a different enzyme concentration; it is not
  merged with the selected quantitative assay.
- The CC BY4 XML and figure are validated originals. Initial unprivileged library
  imports failed before any verified catalog record; authorized registration is tracked
  separately. No publication is claimed without a verified receipt.
- Initial candidate schema check correctly rejected a missing required curation_history
  field. The private draft was corrected to an empty list, preserving the failed log
  and without fabricating a curation event.
- Full applied gates remain pending after the baseline TSV repair.
links:
- https://doi.org/10.1128/Spectrum.00647-21
related_reviews: []
```
