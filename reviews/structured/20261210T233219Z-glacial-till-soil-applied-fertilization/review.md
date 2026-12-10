# Glacial-till soil: applied field-fertilization graph and evidence repairs

- Review: 20261210T233219Z-glacial-till-soil-applied-fertilization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T23:23:32Z
- Finished UTC: 2026-12-10T23:32:19Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The applied two-edge graph records field-experiment context and a combined fertilizer treatment inducing a one-year bacterial compositional shift. Both selected notes cite inspected Puca studies and omit the false wind-speed identifier. Mixture, sequencing, site continuity and mediation limitations are explicit. Broader mechanisms, molecular mediators and full publication QC remain incomplete.

## Scope And Provenance

Whole actual forced canary, every applied node and edge, two exact notes cells, three append-only histories and generated products.

Selection: Application of the preceding glacial-till soil scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e50d5d061265f2a8be5243be963d026670b1c324.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2629126433 | data/habitats/terrestrial/glacial_till.yaml | generated | glacial till soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.2629126433 | Forced canary, strict target, exact 3209-record reproduction, 184 overlays/199 graphs, 1107 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, unchanged semantic inputs, term-request and generated-site checks passed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.2629126433 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| overlays | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 bf516aef71f34fb2a7d56b025f139dda05d6aa1d7bbe148059229d2f29744146. |
| history | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 f430c50962a2242fd1bf340e3669e4bc02965e46b5112808e2af64d731c1eca5. |
| affected-tests | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 fa7a3656143d67f389784d0220856818677fb5e178ee46becf3202256f58a21f. 37 passed in 98.60s (0:01:38) |
| lint | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 073a6319a3812784b29d8d96ec8bc98e7c74ffdd43d76ad74bb14f5a5842c1cb. |
| evidence | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 b011bca987f7920834967002c945daf8a08ff85a994a1bb95e52884245cfd4f1. |
| generated-site | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 d132f53f8c5323cf012c418c5dec25e1abff26b670f828fab7bda3c3e30a0368. |
| term-requests | passed | True | habitatmech:GOLD.2629126433 | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard whitespace diagnostics | failed | True | habitatmech:GOLD.2629126433 | Current default check flags original empty terminal fields in decisions.tsv row 331; the trusted-base check flags sixteen such rows. Exact cell checks preserve those columns. Diagnostics outside that table and a table-only diagnostic with end-of-line blank detection disabled pass. No clean default check is claimed. |

## Scientific And Domain Assessments

### Till-derived soil versus parent material and glacier

identity: supported. Targets: habitatmech:GOLD.2629126433.

Retain the soil mint, definition, one till-derived-soil synonym, broader soil parent, ADD mode, source-label exclusion and zero-count omission. The separate 153 biosamples do not replace the source inventory’s assertion count. The glacier, raw till material and a wind-speed quality are not the soil identity.

### Two corrections within each selected notes cell

evidence: supported. Targets: habitatmech:GOLD.2629126433.

Both selected notes identify the inspected Schmidt site-context and Knelman field studies and omit the false ENVO:01001362 parenthetical. All other table cells and generated records are preserved. The correct soil parent is unchanged; no substitute raw-material identifier was invented.

### Randomized combined-fertilizer response

graph: supported. Targets: habitatmech:GOLD.2629126433.

One habitat-to-experiment context edge and one combined-fertilizer-to-compositional-shift edge preserve field randomization, four plots per arm, depth and one-year sampling. Evidence for the treatment contrast is separate from evidence for till context.

### Community composition versus mechanisms and long-term development

completeness: unknown. Targets: habitatmech:GOLD.2629126433.

The selected treatment does not isolate N from P, potassium or indirect plant effects. No absolute bacterial growth, nitrogen fixation, phosphatase pathway or universal 85-year acceleration is inferred. Broader till-soil mechanisms and protein mediators remain unreviewed.

## Findings

### F1: Both glacial-till soil notes cite unrelated publications

major / resolved / confirmed; issue key: gold-2629126433-unrelated-citation-notes.

The stored PMID and DOI identify separate focal-adhesion and methane-seep studies, neither matching the claimed habitat.

