# Landfill soil: methane-consumption response to aged-refuse mixing

- Review: 20261211T165330Z-landfill-soil-amended-matrix-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T16:48:07.037806Z
- Finished UTC: 2026-12-11T16:53:30Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded graph records the higher reported methane-consumption potential after replacing half of a landfill cover-soil assay matrix with aged refuse. Soil origin, whole-mixture dose, gas replenishment and rate normalization remain explicit; no isolated microbial mediator or field emission benefit is inferred.

## Scope And Provenance

Whole record, exact native rows, all proposed graph components, original Methods/Tables 1-3/Results 3.2/Figures 2-3 and complete projected components.

Selection: One graphless landfill-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.de8a7c8184 | data/habitats/terrestrial/landfill__170b6252.yaml | generated | landfill soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.de8a7c8184 | Terminal exit 0; log SHA256 f5ce92b33b3c47e3645fc99a64e9636a64d74deb586cb5f0eb6e42e82c309d69 |
| baseline-strict | passed | True | habitatmech:GOLD.de8a7c8184 | Terminal exit 0; log SHA256 5e72b3d12b8576b260444a65bc4cf0379b4f422937ef32eef80c34e60adea859 |
| Complete conservation proof | passed | True | habitatmech:GOLD.de8a7c8184 | One owner changes only causal_graphs; 3218 other complete concepts remain identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.de8a7c8184 | Actual graph event/history, forced canary, regeneration and applied gates remain pending. Baseline QC exited 1 because a subglacial-lake decision row omitted two empty TSV fields; correction and fresh gates remain pending. |

## Scientific And Domain Assessments

### Material and source context

identity: supported. Targets: habitatmech:GOLD.de8a7c8184.

Cover soil is a studied instance of landfill soil. The facility and the separately defined cover-soil owner retain their identities. Native PMID39276741/DOI10.1016/j.jhazmat.2024.135804 metadata and abstract were verified as a study of plastic-rich landfill soil; that observational paper supplies no new mechanism edge.

### Mixture intervention and operational endpoint

graph: supported. Targets: habitatmech:GOLD.de8a7c8184.

R50 versus R0 changes the complete dry-mass mixture. The response is a nitrogen-referenced, per-total-mixture laboratory methane-consumption potential, without a separate significance, sterile-control partition, exact taxon route or field extrapolation.

### Conservation and prior findings

provenance: supported. Targets: habitatmech:GOLD.de8a7c8184.

Parents, synonym, source-label exclusion, zero-count omission and existing history remain identical. The historical facility synonym issue is not resolved by this new material-owner graph.

## Findings

### F1: Landfill soil lacks a bounded amendment-response graph

minor / open / confirmed; issue key: landfill-soil-amended-matrix-response-gap.

Add the source-soil context and whole-mixture response without treating aged refuse as soil, attributing the effect to an isolated mediator, or converting a laboratory potential into a field flux.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded landfill-soil graph against the actual later base.

- Preserve current identity, all non-graph fields and separate descendant counts.
- Append the actual graph event and an append-only curation history entry.
- Inspect both edges in a forced canary and preserve fixed-total-mass replacement and gas-rate normalization.
- Pass causal, strict, evidence, history, reproduction, rendering and full QC gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Exact owner rows and whole record | supports | Landfill soil is a material, with soil as parent and a landfill-site-soil synonym. Two GOLD nodes share the path; its frozen organism tally is zero and omitted. The descendant cover-soil path has separate counts and is not merged into this owner. |
| E2 | https://doi.org/10.3390/atmos13050802; Original Methods 2.1-2.3 and Tables 1-3 | supports | Shabei closure-cover soil from 10-20 cm is an instance of the broader owner. R50 versus R0 compares 50% dry-mass aged-refuse replacement with pure soil at equal total dry mass, 30% target moisture and 30 C. Refuse comes from a separate landfill and was dried at 70 C. |
| E3 | https://doi.org/10.3390/atmos13050802; Original Results 3.2 and Figures 2/3, visually inspected | supports | R50 has a higher reported peak methane-consumption rate than near-zero R0. Three bottle replicates were averaged; an exact pairwise significance or error estimate is not assigned. Rates are per total dry mixture, not per original soil mass. |
| E4 | https://doi.org/10.3390/atmos13050802; Original gas-renewal and gas-volume calculation Methods | supports | GC gas composition and assumed conserved nitrogen are used to calculate consumption. Bottles are repeatedly aerated and redosed. The selected response does not independently partition microbial removal, measure a field flux, isolate nutrients/inoculum/physical changes, or establish EPS as mediator. |
| E5 | src/habitatmech/seed.py; Complete isolated corpus proof | supports | Only causal_graphs changes for this owner; all 3218 other complete concepts and all other target fields remain identical. Candidate causal validation, baseline strict validation and the closed-schema projected write pass. |
| E6 | reviews/structured/20261011T135539Z-landfill/review.yaml; Prior review findings, target, assessments and limitations read | supports | The prior review targets ENVO00000533, the landfill facility, and retains an ontology synonym-scope issue. Its mention of landfill soil is contextual; this separate material-owner graph neither supersedes nor resolves that finding. |

