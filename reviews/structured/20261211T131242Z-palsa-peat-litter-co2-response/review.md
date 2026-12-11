# Palsa peat: scoped CO2 response to litter addition

- Review: 20261211T131242Z-palsa-peat-litter-co2-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T13:11:36Z
- Finished UTC: 2026-12-11T13:12:42Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing palsa peat identity and source provenance are supported. A controlled oxic litter-addition experiment supports a narrowly scoped increase in measured bulk CO2 production. The complete private projection preserves all other fields and records; maintained application and its quality gates remain pending.

## Scope And Provenance

Whole peat-palsa-soil record, exact maintained inputs and both proposed graph edges.

Selection: Exact current owner from the expanded soil-priority queue, assessed separately from the conservative 30-owner batch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.4ea90c256b | Observed terminal exit 0; log SHA256 3c683ff07eb12f37a316ce9026b333b0b9eccfee9ed3dc9cd355a003d473fd94 |
| baseline-strict | passed | True | habitatmech:GOLD.4ea90c256b | Observed terminal exit 0; log SHA256 791819dd0a66b4d1d4afd6fe79430975b0ea113e97dba9ed4809d49456a22923 |
| Complete private native projection | passed | True | habitatmech:GOLD.4ea90c256b | Observed session 49028 exit 0. Only target causal_graphs changes across all 3219 complete concepts; the full generated target was read. |
| Applied canary and quality gates | skipped | True | habitatmech:GOLD.4ea90c256b | Private preparation only. Actual event, history, maintained application, forced canary, evidence check, full regeneration and applied gates remain pending. Baseline full QC session 1442 has no terminal result. |

## Scientific And Domain Assessments

### Peat material within a palsa

identity: supported. Targets: habitatmech:GOLD.4ea90c256b.

Retain minted material identity, qualified definition, peat-soil parent, exact synonym and GOLD path. A palsa landform is broader context. The original ITEM review, UNGROUNDED/REVIEWED status and synonym exclusion remain intact.

### Frozen source observation and absent optional assertions

provenance: supported. Targets: habitatmech:GOLD.4ea90c256b.

Preserve the one GOLD attestation with omitted zero organism count. Do not substitute the later two-BioSample count. No environmental-parameter or characteristic-taxon assertion needs removal or inferred filling.

### Litter-addition intervention and measured CO2 response

graph: supported. Targets: habitatmech:GOLD.4ea90c256b.

Add two cited edges with top-5-cm active-layer, 10 C oxic incubation, destructive-harvest and prior gas-data scope. Do not infer microbial identity, pathway mediation, full return to controls or a native-peat priming effect from the bulk response.

## Findings

### F1: Controlled litter-addition CO2 response is unrepresented

minor / open / confirmed; issue key: palsa-peat-litter-co2-response.

Add the sampled-habitat context edge and the measured total-CO2 response to ground-litter addition. Retain active-layer, incubation and replication scope, including the earlier gas-data provenance. Keep the existing material identity and source attestations unchanged.

## Recommended Actions And Acceptance Checks

### A1

Apply the graph-only palsa-peat overlay as a separate reviewed addition after the conservative soil batch.

