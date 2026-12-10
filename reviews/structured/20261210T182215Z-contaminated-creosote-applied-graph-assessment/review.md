# Contaminated and creosote soils: applied nutrient-response graphs and corrected parents

- Review: 20261210T182215Z-contaminated-creosote-applied-graph-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:14:44Z
- Finished UTC: 2026-12-10T18:22:15Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both applied graphs have inspected primary-source support within the specified one-site laboratory and operational endpoint scope. The predecessor parent finding is locally resolved for all four source contributions. Full publication QC remains unavailable.

## Scope And Provenance

Both complete applied target records, eight graph edges and the exact four-parent correction.

Selection: Application of the two candidates and guarded parent correction from the predecessor native assessment.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base c41ca2c2af21820981edfa0859374853faaa0141.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002116 | data/habitats/terrestrial/contaminated_soil.yaml | generated | contaminated soil |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Applied graph, parent and regeneration checks | passed | True | ENVO:00002116, ENVO:00002117 | Two forced canaries, both strict target checks, exact 3210-record reproduction, 160 overlays/174 graphs, 1041 native histories, 45 affected existing tests, ontology, evidence with unchanged exception ledger, lint, curation floor, complete semantic map and native generated-site check passed. |
| Complete publication QC | unavailable | True | ENVO:00002116, ENVO:00002117 | The earlier retained-base publication rejection remains unresolved. No full-QC or whole-corpus scientific completion is claimed. |
| affected-tests | passed | True | ENVO:00002116, ENVO:00002117 | 45 tests passed in 63.82 seconds. Terminal exit 0 verified; command log SHA256 6284207ae9d31af0bc0ff431d06035600d267e8964fb443c1d3109cc6566000a. |
| history-final | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 87a0a070e1798ebdd426be19445248e7e4af34d7dae0f2f87094561700acbf78. |
| overlays-final | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 e2920b6e247418188ad942eea7afc940e3e54b8c1e2232f5f734d06623e8c586. |
| lint | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 5b45ceb9d6de602fc0b15ed3d039a2bb51aa4ce2fdbd6eb0ed7bb288ded95240. |
| evidence | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 31b86cfbee792cc3a220abdcaa51b3f1000e1a685293176a64181c4a44435c69. |
| generated-site | passed | True | ENVO:00002116, ENVO:00002117 | Terminal exit 0 verified; command log SHA256 c7c02fef5670eb3bc01c9a6b2b908ec040d0bf47e3f77b51ded9958c16a40d4a. |

## Scientific And Domain Assessments

### Combined nutrient treatment and final extractable-contaminant endpoints

graph: supported. Targets: ENVO:00002116, ENVO:00002117.

Both graphs preserve the complete timed amendment, matched water/aeration conditions, three parallel day-200 endpoints and one-site jar replication. Faster early disappearance is not conflated with final removal, and no molecular or taxon mediator is assigned.

### Strictly broader material parents

grounding: supported. Targets: ENVO:00002116.

Four context-only contributions are removed through exact source guards; soil and enriched soil remain as independent broader material classes.

### Scientific and publication boundaries

completeness: unknown. Targets: ENVO:00002116, ENVO:00002117.

Selected graph claims are supported. Full publication QC, exhaustive mechanisms and independent ecological validation of source-associated taxa remain incomplete.

## Findings

### F1: Contaminated soil inherits four non-broader source-context parents

major / resolved / confirmed; issue key: habitatmech.contaminated-soil-context-parents.

Predecessor finding: GOLD.7f389946d7 adds Clay GOLD.ceceb38473; GOLD.6df8395f3e adds loam ENVO:00002258; GOLD.8dbd5ff857 adds paddy field soil ENVO:00005740; GOLD.7352fc4b9b adds the constructed soil microcosm GOLD.853ee40b1d. These are source contexts rather than superclasses of every contaminated soil. Exclude exactly these four guarded contributions, retaining independent soil and enriched-soil parents and every source assertion.

