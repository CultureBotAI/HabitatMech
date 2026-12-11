# Nature reserve: bounded field-soil nitrogen responses

- Review: 20261211T201456Z-nature-reserve-field-soil-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:13:43.107704Z
- Finished UTC: 2026-12-11T20:14:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph places two experimentally measured soil responses within their explicitly named nature-reserve setting. The intervention is nitrogen addition; reserve designation and soil material remain separate concepts.

## Scope And Provenance

Whole designated-area target, exact native inputs and distinct soil-owner record; re-read original sampling, treatment and measurement Methods, selected Results and Figures 2-3; complete private projection.

Selection: One designated-area owner retained in the frozen soil-route inventory, outside the conservative 30 and other 66 private graph owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000363 | data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml | generated | area designated as a nature reserve |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000363 | Observed terminal exit 0; log SHA256 87f00aa1cee331c23f805d245abf9eb7cd9e9c1487a257072d64b7a3c3e33020 |
| baseline-strict | passed | True | ENVO:00000363 | Observed terminal exit 0; log SHA256 08526579437a66fd1e24dd6a6eef3ddff7c6fc5ad1fe4e48ddba5be297aad1af |
| Complete concept/document conservation | passed | True | ENVO:00000363 | All 3218 other complete concepts and all non-graph target fields unchanged. |
| Actual application gates | skipped | True | ENVO:00000363 | Actual native application, event/history, forced canary and full applied gates remain pending. |

## Scientific And Domain Assessments

### Designated area and soil material

identity: supported. Targets: ENVO:00000363.

The source explicitly locates the experiment within the named reserve. Retain the area identity, protected-area parent and distinct material owners.

### Parallel field-treatment responses

graph: supported. Targets: ENVO:00000363.

The graph records two parallel outcomes of low nitrogen addition in the stated plots. It does not assign causality to designation, infer microbial-only CO2 efflux or establish enzyme mediation.

### Native associations and shared experimental provenance

provenance: supported. Targets: ENVO:00000363.

Preserve all three PREGO taxa and their units; the experiment does not identify them as effectors. The repeated attachment of the experiment is explicitly linked in scope and does not supply independent replication.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded nature-reserve graph on the actual later base.

