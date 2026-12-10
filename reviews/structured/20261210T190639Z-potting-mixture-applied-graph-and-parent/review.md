# Agricultural potting mixture: applied community assays and corrected source parent

- Review: 20261210T190639Z-potting-mixture-applied-graph-and-parent
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:52:42Z
- Finished UTC: 2026-12-10T19:06:39Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The applied five-edge graph preserves the experimentally recovered community and its two separate functional assays. One guarded source-parent exclusion resolves the predecessor finding locally. Identity and source assertions are preserved; complete publication QC remains unavailable.

## Scope And Provenance

Complete applied potting-mixture record, all five graph edges and exact source-parent correction.

Selection: Application of the candidate and correction from the preceding native assessment.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 34ea8f19a2e98c721a63896a2fce860b3b818ae4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native affected checks and full generation | passed | True | ENVO:03000133 | Forced canary, strict target, exact 3210-record reproduction, 165 overlays/179 graphs, 1048 histories, affected tests, ontology, evidence with unchanged exception ledger, lint, floor, complete semantic bundle and native generated-site check passed. |
| Complete publication QC | unavailable | True | ENVO:03000133 | The earlier retained-base publication block remains unresolved. No full-QC or whole-corpus scientific pass is claimed. |
| affected-tests | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 0feabf7b17327d7b31d91141662294ab2c1f03627f0983a33c64c7020973b5ed. |
| history-final | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 8cc5fd53ed71dacf086186250676564edb3be4c0d5d703aadc006e83bcb009b7. |
| overlays-final | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 bd0c94439c9d8300fd6da58f33f4ac510a7ea519ff5a41b02f04058d0e4d7c77. |
| lint | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 fe520626b1e21ca68c0a5b32e6aa8311fe1e4373f29c28d25c72fad14e20d86d. |
| evidence | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 dc9cebc4b123f00b3d805381e5d19305b5d11c23faf1c210248296a5378dac8e. |
| generated-site | passed | True | ENVO:03000133 | Terminal exit 0 verified; command log SHA256 07a26bcc53f50df578012c718be18c733271662d5d85d439fc998394768d2193. |
| Prior trusted-base whitespace diagnostic | failed | True | ENVO:03000133 | The latest completed trusted-base check reports preserved empty category/relation columns on decisions.tsv row 1339 from an earlier citation repair. That table is unchanged by this batch. The current-batch diff check passed; this is not a new branch-wide check or a clean branch-wide claim. |
| link-repair-citation-regression | passed | True | ENVO:03000133 | After the punctuation-only correction, terminal exit0 verified; log SHA256 2581df6f5672a6567b264f7a0acae07d2467ce99ecb6f946aa3e6fd7629cfaed. The earlier 45-test pass covered the unchanged graph and parent decision. |
| link-repair-history | passed | True | ENVO:03000133 | After the punctuation-only correction, terminal exit0 verified; log SHA256 8d0effc2d177dba695e6c85862ac22172fd360f671138a9425a59e583e28312b. The earlier 45-test pass covered the unchanged graph and parent decision. |

## Scientific And Domain Assessments

### Plant-growth mixture rather than a mineral-soil requirement

identity: supported. Targets: ENVO:03000133.

The source-derived CLOSE mapping and ontology identity are retained; the compost/sand preparation is a scoped mixture example. The GOLD label stays a related synonym and the independent ontology synonym is preserved.

### Exact source-derived parent contribution

grounding: supported. Targets: ENVO:03000133.

One exact guarded GOLD contribution of ENVO:00001998 is excluded. The independent ENVO:0010003 parent, one ORGANISM assertion, both source node IDs and CLOSE/REVIEWED identity remain intact.

### Recovered seed community and separate functional assays

graph: supported. Targets: ENVO:03000133.

The graph distinguishes recovery in a compost/sand mixture, transfer to a separate challenged sterile-sand assay and linoleic-acid bioactivity testing. No serial pathway, isolated taxon, protein or direct lipid quantitation is asserted.

### Corrected source-note link in the final page

provenance: supported. Targets: ENVO:03000133.

Precommit page inspection found the new note linking to issue2404 with an adjacent colon in its href. The exact source note was corrected, a third native history appended, and the final generated page now has the exact issue URL. Issue2405 documents the discovered defect and remains open; the broader renderer issue2046 is not claimed fixed.

## Findings

### F1: Potting-mixture identity inherits a stronger soil superclass from GOLD context

major / resolved / confirmed; issue key: envo-03000133-gold-soil-superclass.

Predecessor finding: The resolved identity permits plant-growth mixtures of peat, bark, perlite, compost and sand without requiring soil. The GOLD Soil path therefore cannot establish that every instance is soil. Its contextual classification currently contributes ENVO:00001998 in addition to the independently justified agricultural environmental material parent.

