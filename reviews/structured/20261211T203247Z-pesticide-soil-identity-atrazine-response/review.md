# Pesticide-contaminated soil: identity repair and scoped atrazine response

- Review: 20261211T203247Z-pesticide-soil-identity-atrazine-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:28:32.237780Z
- Finished UTC: 2026-12-11T20:32:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private correction restores the contaminated-soil interpretation of the complete GOLD source path while preserving the chemical as an xref. One graph records a controlled AT-5 inoculation response in atrazine-spiked soil. Nothing is applied yet.

## Scope And Provenance

Whole target and exact source inputs, all vendored ontology candidates, original selected experimental Methods/Results and Figure 1, prior issue context and complete private projection.

Selection: One current NOT_APPLICABLE owner in the frozen soil-route worklist whose complete path required reassessment.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8ebd2ee3c5 | data/habitats/terrestrial/pesticide.yaml | generated | Pesticide |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.8ebd2ee3c5 | Observed terminal exit 0; log SHA256 155bbe91dfd63faa969d90f1fb53ed8b3d5e323d82e90b3f6bea9c35dedf2de3 |
| baseline-strict | passed | True | habitatmech:GOLD.8ebd2ee3c5 | Observed terminal exit 0; log SHA256 1c7e929b53e115bcf9437d50966d8183c22c6ae1fb48482ead70ee2e7a68688e |
| Complete concept/document conservation | passed | True | habitatmech:GOLD.8ebd2ee3c5 | Three authoritative rows; all 3218 other complete concepts and all unrelated target fields remain unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.8ebd2ee3c5 | Actual native events/history, forced canary, regeneration, ontology verification and all applied gates remain pending. |

## Scientific And Domain Assessments

### Source-path habitat versus chemical xref

identity: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

Retain the minted soil identity and existing contaminated-soil parent. Keep pesticide as an xref and preserve the bare source label only in source provenance; do not equate it with the habitat label.

### Controlled inoculation and residual parent compound

graph: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

The graph compares inoculated and uninoculated atrazine-spiked soil, with the figure-specific control label explicitly resolved. HPLC parent-compound loss is not complete mineralization or a single-enzyme mechanism.

### Conservation and bounded source inference

provenance: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

The projection preserves all unrelated concepts and target source units, parent and xref. It does not assign the experimental atrazine treatment or strain to the native GOLD samples.

## Findings

### F1: Pesticide-contaminated soil is excluded as a chemical

major / open / confirmed; issue key: pesticide-gold-path-habitat-exclusion.

The complete GOLD path and sampled-medium context denote a contaminated-soil habitat. The current NOT_APPLICABLE decision instead adopts the meaning of the isolated chemical label. The proposed repair preserves the source mint, slug and chemical xref, supplies a soil definition, suppresses the ambiguous exact synonym, and adds a bounded experimental graph. The finding remains open until application and validation.

## Recommended Actions And Acceptance Checks

### A1

Rebase and apply the three-row identity repair and overlay, then complete issue 2466 acceptance checks.

