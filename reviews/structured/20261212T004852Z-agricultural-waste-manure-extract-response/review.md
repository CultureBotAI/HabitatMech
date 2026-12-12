# Agricultural waste material: scoped dairy-manure extract response

- Review: 20261212T004852Z-agricultural-waste-manure-extract-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T00:31:00Z
- Finished UTC: 2026-12-12T00:48:52Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-edge graph represents the observed methane-emission decrease after commercial quebracho-extract addition to pooled dairy manure. The complete material identity and source metadata remain unchanged. Two earlier target findings are resolved in current output, while the shared ontology synonym-scope finding remains open. Graph application is pending.

## Scope And Provenance

Complete target and all five displayed source associations, exact contributing rows, selected original methods/figure, private projection and exact prior-finding lineage.

Selection: One remaining graphless owner in the frozen soil-source routes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 42b844dbf058e69e9eea88d02a9ccee65eb63ec5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000371 | data/habitats/engineered/agricultural_waste_material.yaml | generated | agricultural waste material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | ENVO:01000371 | Actual tool session 42280 exited 0; exact candidate hash retained. |
| Maintained and private strict validation | passed | True | ENVO:01000371 | Both exact record paths passed; terminal and log hashes retained. |
| Complete private isolation proof | passed | True | ENVO:01000371 | Actual session 29869 exited 0; only target causal_graphs differs among 3218 concepts. |
| Applied repository gates | skipped | True | ENVO:01000371 | The graph remains private. Full QC is running separately on the committed 82-owner batch and cannot validate an unapplied proposal. |

## Scientific And Domain Assessments

### Broad waste identity and narrower source framing

identity: supported. Targets: ENVO:01000371.

Manure is an explicit example within the material class. Preserve source mapping predicates, native status, source count units and the waste-material genus; the experimental apparatus and living cattle are not habitat identities.

### Commercial extract treatment and methane endpoint

graph: supported. Targets: ENVO:01000371.

The three nodes and two edges preserve pooled material, reported dose, temperature, duration, comparator and cumulative endpoint. No single chemical constituent, community mediator or field-scale effect is inferred.

### Prior finding disposition

nomenclature: concern. Targets: ENVO:01000371.

The two exact earlier parent/predicate defects are corrected in native data; the untyped ontology synonym remains unresolved. A new graph does not resolve that shared representation issue.

## Findings

### F1: Solid waste is not broader than the entire merged ENVO class

major / resolved / confirmed; issue key: envo-01000371-solid-waste-parent.

The prior unsupported solid-waste contribution is absent. The exact source-path guard is present and the generated record retains only the independent waste-material genus.

Disposition: Reassessed against the current guarded input, complete target and unchanged private projection. No GitHub issue was changed.

### F2: PREGO replacement mapping is omitted from the attestation

major / resolved / confirmed; issue key: prego-ae82b5486e-lost-mapping-predicate.

The current PREGO attestation retains obsolete source ENVO:00002265 and explicitly carries skos:broadMatch to the generated replacement owner.

Disposition: The exact previously missing predicate is present in the maintained record and the proposed projection. No new global source-consumer audit or issue closure is claimed.

### F3: Broad ontology synonyms are promoted to exact equivalence

major / open / confirmed; issue key: envo-01000371-ontology-synonym-scope.

The generated ENVO alias agricultural waste still has EXACT_SYNONYM scope, and its vendored source remains untyped. The prior official-ENVO inspection records BROAD scope. That finding is not resolved by this graph proposal.

Disposition: Carry forward the exact prior issue key; shared issue #1249 remains open. Fresh OLS retrieval was inaccessible, so no new authoritative typed-synonym snapshot is claimed.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed graph through its maintained overlay after the current validation baseline is settled.

- Preserve all non-graph target fields, source count units and native status.
- Record actual graph and append-only history events; inspect forced canary and full regeneration, then run applied evidence, strict, reproduction, product, ontology and full QC gates.

### A2

Resolve the shared typed-synonym contract #1249 through reproducible extraction and generation, preserving each asserted scope.

