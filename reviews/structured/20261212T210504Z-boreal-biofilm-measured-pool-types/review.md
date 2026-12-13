# Boreal subsoil and soil biofilm: chemical-pool node types

- Review: 20261212T210504Z-boreal-biofilm-measured-pool-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T21:03:54.601396Z
- Finished UTC: 2026-12-12T21:05:04Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three explicit material-pool nodes have validated private CHEMICAL corrections. A separate mycelial-biomass STATE mismatch remains unresolved. Two minor findings remain open; no maintained application or new coverage is claimed.

## Scope And Provenance

Four selected endpoint types in two current graphs, with all current record components read for preservation.

Selection: Exact boreal B-horizon and soil-biofilm owners in the bounded STATE/QUALITY diagnostic.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |
| habitatmech:GOLD.331b32cbb4 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml | generated | soil biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay validation | passed | True | habitatmech:GOLD.fd21f91e1f | Actual zero exit; log .temp/soil-causal-20261210/boreal-biofilm-chemical-validate-b_horizon_subsoil__651ed64d.log SHA256 42ed95de93fc5ed3bde45cdc0793e31435c5fff5ae37f975d49023954b72fd9f |
| Private overlay validation | passed | True | habitatmech:GOLD.331b32cbb4 | Actual zero exit; log .temp/soil-causal-20261210/boreal-biofilm-chemical-validate-biofilm__b8c0edc9.log SHA256 13673e124ee63ba27208860dddfa85d5a8d75b68a60b68c672ae672370c308fa |
| Independent full-corpus projection | passed | True | habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Successful proof receipt: exactly three node_type fields change; all other target content and 3216 other complete concepts remain equal. |
| Maintained application and acceptance | skipped | True | habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual updates/history, forced canaries, full generation/render, required gates and applied finding disposition remain pending. The separate mycelial endpoint remains unresolved. |

## Scientific And Domain Assessments

### Chemical material pool meaning

graph: supported. Targets: habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4.

Two 13C-containing soil/solution pools and operational EPS polysaccharide/protein material fit CHEMICAL. Their descriptions retain source mixing, assay and mediation limits; every other target component is preserved.

### Separate mycelial biomass type remains unresolved

graph: concern. Targets: habitatmech:GOLD.fd21f91e1f.

Reported mg per layer is not the native cellular STATE meaning. Its replacement is unselected, and the private correction deliberately retains it pending further representation work.

### Unapplied corrections and retained scientific limits

completeness: concern. Targets: habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4.

Structural projection does not apply the changes, establish future integration compatibility or re-adjudicate prior findings. No graph, node or edge is added.

## Findings

### F1: Three chemical material pools use cellular STATE

minor / open / confirmed; issue key: boreal-biofilm-three-chemical-pool-node-types.

Retype boreal_b_soil_tracer, boreal_b_solution_tracer and soil_biofilm_hu2026_eps as CHEMICAL, retaining their exact labels, operational measurement descriptions, stable identities, edges and evidence.

### F2: Reported mycelial biomass does not denote a cellular steady state

minor / open / confirmed; issue key: boreal-b-horizon-mycelial-mass-state-type.

boreal_b_reported_mycelium describes mg per soil layer from a sampling system, with supplemental scaling details unverified. STATE is not the stated quantity. A faithful replacement within existing native types is not established by this review; do not silently classify mixed mycelial mass as a chemical species, a taxon count or a metabolic rate.

## Recommended Actions And Acceptance Checks

### R1

Apply only the three verified material-pool type substitutions through maintained overlays.

- Recheck current input bytes and future integration compatibility; preserve all identities and other content.
- Append two actual update events and two native session histories, inspect forced canaries, regenerate and render.
- Run required gates and save a linked applied disposition for F1 while explicitly retaining F2.

### R2

Resolve the representation of the separately reported mycelial biomass measurement.