Disposition: The exact GOLD.02b5e64573 soil-parent contribution is excluded for the only affected predecessor target. ENVO:0010003 and all identity/source fields remain intact. Native canary, reproduction and affected checks passed. This local resolution does not close issue #2404 or waive publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_potting_mixture.yaml; Complete actual forced-canary record, maintained graph, exact guarded exclusion, three native histories and full-regeneration diff | supports | All five edges and the complete regenerated record were inspected. Full 3210-record regeneration changed only the target and preserved canary bytes. Only causal_graphs, curation_history and the unsupported source-derived soil parent changed. The ENVO:0010003 parent, one ORGANISM assertion, source node IDs, synonyms, identity and CLOSE/REVIEWED status remain intact. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/12514027/; Original PMC152418 HTML, Composts, Plant assays, Transplant experiments, Microbial isolations, Disease-suppressive properties, Fatty acid metabolism and Statistics Methods; original consortium Results and Tables 3/5 | supports | McKellar and Nelson 2003 studied cottonseed-colonizing microorganisms recovered from LC99 leaf-compost/quartz-sand medium. In a separate sterile-sand challenge, consortium transfer improved healthy seedling stands and quality compared with the challenged control; removal and filtered-washing controls did not reproduce protection. A separate 16-hour linoleic-acid exposure reduced subsequent germination-stimulating bioactivity, with restoration after fresh linoleate addition. Table 3 reports two-experiment means; the general Methods describes three repetitions. The five-edge candidate represents source recovery and both assays separately without claiming a sole biochemical mediator or a directly measured lipid loss. |
| E3 | https://github.com/CultureBotAI/HabitatMech/issues/2404; New issue body and OPEN-state readback | supports | The exact source-derived superclass finding was filed after a search of open and closed issues for potting returned no matches. The issue proposes a guarded parent exclusion, preserving the native ontology parent and source identity. |
| E4 | reviews/structured/20261210T185139Z-potting-mixture-causal-and-parent-audit/review.yaml; Immediate predecessor F1, exact target ENVO:03000133 | supports | The exact source-parent finding is resolved by one guarded exclusion; its GitHub issue remains open. The assessed graph is applied without expanding its experimental scope. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2405; Issue body and OPEN-state readback, initial malformed href and final exact href assertion | supports | The new local punctuation defect was filed and corrected before committing the science. Existing renderer issue2046 and closed repair precedent2179 distinguish the general behavior from this new note. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Two compost batches differ in collection year, storage and composition; this is not an isolated ageing or temperature experiment.
- Six cylinders are within-experiment replicates; Table 3 reports means from two experiments despite a three-repeat general Methods statement.
- Original HTML retains ASM copyright and no redistribution license was verified. It remains private; only the verified public PMID metadata has a durable library import with Drive publication pending.
- Source recovery is from seed surfaces, and the transfer assay is conducted outside the original compost/sand habitat preparation.
- The germination biosensor supports altered stimulatory activity; it does not directly quantify linoleate removal, carbon mineralization or exclusive mediation of seedling protection.
- Prior trusted-base diff checking flagged empty trailing TSV category/relation columns in an earlier citation-correction row; no clean branch-wide whitespace result is claimed.
- The supported experimental graph is applied; exhaustive mechanisms and whole-corpus scientific completion are not established.
- Issue #2404 remains open; this append-only observation resolves its scientific finding locally.
- Exact working-tree input hashes attest the applied bytes at base 34ea8f19a2e98c721a63896a2fce860b3b818ae4; these bytes were not committed at this observation. Full publication QC remains unavailable.
- The general URL-punctuation renderer behavior remains tracked by issue2046; this batch corrects only its newly introduced note.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T190639Z-potting-mixture-applied-graph-and-parent
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural potting mixture: applied community assays and corrected source
  parent'
started_at: '2026-12-10T18:52:42Z'
finished_at: '2026-12-10T19:06:39Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The applied five-edge graph preserves the experimentally recovered community
  and its two separate functional assays. One guarded source-parent exclusion resolves
  the predecessor finding locally. Identity and source assertions are preserved; complete
  publication QC remains unavailable.
