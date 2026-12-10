# Potting-mixture extract responses applied; compost-soil evidence gap retained

- Review: 20261210T200801Z-potting-extract-applied-graph-compost-gap
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:02:40Z
- Finished UTC: 2026-12-10T20:08:01Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The four-edge potting-extract graph is applied alongside the unchanged five-edge graph. Complete regeneration changes only the potting-mixture record; compost soil remains byte-identical with its evidence gap explicit. Full publication QC remains unavailable.

## Scope And Provenance

Both current records, every new applied edge, preservation of the existing graph and explicit material boundary.

Selection: Application of the preceding two-record scientific assessment.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base 09b22e692a79a0a5979a05d48d5123e7a5c0f31a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected checks, exact generation and preserved scope | passed | True | ENVO:00005747, ENVO:03000133 | Actual forced canary, strict target, exact 3210-record reproduction, 170 overlays/185 graphs, 1059 histories, 36 affected tests, ontology, evidence with unchanged exceptions, lint, floor, semantic bundle and native generated-site check passed. Compost soil is byte-identical. Initial overlay/history gates were not repeated: their full input-hash inventory is unchanged at final review. |
| Complete publication QC | unavailable | True | ENVO:00005747, ENVO:03000133 | The existing retained-base publication prerequisite remains unresolved; no full-QC or whole-corpus pass is claimed. |
| overlays | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 819a6e94fc2fd848874f9a7bf8bf8c60a599ebed2047223fdf31714caee6f378. |
| history | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 8d9a64d1dc9783d88f5c90b189a19dd5982378d480977f1bbfffdde76feec7fd. |
| affected-tests | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 f694457ba2c9d3f716fbf1f5f1130577747e24ba5411fdaee628d6905c97c943. 36 passed in 49.25s |
| lint | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 e0a7967161d0a67f10a39a0f5e0c9f83a481a54b391f594e3989d47478626849. |
| evidence | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 68c61e0621b5dc8a11c341f208c22969ed97d065ebdfead9888fbee1b01f9e45. |
| generated-site | passed | True | ENVO:03000133 | Terminal exit 0 verified; log SHA256 f478f363565cce3b1d1abcc99d86efff24ecb2b0fede8f0918d1223eacecf8ce. |
| Trusted-base whitespace diagnostic | failed | True | ENVO:00005747, ENVO:03000133 | Preserved empty terminal columns in earlier decisions.tsv citation-repair rows 889, 1339 and 1371 remain flagged. That table is unchanged by this batch. Current-batch default diff check passes; no clean branch-wide claim. |

## Scientific And Domain Assessments

### Keep compost-derived soil and commercial plant-growth mixtures distinct

identity: supported. Targets: ENVO:00005747, ENVO:03000133.

The native compost-soil definition requires soil derived from compost; the potting-mixture definition covers mixed materials used to grow plants. The selected material and assay explicitly satisfy the latter use. The paper wording alone does not establish the former composition, so the applied graph is assigned only to potting mixture.

### Preserve native source counts, taxa and hierarchy

provenance: supported. Targets: ENVO:00005747, ENVO:03000133.

No source table, grounding, definition, parent, taxon or lifecycle was changed. PREGO TAXON counts and GOLD ORGANISM counts retain their own units. The 25 projected compost taxa are not asserted as experimentally causal or exhaustively verified characteristic organisms.

### Scoped potting-mixture extract experiment

graph: supported. Targets: ENVO:03000133.

The four additional edges connect the source mixture, recovered community, controlled inoculation and two parallel responses. Existing five edges are preserved. Shoot growth is represented by its measured fresh-mass endpoint, not a rate. No specific taxon, protein, siderophore or sufficient iron mediator is inferred.

### Compost-soil causal evidence remains unresolved

completeness: concern. Targets: ENVO:00005747.