- Re-prove against the actual application base; this private draft is outside the already proved 30-owner batch.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only graph history.
- Inspect a forced canary and retain the entire original record outside causal_graphs and its actual event.
- Preserve the measured total-CO2 response and original gas-data credit without inferred pathways, native-peat priming or field emissions.
- Pass relevant strict, causal, evidence, history, reproduction, rendered-product and full-QC gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa__47f5bccc.yaml; Whole generated record; exact decision, definition, synonym-exclusion, GOLD and ontology rows | supports | The current record denotes peat soil within a palsa. Its qualified definition and ENVO:00005774 peat-soil parent preserve the material identity. GOLD node 5816 has a frozen zero organism count, omitted in generated YAML; the separate two-BioSample snapshot is context, not a replacement count. The record has no taxa, physicochemical parameter assertions or causal graph. |
| E2 | https://doi.org/10.3389/fmolb.2025.1621357; Ayala-Ortiz et al. 2025, original XML Methods 2.1-2.4 and 2.8, Results 3.2, Figure 3/4 captions | supports | The experiment used homogenized top-5-cm active-layer peat from Stordalen palsa sites. Ground Eriophorum vaginatum litter was added to oxic 10 C incubations, with peat-only controls and two flasks per treatment destructively harvested at each of three times. The Results reports higher early CO2 production in amended peat. Statistical pooling of labeled/unlabeled samples is described for the metabolomic analysis and is not automatically imposed on gas-response replication. |
| E3 | https://www.frontiersin.org/files/Articles/1621357/xml-images/fmolb-12-1621357-g003.webp; Original Figure 3, visually inspected, especially panel B | supports | Both litter treatments show higher mean CO2 production than peat-only controls, with greatest separation in the first several days and smaller separation remaining through day 40. The figure supports direction and time scope, not an exact effect size, gas-response significance test or specified uncertainty measure. Its gas panel credits Hough (2020), rather than an independent replication. |
| E4 | https://www.frontiersin.org/files/Articles/1621357/xml-images/fmolb-12-1621357-g004.webp; Original Figure 4, visually inspected, panels C and D | supports | The displayed carbon-source partition and putatively annotated metabolites do not by themselves establish a named microbial pathway linking litter addition to native-peat decomposition. No priming, taxon, enzyme, protein, methane-flux or metabolite-mediation edge is selected. Panel C uses a different carbon normalization from Figure 3B. |
| E5 | src/habitatmech/seed.py; Complete private native projection and isolated concept comparison | supports | Only the target causal_graphs field changes among all 3219 complete concepts, with all 3218 other concepts unchanged. The complete generated projection was read. Target identity, parents, synonyms, source attestation, status and original history remain identical. Candidate schema and baseline strict validation return exit 0. |

## Limits And Additional Notes