- Reassess the precise measured quantity against retained Methods and native type definitions.
- Document a faithful compatible representation or an explicit schema gap; do not broaden STATE/QUALITY or change the biological interpretation merely to pass validation.
- Preserve unverified supplemental scaling, treatment scope and all stable graph IDs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml; Whole current non-graph fields and equal maintained graph, including all three response endpoints | supports | The boreal B-horizon graph separately describes reported mycelial biomass, soil 13C and filtered solution 13C. Only the two isotope-containing material nodes are proposed as CHEMICAL. The mycelial endpoint and its unverified supplemental scaling remain unchanged. Preserve UNGROUNDED/REVIEWED status, horizon genus, absent assertion count, source path, synonym and actual history. |
| E2 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml; Whole current non-graph fields and equal maintained graph | supports | The soil-biofilm node explicitly describes extracted polysaccharide/protein material. CHEMICAL preserves that mixed operational material, without assigning a named protein, purified molecule or absolute biofilm thickness. Preserve biofilm identity, seven GOLD ORGANISM assertions, synonym, parent and existing events. |
| E3 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum STATE, CHEMICAL, QUALITY, COMMUNITY and related types | supports | STATE is cellular bioenergetic or molecular state; CHEMICAL is chemical entity. The three explicit material pools fit CHEMICAL. Author-reported mycelial mass is not a cellular steady state; no alternative node meaning has been justified here for that separate measured endpoint. |
| E4 | .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-projection-proof.json; Two actual overlay validations and full native projection | supports | Actual successful native projection changes exactly three node_type fields across two owners, preserves every other target component including mycelial STATE, and leaves 3216 other complete concepts equal. Closed-schema writing was used. |
| E5 | reviews/structured/20261210T152529Z-forest-subsoil-parent-citation-and-definition-audit/review.yaml; Entire human-readable prior review, especially Mahmood Methods/Results locator and supplemental limitation | supports | Historical source reading supports the complete reconstructed-profile comparison and distinct tracer endpoints. The whole-profile treatment changes both O and B soil amounts; source attribution and supplemental mycelial scaling remain unresolved. Historical parent/citation/definition findings and other owners are not re-adjudicated. |
| E6 | reviews/structured/20261211T134244Z-soil-biofilm-inoculation-responses/review.yaml; Entire human-readable source review, especially EPS Methods and original Figure 3 assessment | supports | Historical Hu source assessment supports increased operationally extracted polysaccharide/protein material after reported wild-type inoculation. The hysteresis response remains parallel; no EPS-only mediator or exact strain/gene necessity is inferred. No fresh source access occurred. |
| E7 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Selected soil-biofilm assessment A18 and resolved F38 only | supports | The prior graph-addition finding was resolved after application. This new type finding is distinct and does not supersede that finding or the other 81 target assessments. |
| E8 | .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-prior-index.json; Physical recursive ignored-inclusive canonical exact-target index | supports | Three canonical bundles match exact targets. Relevant predecessor findings concern parent/citation/definition correction and graph addition; no prior matching endpoint-type finding was found in this bounded index. Other review scopes and findings retain their status. |

## Limits And Additional Notes

- Partial same-agent node-type assessment. No fresh primary-source, taxonomic, source-observation or whole-record scientific acceptance is claimed.
- The chemical-pool candidate changes three type fields only. The mycelial-biomass mismatch remains open and unchanged.
- Prior reviews describe historical parent/citation/definition and graph-presence states. Their dispositions are not changed by this bounded observation.
- No acquisition, upload, source-sharing claim, maintained edit or actual provenance event occurred.
- This independent proposal is outside the fourteen-owner plan and the other endpoint correction proposals. Actual integration compatibility and all application gates remain outstanding.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T210504Z-boreal-biofilm-measured-pool-types
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Boreal subsoil and soil biofilm: chemical-pool node types'
started_at: '2026-12-12T21:03:54.601396Z'
finished_at: '2026-12-12T21:05:04Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent complete current-component reading and bounded type
    assessment; no fresh primary-source or independent scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Three explicit material-pool nodes have validated private CHEMICAL corrections.
  A separate mycelial-biomass STATE mismatch remains unresolved. Two minor findings
  remain open; no maintained application or new coverage is claimed.
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    sha256: 2392b523cf6d51f93109d2df66c3e2ad2bb0fcfebddafaf9423ad5f7ad1bb565
    role: context
  - path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    sha256: 0adf8a6a3d9410ad063d31e9258db4b5b0ca423b0f53e5937f693fab7a8ff8e7
    role: context
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: 0e12a6e6c2d60e0681e390fa8e173a2094cd0e4e356901fe648e7d4273c6c562
    role: target
  - path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
    sha256: 314c8ab8b30b8b095147501ce3a3ed50dfd4a68e969409a6c1543d844049ec8b
    role: target
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261210T152529Z-forest-subsoil-parent-citation-and-definition-audit/review.yaml
    sha256: 44aceba1d06baee98d2f0c51bf8ff015930ed471ba2efcb4b4ef967cb742404b
    role: context
  - path: reviews/structured/20261211T134244Z-soil-biofilm-inoculation-responses/review.yaml
    sha256: 41868393915d377ac370a807db45f15867047f8e62fa5e36c2267be2d7dd2f18
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.fd21f91e1f
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  label: boreal forest soil B horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.331b32cbb4
  path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  label: soil biofilm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: Four selected endpoint types in two current graphs, with all current
    record components read for preservation.
  selection: Exact boreal B-horizon and soil-biofilm owners in the bounded STATE/QUALITY
    diagnostic.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  exclusions:
  - target: Fresh source experiments, supplemental scaling and broader metadata finding
      disposition
    reason: Retained source assessments provide context. This review corrects explicit
      pool meanings without reasserting complete scientific acceptance or inventing
      missing assay details.
