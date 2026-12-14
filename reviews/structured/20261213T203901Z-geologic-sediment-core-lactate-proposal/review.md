# Terrestrial sediment core: source citations, material definition and isolate response

- Review: 20261213T203901Z-geologic-sediment-core-lactate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T20:20:32Z
- Finished UTC: 2026-12-13T20:39:01.640987Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current source notes pair identifiers for different papers and its definition unnecessarily requires preserved redox/diagenetic gradients. A private proposal corrects these inputs and adds the lactate-dependent Fe(II) response of an explicitly core-derived Pelosinus isolate. The source-linked Ugandan ancient-DNA samples and the separate Oak Ridge experiment remain distinct.

## Scope And Provenance

One terrestrial geologic sediment-core owner, source identity, definition and a bounded isolate experiment.

Selection: habitatmech:GOLD.04bff31353 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04bff31353 | data/habitats/terrestrial/sediment_core.yaml | generated | terrestrial geologic sediment core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.04bff31353 | Actual native focused validation; log SHA256 d9ed18a2f7a14774d3a786412659c894d008e9328d534847bb215fa554101642. |
| overlay | passed | True | habitatmech:GOLD.04bff31353 | Actual native focused validation; log SHA256 155caa2c75bbd68ec29c760c1cb26a86951ac06c418a207bcec9e7033dd8c851. |
| projection-strict | passed | True | habitatmech:GOLD.04bff31353 | Actual native focused validation; log SHA256 8a69256b17ddc11895fc9655e9f176a06e6717bd3803081e043269bc073cc80b. |
| Whole-corpus projection isolation | passed | True | habitatmech:GOLD.04bff31353 | Only this complete concept changes; all 3217 others are unchanged. Identity, source counts, sediment parent, category and lifecycle status are preserved. |
| Applied acceptance | unavailable | True | habitatmech:GOLD.04bff31353 | The active full QC covers the preceding committed batch. This private proposal still requires actual events/history, forced canary, regeneration and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.04bff31353 | The existing sediment genus and label were checked in the frozen ontology slice; no new taxon or protein instance is added. Fresh applied-product acceptance remains required. |

## Scientific And Domain Assessments

### Recovered core material and definition scope

identity: concern. Targets: habitatmech:GOLD.04bff31353.

Retain cylindrical recovered sediment identity, but remove the universal biological-gradient condition. The core is not a sampling procedure or the whole geological environment.

### Sediment genus and lifecycle

grounding: supported. Targets: habitatmech:GOLD.04bff31353.

Retain ENVO:00002007, source-label exclusion, category and UNGROUNDED/REVIEWED status. No identity merge or broader-parent edit is needed.

### Citation mismatch and exact source membership

provenance: concern. Targets: habitatmech:GOLD.04bff31353.

Correct the paired publication identifiers in both active input rows. Preserve separate source-count units and distinguish actual GOLD membership from the separate experimental example.

### Lactate-dependent Fe(II) accumulation

graph: supported. Targets: habitatmech:GOLD.04bff31353.

The tested lactate contrast has no-lactate and cell-free comparators. The measured endpoint is aqueous Fe(II), with nonzero backgrounds and incomplete Fe(III)-NTA reduction. No field or exclusive molecular mechanism is inferred.

### Private proposal and bounded mechanism coverage

completeness: concern. Targets: habitatmech:GOLD.04bff31353.

The maintained record remains graphless until accepted application. Local sources are usable despite failed shared-library registration. This review is not exhaustive ecological or protein coverage.

## Findings

### F1: Source notes pair identifiers for different papers

major / open / confirmed; issue key: geologic-sediment-core-citation-mismatch.

Replace the mismatched pair in both active input notes with accurately scoped evidence.

### F2: Definition imposes an unsupported universal gradient condition

major / open / confirmed; issue key: geologic-sediment-core-gradient-definition.

Define the recovered sediment material without requiring preservation of redox and diagenetic gradients.

### F3: A supported core-isolate response is absent

minor / open / confirmed; issue key: geologic-sediment-core-causal-graph-gap.

Add the reviewed lactate/Fe(II) assay with explicit isolate and source boundaries.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and two exact input-row corrections after preceding-batch acceptance.

