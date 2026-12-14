# Aquifer rock or sediment: acetate and Fe(II) accumulation

- Review: 20261213T225650Z-aquifer-matrix-acetate-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T22:54:57.854693Z
- Finished UTC: 2026-12-13T22:56:50.979756Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The material identity remains defensible. One private graph adds the measured acetate-associated increase in acid-extractable Fe(II) from a Cambodian aquifer-sediment incubation. The maintained record remains graphless until accepted application.

## Scope And Provenance

One aquifer-matrix material owner and one controlled sediment incubation response.

Selection: habitatmech:GOLD.20fb5b0162 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.20fb5b0162 | data/habitats/terrestrial/rock_core_sediment.yaml | generated | aquifer rock or sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | habitatmech:GOLD.20fb5b0162 | Focused native validation passed; log SHA256 93a8bd5f1b631139ef861fb08a467032b4ca306587812e01ed1d66e159d347fd. |
| current-strict | passed | True | habitatmech:GOLD.20fb5b0162 | Focused native validation passed; log SHA256 43adc47a63772415b7845f685b846802952f613aaabc6d47def604304ac0501a. |
| projection-strict | passed | True | habitatmech:GOLD.20fb5b0162 | Focused native validation passed; log SHA256 ec7f321d1aadf7a8818b38ebc4b1c19fbe3157f3d94bbd7c73e402a38f3e6187. |
| Complete-concept isolation | passed | True | habitatmech:GOLD.20fb5b0162 | Only causal_graphs changes for the exact owner; all 3217 other complete concepts are unchanged. |
| Applied quality gate | unavailable | True | habitatmech:GOLD.20fb5b0162 | Private proposal only. The preceding committed batch has a separate full quality check still running. |
| Applied ontology correspondence | unavailable | True | habitatmech:GOLD.20fb5b0162 | Private proposal only. The preceding committed batch has a separate full quality check still running. |

## Scientific And Domain Assessments

### Aquifer material and containing geological body

identity: supported. Targets: habitatmech:GOLD.20fb5b0162.

Preserve the material union, environmental-material genus and aquifer xref. The broader rock/core record and aquifer geological body remain separate.

### Acetate-associated Fe(II) accumulation

graph: supported. Targets: habitatmech:GOLD.20fb5b0162.

The controlled amendment supports a scoped sediment-microcosm response. No unmeasured organism or molecular mediator is introduced.

### Missing maintained graph and partial scientific coverage

completeness: concern. Targets: habitatmech:GOLD.20fb5b0162.

The reviewed projection is unapplied. One sediment experiment does not exhaust mechanisms across the material class.

## Findings

### F1: A supported sediment-incubation response is absent

minor / open / confirmed; issue key: aquifer-matrix-causal-graph-gap.

Add the reviewed acetate-to-Fe(II) example while retaining the measured extraction endpoint and exact experimental scope.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed aquifer-sediment incubation graph after preceding acceptance.