- Preserve area/material distinctions, strict parent, all source units and lifecycle.
- Retain treatment, site, replicate unit, timing and operational endpoint limits.
- Append actual event/history and inspect the forced canary and full regenerated diff.
- Pass required native causal, strict, evidence, history, reproduction, rendering and full quality gates; save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml; Whole record and exact native PREGO/ontology rows | supports | The protected-area owner is EXACT and REVIEWED with protected area as parent. PREGO contributes three TAXON assertions and three ranked associations. Its item decision preserves the area separately from GOLD soil concepts. |
| E2 | https://doi.org/10.1371/journal.pone.0211456; Original Methods pages 2-3, Results pages 4-5, Table 1 and Figures 2-3 | supports | The randomized nitrogen-addition experiment was explicitly conducted inside Honghe National Nature Reserve. Three plots per treatment were used, with within-plot collars as subsamples. The selected low-N treatment increased growing-season mean soil CO2 efflux in each of three years and increased the soil dehydrogenase assay endpoint after three annual treatments. |
| E3 | https://doi.org/10.1371/journal.pone.0211456; Sampling and measurement Methods; interpretation of the selected endpoints | supports | Field CO2 efflux was not partitioned into root and heterotrophic sources. The TTC reduction assay is an operational activity measurement on sampled field-treated soil. Correlation does not establish enzyme activity as a mediator of CO2 efflux, and the high-N response differs over time. |
| E4 | data/habitats/terrestrial/meadow__e0d5e5ec.yaml; Whole distinct reserve-meadow-soil owner and its private graph preparation | supports | The material owner remains distinct from the designated area. Both planned graphs use the same experiment, which supplies no evidence for merging the owners or counting their attachments as independent replication. |
| E5 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only causal_graphs changes for the designated area. All 3218 other complete concepts and every non-graph target field remain unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or a new analysis.
- The field soil response is an example inside a reserve. Conservation designation was not manipulated and is not the causal exposure.
- CO2 efflux includes unresolved root and microbial contributions. The dehydrogenase assay is not a direct measure of biomass or a verified specific protein.
- Three plots per treatment are the experimental units; within-plot collars are subsamples. Growing-season means are not annual integrated carbon losses.
- High-N responses differ with year and are not generalized from the selected Low-N contrasts.
- The same experiment is prepared for the distinct reserve-meadow-soil owner; both attachments represent one experiment.
- The original PDF, selected Methods/Results and Figures 2-3 were re-read. Its hash matches the verified library object. Earlier registration returned exit 2: durable locally with Drive publication pending; no new upload or shared-status claim is made.
- Hidden/ignored-inclusive exact identifier and slug searches found no maintained target overlay or structured review in the searched surfaces.
- The native decision currently has an absent terminal relation cell in its raw TSV row. This graph-only preparation does not rewrite the row and preserves its loaded meaning. All later plans still require re-proving after the separate frozen batch changes the authoritative inputs.
- The metadata contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T201456Z-nature-reserve-field-soil-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Nature reserve: bounded field-soil nitrogen responses'
started_at: '2026-12-11T20:13:43.107704Z'
finished_at: '2026-12-11T20:14:56Z'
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
summary: One private graph places two experimentally measured soil responses within
  their explicitly named nature-reserve setting. The intervention is nitrogen addition;
  reserve designation and soil material remain separate concepts.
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
  - path: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
    sha256: 33c3a17d15ef4bdcffab80ad730b2451862410b5cc1e9875cd3baa5fa8a0d4b6
    role: target
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: f98d0a43e4cd619733496ab6e8078402a3a69861597a5baf39202bef3e9d103b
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
- target_id: ENVO:00000363
  path: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  label: area designated as a nature reserve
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
    path: curation/causal_graphs/area_designated_as_a_nature_reserve.yaml
    role: Native causal overlay to create
scope:
  description: Whole designated-area target, exact native inputs and distinct soil-owner
    record; re-read original sampling, treatment and measurement Methods, selected
    Results and Figures 2-3; complete private projection.
  selection: One designated-area owner retained in the frozen soil-route inventory,
    outside the conservative 30 and other 66 private graph owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000363
  exclusions:
  - target: Effects of reserve designation, management policy or every soil in a reserve
    reason: Only the stated meadow-soil nitrogen experiment was manipulated and measured.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  locator: Whole record and exact native PREGO/ontology rows
  summary: The protected-area owner is EXACT and REVIEWED with protected area as parent.
    PREGO contributes three TAXON assertions and three ranked associations. Its item
    decision preserves the area separately from GOLD soil concepts.
  accessed_at: '2026-12-11T20:14:56Z'
  support: supports
  snapshot_sha256: 590d1cb2f1b233cba0d06efe825b5587f5667234bfae6d1f478fc374a2021590
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Original Methods pages 2-3, Results pages 4-5, Table 1 and Figures 2-3
  summary: The randomized nitrogen-addition experiment was explicitly conducted inside
    Honghe National Nature Reserve. Three plots per treatment were used, with within-plot
    collars as subsamples. The selected low-N treatment increased growing-season mean
    soil CO2 efflux in each of three years and increased the soil dehydrogenase assay
    endpoint after three annual treatments.
  accessed_at: '2026-12-11T20:14:56Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Sampling and measurement Methods; interpretation of the selected endpoints
  summary: Field CO2 efflux was not partitioned into root and heterotrophic sources.
    The TTC reduction assay is an operational activity measurement on sampled field-treated
    soil. Correlation does not establish enzyme activity as a mediator of CO2 efflux,
    and the high-N response differs over time.
  accessed_at: '2026-12-11T20:14:56Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  locator: Whole distinct reserve-meadow-soil owner and its private graph preparation
  summary: The material owner remains distinct from the designated area. Both planned
    graphs use the same experiment, which supplies no evidence for merging the owners
    or counting their attachments as independent replication.
  accessed_at: '2026-12-11T20:14:56Z'
  support: supports
  snapshot_sha256: a83a66018860b154abc2c2bfb3a4af2f466a407d1e2f3dc29130e4341220d409
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only causal_graphs changes for the designated area. All 3218 other complete
    concepts and every non-graph target field remain unchanged.
  accessed_at: '2026-12-11T20:14:56Z'
  support: supports
  snapshot_sha256: 67224324d657066efb41d022093b0ea05bbffbf8e3257a9d7ed4d817aab0b3f4
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/nature-reserve-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: Observed terminal exit 0; log SHA256 87f00aa1cee331c23f805d245abf9eb7cd9e9c1487a257072d64b7a3c3e33020
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: Observed terminal exit 0; log SHA256 08526579437a66fd1e24dd6a6eef3ddff7c6fc5ad1fe4e48ddba5be297aad1af
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: All 3218 other complete concepts and all non-graph target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000363
  summary: Actual native application, event/history, forced canary and full applied
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Designated area and soil material
  outcome: supported
  target_ids:
  - ENVO:00000363
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The source explicitly locates the experiment within the named reserve.
    Retain the area identity, protected-area parent and distinct material owners.
