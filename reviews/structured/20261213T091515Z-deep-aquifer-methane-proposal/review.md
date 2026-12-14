# Deep terrestrial aquifer: a methane response in sampled groundwater cultures

- Review: 20261213T091515Z-deep-aquifer-methane-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:13:47.845059Z
- Finished UTC: 2026-12-13T09:15:15.560040Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private three-node, two-edge graph describes the combined gas-addition response in well-10 groundwater cultures from an author-described deep aquifer system. Existing native fields are preserved; actual application and acceptance are pending.

## Scope And Provenance

Whole exact GOLD deep-subsurface Aquifer record and its maintained identity; a bounded sampled-water experiment.

Selection: habitatmech:GOLD.193fc3b328 from the frozen expanded terrestrial inventory, not the generic ENVO aquifer record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.193fc3b328 | data/habitats/terrestrial/aquifer__394e2237.yaml | generated | Aquifer (deep terrestrial subsurface) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | habitatmech:GOLD.193fc3b328 | Actual exit zero; log SHA256 77f4f310a9c8f8f5657559ff20ee21112cc95c47d653c275e8de5cfadd5014ea. |
| Native focused validation: current-strict | passed | True | habitatmech:GOLD.193fc3b328 | Actual exit zero; log SHA256 6e47f5b9b570d1148116e17210fc1a879b8b2f3132b05e1a9e0d38510c2891a5. |
| Native focused validation: projection-strict | passed | True | habitatmech:GOLD.193fc3b328 | Actual exit zero; log SHA256 764dc0223b4f9c5bcf23451fa9e52c444cd9151253b39284e4256083c3eefc8e. |
| Maintained application and acceptance | unavailable | True | habitatmech:GOLD.193fc3b328 | Private proposal only. Actual event/history, forced maintained canary, full regeneration and acceptance are pending. The live QC run covers an earlier committed batch. |

## Scientific And Domain Assessments

### Exact deep-aquifer owner and sampled water

identity: supported. Targets: habitatmech:GOLD.193fc3b328.

The GOLD path resolves the otherwise ambiguous Aquifer label. The two parents are broader; groundwater is the sampled component, not the aquifer identity. Author-described deep context supports this example without supplying a numerical well depth.

### Combined treatment and measured response

graph: supported. Targets: habitatmech:GOLD.193fc3b328.

A context edge links the sampled aquifer to the experiment. The response edge describes increased laboratory methane production after combined hydrogen/carbon-dioxide addition. It does not separate the gas effects, assign a taxon, or infer coal-carbon transformation or field flux.

### Frozen source counts and lifecycle

provenance: supported. Targets: habitatmech:GOLD.193fc3b328.

The 40 organisms and two ecosystem nodes retain their original meaning. They are neither experiment sample size nor abundance. No new grounding decision, count, definition or REVIEWED status is derived from adding a graph.

### Application and bounded scientific coverage

completeness: concern. Targets: habitatmech:GOLD.193fc3b328.

This private proposal remains unapplied. Source numerical conflicts limit quantitative reuse; the qualitative selected contrast is supported. This review neither certifies universal aquifer mechanisms nor independently validates field observations.

## Findings

### F1: Supported groundwater culture example is not maintained

minor / open / confirmed; issue key: gold-193fc3b328-grundger2015-groundwater-assay-missing.

The exact deep-aquifer record lacks a graph. An inspected primary controlled experiment supports a narrow groundwater-component response, privately validated but not yet applied or accepted.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist this proposal and apply the bounded deep-aquifer overlay.