Disposition: Both maintained glacial-till soil notes and generated products cite inspected matching studies and omit the false wind-speed identifier. This target-specific finding is locally resolved; issue 2441 remains open for publication prerequisites.

### F2: Both notes misidentify atmospheric wind speed as glacial till

major / resolved / confirmed; issue key: gold-2629126433-wind-speed-as-till-note.

The prose parenthetical ENVO:01001362 denotes atmospheric wind speed. Remove that incorrect identifier without replacing the correct soil parent or inventing a material grounding.

Disposition: Both maintained glacial-till soil notes and generated products cite inspected matching studies and omit the false wind-speed identifier. This target-specific finding is locally resolved; issue 2441 remains open for publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacial_till.yaml; Whole actual canary, maintained overlay, two notes cells and three append-only histories | supports | Only causal_graphs and projected curation_history change. Each maintained table changes one selected notes cell, replacing unrelated literature and removing the false wind-speed identifier. Definition, minted identity, one synonym, soil parent, ADD mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle are preserved. Separate exact-path 153 biosamples remain distinct from counted assertions. Every other generated habitat record, including sub-biocrust soil and the boreal horizons, is unchanged. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26283369/; Previously inspected exact public Valency response, reused without changing its bytes | supports | The stored PMID identifies a talin/focal-adhesion paper, DOI 10.1073/pnas.1512025112. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26394007/; Previously inspected exact public Valency response, reused without changing its bytes | supports | The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS study with PMID 26394007. Neither stored publication establishes till-derived soil. |
| E4 | https://doi.org/10.1371/journal.pone.0102609; Complete main text and captions read through the preserved primary-page extraction; original PDF identity/license checked; original Figure 1 and Table 1 visually inspected | supports | Knelman et al. randomized sixteen 1 m2 field plots among N, P, NP and water controls, four plots per arm. In initially bare, approximately three-year-old Puca forefield soils, paired pre/post bacterial compositional shifts differed between NP and water treatments after one year (Tukey HSD P=0.037). The selected outcome is weighted-UniFrac change, not absolute growth or a biochemical pathway. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2441; Updated complete issue body and exact OPEN-state readback | supports | Issue 2441 now includes both unrelated literature citations and the incorrect atmospheric-wind-speed identifier in the two glacial-till notes. Sub-biocrust repairs are committed locally; publication and boreal-horizon work remain pending. |
| E6 | http://purl.obolibrary.org/obo/ENVO_01001362; Exact OAK labels and committed ontology slice | supports | ENVO:00001998 is soil; ENVO:01001362 is atmospheric wind speed. The latter appears falsely labeled as glacial till in prose, not in the record’s actual broader-parent list. |
| E7 | https://doi.org/10.1098/rspb.2008.0808; Bibliographic/rights header and Methods 2a–b site context only, read from the preserved primary PMC extraction | supports | Schmidt et al. explicitly describe soils inside the Puca Little Ice Age boundary as undeveloped glacial till. The 2014 field study cites this earlier source for site details. Site continuity supports the till-derived context; it does not establish identical plots or sampling years, and this context source is not used to prove the fertilizer response. |
| E8 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001362; Live public OLS JSON; exact obo_id, label, description and obsolescence status inspected | supports | The current term is atmospheric wind speed, defined as the speed of an atmospheric wind, and is_obsolete is false. This agrees with the committed slice and OAK lookup. |
| E9 | reviews/structured/20261210T232158Z-glacial-till-soil-fertilization-audit/review.yaml; Predecessor F1/F2 and exact maintained notes repairs | supports | Maintained and regenerated bytes prove both selected citation-note replacements and removal of the false wind-speed identifier. The predecessor remains immutable. Issue 2441 stays open for publication prerequisites; six boreal-horizon notes remain with issues 2424 and 2399. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The Puca field experiment has four randomized 1 m2 plots per arm, with two 0–5 cm samples combined into one sample per plot. The NP dose is 5.25 g N/m2 as NH4NO3 plus 0.5 g P/m2 as KH2PO4. The graph describes the whole mixture, including potassium, rather than an isolated nutrient mechanism.
- Treatment contrasts were rarefied to 407 sequences; comparisons with older reference soils used 71. The reported Tukey HSD P=0.037 supports the selected treatment-related compositional shift. No exact effect size is assigned. PERMANOVA comparisons were uncorrected, and non-significance against 85-year soils does not establish equivalence or a maturation rate.
- Sparse vegetation appeared in NP plots after treatment. Sampling away from those plants does not experimentally exclude plant mediation; no exclusively direct microbial effect is claimed. Taxon relative abundance is not absolute growth, and unmeasured N-fixation or phosphatase pathways are excluded.
- The 2014 main text and figure captions were read; original Figure 1 and Table 1 were visually inspected. Supplementary tables and raw sequences were not acquired or reanalyzed.
- Only the 2008 source’s bibliographic/rights header and site/sampling Methods 2a–b were inspected. That source supports site context, not a new causal mechanism. It remains private under its Royal Society copyright notice; transferable redistribution rights were not established and no upload was attempted.
- Before saving the first audit, ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy review roots found context mentions and a review of a different freshwater-glacier record, but no direct target overlay or review there. That bounded pre-application result is not a present-day or repository-wide absence claim.
- The misleading identifier appears in notes only. Its removal does not change a structured grounding or parent. No substitute glacial-material ontology identifier is assigned.
- Goransson et al. 2011, DOI 10.1016/j.soilbio.2011.03.006, was inspected only at abstract/metadata level and is not selected for this graph.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- The selected 2014 CC BY PDF and exact public Valency, OAK and OLS responses are now verified durable library imports with Drive publication pending, exit 2. The 2008 copyrighted context extraction remains private; no PDF acquisition or upload is claimed.
- Default whitespace diagnostics flag original terminal empty TSV fields in sixteen changed decision rows across the branch; those columns were preserved.
- All 3209 semantic input bytes remain unchanged, so the verified map bundle was retained.
- Working-tree input hashes were captured at base e50d5d061265f2a8be5243be963d026670b1c324 before the follow-up commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T233219Z-glacial-till-soil-applied-fertilization
kind: record
repository: CultureBotAI/HabitatMech
title: 'Glacial-till soil: applied field-fertilization graph and evidence repairs'
started_at: '2026-12-10T23:23:32Z'
finished_at: '2026-12-10T23:32:19Z'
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
summary: The applied two-edge graph records field-experiment context and a combined
  fertilizer treatment inducing a one-year bacterial compositional shift. Both selected
  notes cite inspected Puca studies and omit the false wind-speed identifier. Mixture,
  sequencing, site continuity and mediation limitations are explicit. Broader mechanisms,
  molecular mediators and full publication QC remain incomplete.