- assessment_id: A2
  area: graph
  topic: Parallel field-treatment responses
  outcome: supported
  target_ids:
  - ENVO:00000363
  evidence_ids:
  - E2
  - E3
  summary: The graph records two parallel outcomes of low nitrogen addition in the
    stated plots. It does not assign causality to designation, infer microbial-only
    CO2 efflux or establish enzyme mediation.
- assessment_id: A3
  area: provenance
  topic: Native associations and shared experimental provenance
  outcome: supported
  target_ids:
  - ENVO:00000363
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Preserve all three PREGO taxa and their units; the experiment does not
    identify them as effectors. The repeated attachment of the experiment is explicitly
    linked in scope and does not supply independent replication.
actions:
- action_id: A1
  description: Re-prove and apply the bounded nature-reserve graph on the actual later
    base.
  finding_ids: []
  target_ids:
  - ENVO:00000363
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_designated_as_a_nature_reserve.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve area/material distinctions, strict parent, all source units and lifecycle.
  - Retain treatment, site, replicate unit, timing and operational endpoint limits.
  - Append actual event/history and inspect the forced canary and full regenerated
    diff.
  - Pass required native causal, strict, evidence, history, reproduction, rendering
    and full quality gates; save the applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or a new analysis.
- The field soil response is an example inside a reserve. Conservation designation
  was not manipulated and is not the causal exposure.
- CO2 efflux includes unresolved root and microbial contributions. The dehydrogenase
  assay is not a direct measure of biomass or a verified specific protein.
- Three plots per treatment are the experimental units; within-plot collars are subsamples.
  Growing-season means are not annual integrated carbon losses.
- High-N responses differ with year and are not generalized from the selected Low-N
  contrasts.
- The same experiment is prepared for the distinct reserve-meadow-soil owner; both
  attachments represent one experiment.
- 'The original PDF, selected Methods/Results and Figures 2-3 were re-read. Its hash
  matches the verified library object. Earlier registration returned exit 2: durable
  locally with Drive publication pending; no new upload or shared-status claim is
  made.'
- Hidden/ignored-inclusive exact identifier and slug searches found no maintained
  target overlay or structured review in the searched surfaces.
- The native decision currently has an absent terminal relation cell in its raw TSV
  row. This graph-only preparation does not rewrite the row and preserves its loaded
  meaning. All later plans still require re-proving after the separate frozen batch
  changes the authoritative inputs.
- The metadata contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.1371/journal.pone.0211456
related_reviews: []
```