- Private preparation only: no maintained save, application, graph event, native history or scientific-completion credit.
- Same-agent scientific assessment, not independent peer review.
- Selected original XML Methods 2.1-2.4 and 2.8, Results 3.2 and figure captions were read, and original Figures 3 and 4 visually inspected. The entire paper and supplementary data were not audited.
- The gas panel credits Hough (2020). That dissertation was not retrieved or inspected, and the 2025 presentation is not counted as an independent replication.
- The selected gas contrast has small experimental replication. No exact effect size, gas-response P value, error-bar definition or constant replicate count is asserted.
- Metabolomic ordination, isotope partitioning and putative molecular assignments do not establish the proposed microbial mediators. Supplementary Figure S1 was not inspected; its specific P value is not an accepted graph claim.
- The bulk CO2 endpoint does not separately identify microbial taxa, abiotic contributions, litter respiration and native-peat decomposition. The graph does not represent methane flux or a field-wide response.
- The article XML and selected original figures are validated and registered locally. All three registration attempts returned exit 2 with Drive publication pending; none is reported shared.
- A hidden/ignored-inclusive exact-ID, label and slug search covered maintained causal overlays, structured reviews and habitat files. No existing overlay or structured review matched this owner; private research state is not claimed absent.
- Baseline full QC remains active. Native review saving is deferred to preserve its clean maintained tree; fresh applied checks and final coverage accounting remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T131242Z-palsa-peat-litter-co2-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Palsa peat: scoped CO2 response to litter addition'
started_at: '2026-12-11T13:11:36Z'
finished_at: '2026-12-11T13:12:42Z'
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
summary: The existing palsa peat identity and source provenance are supported. A controlled
  oxic litter-addition experiment supports a narrowly scoped increase in measured
  bulk CO2 production. The complete private projection preserves all other fields
  and records; maintained application and its quality gates remain pending.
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
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: 7e567cec4445251e7c8feb5ce6eb2e3b1c69675d445242389b5b156807eb8d0a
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  label: peat palsa soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or schema constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or schema constraint
scope:
  description: Whole peat-palsa-soil record, exact maintained inputs and both proposed
    graph edges.
  selection: Exact current owner from the expanded soil-priority queue, assessed separately
    from the conservative 30-owner batch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
  exclusions:
  - target: Native-peat priming and specific metabolic mediators
    reason: Not selected as graph claims. The total-CO2 contrast is supported, while
      partitioned priming and metabolite mediation require additional assessment.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa__47f5bccc.yaml
  locator: Whole generated record; exact decision, definition, synonym-exclusion,
    GOLD and ontology rows
  summary: The current record denotes peat soil within a palsa. Its qualified definition
    and ENVO:00005774 peat-soil parent preserve the material identity. GOLD node 5816
    has a frozen zero organism count, omitted in generated YAML; the separate two-BioSample
    snapshot is context, not a replacement count. The record has no taxa, physicochemical
    parameter assertions or causal graph.
  accessed_at: '2026-12-11T13:12:42Z'
  support: supports
  snapshot_sha256: b226aebcbbd4a961615eca49b8cc40dee453730af59e5d23e036b1f83b107d5d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmolb.2025.1621357
  locator: Ayala-Ortiz et al. 2025, original XML Methods 2.1-2.4 and 2.8, Results
    3.2, Figure 3/4 captions
  summary: The experiment used homogenized top-5-cm active-layer peat from Stordalen
    palsa sites. Ground Eriophorum vaginatum litter was added to oxic 10 C incubations,
    with peat-only controls and two flasks per treatment destructively harvested at
    each of three times. The Results reports higher early CO2 production in amended
    peat. Statistical pooling of labeled/unlabeled samples is described for the metabolomic
    analysis and is not automatically imposed on gas-response replication.
  accessed_at: '2026-12-11T13:12:42Z'
  support: supports
  snapshot_sha256: ada688bdb90d9f3e4183f95ece5c106d0a3b2a5b63781f07770098e3e3546008
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/1621357/xml-images/fmolb-12-1621357-g003.webp
  locator: Original Figure 3, visually inspected, especially panel B
  summary: Both litter treatments show higher mean CO2 production than peat-only controls,
    with greatest separation in the first several days and smaller separation remaining
    through day 40. The figure supports direction and time scope, not an exact effect
    size, gas-response significance test or specified uncertainty measure. Its gas
    panel credits Hough (2020), rather than an independent replication.
  accessed_at: '2026-12-11T13:12:42Z'
  support: supports
  snapshot_sha256: e2ad1c3d9f3f157fe22f70e5b721abaf439ee2f9da3b90d911724bd3c77a1aaf
- evidence_id: E4
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/1621357/xml-images/fmolb-12-1621357-g004.webp
  locator: Original Figure 4, visually inspected, panels C and D
  summary: The displayed carbon-source partition and putatively annotated metabolites
    do not by themselves establish a named microbial pathway linking litter addition
    to native-peat decomposition. No priming, taxon, enzyme, protein, methane-flux
    or metabolite-mediation edge is selected. Panel C uses a different carbon normalization
    from Figure 3B.
  accessed_at: '2026-12-11T13:12:42Z'
  support: supports
  snapshot_sha256: 57233c8bd4720b6531bf9adadc0971052e3d632b9c0b53f509182d63b90f2aaf
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private native projection and isolated concept comparison
  summary: Only the target causal_graphs field changes among all 3219 complete concepts,
    with all 3218 other concepts unchanged. The complete generated projection was
    read. Target identity, parents, synonyms, source attestation, status and original
    history remain identical. Candidate schema and baseline strict validation return
    exit 0.
  accessed_at: '2026-12-11T13:12:42Z'
  support: supports
  snapshot_sha256: 848171da37f99f86fb563c13279c28f1ce7baac1ee5ce8597d7b5d1c330a59f9
