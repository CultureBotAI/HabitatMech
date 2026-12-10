# Agricultural bulk soil: fertilizer response and parent audit

- Review: 20261210T194834Z-agricultural-bulk-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:46:25Z
- Finished UTC: 2026-12-10T19:48:34Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The private graph has inspected experimental support for ammonium and relative nirK DNA-marker responses to mineral nitrogen. A GOLD-derived ecosystem context parent requires a guarded exclusion. No graph or parent repair has yet been applied; full publication QC remains unavailable.

## Scope And Provenance

Whole agricultural bulk-soil record and source/parent projection; exact hierarchy finding and every prospective graph edge.

Selection: One additional graphless record from the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4e39afbb511b8a77a1ddc13532f5c081321fbdf2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.041f853bab | data/habitats/terrestrial/bulk_soil__e5568696.yaml | generated | Bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete current target strict validation | passed | True | habitatmech:GOLD.041f853bab | The complete current record scanned with zero structural errors; this does not validate parent semantics. |
| Private graph validation | passed | True | habitatmech:GOLD.041f853bab | One private three-edge graph validated and fully read. |
| Native parent-exclusion counterfactual | passed | True | habitatmech:GOLD.041f853bab | Private native ingest_gold comparison removes only ENVO:00000077 and adds exclusion bookkeeping; the independent bulk-soil parent and all source assertions remain intact. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.041f853bab | Earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Source-qualified bulk-soil material

identity: supported. Targets: habitatmech:GOLD.041f853bab.

Retain the source mint, NARROW/SEEDED lifecycle, source label and 96 ORGANISM assertions. The experimental source explicitly calls the compartment bulk soil; its operational beneath-beet sampling is retained without inventing a root-distance definition.

### Ecosystem context versus strict material parent

grounding: concern. Targets: habitatmech:GOLD.041f853bab.

Exclude only the exact GOLD contribution of ENVO:00000077. Retain the independently supplied ENVO:00005802 material parent; no new definition or re-grounding is needed.

### Parallel ammonium and relative DNA-marker responses

graph: supported. Targets: habitatmech:GOLD.041f853bab.

The three-edge candidate describes N versus 0 with P/K matched and no manure. Four replicate plots per treatment remain distinct from pooled subsamples and soil compartments. The nirK node denotes the assayed gene family; calibration-standard identity is not promoted to native taxon or protein evidence.

## Findings

### F1: Agricultural bulk soil inherits ecosystem context as a strict material superclass

major / open / confirmed; issue key: gold-041f853bab-agricultural-ecosystem-context-parent.

The record lists agricultural ecosystem ENVO:00000077 as a parent alongside bulk soil ENVO:00005802. Native source-path resolution identifies the ecosystem contribution as GOLD landscape context. Agricultural bulk soil is material within an ecosystem, not a subtype of the whole ecosystem.

## Recommended Actions And Acceptance Checks

### A1

Add the exact guarded parent exclusion and assessed three-edge overlay, then regenerate.

