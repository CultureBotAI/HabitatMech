# Floodplain fluvial sediment: citation repair and bounded water-regime response

- Review: 20261211T200304Z-fluvial-sediment-citation-water-regime
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:01:47.686632Z
- Finished UTC: 2026-12-11T20:03:04Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-row repair replaces mismatched definition citations and removes an unsupported requirement for two depositional processes. A scoped graph records the higher late nitrate-N concentration under the complete drying/rewetting schedule in sampled floodplain storm deposits. Nothing is applied yet.

## Scope And Provenance

Whole target, exact source inputs, broader owner boundary, verified terminology source, previously inspected original experiment/data and complete private projection.

Selection: The unresolved fluvial-sediment owner in the frozen soil-route worklist; follow-up to its private citation-gap assessment and issue 2463.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.49273d9a48 | data/habitats/terrestrial/fluvial_sediment.yaml | generated | floodplain fluvial sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.49273d9a48 | Observed terminal exit 0; log SHA256 cebc2bca64f7be2811b048e83c38f3f6f4e1214a2db65df5f4fd2c6ef0e88b14 |
| baseline-strict | passed | True | habitatmech:GOLD.49273d9a48 | Observed terminal exit 0; log SHA256 c87b1255d7291268827bbc4e927b7e328f412a78255c8ceae5d6dd71cc2aa34a |
| Complete concept/document conservation | passed | True | habitatmech:GOLD.49273d9a48 | Two exact row replacements and one graph; all 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.49273d9a48 | Actual native event/history, forced canary, regeneration and full applied gates remain pending. |

## Scientific And Domain Assessments

### Depositional qualifier and floodplain context

identity: supported. Targets: habitatmech:GOLD.49273d9a48.

The revised definition retains river/stream deposition and floodplain context, removing the unsupported conjunction. It preserves the existing genus and distinction from the occurrence-based owner.

### Complete water regime and observed nitrate response

graph: supported. Targets: habitatmech:GOLD.49273d9a48.

The graph represents the full water/solute-delivery schedule and its measured concentration endpoint. It does not isolate drying, microbial nitrification, nitrate mass or a field flux as the cause or endpoint.

### Bibliographic correction and native conservation

provenance: supported. Targets: habitatmech:GOLD.49273d9a48.

The private revised active notes cite the verified glossary, paper and dataset. The rejected identifiers remain documented in immutable prior history and the issue; no actual history is rewritten. Frozen source units and all other records are preserved.

## Findings

### F1: Fluvial-sediment definition notes pair unrelated publications

major / open / confirmed; issue key: fluvial-sediment-definition-reference-mismatch.

The PMID resolves to a Salix transcriptomics study, while the DOI resolves to marine-sediment archaeal acetogenesis. Replace the mismatched evidence with a verified source for the exact floodplain material. Changing only the PMID does not establish the definition's process-specific wording. A verified USGS definition source and the directly sampled Krieg storm-deposit experiment now support a private two-row repair and bounded graph. This finding remains open until application and validation.

## Recommended Actions And Acceptance Checks

### A1

Rebase and apply the two-row repair and native overlay, then complete issue 2463 acceptance checks.