findings:
- finding_id: F1
  issue_key: palsa-peat-litter-co2-response
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Controlled litter-addition CO2 response is unrepresented
  description: Add the sampled-habitat context edge and the measured total-CO2 response
    to ground-litter addition. Retain active-layer, incubation and replication scope,
    including the earlier gas-data provenance. Keep the existing material identity
    and source attestations unchanged.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Native overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: A supported enrichment under the active graph-curation goal;
    graph absence is not a universal schema violation.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/palsa-peat-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: Observed terminal exit 0; log SHA256 3c683ff07eb12f37a316ce9026b333b0b9eccfee9ed3dc9cd355a003d473fd94
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/palsa__47f5bccc.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: Observed terminal exit 0; log SHA256 791819dd0a66b4d1d4afd6fe79430975b0ea113e97dba9ed4809d49456a22923
- check_id: C3
  name: Complete private native projection
  command: uv run python .temp/soil-causal-20261210/prove_palsa_peat_graph.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: Observed session 49028 exit 0. Only target causal_graphs changes across
    all 3219 complete concepts; the full generated target was read.
- check_id: C4
  name: Applied canary and quality gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: Private preparation only. Actual event, history, maintained application,
    forced canary, evidence check, full regeneration and applied gates remain pending.
    Baseline full QC session 1442 has no terminal result.
assessments:
- assessment_id: A1
  area: identity
  topic: Peat material within a palsa
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  summary: Retain minted material identity, qualified definition, peat-soil parent,
    exact synonym and GOLD path. A palsa landform is broader context. The original
    ITEM review, UNGROUNDED/REVIEWED status and synonym exclusion remain intact.
- assessment_id: A2
  area: provenance
  topic: Frozen source observation and absent optional assertions
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E5
  summary: Preserve the one GOLD attestation with omitted zero organism count. Do
    not substitute the later two-BioSample count. No environmental-parameter or characteristic-taxon
    assertion needs removal or inferred filling.
- assessment_id: A3
  area: graph
  topic: Litter-addition intervention and measured CO2 response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Add two cited edges with top-5-cm active-layer, 10 C oxic incubation, destructive-harvest
    and prior gas-data scope. Do not infer microbial identity, pathway mediation,
    full return to controls or a native-peat priming effect from the bulk response.
actions:
- action_id: A1
  description: Apply the graph-only palsa-peat overlay as a separate reviewed addition
    after the conservative soil batch.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Native overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove against the actual application base; this private draft is outside the
    already proved 30-owner batch.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only graph history.
  - Inspect a forced canary and retain the entire original record outside causal_graphs
    and its actual event.
  - Preserve the measured total-CO2 response and original gas-data credit without
    inferred pathways, native-peat priming or field emissions.
  - Pass relevant strict, causal, evidence, history, reproduction, rendered-product
    and full-QC gates; save a linked applied assessment.
limitations:
- 'Private preparation only: no maintained save, application, graph event, native
  history or scientific-completion credit.'
- Same-agent scientific assessment, not independent peer review.
- Selected original XML Methods 2.1-2.4 and 2.8, Results 3.2 and figure captions were
  read, and original Figures 3 and 4 visually inspected. The entire paper and supplementary
  data were not audited.
- The gas panel credits Hough (2020). That dissertation was not retrieved or inspected,
  and the 2025 presentation is not counted as an independent replication.
- The selected gas contrast has small experimental replication. No exact effect size,
  gas-response P value, error-bar definition or constant replicate count is asserted.
- Metabolomic ordination, isotope partitioning and putative molecular assignments
  do not establish the proposed microbial mediators. Supplementary Figure S1 was not
  inspected; its specific P value is not an accepted graph claim.
- The bulk CO2 endpoint does not separately identify microbial taxa, abiotic contributions,
  litter respiration and native-peat decomposition. The graph does not represent methane
  flux or a field-wide response.
- The article XML and selected original figures are validated and registered locally.
  All three registration attempts returned exit 2 with Drive publication pending;
  none is reported shared.
- A hidden/ignored-inclusive exact-ID, label and slug search covered maintained causal
  overlays, structured reviews and habitat files. No existing overlay or structured
  review matched this owner; private research state is not claimed absent.
- Baseline full QC remains active. Native review saving is deferred to preserve its
  clean maintained tree; fresh applied checks and final coverage accounting remain
  pending.
links:
- https://doi.org/10.3389/fmolb.2025.1621357
```