- Wait for preceding fixed53 acceptance; refresh source pins and finding heads.
- Apply only the reviewed overlay. Preserve identity, synonyms, genus, xref, source assertion and lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and one native CREATE history for the overlay.
- Force and read the complete canary; regenerate and inspect corpus/site products; pass reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1. Retain experimental and source-access limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rock_core_sediment.yaml; Whole current record | supports | Aquifer rock-or-sediment material, environmental-material parent, aquifer xref, one ORGANISM assertion, REVIEWED/UNGROUNDED lifecycle, no graph. |
| E2 | .temp/soil-causal-20261210/aquifer-matrix-private/exact-context.json; Decision row 300; definition 71; PATHS 1512; GOLD path 970; biosample 318; triads 818-820; studies 3879/4488 | supports | All selected rows read. Material composition and containing aquifer remain distinct. Separate inventory counts and MIxS roles do not replace the frozen assertion or identify an experimental specimen. |
| E3 | .temp/soil-causal-20261210/aquifer-matrix-lear2007-context-refresh.json; Historical b3 capture compared with corrected 4d inputs | supports | The two changed source tables differ only in the previously reviewed nest row. The exact aquifer rows and other 26 captured inputs are unchanged. A fresh 28-input capture retains current provenance. |
| E4 | https://doi.org/10.1128/AEM.01654-06; Materials and Methods: Experimental outline, Analytical techniques, Statistical analysis; Results: Acetate utilization and the microbial reduction of Fe(III) and As(V); Figure 1b | supports | Three replicate SY9IIb sediment microcosms per treatment; 10 mM labeled acetate alone versus unamended, nitrogen atmosphere, 20 C in darkness, 30 days. HCl extraction and ferrozine quantify Fe(II). |
| E5 | https://journals.asm.org/doi/10.1128/AEM.01654-06; Original Figure 1, inspected pixels and caption | supports | Panel b and Results support greater day-30 Fe(II) with acetate; bars are one SE for three replicates. Panel c has differing starting arsenic proportions and is not selected as a graph endpoint. |
| E6 | .temp/soil-causal-20261210/aquifer-matrix-lear2007-source-reading.json; Experimental, measurement and access scope | supports | Keep the acid-extractable endpoint and community incubation scope. No sterile comparator is described; do not claim exclusive microbial mediation, a particular reductase, field rate or exact GOLD specimen. |
| E7 | .temp/soil-causal-20261210/aquifer-matrix-lear2007-projection-proof.json; Complete projected record and isolation | supports | One graph, three nodes and two edges; source-backed experimental context and measured response. Native focused checks pass. No actual event, session history, canonical save or maintained mutation. |

## Limits And Additional Notes

- Same-agent partial assessment; not independent review or comprehensive mechanism coverage.
- One sampled sediment and three microcosm replicates per treatment. No independent aquifer-site replication or consolidated-rock response.
- The selected result is greater acid-extractable Fe(II) at day 30. No independently calculated reduction rate, selected-comparison p-value or field flux is asserted.
- The design does not describe a sterile or killed comparator. Exclusive microbial mediation is not independently established; no taxon, gene or protein causal edge is assigned.
- The source also measures arsenic speciation, but Figure 1c has differing initial proportions. No arsenic endpoint or precision correction is selected here.
- Publisher Methods, Results and Discussion, selected local-original assay sections, and Figure 1 pixels were read. Supplements, raw spectra, exact sequence identities and remaining figure pixels were not assessed.
- Later GOLD export specimens corroborate the material interpretation but do not reconstruct frozen membership or identify the Cambodian experimental specimen. Existing one-ORGANISM attestation is unchanged.
- The exact library fulltext get remains pending at the last poll. Independent native legal access retrieved validated public PMC HTML; the original and publisher figure remain private, with no reuse license established. No upload, registration or sharing claim.
- CBORG discovery/extraction reported budget exhaustion. No paid retry, credential/configuration change or outbound message was made.
- No maintained application, actual event/history or canonical save. Combined compatibility and applied acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T225650Z-aquifer-matrix-acetate-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Aquifer rock or sediment: acetate and Fe(II) accumulation'
started_at: '2026-12-13T22:54:57.854693Z'
finished_at: '2026-12-13T22:56:50.979756Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of the complete current and projected
    records, exact maintained context, original assay Methods and Results, and Figure
    1 pixels. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/aquifer.yaml
    sha256: 1dc5eb930e49ed236c808b27210692cf3520bbcc242c58432502f1809801ab16
    role: context
  - path: data/habitats/terrestrial/rock_core_sediment.yaml
    sha256: 53a3a85cf85c1700c34f6677c8a578e530790ff68749251a4ffb4c36a6b077d4
    role: target
  - path: data/habitats/terrestrial/rock_core_sediment__d94b06e9.yaml
    sha256: d299f13bb2bbb3b3b9be80e886855cdc6d80a9b9c07f70bd541bcdc2f889aace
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
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/mappings/rock_core_sediment/2026-09-09T024713Z-claude-code-1c3b07.yaml
    sha256: 9cb56d0276dccb7f77e0d893db41a5ff7637c4fc749bc7e3caef43c4afac791f
    role: context
  - path: history/mappings/rock_core_sediment/2026-09-09T024714Z-claude-code-68b9d4.yaml
    sha256: b9a781325639e160ad748f40d96a1aa14a8ca69933c113b2703cf98d3c6e5e7a
    role: context
  - path: research/habitats/terrestrial/rock-core-sediment-habitatmech-gold-20fb5b0162-deep-research-claude_code.md
    sha256: 6025462e350f2ee3ad4df5a86685f854a5d7bbec4b1fa79eea2ee24d5f56716d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.20fb5b0162
  path: data/habitats/terrestrial/rock_core_sediment.yaml
  label: aquifer rock or sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_core_sediment.yaml
    role: Maintained target input