- Preserve the source mint and slug, contaminated-soil parent, chemical xref and all separate source counts.
- Apply one decision replacement, a new material definition and a guarded bare-label exclusion without changing unrelated TSV rows.
- Keep the graph scoped to the experimental strain, dose, comparator, time and extractable parent endpoint.
- Append actual native events/history, inspect a forced canary and complete generated diff, pass required gates and save the linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pesticide.yaml; Whole maintained record and exact source rows | supports | The complete GOLD path locates the Pesticide leaf under contaminated soil. Nine ORGANISM assertions, two BioSamples and a two-sample/one-study triad are distinct inventories. The triad medium is contaminated soil; broad terrestrial biome and local village are context. The current decision interprets the bare leaf as a chemical. |
| E2 | data/raw/ontology_terms.tsv; Complete vendored slice search and exact genus/chemical rows | supports | ENVO:00002116 contaminated soil is a broader material class. CHEBI:25944 pesticide is a chemical xref. The complete vendored slice contains no exact pesticide-specific soil identity; other pesticide mentions refer to waste or a surface-water concentration, not this habitat. |
| E3 | https://doi.org/10.3389/fmicb.2021.771463; Original soil-source, microcosm, extraction Methods and atrazine-removal Results | supports | Jia et al. compare AT-5-inoculated and uninoculated atrazine-spiked maize-field soil. The intervention reduces extractable parent atrazine after 14 days in three-pot treatment groups. The assay does not measure complete mineralization, and DNA-copy or community associations do not isolate a protein or interaction mechanism. |
| E4 | https://doi.org/10.3389/fmicb.2021.771463; Original Figure 1, visually inspected | supports | The blue triangle inoculated treatment has substantially lower residual atrazine than the square uninoculated atrazine-spiked treatment at day 14. The figure labels that comparator Control, although Methods use Control for solvent-only soil. The red gene-copy series uses a separate axis and is not a mediator intervention. |
| E5 | src/habitatmech/seed.py; Complete generated projection and native input conservation | supports | One existing decision is replaced and one definition plus one label exclusion are added. The new graph and intended identity fields are projected through the seeder and validated writer. All 3218 other complete concepts, the target xref, parent and attestations remain unchanged. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2466; Created finding and OPEN-state readback | supports | Issue 2466 records the chemical-versus-soil conflation. Issue 12 is the broad prior sweep, not a specific resolved assessment. The proposed correction remains unapplied. |
| E7 | https://gold.jgi.doe.gov/study?id=Gs0134592; Live exact-study access attempt | supports | The public page returned HTTP 403, so no current sample-level page was promoted. The frozen source context supplies the classification evidence; live failure is not an absence claim. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit. Issue 2466 remains OPEN.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The complete vendored ontology slice was checked; this is not an exhaustive statement about every external ontology release.
- The exact source study page returned HTTP 403. Local cache and catalog searches included hidden/ignored files in the searched roots, but no current sample-level source was recovered.
- The paper is a separate experimental example, not the provenance of the GOLD assertions. Nine ORGANISM assertions and two BioSamples are not summed.
- Original Methods, Results, Discussion and selected Figure 1 were read. Other image panels and supplementary multi-soil experiments were not used for this graph.
- The manuscript quantifies DNA copies despite its qRT-PCR terminology. This is not a direct assay of gene expression, viable strain abundance or a protein-mediated causal effect.
- The first private schema check rejected an unsupported node-type name. Its files and logs are preserved; the candidate uses the supported ENVIRONMENTAL_PARAMETER type and passed the subsequent check.
- Library registration status is tracked in separate private receipts; no shared publication is claimed by this assessment.
- The first decision-input check rejected an explicit grounding_status on CONFIRM_UNGROUNDED. The private input now leaves that cell blank so the native decision derives UNGROUNDED; the failed attempt is preserved.
- The historical review-bundle contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T203247Z-pesticide-soil-identity-atrazine-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pesticide-contaminated soil: identity repair and scoped atrazine response'
started_at: '2026-12-11T20:28:32.237780Z'
finished_at: '2026-12-11T20:32:47Z'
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
summary: A private correction restores the contaminated-soil interpretation of the
  complete GOLD source path while preserving the chemical as an xref. One graph records
  a controlled AT-5 inoculation response in atrazine-spiked soil. Nothing is applied
  yet.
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
  - path: data/habitats/terrestrial/pesticide.yaml
    sha256: d914d4b1b69b7dfd7ca6d81961a5d1f4441c9a4eebe60131cb3139f96d4de11a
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.8ebd2ee3c5
  path: data/habitats/terrestrial/pesticide.yaml
  label: Pesticide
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
    path: curation/causal_graphs/pesticide.yaml
    role: Native causal overlay to create