source:
  git_revision: e50d5d061265f2a8be5243be963d026670b1c324
  state: working_tree
  inputs:
  - path: curation/causal_graphs/glacial_till.yaml
    sha256: e23dca3856dd5a2ef69cb8b39f499db9b80d83a63846edc283a09aed1967c9ed
    role: context
  - path: curation/decisions.tsv
    sha256: 1bfef2b2774f3b8b93cf03ca48256cc89013c596b57561257b2bf36b687879f7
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
    sha256: bd620f9ae415346294eed46b86c15390e4271225f10fb32dfac54eafeeacb09b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/glacial_till.yaml
    sha256: fb45d9eb469279f248c66c165c5f07b5f8754930304b9fc68e917a2d132668d9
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
  - path: history/other/glacial_till_soil/2026-12-10T232335Z-codex-gpt-6-c1b4e2.yaml
    sha256: 33b50495fa31e999628047d1d6954fb4cf7146cbc5743cbcdfebf2e4f55ddd31
    role: context
  - path: history/other/glacial_till_soil/2026-12-10T232336Z-codex-gpt-6-471800.yaml
    sha256: aacf428971d993071d9f814e6871c0f90940961c4f5b39f0fdb72b0f8892c783
    role: context
  - path: history/other/glacial_till_soil/2026-12-10T232338Z-codex-gpt-6-9de6ea.yaml
    sha256: e64ec8933055f666b0ec3aae72aea52e5f1e0d32e5e4e568f69345095ce37ebb
    role: context
  - path: reviews/structured/20261210T232158Z-glacial-till-soil-fertilization-audit/review.yaml
    sha256: 24092a2c7c3f603d8d8e396859568ab22d27d93bc38e68d0ddb6e8b3a60171c2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.2629126433
  path: data/habitats/terrestrial/glacial_till.yaml
  label: glacial till soil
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
    path: curation/causal_graphs/glacial_till.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole actual forced canary, every applied node and edge, two exact
    notes cells, three append-only histories and generated products.
  selection: Application of the preceding glacial-till soil scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2629126433
  exclusions:
  - target: Sub-biocrust soil GOLD.10fdf7ff5a and boreal C/O/E horizon records
    reason: Sub-biocrust corrections are already committed locally. The six boreal-horizon
      citation notes remain under issues 2424 and 2399; those records receive no new
      scientific assessment here.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Forced canary, strict target, exact 3209-record reproduction, 184 overlays/199
    graphs, 1107 histories, 37 affected tests, ontology, evidence with unchanged exceptions,
    lint, floor, unchanged semantic inputs, term-request and generated-site checks
    passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 bf516aef71f34fb2a7d56b025f139dda05d6aa1d7bbe148059229d2f29744146.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 f430c50962a2242fd1bf340e3669e4bc02965e46b5112808e2af64d731c1eca5.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 fa7a3656143d67f389784d0220856818677fb5e178ee46becf3202256f58a21f.
    37 passed in 98.60s (0:01:38)
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 073a6319a3812784b29d8d96ec8bc98e7c74ffdd43d76ad74bb14f5a5842c1cb.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/till-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 b011bca987f7920834967002c945daf8a08ff85a994a1bb95e52884245cfd4f1.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 d132f53f8c5323cf012c418c5dec25e1abff26b670f828fab7bda3c3e30a0368.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: Current default check flags original empty terminal fields in decisions.tsv
    row 331; the trusted-base check flags sixteen such rows. Exact cell checks preserve
    those columns. Diagnostics outside that table and a table-only diagnostic with
    end-of-line blank detection disabled pass. No clean default check is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacial_till.yaml
  locator: Whole actual canary, maintained overlay, two notes cells and three append-only
    histories
  summary: Only causal_graphs and projected curation_history change. Each maintained
    table changes one selected notes cell, replacing unrelated literature and removing
    the false wind-speed identifier. Definition, minted identity, one synonym, soil
    parent, ADD mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle are preserved.
    Separate exact-path 153 biosamples remain distinct from counted assertions. Every
    other generated habitat record, including sub-biocrust soil and the boreal horizons,
    is unchanged.
  accessed_at: '2026-12-10T23:32:19Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26283369/
  locator: Previously inspected exact public Valency response, reused without changing
    its bytes
  summary: The stored PMID identifies a talin/focal-adhesion paper, DOI 10.1073/pnas.1512025112.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: b4596b7d011d7651d40d3817fe6d03192a37f7f696e577c5679bda27107eeb6c
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26394007/
  locator: Previously inspected exact public Valency response, reused without changing
    its bytes
  summary: The stored DOI 10.1038/ismej.2015.145 identifies a methane-seep transcription/FISH-NanoSIMS
    study with PMID 26394007. Neither stored publication establishes till-derived
    soil.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: ed12c43418bcd032bc996e9ff8e791322a0d67cde9f924a95670eee3be68cffc
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0102609
  locator: Complete main text and captions read through the preserved primary-page
    extraction; original PDF identity/license checked; original Figure 1 and Table
    1 visually inspected
  summary: Knelman et al. randomized sixteen 1 m2 field plots among N, P, NP and water
    controls, four plots per arm. In initially bare, approximately three-year-old
    Puca forefield soils, paired pre/post bacterial compositional shifts differed
    between NP and water treatments after one year (Tukey HSD P=0.037). The selected
    outcome is weighted-UniFrac change, not absolute growth or a biochemical pathway.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: c92fe39dbd29d52d5c840039d1330c2a08f44cd47a3235d7724f1b862c60395d
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2441
  locator: Updated complete issue body and exact OPEN-state readback
  summary: Issue 2441 now includes both unrelated literature citations and the incorrect
    atmospheric-wind-speed identifier in the two glacial-till notes. Sub-biocrust
    repairs are committed locally; publication and boreal-horizon work remain pending.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_01001362
  locator: Exact OAK labels and committed ontology slice
  summary: ENVO:00001998 is soil; ENVO:01001362 is atmospheric wind speed. The latter
    appears falsely labeled as glacial till in prose, not in the record’s actual broader-parent
    list.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: cf4baeae144d7e219809e1609eb8c905651082dc11df4da2501fb8dbfe36bb2c
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1098/rspb.2008.0808
  locator: Bibliographic/rights header and Methods 2a–b site context only, read from
    the preserved primary PMC extraction
  summary: Schmidt et al. explicitly describe soils inside the Puca Little Ice Age
    boundary as undeveloped glacial till. The 2014 field study cites this earlier
    source for site details. Site continuity supports the till-derived context; it
    does not establish identical plots or sampling years, and this context source
    is not used to prove the fertilizer response.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: 7478f4bf394f0ad343baa77078905d4d190db3edcad50f0fbd035c542198baac
