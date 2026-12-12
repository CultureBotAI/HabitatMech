# Rock: context-parent correction and bounded quartz-diorite experiment

- Review: 20261212T102001Z-rock-weathering-proposal-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T10:15:57.823217Z
- Finished UTC: 2026-12-12T10:20:01.114598Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current rock record retains one unsupported GOLD setting parent. A private exact-source exclusion preserves its solid-material superclass. A separate five-node, four-edge proposal captures measured responses in ground quartz diorite, with nested replication, extraction conditions and source discrepancies explicit. Neither proposal is yet applied.

## Scope And Provenance

Whole ENVO:00001995 record, contributing inventories and decisions, exact GOLD context-parent route, and Napieralski quartz-diorite experiment.

Selection: Graphless rock material adjacent to the soil-weathering cohort; a distinct complementary-corpus owner.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001995 | data/habitats/terrestrial/rock.yaml | generated | rock |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed-schema validation | passed | True | ENVO:00001995 | Observed session 64939 exit 0; one record, zero errors. |
| Candidate overlay schema | passed | True | ENVO:00001995 | Observed session 12334 exit 0. Five nodes and four fully cited laboratory edges; no maintained mutation. |
| Complete native projection comparison | passed | True | ENVO:00001995 | Observed session 19566 exit 0. All 3,217 other complete concepts are unchanged. Only rock causal_graphs, parent_habitats and generated curation_history differ; exact identity, SEEDED mapping status and all other annotations remain unchanged. |
| Projected closed-schema validation | passed | True | ENVO:00001995 | Observed session 4692 exit 0; complete projected record read. A private projection is not an applied curation event. |
| Native taxon annotation fidelity | passed | True | ENVO:00001995 | All 50 source labels, candidate pools, PREGO ranks/scores and present corroboration values match their frozen inventories. This does not establish prevalence or mechanistic function. |
| Full quality and applied-product gates | skipped | True | ENVO:00001995 | The previously started full-QC session 32292 is still live at the frozen base. Application, actual append-only history, maintained canary, product generation and applied-review gates remain pending. |

## Scientific And Domain Assessments

### Identity, grounding and source-qualified contributors

identity: supported. Targets: ENVO:00001995.

The current ontology material identity and exact Rocks synonym are retained. The two terrestrial GOLD source leaves and direct MADIN/PREGO identities remain source attestations. This review does not absorb marine-rock or endolithic-habitat siblings, promote native mapping status, or reinterpret setting triads as identity.

### Strictly broader hierarchy

identity: concern. Targets: ENVO:00001995.

Deep terrestrial subsurface is a setting rather than a strictly broader class of rock material. Suppress the exact GOLD contribution through gold_parent_exclusions.tsv; retain ENVO:01000814 and the full source path.

### Counts, parameters, taxa and current history

provenance: supported. Targets: ENVO:00001995.

All five attestations retain their original scope, units and omission semantics. Fifty taxa are source associations, not a census or causal actors; three parameter bands are qualitative inherited descriptors. Prior history remains immutable. No graph, gene/protein, dataset or discussion is inferred from those annotations.

### Four measured laboratory responses

graph: supported. Targets: ENVO:00001995.

The proposed treatment-to-response edges are limited to the tested ground quartz diorite and its preparation. Retain the extractable iron pool and the later acid-challenge endpoint separately. Report the ion-specific directions without a universal release claim or causal chain through an unisolated mediator.

### Replication, source discrepancy and transfer limits

scope: supported. Targets: ENVO:00001995.

Two reactors per inoculum are nested, not six independent field sites. The unoxidized comparison combines time-zero and abiotic observations. Preserve text/figure significance disagreements; no reanalysis of raw data is available. The same experiment in another owner is not corroboration.

### Disposition and remaining application

completeness: unknown. Targets: ENVO:00001995.

A concrete supported repair proposal is ready privately; the maintained hierarchy defect remains open. Native persistence, actual histories, regeneration, final products and full applied checks are still required. This owner receives no completed-enrichment credit yet.

## Findings

### F1: Generic rock inherits a deep-subsurface setting as a superclass

major / open / confirmed; issue key: envo-00001995-rock-deep-subsurface-context-parent.