scope:
  description: Whole target and exact source inputs, all vendored ontology candidates,
    original selected experimental Methods/Results and Figure 1, prior issue context
    and complete private projection.
  selection: One current NOT_APPLICABLE owner in the frozen soil-route worklist whose
    complete path required reassessment.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  exclusions:
  - target: Every pesticide, all contamination levels and the exact GOLD sample chemistry
    reason: The habitat definition is a class interpretation; the graph is one specified
      atrazine microcosm example and the live source study is unavailable.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pesticide.yaml
  locator: Whole maintained record and exact source rows
  summary: The complete GOLD path locates the Pesticide leaf under contaminated soil.
    Nine ORGANISM assertions, two BioSamples and a two-sample/one-study triad are
    distinct inventories. The triad medium is contaminated soil; broad terrestrial
    biome and local village are context. The current decision interprets the bare
    leaf as a chemical.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 4860fbab82ea8439a2d49e322e90cda3aa6cd549b568c718d1e0fd0e085810a4
- evidence_id: E2
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Complete vendored slice search and exact genus/chemical rows
  summary: ENVO:00002116 contaminated soil is a broader material class. CHEBI:25944
    pesticide is a chemical xref. The complete vendored slice contains no exact pesticide-specific
    soil identity; other pesticide mentions refer to waste or a surface-water concentration,
    not this habitat.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 3039f329d53bd8524aa9cc9634ecf4dd7d8f037316ee6b35075175fe6e1ff357
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.771463
  locator: Original soil-source, microcosm, extraction Methods and atrazine-removal
    Results
  summary: Jia et al. compare AT-5-inoculated and uninoculated atrazine-spiked maize-field
    soil. The intervention reduces extractable parent atrazine after 14 days in three-pot
    treatment groups. The assay does not measure complete mineralization, and DNA-copy
    or community associations do not isolate a protein or interaction mechanism.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 350fd30657ca1cf84807b9b768922fa6bfa3b58b513f3d5ce147e9fa6b7b829e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2021.771463
  locator: Original Figure 1, visually inspected
  summary: The blue triangle inoculated treatment has substantially lower residual
    atrazine than the square uninoculated atrazine-spiked treatment at day 14. The
    figure labels that comparator Control, although Methods use Control for solvent-only
    soil. The red gene-copy series uses a separate axis and is not a mediator intervention.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: bce39abccee5a8dd1d6294103879fb6cb8e398a56e98549670d756222bbab58e
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete generated projection and native input conservation
  summary: One existing decision is replaced and one definition plus one label exclusion
    are added. The new graph and intended identity fields are projected through the
    seeder and validated writer. All 3218 other complete concepts, the target xref,
    parent and attestations remain unchanged.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 295255579109df7eed67e2b253713733dcd80d59ebf399a54d96d8d45b0272ba
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2466
  locator: Created finding and OPEN-state readback
  summary: Issue 2466 records the chemical-versus-soil conflation. Issue 12 is the
    broad prior sweep, not a specific resolved assessment. The proposed correction
    remains unapplied.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 174f31f092bc511a2bfc9a7d45d5ae8ccec7e291d5828d345623600ab9154e97
- evidence_id: E7
  kind: database
  reference: https://gold.jgi.doe.gov/study?id=Gs0134592
  locator: Live exact-study access attempt
  summary: The public page returned HTTP 403, so no current sample-level page was
    promoted. The frozen source context supplies the classification evidence; live
    failure is not an absence claim.
  accessed_at: '2026-12-11T20:32:47Z'
  support: supports
  snapshot_sha256: 99ad92577c160dd3f0d2d5fb4218fc33d580853e433802e28101255ad932f8f1