- Preserve source-defined fluvial material, current genus, distinct broader owner and source units.
- Apply exact row replacements without disturbing other quoted TSV rows or empty terminal fields.
- Keep the full watering schedule, measured concentration, replicate structure and source limitations explicit.
- Append actual events/history, inspect forced canary and complete generated diff, pass required native gates, and save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native rows | supports | The source mint denotes floodplain fluvial sediment with a sole sediment parent and a bare-label exclusion. The two active notes use mismatched publication identifiers. The definition currently requires overbank flooding and channel migration. The omitted zero ORGANISM tally is distinct from four BioSamples and the one-sample/one-study environmental triad. |
| E2 | https://water.usgs.gov/water-basics_glossary.html; Fluvial deposit and Alluvium entries; explicit public-domain declaration | supports | The glossary identifies river/stream deposition as fluvial provenance and includes floodplains among alluvial depositional settings. It supports a definition retaining source process and floodplain context without requiring both specific depositional processes. |
| E3 | https://doi.org/10.3390/w13223182; Original Methods 2.1, pp. 2-4 and Figure 1D; Results 3.3 | supports | The authors identify storm deposits as a mixed source from the fluvial network, sampled from floodplain sediments beside the stream. These received the two complete water-addition schedules without the separate source premixing used for humus, bank and upland soils. The storm deposits provide a scoped example of the fluvial material. |
| E4 | https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4; Original Dissolved Chem Data, rows 14-37/94-117; day 50 P32:P37 and P112:P117 | supports | Six distinct storm-deposit bucket IDs per regime have repeated measurements. The selected day 50 nitrate-N concentrations have a higher mean under regime 2, with overlapping individual ranges. No pairwise significance test, nitrification rate or field nitrogen flux is inferred. |
| E5 | data/habitats/terrestrial/sediment__7111b532.yaml; Whole broader floodplain-sediment owner | supports | The broader record is defined by occurrence on a floodplain and merges two sediment paths. The selected target additionally specifies fluvial deposition. The shared storm-deposit experiment does not prove owner equivalence or independent replication. |
| E6 | src/habitatmech/seed.py; Two-row private replacement proof and complete generated projection | supports | Exactly one decision row and one definition row change, alongside a new three-node/two-edge graph. Only this concept changes; all 3218 other complete concepts are unchanged. Target identity, category, parent, source attestations and source units remain intact. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2463; Current issue 2463 body and OPEN state | supports | The existing issue requests evidence-matched citation/definition repair, controlled mechanism support and the actual native application workflow. This private proposal is not an applied fix and does not close the issue. |

## Limits And Additional Notes

- Private preparation only; no maintained input changes, actual event/history or completion credit. Issue2463 remains OPEN.
- Same-agent assessment, not independent peer review or a new statistical analysis.
- The original paper, rendered figures and deposited workbook were inspected during the earlier floodplain/humus assessment. Source sampling and Figure 1D plus exact selected endpoint rows were re-read for this narrower owner.
- The experiment combines drying/rewetting timing with differences in delivered water and solutes. It does not isolate one mechanism and does not provide a new contrast-specific significance test for the selected concentration endpoint.
- The same experiment is prepared for the broader floodplain-sediment owner. These attachments are not independent replication.
- The omitted zero vocabulary tally, four BioSamples and one-sample/one-study triad remain distinct. None is evidence for a microbial causal process.
- The two relevant USGS textual definitions were extracted from a validated public original and its public-domain notice. Initial extraction failures occurred before file promotion; no erroneous extraction was used. Artifact registration is running and no shared status is claimed.
- The first private proof retained rejected identifiers only as repair explanations in the proposed notes. The accepted v2 removes them from active notes while preserving original committed history and the issue. Both private proof versions remain available.
- Full applied quality and the separate metadata contract tests remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T200304Z-fluvial-sediment-citation-water-regime
kind: record
repository: CultureBotAI/HabitatMech
title: 'Floodplain fluvial sediment: citation repair and bounded water-regime response'
started_at: '2026-12-11T20:01:47.686632Z'
finished_at: '2026-12-11T20:03:04Z'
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
summary: A private two-row repair replaces mismatched definition citations and removes
  an unsupported requirement for two depositional processes. A scoped graph records
  the higher late nitrate-N concentration under the complete drying/rewetting schedule
  in sampled floodplain storm deposits. Nothing is applied yet.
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
  - path: data/habitats/terrestrial/fluvial_sediment.yaml
    sha256: 1dd404b90c146d49e2c197c61e67716faca3bef7f64ee16371b90b216dd6d062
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
  - path: data/habitats/terrestrial/sediment__7111b532.yaml
    sha256: 2e3adbb1ed4ff19694548334dd3d6731ab1b46074133860940f3a0420ca4a8b6
    role: context
targets:
- target_id: habitatmech:GOLD.49273d9a48
  path: data/habitats/terrestrial/fluvial_sediment.yaml
  label: floodplain fluvial sediment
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
    path: curation/causal_graphs/fluvial_sediment.yaml
    role: Native causal overlay to create