- Refresh current owner/source hashes and all native finding heads; retain the historical source base.
- Save the scientific proposal before mutation; append one actual ADD_CAUSAL_GRAPH event and one native session history.
- Force and read the complete canary, regenerate without pruning, and inspect complete record and product differences.
- Run required causal, strict, evidence, ontology, corpus, product and full-QC checks; preserve all existing fields and NARROW/SEEDED lifecycle.
- Commit accepted changes and save an applied scientific follow-up before resolving F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/aquifer__394e2237.yaml; Complete maintained target | supports | Minted GOLD aquifer under Deep subsurface with broader aquifer and continental deep-environment parents, 40 ORGANISM assertions and NARROW/SEEDED lifecycle. No taxon, measured parameter or graph is asserted. |
| E2 | .temp/soil-causal-20261210/deep-aquifer-current-native-rows.json; All four selected owner/ontology rows; inspected parent decision and definition | supports | The exact GOLD path has two ecosystem-node IDs and 40 organisms. The ontology defines aquifer as water-bearing geological material. The inspected parent term-request definition is a deep continental environmental system, which is broader than its aquifer component. |
| E3 | https://doi.org/10.3389/fmicb.2015.00200; Sampling, Cultivation and Analytical Methods; methane-rate Results; Figure 2A | supports | Three parallel cultures per condition from well 10 received the gas mixture or no added substrate. Headspace methane was measured by gas chromatography. The author-described deep-aquifer setting supplies sampled-water context. |
| E4 | .temp/soil-causal-20261210/deep-aquifer-grundger2015-source-reading.json; Selected source sections, conflicts and original Figure 2 pixels | supports | The well-10 gas-mixture bar is above its no-substrate control. The response direction is retained; conflicting duration, salinity and rate-unit statements are not adopted as numerical claims. |
| E5 | .temp/soil-causal-20261210/deep-aquifer-grundger2015-projection-proof.json; Native private projection and whole corpus comparison | supports | Only causal_graphs changes in this owner. Every other target field and 3217 unrelated complete concepts is unchanged. No actual event, history or maintained application is claimed. |
| E6 | .temp/soil-causal-20261210/deep-aquifer-grundger2015-acquisition.json; Original full-text identity and permissions | supports | Europe PMC supplied the original XML through the legal access helper. DOI, PMID, PMCID and explicit CC BY permissions were verified. Selected image bytes agree with Figure 2 identity and caption. |
| E7 | .temp/soil-causal-20261210/deep-aquifer-grundger2015-library-get-fulltext-terminal.json; Corrected shared-library lookup outcome | supports | Catalog returned an empty mapping. Initial get and ingest used unsupported kind xml; help showed fulltext is the valid kind. Corrected get also returned a generic failure. No cause or successful sharing is inferred from that failure. |

## Limits And Additional Notes

- This is a same-agent partial proposal assessment. No canonical save, maintained mutation, native event/history, commit or applied acceptance is claimed.
- The complete current record, all four selected owner/ontology rows, relevant deep-parent decision/definition, whole candidate and projection, and complete generated difference were read.
- Selected original Methods and methane-rate Results, original Figure 2 pixels and caption, title/identifiers/permissions, and rendered Table 1 were inspected. Other molecular, isotope, hydrocarbon and sediment claims were not audited.
- The paper calls the setting deep aquifers but does not report numerical well depth in the inspected text. No depth threshold or depth-dependent effect is asserted.
- Three culture bottles per condition from well 10 are incubation replicates, not independent aquifer replicates or a field generalization. No pairwise P value is inferred from separated bars.
- The source describes 94 days of incubation but Figure 2 says 73; Methods and Results differ in rate units; sampling salinity prose conflicts with conductivity/ions in Table 1. No exact duration, numerical response rate, fold change or salinity value is adopted.
- The selected combined addition does not isolate hydrogen versus carbon-dioxide effects or identify the carbon source of methane. Taxon mediation, specific proteins, native coal-carbon conversion and in situ flux remain unassigned.
- BES controls had no detected methane increase according to the source, with data not shown. This supports interpretation but is not curated as an additional causal edge.
- No prior target review or maintained curation match was found with hidden/ignored-inclusive searches; canonical review traversal and native overlay loading independently confirmed the selected absence. This is not a whole-corpus coverage claim.
- Shared catalog/get were attempted. Unsupported-kind calls were corrected after reading help; the supported get still failed generically. Public legal discovery produced a validated CC BY source. Sharing outcomes remain governed by the separate actual registration receipts.
- The fixed 53-record application plan is unchanged. Current live QC concerns the earlier committed 24-owner batch, not this private proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T091515Z-deep-aquifer-methane-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Deep terrestrial aquifer: a methane response in sampled groundwater cultures'
started_at: '2026-12-13T09:13:47.845059Z'
finished_at: '2026-12-13T09:15:15.560040Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    selected native rows, source Methods and Results, original Figure 2, whole private
    candidate and projection, and complete generated difference. No independent peer
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/aquifer__394e2237.yaml
    sha256: f6275d162eb3ead96ee7718360f87477000b4416460f12462a3cd2f5e84c4c4a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.193fc3b328
  path: data/habitats/terrestrial/aquifer__394e2237.yaml
  label: Aquifer (deep terrestrial subsurface)
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquifer__394e2237.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact deep-subsurface aquifer path and frozen organism assertions
summary: One private three-node, two-edge graph describes the combined gas-addition
  response in well-10 groundwater cultures from an author-described deep aquifer system.
  Existing native fields are preserved; actual application and acceptance are pending.