The parent contribution from GOLD.e314d69ca5 treats deep terrestrial subsurface environment as a strictly broader material class. Its maintained definition instead denotes an environmental system. Add the guarded exclusion for the exact source path and resolved parent, preserving rock identity, ENVO:01000814 and both source paths.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed exact parent exclusion and bounded quartz-diorite graph after the frozen validation sequence permits maintained edits.

- Keep this proposal outside the already prepared eighteen-owner batch; recheck exact input hashes at application.
- Use actual native graph/history events and append-only session history; the private projection is not a performed curation.
- Inspect the complete maintained canary and preserve all source counts, annotations, identity and mapping status.
- Run required overlay, strict, reproduction, product and full quality gates and save the applied native review.
- File the genuine hierarchy finding after exact-identifier issue deduplication. Closed #1441 concerns the separate marine-rock owner; closed #2433 concerns soil, regolith, permafrost and saprolite.
- Keep original restricted PNAS files local and do not infer protein-specific or field-scale mechanisms.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rock.yaml; Whole current record | supports | ENVO rock material identity, solid environmental material superclass, two GOLD source paths, five source attestations, three qualitative parameter bands, 50 source-associated taxa and four prior history events were read. No current causal graph exists. The deep-subsurface setting parent is a separate confirmed defect. |
| E2 | curation/gold_parent_exclusions.tsv; GOLD.e314d69ca5; Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Rock; resolved parent GOLD.151ba43519 | supports | The exact source path supplies a setting parent. Its maintained parent definition denotes an environmental system, while the rock definition denotes material. No exact exclusion exists in the captured table. GOLD.567c81e463 is the separate Rocks source; its evidence and the independent ENVO superclass are preserved. |
| E3 | data/raw/gold_ecosystem_paths.tsv; Exact owner rows in GOLD, MADIN, PREGO and environment-parameter inventories | supports | Keep GOLD 49 ORGANISM assertions, MADIN 190 TAXON and PREGO 158 TAXON distinct. The separate API slice has 18 BioSamples with rock in the medium slot; broad dense-settlement and local mine terms are setting annotations. The three parameter bands are generic inventory descriptors, not measurements of the quartz-diorite experiment. |
| E4 | https://doi.org/10.1073/pnas.1909970117; Results: chemolithotrophic enrichment and proton-promoted dissolution; Methods: sampling, cultivation and chemical assays; original Figures 2 and 7 and captions | supports | Ground fresh quartz diorite was incubated with three natural interface inocula, each in duplicate, under aerobic near-neutral conditions for 864 days. The extracted iron fraction decreased; a later 24-hour nitric-acid assay yielded higher calcium/magnesium and lower potassium. Six biotic reactors and ten pooled unoxidized observations are not independent field replicates. Calcium and potassium significance thresholds differ between text and figure. No exclusive protein, mineral or iron-only mediation is isolated. |
| E5 | Private native rock proposal and projection; Five nodes/four edges and one exact-source parent exclusion; complete-corpus comparison | supports | The native writer produces a schema-valid projection with only the intended owner changed. Candidate graph 37b223dc3906281414e0f7966c82b91b4a8b7bf8a0d5463c0e3b9445a752cc09; exact exclusion 54a69a2f9094db50689331f8906f6cbdd1deb86ccbcc5ba5287829a28fc2dc47; projection 0e22548e87a47fe672abe3f91e39aeb92d4f6042b2d4e467e8ffbd3a5989a7f9. Actual maintained application and history remain pending. |
| E6 | curation/causal_graphs/saprolite_bedrock_interface.yaml; Whole existing interface-inoculum graph | supports | This existing graph uses the same experiment for its inoculum provenance. The rock proposal explicitly shares that experiment and uses the tested rock substrate scope. Repeated placement does not create independent evidence. |
| E7 | Exact frozen taxon annotation comparison; All 50 retained current taxa | supports | The selected source rows preserve labels, source-specific ranks, scores and pools. Neither taxon presence nor these associations establishes any of the proposed microbial mechanisms. |

## Limits And Additional Notes