- Append actual native histories for the parent exclusion and overlay.
- Inspect a forced canary before full regeneration; remove only the ecosystem context parent and preserve source identity, units/counts and lifecycle.
- Pass affected parent-exclusion tests, strict target, overlay/history, evidence, ontology, reproduction and site checks; record any unavailable publication gate.
- Save a linked finding disposition based on applied bytes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e5568696.yaml; Whole record; GOLD inventory row 204, PATHS 1290, biosample-context row 11, triad rows 935-937; native parent resolver | supports | The minted agricultural bulk-soil identity is NARROW/SEEDED with 96 ORGANISM assertions from gold.ecosystem:5861. Separate biosample context counts 4306, and environmental triad summaries distinguish broad terrestrial biome, local agricultural field and medium bulk soil. These are not added to the organism count or substituted for identity. No decision, definition, source-label exclusion or current causal overlay exists for this target in the assessed authoritative surfaces. Bounded ignored-inclusive owner and directly targeted native-review searches found no preceding owner or review. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/fullTextXML; Cardinale et al., DOI 10.3390/genes11040456, PMID 32331348; original Methods 2.1, 2.5, 2.6, Results 3.3-3.4, Table 4 and visually inspected publisher Figure 3 | supports | The randomized four-block experiment explicitly distinguishes bulk soil beneath sugar beet from root-adhering rhizosphere soil. N and 0 both receive P/K and neither receives manure. Bulk-soil ammonium-N is higher in N than 0, with distinct Tukey groups; nirK/16S DNA-marker ratios are lower, also with distinct groups. The graph retains these parallel responses and does not assert mediation, pH change, significant pairwise bulk nitrate increase, enzyme activity or a named taxon. |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/supplementaryFiles; Original supplementary ZIP, member genes-11-00456-s001.pdf; Tables S1 and S2 on pages 5 and 6, visually inspected | supports | Table S1 confirms the selected fertilizer contrast. Table S2 identifies nirK876/nirK5R qPCR primers and Bradyrhizobium japonicum standard DNA. A calibration organism does not establish that organism in the soil; the native gene node represents the assayed marker family without an exact protein reference. |
| E4 | src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; data/raw/ontology_terms.tsv; Native source path and private ingest_gold counterfactual at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2 | supports | The GOLD parent path resolves to ENVO:00000077, agricultural ecosystem. A guarded source-specific exclusion removes this context contribution while preserving ENVO:00005802, bulk soil, supplied independently by the ambiguous-leaf route. Only parents and applied-exclusion bookkeeping change in the counterfactual; source attestations, category and NARROW grounding remain identical. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2408; New issue body and OPEN-state readback, with analogous issue #2400 reviewed separately | supports | Issue #2408 records the exact agricultural bulk-soil parent finding. The earlier forest bulk-soil issue covers different targets and remains separate. No existing exact-target issue was found in the bounded open/closed searches. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The private graph and exclusion do not yet increase maintained coverage or repair the generated hierarchy.
- The source names the bulk compartment beneath sugar beet but does not report an exact root distance. Its operational sampling context remains explicit.
- Four plot replicates per treatment are not multiplied by four pooled positions or the paired soil compartments.
- The nirK DNA-marker ratio is not gene expression, protein identity, enzyme activity, nitrogen flux or absolute cell abundance. The assay standard does not establish Bradyrhizobium in the field samples.
- Source Table 4 does not specify whether its error terms are SD or SE. The graph does not assign either.
- Bulk nitrate N-versus-0 means share a Tukey group; the significant mineral-N main effect is not treated as proof of that pairwise contrast.
- No significant pH difference was detected; no acidification or correlation-network mediator is asserted.
- Selected original JATS, publisher Figure 3 and supplementary ZIP carry CC BY 4.0 and have durable local literature imports with Drive publication pending. No shared status is claimed.
- Context7 returned no matching Europe PMC library. Public API endpoint documentation and original-byte validation supported supplementary acquisition after publisher access failed; no access control was bypassed.
- The source count and triad assessment does not reanalyze underlying GOLD genomes or establish characteristic taxa. No new definition is invented for this scoped parent repair.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier citation-repair rows. No clean branch-wide result or complete publication QC is claimed.
- Exact historical input bytes verified at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T194834Z-agricultural-bulk-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural bulk soil: fertilizer response and parent audit'
started_at: '2026-12-10T19:46:25Z'
finished_at: '2026-12-10T19:48:34Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial scientific assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The private graph has inspected experimental support for ammonium and relative
  nirK DNA-marker responses to mineral nitrogen. A GOLD-derived ecosystem context
  parent requires a guarded exclusion. No graph or parent repair has yet been applied;
  full publication QC remains unavailable.