checks:
- check_id: C1
  name: Private overlay validation
  command: just validate-causal .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-candidates/b_horizon_subsoil__651ed64d.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  summary: Actual zero exit; log .temp/soil-causal-20261210/boreal-biofilm-chemical-validate-b_horizon_subsoil__651ed64d.log
    SHA256 42ed95de93fc5ed3bde45cdc0793e31435c5fff5ae37f975d49023954b72fd9f
- check_id: C2
  name: Private overlay validation
  command: just validate-causal .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-candidates/biofilm__b8c0edc9.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: Actual zero exit; log .temp/soil-causal-20261210/boreal-biofilm-chemical-validate-biofilm__b8c0edc9.log
    SHA256 13673e124ee63ba27208860dddfa85d5a8d75b68a60b68c672ae672370c308fa
- check_id: C3
  name: Independent full-corpus projection
  command: uv run python .temp/soil-causal-20261210/project_boreal_biofilm_chemical_endpoints.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: 'Successful proof receipt: exactly three node_type fields change; all other
    target content and 3216 other complete concepts remain equal.'
- check_id: C4
  name: Maintained application and acceptance
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual updates/history, forced canaries, full generation/render, required
    gates and applied finding disposition remain pending. The separate mycelial endpoint
    remains unresolved.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  locator: Whole current non-graph fields and equal maintained graph, including all
    three response endpoints
  summary: The boreal B-horizon graph separately describes reported mycelial biomass,
    soil 13C and filtered solution 13C. Only the two isotope-containing material nodes
    are proposed as CHEMICAL. The mycelial endpoint and its unverified supplemental
    scaling remain unchanged. Preserve UNGROUNDED/REVIEWED status, horizon genus,
    absent assertion count, source path, synonym and actual history.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 0e12a6e6c2d60e0681e390fa8e173a2094cd0e4e356901fe648e7d4273c6c562
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  locator: Whole current non-graph fields and equal maintained graph
  summary: The soil-biofilm node explicitly describes extracted polysaccharide/protein
    material. CHEMICAL preserves that mixed operational material, without assigning
    a named protein, purified molecule or absolute biofilm thickness. Preserve biofilm
    identity, seven GOLD ORGANISM assertions, synonym, parent and existing events.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 314c8ab8b30b8b095147501ce3a3ed50dfd4a68e969409a6c1543d844049ec8b
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum STATE, CHEMICAL, QUALITY, COMMUNITY and related types
  summary: STATE is cellular bioenergetic or molecular state; CHEMICAL is chemical
    entity. The three explicit material pools fit CHEMICAL. Author-reported mycelial
    mass is not a cellular steady state; no alternative node meaning has been justified
    here for that separate measured endpoint.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-projection-proof.json
  locator: Two actual overlay validations and full native projection
  summary: Actual successful native projection changes exactly three node_type fields
    across two owners, preserves every other target component including mycelial STATE,
    and leaves 3216 other complete concepts equal. Closed-schema writing was used.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: d279b62259c72cf3a94018f505122b26b105b09642b3510f26a42c557829f6e3
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T152529Z-forest-subsoil-parent-citation-and-definition-audit/review.yaml
  locator: Entire human-readable prior review, especially Mahmood Methods/Results
    locator and supplemental limitation
  summary: Historical source reading supports the complete reconstructed-profile comparison
    and distinct tracer endpoints. The whole-profile treatment changes both O and
    B soil amounts; source attribution and supplemental mycelial scaling remain unresolved.
    Historical parent/citation/definition findings and other owners are not re-adjudicated.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 44aceba1d06baee98d2f0c51bf8ff015930ed471ba2efcb4b4ef967cb742404b
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261211T134244Z-soil-biofilm-inoculation-responses/review.yaml
  locator: Entire human-readable source review, especially EPS Methods and original
    Figure 3 assessment
  summary: Historical Hu source assessment supports increased operationally extracted
    polysaccharide/protein material after reported wild-type inoculation. The hysteresis
    response remains parallel; no EPS-only mediator or exact strain/gene necessity
    is inferred. No fresh source access occurred.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 41868393915d377ac370a807db45f15867047f8e62fa5e36c2267be2d7dd2f18
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Selected soil-biofilm assessment A18 and resolved F38 only
  summary: The prior graph-addition finding was resolved after application. This new
    type finding is distinct and does not supersede that finding or the other 81 target
    assessments.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-prior-index.json
  locator: Physical recursive ignored-inclusive canonical exact-target index
  summary: Three canonical bundles match exact targets. Relevant predecessor findings
    concern parent/citation/definition correction and graph addition; no prior matching
    endpoint-type finding was found in this bounded index. Other review scopes and
    findings retain their status.
  accessed_at: '2026-12-12T21:05:04Z'
  support: supports
  snapshot_sha256: 697ab03826a9970ba13e765cb9b090189f8b544f5d993f789b7a20d717fd374b