- These ENVO aliases preserve BROAD scope; supported independent source aliases are not globally downgraded.
- Regression coverage includes exact, broad, narrow, related, unknown and multiple scopes.
- Use maintained inputs and a forced seed canary, never hand-edit data/habitats or pages.
- Preserve source nodes/paths, count units, provenance and unrelated records; review any intentional identity/slug migration.
- Append required curation history, regenerate governed products, run full native QC and save an immutable linked follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/agricultural_waste_material.yaml; Complete maintained record, contributing source/decision rows and selected ontology identity/parent rows at 42b844dbf058e69e9eea88d02a9ccee65eb63ec5 | supports | The active agricultural-waste class explicitly includes manure and liquid runoff. Preserve its waste-material genus, CLOSE GOLD framing, BROAD obsolete-PREGO replacement, two ORGANISM assertions and five TAXON associations. All five ranked associations were read and remain source occurrence metadata. |
| E2 | https://doi.org/10.3390/ani12202876; Original Methods sections 2.1–2.3 PDF pages 2–3, statistics section 2.6 page 4 and original Figure 3/caption page 10; Figure 3 visually inspected | supports | Commercial quebracho extract at the reported 4% volume/volume dose lowers 14-day cumulative methane in pooled fresh dairy-manure chambers relative to no added tannin. Figure 3 gives three chamber replicates per treatment and SEM, with different comparison letters. This supports an extract-addition response under the stated incubation conditions, not an identified microbial or molecular mediator. |
| E3 | src/habitatmech/seed.py; Native build_document and complete private concept comparison | supports | Only the target causal_graphs field changes. All 3217 other complete concepts, target metadata and six prior generated events remain unchanged. The complete projected record was read; no actual application event is created. |
| E4 | reviews/structured/20261010T225021Z-agricultural_waste_material/review.yaml; Prior findings F1, F2, F3 and their exact issue keys; selected prior evidence supporting these findings | context_only | The prior unsupported solid-waste parent and missing PREGO predicate are resolved in current native inputs/output. The ontology alias still emits exact scope through an untyped source, so F3 is carried forward. Its official typed-synonym observation is from the prior review; a fresh OLS request was inaccessible in this assessment. |
| E5 | scripts/record_review.py; Native inspection of eighteen target/context inputs; all bytes verified against the captured Git commit | supports | Native source capture preserves input hashes and 42b844dbf058e69e9eea88d02a9ccee65eb63ec5. The draft uses git_commit only after native historical-byte verification; no ongoing full-QC success is inferred. |

## Limits And Additional Notes

- No maintained graph, actual history event or prepared-owner credit is claimed.
- The three chamber replicates share a pooled manure source; they do not establish independent cattle/farm replication. Randomized chamber allocation and blinded measurement were not established.
- The commercial extract treatment does not isolate purified tannin chemistry. No matched vehicle, carbon-addition or killed-manure control is established by the inspected methods.
- Only selected original sections and Figure 3 were inspected; no complete-paper, raw-data or supplementary statistical reanalysis is claimed. Exact pairwise p-values and numerical mitigation claims are omitted.
- The original PDF text extraction contains duplicate underlying text on page 10; the rendered figure and caption were inspected to disambiguate it.
- Original frozen GOLD membership and live taxonomic identity were not newly reconstructed. Absence of exact-path entries in the selected native BioSample/triad/study tables is not biological absence.
- The inherited ontology synonym finding uses the prior official source observation; the new OLS request was inaccessible. No shared-schema repair is proposed in this scoped graph change.
- The validated original PDF is CC BY 4.0. Initial literature commands returned generic failure (exit 1). A selected retry using the required UTC timestamp format returned exit 2; its durable local object was hash-verified. Drive publication remains pending.
- Current full QC is running on a clean committed baseline. Its eventual result will not certify this private candidate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T004852Z-agricultural-waste-manure-extract-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural waste material: scoped dairy-manure extract response'
started_at: '2026-12-12T00:31:00Z'
finished_at: '2026-12-12T00:48:52Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-target and projection assessment with selected
    original Methods and Figure 3; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private two-edge graph represents the observed methane-emission decrease
  after commercial quebracho-extract addition to pooled dairy manure. The complete
  material identity and source metadata remain unchanged. Two earlier target findings
  are resolved in current output, while the shared ontology synonym-scope finding
  remains open. Graph application is pending.
