# Vernal pool soil: applied nitrate assay and citation repairs

- Review: 20261210T222525Z-vernal-pool-soil-applied-nitrate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:15:31Z
- Finished UTC: 2026-12-10T22:25:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The applied two-edge graph preserves nitrate addition versus water control at pH 6 in six-jar soil microcosms, with detectable acetylene-block headspace N2O in treated jars and below-detection controls. Both soil notes now cite the inspected Ohio experiment. Other maintained cells and generated fields are preserved. Broader seasonal-definition support, freshwater-neighbor citations and full publication QC remain pending.

## Scope And Provenance

Whole actual forced canary, all applied nodes and edges, two exact note repairs, three append-only histories and generated products.

Selection: Application of the preceding soil scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0485a27446db117fb37e8688b41a1fa8a3cb9939.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.30027d024a | data/habitats/terrestrial/vernal_pools.yaml | generated | vernal pool wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.30027d024a | Forced canary, strict target, exact 3209-record reproduction, 181 overlays/196 graphs, 1096 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, unchanged semantic inputs, term-request and generated-site checks passed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.30027d024a | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| overlays | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 f1b6498694431410cf49e5cb909824c6cf3ec057ba66350e2ee4aa70b522bb34. |
| history | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 19104248566341e75cbb084148bce365fc0d8d02c0808e4b46cbf37c550d0686. |
| affected-tests | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 7d755c8c94e43d261ec1bcae5a81e00075e0283bc42d7eca2fadc831bf5618ca. 37 passed in 74.87s (0:01:14) |
| lint | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 ad22c50b65b6d6e2aa3a725bfd482e71d565b833178e2efbbfe7fdf899b13dbd. |
| evidence | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 dfc9d3ed580ecf1fb8dd77d731b4c20f45e2180c286229e8350d710531972532. |
| generated-site | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 730211a98bc39be51c8e58ff76a86257e8d7dcb621f427bf3d031532dbd2e899. |
| term-requests | passed | True | habitatmech:GOLD.30027d024a | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard whitespace diagnostics | failed | True | habitatmech:GOLD.30027d024a | Current default check flags original empty terminal fields in decisions.tsv row 382; the trusted-base check flags twelve such rows. Other cells are preserved. Checks outside that table and a table-only diagnostic with end-of-line blank detection disabled pass. No clean default check is claimed. |

## Scientific And Domain Assessments

### Soil versus seasonal water body

identity: supported. Targets: habitatmech:GOLD.30027d024a.

Retain soil identity, source mint, exact synonym, soil parent, REPLACE mode, source-label exclusion and zero-count omission. No host or triad value supplies identity.

### Exact citation-note replacement

evidence: supported. Targets: habitatmech:GOLD.30027d024a.

Both soil citation notes now identify the inspected Ohio vernal-pool experiment. All other cells and the freshwater neighbor are preserved. The source does not establish every calendar clause of the current definition.

### Nitrate intervention and acetylene-block endpoint

graph: supported. Targets: habitatmech:GOLD.30027d024a.

One habitat-to-assay context edge and one observed treatment-response edge preserve pH 6, six jars per arm and below-detection controls. Figure p values compare pH within nitrate groups, not N treatments. No exclusive soil-community mediator, net field flux or quantitative effect size is inferred.

### Seasonal definition and broader mechanisms

completeness: unknown. Targets: habitatmech:GOLD.30027d024a.

The Ohio study confirms vernal-pool soil context but does not validate a globally fixed winter-spring inundation and summer-autumn desiccation calendar. Seasonal and regional definition breadth, natural field fluxes and other pathways remain unreviewed or unresolved; the assay does not close them.

## Findings

### F1: Both soil notes carry an unrelated PMID and unresolved DOI

major / resolved / confirmed; issue key: gold-30027d024a-unrelated-unresolved-definition-citations.

The decision and definition notes cite a medical decision-making paper and a DOI that currently returns 404. Their generated projections do not supply valid habitat evidence.