Disposition: All four exact guarded context contributions are excluded for the only affected predecessor target. Independent soil and enriched-soil parents, source assertions, taxon projection, identity and native status remain intact. Canary inspection, full reproduction and affected gates passed. This local resolution does not close issue #2403 or waive full-publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Both complete forced-canary records, two maintained overlays, four guarded parent-exclusion rows, six native histories and generated site | supports | All eight edges and both complete projections were read. Full 3210-record regeneration changed only these two records and preserved canary bytes. Only graph content, derived history and four contaminated-soil context parents changed. All source paths, distinct assertion counts/units, nine PREGO taxon projections, exact identities and REVIEWED/SEEDED statuses remain intact. |
| E2 | data/raw/ontology_terms.tsv; Native ontology definitions/subclass rows; source-parent ingestion; exact Clay, loam, paddy-soil and soil-microcosm context definitions | supports | At the predecessor observation: The contaminated-soil identity requires elevated contaminant levels. ENVO supplies enriched soil as a broader parent, while unqualified GOLD paths supply soil. Four other GOLD contributions add a texture, land-use restriction or constructed ecosystem that is not strictly broader. Triad and biosample summaries retain source context and distinct count units. |
| E3 | https://doi.org/10.1128/AEM.71.11.7008-7018.2005; Original PMC1287751 article; complete relevant Methods, Tables 1-3, endpoint Results and Discussion | supports | Vinas et al. used one top-20-cm composite creosote-soil sample from a Barcelona-area wood-treatment site and triplicate 600 g jars. At matched aeration and 40 percent WHC, KNO3/K2HPO4 treatment 4M versus basic 2M produced lower day-200 removal of TPH (74 versus 79 percent), benzo(a)anthracene (43 versus 72) and chrysene (39 versus 62). Table letters denote P &lt; 0.05 with ANOVA/Duncan comparisons. Removal is based on solvent-extractable compounds and the untreated-dry reference, not measured complete mineralization. Earlier kinetics differ. Random allocation and incubation temperature are unspecified; pooled DGGE does not identify causal taxon mediation. Reusing this experiment for the broad and subtype records is not independent replication. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/16269736/; Original CBORG Valency PMID response and original PMC citation metadata | supports | Exact title and PMID agree. Original article metadata confirms DOI 10.1128/AEM.71.11.7008-7018.2005. The selected Valency response has a durable local library import with Drive publication pending. Native full-text ladder failed at Europe PMC HTTP403; public PMC HTML was subsequently acquired and validated. Copyright is retained and no reuse license was verified, so full-text publication is deferred without claiming a shared copy. |

## Limits And Additional Notes

- Same-agent scientific assessment, not independent peer review.
- Both graph applications reuse the same Vinas 2005 experiment; they do not constitute independent replication.
- One composite site and triplicate jars bound inference. Reported contaminant removal is not measured complete carbon mineralization; no causal taxon or molecular mediation is inferred.
- The original copyright-bearing ASM HTML remains private with publication deferred; selected Valency metadata has a durable import with Drive publication pending. No blanket shared-copy claim is made.
- Native source associations and statuses are preserved. Source-projection fidelity is not independent verification of ecological taxon residency.
- Issue #2403 remains open; its scientific finding is resolved only in this append-only local observation.
- Working-tree input hashes attest exact applied bytes before this bundle is committed. Full publication QC remains blocked by the retained-base prerequisite.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T182215Z-contaminated-creosote-applied-graph-assessment
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Contaminated and creosote soils: applied nutrient-response graphs and corrected
  parents'
started_at: '2026-12-10T18:14:44Z'
finished_at: '2026-12-10T18:22:15Z'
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
summary: Both applied graphs have inspected primary-source support within the specified
  one-site laboratory and operational endpoint scope. The predecessor parent finding
  is locally resolved for all four source contributions. Full publication QC remains
  unavailable.
source:
  git_revision: c41ca2c2af21820981edfa0859374853faaa0141
  state: working_tree
  inputs:
  - path: curation/causal_graphs/contaminated_soil.yaml
    sha256: 664f7b31c6921ef4a1f59ee0fb4f8c2d89c8cfb3fbf7cd0058533fa761a430bf
    role: context
  - path: curation/causal_graphs/creosote_contaminated_soil.yaml
    sha256: 3813f9992e666bad50368351f9a6cef0d081ba74c592b6be89f893b4d641ed50
    role: context
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: f7ec709f0b8a487bcd214faa1904b3721793d877aecf72e4308b975b602f2b93
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/contaminated_soil.yaml
    sha256: cddb091916fe1af036a5a27dd606d9e3e5fb7a01aee94badeeba632a3d8ce807
    role: target
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: 31a594e3fb8e1bda4e16f905f24e90a88e6447818af386272a632a3d7b55211d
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
    role: Maintained mechanism overlay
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
    role: Maintained mechanism overlay
scope:
  description: Both complete applied target records, eight graph edges and the exact
    four-parent correction.
  selection: Application of the two candidates and guarded parent correction from
    the predecessor native assessment.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00002116
  - ENVO:00002117
  exclusions:
  - target: Universal nutrient effects, identified biochemical mediation and independent
      taxon residency
    reason: The source supports these final experimental endpoints; it does not establish
      every ecological mechanism or independent replication.
checks:
- check_id: C1
  name: Applied graph, parent and regeneration checks
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Two forced canaries, both strict target checks, exact 3210-record reproduction,
    160 overlays/174 graphs, 1041 native histories, 45 affected existing tests, ontology,
    evidence with unchanged exception ledger, lint, curation floor, complete semantic
    map and native generated-site check passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: The earlier retained-base publication rejection remains unresolved. No
    full-QC or whole-corpus scientific completion is claimed.