- Private partial assessment at a frozen commit; no maintained input, generated record, actual history or saved review bundle was changed.
- The original selected text, Methods and Figures 2/7 were inspected; raw experimental data and every supplementary analysis were not reanalyzed.
- Only one prepared quartz-diorite substrate is experimentally supported here. The graph cannot establish a universal process across all rock types.
- Frozen taxon labels and source mappings were checked for fidelity; current taxonomic status and every original MADIN/PREGO assertion were not independently reverified.
- Full-QC session 32292 remains running. Application and final scientific acceptance require the outstanding native gates.
- No saved rock-target review was found by exact target_id search in reviews/structured including hidden and ignored files. That is bounded local persistence evidence, not evidence of an exhaustive literature search.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T102001Z-rock-weathering-proposal-review
kind: record
repository: CultureBotAI/HabitatMech
title: 'Rock: context-parent correction and bounded quartz-diorite experiment'
started_at: '2026-12-12T10:15:57.823217Z'
finished_at: '2026-12-12T10:20:01.114598Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of the complete current record, exact
    maintained inputs, complete private projection and stated original-source passages
    and panels; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The current rock record retains one unsupported GOLD setting parent. A private
  exact-source exclusion preserves its solid-material superclass. A separate five-node,
  four-edge proposal captures measured responses in ground quartz diorite, with nested
  replication, extraction conditions and source discrepancies explicit. Neither proposal
  is yet applied.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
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
  - path: data/habitats/terrestrial/rock.yaml
    sha256: fa83fd97dbb53b1f8974019435b1ae4f2ac8ccbbc5952e0ba445fc2abee9b7fe
    role: target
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00001995
  path: data/habitats/terrestrial/rock.yaml
  label: rock
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Maintained source, curation, native projection or comparison input
scope:
  description: Whole ENVO:00001995 record, contributing inventories and decisions,
    exact GOLD context-parent route, and Napieralski quartz-diorite experiment.
  selection: Graphless rock material adjacent to the soil-weathering cohort; a distinct
    complementary-corpus owner.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001995
  exclusions:
  - target: Other rock, saprolite and basalt owners; contemporary taxonomy; raw experimental
      data
    reason: No generic transfer to other rock types, field weathering, pure metabolic
      mediation or an independent second experiment is asserted.
checks:
- check_id: C1
  name: Current closed-schema validation
  command: just validate-strict data/habitats/terrestrial/rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00001995
  summary: Observed session 64939 exit 0; one record, zero errors.
- check_id: C2
  name: Candidate overlay schema
  command: just validate-causal .temp/soil-causal-20261210/rock-candidate/rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00001995
  summary: Observed session 12334 exit 0. Five nodes and four fully cited laboratory
    edges; no maintained mutation.
- check_id: C3
  name: Complete native projection comparison
  command: uv run python .temp/soil-causal-20261210/prove_rock_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00001995
  summary: Observed session 19566 exit 0. All 3,217 other complete concepts are unchanged.
    Only rock causal_graphs, parent_habitats and generated curation_history differ;
    exact identity, SEEDED mapping status and all other annotations remain unchanged.
- check_id: C4
  name: Projected closed-schema validation
  command: just validate-strict .temp/soil-causal-20261210/rock-projection/rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00001995
  summary: Observed session 4692 exit 0; complete projected record read. A private
    projection is not an applied curation event.
- check_id: C5
  name: Native taxon annotation fidelity
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00001995
  summary: All 50 source labels, candidate pools, PREGO ranks/scores and present corroboration
    values match their frozen inventories. This does not establish prevalence or mechanistic
    function.
- check_id: C6
  name: Full quality and applied-product gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00001995
  summary: The previously started full-QC session 32292 is still live at the frozen
    base. Application, actual append-only history, maintained canary, product generation
    and applied-review gates remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rock.yaml
  locator: Whole current record
  summary: ENVO rock material identity, solid environmental material superclass, two
    GOLD source paths, five source attestations, three qualitative parameter bands,
    50 source-associated taxa and four prior history events were read. No current
    causal graph exists. The deep-subsurface setting parent is a separate confirmed
    defect.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: fa83fd97dbb53b1f8974019435b1ae4f2ac8ccbbc5952e0ba445fc2abee9b7fe