Disposition: Both maintained soil notes and generated products cite the inspected source. The soil-specific finding is locally resolved; issue 2422 stays open for the separate freshwater notes and publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vernal_pools.yaml; Whole actual canary, maintained overlay, two note cells and three append-only histories | supports | Only causal_graphs and projected curation_history change. Each maintained table changes one soil notes cell. Identity, definition, soil parent, REPLACE mode, source-label exclusion, zero-count omission and UNGROUNDED/REVIEWED lifecycle are preserved. The freshwater neighbor is byte-identical to the application base. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/25084274/; Exact Valency PMID lookup | supports | The stored PMID identifies a medical decision-making paper, DOI 10.1371/journal.pone.0103287, unrelated to vernal pool soil. |
| E3 | https://doi.org/10.1007/s00248-014-0468-0; Direct DOI resolver status and response body | supports | The stored DOI returned HTTP 404 and DOI Not Found at inspection. This is a current resolution failure, not a claim that no bibliographic variant could exist; no similar DOI is silently substituted. |
| E4 | https://doi.org/10.1111/j.1574-6941.2012.01397.x; Original final PDF pages 1–11; full Methods, Results, Discussion and Conclusion; original Figure 3 visually inspected | supports | Four Ohio field-pool soils were premixed for reconstructed soil–sand–leaf microcosms. At pH 6, nitrate addition versus water control yields detectable acetylene-block headspace N2O on days 30 and 31, with six jars per arm. No between-N-treatment p value, field flux, isotope-resolved nitrate fate or causal microbial mediator is established. |
| E5 | https://doi.org/10.1186/1471-2180-13-78; Original XML metadata, permissions and full Methods only | supports | Companion analysis of the same experiment, not an independent replication. Twelve pH-6 jars were sampled and pooled into one metagenomic library per arm. This report differs in sand texture and pulse/sampling timing from the 2012 paper; those details are not combined into a synthetic protocol. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2422; Complete issue body and OPEN-state readback | supports | Four mismatched citation occurrences span the soil and freshwater records. Only the two soil occurrences are selected for this application. |
| E7 | http://purl.obolibrary.org/obo/ENVO_00001998; Committed ontology slice and prior exact OAK response | supports | ENVO:00001998 is soil, the broader material class. The neighboring pond and containing wetland are not identical to soil. |
| E8 | reviews/structured/20261210T221423Z-vernal-pool-soil-nitrate-audit/review.yaml; Predecessor F1 and exact maintained soil-note repairs | supports | Maintained and regenerated bytes prove both soil citation repairs. The predecessor remains immutable. Both freshwater-neighbor occurrences remain pending under issue 2422. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Six jars per arm contain a premixed four-pool soil sample; this is not four independent field-site replications. The soil–sand–leaf microcosms do not isolate soil from leaf-associated activity.
- Acetylene and imposed anoxia define a potential-denitrification assay. Dissolved N2O was omitted; headspace pressure was uncontrolled; jars were reopened after 16 hours. No isotope tracer or sterilization contrast establishes an exclusive pathway or N source.
- Below detection is not zero. No between-N-treatment p value or absolute rate is asserted; pH effects are excluded, including the discrepant day-31 p values in figure and text.
- The 2013 report uses the same experiment and pooled metagenomic libraries, not independent replication or causal gene evidence. Its sand texture and day-30/about-20-hour timing differ from the 2012 day-29/16-hour protocol; the graph follows 2012 without numeric rate merging.
- Original 2012 main text pages 1–11 and Figure 3 were inspected; final references and supplement were not fully reviewed. Original 2013 metadata, license and full Methods were read; Results and Discussion were not reviewed.
- The licensed 2012 PDF remains private with no upload attempted. Three public Valency responses and the verified CC BY 2.0 original 2013 XML are durable library imports with Drive publication pending, exit 2; none is called shared.
- Before application, ignored-inclusive bounded searches of maintained overlays and review roots returned no direct soil overlay or native review there; this was not an absence claim about every ignored repository directory.
- The neighbor retains two citation mismatches under issue 2422; historical issue 1585 remains open and is not closed by this audit.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- Default whitespace diagnostics flag original terminal empty TSV fields in twelve changed decision rows across the branch; those columns were preserved.
- All 3209 semantic input bytes remain unchanged, so the verified map bundle was retained.
- Working-tree input hashes were captured at base 0485a27446db117fb37e8688b41a1fa8a3cb9939 before the follow-up commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T222525Z-vernal-pool-soil-applied-nitrate
kind: record
repository: CultureBotAI/HabitatMech
title: 'Vernal pool soil: applied nitrate assay and citation repairs'
started_at: '2026-12-10T22:15:31Z'
finished_at: '2026-12-10T22:25:25Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The applied two-edge graph preserves nitrate addition versus water control
  at pH 6 in six-jar soil microcosms, with detectable acetylene-block headspace N2O
  in treated jars and below-detection controls. Both soil notes now cite the inspected
  Ohio experiment. Other maintained cells and generated fields are preserved. Broader
  seasonal-definition support, freshwater-neighbor citations and full publication
  QC remain pending.