scope:
  description: Whole target, exact source inputs, broader owner boundary, verified
    terminology source, previously inspected original experiment/data and complete
    private projection.
  selection: The unresolved fluvial-sediment owner in the frozen soil-route worklist;
    follow-up to its private citation-gap assessment and issue 2463.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.49273d9a48
  exclusions:
  - target: Merging the broader floodplain-sediment owner or applying the experiment
      to whole soils
    reason: Shared evidence does not establish equivalent identity or broader experimental
      applicability.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native rows
  summary: The source mint denotes floodplain fluvial sediment with a sole sediment
    parent and a bare-label exclusion. The two active notes use mismatched publication
    identifiers. The definition currently requires overbank flooding and channel migration.
    The omitted zero ORGANISM tally is distinct from four BioSamples and the one-sample/one-study
    environmental triad.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: 08f0249826330cef1b235098d5e96c93ddde38b8c328ad64175ce280ec23626a
- evidence_id: E2
  kind: authority
  reference: https://water.usgs.gov/water-basics_glossary.html
  locator: Fluvial deposit and Alluvium entries; explicit public-domain declaration
  summary: The glossary identifies river/stream deposition as fluvial provenance and
    includes floodplains among alluvial depositional settings. It supports a definition
    retaining source process and floodplain context without requiring both specific
    depositional processes.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: 8b5f4870994ceaef6c53de8495b9996f74dbcb4b10ba1b717ffd7ea071a0eb42
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/w13223182
  locator: Original Methods 2.1, pp. 2-4 and Figure 1D; Results 3.3
  summary: The authors identify storm deposits as a mixed source from the fluvial
    network, sampled from floodplain sediments beside the stream. These received the
    two complete water-addition schedules without the separate source premixing used
    for humus, bank and upland soils. The storm deposits provide a scoped example
    of the fluvial material.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: 87b5d1338d013a87a0e25c747a94c6486406d32d6671a6c2a6bdbb4fadf04aa5
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4
  locator: Original Dissolved Chem Data, rows 14-37/94-117; day 50 P32:P37 and P112:P117
  summary: Six distinct storm-deposit bucket IDs per regime have repeated measurements.
    The selected day 50 nitrate-N concentrations have a higher mean under regime 2,
    with overlapping individual ranges. No pairwise significance test, nitrification
    rate or field nitrogen flux is inferred.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: bb75b41b5e231a4bde420476bfe5118cab73796ea098d6012763b1d500fba445
- evidence_id: E5
  kind: record_content
  reference: data/habitats/terrestrial/sediment__7111b532.yaml
  locator: Whole broader floodplain-sediment owner
  summary: The broader record is defined by occurrence on a floodplain and merges
    two sediment paths. The selected target additionally specifies fluvial deposition.
    The shared storm-deposit experiment does not prove owner equivalence or independent
    replication.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: 2e3adbb1ed4ff19694548334dd3d6731ab1b46074133860940f3a0420ca4a8b6
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Two-row private replacement proof and complete generated projection
  summary: Exactly one decision row and one definition row change, alongside a new
    three-node/two-edge graph. Only this concept changes; all 3218 other complete
    concepts are unchanged. Target identity, category, parent, source attestations
    and source units remain intact.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: 821b357c7a2f4b5a61b6f0a645a0144d5bc26abb93ad8f492de650c48b5d045c
- evidence_id: E7
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2463
  locator: Current issue 2463 body and OPEN state
  summary: The existing issue requests evidence-matched citation/definition repair,
    controlled mechanism support and the actual native application workflow. This
    private proposal is not an applied fix and does not close the issue.
  accessed_at: '2026-12-11T20:03:04Z'
  support: supports
  snapshot_sha256: d8bc5b91b1b40cc6b5c6fd9cd81e5a60f8a19a9a0a80557fab4d61b7d06b43d8