source:
  git_revision: 4e39afbb511b8a77a1ddc13532f5c081321fbdf2
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 9de09f1d82f7ec6ab09d102d3a33889be5434307155e375da68a2a97dfc9d111
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 02e7cf5aa0c6421897e623e2d6775a780bd9876f4b51c638e27865a57b282a19
    role: context
  - path: curation/term_requests.tsv
    sha256: e068e392064bd68cef72fbbdce2246f07cac8417b28ff3438862bd0828cca15b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
    sha256: 1f8592d3f5b6cdff4305af8c9befdd5920bf5c9ac6552f8b300e2b304be7490b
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.041f853bab
  path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  label: Bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole agricultural bulk-soil record and source/parent projection; exact
    hierarchy finding and every prospective graph edge.
  selection: One additional graphless record from the frozen soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.041f853bab
  exclusions:
  - target: Rhizosphere response, all agricultural ecosystems, universal nitrogen
      effects, protein identities and biochemical mediation
    reason: The selected compartment and intervention support the stated pool and
      marker responses only.
checks:
- check_id: C1
  name: Complete current target strict validation
  command: just validate-strict data/habitats/terrestrial/bulk_soil__e5568696.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The complete current record scanned with zero structural errors; this does
    not validate parent semantics.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/agricultural-bulk-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: One private three-edge graph validated and fully read.
- check_id: C3
  name: Native parent-exclusion counterfactual
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Private native ingest_gold comparison removes only ENVO:00000077 and adds
    exclusion bookkeeping; the independent bulk-soil parent and all source assertions
    remain intact.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  locator: Whole record; GOLD inventory row 204, PATHS 1290, biosample-context row
    11, triad rows 935-937; native parent resolver
  summary: The minted agricultural bulk-soil identity is NARROW/SEEDED with 96 ORGANISM
    assertions from gold.ecosystem:5861. Separate biosample context counts 4306, and
    environmental triad summaries distinguish broad terrestrial biome, local agricultural
    field and medium bulk soil. These are not added to the organism count or substituted
    for identity. No decision, definition, source-label exclusion or current causal
    overlay exists for this target in the assessed authoritative surfaces. Bounded
    ignored-inclusive owner and directly targeted native-review searches found no
    preceding owner or review.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: b16d4ea035d6931a7e5d75d96cfe99d59e44f6fbeaadb89e8feea9476ba9e445
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/fullTextXML
  locator: Cardinale et al., DOI 10.3390/genes11040456, PMID 32331348; original Methods
    2.1, 2.5, 2.6, Results 3.3-3.4, Table 4 and visually inspected publisher Figure
    3
  summary: The randomized four-block experiment explicitly distinguishes bulk soil
    beneath sugar beet from root-adhering rhizosphere soil. N and 0 both receive P/K
    and neither receives manure. Bulk-soil ammonium-N is higher in N than 0, with
    distinct Tukey groups; nirK/16S DNA-marker ratios are lower, also with distinct
    groups. The graph retains these parallel responses and does not assert mediation,
    pH change, significant pairwise bulk nitrate increase, enzyme activity or a named
    taxon.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: 1be39246d6a64f76812acf6171c7d8025e4cda351925c0bb6a3e77ac9186c08a
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/supplementaryFiles
  locator: Original supplementary ZIP, member genes-11-00456-s001.pdf; Tables S1 and
    S2 on pages 5 and 6, visually inspected
  summary: Table S1 confirms the selected fertilizer contrast. Table S2 identifies
    nirK876/nirK5R qPCR primers and Bradyrhizobium japonicum standard DNA. A calibration
    organism does not establish that organism in the soil; the native gene node represents
    the assayed marker family without an exact protein reference.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: 6fc0b269c130e8c196603a2483389de4956b83bd5d48ae53801bc50319239391
- evidence_id: E4
  kind: record_content
  reference: src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; data/raw/ontology_terms.tsv
  locator: Native source path and private ingest_gold counterfactual at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2
  summary: The GOLD parent path resolves to ENVO:00000077, agricultural ecosystem.
    A guarded source-specific exclusion removes this context contribution while preserving
    ENVO:00005802, bulk soil, supplied independently by the ambiguous-leaf route.
    Only parents and applied-exclusion bookkeeping change in the counterfactual; source
    attestations, category and NARROW grounding remain identical.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: daaa9e1de6a1047a918ee2901c06762b89aba0c43dad16c59250c60939b1494b
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2408
  locator: 'New issue body and OPEN-state readback, with analogous issue #2400 reviewed
    separately'
  summary: 'Issue #2408 records the exact agricultural bulk-soil parent finding. The
    earlier forest bulk-soil issue covers different targets and remains separate.
    No existing exact-target issue was found in the bounded open/closed searches.'
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified bulk-soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E2
  summary: Retain the source mint, NARROW/SEEDED lifecycle, source label and 96 ORGANISM
    assertions. The experimental source explicitly calls the compartment bulk soil;
    its operational beneath-beet sampling is retained without inventing a root-distance
    definition.