No maintained compost-soil overlay was found in an ignored-inclusive bounded owner search. The selected experiment supports a commercial potting-mixture assay; broader compost-amendment and active-composting discovery results do not establish this narrower material identity. Leave the graph gap explicit and continue source discovery; this is not proof that suitable evidence does not exist.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; data/habitats/terrestrial/agricultural_potting_mixture.yaml; Complete actual potting-mixture canary, both current records, maintained overlay, native history and full regeneration | supports | Only causal_graphs and curation_history change in the potting-mixture record. The previous five-edge graph, source and identity fields, one ORGANISM assertion, two GOLD node IDs, synonyms, ENVO:0010003 parent and CLOSE/REVIEWED status are preserved. The compost-soil bytes, 105 TAXON assertions, 25 projected examples, soil parent and EXACT/SEEDED status remain unchanged. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3701873/fullTextXML; Carvalhais et al. 2013, PMID23847639, DOI10.3389/fpls.2013.00235; original Plant cultivation, Plant harvest and element-analysis Methods, shoot-growth and nutritional Results, Figures 1 and 4 | supports | The study calls Greenfingers B2 commercial potting mix compost soil and uses its extract in a 1:1 blend with University of California mix. Unfiltered extract versus 0.22-micrometre-filtered extract increased pooled shoot fresh mass and DTPA-extractable rhizosphere iron. Three reported biological replicates remain distinct from pooled plants and jars. Fe-EDTA did not reproduce the growth response. The article does not characterize a soil derived from compost independently of the commercial growing-medium identity. |
| E3 | reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml; Complete prior native scientific assessment and its unchanged five-edge overlay | supports | The earlier leaf-compost consortium transfer and substrate-bioactivity graph was assessed against its original study, and its source-parent finding was locally resolved. This pass reads the complete current record and graph and reuses that assessment for unchanged claims; it does not claim a fresh full-text audit of PMID12514027. |
| E4 | https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0001.webp; Original publisher Figure 1, visually inspected | supports | The microbial-extract treatment has the marked shoot fresh-mass response; root bars and the Fe-EDTA comparison do not support the same increase. Means and SE use three biological replicates of fifty pooled plants. No exact bar heights are digitized. |
| E5 | https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0004.webp; Original publisher Figure 4, visually inspected | supports | DTPA-extractable iron is the asterisk-marked rhizosphere contrast; the graph adds no significant copper, manganese or zinc response from this figure. Three replicate pools and SE are retained, without digitized values or an iron-to-growth mediator. |
| E6 | reviews/structured/20261210T200129Z-compost-soil-and-potting-extract-audit/review.yaml; Immediate preceding material-scope and candidate audit | supports | The applied graph retains its assessed experimental boundary. The separate compost-soil gap remains unresolved; no new identity or source decision is made. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Compost soil remains graphless; this bounded search and material assessment is not an exhaustive absence claim. Ignored files were included in the bounded overlay and direct-target review searches.
- The paper uses commercial compost-soil wording without a full formulation. Do not merge or re-ground the two native habitat records on that wording.
- The study compares a mixed unfiltered extract with its filtered control; individual organisms and all filter-sensitive particulate contributions were not isolated.
- Pooled plants and jars are not independent replicate counts. The inconsistent total-plant wording in the separate autoclaving experiment is not used; the selected contrast follows the main Methods and Figure 1 replicate specification.
- The graph uses fresh mass as the shoot-growth readout and DTPA extraction as an operational iron readout. It adds no field efficacy, growth-rate, root-growth or universal material claim.
- The unchanged five-edge graph reuses the linked prior scientific assessment; it was not reacquired or independently peer-reviewed in this pass.
- The original Creative Commons Attribution XML and figures and selected public metadata have durable local literature imports with Drive publication pending. The XML does not state a CC version, and none is invented.
- The gene-expression section, supplements and complete taxonomy of the experimental community were not audited for new claims; none enter the candidate.
- Exact working-tree source hashes attest the applied bytes at base 09b22e692a79a0a5979a05d48d5123e7a5c0f31a before the follow-up commit. Full publication QC remains unavailable.
- Current-batch diff whitespace check passes; trusted-base diagnostics retain original empty TSV columns from three earlier citation repairs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T200801Z-potting-extract-applied-graph-compost-gap
kind: batch
repository: CultureBotAI/HabitatMech
title: Potting-mixture extract responses applied; compost-soil evidence gap retained
started_at: '2026-12-10T20:02:40Z'
finished_at: '2026-12-10T20:08:01Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source and scope pass by the same curation
    agent, not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The four-edge potting-extract graph is applied alongside the unchanged five-edge
  graph. Complete regeneration changes only the potting-mixture record; compost soil
  remains byte-identical with its evidence gap explicit. Full publication QC remains
  unavailable.
source:
  git_revision: 09b22e692a79a0a5979a05d48d5123e7a5c0f31a
  state: working_tree
  inputs:
  - path: curation/causal_graphs/agricultural_potting_mixture.yaml
    sha256: e2bd29c717373585e02bcc1a747955cbb1e44ebbdafe8f0dd7a9efa24f877777
    role: context
  - path: curation/decisions.tsv
    sha256: 9de09f1d82f7ec6ab09d102d3a33889be5434307155e375da68a2a97dfc9d111
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: e068e392064bd68cef72fbbdce2246f07cac8417b28ff3438862bd0828cca15b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: d642bfcb99b1bc2a7a4e8fbebcafcb5ecdc82d0d8afa5acd9751d458d3066d36
    role: target
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 23e7ad288bdff53e6f731ec127be48f7a29d6e97c48b3234b07a6881fb348ef0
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    sha256: 205ffeb66253e3ef217f6eba9b108969b6ec21523691f42365c851bf161111b5
    role: context
  - path: reviews/structured/20261210T200129Z-compost-soil-and-potting-extract-audit/review.yaml
    sha256: 379a55a7ac8e7525d9559ddb4459432ffea4f5f6ea18fb01bfb2cf398d608df4
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005747
  path: data/habitats/terrestrial/compost_soil.yaml
  label: compost soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    role: Native source, identity or prior scientific assessment