assessments:
- assessment_id: A1
  area: graph
  topic: Chemical material pool meaning
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  summary: Two 13C-containing soil/solution pools and operational EPS polysaccharide/protein
    material fit CHEMICAL. Their descriptions retain source mixing, assay and mediation
    limits; every other target component is preserved.
- assessment_id: A2
  area: graph
  topic: Separate mycelial biomass type remains unresolved
  outcome: concern
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E3
  - E5
  summary: Reported mg per layer is not the native cellular STATE meaning. Its replacement
    is unselected, and the private correction deliberately retains it pending further
    representation work.
- assessment_id: A3
  area: completeness
  topic: Unapplied corrections and retained scientific limits
  outcome: concern
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  evidence_ids:
  - E4
  - E8
  summary: Structural projection does not apply the changes, establish future integration
    compatibility or re-adjudicate prior findings. No graph, node or edge is added.
findings:
- finding_id: F1
  issue_key: boreal-biofilm-three-chemical-pool-node-types
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Three chemical material pools use cellular STATE
  description: Retype boreal_b_soil_tracer, boreal_b_solution_tracer and soil_biofilm_hu2026_eps
    as CHEMICAL, retaining their exact labels, operational measurement descriptions,
    stable identities, edges and evidence.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Maintained biomass-carbon node and actual curation event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
- finding_id: F2
  issue_key: boreal-b-horizon-mycelial-mass-state-type
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Reported mycelial biomass does not denote a cellular steady state
  description: boreal_b_reported_mycelium describes mg per soil layer from a sampling
    system, with supplemental scaling details unverified. STATE is not the stated
    quantity. A faithful replacement within existing native types is not established
    by this review; do not silently classify mixed mycelial mass as a chemical species,
    a taxon count or a metabolic rate.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  field_paths:
  - causal_graphs.nodes.boreal_b_reported_mycelium.node_type
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained biomass-carbon node and actual curation event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
actions:
- action_id: R1
  description: Apply only the three verified material-pool type substitutions through
    maintained overlays.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Maintained biomass-carbon node and actual curation event
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck current input bytes and future integration compatibility; preserve all
    identities and other content.
  - Append two actual update events and two native session histories, inspect forced
    canaries, regenerate and render.
  - Run required gates and save a linked applied disposition for F1 while explicitly
    retaining F2.
- action_id: R2
  description: Resolve the representation of the separately reported mycelial biomass
    measurement.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained biomass-carbon node and actual curation event
  acceptance_checks:
  - Reassess the precise measured quantity against retained Methods and native type
    definitions.
  - Document a faithful compatible representation or an explicit schema gap; do not
    broaden STATE/QUALITY or change the biological interpretation merely to pass validation.
  - Preserve unverified supplemental scaling, treatment scope and all stable graph
    IDs.
limitations:
- Partial same-agent node-type assessment. No fresh primary-source, taxonomic, source-observation
  or whole-record scientific acceptance is claimed.
- The chemical-pool candidate changes three type fields only. The mycelial-biomass
  mismatch remains open and unchanged.
- Prior reviews describe historical parent/citation/definition and graph-presence
  states. Their dispositions are not changed by this bounded observation.
- No acquisition, upload, source-sharing claim, maintained edit or actual provenance
  event occurred.
- This independent proposal is outside the fourteen-owner plan and the other endpoint
  correction proposals. Actual integration compatibility and all application gates
  remain outstanding.
links:
- .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-projection-proof.json
- .temp/soil-causal-20261210/boreal-biofilm-chemical-endpoint-candidate-preparation.json
```
