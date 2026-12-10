# Contaminated and creosote soils: scoped nutrient-response candidates and parent audit

- Review: 20261210T181311Z-contaminated-creosote-soil-causal-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:13:11Z
- Finished UTC: 2026-12-10T18:13:11Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both private nutrient-response candidates have primary-source support within one prepared creosote-soil experiment. One confirmed major finding concerns four non-broader parents on canonical contaminated soil. Maintained target inputs are unchanged; full publication QC remains unavailable.

## Scope And Provenance

Both complete target records, source projections, existing parent contributions and proposed experimental graphs.

Selection: Next soil-priority records without causal graphs; exact broad contaminated-soil and creosote subtype identities.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base f759c0bcbe97cd3aba18fe8ad99bc95e2cd890fb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002116 | data/habitats/terrestrial/contaminated_soil.yaml | generated | contaminated soil |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current complete target schema | passed | True | ENVO:00002116 | One complete record scanned with zero error rows; structural validity does not resolve the parent finding. |
| Current complete target schema | passed | True | ENVO:00002117 | One complete record scanned with zero error rows; structural validity does not resolve the parent finding. |
| Private graph candidates and exact owners | passed | True | ENVO:00002116, ENVO:00002117 | Two private candidates, two graphs and eight edges validate against the native overlay/owner contract. Both complete candidate YAML files were read; neither has been applied. |
| Source and prior-finding inspection | passed | True | ENVO:00002116, ENVO:00002117 | Whole target records, exact source rows, raw taxon projections and native parent contributions inspected. Ignored-inclusive owner and prior target/key searches found no matches. Bounded all-state issue searches found unrelated closed #821; issue #2403 body was read back exactly. |
| Complete publication QC | unavailable | True | ENVO:00002116, ENVO:00002117 | The prior retained-base publication rejection remains unresolved. No complete publication gate or whole-record scientific completion is claimed. |

## Scientific And Domain Assessments

### Broad and contaminant-qualified soil materials

identity: supported. Targets: ENVO:00002116, ENVO:00002117.

Retain both exact material identities, all source projections and native statuses. Creosote soil is correctly narrower than contaminated soil.

### Scoped combined nutrient-treatment effects

graph: supported. Targets: ENVO:00002116, ENVO:00002117.

Private graphs preserve one-site jar replication, full combined amendment, three parallel final extractable-contaminant endpoints and explicit time dependence. No molecular, taxon or salinity mediation is inferred.

### Context-only parents

grounding: concern. Targets: ENVO:00002116.

Four guarded source-parent exclusions are needed; soil and enriched-soil parents remain supported.

## Findings

### F1: Contaminated soil inherits four non-broader source-context parents

major / open / confirmed; issue key: habitatmech.contaminated-soil-context-parents.

GOLD.7f389946d7 adds Clay GOLD.ceceb38473; GOLD.6df8395f3e adds loam ENVO:00002258; GOLD.8dbd5ff857 adds paddy field soil ENVO:00005740; GOLD.7352fc4b9b adds the constructed soil microcosm GOLD.853ee40b1d. These are source contexts rather than superclasses of every contaminated soil. Exclude exactly these four guarded contributions, retaining independent soil and enriched-soil parents and every source assertion.

## Recommended Actions And Acceptance Checks

### R1

Append four exact guarded parent exclusions and native history, then regenerate without altering identity or source counts.