- evidence_id: E2
  kind: record_content
  reference: curation/gold_parent_exclusions.tsv
  locator: GOLD.e314d69ca5; Environmental > Terrestrial > Deep subsurface > Rock;
    resolved parent GOLD.151ba43519
  summary: The exact source path supplies a setting parent. Its maintained parent
    definition denotes an environmental system, while the rock definition denotes
    material. No exact exclusion exists in the captured table. GOLD.567c81e463 is
    the separate Rocks source; its evidence and the independent ENVO superclass are
    preserved.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: 7db5f311ae8cc64c5194cf2d93d2d84bc8e2b24f9c6a5b336f36976aec72ed3d
- evidence_id: E3
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact owner rows in GOLD, MADIN, PREGO and environment-parameter inventories
  summary: Keep GOLD 49 ORGANISM assertions, MADIN 190 TAXON and PREGO 158 TAXON distinct.
    The separate API slice has 18 BioSamples with rock in the medium slot; broad dense-settlement
    and local mine terms are setting annotations. The three parameter bands are generic
    inventory descriptors, not measurements of the quartz-diorite experiment.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: 7db5f311ae8cc64c5194cf2d93d2d84bc8e2b24f9c6a5b336f36976aec72ed3d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1909970117
  locator: 'Results: chemolithotrophic enrichment and proton-promoted dissolution;
    Methods: sampling, cultivation and chemical assays; original Figures 2 and 7 and
    captions'
  summary: Ground fresh quartz diorite was incubated with three natural interface
    inocula, each in duplicate, under aerobic near-neutral conditions for 864 days.
    The extracted iron fraction decreased; a later 24-hour nitric-acid assay yielded
    higher calcium/magnesium and lower potassium. Six biotic reactors and ten pooled
    unoxidized observations are not independent field replicates. Calcium and potassium
    significance thresholds differ between text and figure. No exclusive protein,
    mineral or iron-only mediation is isolated.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: d1da78f8d03fa71cbfc9e4142bba604cb548e10833f4c1e7748de60cf80cdbfa
- evidence_id: E5
  kind: validation
  reference: Private native rock proposal and projection
  locator: Five nodes/four edges and one exact-source parent exclusion; complete-corpus
    comparison
  summary: The native writer produces a schema-valid projection with only the intended
    owner changed. Candidate graph 37b223dc3906281414e0f7966c82b91b4a8b7bf8a0d5463c0e3b9445a752cc09;
    exact exclusion 54a69a2f9094db50689331f8906f6cbdd1deb86ccbcc5ba5287829a28fc2dc47;
    projection 0e22548e87a47fe672abe3f91e39aeb92d4f6042b2d4e467e8ffbd3a5989a7f9. Actual
    maintained application and history remain pending.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: eec7f52a8940f3595cfabf2fca1e9cc82c5d73d8f1fa9256e66190aec0ce30f1
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/saprolite_bedrock_interface.yaml
  locator: Whole existing interface-inoculum graph
  summary: This existing graph uses the same experiment for its inoculum provenance.
    The rock proposal explicitly shares that experiment and uses the tested rock substrate
    scope. Repeated placement does not create independent evidence.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
- evidence_id: E7
  kind: validation
  reference: Exact frozen taxon annotation comparison
  locator: All 50 retained current taxa
  summary: The selected source rows preserve labels, source-specific ranks, scores
    and pools. Neither taxon presence nor these associations establishes any of the
    proposed microbial mechanisms.
  accessed_at: '2026-12-12T10:20:01.114598Z'
  support: supports
  snapshot_sha256: 0d69b5ca53df7ffdbe0f3f40e568ee41d81f0a0446d7165cf25d6fe5a0f5e2cc
assessments:
- assessment_id: A1
  area: identity
  topic: Identity, grounding and source-qualified contributors
  outcome: supported
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The current ontology material identity and exact Rocks synonym are retained.
    The two terrestrial GOLD source leaves and direct MADIN/PREGO identities remain
    source attestations. This review does not absorb marine-rock or endolithic-habitat
    siblings, promote native mapping status, or reinterpret setting triads as identity.
- assessment_id: A2
  area: identity
  topic: Strictly broader hierarchy
  outcome: concern
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E1
  - E2
  summary: Deep terrestrial subsurface is a setting rather than a strictly broader
    class of rock material. Suppress the exact GOLD contribution through gold_parent_exclusions.tsv;
    retain ENVO:01000814 and the full source path.