summary: The material identity remains defensible. One private graph adds the measured
  acetate-associated increase in acid-extractable Fe(II) from a Cambodian aquifer-sediment
  incubation. The maintained record remains graphless until accepted application.
scope:
  description: One aquifer-matrix material owner and one controlled sediment incubation
    response.
  selection: habitatmech:GOLD.20fb5b0162 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.20fb5b0162
  exclusions:
  - target: Aquifer geological body, broader subsurface rock/core owner, consolidated-rock
      experiments and other Lear assays
    reason: Separate identities or unselected experiments; no graph propagation or
      uniform class-wide response.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/aquifer-matrix-lear2007-private/rock_core_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Focused native validation passed; log SHA256 93a8bd5f1b631139ef861fb08a467032b4ca306587812e01ed1d66e159d347fd.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/rock_core_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Focused native validation passed; log SHA256 43adc47a63772415b7845f685b846802952f613aaabc6d47def604304ac0501a.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/aquifer-matrix-lear2007-private/projection-rock_core_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Focused native validation passed; log SHA256 ec7f321d1aadf7a8818b38ebc4b1c19fbe3157f3d94bbd7c73e402a38f3e6187.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_aquifer_matrix_lear2007.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Only causal_graphs changes for the exact owner; all 3217 other complete
    concepts are unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Private proposal only. The preceding committed batch has a separate full
    quality check still running.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  summary: Private proposal only. The preceding committed batch has a separate full
    quality check still running.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rock_core_sediment.yaml
  locator: Whole current record
  summary: Aquifer rock-or-sediment material, environmental-material parent, aquifer
    xref, one ORGANISM assertion, REVIEWED/UNGROUNDED lifecycle, no graph.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: 53a3a85cf85c1700c34f6677c8a578e530790ff68749251a4ffb4c36a6b077d4
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/aquifer-matrix-private/exact-context.json
  locator: Decision row 300; definition 71; PATHS 1512; GOLD path 970; biosample 318;
    triads 818-820; studies 3879/4488
  summary: All selected rows read. Material composition and containing aquifer remain
    distinct. Separate inventory counts and MIxS roles do not replace the frozen assertion
    or identify an experimental specimen.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: a00b19c807d75edf2028a1ff26909862d3c667e14da2b45dca08a7aefb1b4c25
- evidence_id: E3
  kind: validation
  reference: .temp/soil-causal-20261210/aquifer-matrix-lear2007-context-refresh.json
  locator: Historical b3 capture compared with corrected 4d inputs
  summary: The two changed source tables differ only in the previously reviewed nest
    row. The exact aquifer rows and other 26 captured inputs are unchanged. A fresh
    28-input capture retains current provenance.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: ee0eee90970eb37d93261a781ac949be6113fce923a06304e831a0b7f7c2037d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01654-06
  locator: 'Materials and Methods: Experimental outline, Analytical techniques, Statistical
    analysis; Results: Acetate utilization and the microbial reduction of Fe(III)
    and As(V); Figure 1b'
  summary: Three replicate SY9IIb sediment microcosms per treatment; 10 mM labeled
    acetate alone versus unamended, nitrogen atmosphere, 20 C in darkness, 30 days.
    HCl extraction and ferrozine quantify Fe(II).
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: e4034ad841ea36441c0b287b437a0179e62200d074608c4573ba71eac030ab9e
- evidence_id: E5
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/AEM.01654-06
  locator: Original Figure 1, inspected pixels and caption
  summary: Panel b and Results support greater day-30 Fe(II) with acetate; bars are
    one SE for three replicates. Panel c has differing starting arsenic proportions
    and is not selected as a graph endpoint.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: 79f24c394025e968ce9f5d7c67770a3ae3f5b95377079b0cb261fb2d10ac9ea9
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/aquifer-matrix-lear2007-source-reading.json
  locator: Experimental, measurement and access scope
  summary: Keep the acid-extractable endpoint and community incubation scope. No sterile
    comparator is described; do not claim exclusive microbial mediation, a particular
    reductase, field rate or exact GOLD specimen.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: e8d25f9dfca13504402f0b5f5a04eb476d5633330181dea70cc06793bb588716
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/aquifer-matrix-lear2007-projection-proof.json
  locator: Complete projected record and isolation
  summary: One graph, three nodes and two edges; source-backed experimental context
    and measured response. Native focused checks pass. No actual event, session history,
    canonical save or maintained mutation.
  accessed_at: '2026-12-13T22:56:50.979756Z'
  support: supports
  snapshot_sha256: 3ec51578f96739d8776e2263f610b4ca94a0fb08a02be0be0020081773b7d18c