findings:
- finding_id: F1
  issue_key: fluvial-sediment-definition-reference-mismatch
  category: provenance
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Fluvial-sediment definition notes pair unrelated publications
  description: The PMID resolves to a Salix transcriptomics study, while the DOI resolves
    to marine-sediment archaeal acetogenesis. Replace the mismatched evidence with
    a verified source for the exact floodplain material. Changing only the PMID does
    not establish the definition's process-specific wording. A verified USGS definition
    source and the directly sampled Krieg storm-deposit experiment now support a private
    two-row repair and bounded graph. This finding remains open until application
    and validation.
  target_ids:
  - habitatmech:GOLD.49273d9a48
  field_paths:
  - definition
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed bibliographic provenance defect; insufficient inspected
    support for the specific definition is kept separate from a claim that the habitat
    cannot exist.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2463
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/fluvial-sediment-repair-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: Observed terminal exit 0; log SHA256 cebc2bca64f7be2811b048e83c38f3f6f4e1214a2db65df5f4fd2c6ef0e88b14
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/fluvial_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: Observed terminal exit 0; log SHA256 c87b1255d7291268827bbc4e927b7e328f412a78255c8ceae5d6dd71cc2aa34a
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: Two exact row replacements and one graph; all 3218 other complete concepts
    unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: Actual native event/history, forced canary, regeneration and full applied
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Depositional qualifier and floodplain context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.49273d9a48
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The revised definition retains river/stream deposition and floodplain context,
    removing the unsupported conjunction. It preserves the existing genus and distinction
    from the occurrence-based owner.
- assessment_id: A2
  area: graph
  topic: Complete water regime and observed nitrate response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.49273d9a48
  evidence_ids:
  - E3
  - E4
  summary: The graph represents the full water/solute-delivery schedule and its measured
    concentration endpoint. It does not isolate drying, microbial nitrification, nitrate
    mass or a field flux as the cause or endpoint.
- assessment_id: A3
  area: provenance
  topic: Bibliographic correction and native conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.49273d9a48
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The private revised active notes cite the verified glossary, paper and
    dataset. The rejected identifiers remain documented in immutable prior history
    and the issue; no actual history is rewritten. Frozen source units and all other
    records are preserved.
actions:
- action_id: A1
  description: Rebase and apply the two-row repair and native overlay, then complete
    issue 2463 acceptance checks.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.49273d9a48
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fluvial_sediment.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve source-defined fluvial material, current genus, distinct broader owner
    and source units.
  - Apply exact row replacements without disturbing other quoted TSV rows or empty
    terminal fields.
  - Keep the full watering schedule, measured concentration, replicate structure and
    source limitations explicit.
  - Append actual events/history, inspect forced canary and complete generated diff,
    pass required native gates, and save a linked applied assessment.
limitations:
- Private preparation only; no maintained input changes, actual event/history or completion
  credit. Issue2463 remains OPEN.
- Same-agent assessment, not independent peer review or a new statistical analysis.
- The original paper, rendered figures and deposited workbook were inspected during
  the earlier floodplain/humus assessment. Source sampling and Figure 1D plus exact
  selected endpoint rows were re-read for this narrower owner.
- The experiment combines drying/rewetting timing with differences in delivered water
  and solutes. It does not isolate one mechanism and does not provide a new contrast-specific
  significance test for the selected concentration endpoint.
- The same experiment is prepared for the broader floodplain-sediment owner. These
  attachments are not independent replication.
- The omitted zero vocabulary tally, four BioSamples and one-sample/one-study triad
  remain distinct. None is evidence for a microbial causal process.
- The two relevant USGS textual definitions were extracted from a validated public
  original and its public-domain notice. Initial extraction failures occurred before
  file promotion; no erroneous extraction was used. Artifact registration is running
  and no shared status is claimed.
- The first private proof retained rejected identifiers only as repair explanations
  in the proposed notes. The accepted v2 removes them from active notes while preserving
  original committed history and the issue. Both private proof versions remain available.
- Full applied quality and the separate metadata contract tests remain pending.
links:
- https://doi.org/10.3390/w13223182
- https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4
- https://water.usgs.gov/water-basics_glossary.html
- https://github.com/CultureBotAI/HabitatMech/issues/2463
related_reviews: []
```