## Limits And Additional Notes

- Private preparation outside frozen30/28; no maintained edits, actual events/history or scientific-completion credit.
- Same-agent scientific assessment, not independent peer review; no reanalysis of raw gas measurements.
- Three bottles are laboratory replicates of the selected material, not independent landfill replication.
- The whole mixture changes multiple biological and physical properties. Nitrogen-conservation calculation and repeated gas renewal define the operational endpoint.
- No reported exact pairwise significance, uncertainty, microbial-only removal partition or in-situ emission rate is inferred.
- Original PDF is validated; library registration status is tracked separately and no shared-copy claim is made.
- Baseline QC exited 1 with 1297 tests passed, 27 skipped and one failed empty-field representation assertion for a subglacial-lake decision row. The first private-proof attempt correctly stopped at its initial clean-tree guard during the verifier test temporary label mutation; the test restored the fixture before the successful retry.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T165330Z-landfill-soil-amended-matrix-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Landfill soil: methane-consumption response to aged-refuse mixing'
started_at: '2026-12-11T16:48:07.037806Z'
finished_at: '2026-12-11T16:53:30Z'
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
summary: A bounded graph records the higher reported methane-consumption potential
  after replacing half of a landfill cover-soil assay matrix with aged refuse. Soil
  origin, whole-mixture dose, gas replenishment and rate normalization remain explicit;
  no isolated microbial mediator or field emission benefit is inferred.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/landfill__170b6252.yaml
    sha256: 809215581b5b6399df5a58c3bc34fc66a82b17cb257b382dbe086ceab089d32b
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
- target_id: habitatmech:GOLD.de8a7c8184
  path: data/habitats/terrestrial/landfill__170b6252.yaml
  label: landfill soil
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
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Native causal overlay to create
scope:
  description: Whole record, exact native rows, all proposed graph components, original
    Methods/Tables 1-3/Results 3.2/Figures 2-3 and complete projected components.
  selection: One graphless landfill-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.de8a7c8184
  exclusions:
  - target: Other gas, moisture and temperature arms; whole landfill facility and
      descendant cover-soil record
    reason: Only R50 versus R0 under working condition I is represented; other records
      and endpoints remain unchanged.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact owner rows and whole record
  summary: Landfill soil is a material, with soil as parent and a landfill-site-soil
    synonym. Two GOLD nodes share the path; its frozen organism tally is zero and
    omitted. The descendant cover-soil path has separate counts and is not merged
    into this owner.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: 8b338d3975c4f5a6bc2dae1d5e1d8c9f2e0ab98ebc23ae89098d684c5ebc207d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/atmos13050802
  locator: Original Methods 2.1-2.3 and Tables 1-3
  summary: Shabei closure-cover soil from 10-20 cm is an instance of the broader owner.
    R50 versus R0 compares 50% dry-mass aged-refuse replacement with pure soil at
    equal total dry mass, 30% target moisture and 30 C. Refuse comes from a separate
    landfill and was dried at 70 C.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: 8b277d44d4682933be9214f5a9e915258fb52c26e4eeb1c81fd5d3162a0f4fc9
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/atmos13050802
  locator: Original Results 3.2 and Figures 2/3, visually inspected
  summary: R50 has a higher reported peak methane-consumption rate than near-zero
    R0. Three bottle replicates were averaged; an exact pairwise significance or error
    estimate is not assigned. Rates are per total dry mixture, not per original soil
    mass.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: 8b277d44d4682933be9214f5a9e915258fb52c26e4eeb1c81fd5d3162a0f4fc9
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/atmos13050802
  locator: Original gas-renewal and gas-volume calculation Methods
  summary: GC gas composition and assumed conserved nitrogen are used to calculate
    consumption. Bottles are repeatedly aerated and redosed. The selected response
    does not independently partition microbial removal, measure a field flux, isolate
    nutrients/inoculum/physical changes, or establish EPS as mediator.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: 8b277d44d4682933be9214f5a9e915258fb52c26e4eeb1c81fd5d3162a0f4fc9
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete isolated corpus proof
  summary: Only causal_graphs changes for this owner; all 3218 other complete concepts
    and all other target fields remain identical. Candidate causal validation, baseline
    strict validation and the closed-schema projected write pass.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: 8e1fb1b5002e0c7110518ca0fc5da3332c9d21e3f40b92d44fd71354f08699de