source:
  git_revision: 34ea8f19a2e98c721a63896a2fce860b3b818ae4
  state: working_tree
  inputs:
  - path: curation/causal_graphs/agricultural_potting_mixture.yaml
    sha256: ac80c68971123c6b10f1eae001020e01707f4d9df25d8e51f8cb98dd1aee1292
    role: context
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 02e7cf5aa0c6421897e623e2d6775a780bd9876f4b51c638e27865a57b282a19
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: e7db481d0301fd87076b064f74f7b65837a134e1c0eb6cf1f6ea79075d01e5c3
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
  - path: reviews/structured/20261210T185139Z-potting-mixture-causal-and-parent-audit/review.yaml
    sha256: 9166fd0d805586c5ddb1f4cb79b9400a4c9e4d5ef607cd44aafe1247d7499867
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:03000133
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  label: agricultural potting mixture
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
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Maintained mechanism overlay
scope:
  description: Complete applied potting-mixture record, all five graph edges and exact
    source-parent correction.
  selection: Application of the candidate and correction from the preceding native
    assessment.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000133
  exclusions:
  - target: Universal suppression, particular microbial strains or proteins, field
      efficacy and biochemical mediation
    reason: The experiments establish scoped community-transfer and bioactivity responses,
      not these broader mechanisms.
checks:
- check_id: C1
  name: Native affected checks and full generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Forced canary, strict target, exact 3210-record reproduction, 165 overlays/179
    graphs, 1048 histories, affected tests, ontology, evidence with unchanged exception
    ledger, lint, floor, complete semantic bundle and native generated-site check
    passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:03000133
  summary: The earlier retained-base publication block remains unresolved. No full-QC
    or whole-corpus scientific pass is claimed.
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
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 0feabf7b17327d7b31d91141662294ab2c1f03627f0983a33c64c7020973b5ed.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 8cc5fd53ed71dacf086186250676564edb3be4c0d5d703aadc006e83bcb009b7.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 bd0c94439c9d8300fd6da58f33f4ac510a7ea519ff5a41b02f04058d0e4d7c77.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 fe520626b1e21ca68c0a5b32e6aa8311fe1e4373f29c28d25c72fad14e20d86d.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/potting-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 dc9cebc4b123f00b3d805381e5d19305b5d11c23faf1c210248296a5378dac8e.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; command log SHA256 07a26bcc53f50df578012c718be18c733271662d5d85d439fc998394768d2193.
- check_id: C11
  name: Prior trusted-base whitespace diagnostic
  command: git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - ENVO:03000133
  summary: The latest completed trusted-base check reports preserved empty category/relation
    columns on decisions.tsv row 1339 from an earlier citation repair. That table
    is unchanged by this batch. The current-batch diff check passed; this is not a
    new branch-wide check or a clean branch-wide claim.
- check_id: C12
  name: link-repair-citation-regression
  command: uv run pytest -q tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: After the punctuation-only correction, terminal exit0 verified; log SHA256
    2581df6f5672a6567b264f7a0acae07d2467ce99ecb6f946aa3e6fd7629cfaed. The earlier
    45-test pass covered the unchanged graph and parent decision.
- check_id: C13
  name: link-repair-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: After the punctuation-only correction, terminal exit0 verified; log SHA256
    8d0effc2d177dba695e6c85862ac22172fd360f671138a9425a59e583e28312b. The earlier
    45-test pass covered the unchanged graph and parent decision.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Complete actual forced-canary record, maintained graph, exact guarded exclusion,
    three native histories and full-regeneration diff
  summary: All five edges and the complete regenerated record were inspected. Full
    3210-record regeneration changed only the target and preserved canary bytes. Only
    causal_graphs, curation_history and the unsupported source-derived soil parent
    changed. The ENVO:0010003 parent, one ORGANISM assertion, source node IDs, synonyms,
    identity and CLOSE/REVIEWED status remain intact.
  accessed_at: '2026-12-10T19:06:39Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/12514027/
  locator: Original PMC152418 HTML, Composts, Plant assays, Transplant experiments,
    Microbial isolations, Disease-suppressive properties, Fatty acid metabolism and
    Statistics Methods; original consortium Results and Tables 3/5
  summary: McKellar and Nelson 2003 studied cottonseed-colonizing microorganisms recovered
    from LC99 leaf-compost/quartz-sand medium. In a separate sterile-sand challenge,
    consortium transfer improved healthy seedling stands and quality compared with
    the challenged control; removal and filtered-washing controls did not reproduce
    protection. A separate 16-hour linoleic-acid exposure reduced subsequent germination-stimulating
    bioactivity, with restoration after fresh linoleate addition. Table 3 reports
    two-experiment means; the general Methods describes three repetitions. The five-edge
    candidate represents source recovery and both assays separately without claiming
    a sole biochemical mediator or a directly measured lipid loss.
  accessed_at: '2026-12-10T18:51:39Z'
  support: supports
  snapshot_sha256: 4546dc41cd1f60e97602195b4d916a3a036cc11000dd6dc3a9ec35fbad385b04