- evidence_id: E8
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001362
  locator: Live public OLS JSON; exact obo_id, label, description and obsolescence
    status inspected
  summary: The current term is atmospheric wind speed, defined as the speed of an
    atmospheric wind, and is_obsolete is false. This agrees with the committed slice
    and OAK lookup.
  accessed_at: '2026-12-10T23:21:58Z'
  support: supports
  snapshot_sha256: 09a3306bc4c5d16fce3e24dd937d70d88618118febcc32d153856bde406e7f0a
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261210T232158Z-glacial-till-soil-fertilization-audit/review.yaml
  locator: Predecessor F1/F2 and exact maintained notes repairs
  summary: Maintained and regenerated bytes prove both selected citation-note replacements
    and removal of the false wind-speed identifier. The predecessor remains immutable.
    Issue 2441 stays open for publication prerequisites; six boreal-horizon notes
    remain with issues 2424 and 2399.
  accessed_at: '2026-12-10T23:32:19Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Till-derived soil versus parent material and glacier
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  summary: Retain the soil mint, definition, one till-derived-soil synonym, broader
    soil parent, ADD mode, source-label exclusion and zero-count omission. The separate
    153 biosamples do not replace the source inventory’s assertion count. The glacier,
    raw till material and a wind-speed quality are not the soil identity.