- Wait for terminal audit and acceptance of the corrected fixed53 QC; refresh all source pins and native finding heads.
- Apply only the exact decision/definition row replacements and reviewed overlay; preserve every unrelated input row, source count, parent, category and lifecycle status.
- Keep the core-isolate provenance, actual no-lactate/cell-free comparators, nonzero backgrounds, aqueous endpoint and distinction from the Ugandan source study.
- Append one real ADD_CAUSAL_GRAPH event and three actual native histories: overlay CREATE, decision EDIT and definition EDIT.
- Validate, preview seed, force and fully read the target canary, regenerate corpus/site, inspect complete diffs and pass reproduction, ontology-label checks and fresh full QC.
- Save an applied scientific follow-up before resolving F1-F3. Preserve the failed library outcomes and all residual experimental limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment_core.yaml; Complete maintained record | supports | UNGROUNDED/REVIEWED terrestrial sediment-core material; ENVO sediment parent; no graph or positive aggregate assertion count. Definition requires preserved redox/diagenetic gradients. |
| E2 | .temp/soil-causal-20261210/geologic-sediment-core-private/exact-context.json; Decision row142, definition row389, source-label exclusion row174, PATHS1286, GOLD path1612 and hidden/ignored-inclusive native-tree search | supports | Exact owner/path5919, true sediment genus, preserved ambiguous-label exclusion. Separate frozen BioSample count44 and one-sample triad context are not additive units. |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Cached exact PMID27002060 and DOI10.1038/nmicrobiol.2016.35 metadata query | supports | The paired identifiers resolve to different publications: Salix transcriptomics DOI10.1104/pp.16.00090 and marine Bathyarchaeota acetogenesis PMID27572832. Both metadata records were read; their full papers were not reviewed for this target. |
| E4 | .temp/soil-causal-20261210/geologic-sediment-core-gold-selection-reading.json; All selected 44 BioSamples, 44 linked projects and one study in the validated GOLD daily export | supports | Gs0154275 names Mubwindi Swamp ancient-DNA reconstruction; all selected projects link PRJNA573108. These are sequenced subsamples, not 44 independent cores. Exact source path and one-to-one metadata links were checked. |
| E5 | https://doi.org/10.3389/fevo.2020.00218; Core Collection Logging and Processing; site context; Data Availability | supports | Dommain2020 collected seven cylindrical cores from Mubwindi Swamp and sequenced section subsamples. PRJNA573108 matches the selected GOLD projects. Observational DNA/community results are not used as causal evidence. |
| E6 | https://doi.org/10.3389/fmicb.2018.01689; JATS sec3-sec6 and sec17; Figure3 caption and complete original image | supports | Ray2018 explicitly recovered Oak Ridge sediment cores and purified strainUFO1. With 10mM Fe(III)-NTA, lactate-amended cultures accumulated aqueous Fe(II) over seven days; no-lactate and cell-free controls did not. Nonzero starting backgrounds are visible. Means and SD describe triplicate cultures. |
| E7 | .temp/soil-causal-20261210/geologic-sediment-core-ray2018-source-reading.json; Bounded source reading, habitat match, comparator and rejected inferences | supports | The experiment concerns a purified core-derived isolate, not the source-linked Ugandan samples. No aquifer saturation, current formal species status, protein mediator, field rate or respiratory-growth mechanism is claimed. Conflicting nitrate/ferrihydrite wording is excluded. |
| E8 | .temp/soil-causal-20261210/core-pelosinus-ray2018-registration-followup.json; Both registration terminal receipts and preserved source validation | supports | The JATS original and Figure3 are valid CC-BY sources. Both library registration attempts returned exit1 with generic failure; neither durable import nor publication was verified. This follow-up supersedes the earlier unobserved-status wording. |
| E9 | .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-proof.json; Native focused checks, exact two-row edits and whole-corpus comparison | supports | One three-node/two-edge graph and exact decision/definition repairs affect only this owner. No maintained application, actual events/history or canonical save has occurred. |
| E10 | .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-reading.json; Complete candidate, projection, diff and focused-log reading | supports | No unsupported status promotion, field parameter, taxon instance or new parent is introduced. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent peer review or exhaustive mechanism coverage.
- The selected graph concerns purified UFO1, not intact sediment cores or the native community. Water-table saturation and identity with a particular GOLD member are not established.
- Triplicate cultures are reported, but independent preculture replication, raw measurements and a statistical effect test were not audited. No assay temperature is inferred from routine cultivation.
- The source uses a proposed species name in quotation marks; no active taxon or protein identifier is added. Conflicting nitrate/ferrihydrite statements and predicted molecular mediators are excluded.
- Mubwindi source linkage is supported by the exact project accession and metadata; raw reads and all supplements were not audited. Sequenced subsamples, cores and frozen aggregate counts remain distinct.
- The two old citation identities were checked through metadata, not full-paper review. Wildung2004 remains a promising inaccessible full-text lead; no graph was selected from its abstract.
- The CC-BY JATS and figure are validated locally. Both registration attempts failed without verified durable import or publication. No retry or change to user-designated local-only material.
- Actual maintained writes, graph events, native histories and canonical saves remain zero. Combined compatibility and fresh applied acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T203901Z-geologic-sediment-core-lactate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Terrestrial sediment core: source citations, material definition and isolate
  response'