- target_id: ENVO:03000133
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  label: agricultural potting mixture
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    role: Native source, identity or prior scientific assessment
scope:
  description: Both current records, every new applied edge, preservation of the existing
    graph and explicit material boundary.
  selection: Application of the preceding two-record scientific assessment.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005747
  - ENVO:03000133
  exclusions:
  - target: All compost amendments, active composting, general plant-growth promotion
      and exact microbial mechanisms
    reason: These materials and causal mediators are not established by the selected
      extract assay.
checks:
- check_id: C1
  name: Affected checks, exact generation and preserved scope
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  summary: 'Actual forced canary, strict target, exact 3210-record reproduction, 170
    overlays/185 graphs, 1059 histories, 36 affected tests, ontology, evidence with
    unchanged exceptions, lint, floor, semantic bundle and native generated-site check
    passed. Compost soil is byte-identical. Initial overlay/history gates were not
    repeated: their full input-hash inventory is unchanged at final review.'
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  summary: The existing retained-base publication prerequisite remains unresolved;
    no full-QC or whole-corpus pass is claimed.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 819a6e94fc2fd848874f9a7bf8bf8c60a599ebed2047223fdf31714caee6f378.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 8d9a64d1dc9783d88f5c90b189a19dd5982378d480977f1bbfffdde76feec7fd.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 f694457ba2c9d3f716fbf1f5f1130577747e24ba5411fdaee628d6905c97c943.
    36 passed in 49.25s
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 e0a7967161d0a67f10a39a0f5e0c9f83a481a54b391f594e3989d47478626849.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/potting-growth-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 68c61e0621b5dc8a11c341f208c22969ed97d065ebdfead9888fbee1b01f9e45.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: Terminal exit 0 verified; log SHA256 f478f363565cce3b1d1abcc99d86efff24ecb2b0fede8f0918d1223eacecf8ce.
- check_id: C11
  name: Trusted-base whitespace diagnostic
  command: git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  summary: Preserved empty terminal columns in earlier decisions.tsv citation-repair
    rows 889, 1339 and 1371 remain flagged. That table is unchanged by this batch.
    Current-batch default diff check passes; no clean branch-wide claim.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml; data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Complete actual potting-mixture canary, both current records, maintained
    overlay, native history and full regeneration
  summary: Only causal_graphs and curation_history change in the potting-mixture record.
    The previous five-edge graph, source and identity fields, one ORGANISM assertion,
    two GOLD node IDs, synonyms, ENVO:0010003 parent and CLOSE/REVIEWED status are
    preserved. The compost-soil bytes, 105 TAXON assertions, 25 projected examples,
    soil parent and EXACT/SEEDED status remain unchanged.
  accessed_at: '2026-12-10T20:08:01Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3701873/fullTextXML
  locator: Carvalhais et al. 2013, PMID23847639, DOI10.3389/fpls.2013.00235; original
    Plant cultivation, Plant harvest and element-analysis Methods, shoot-growth and
    nutritional Results, Figures 1 and 4
  summary: The study calls Greenfingers B2 commercial potting mix compost soil and
    uses its extract in a 1:1 blend with University of California mix. Unfiltered
    extract versus 0.22-micrometre-filtered extract increased pooled shoot fresh mass
    and DTPA-extractable rhizosphere iron. Three reported biological replicates remain
    distinct from pooled plants and jars. Fe-EDTA did not reproduce the growth response.
    The article does not characterize a soil derived from compost independently of
    the commercial growing-medium identity.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 9c85277dcd8706e651c1266f649c3fd3c151b548bdac753417499c7df5625871
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
  locator: Complete prior native scientific assessment and its unchanged five-edge
    overlay
  summary: The earlier leaf-compost consortium transfer and substrate-bioactivity
    graph was assessed against its original study, and its source-parent finding was
    locally resolved. This pass reads the complete current record and graph and reuses
    that assessment for unchanged claims; it does not claim a fresh full-text audit
    of PMID12514027.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 205ffeb66253e3ef217f6eba9b108969b6ec21523691f42365c851bf161111b5