- evidence_id: E6
  kind: validation
  reference: reviews/structured/20261011T135539Z-landfill/review.yaml
  locator: Prior review findings, target, assessments and limitations read
  summary: The prior review targets ENVO00000533, the landfill facility, and retains
    an ontology synonym-scope issue. Its mention of landfill soil is contextual; this
    separate material-owner graph neither supersedes nor resolves that finding.
  accessed_at: '2026-12-11T16:53:30Z'
  support: supports
  snapshot_sha256: e6d2cc30e52ae446a08aac883634baf7b8c942e1561329f1e8177a7407b22116
findings:
- finding_id: F1
  issue_key: landfill-soil-amended-matrix-response-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Landfill soil lacks a bounded amendment-response graph
  description: Add the source-soil context and whole-mixture response without treating
    aged refuse as soil, attributing the effect to an isolated mediator, or converting
    a laboratory potential into a field flux.
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal, not a structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/landfill-soil-drafts/landfill__170b6252.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: Terminal exit 0; log SHA256 f5ce92b33b3c47e3645fc99a64e9636a64d74deb586cb5f0eb6e42e82c309d69
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/landfill__170b6252.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: Terminal exit 0; log SHA256 5e72b3d12b8576b260444a65bc4cf0379b4f422937ef32eef80c34e60adea859
- check_id: C3
  name: Complete conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_landfill_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: One owner changes only causal_graphs; 3218 other complete concepts remain
    identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: Actual graph event/history, forced canary, regeneration and applied gates
    remain pending. Baseline QC exited 1 because a subglacial-lake decision row omitted
    two empty TSV fields; correction and fresh gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Material and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Cover soil is a studied instance of landfill soil. The facility and the
    separately defined cover-soil owner retain their identities. Native PMID39276741/DOI10.1016/j.jhazmat.2024.135804
    metadata and abstract were verified as a study of plastic-rich landfill soil;
    that observational paper supplies no new mechanism edge.
- assessment_id: A2
  area: graph
  topic: Mixture intervention and operational endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  evidence_ids:
  - E2
  - E3
  - E4
  summary: R50 versus R0 changes the complete dry-mass mixture. The response is a
    nitrogen-referenced, per-total-mixture laboratory methane-consumption potential,
    without a separate significance, sterile-control partition, exact taxon route
    or field extrapolation.
- assessment_id: A3
  area: provenance
  topic: Conservation and prior findings
  outcome: supported
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  evidence_ids:
  - E1
  - E5
  - E6
  summary: Parents, synonym, source-label exclusion, zero-count omission and existing
    history remain identical. The historical facility synonym issue is not resolved
    by this new material-owner graph.
actions:
- action_id: A1
  description: Re-prove and apply the bounded landfill-soil graph against the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve current identity, all non-graph fields and separate descendant counts.
  - Append the actual graph event and an append-only curation history entry.
  - Inspect both edges in a forced canary and preserve fixed-total-mass replacement
    and gas-rate normalization.
  - Pass causal, strict, evidence, history, reproduction, rendering and full QC gates,
    then save a linked applied assessment.
limitations:
- Private preparation outside frozen30/28; no maintained edits, actual events/history
  or scientific-completion credit.
- Same-agent scientific assessment, not independent peer review; no reanalysis of
  raw gas measurements.
- Three bottles are laboratory replicates of the selected material, not independent
  landfill replication.
- The whole mixture changes multiple biological and physical properties. Nitrogen-conservation
  calculation and repeated gas renewal define the operational endpoint.
- No reported exact pairwise significance, uncertainty, microbial-only removal partition
  or in-situ emission rate is inferred.
- Original PDF is validated; library registration status is tracked separately and
  no shared-copy claim is made.
- Baseline QC exited 1 with 1297 tests passed, 27 skipped and one failed empty-field
  representation assertion for a subglacial-lake decision row. The first private-proof
  attempt correctly stopped at its initial clean-tree guard during the verifier test
  temporary label mutation; the test restored the fixture before the successful retry.
links:
- https://doi.org/10.3390/atmos13050802
- https://pubmed.ncbi.nlm.nih.gov/39276741/
- https://github.com/CultureBotAI/HabitatMech/issues/1249
```