source:
  git_revision: 42b844dbf058e69e9eea88d02a9ccee65eb63ec5
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/engineered/agricultural_waste_material.yaml
    sha256: 7c6faf6ba399db464379a64a4c8aba6e9d5b44ecdea8967ff58bcf12d6a3c6a1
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
- target_id: ENVO:01000371
  path: data/habitats/engineered/agricultural_waste_material.yaml
  label: agricultural waste material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native contributing source inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native contributing source inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native contributing source inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native contributing source inventory
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Potential causal overlay; no maintained file created
scope:
  description: Complete target and all five displayed source associations, exact contributing
    rows, selected original methods/figure, private projection and exact prior-finding
    lineage.
  selection: One remaining graphless owner in the frozen soil-source routes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000371
  exclusions:
  - target: Universal agricultural-waste behavior and isolated microbial/protein mediation
    reason: The source provides one pooled dairy-manure batch and chamber-level replication.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/agricultural_waste_material.yaml
  locator: Complete maintained record, contributing source/decision rows and selected
    ontology identity/parent rows at 42b844dbf058e69e9eea88d02a9ccee65eb63ec5
  summary: The active agricultural-waste class explicitly includes manure and liquid
    runoff. Preserve its waste-material genus, CLOSE GOLD framing, BROAD obsolete-PREGO
    replacement, two ORGANISM assertions and five TAXON associations. All five ranked
    associations were read and remain source occurrence metadata.
  accessed_at: '2026-12-12T00:48:52Z'
  support: supports
  snapshot_sha256: 608779638abfb38f81e94a631832ff85e1a8afa965daf925da2f174b30496919
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ani12202876
  locator: Original Methods sections 2.1–2.3 PDF pages 2–3, statistics section 2.6
    page 4 and original Figure 3/caption page 10; Figure 3 visually inspected
  summary: Commercial quebracho extract at the reported 4% volume/volume dose lowers
    14-day cumulative methane in pooled fresh dairy-manure chambers relative to no
    added tannin. Figure 3 gives three chamber replicates per treatment and SEM, with
    different comparison letters. This supports an extract-addition response under
    the stated incubation conditions, not an identified microbial or molecular mediator.
  accessed_at: '2026-12-12T00:48:52Z'
  support: supports
  snapshot_sha256: 023f37eca1213bfb29fd1583db8f5afe7a97bd6ac9cb6d213f11125209f6ce0e
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Native build_document and complete private concept comparison
  summary: Only the target causal_graphs field changes. All 3217 other complete concepts,
    target metadata and six prior generated events remain unchanged. The complete
    projected record was read; no actual application event is created.
  accessed_at: '2026-12-12T00:48:52Z'
  support: supports
  snapshot_sha256: 65af87b8c188698f6c4de5786ed8156a836d011a5c266f09b591bc9e94270a02
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261010T225021Z-agricultural_waste_material/review.yaml
  locator: Prior findings F1, F2, F3 and their exact issue keys; selected prior evidence
    supporting these findings
  summary: The prior unsupported solid-waste parent and missing PREGO predicate are
    resolved in current native inputs/output. The ontology alias still emits exact
    scope through an untyped source, so F3 is carried forward. Its official typed-synonym
    observation is from the prior review; a fresh OLS request was inaccessible in
    this assessment.
  accessed_at: '2026-12-12T00:48:52Z'
  support: context_only
  snapshot_sha256: 82f881192ec8a39ecd5ea072571ceb53d64b12a842a7e0f0d194745cf0c30ea2
- evidence_id: E5
  kind: validation
  reference: scripts/record_review.py
  locator: Native inspection of eighteen target/context inputs; all bytes verified
    against the captured Git commit
  summary: Native source capture preserves input hashes and 42b844dbf058e69e9eea88d02a9ccee65eb63ec5.
    The draft uses git_commit only after native historical-byte verification; no ongoing
    full-QC success is inferred.
  accessed_at: '2026-12-12T00:48:52Z'
  support: supports
  snapshot_sha256: 9540f38de80f368a080fd15d38b5d98a137f46fed193ebd750118712288fb556
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/agricultural-waste-min2022-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: Actual tool session 42280 exited 0; exact candidate hash retained.
- check_id: C2
  name: Maintained and private strict validation
  command: just validate-strict data/habitats/engineered/agricultural_waste_material.yaml
    .temp/soil-causal-20261210/agricultural-waste-min2022-proof/agricultural_waste_material.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: Both exact record paths passed; terminal and log hashes retained.
- check_id: C3
  name: Complete private isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_agricultural_waste_min2022.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: Actual session 29869 exited 0; only target causal_graphs differs among
    3218 concepts.
- check_id: C4
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:01000371
  summary: The graph remains private. Full QC is running separately on the committed
    82-owner batch and cannot validate an unapplied proposal.
findings:
- finding_id: F1
  issue_key: envo-01000371-solid-waste-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Solid waste is not broader than the entire merged ENVO class
  description: The prior unsupported solid-waste contribution is absent. The exact
    source-path guard is present and the generated record retains only the independent
    waste-material genus.
  target_ids:
  - ENVO:01000371
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:grounding
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  previous_occurrences:
  - repository: culturebotai/HabitatMech
    review_id: 20261010T225021Z-agricultural_waste_material
    finding_id: F1
  disposition_reason: Reassessed against the current guarded input, complete target
    and unchanged private projection. No GitHub issue was changed.
- finding_id: F2
  issue_key: prego-ae82b5486e-lost-mapping-predicate
  category: representation
  severity: major
  status: resolved
  certainty: confirmed
  title: PREGO replacement mapping is omitted from the attestation
  description: The current PREGO attestation retains obsolete source ENVO:00002265
    and explicitly carries skos:broadMatch to the generated replacement owner.
  target_ids:
  - ENVO:01000371
  field_paths:
  - source_attestations[1].mapping_predicate
  evidence_ids:
  - E1
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:representation
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  previous_occurrences:
  - repository: culturebotai/HabitatMech
    review_id: 20261010T225021Z-agricultural_waste_material
    finding_id: F2
  disposition_reason: The exact previously missing predicate is present in the maintained
    record and the proposed projection. No new global source-consumer audit or issue
    closure is claimed.