started_at: '2026-12-13T20:20:32Z'
finished_at: '2026-12-13T20:39:01.640987Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of complete maintained and projected
    records, exact source membership, primary Methods/Results and the original Figure
    3. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/sediment__45c94e49.yaml
    sha256: b8ac5a9b6f821434584e0906e158ff2fe8643bc218961cc2c59362b0130c0aa9
    role: context
  - path: data/habitats/terrestrial/sediment_core.yaml
    sha256: 1cc2f4b65e90b7cb6160ce56abc7e1132a0e888c649e9e057fd0abbfd8d62652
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/curate/decisions.py
    sha256: f33d3e9dc95bb428e63e640d48d4074cf15e90ea666603fb16fb651d591e3f02
    role: context
  - path: src/habitatmech/curate/definitions.py
    sha256: decd02eea029e884ab1a8bbb51dd870edb5544906b3ddd39598147b27ce572c9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.04bff31353
  path: data/habitats/terrestrial/sediment_core.yaml
  label: terrestrial geologic sediment core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment_core.yaml
    role: Maintained target input
summary: The current source notes pair identifiers for different papers and its definition
  unnecessarily requires preserved redox/diagenetic gradients. A private proposal
  corrects these inputs and adds the lactate-dependent Fe(II) response of an explicitly
  core-derived Pelosinus isolate. The source-linked Ugandan ancient-DNA samples and
  the separate Oak Ridge experiment remain distinct.
scope:
  description: One terrestrial geologic sediment-core owner, source identity, definition
    and a bounded isolate experiment.
  selection: habitatmech:GOLD.04bff31353 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04bff31353
  exclusions:
  - target: Aquifer matrix, marine sediment cores and the whole native sediment community
    reason: Water-table saturation, marine provenance and a community-scale intervention
      are not established by the selected isolate experiment.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/sediment_core.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: Actual native focused validation; log SHA256 d9ed18a2f7a14774d3a786412659c894d008e9328d534847bb215fa554101642.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/geologic-sediment-core-private/sediment_core.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: Actual native focused validation; log SHA256 155caa2c75bbd68ec29c760c1cb26a86951ac06c418a207bcec9e7033dd8c851.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/geologic-sediment-core-private/ray2018-projection-sediment_core.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: Actual native focused validation; log SHA256 8a69256b17ddc11895fc9655e9f176a06e6717bd3803081e043269bc073cc80b.
- check_id: C4
  name: Whole-corpus projection isolation
  command: uv run python .temp/soil-causal-20261210/prepare_geologic_sediment_core_ray2018.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: Only this complete concept changes; all 3217 others are unchanged. Identity,
    source counts, sediment parent, category and lifecycle status are preserved.