scope:
  description: Whole exact GOLD deep-subsurface Aquifer record and its maintained
    identity; a bounded sampled-water experiment.
  selection: habitatmech:GOLD.193fc3b328 from the frozen expanded terrestrial inventory,
    not the generic ENVO aquifer record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.193fc3b328
  exclusions:
  - target: Generic aquifer owner, sediment experiments, source-wide taxon mediation
      and all deep aquifers
    reason: The selected target and comparison are exact. Neither shared label nor
      mechanism plausibility supports transfer to other owners or all groundwater
      conditions.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/deep-aquifer-grundger2015-private/aquifer__394e2237.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.193fc3b328
  summary: Actual exit zero; log SHA256 77f4f310a9c8f8f5657559ff20ee21112cc95c47d653c275e8de5cfadd5014ea.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/aquifer__394e2237.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.193fc3b328
  summary: Actual exit zero; log SHA256 6e47f5b9b570d1148116e17210fc1a879b8b2f3132b05e1a9e0d38510c2891a5.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/deep-aquifer-grundger2015-private/projection-aquifer__394e2237.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.193fc3b328
  summary: Actual exit zero; log SHA256 764dc0223b4f9c5bcf23451fa9e52c444cd9151253b39284e4256083c3eefc8e.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.193fc3b328
  summary: Private proposal only. Actual event/history, forced maintained canary,
    full regeneration and acceptance are pending. The live QC run covers an earlier
    committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/aquifer__394e2237.yaml
  locator: Complete maintained target
  summary: Minted GOLD aquifer under Deep subsurface with broader aquifer and continental
    deep-environment parents, 40 ORGANISM assertions and NARROW/SEEDED lifecycle.
    No taxon, measured parameter or graph is asserted.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: f6275d162eb3ead96ee7718360f87477000b4416460f12462a3cd2f5e84c4c4a
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/deep-aquifer-current-native-rows.json
  locator: All four selected owner/ontology rows; inspected parent decision and definition
  summary: The exact GOLD path has two ecosystem-node IDs and 40 organisms. The ontology
    defines aquifer as water-bearing geological material. The inspected parent term-request
    definition is a deep continental environmental system, which is broader than its
    aquifer component.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: e41676fbd5a55e3522b2e62876ee0ee1df587693d3582a10327fa5a9e4c3155f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2015.00200
  locator: Sampling, Cultivation and Analytical Methods; methane-rate Results; Figure
    2A
  summary: Three parallel cultures per condition from well 10 received the gas mixture
    or no added substrate. Headspace methane was measured by gas chromatography. The
    author-described deep-aquifer setting supplies sampled-water context.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: d14e610397135b39b3f205a1535f3816fa32cbfa5329ea38650449259c2e3020
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/deep-aquifer-grundger2015-source-reading.json
  locator: Selected source sections, conflicts and original Figure 2 pixels
  summary: The well-10 gas-mixture bar is above its no-substrate control. The response
    direction is retained; conflicting duration, salinity and rate-unit statements
    are not adopted as numerical claims.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: a72f24f72f5c2a5f440d2dd39300a9d491b8d99a2022c1ee01fc959ee5a8918a
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/deep-aquifer-grundger2015-projection-proof.json
  locator: Native private projection and whole corpus comparison
  summary: Only causal_graphs changes in this owner. Every other target field and
    3217 unrelated complete concepts is unchanged. No actual event, history or maintained
    application is claimed.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: 7a268ab9d2350acaaf4241f4d272b83a3f45a4dd23fdaf0b8e5767f5c14e1c98
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/deep-aquifer-grundger2015-acquisition.json
  locator: Original full-text identity and permissions
  summary: Europe PMC supplied the original XML through the legal access helper. DOI,
    PMID, PMCID and explicit CC BY permissions were verified. Selected image bytes
    agree with Figure 2 identity and caption.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: 93f95a03cad6945dffebd97beb411e89c4dad821d5e406dae4185a46ff9225bb
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/deep-aquifer-grundger2015-library-get-fulltext-terminal.json
  locator: Corrected shared-library lookup outcome
  summary: Catalog returned an empty mapping. Initial get and ingest used unsupported
    kind xml; help showed fulltext is the valid kind. Corrected get also returned
    a generic failure. No cause or successful sharing is inferred from that failure.
  accessed_at: '2026-12-13T09:15:15.560040Z'
  support: supports
  snapshot_sha256: 7c27e804c83703957177fb2f88c5087d919f69fcbf2b3394190247e3cde1e554
assessments:
- assessment_id: A1
  area: identity
  topic: Exact deep-aquifer owner and sampled water
  outcome: supported
  target_ids:
  - habitatmech:GOLD.193fc3b328
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The GOLD path resolves the otherwise ambiguous Aquifer label. The two parents
    are broader; groundwater is the sampled component, not the aquifer identity. Author-described
    deep context supports this example without supplying a numerical well depth.