- evidence_id: E3
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2404
  locator: New issue body and OPEN-state readback
  summary: The exact source-derived superclass finding was filed after a search of
    open and closed issues for potting returned no matches. The issue proposes a guarded
    parent exclusion, preserving the native ontology parent and source identity.
  accessed_at: '2026-12-10T18:51:39Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261210T185139Z-potting-mixture-causal-and-parent-audit/review.yaml
  locator: Immediate predecessor F1, exact target ENVO:03000133
  summary: The exact source-parent finding is resolved by one guarded exclusion; its
    GitHub issue remains open. The assessed graph is applied without expanding its
    experimental scope.
  accessed_at: '2026-12-10T19:06:39Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2405
  locator: Issue body and OPEN-state readback, initial malformed href and final exact
    href assertion
  summary: The new local punctuation defect was filed and corrected before committing
    the science. Existing renderer issue2046 and closed repair precedent2179 distinguish
    the general behavior from this new note.
  accessed_at: '2026-12-10T19:06:39Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Plant-growth mixture rather than a mineral-soil requirement
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  summary: The source-derived CLOSE mapping and ontology identity are retained; the
    compost/sand preparation is a scoped mixture example. The GOLD label stays a related
    synonym and the independent ontology synonym is preserved.
- assessment_id: A2
  area: grounding
  topic: Exact source-derived parent contribution
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E3
  summary: One exact guarded GOLD contribution of ENVO:00001998 is excluded. The independent
    ENVO:0010003 parent, one ORGANISM assertion, both source node IDs and CLOSE/REVIEWED
    identity remain intact.
- assessment_id: A3
  area: graph
  topic: Recovered seed community and separate functional assays
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E2
  summary: The graph distinguishes recovery in a compost/sand mixture, transfer to
    a separate challenged sterile-sand assay and linoleic-acid bioactivity testing.
    No serial pathway, isolated taxon, protein or direct lipid quantitation is asserted.
- assessment_id: A4
  area: provenance
  topic: Corrected source-note link in the final page
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E5
  summary: Precommit page inspection found the new note linking to issue2404 with
    an adjacent colon in its href. The exact source note was corrected, a third native
    history appended, and the final generated page now has the exact issue URL. Issue2405
    documents the discovered defect and remains open; the broader renderer issue2046
    is not claimed fixed.
findings:
- finding_id: F1
  issue_key: envo-03000133-gold-soil-superclass
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Potting-mixture identity inherits a stronger soil superclass from GOLD context
  description: 'Predecessor finding: The resolved identity permits plant-growth mixtures
    of peat, bark, perlite, compost and sand without requiring soil. The GOLD Soil
    path therefore cannot establish that every instance is soil. Its contextual classification
    currently contributes ENVO:00001998 in addition to the independently justified
    agricultural environmental material parent.'
  target_ids:
  - ENVO:03000133
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path and expected-parent guards
  rule_id: 'docs/CURATION.md: parent_habitats is strictly broader'
  native_severity: major
  normalization_reason: Unsupported material superclass changes the habitat hierarchy.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2404
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T185139Z-potting-mixture-causal-and-parent-audit
    finding_id: F1
  disposition_reason: 'The exact GOLD.02b5e64573 soil-parent contribution is excluded
    for the only affected predecessor target. ENVO:0010003 and all identity/source
    fields remain intact. Native canary, reproduction and affected checks passed.
    This local resolution does not close issue #2404 or waive publication prerequisites.'
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Two compost batches differ in collection year, storage and composition; this is
  not an isolated ageing or temperature experiment.
- Six cylinders are within-experiment replicates; Table 3 reports means from two experiments
  despite a three-repeat general Methods statement.
- Original HTML retains ASM copyright and no redistribution license was verified.
  It remains private; only the verified public PMID metadata has a durable library
  import with Drive publication pending.
- Source recovery is from seed surfaces, and the transfer assay is conducted outside
  the original compost/sand habitat preparation.
- The germination biosensor supports altered stimulatory activity; it does not directly
  quantify linoleate removal, carbon mineralization or exclusive mediation of seedling
  protection.
- Prior trusted-base diff checking flagged empty trailing TSV category/relation columns
  in an earlier citation-correction row; no clean branch-wide whitespace result is
  claimed.
- The supported experimental graph is applied; exhaustive mechanisms and whole-corpus
  scientific completion are not established.
- 'Issue #2404 remains open; this append-only observation resolves its scientific
  finding locally.'
- Exact working-tree input hashes attest the applied bytes at base 34ea8f19a2e98c721a63896a2fce860b3b818ae4;
  these bytes were not committed at this observation. Full publication QC remains
  unavailable.
- The general URL-punctuation renderer behavior remains tracked by issue2046; this
  batch corrects only its newly introduced note.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2404
- https://github.com/CultureBotAI/HabitatMech/issues/2405
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T185139Z-potting-mixture-causal-and-parent-audit
  relationship: Applies the candidate and resolves F1 for its complete predecessor
    target set
```