- evidence_id: E4
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0001.webp
  locator: Original publisher Figure 1, visually inspected
  summary: The microbial-extract treatment has the marked shoot fresh-mass response;
    root bars and the Fe-EDTA comparison do not support the same increase. Means and
    SE use three biological replicates of fifty pooled plants. No exact bar heights
    are digitized.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 4c2b928493875e7ba80c421b3c7a3e5a47445929af6d25289e335c965b6dcdea
- evidence_id: E5
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0004.webp
  locator: Original publisher Figure 4, visually inspected
  summary: DTPA-extractable iron is the asterisk-marked rhizosphere contrast; the
    graph adds no significant copper, manganese or zinc response from this figure.
    Three replicate pools and SE are retained, without digitized values or an iron-to-growth
    mediator.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 246466de5a78e51650afb33a81a96a3b847f981c2937b83ce499d5ae3ce5c54f
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T200129Z-compost-soil-and-potting-extract-audit/review.yaml
  locator: Immediate preceding material-scope and candidate audit
  summary: The applied graph retains its assessed experimental boundary. The separate
    compost-soil gap remains unresolved; no new identity or source decision is made.
  accessed_at: '2026-12-10T20:08:01Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Keep compost-derived soil and commercial plant-growth mixtures distinct
  outcome: supported
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  summary: The native compost-soil definition requires soil derived from compost;
    the potting-mixture definition covers mixed materials used to grow plants. The
    selected material and assay explicitly satisfy the latter use. The paper wording
    alone does not establish the former composition, so the applied graph is assigned
    only to potting mixture.
- assessment_id: A2
  area: provenance
  topic: Preserve native source counts, taxa and hierarchy
  outcome: supported
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  evidence_ids:
  - E1
  - E3
  summary: No source table, grounding, definition, parent, taxon or lifecycle was
    changed. PREGO TAXON counts and GOLD ORGANISM counts retain their own units. The
    25 projected compost taxa are not asserted as experimentally causal or exhaustively
    verified characteristic organisms.
- assessment_id: A3
  area: graph
  topic: Scoped potting-mixture extract experiment
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E2
  - E4
  - E5
  summary: The four additional edges connect the source mixture, recovered community,
    controlled inoculation and two parallel responses. Existing five edges are preserved.
    Shoot growth is represented by its measured fresh-mass endpoint, not a rate. No
    specific taxon, protein, siderophore or sufficient iron mediator is inferred.
- assessment_id: A4
  area: completeness
  topic: Compost-soil causal evidence remains unresolved
  outcome: concern
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  summary: No maintained compost-soil overlay was found in an ignored-inclusive bounded
    owner search. The selected experiment supports a commercial potting-mixture assay;
    broader compost-amendment and active-composting discovery results do not establish
    this narrower material identity. Leave the graph gap explicit and continue source
    discovery; this is not proof that suitable evidence does not exist.
findings: []
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Compost soil remains graphless; this bounded search and material assessment is not
  an exhaustive absence claim. Ignored files were included in the bounded overlay
  and direct-target review searches.
- The paper uses commercial compost-soil wording without a full formulation. Do not
  merge or re-ground the two native habitat records on that wording.
- The study compares a mixed unfiltered extract with its filtered control; individual
  organisms and all filter-sensitive particulate contributions were not isolated.
- Pooled plants and jars are not independent replicate counts. The inconsistent total-plant
  wording in the separate autoclaving experiment is not used; the selected contrast
  follows the main Methods and Figure 1 replicate specification.
- The graph uses fresh mass as the shoot-growth readout and DTPA extraction as an
  operational iron readout. It adds no field efficacy, growth-rate, root-growth or
  universal material claim.
- The unchanged five-edge graph reuses the linked prior scientific assessment; it
  was not reacquired or independently peer-reviewed in this pass.
- The original Creative Commons Attribution XML and figures and selected public metadata
  have durable local literature imports with Drive publication pending. The XML does
  not state a CC version, and none is invented.
- The gene-expression section, supplements and complete taxonomy of the experimental
  community were not audited for new claims; none enter the candidate.
- Exact working-tree source hashes attest the applied bytes at base 09b22e692a79a0a5979a05d48d5123e7a5c0f31a
  before the follow-up commit. Full publication QC remains unavailable.
- Current-batch diff whitespace check passes; trusted-base diagnostics retain original
  empty TSV columns from three earlier citation repairs.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T190639Z-potting-mixture-applied-graph-and-parent
  relationship: Extends the prior assessed potting graph with a separate experiment
    while preserving its resolved local finding and original graph
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T200129Z-compost-soil-and-potting-extract-audit
  relationship: Applies the candidate while preserving the separate compost-soil evidence
    gap
links:
- https://doi.org/10.3389/fpls.2013.00235
```
