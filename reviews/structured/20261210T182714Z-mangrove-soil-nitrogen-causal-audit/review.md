# Mangrove soils: scoped nitrogen-response candidates and retained mapping concern

- Review: 20261210T182714Z-mangrove-soil-nitrogen-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:27:14Z
- Finished UTC: 2026-12-10T18:27:14Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both private four-edge candidates have inspected support within one randomized laboratory experiment. The prior parent correction remains valid; the shared mapping-endpoint finding remains open. Maintained inputs are unchanged and publication QC is unavailable.

## Scope And Provenance

Both complete mangrove-soil records, exact source projections, prior findings and all eight prospective graph edges.

Selection: Next broad and marine-intertidal soil-priority records without graphs.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 5738234b80fd5be027ef6a24010e87b9090c1b6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000138 | data/habitats/terrestrial/mangrove_biome_soil.yaml | generated | mangrove biome soil |
| habitatmech:GOLD.abc3a7c55b | data/habitats/aquatic/mangrove_soil.yaml | generated | Mangrove soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Both current complete records | passed | True | ENVO:02000138, habitatmech:GOLD.abc3a7c55b | Both records scanned; zero schema errors. This does not resolve the mapping-endpoint concern. |
| Private graph candidates and owners | passed | True | ENVO:02000138, habitatmech:GOLD.abc3a7c55b | Both complete private candidates read and validated: two graphs, eight edges. Ignored-inclusive exact owner search found no existing owner. No maintained graph has yet been added. |
| Whole records and primary source inspection | passed | True | ENVO:02000138, habitatmech:GOLD.abc3a7c55b | Whole records, exact raw/source-parent rows, original experimental methods and results, and selected original figures were inspected. Exact-title publisher/university metadata agrees with the PDF DOI. Original Craig PDF and Balk XML have durable library imports with Drive publication pending. |
| Complete publication QC | unavailable | True | ENVO:02000138, habitatmech:GOLD.abc3a7c55b | The prior retained-base publication rejection remains unresolved; no whole-corpus completion or full-QC pass is claimed. |

## Scientific And Domain Assessments

### Distinct broad and intertidal soil materials

identity: supported. Targets: ENVO:02000138, habitatmech:GOLD.abc3a7c55b.

The prepared soil is explicitly from beneath mangrove shrubs at a tidal ecotone. Use it as a scoped material example without merging the two native habitat identities or asserting a whole-site biome census.

### Randomized N-factor effects and assay scope

graph: supported. Targets: ENVO:02000138, habitatmech:GOLD.abc3a7c55b.

Retain N versus no N across PK treatments, the two oxygen environments, the condition-specific biomass endpoint and distinct amplicon diversity indices. No serial diversity-to-biomass mechanism or taxon mediation is asserted.

### Existing source-attestation mapping contract

scope: concern. Targets: habitatmech:GOLD.abc3a7c55b.

The old parent finding stays resolved; the shared mapping-endpoint mismatch stays open and is not fixed by adding graphs.

## Findings

### F1: A source setting or material is emitted as a strict superclass

major / resolved / confirmed; issue key: habitatmech-gold.abc3a7c55b-context-parent.

Historical finding: GOLD.abc3a7c55b retains the mangrove-soil source and 50 ORGANISM assertions. Mangrove-biome soil ENVO:02000138 is a supported broader material; the intertidal region is context, not a material genus. Preserve the independently justified soil parent. Unsupported GOLD contributions: habitatmech:GOLD.115edc36f8.

Disposition: The predecessor correction remains present in the exact guarded exclusion row and generated record: only the broader mangrove-soil material parent remains. No new parent edit is proposed.

### F2: Narrow comparison uses an undeclared ontology endpoint

major / open / confirmed; issue key: habitatmech-gold.abc3a7c55b-mapping-endpoint.

The resolver retains the path mint, adds a broader ontology class and emits narrowMatch; the attestation contract instead describes comparison to the generated record. GOLD.abc3a7c55b retains the mangrove-soil source and 50 ORGANISM assertions. Mangrove-biome soil ENVO:02000138 is a supported broader material; the intertidal region is context, not a material genus. Preserve the independently justified soil parent.

## Recommended Actions And Acceptance Checks

### A2

Resolve shared1398 with explicit subject/predicate/object contracts, resolver and consumer regressions, and downstream SSSOM/KGX audit. Preserve separate identities; reversing a predicate cannot supply its missing endpoint.