- assessment_id: A2
  area: evidence
  topic: Two corrections within each selected notes cell
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  summary: Both selected notes identify the inspected Schmidt site-context and Knelman
    field studies and omit the false ENVO:01001362 parenthetical. All other table
    cells and generated records are preserved. The correct soil parent is unchanged;
    no substitute raw-material identifier was invented.
- assessment_id: A3
  area: graph
  topic: Randomized combined-fertilizer response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E4
  - E7
  summary: One habitat-to-experiment context edge and one combined-fertilizer-to-compositional-shift
    edge preserve field randomization, four plots per arm, depth and one-year sampling.
    Evidence for the treatment contrast is separate from evidence for till context.
- assessment_id: A4
  area: completeness
  topic: Community composition versus mechanisms and long-term development
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E4
  - E7
  summary: The selected treatment does not isolate N from P, potassium or indirect
    plant effects. No absolute bacterial growth, nitrogen fixation, phosphatase pathway
    or universal 85-year acceleration is inferred. Broader till-soil mechanisms and
    protein mediators remain unreviewed.
findings:
- category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.2629126433
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact glacial-till soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact glacial-till soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence and correct identifier labels'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2441
  finding_id: F1
  issue_key: gold-2629126433-unrelated-citation-notes
  title: Both glacial-till soil notes cite unrelated publications
  description: The stored PMID and DOI identify separate focal-adhesion and methane-seep
    studies, neither matching the claimed habitat.
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E9
  normalization_reason: Exact publication identity was verified; the pair is unrelated
    to the habitat.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T232158Z-glacial-till-soil-fertilization-audit
    finding_id: F1
  disposition_reason: Both maintained glacial-till soil notes and generated products
    cite inspected matching studies and omit the false wind-speed identifier. This
    target-specific finding is locally resolved; issue 2441 remains open for publication
    prerequisites.