- check_id: C5
  name: Applied acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: The active full QC covers the preceding committed batch. This private proposal
    still requires actual events/history, forced canary, regeneration and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.04bff31353
  summary: The existing sediment genus and label were checked in the frozen ontology
    slice; no new taxon or protein instance is added. Fresh applied-product acceptance
    remains required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment_core.yaml
  locator: Complete maintained record
  summary: UNGROUNDED/REVIEWED terrestrial sediment-core material; ENVO sediment parent;
    no graph or positive aggregate assertion count. Definition requires preserved
    redox/diagenetic gradients.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 1cc2f4b65e90b7cb6160ce56abc7e1132a0e888c649e9e057fd0abbfd8d62652
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-core-private/exact-context.json
  locator: Decision row142, definition row389, source-label exclusion row174, PATHS1286,
    GOLD path1612 and hidden/ignored-inclusive native-tree search
  summary: Exact owner/path5919, true sediment genus, preserved ambiguous-label exclusion.
    Separate frozen BioSample count44 and one-sample triad context are not additive
    units.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: c5be801c9eafdabb749530ec514017c0f0ec33789e03e1e3a92f58f1a2cf82cc
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Cached exact PMID27002060 and DOI10.1038/nmicrobiol.2016.35 metadata query
  summary: 'The paired identifiers resolve to different publications: Salix transcriptomics
    DOI10.1104/pp.16.00090 and marine Bathyarchaeota acetogenesis PMID27572832. Both
    metadata records were read; their full papers were not reviewed for this target.'
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: d4679d13aa08b3aee73da69646104743f05e4d15a05d01b154fe2f2505e3df5f
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-core-gold-selection-reading.json
  locator: All selected 44 BioSamples, 44 linked projects and one study in the validated
    GOLD daily export
  summary: Gs0154275 names Mubwindi Swamp ancient-DNA reconstruction; all selected
    projects link PRJNA573108. These are sequenced subsamples, not 44 independent
    cores. Exact source path and one-to-one metadata links were checked.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 59331ac3dc00600bea99bd667eae5bbf64e5964abb47adf641d61a4f8b882f71
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fevo.2020.00218
  locator: Core Collection Logging and Processing; site context; Data Availability
  summary: Dommain2020 collected seven cylindrical cores from Mubwindi Swamp and sequenced
    section subsamples. PRJNA573108 matches the selected GOLD projects. Observational
    DNA/community results are not used as causal evidence.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2018.01689
  locator: JATS sec3-sec6 and sec17; Figure3 caption and complete original image
  summary: Ray2018 explicitly recovered Oak Ridge sediment cores and purified strainUFO1.
    With 10mM Fe(III)-NTA, lactate-amended cultures accumulated aqueous Fe(II) over
    seven days; no-lactate and cell-free controls did not. Nonzero starting backgrounds
    are visible. Means and SD describe triplicate cultures.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 4de17d849f59804406062f098fd1745d6a3be23f8eb84a03625c33683245f7f9
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-core-ray2018-source-reading.json
  locator: Bounded source reading, habitat match, comparator and rejected inferences
  summary: The experiment concerns a purified core-derived isolate, not the source-linked
    Ugandan samples. No aquifer saturation, current formal species status, protein
    mediator, field rate or respiratory-growth mechanism is claimed. Conflicting nitrate/ferrihydrite
    wording is excluded.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 4edd799084aec0780338cbe8305bd5f8b4153d08588d22390c679e754e03d780
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/core-pelosinus-ray2018-registration-followup.json
  locator: Both registration terminal receipts and preserved source validation
  summary: The JATS original and Figure3 are valid CC-BY sources. Both library registration
    attempts returned exit1 with generic failure; neither durable import nor publication
    was verified. This follow-up supersedes the earlier unobserved-status wording.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 7518a8da84a1145aef4c260e889ac5dd6e3b901f74b4cd82989751ca0b60c7d3
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-proof.json
  locator: Native focused checks, exact two-row edits and whole-corpus comparison
  summary: One three-node/two-edge graph and exact decision/definition repairs affect
    only this owner. No maintained application, actual events/history or canonical
    save has occurred.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: e9c3031c9331c5db12b239bcec36eb47c50ec0f36e073d428f16f543c56d58da
- evidence_id: E10
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-reading.json
  locator: Complete candidate, projection, diff and focused-log reading
  summary: No unsupported status promotion, field parameter, taxon instance or new
    parent is introduced.
  accessed_at: '2026-12-13T20:39:01.640987Z'
  support: supports
  snapshot_sha256: 3aa6d462411b55b4f9e34746ef096382d6fd0ccc49bfc469c832935ea1cb5c96
assessments:
- assessment_id: A1
  area: identity
  topic: Recovered core material and definition scope
  outcome: concern
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: Retain cylindrical recovered sediment identity, but remove the universal
    biological-gradient condition. The core is not a sampling procedure or the whole
    geological environment.
- assessment_id: A2
  area: grounding
  topic: Sediment genus and lifecycle
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E1
  - E2
  - E9
  - E10
  summary: Retain ENVO:00002007, source-label exclusion, category and UNGROUNDED/REVIEWED
    status. No identity merge or broader-parent edit is needed.
- assessment_id: A3
  area: provenance
  topic: Citation mismatch and exact source membership
  outcome: concern
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E7
  summary: Correct the paired publication identifiers in both active input rows. Preserve
    separate source-count units and distinguish actual GOLD membership from the separate
    experimental example.