- Only the four reviewed source contributions disappear; independent soil and enriched-soil parents remain.
- All source paths, assertion units and counts, taxon projections and native statuses are preserved.
- Inspect actual forced canaries and full regeneration; pass affected schema, parent, reproduction, ontology, evidence and site checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Whole contaminated_soil.yaml and creosote_contaminated_soil.yaml records; exact raw PREGO habitat and nine taxon rows; six GOLD paths and decisions | supports | Contaminated soil is EXACT/REVIEWED with six GOLD paths and one PREGO taxon; creosote soil is EXACT/SEEDED with eight PREGO taxa. All original assertions and nine source-associated taxon projections were inspected. Neither has a maintained graph owner, confirmed by ignored-inclusive search. Source projection does not independently establish taxon residency or causal participation. |
| E2 | data/raw/ontology_terms.tsv; Native ontology definitions/subclass rows; source-parent ingestion; exact Clay, loam, paddy-soil and soil-microcosm context definitions | supports | The contaminated-soil identity requires elevated contaminant levels. ENVO supplies enriched soil as a broader parent, while unqualified GOLD paths supply soil. Four other GOLD contributions add a texture, land-use restriction or constructed ecosystem that is not strictly broader. Triad and biosample summaries retain source context and distinct count units. |
| E3 | https://doi.org/10.1128/AEM.71.11.7008-7018.2005; Original PMC1287751 article; complete relevant Methods, Tables 1-3, endpoint Results and Discussion | supports | Vinas et al. used one top-20-cm composite creosote-soil sample from a Barcelona-area wood-treatment site and triplicate 600 g jars. At matched aeration and 40 percent WHC, KNO3/K2HPO4 treatment 4M versus basic 2M produced lower day-200 removal of TPH (74 versus 79 percent), benzo(a)anthracene (43 versus 72) and chrysene (39 versus 62). Table letters denote P &lt; 0.05 with ANOVA/Duncan comparisons. Removal is based on solvent-extractable compounds and the untreated-dry reference, not measured complete mineralization. Earlier kinetics differ. Random allocation and incubation temperature are unspecified; pooled DGGE does not identify causal taxon mediation. Reusing this experiment for the broad and subtype records is not independent replication. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/16269736/; Original CBORG Valency PMID response and original PMC citation metadata | supports | Exact title and PMID agree. Original article metadata confirms DOI 10.1128/AEM.71.11.7008-7018.2005. The selected Valency response has a durable local library import with Drive publication pending. Native full-text ladder failed at Europe PMC HTTP403; public PMC HTML was subsequently acquired and validated. Copyright is retained and no reuse license was verified, so full-text publication is deferred without claiming a shared copy. |

## Limits And Additional Notes

- Same-agent scientific assessment, not independent peer review.
- One composite site and three jars per treatment limit generalization. No field replication or complete contaminant mineralization is inferred.
- Private graph candidates are not maintained inputs and do not yet establish applied graph coverage.
- The original ASM article is private and not claimed shared; selected citation metadata has a durable import with publication pending.
- Source taxon associations remain source-backed projections, not independently verified ecological residents or causal actors.
- All declared target and source input hashes match committed base f759c0bcbe97cd3aba18fe8ad99bc95e2cd890fb. Full publication QC remains blocked by the retained-base prerequisite.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T181311Z-contaminated-creosote-soil-causal-assessment
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Contaminated and creosote soils: scoped nutrient-response candidates and parent
  audit'
started_at: '2026-12-10T18:13:11Z'
finished_at: '2026-12-10T18:13:11Z'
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
summary: Both private nutrient-response candidates have primary-source support within
  one prepared creosote-soil experiment. One confirmed major finding concerns four
  non-broader parents on canonical contaminated soil. Maintained target inputs are
  unchanged; full publication QC remains unavailable.
source:
  git_revision: f759c0bcbe97cd3aba18fe8ad99bc95e2cd890fb
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: e05318a5759f0a392d74894bbad3ba44361c58875951467cb12dd343a12de09c
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: 540b9a48538725f0465e08a16d7c3db11677b35cadee6f6a0e1a7349aea617dd
    role: context
  - path: data/habitats/terrestrial/clay__0b0ee455.yaml
    sha256: 379eeb71a2717ab89581b21d40b068e8e4a3e3cb3fc174ad196cdb9d1406788a
    role: context
  - path: data/habitats/terrestrial/contaminated_soil.yaml
    sha256: 642e623f2a2d7f401f5e7e3386e92c97f98f3574119def7425956e0f00239f20
    role: target
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: 4d8acfca090629795f6e5a4f666c2c0aab95016d322cb6d79fe1e09df3a3d39e
    role: target
  - path: data/habitats/terrestrial/loam.yaml
    sha256: 995eb1e4a3bc069f4f42970ef6c11aa309e8fa721e14e59685b2e72eb1008f5d
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: fbfa4a09d7f9874c23babebb53025366eb48f19eb8850912b6b069b72ecf70af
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00002116
  path: data/habitats/terrestrial/contaminated_soil.yaml
  label: contaminated soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:00002117
  path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  label: creosote contaminated soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, identity or parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Prospective mechanism overlay