- finding_id: F3
  issue_key: envo-01000371-ontology-synonym-scope
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: Broad ontology synonyms are promoted to exact equivalence
  description: The generated ENVO alias agricultural waste still has EXACT_SYNONYM
    scope, and its vendored source remains untyped. The prior official-ENVO inspection
    records BROAD scope. That finding is not resolved by this graph proposal.
  target_ids:
  - ENVO:01000371
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:nomenclature
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: culturebotai/HabitatMech
    review_id: 20261010T225021Z-agricultural_waste_material
    finding_id: F3
  disposition_reason: 'Carry forward the exact prior issue key; shared issue #1249
    remains open. Fresh OLS retrieval was inaccessible, so no new authoritative typed-synonym
    snapshot is claimed.'
assessments:
- assessment_id: A1
  area: identity
  topic: Broad waste identity and narrower source framing
  outcome: supported
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E1
  - E5
  summary: Manure is an explicit example within the material class. Preserve source
    mapping predicates, native status, source count units and the waste-material genus;
    the experimental apparatus and living cattle are not habitat identities.
- assessment_id: A2
  area: graph
  topic: Commercial extract treatment and methane endpoint
  outcome: supported
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E2
  - E3
  summary: The three nodes and two edges preserve pooled material, reported dose,
    temperature, duration, comparator and cumulative endpoint. No single chemical
    constituent, community mediator or field-scale effect is inferred.
- assessment_id: A3
  area: nomenclature
  topic: Prior finding disposition
  outcome: concern
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E1
  - E4
  summary: The two exact earlier parent/predicate defects are corrected in native
    data; the untyped ontology synonym remains unresolved. A new graph does not resolve
    that shared representation issue.
actions:
- action_id: A1
  description: Apply the reviewed graph through its maintained overlay after the current
    validation baseline is settled.
  finding_ids: []
  target_ids:
  - ENVO:01000371
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Proposed maintained graph overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all non-graph target fields, source count units and native status.
  - Record actual graph and append-only history events; inspect forced canary and
    full regeneration, then run applied evidence, strict, reproduction, product, ontology
    and full QC gates.
- action_id: A2
  finding_ids:
  - F3
  target_ids:
  - ENVO:01000371
  description: 'Resolve the shared typed-synonym contract #1249 through reproducible
    extraction and generation, preserving each asserted scope.'
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - These ENVO aliases preserve BROAD scope; supported independent source aliases
    are not globally downgraded.
  - Regression coverage includes exact, broad, narrow, related, unknown and multiple
    scopes.
  - Use maintained inputs and a forced seed canary, never hand-edit data/habitats
    or pages.
  - Preserve source nodes/paths, count units, provenance and unrelated records; review
    any intentional identity/slug migration.
  - Append required curation history, regenerate governed products, run full native
    QC and save an immutable linked follow-up.
limitations:
- No maintained graph, actual history event or prepared-owner credit is claimed.
- The three chamber replicates share a pooled manure source; they do not establish
  independent cattle/farm replication. Randomized chamber allocation and blinded measurement
  were not established.
- The commercial extract treatment does not isolate purified tannin chemistry. No
  matched vehicle, carbon-addition or killed-manure control is established by the
  inspected methods.
- Only selected original sections and Figure 3 were inspected; no complete-paper,
  raw-data or supplementary statistical reanalysis is claimed. Exact pairwise p-values
  and numerical mitigation claims are omitted.
- The original PDF text extraction contains duplicate underlying text on page 10;
  the rendered figure and caption were inspected to disambiguate it.
- Original frozen GOLD membership and live taxonomic identity were not newly reconstructed.
  Absence of exact-path entries in the selected native BioSample/triad/study tables
  is not biological absence.
- The inherited ontology synonym finding uses the prior official source observation;
  the new OLS request was inaccessible. No shared-schema repair is proposed in this
  scoped graph change.
- The validated original PDF is CC BY 4.0. Initial literature commands returned generic
  failure (exit 1). A selected retry using the required UTC timestamp format returned
  exit 2; its durable local object was hash-verified. Drive publication remains pending.
- Current full QC is running on a clean committed baseline. Its eventual result will
  not certify this private candidate.
links:
- https://doi.org/10.3390/ani12202876
- https://github.com/CultureBotAI/HabitatMech/issues/1249
related_reviews:
- repository: culturebotai/HabitatMech
  review_id: 20261010T225021Z-agricultural_waste_material
  relationship: 'Exact-target follow-up: reassess F1/F2 against current native output,
    retain F3 and assess a new private graph proposal.'
```