- Change only maintained inputs after source-level assessment; preserve independent true parents, identities, source counts/units and lifecycle.
- Append required history, add focused regressions, inspect a seed canary and regenerate affected products without hand-editing records or pages.
- Pass schema, strict, product-label, corpus reproduction, causal/history, review-integrity and full QC; save a linked successor for every finding disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mangrove_biome_soil.yaml; data/habitats/aquatic/mangrove_soil.yaml; Both whole records and exact GOLD source, decision, parent and ontology rows | supports | The broad mangrove-biome soil is CLOSE/REVIEWED with 18 ORGANISM assertions over two GOLD nodes. The minted marine-intertidal soil remains NARROW/SEEDED with 50 ORGANISM assertions. Both records lack graphs and characteristic-taxon projections. Their distinct source paths, count units, synonyms, identities and supported parents are retained. Six and 72 biosample context counts and MIxS broad/local/medium roles are not substituted for organism assertions or habitat identity. |
| E2 | https://doi.org/10.1016/j.soilbio.2020.108076; Original 12-page Craig et al. 2021 PDF, Methods 2.1-2.6, Results 3.2-3.3, Table 3 and Figures 2a/5; original pages 5 and 7 visually inspected | supports | One homogenized top-10-cm soil collection from beneath unfertilized black mangrove shrubs at a tidally exposed Florida ecotone was randomized among 40 jars in a four-nutrient-by-two-oxygen design. The 15-day N-factor response supports lower microbial biomass only under reduced oxygen and lower bacterial Shannon/Simpson diversity in both oxygen environments. Biomass used five jars per combination; sequencing used three. Table 3 reports N main-effect P&lt;0.001 for each diversity index; the biomass oxygen-by-N interaction is P=0.002. The source does not identify causal taxon or enzyme mediation. Both proposed applications reuse one experiment. |
| E3 | reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml; Exact predecessor F1 and F2, current schema mapping_predicate description and resolve_gold narrow-leaf route; issue #1398 readback | supports | The earlier intertidal context-parent correction remains in force. The previously reported mapping-endpoint mismatch remains: the native resolver retains a source-path mint while emitting a narrow predicate whose declared endpoint is the record itself. Issue #1398 remains open. Adding a graph does not resolve this shared schema/consumer contract. |
| E4 | https://doi.org/10.3389/fmicb.2016.01855; Original Europe PMC JATS PMC5114281, Study Sites, Determination of Sulfate Reduction Rates, Statistics and potential-rate Results; CBORG Valency PMID27917167 metadata and Tavily publisher extraction | supports | The alternative sulfate-reduction study added acetate and lactate after an initial reactor period while simultaneously increasing sulfate from 4 to 8 mM. A carbon-only effect would misstate that intervention. The selected draft instead uses the randomized Craig experiment; no Balk treatment edge is added in this batch. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Private candidate graphs have not been applied and do not yet count as maintained graph coverage.
- One homogenized site collection limits inference. Three sequencing jars and five biomass jars per treatment are distinct assay sample sizes; Shannon and Simpson are correlated summaries.
- Reduced oxygen is the experimental condition; complete anoxia was not demonstrated. No absolute bacterial abundance, gene expression, isolated enzyme mechanism or field carbon-storage response is inferred.
- The broad material example does not establish every mangrove taxon or the spatial extent of the whole biome.
- The selected original PDF and JATS are durably registered locally; Drive publication is pending. Derived page images remain private inspection aids.
- Both existing parent correction and unresolved mapping issue are carried explicitly. No issue is closed or newly duplicated.
- Historical source hashes were checked against exact committed blobs at 5738234b80fd5be027ef6a24010e87b9090c1b6b. Full publication QC remains unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T182714Z-mangrove-soil-nitrogen-causal-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Mangrove soils: scoped nitrogen-response candidates and retained mapping concern'
started_at: '2026-12-10T18:27:14Z'
finished_at: '2026-12-10T18:27:14Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source assessment by the curation agent;
    no independent peer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Both private four-edge candidates have inspected support within one randomized
  laboratory experiment. The prior parent correction remains valid; the shared mapping-endpoint
  finding remains open. Maintained inputs are unchanged and publication QC is unavailable.
source:
  git_revision: 5738234b80fd5be027ef6a24010e87b9090c1b6b
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: f7ec709f0b8a487bcd214faa1904b3721793d877aecf72e4308b975b602f2b93
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/aquatic/mangrove_soil.yaml
    sha256: 43466e15a465d6ddf80915412154422efc953c2d6053c7aafc3cbca4f7444a81
    role: target
  - path: data/habitats/terrestrial/mangrove_biome_soil.yaml
    sha256: 454f17bfab1227b01b5227ce8096a764b365b8a1efc416a9ad2da376bd6a8dbc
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
  - path: reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml
    sha256: 096df076abf20a8650a0968efd787b99a84e95b24bae8d36818f8580a6a04988
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:02000138
  path: data/habitats/terrestrial/mangrove_biome_soil.yaml
  label: mangrove biome soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Prospective mechanism overlay
