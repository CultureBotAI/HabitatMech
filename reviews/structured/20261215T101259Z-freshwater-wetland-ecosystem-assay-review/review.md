# Freshwater wetland enzyme activity under chronic brackish-water addition

- Review: 20261215T101259Z-freshwater-wetland-ecosystem-assay-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:08:53.542733Z
- Finished UTC: 2026-12-15T10:12:59.540629Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

In March 2015 the summed potential activity of four carbon-acquiring enzymes was lower in press plots. Herbert et al. report 53% for their comparison with the control and freshwater plots together (reported p &lt; 0.05). The publication supplies no separate freshwater-only effect size or pairwise p value.

## Scope And Provenance

Review of the complete c384 target, native input rows, current finding heads and evidence for the selected experimental graph.

Selection: One wetland record with a direct experimental comparison and an unoccupied graph slot.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000243 | data/habitats/other/freshwater_wetland_ecosystem.yaml | generated | freshwater wetland ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed input and row identity | passed | True | ENVO:00000243 | Current record and tracked inputs match the captured c384 commit. Checked source identifiers: ENVO:00000243, freshwater wetland ecosystem. |
| Native graph and closed-schema projection | passed | True | ENVO:00000243 | The native generator reproduced the original target byte for byte. All three selected owners were the only changed records among 3218. This owner gained only its graph. |
| Native finding lineage | passed | True | ENVO:00000243 | Checked 2795 local canonical review pairs with native aggregation of the pertinent families. No prior finding family targeted this record. |

## Scientific And Domain Assessments

### Sample and habitat identity

identity: supported. Targets: ENVO:00000243.

The sampled soil came from an initially freshwater tidal marsh at Champney Island, Georgia, beside the Altamaha River. It is a field example of ENVO:00000243. The PREGO source independently carries 201 TAXON assertions and 25 ranked taxa. Its sole broader parent is ENVO:01001209.

### Assigned contrast and observed response

graph: supported. Targets: ENVO:00000243.

In March 2015 the summed potential activity of four carbon-acquiring enzymes was lower in press plots. Herbert et al. report 53% for their comparison with the control and freshwater plots together (reported p &lt; 0.05). The publication supplies no separate freshwater-only effect size or pairwise p value.

### Sampling and outcome units

quantity: supported. Targets: ENVO:00000243.

Five treatments were randomized within six elevation blocks. Press plots received the brackish seawater–river-water mixture and freshwater-addition plots received river water, about 265 L per application four times weekly. Figure 3 gives six field replicates and SE. The three wells per soil assay are technical replicates. Five leaking plots were discontinued from March, with statistical exclusion from July.

### Record inputs and finding continuity

provenance: supported. Targets: ENVO:00000243.

Current record and tracked inputs match the captured c384 commit. Checked source identifiers: ENVO:00000243, freshwater wetland ecosystem. No prior finding family targeted this record.

## Findings

### F1: A controlled freshwater-wetland soil assay example awaits application

minor / open / confirmed; issue key: envo-00000243-bounded-causal-evidence-gap.

The committed record has no causal graph. In March 2015 the summed potential activity of four carbon-acquiring enzymes was lower in press plots. Herbert et al. report 53% for their comparison with the control and freshwater plots together (reported p &lt; 0.05). The publication supplies no separate freshwater-only effect size or pairwise p value.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed comparison to this habitat through its authoritative causal overlay.

- Save this assessment with its committed source inputs.
- Append one graph event and one native history, seed and inspect the full target canary, and validate the overlay and generated record.
- Keep the reviewed treatment, experimental units and measured endpoint. Confirm the generated products and full suite on the integrated commit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/freshwater_wetland_ecosystem.yaml; Complete record and source attestations at c384dd71b7917fc104fb73438564508349d91169 | supports | ENVO defines the owner as a wetland inundated with low-salt water. Its PREGO source carries 201 TAXON assertions. The record lists 25 characteristic taxa and ENVO:01001209 as its sole parent. |
| E2 | https://doi.org/10.1007/s10533-018-0436-z; SALTEx site and treatments, extracellular enzyme methods, C-acquiring enzyme results, Figure 3 and supplement | supports | The sampled soil came from an initially freshwater tidal marsh at Champney Island, Georgia, beside the Altamaha River. In March 2015 the summed potential activity of four carbon-acquiring enzymes was lower in press plots. Herbert et al. report 53% for their comparison with the control and freshwater plots together (reported p &lt; 0.05). The publication supplies no separate freshwater-only effect size or pairwise p value. Five treatments were randomized within six elevation blocks. Press plots received the brackish seawater–river-water mixture and freshwater-addition plots received river water, about 265 L per application four times weekly. Figure 3 gives six field replicates and SE. The three wells per soil assay are technical replicates. Five leaking plots were discontinued from March, with statistical exclusion from July. |
| E3 | src/habitatmech/seed.py; Native projected record before its new event | supports | Among 3218 generated concepts, this record gains only the causal_graphs field. The validated graph content before its event has SHA-256 3ef27497e2de28a41f3ee87e856a4c456452de067c540e497416599f1b1dd710. |