- assessment_id: A2
  area: graph
  topic: Combined treatment and measured response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.193fc3b328
  evidence_ids:
  - E3
  - E4
  - E5
  summary: A context edge links the sampled aquifer to the experiment. The response
    edge describes increased laboratory methane production after combined hydrogen/carbon-dioxide
    addition. It does not separate the gas effects, assign a taxon, or infer coal-carbon
    transformation or field flux.
- assessment_id: A3
  area: provenance
  topic: Frozen source counts and lifecycle
  outcome: supported
  target_ids:
  - habitatmech:GOLD.193fc3b328
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The 40 organisms and two ecosystem nodes retain their original meaning.
    They are neither experiment sample size nor abundance. No new grounding decision,
    count, definition or REVIEWED status is derived from adding a graph.
- assessment_id: A4
  area: completeness
  topic: Application and bounded scientific coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.193fc3b328
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  summary: This private proposal remains unapplied. Source numerical conflicts limit
    quantitative reuse; the qualitative selected contrast is supported. This review
    neither certifies universal aquifer mechanisms nor independently validates field
    observations.
findings:
- finding_id: F1
  issue_key: gold-193fc3b328-grundger2015-groundwater-assay-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported groundwater culture example is not maintained
  description: The exact deep-aquifer record lacks a graph. An inspected primary controlled
    experiment supports a narrow groundwater-component response, privately validated
    but not yet applied or accepted.
  target_ids:
  - habitatmech:GOLD.193fc3b328
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquifer__394e2237.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A goal-specific missing supported example, not a claim that
    every aquifer needs the same mechanism or that frozen GOLD observations are defective.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist this proposal and apply the bounded
    deep-aquifer overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.193fc3b328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquifer__394e2237.yaml
    role: Future authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current owner/source hashes and all native finding heads; retain the historical
    source base.
  - Save the scientific proposal before mutation; append one actual ADD_CAUSAL_GRAPH
    event and one native session history.
  - Force and read the complete canary, regenerate without pruning, and inspect complete
    record and product differences.
  - Run required causal, strict, evidence, ontology, corpus, product and full-QC checks;
    preserve all existing fields and NARROW/SEEDED lifecycle.
  - Commit accepted changes and save an applied scientific follow-up before resolving
    F1.
limitations:
- This is a same-agent partial proposal assessment. No canonical save, maintained
  mutation, native event/history, commit or applied acceptance is claimed.
- The complete current record, all four selected owner/ontology rows, relevant deep-parent
  decision/definition, whole candidate and projection, and complete generated difference
  were read.
- Selected original Methods and methane-rate Results, original Figure 2 pixels and
  caption, title/identifiers/permissions, and rendered Table 1 were inspected. Other
  molecular, isotope, hydrocarbon and sediment claims were not audited.
- The paper calls the setting deep aquifers but does not report numerical well depth
  in the inspected text. No depth threshold or depth-dependent effect is asserted.
- Three culture bottles per condition from well 10 are incubation replicates, not
  independent aquifer replicates or a field generalization. No pairwise P value is
  inferred from separated bars.
- The source describes 94 days of incubation but Figure 2 says 73; Methods and Results
  differ in rate units; sampling salinity prose conflicts with conductivity/ions in
  Table 1. No exact duration, numerical response rate, fold change or salinity value
  is adopted.
- The selected combined addition does not isolate hydrogen versus carbon-dioxide effects
  or identify the carbon source of methane. Taxon mediation, specific proteins, native
  coal-carbon conversion and in situ flux remain unassigned.
- BES controls had no detected methane increase according to the source, with data
  not shown. This supports interpretation but is not curated as an additional causal
  edge.
- No prior target review or maintained curation match was found with hidden/ignored-inclusive
  searches; canonical review traversal and native overlay loading independently confirmed
  the selected absence. This is not a whole-corpus coverage claim.
- Shared catalog/get were attempted. Unsupported-kind calls were corrected after reading
  help; the supported get still failed generically. Public legal discovery produced
  a validated CC BY source. Sharing outcomes remain governed by the separate actual
  registration receipts.
- The fixed 53-record application plan is unchanged. Current live QC concerns the
  earlier committed 24-owner batch, not this private proposal.
links:
- https://doi.org/10.3389/fmicb.2015.00200
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4367440/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4367440/figure/F2/
- .temp/soil-causal-20261210/deep-aquifer-grundger2015-projection-proof.json
- .temp/soil-causal-20261210/deep-aquifer-grundger2015-source-reading.json
- .temp/soil-causal-20261210/deep-aquifer-grundger2015-acquisition.json
- .temp/soil-causal-20261210/deep-aquifer-grundger2015-library-get-fulltext-terminal.json
```