source:
  git_revision: 0485a27446db117fb37e8688b41a1fa8a3cb9939
  state: working_tree
  inputs:
  - path: curation/causal_graphs/vernal_pools.yaml
    sha256: 371f60bce8dd3b0ba05a23629cb66ee151b5c5632c3c3b0baf98f78e1a679d7d
    role: context
  - path: curation/decisions.tsv
    sha256: 8709a4d1742576c993257b2241d79970cef2f7fdb8cf69d09e17f364f7c0db39
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: dbda93e610f9d0fd7d063c70d8669e1a986055816234d6562a5688b8d3bbb459
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: c58997a7ac46c90d2406b5ae32575c9e84866af148e6d2a9788a73469516733c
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
  - path: reviews/structured/20261210T221423Z-vernal-pool-soil-nitrate-audit/review.yaml
    sha256: a5b7e6bc189643ff35a29fdf6ae9c1d864b289f37a6c6596e18c3dd546aca0d2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.30027d024a
  path: data/habitats/terrestrial/vernal_pools.yaml
  label: vernal pool wetland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole actual forced canary, all applied nodes and edges, two exact
    note repairs, three append-only histories and generated products.
  selection: Application of the preceding soil scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.30027d024a
  exclusions:
  - target: habitatmech:GOLD.e5e577a249 freshwater vernal pool
    reason: Whole record, source context and historical issue 1585 inspected as neighboring
      context. Current REPLACE defines a pond parent; the old wetland-area-parent
      claim is not repeated as a current defect. Its two citation occurrences and
      aquatic mechanism assessment remain separately pending.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Forced canary, strict target, exact 3209-record reproduction, 181 overlays/196
    graphs, 1096 histories, 37 affected tests, ontology, evidence with unchanged exceptions,
    lint, floor, unchanged semantic inputs, term-request and generated-site checks
    passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 f1b6498694431410cf49e5cb909824c6cf3ec057ba66350e2ee4aa70b522bb34.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 19104248566341e75cbb084148bce365fc0d8d02c0808e4b46cbf37c550d0686.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 7d755c8c94e43d261ec1bcae5a81e00075e0283bc42d7eca2fadc831bf5618ca.
    37 passed in 74.87s (0:01:14)
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 ad22c50b65b6d6e2aa3a725bfd482e71d565b833178e2efbbfe7fdf899b13dbd.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/vernal-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 dfc9d3ed580ecf1fb8dd77d731b4c20f45e2180c286229e8350d710531972532.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 730211a98bc39be51c8e58ff76a86257e8d7dcb621f427bf3d031532dbd2e899.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: Current default check flags original empty terminal fields in decisions.tsv
    row 382; the trusted-base check flags twelve such rows. Other cells are preserved.
    Checks outside that table and a table-only diagnostic with end-of-line blank detection
    disabled pass. No clean default check is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vernal_pools.yaml
  locator: Whole actual canary, maintained overlay, two note cells and three append-only
    histories
  summary: Only causal_graphs and projected curation_history change. Each maintained
    table changes one soil notes cell. Identity, definition, soil parent, REPLACE
    mode, source-label exclusion, zero-count omission and UNGROUNDED/REVIEWED lifecycle
    are preserved. The freshwater neighbor is byte-identical to the application base.
  accessed_at: '2026-12-10T22:25:25Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25084274/
  locator: Exact Valency PMID lookup
  summary: The stored PMID identifies a medical decision-making paper, DOI 10.1371/journal.pone.0103287,
    unrelated to vernal pool soil.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: c832338bba3bb99c4484cac915ff468391eddd24bce34e6f6edffeb888d35985
- evidence_id: E3
  kind: database
  reference: https://doi.org/10.1007/s00248-014-0468-0
  locator: Direct DOI resolver status and response body
  summary: The stored DOI returned HTTP 404 and DOI Not Found at inspection. This
    is a current resolution failure, not a claim that no bibliographic variant could
    exist; no similar DOI is silently substituted.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: 6831547863e16c8e6004a6765a6849518817755829c064e56eba416dec4d17e6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01397.x
  locator: Original final PDF pages 1–11; full Methods, Results, Discussion and Conclusion;
    original Figure 3 visually inspected
  summary: Four Ohio field-pool soils were premixed for reconstructed soil–sand–leaf
    microcosms. At pH 6, nitrate addition versus water control yields detectable acetylene-block
    headspace N2O on days 30 and 31, with six jars per arm. No between-N-treatment
    p value, field flux, isotope-resolved nitrate fate or causal microbial mediator
    is established.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: f325783dea9a53006aa9c47178f040f801483626b951b112213a04ebd1c394b8
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1186/1471-2180-13-78
  locator: Original XML metadata, permissions and full Methods only
  summary: Companion analysis of the same experiment, not an independent replication.
    Twelve pH-6 jars were sampled and pooled into one metagenomic library per arm.
    This report differs in sand texture and pulse/sampling timing from the 2012 paper;
    those details are not combined into a synthetic protocol.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: c33f2ad6b7e2c58765d1f21da71e9ef0769dfade58cd54e5505544278d858137
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2422
  locator: Complete issue body and OPEN-state readback
  summary: Four mismatched citation occurrences span the soil and freshwater records.
    Only the two soil occurrences are selected for this application.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