findings:
- finding_id: F1
  issue_key: pesticide-gold-path-habitat-exclusion
  category: identity
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Pesticide-contaminated soil is excluded as a chemical
  description: The complete GOLD path and sampled-medium context denote a contaminated-soil
    habitat. The current NOT_APPLICABLE decision instead adopts the meaning of the
    isolated chemical label. The proposed repair preserves the source mint, slug and
    chemical xref, supplies a soil definition, suppresses the ambiguous exact synonym,
    and adds a bounded experimental graph. The finding remains open until application
    and validation.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  field_paths:
  - label
  - grounding_status
  - definition
  - synonyms
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity and lexical input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity and lexical input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative identity and lexical input
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  - E7
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed distinction between the complete soil-source concept
    and a related chemical. An unavailable live study page does not invalidate the
    committed provenance-locked source context or identify its pesticide.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2466
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/pesticide-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: Observed terminal exit 0; log SHA256 155bbe91dfd63faa969d90f1fb53ed8b3d5e323d82e90b3f6bea9c35dedf2de3
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/pesticide.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: Observed terminal exit 0; log SHA256 1c7e929b53e115bcf9437d50966d8183c22c6ae1fb48482ead70ee2e7a68688e
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: Three authoritative rows; all 3218 other complete concepts and all unrelated
    target fields remain unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: Actual native events/history, forced canary, regeneration, ontology verification
    and all applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Source-path habitat versus chemical xref
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: Retain the minted soil identity and existing contaminated-soil parent.
    Keep pesticide as an xref and preserve the bare source label only in source provenance;
    do not equate it with the habitat label.
- assessment_id: A2
  area: graph
  topic: Controlled inoculation and residual parent compound
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E3
  - E4
  summary: The graph compares inoculated and uninoculated atrazine-spiked soil, with
    the figure-specific control label explicitly resolved. HPLC parent-compound loss
    is not complete mineralization or a single-enzyme mechanism.
- assessment_id: A3
  area: provenance
  topic: Conservation and bounded source inference
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E1
  - E5
  - E7
  summary: The projection preserves all unrelated concepts and target source units,
    parent and xref. It does not assign the experimental atrazine treatment or strain
    to the native GOLD samples.
actions:
- action_id: A1
  description: Rebase and apply the three-row identity repair and overlay, then complete
    issue 2466 acceptance checks.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity and lexical input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity and lexical input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative identity and lexical input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the source mint and slug, contaminated-soil parent, chemical xref and
    all separate source counts.
  - Apply one decision replacement, a new material definition and a guarded bare-label
    exclusion without changing unrelated TSV rows.
  - Keep the graph scoped to the experimental strain, dose, comparator, time and extractable
    parent endpoint.
  - Append actual native events/history, inspect a forced canary and complete generated
    diff, pass required gates and save the linked applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit. Issue 2466 remains OPEN.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The complete vendored ontology slice was checked; this is not an exhaustive statement
  about every external ontology release.
- The exact source study page returned HTTP 403. Local cache and catalog searches
  included hidden/ignored files in the searched roots, but no current sample-level
  source was recovered.
- The paper is a separate experimental example, not the provenance of the GOLD assertions.
  Nine ORGANISM assertions and two BioSamples are not summed.
- Original Methods, Results, Discussion and selected Figure 1 were read. Other image
  panels and supplementary multi-soil experiments were not used for this graph.
- The manuscript quantifies DNA copies despite its qRT-PCR terminology. This is not
  a direct assay of gene expression, viable strain abundance or a protein-mediated
  causal effect.
- The first private schema check rejected an unsupported node-type name. Its files
  and logs are preserved; the candidate uses the supported ENVIRONMENTAL_PARAMETER
  type and passed the subsequent check.
- Library registration status is tracked in separate private receipts; no shared publication
  is claimed by this assessment.
- The first decision-input check rejected an explicit grounding_status on CONFIRM_UNGROUNDED.
  The private input now leaves that cell blank so the native decision derives UNGROUNDED;
  the failed attempt is preserved.
- The historical review-bundle contract tests and all actual application gates remain
  pending.
links:
- https://doi.org/10.3389/fmicb.2021.771463
- https://github.com/CultureBotAI/HabitatMech/issues/2466
- https://github.com/CultureBotAI/HabitatMech/issues/12
related_reviews: []
```