- check_id: C3
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_gold_parent_exclusions.py::test_only_source_contribution_is_excluded
    tests/test_gold_parent_exclusions.py::test_independent_curator_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_independent_gold_source_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_stale_or_unmatched_exclusion_stops_ingest
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: 45 tests passed in 63.82 seconds. Terminal exit 0 verified; command log
    SHA256 6284207ae9d31af0bc0ff431d06035600d267e8964fb443c1d3109cc6566000a.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 87a0a070e1798ebdd426be19445248e7e4af34d7dae0f2f87094561700acbf78.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 e2920b6e247418188ad942eea7afc940e3e54b8c1e2232f5f734d06623e8c586.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 5b45ceb9d6de602fc0b15ed3d039a2bb51aa4ce2fdbd6eb0ed7bb288ded95240.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/contaminated-creosote-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 31b86cfbee792cc3a220abdcaa51b3f1000e1a685293176a64181c4a44435c69.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  summary: Terminal exit 0 verified; command log SHA256 c7c02fef5670eb3bc01c9a6b2b908ec040d0bf47e3f77b51ded9958c16a40d4a.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Both complete forced-canary records, two maintained overlays, four guarded
    parent-exclusion rows, six native histories and generated site
  summary: All eight edges and both complete projections were read. Full 3210-record
    regeneration changed only these two records and preserved canary bytes. Only graph
    content, derived history and four contaminated-soil context parents changed. All
    source paths, distinct assertion counts/units, nine PREGO taxon projections, exact
    identities and REVIEWED/SEEDED statuses remain intact.
  accessed_at: '2026-12-10T18:22:15Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Native ontology definitions/subclass rows; source-parent ingestion; exact
    Clay, loam, paddy-soil and soil-microcosm context definitions
  summary: 'At the predecessor observation: The contaminated-soil identity requires
    elevated contaminant levels. ENVO supplies enriched soil as a broader parent,
    while unqualified GOLD paths supply soil. Four other GOLD contributions add a
    texture, land-use restriction or constructed ecosystem that is not strictly broader.
    Triad and biosample summaries retain source context and distinct count units.'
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
  area: graph
  topic: Combined nutrient treatment and final extractable-contaminant endpoints
  outcome: supported
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Both graphs preserve the complete timed amendment, matched water/aeration
    conditions, three parallel day-200 endpoints and one-site jar replication. Faster
    early disappearance is not conflated with final removal, and no molecular or taxon
    mediator is assigned.
- assessment_id: A2
  area: grounding
  topic: Strictly broader material parents
  outcome: supported
  target_ids:
  - ENVO:00002116
  evidence_ids:
  - E1
  - E2
  summary: Four context-only contributions are removed through exact source guards;
    soil and enriched soil remain as independent broader material classes.
- assessment_id: A3
  area: completeness
  topic: Scientific and publication boundaries
  outcome: unknown
  target_ids:
  - ENVO:00002116
  - ENVO:00002117
  evidence_ids:
  - E1
  summary: Selected graph claims are supported. Full publication QC, exhaustive mechanisms
    and independent ecological validation of source-associated taxa remain incomplete.
findings:
- finding_id: F1
  issue_key: habitatmech.contaminated-soil-context-parents
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Contaminated soil inherits four non-broader source-context parents
  description: 'Predecessor finding: GOLD.7f389946d7 adds Clay GOLD.ceceb38473; GOLD.6df8395f3e
    adds loam ENVO:00002258; GOLD.8dbd5ff857 adds paddy field soil ENVO:00005740;
    GOLD.7352fc4b9b adds the constructed soil microcosm GOLD.853ee40b1d. These are
    source contexts rather than superclasses of every contaminated soil. Exclude exactly
    these four guarded contributions, retaining independent soil and enriched-soil
    parents and every source assertion.'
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T181311Z-contaminated-creosote-soil-causal-assessment
    finding_id: F1
  disposition_reason: 'All four exact guarded context contributions are excluded for
    the only affected predecessor target. Independent soil and enriched-soil parents,
    source assertions, taxon projection, identity and native status remain intact.
    Canary inspection, full reproduction and affected gates passed. This local resolution
    does not close issue #2403 or waive full-publication prerequisites.'
actions: []
limitations:
- Same-agent scientific assessment, not independent peer review.
- Both graph applications reuse the same Vinas 2005 experiment; they do not constitute
  independent replication.
- One composite site and triplicate jars bound inference. Reported contaminant removal
  is not measured complete carbon mineralization; no causal taxon or molecular mediation
  is inferred.
- The original copyright-bearing ASM HTML remains private with publication deferred;
  selected Valency metadata has a durable import with Drive publication pending. No
  blanket shared-copy claim is made.
- Native source associations and statuses are preserved. Source-projection fidelity
  is not independent verification of ecological taxon residency.
- 'Issue #2403 remains open; its scientific finding is resolved only in this append-only
  local observation.'
- Working-tree input hashes attest exact applied bytes before this bundle is committed.
  Full publication QC remains blocked by the retained-base prerequisite.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2403
```