scope:
  description: Both complete target records, source projections, existing parent contributions
    and proposed experimental graphs.
  selection: Next soil-priority records without causal graphs; exact broad contaminated-soil
    and creosote subtype identities.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00002116
  - ENVO:00002117
  exclusions:
  - target: Independent certification of all source-associated taxa and universal
      contaminant behavior
    reason: This review verifies source projection and a selected experimental contrast;
      nine source associations are not causal participants in that experiment.
checks:
- check_id: C1
  name: Current complete target schema
  command: just validate-strict data/habitats/terrestrial/contaminated_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: One complete record scanned with zero error rows; structural validity does
    not resolve the parent finding.
- check_id: C2
  name: Current complete target schema
  command: just validate-strict data/habitats/terrestrial/creosote_contaminated_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: One complete record scanned with zero error rows; structural validity does
    not resolve the parent finding.
- check_id: C3
  name: Private graph candidates and exact owners
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/contaminated-creosote-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Two private candidates, two graphs and eight edges validate against the
    native overlay/owner contract. Both complete candidate YAML files were read; neither
    has been applied.
- check_id: C4
  name: Source and prior-finding inspection
  status: passed
  required: true
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: 'Whole target records, exact source rows, raw taxon projections and native
    parent contributions inspected. Ignored-inclusive owner and prior target/key searches
    found no matches. Bounded all-state issue searches found unrelated closed #821;
    issue #2403 body was read back exactly.'
- check_id: C5
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: The prior retained-base publication rejection remains unresolved. No complete
    publication gate or whole-record scientific completion is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Whole contaminated_soil.yaml and creosote_contaminated_soil.yaml records;
    exact raw PREGO habitat and nine taxon rows; six GOLD paths and decisions
  summary: Contaminated soil is EXACT/REVIEWED with six GOLD paths and one PREGO taxon;
    creosote soil is EXACT/SEEDED with eight PREGO taxa. All original assertions and
    nine source-associated taxon projections were inspected. Neither has a maintained
    graph owner, confirmed by ignored-inclusive search. Source projection does not
    independently establish taxon residency or causal participation.
  accessed_at: '2026-12-10T18:13:11Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Native ontology definitions/subclass rows; source-parent ingestion; exact
    Clay, loam, paddy-soil and soil-microcosm context definitions
  summary: The contaminated-soil identity requires elevated contaminant levels. ENVO
    supplies enriched soil as a broader parent, while unqualified GOLD paths supply
    soil. Four other GOLD contributions add a texture, land-use restriction or constructed
    ecosystem that is not strictly broader. Triad and biosample summaries retain source
    context and distinct count units.
  accessed_at: '2026-12-10T18:13:11Z'
  support: supports
  snapshot_sha256: 9a63db1e0e7fa10b8662520558ccd82ecc57e8e467365efdbc282759a7d4faa4
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.71.11.7008-7018.2005
  locator: Original PMC1287751 article; complete relevant Methods, Tables 1-3, endpoint
    Results and Discussion
  summary: Vinas et al. used one top-20-cm composite creosote-soil sample from a Barcelona-area
    wood-treatment site and triplicate 600 g jars. At matched aeration and 40 percent
    WHC, KNO3/K2HPO4 treatment 4M versus basic 2M produced lower day-200 removal of
    TPH (74 versus 79 percent), benzo(a)anthracene (43 versus 72) and chrysene (39
    versus 62). Table letters denote P < 0.05 with ANOVA/Duncan comparisons. Removal
    is based on solvent-extractable compounds and the untreated-dry reference, not
    measured complete mineralization. Earlier kinetics differ. Random allocation and
    incubation temperature are unspecified; pooled DGGE does not identify causal taxon
    mediation. Reusing this experiment for the broad and subtype records is not independent
    replication.
  accessed_at: '2026-12-10T18:13:11Z'
  support: supports
  snapshot_sha256: ef699acd181499315fdf819826ad743a61ff9b34543f0470e8ff7c85e96ea1fd