- assessment_id: A4
  area: graph
  topic: Lactate-dependent Fe(II) accumulation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E6
  - E7
  - E9
  - E10
  summary: The tested lactate contrast has no-lactate and cell-free comparators. The
    measured endpoint is aqueous Fe(II), with nonzero backgrounds and incomplete Fe(III)-NTA
    reduction. No field or exclusive molecular mechanism is inferred.
- assessment_id: A5
  area: completeness
  topic: Private proposal and bounded mechanism coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E1
  - E7
  - E8
  - E9
  - E10
  summary: The maintained record remains graphless until accepted application. Local
    sources are usable despite failed shared-library registration. This review is
    not exhaustive ecological or protein coverage.
findings:
- finding_id: F1
  issue_key: geologic-sediment-core-citation-mismatch
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Source notes pair identifiers for different papers
  description: Replace the mismatched pair in both active input notes with accurately
    scoped evidence.
  target_ids:
  - habitatmech:GOLD.04bff31353
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Incorrect source provenance and identity constraints are major;
    missing optional supported graph coverage is minor. All findings remain open until
    accepted maintained application.
- finding_id: F2
  issue_key: geologic-sediment-core-gradient-definition
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Definition imposes an unsupported universal gradient condition
  description: Define the recovered sediment material without requiring preservation
    of redox and diagenetic gradients.
  target_ids:
  - habitatmech:GOLD.04bff31353
  field_paths:
  - definition
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Incorrect source provenance and identity constraints are major;
    missing optional supported graph coverage is minor. All findings remain open until
    accepted maintained application.
- finding_id: F3
  issue_key: geologic-sediment-core-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported core-isolate response is absent
  description: Add the reviewed lactate/Fe(II) assay with explicit isolate and source
    boundaries.
  target_ids:
  - habitatmech:GOLD.04bff31353
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E6
  - E7
  - E9
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment_core.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Incorrect source provenance and identity constraints are major;
    missing optional supported graph coverage is minor. All findings remain open until
    accepted maintained application.
actions:
- action_id: R1
  description: Apply the reviewed graph and two exact input-row corrections after
    preceding-batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.04bff31353
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment_core.yaml
    role: Maintained target input
  generator: Native decisions, definitions, causal overlay and validated seeder
  acceptance_checks:
  - Wait for terminal audit and acceptance of the corrected fixed53 QC; refresh all
    source pins and native finding heads.
  - Apply only the exact decision/definition row replacements and reviewed overlay;
    preserve every unrelated input row, source count, parent, category and lifecycle
    status.
  - Keep the core-isolate provenance, actual no-lactate/cell-free comparators, nonzero
    backgrounds, aqueous endpoint and distinction from the Ugandan source study.
  - 'Append one real ADD_CAUSAL_GRAPH event and three actual native histories: overlay
    CREATE, decision EDIT and definition EDIT.'
  - Validate, preview seed, force and fully read the target canary, regenerate corpus/site,
    inspect complete diffs and pass reproduction, ontology-label checks and fresh
    full QC.
  - Save an applied scientific follow-up before resolving F1-F3. Preserve the failed
    library outcomes and all residual experimental limits.
limitations:
- Same-agent partial scientific review, not independent peer review or exhaustive
  mechanism coverage.
- The selected graph concerns purified UFO1, not intact sediment cores or the native
  community. Water-table saturation and identity with a particular GOLD member are
  not established.
- Triplicate cultures are reported, but independent preculture replication, raw measurements
  and a statistical effect test were not audited. No assay temperature is inferred
  from routine cultivation.
- The source uses a proposed species name in quotation marks; no active taxon or protein
  identifier is added. Conflicting nitrate/ferrihydrite statements and predicted molecular
  mediators are excluded.
- Mubwindi source linkage is supported by the exact project accession and metadata;
  raw reads and all supplements were not audited. Sequenced subsamples, cores and
  frozen aggregate counts remain distinct.
- The two old citation identities were checked through metadata, not full-paper review.
  Wildung2004 remains a promising inaccessible full-text lead; no graph was selected
  from its abstract.
- The CC-BY JATS and figure are validated locally. Both registration attempts failed
  without verified durable import or publication. No retry or change to user-designated
  local-only material.
- Actual maintained writes, graph events, native histories and canonical saves remain
  zero. Combined compatibility and fresh applied acceptance remain pending.
links:
- .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-proof.json
- .temp/soil-causal-20261210/geologic-sediment-core-ray2018-projection-reading.json
- .temp/soil-causal-20261210/geologic-sediment-core-ray2018-source-reading.json
```