- evidence_id: E7
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00001998
  locator: Committed ontology slice and prior exact OAK response
  summary: ENVO:00001998 is soil, the broader material class. The neighboring pond
    and containing wetland are not identical to soil.
  accessed_at: '2026-12-10T22:14:23Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
- evidence_id: E8
  kind: prior_review
  reference: reviews/structured/20261210T221423Z-vernal-pool-soil-nitrate-audit/review.yaml
  locator: Predecessor F1 and exact maintained soil-note repairs
  summary: Maintained and regenerated bytes prove both soil citation repairs. The
    predecessor remains immutable. Both freshwater-neighbor occurrences remain pending
    under issue 2422.
  accessed_at: '2026-12-10T22:25:25Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil versus seasonal water body
  outcome: supported
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E4
  - E7
  summary: Retain soil identity, source mint, exact synonym, soil parent, REPLACE
    mode, source-label exclusion and zero-count omission. No host or triad value supplies
    identity.
- assessment_id: A2
  area: evidence
  topic: Exact citation-note replacement
  outcome: supported
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: Both soil citation notes now identify the inspected Ohio vernal-pool experiment.
    All other cells and the freshwater neighbor are preserved. The source does not
    establish every calendar clause of the current definition.
- assessment_id: A3
  area: graph
  topic: Nitrate intervention and acetylene-block endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E4
  - E5
  summary: One habitat-to-assay context edge and one observed treatment-response edge
    preserve pH 6, six jars per arm and below-detection controls. Figure p values
    compare pH within nitrate groups, not N treatments. No exclusive soil-community
    mediator, net field flux or quantitative effect size is inferred.
- assessment_id: A4
  area: completeness
  topic: Seasonal definition and broader mechanisms
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E4
  summary: The Ohio study confirms vernal-pool soil context but does not validate
    a globally fixed winter-spring inundation and summer-autumn desiccation calendar.
    Seasonal and regional definition breadth, natural field fluxes and other pathways
    remain unreviewed or unresolved; the assay does not close them.
findings:
- finding_id: F1
  issue_key: gold-30027d024a-unrelated-unresolved-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Both soil notes carry an unrelated PMID and unresolved DOI
  description: The decision and definition notes cite a medical decision-making paper
    and a DOI that currently returns 404. Their generated projections do not supply
    valid habitat evidence.
  target_ids:
  - habitatmech:GOLD.30027d024a
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: An unrelated publication and currently unresolved DOI do not
    support the habitat claim.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2422
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T221423Z-vernal-pool-soil-nitrate-audit
    finding_id: F1
  disposition_reason: Both maintained soil notes and generated products cite the inspected
    source. The soil-specific finding is locally resolved; issue 2422 stays open for
    the separate freshwater notes and publication prerequisites.
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Six jars per arm contain a premixed four-pool soil sample; this is not four independent
  field-site replications. The soil–sand–leaf microcosms do not isolate soil from
  leaf-associated activity.
- Acetylene and imposed anoxia define a potential-denitrification assay. Dissolved
  N2O was omitted; headspace pressure was uncontrolled; jars were reopened after 16
  hours. No isotope tracer or sterilization contrast establishes an exclusive pathway
  or N source.
- Below detection is not zero. No between-N-treatment p value or absolute rate is
  asserted; pH effects are excluded, including the discrepant day-31 p values in figure
  and text.
- The 2013 report uses the same experiment and pooled metagenomic libraries, not independent
  replication or causal gene evidence. Its sand texture and day-30/about-20-hour timing
  differ from the 2012 day-29/16-hour protocol; the graph follows 2012 without numeric
  rate merging.
- Original 2012 main text pages 1–11 and Figure 3 were inspected; final references
  and supplement were not fully reviewed. Original 2013 metadata, license and full
  Methods were read; Results and Discussion were not reviewed.
- The licensed 2012 PDF remains private with no upload attempted. Three public Valency
  responses and the verified CC BY 2.0 original 2013 XML are durable library imports
  with Drive publication pending, exit 2; none is called shared.
- Before application, ignored-inclusive bounded searches of maintained overlays and
  review roots returned no direct soil overlay or native review there; this was not
  an absence claim about every ignored repository directory.
- The neighbor retains two citation mismatches under issue 2422; historical issue
  1585 remains open and is not closed by this audit.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- Default whitespace diagnostics flag original terminal empty TSV fields in twelve
  changed decision rows across the branch; those columns were preserved.
- All 3209 semantic input bytes remain unchanged, so the verified map bundle was retained.
- Working-tree input hashes were captured at base 0485a27446db117fb37e8688b41a1fa8a3cb9939
  before the follow-up commit.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2422
- https://github.com/CultureBotAI/HabitatMech/issues/1585
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T221423Z-vernal-pool-soil-nitrate-audit
  relationship: Applies the scoped soil graph and locally resolves both soil-note
    occurrences of F1
```