## Limits And Additional Notes

- The water sources differed in nutrients and organic carbon as well as salinity. The field treatment cannot separate their individual effects.
- Homogenized 0–25 cm soil was tested in a substrate-supplied laboratory assay. Summed potential activity cannot identify an organism, attribute individual enzyme effects, or quantify field decomposition.
- This is the SALTEx experiment also assessed for a generic marsh. Its reuse supplies one experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T101259Z-freshwater-wetland-ecosystem-assay-review
kind: record
repository: CultureBotAI/HabitatMech
title: Freshwater wetland enzyme activity under chronic brackish-water addition
started_at: '2026-12-15T10:08:53.542733Z'
finished_at: '2026-12-15T10:12:59.540629Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the complete target, the original study
    and the corrected candidate in this worktree before application. This is a self-review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: In March 2015 the summed potential activity of four carbon-acquiring enzymes
  was lower in press plots. Herbert et al. report 53% for their comparison with the
  control and freshwater plots together (reported p < 0.05). The publication supplies
  no separate freshwater-only effect size or pairwise p value.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 1e3b4c9c7d6b0c399500d8a11c8c74593621a3a53b7a6e9b14b59869477457e3
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/freshwater_wetland_ecosystem.yaml
    sha256: 60d1972157743761b976b6f6fb651906334b1e32cc6af5ee5debc301273d0f84
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000243
  path: data/habitats/other/freshwater_wetland_ecosystem.yaml
  label: freshwater wetland ecosystem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/freshwater_wetland_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Contributing source-specific decisions; native status preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition policy; current ENVO definition and PREGO scope preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source-label policy
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat association count, score and lexical provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO ranked taxon associations and missing-label semantics
scope:
  description: Review of the complete c384 target, native input rows, current finding
    heads and evidence for the selected experimental graph.
  selection: One wetland record with a direct experimental comparison and an unoccupied
    graph slot.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000243
  exclusions: []
checks:
- check_id: C1
  name: Committed input and row identity
  required: true
  status: passed
  target_ids:
  - ENVO:00000243
  summary: 'Current record and tracked inputs match the captured c384 commit. Checked
    source identifiers: ENVO:00000243, freshwater wetland ecosystem.'
- check_id: C2
  name: Native graph and closed-schema projection
  required: true
  status: passed
  target_ids:
  - ENVO:00000243
  summary: The native generator reproduced the original target byte for byte. All
    three selected owners were the only changed records among 3218. This owner gained
    only its graph.
- check_id: C3
  name: Native finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:00000243
  summary: Checked 2795 local canonical review pairs with native aggregation of the
    pertinent families. No prior finding family targeted this record.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/freshwater_wetland_ecosystem.yaml
  locator: Complete record and source attestations at c384dd71b7917fc104fb73438564508349d91169
  summary: ENVO defines the owner as a wetland inundated with low-salt water. Its
    PREGO source carries 201 TAXON assertions. The record lists 25 characteristic
    taxa and ENVO:01001209 as its sole parent.
  accessed_at: '2026-12-15T10:12:59.540629Z'
  support: supports
  snapshot_sha256: 60d1972157743761b976b6f6fb651906334b1e32cc6af5ee5debc301273d0f84
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-018-0436-z
  locator: SALTEx site and treatments, extracellular enzyme methods, C-acquiring enzyme
    results, Figure 3 and supplement
  summary: The sampled soil came from an initially freshwater tidal marsh at Champney
    Island, Georgia, beside the Altamaha River. In March 2015 the summed potential
    activity of four carbon-acquiring enzymes was lower in press plots. Herbert et
    al. report 53% for their comparison with the control and freshwater plots together
    (reported p < 0.05). The publication supplies no separate freshwater-only effect
    size or pairwise p value. Five treatments were randomized within six elevation
    blocks. Press plots received the brackish seawater–river-water mixture and freshwater-addition
    plots received river water, about 265 L per application four times weekly. Figure
    3 gives six field replicates and SE. The three wells per soil assay are technical
    replicates. Five leaking plots were discontinued from March, with statistical
    exclusion from July.
  accessed_at: '2026-12-15T10:12:59.540629Z'
  support: supports
  snapshot_sha256: 1f90c0e0c619b0e7bcda9e6079e0b679cdb3c2312023d1c1243bd8248d0fbc49
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Native projected record before its new event
  summary: Among 3218 generated concepts, this record gains only the causal_graphs
    field. The validated graph content before its event has SHA-256 3ef27497e2de28a41f3ee87e856a4c456452de067c540e497416599f1b1dd710.
  accessed_at: '2026-12-15T10:12:59.540629Z'
  support: supports
  snapshot_sha256: 45b350874b493e8adb7f65feeb292ff4ac09e360ab21cce231c8c090b3c36507