- target_id: habitatmech:GOLD.abc3a7c55b
  path: data/habitats/aquatic/mangrove_soil.yaml
  label: Mangrove soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Prospective mechanism overlay
scope:
  description: Both complete mangrove-soil records, exact source projections, prior
    findings and all eight prospective graph edges.
  selection: Next broad and marine-intertidal soil-priority records without graphs.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  exclusions:
  - target: Shared endpoint-contract remediation, exhaustive field mechanisms and
      original GOLD assertion-membership reconstruction
    reason: The graph enrichment retains existing native identities and source projections
      and explicitly carries the shared unresolved finding.
checks:
- check_id: C1
  name: Both current complete records
  command: just validate-strict data/habitats/terrestrial/mangrove_biome_soil.yaml
    data/habitats/aquatic/mangrove_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  summary: Both records scanned; zero schema errors. This does not resolve the mapping-endpoint
    concern.
- check_id: C2
  name: Private graph candidates and owners
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/mangrove-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  summary: 'Both complete private candidates read and validated: two graphs, eight
    edges. Ignored-inclusive exact owner search found no existing owner. No maintained
    graph has yet been added.'
- check_id: C3
  name: Whole records and primary source inspection
  status: passed
  required: true
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  summary: Whole records, exact raw/source-parent rows, original experimental methods
    and results, and selected original figures were inspected. Exact-title publisher/university
    metadata agrees with the PDF DOI. Original Craig PDF and Balk XML have durable
    library imports with Drive publication pending.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  summary: The prior retained-base publication rejection remains unresolved; no whole-corpus
    completion or full-QC pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mangrove_biome_soil.yaml; data/habitats/aquatic/mangrove_soil.yaml
  locator: Both whole records and exact GOLD source, decision, parent and ontology
    rows
  summary: The broad mangrove-biome soil is CLOSE/REVIEWED with 18 ORGANISM assertions
    over two GOLD nodes. The minted marine-intertidal soil remains NARROW/SEEDED with
    50 ORGANISM assertions. Both records lack graphs and characteristic-taxon projections.
    Their distinct source paths, count units, synonyms, identities and supported parents
    are retained. Six and 72 biosample context counts and MIxS broad/local/medium
    roles are not substituted for organism assertions or habitat identity.
  accessed_at: '2026-12-10T18:27:14Z'
  support: supports
  snapshot_sha256: 43a69450766ebce3967c804a856a846676c00013bcbaf9d1fb598a73b3f06dad
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2020.108076
  locator: Original 12-page Craig et al. 2021 PDF, Methods 2.1-2.6, Results 3.2-3.3,
    Table 3 and Figures 2a/5; original pages 5 and 7 visually inspected
  summary: One homogenized top-10-cm soil collection from beneath unfertilized black
    mangrove shrubs at a tidally exposed Florida ecotone was randomized among 40 jars
    in a four-nutrient-by-two-oxygen design. The 15-day N-factor response supports
    lower microbial biomass only under reduced oxygen and lower bacterial Shannon/Simpson
    diversity in both oxygen environments. Biomass used five jars per combination;
    sequencing used three. Table 3 reports N main-effect P<0.001 for each diversity
    index; the biomass oxygen-by-N interaction is P=0.002. The source does not identify
    causal taxon or enzyme mediation. Both proposed applications reuse one experiment.
  accessed_at: '2026-12-10T18:27:14Z'
  support: supports
  snapshot_sha256: 73947f6de5211c52c16b8d6b4e37cd06d2e4f5da28a1a3cd95cf49a39947a310
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml
  locator: 'Exact predecessor F1 and F2, current schema mapping_predicate description
    and resolve_gold narrow-leaf route; issue #1398 readback'
  summary: 'The earlier intertidal context-parent correction remains in force. The
    previously reported mapping-endpoint mismatch remains: the native resolver retains
    a source-path mint while emitting a narrow predicate whose declared endpoint is
    the record itself. Issue #1398 remains open. Adding a graph does not resolve this
    shared schema/consumer contract.'
  accessed_at: '2026-12-10T18:27:14Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.01855
  locator: Original Europe PMC JATS PMC5114281, Study Sites, Determination of Sulfate
    Reduction Rates, Statistics and potential-rate Results; CBORG Valency PMID27917167
    metadata and Tavily publisher extraction
  summary: The alternative sulfate-reduction study added acetate and lactate after
    an initial reactor period while simultaneously increasing sulfate from 4 to 8
    mM. A carbon-only effect would misstate that intervention. The selected draft
    instead uses the randomized Craig experiment; no Balk treatment edge is added
    in this batch.
  accessed_at: '2026-12-10T18:27:14Z'
  support: supports
  snapshot_sha256: 3b9502242e731d2ea998080df07e25eddc244900edd27cf581caa5a19ccf50b1