assessments:
- assessment_id: A1
  area: identity
  topic: Aquifer material and containing geological body
  outcome: supported
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Preserve the material union, environmental-material genus and aquifer xref.
    The broader rock/core record and aquifer geological body remain separate.
- assessment_id: A2
  area: graph
  topic: Acetate-associated Fe(II) accumulation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: The controlled amendment supports a scoped sediment-microcosm response.
    No unmeasured organism or molecular mediator is introduced.
- assessment_id: A3
  area: completeness
  topic: Missing maintained graph and partial scientific coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The reviewed projection is unapplied. One sediment experiment does not
    exhaust mechanisms across the material class.
findings:
- finding_id: F1
  issue_key: aquifer-matrix-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported sediment-incubation response is absent
  description: Add the reviewed acetate-to-Fe(II) example while retaining the measured
    extraction endpoint and exact experimental scope.
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_core_sediment.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Optional causal-graph coverage gap; canonical material identity
    is retained. Resolution requires accepted native application.
actions:
- action_id: R1
  description: Apply the reviewed aquifer-sediment incubation graph after preceding
    acceptance.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.20fb5b0162
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_core_sediment.yaml
    role: Maintained target input
  generator: Native causal overlay and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 acceptance; refresh source pins and finding heads.
  - Apply only the reviewed overlay. Preserve identity, synonyms, genus, xref, source
    assertion and lifecycle.
  - Append one actual ADD_CAUSAL_GRAPH event and one native CREATE history for the
    overlay.
  - Force and read the complete canary; regenerate and inspect corpus/site products;
    pass reproduction, ontology correspondence and fresh full QC.
  - Save an applied scientific follow-up before resolving F1. Retain experimental
    and source-access limits.
limitations:
- Same-agent partial assessment; not independent review or comprehensive mechanism
  coverage.
- One sampled sediment and three microcosm replicates per treatment. No independent
  aquifer-site replication or consolidated-rock response.
- The selected result is greater acid-extractable Fe(II) at day 30. No independently
  calculated reduction rate, selected-comparison p-value or field flux is asserted.
- The design does not describe a sterile or killed comparator. Exclusive microbial
  mediation is not independently established; no taxon, gene or protein causal edge
  is assigned.
- The source also measures arsenic speciation, but Figure 1c has differing initial
  proportions. No arsenic endpoint or precision correction is selected here.
- Publisher Methods, Results and Discussion, selected local-original assay sections,
  and Figure 1 pixels were read. Supplements, raw spectra, exact sequence identities
  and remaining figure pixels were not assessed.
- Later GOLD export specimens corroborate the material interpretation but do not reconstruct
  frozen membership or identify the Cambodian experimental specimen. Existing one-ORGANISM
  attestation is unchanged.
- The exact library fulltext get remains pending at the last poll. Independent native
  legal access retrieved validated public PMC HTML; the original and publisher figure
  remain private, with no reuse license established. No upload, registration or sharing
  claim.
- CBORG discovery/extraction reported budget exhaustion. No paid retry, credential/configuration
  change or outbound message was made.
- No maintained application, actual event/history or canonical save. Combined compatibility
  and applied acceptance remain pending.
links:
- .temp/soil-causal-20261210/aquifer-matrix-lear2007-projection-proof.json
- .temp/soil-causal-20261210/aquifer-matrix-lear2007-projection-reading.json
- .temp/soil-causal-20261210/aquifer-matrix-lear2007-source-reading.json
```