findings:
- finding_id: F1
  issue_key: envo-00000243-bounded-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled freshwater-wetland soil assay example awaits application
  description: The committed record has no causal graph. In March 2015 the summed
    potential activity of four carbon-acquiring enzymes was lower in press plots.
    Herbert et al. report 53% for their comparison with the control and freshwater
    plots together (reported p < 0.05). The publication supplies no separate freshwater-only
    effect size or pairwise p value.
  target_ids:
  - ENVO:00000243
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/freshwater_wetland_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
actions:
- action_id: R1
  description: Apply the reviewed comparison to this habitat through its authoritative
    causal overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000243
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/freshwater_wetland_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save this assessment with its committed source inputs.
  - Append one graph event and one native history, seed and inspect the full target
    canary, and validate the overlay and generated record.
  - Keep the reviewed treatment, experimental units and measured endpoint. Confirm
    the generated products and full suite on the integrated commit.
assessments:
- assessment_id: A1
  area: identity
  topic: Sample and habitat identity
  outcome: supported
  target_ids:
  - ENVO:00000243
  evidence_ids:
  - E1
  - E2
  summary: The sampled soil came from an initially freshwater tidal marsh at Champney
    Island, Georgia, beside the Altamaha River. It is a field example of ENVO:00000243.
    The PREGO source independently carries 201 TAXON assertions and 25 ranked taxa.
    Its sole broader parent is ENVO:01001209.
- assessment_id: A2
  area: graph
  topic: Assigned contrast and observed response
  outcome: supported
  target_ids:
  - ENVO:00000243
  evidence_ids:
  - E2
  - E3
  summary: In March 2015 the summed potential activity of four carbon-acquiring enzymes
    was lower in press plots. Herbert et al. report 53% for their comparison with
    the control and freshwater plots together (reported p < 0.05). The publication
    supplies no separate freshwater-only effect size or pairwise p value.
- assessment_id: A3
  area: quantity
  topic: Sampling and outcome units
  outcome: supported
  target_ids:
  - ENVO:00000243
  evidence_ids:
  - E2
  summary: Five treatments were randomized within six elevation blocks. Press plots
    received the brackish seawater–river-water mixture and freshwater-addition plots
    received river water, about 265 L per application four times weekly. Figure 3
    gives six field replicates and SE. The three wells per soil assay are technical
    replicates. Five leaking plots were discontinued from March, with statistical
    exclusion from July.
- assessment_id: A4
  area: provenance
  topic: Record inputs and finding continuity
  outcome: supported
  target_ids:
  - ENVO:00000243
  evidence_ids:
  - E1
  - E3
  summary: 'Current record and tracked inputs match the captured c384 commit. Checked
    source identifiers: ENVO:00000243, freshwater wetland ecosystem. No prior finding
    family targeted this record.'
limitations:
- The water sources differed in nutrients and organic carbon as well as salinity.
  The field treatment cannot separate their individual effects.
- Homogenized 0–25 cm soil was tested in a substrate-supplied laboratory assay. Summed
  potential activity cannot identify an organism, attribute individual enzyme effects,
  or quantify field decomposition.
- This is the SALTEx experiment also assessed for a generic marsh. Its reuse supplies
  one experiment.
links:
- https://doi.org/10.1007/s10533-018-0436-z
```