assessments:
- assessment_id: A1
  area: identity
  topic: Distinct broad and intertidal soil materials
  outcome: supported
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  evidence_ids:
  - E1
  - E2
  summary: The prepared soil is explicitly from beneath mangrove shrubs at a tidal
    ecotone. Use it as a scoped material example without merging the two native habitat
    identities or asserting a whole-site biome census.
- assessment_id: A2
  area: graph
  topic: Randomized N-factor effects and assay scope
  outcome: supported
  target_ids:
  - ENVO:02000138
  - habitatmech:GOLD.abc3a7c55b
  evidence_ids:
  - E2
  - E4
  summary: Retain N versus no N across PK treatments, the two oxygen environments,
    the condition-specific biomass endpoint and distinct amplicon diversity indices.
    No serial diversity-to-biomass mechanism or taxon mediation is asserted.
- assessment_id: A3
  area: scope
  topic: Existing source-attestation mapping contract
  outcome: concern
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  evidence_ids:
  - E1
  - E3
  summary: The old parent finding stays resolved; the shared mapping-endpoint mismatch
    stays open and is not fixed by adding graphs.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.abc3a7c55b-context-parent
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: A source setting or material is emitted as a strict superclass
  description: 'Historical finding: GOLD.abc3a7c55b retains the mangrove-soil source
    and 50 ORGANISM assertions. Mangrove-biome soil ENVO:02000138 is a supported broader
    material; the intertidal region is context, not a material genus. Preserve the
    independently justified soil parent. Unsupported GOLD contributions: habitatmech:GOLD.115edc36f8.'
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path and expected-parent guards
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, identity, scope or comparison-contract
    concern.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1269
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T042007Z-mangrove_soil-followup
    finding_id: F1
  disposition_reason: 'The predecessor correction remains present in the exact guarded
    exclusion row and generated record: only the broader mangrove-soil material parent
    remains. No new parent edit is proposed.'
- finding_id: F2
  issue_key: habitatmech-gold.abc3a7c55b-mapping-endpoint
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Narrow comparison uses an undeclared ontology endpoint
  description: The resolver retains the path mint, adds a broader ontology class and
    emits narrowMatch; the attestation contract instead describes comparison to the
    generated record. GOLD.abc3a7c55b retains the mangrove-soil source and 50 ORGANISM
    assertions. Mangrove-biome soil ENVO:02000138 is a supported broader material;
    the intertidal region is context, not a material genus. Preserve the independently
    justified soil parent.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  field_paths:
  - source_attestations
  - grounding_status
  evidence_ids:
  - E1
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Explicit mapping endpoints
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Attestation comparison contract
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, identity, scope or comparison-contract
    concern.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1398
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T042007Z-mangrove_soil-followup
    finding_id: F2
actions:
- action_id: A2
  description: Resolve shared1398 with explicit subject/predicate/object contracts,
    resolver and consumer regressions, and downstream SSSOM/KGX audit. Preserve separate
    identities; reversing a predicate cannot supply its missing endpoint.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Explicit mapping endpoints
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Attestation comparison contract
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Change only maintained inputs after source-level assessment; preserve independent
    true parents, identities, source counts/units and lifecycle.
  - Append required history, add focused regressions, inspect a seed canary and regenerate
    affected products without hand-editing records or pages.
  - Pass schema, strict, product-label, corpus reproduction, causal/history, review-integrity
    and full QC; save a linked successor for every finding disposition.
limitations:
- Same-agent assessment, not independent peer review.
- Private candidate graphs have not been applied and do not yet count as maintained
  graph coverage.
- One homogenized site collection limits inference. Three sequencing jars and five
  biomass jars per treatment are distinct assay sample sizes; Shannon and Simpson
  are correlated summaries.
- Reduced oxygen is the experimental condition; complete anoxia was not demonstrated.
  No absolute bacterial abundance, gene expression, isolated enzyme mechanism or field
  carbon-storage response is inferred.
- The broad material example does not establish every mangrove taxon or the spatial
  extent of the whole biome.
- The selected original PDF and JATS are durably registered locally; Drive publication
  is pending. Derived page images remain private inspection aids.
- Both existing parent correction and unresolved mapping issue are carried explicitly.
  No issue is closed or newly duplicated.
- Historical source hashes were checked against exact committed blobs at 5738234b80fd5be027ef6a24010e87b9090c1b6b.
  Full publication QC remains unavailable.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T042007Z-mangrove_soil-followup
  relationship: Retains the resolved parent finding and carries the open mapping-endpoint
    finding forward
links:
- https://github.com/CultureBotAI/HabitatMech/issues/1398
```