- evidence_id: E4
  kind: authority
  reference: https://pubmed.ncbi.nlm.nih.gov/16269736/
  locator: Original CBORG Valency PMID response and original PMC citation metadata
  summary: Exact title and PMID agree. Original article metadata confirms DOI 10.1128/AEM.71.11.7008-7018.2005.
    The selected Valency response has a durable local library import with Drive publication
    pending. Native full-text ladder failed at Europe PMC HTTP403; public PMC HTML
    was subsequently acquired and validated. Copyright is retained and no reuse license
    was verified, so full-text publication is deferred without claiming a shared copy.
  accessed_at: '2026-12-10T18:13:11Z'
  support: supports
  snapshot_sha256: 04603ea0eccf3b90e9d9e1349930fbe116a9c61b49d6cf7d13710e6187658212
assessments:
- assessment_id: A1
  area: identity
  topic: Broad and contaminant-qualified soil materials
  outcome: supported
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  evidence_ids:
  - E1
  - E2
  summary: Retain both exact material identities, all source projections and native
    statuses. Creosote soil is correctly narrower than contaminated soil.
- assessment_id: A2
  area: graph
  topic: Scoped combined nutrient-treatment effects
  outcome: supported
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  evidence_ids:
  - E3
  - E4
  summary: Private graphs preserve one-site jar replication, full combined amendment,
    three parallel final extractable-contaminant endpoints and explicit time dependence.
    No molecular, taxon or salinity mediation is inferred.
- assessment_id: A3
  area: grounding
  topic: Context-only parents
  outcome: concern
  target_ids:
  - ENVO:00002116
  evidence_ids:
  - E1
  - E2
  summary: Four guarded source-parent exclusions are needed; soil and enriched-soil
    parents remain supported.
findings:
- finding_id: F1
  issue_key: habitatmech.contaminated-soil-context-parents
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Contaminated soil inherits four non-broader source-context parents
  description: GOLD.7f389946d7 adds Clay GOLD.ceceb38473; GOLD.6df8395f3e adds loam
    ENVO:00002258; GOLD.8dbd5ff857 adds paddy field soil ENVO:00005740; GOLD.7352fc4b9b
    adds the constructed soil microcosm GOLD.853ee40b1d. These are source contexts
    rather than superclasses of every contaminated soil. Exclude exactly these four
    guarded contributions, retaining independent soil and enriched-soil parents and
    every source assertion.
  target_ids:
  - ENVO:00002116
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded source-parent exclusions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2403
actions:
- action_id: R1
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002116
  description: Append four exact guarded parent exclusions and native history, then
    regenerate without altering identity or source counts.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded source-parent exclusions
  acceptance_checks:
  - Only the four reviewed source contributions disappear; independent soil and enriched-soil
    parents remain.
  - All source paths, assertion units and counts, taxon projections and native statuses
    are preserved.
  - Inspect actual forced canaries and full regeneration; pass affected schema, parent,
    reproduction, ontology, evidence and site checks.
limitations:
- Same-agent scientific assessment, not independent peer review.
- One composite site and three jars per treatment limit generalization. No field replication
  or complete contaminant mineralization is inferred.
- Private graph candidates are not maintained inputs and do not yet establish applied
  graph coverage.
- The original ASM article is private and not claimed shared; selected citation metadata
  has a durable import with publication pending.
- Source taxon associations remain source-backed projections, not independently verified
  ecological residents or causal actors.
- All declared target and source input hashes match committed base f759c0bcbe97cd3aba18fe8ad99bc95e2cd890fb.
  Full publication QC remains blocked by the retained-base prerequisite.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2403
```