- assessment_id: A3
  area: provenance
  topic: Counts, parameters, taxa and current history
  outcome: supported
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E1
  - E3
  - E7
  summary: All five attestations retain their original scope, units and omission semantics.
    Fifty taxa are source associations, not a census or causal actors; three parameter
    bands are qualitative inherited descriptors. Prior history remains immutable.
    No graph, gene/protein, dataset or discussion is inferred from those annotations.
- assessment_id: A4
  area: graph
  topic: Four measured laboratory responses
  outcome: supported
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E4
  - E5
  summary: The proposed treatment-to-response edges are limited to the tested ground
    quartz diorite and its preparation. Retain the extractable iron pool and the later
    acid-challenge endpoint separately. Report the ion-specific directions without
    a universal release claim or causal chain through an unisolated mediator.
- assessment_id: A5
  area: scope
  topic: Replication, source discrepancy and transfer limits
  outcome: supported
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E4
  - E6
  summary: Two reactors per inoculum are nested, not six independent field sites.
    The unoxidized comparison combines time-zero and abiotic observations. Preserve
    text/figure significance disagreements; no reanalysis of raw data is available.
    The same experiment in another owner is not corroboration.
- assessment_id: A6
  area: completeness
  topic: Disposition and remaining application
  outcome: unknown
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E2
  - E5
  summary: A concrete supported repair proposal is ready privately; the maintained
    hierarchy defect remains open. Native persistence, actual histories, regeneration,
    final products and full applied checks are still required. This owner receives
    no completed-enrichment credit yet.
findings:
- finding_id: F1
  issue_key: envo-00001995-rock-deep-subsurface-context-parent
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Generic rock inherits a deep-subsurface setting as a superclass
  description: The parent contribution from GOLD.e314d69ca5 treats deep terrestrial
    subsurface environment as a strictly broader material class. Its maintained definition
    instead denotes an environmental system. Add the guarded exclusion for the exact
    source path and resolved parent, preserving rock identity, ENVO:01000814 and both
    source paths.
  target_ids:
  - ENVO:00001995
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source parent exclusion input
  rule_id: 'docs/CURATION.md and AGENTS.md: parent_habitats means strictly broader'
  normalization_reason: A confirmed setting-as-genus claim requires authoritative
    source-parent correction; reproducibility and schema validity do not make that
    hierarchy scientifically sound.
actions:
- action_id: R1
  description: Apply the reviewed exact parent exclusion and bounded quartz-diorite
    graph after the frozen validation sequence permits maintained edits.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00001995
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source parent exclusion input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock.yaml
    role: Prospective authoritative graph overlay
  acceptance_checks:
  - Keep this proposal outside the already prepared eighteen-owner batch; recheck
    exact input hashes at application.
  - Use actual native graph/history events and append-only session history; the private
    projection is not a performed curation.
  - Inspect the complete maintained canary and preserve all source counts, annotations,
    identity and mapping status.
  - Run required overlay, strict, reproduction, product and full quality gates and
    save the applied native review.
  - 'File the genuine hierarchy finding after exact-identifier issue deduplication.
    Closed #1441 concerns the separate marine-rock owner; closed #2433 concerns soil,
    regolith, permafrost and saprolite.'
  - Keep original restricted PNAS files local and do not infer protein-specific or
    field-scale mechanisms.
limitations:
- Private partial assessment at a frozen commit; no maintained input, generated record,
  actual history or saved review bundle was changed.
- The original selected text, Methods and Figures 2/7 were inspected; raw experimental
  data and every supplementary analysis were not reanalyzed.
- Only one prepared quartz-diorite substrate is experimentally supported here. The
  graph cannot establish a universal process across all rock types.
- Frozen taxon labels and source mappings were checked for fidelity; current taxonomic
  status and every original MADIN/PREGO assertion were not independently reverified.
- Full-QC session 32292 remains running. Application and final scientific acceptance
  require the outstanding native gates.
- No saved rock-target review was found by exact target_id search in reviews/structured
  including hidden and ignored files. That is bounded local persistence evidence,
  not evidence of an exhaustive literature search.
links:
- https://doi.org/10.1073/pnas.1909970117
- https://github.com/CultureBotAI/HabitatMech/issues/1441
- https://github.com/CultureBotAI/HabitatMech/issues/2433
native_verdict: confirmed hierarchy defect; supported laboratory proposal pending
  application
```