- category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.2629126433
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact glacial-till soil item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact glacial-till soil definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence and correct identifier labels'
  native_severity: major
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2441
  finding_id: F2
  issue_key: gold-2629126433-wind-speed-as-till-note
  title: Both notes misidentify atmospheric wind speed as glacial till
  description: The prose parenthetical ENVO:01001362 denotes atmospheric wind speed.
    Remove that incorrect identifier without replacing the correct soil parent or
    inventing a material grounding.
  evidence_ids:
  - E1
  - E5
  - E6
  - E8
  - E9
  normalization_reason: Committed, cached and live ontology evidence agree on the
    label mismatch.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T232158Z-glacial-till-soil-fertilization-audit
    finding_id: F2
  disposition_reason: Both maintained glacial-till soil notes and generated products
    cite inspected matching studies and omit the false wind-speed identifier. This
    target-specific finding is locally resolved; issue 2441 remains open for publication
    prerequisites.
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- The Puca field experiment has four randomized 1 m2 plots per arm, with two 0–5 cm
  samples combined into one sample per plot. The NP dose is 5.25 g N/m2 as NH4NO3
  plus 0.5 g P/m2 as KH2PO4. The graph describes the whole mixture, including potassium,
  rather than an isolated nutrient mechanism.
- Treatment contrasts were rarefied to 407 sequences; comparisons with older reference
  soils used 71. The reported Tukey HSD P=0.037 supports the selected treatment-related
  compositional shift. No exact effect size is assigned. PERMANOVA comparisons were
  uncorrected, and non-significance against 85-year soils does not establish equivalence
  or a maturation rate.
- Sparse vegetation appeared in NP plots after treatment. Sampling away from those
  plants does not experimentally exclude plant mediation; no exclusively direct microbial
  effect is claimed. Taxon relative abundance is not absolute growth, and unmeasured
  N-fixation or phosphatase pathways are excluded.
- The 2014 main text and figure captions were read; original Figure 1 and Table 1
  were visually inspected. Supplementary tables and raw sequences were not acquired
  or reanalyzed.
- Only the 2008 source’s bibliographic/rights header and site/sampling Methods 2a–b
  were inspected. That source supports site context, not a new causal mechanism. It
  remains private under its Royal Society copyright notice; transferable redistribution
  rights were not established and no upload was attempted.
- Before saving the first audit, ignored-inclusive exact ID/label/slug searches in
  maintained overlays and native/legacy review roots found context mentions and a
  review of a different freshwater-glacier record, but no direct target overlay or
  review there. That bounded pre-application result is not a present-day or repository-wide
  absence claim.
- The misleading identifier appears in notes only. Its removal does not change a structured
  grounding or parent. No substitute glacial-material ontology identifier is assigned.
- Goransson et al. 2011, DOI 10.1016/j.soilbio.2011.03.006, was inspected only at
  abstract/metadata level and is not selected for this graph.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- The selected 2014 CC BY PDF and exact public Valency, OAK and OLS responses are
  now verified durable library imports with Drive publication pending, exit 2. The
  2008 copyrighted context extraction remains private; no PDF acquisition or upload
  is claimed.
- Default whitespace diagnostics flag original terminal empty TSV fields in sixteen
  changed decision rows across the branch; those columns were preserved.
- All 3209 semantic input bytes remain unchanged, so the verified map bundle was retained.
- Working-tree input hashes were captured at base e50d5d061265f2a8be5243be963d026670b1c324
  before the follow-up commit.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2441
- https://github.com/CultureBotAI/HabitatMech/issues/2424
- https://github.com/CultureBotAI/HabitatMech/issues/2399
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T232158Z-glacial-till-soil-fertilization-audit
  relationship: Applies the scoped field-fertilization graph and locally resolves
    both selected notes occurrences of F1 and F2
```