- assessment_id: A2
  area: grounding
  topic: Ecosystem context versus strict material parent
  outcome: concern
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Exclude only the exact GOLD contribution of ENVO:00000077. Retain the independently
    supplied ENVO:00005802 material parent; no new definition or re-grounding is needed.
- assessment_id: A3
  area: graph
  topic: Parallel ammonium and relative DNA-marker responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E2
  - E3
  summary: The three-edge candidate describes N versus 0 with P/K matched and no manure.
    Four replicate plots per treatment remain distinct from pooled subsamples and
    soil compartments. The nirK node denotes the assayed gene family; calibration-standard
    identity is not promoted to native taxon or protein evidence.
findings:
- finding_id: F1
  issue_key: gold-041f853bab-agricultural-ecosystem-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Agricultural bulk soil inherits ecosystem context as a strict material superclass
  description: The record lists agricultural ecosystem ENVO:00000077 as a parent alongside
    bulk soil ENVO:00005802. Native source-path resolution identifies the ecosystem
    contribution as GOLD landscape context. Agricultural bulk soil is material within
    an ecosystem, not a subtype of the whole ecosystem.
  target_ids:
  - habitatmech:GOLD.041f853bab
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-specific parent exclusion
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: A contextual ecosystem is incorrectly represented as a strict
    material superclass.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2408
actions:
- action_id: A1
  description: Add the exact guarded parent exclusion and assessed three-edge overlay,
    then regenerate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.041f853bab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained hierarchy or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Maintained hierarchy or mechanism input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append actual native histories for the parent exclusion and overlay.
  - Inspect a forced canary before full regeneration; remove only the ecosystem context
    parent and preserve source identity, units/counts and lifecycle.
  - Pass affected parent-exclusion tests, strict target, overlay/history, evidence,
    ontology, reproduction and site checks; record any unavailable publication gate.
  - Save a linked finding disposition based on applied bytes.
limitations:
- Same-agent assessment, not independent peer review.
- The private graph and exclusion do not yet increase maintained coverage or repair
  the generated hierarchy.
- The source names the bulk compartment beneath sugar beet but does not report an
  exact root distance. Its operational sampling context remains explicit.
- Four plot replicates per treatment are not multiplied by four pooled positions or
  the paired soil compartments.
- The nirK DNA-marker ratio is not gene expression, protein identity, enzyme activity,
  nitrogen flux or absolute cell abundance. The assay standard does not establish
  Bradyrhizobium in the field samples.
- Source Table 4 does not specify whether its error terms are SD or SE. The graph
  does not assign either.
- Bulk nitrate N-versus-0 means share a Tukey group; the significant mineral-N main
  effect is not treated as proof of that pairwise contrast.
- No significant pH difference was detected; no acidification or correlation-network
  mediator is asserted.
- Selected original JATS, publisher Figure 3 and supplementary ZIP carry CC BY 4.0
  and have durable local literature imports with Drive publication pending. No shared
  status is claimed.
- Context7 returned no matching Europe PMC library. Public API endpoint documentation
  and original-byte validation supported supplementary acquisition after publisher
  access failed; no access control was bypassed.
- The source count and triad assessment does not reanalyze underlying GOLD genomes
  or establish characteristic taxa. No new definition is invented for this scoped
  parent repair.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier
  citation-repair rows. No clean branch-wide result or complete publication QC is
  claimed.
- Exact historical input bytes verified at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2408
- https://github.com/CultureBotAI/HabitatMech/issues/2400
```
