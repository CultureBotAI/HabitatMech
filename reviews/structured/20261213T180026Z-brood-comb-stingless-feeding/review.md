# Beehive brood comb: stingless-bee scope and controlled feeding responses

- Review: 20261213T180026Z-brood-comb-stingless-feeding
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T17:44:22.748559Z
- Finished UTC: 2026-12-13T18:00:26.066042Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current honeybee-only definition contradicts the source-linked stingless-bee samples. A private proposal repairs structural identity and containing-parent semantics and adds two controlled feeding responses in an explicitly scoped Brazilian S. depilis brood-cell example. Application and acceptance remain.

## Scope And Provenance

One brood-comb structure and two laboratory feeding assays in Paludo et al.2018.

Selection: habitatmech:GOLD.230a05ae80 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.230a05ae80 | data/habitats/terrestrial/beehive_brood_combs.yaml | generated | beehive brood comb |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.230a05ae80 | Actual private validation; log SHA256 84d8967c155df4a2c8a12c1dd52a68c1bb8863e3d9a837c6d5d3cce4784f36f1. |
| overlay | passed | True | habitatmech:GOLD.230a05ae80 | Actual private validation; log SHA256 9404daff247db1533e77d0d76b52ca311ca3cb353358d70020e71e3406a3cc6e. |
| projection-strict | passed | True | habitatmech:GOLD.230a05ae80 | Actual private validation; log SHA256 288a2699cd1da756a3e1e756adebe60fa9f8e2d2fdf55a8090e9934e205c7e40. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.230a05ae80 | All 3217 other complete native concepts unchanged; this generated record changes only definition, synonyms, parent, graph and derived history. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.230a05ae80 | Actual graph event, native histories, forced canary, full generation, rendered products and fresh QC remain. The active QC concerns the preceding fixed commit. |
| Current ontology-label resolution on the applied change | unavailable | True | habitatmech:GOLD.230a05ae80 | The frozen ENVO construction ID, label and definition were inspected and used by native projection. Fresh current OAK/product validation remains after application. |

## Scientific And Domain Assessments

### Bee brood-comb structure includes the source stingless-bee samples

identity: concern. Targets: habitatmech:GOLD.230a05ae80.

Remove the unsupported honeybee/hexagonal restriction and exact honeybee synonym. Keep the identifier, label, source synonym and brood-comb structure distinct from cerumen material.

### Comb component versus containing nest

grounding: concern. Targets: habitatmech:GOLD.230a05ae80.

Replace whole-dwelling genus with construction and remove the only inherited containing-nest parent using REPLACE. The record remains minted/UNGROUNDED, REVIEWED by the item decision, and TERRESTRIAL.

### Two controlled feeding responses

graph: supported. Targets: habitatmech:GOLD.230a05ae80.

Five nodes and four edges distinguish habitat context, fungal-cell and ergosterol interventions, and their separate pupation readouts. The graph does not collapse them into a proven mediation chain.

### Taxon, experimental-unit and endpoint scope

evidence: supported. Targets: habitatmech:GOLD.230a05ae80.

The three runs each used 16 larvae; they are not 48 colonies. Figure axes report pupation. The species is S. depilis only in the Brazilian experiment; native Costa Rican bee species remains unspecified.

### Source counts, absence scope and literature access

provenance: supported. Targets: habitatmech:GOLD.230a05ae80.

One vocabulary node, three separate BioSamples and three-sample/one-study triads retain their units. Ignored/hidden-inclusive exact-owner search in four native trees found only the neighboring research report. No shared publication is claimed.

### Private proposal awaiting maintained acceptance

completeness: concern. Targets: habitatmech:GOLD.230a05ae80.

The source-supported correction and graph are ready for later application. Actual histories, canonical review, applied ontology checks and fresh full QC remain.

## Findings

### F1: Honeybee-only definition contradicts source-linked stingless-bee samples

major / open / confirmed; issue key: brood-comb-honeybee-only-scope.

The authored definition and exact synonym narrow a generic brood-comb source to honeybees despite all three selected BioSample names explicitly naming stingless bees.

### F2: Containing nest is represented as a broader class of the comb

major / open / confirmed; issue key: brood-comb-containing-nest-parent.

The comb structure is a component within a nest. The inherited containing insect nest and authored whole-dwelling genus do not provide a strictly broader construction identity.

### F3: Supported brood-cell feeding graph is not maintained

minor / open / confirmed; issue key: brood-comb-controlled-feeding-graph-missing.

The inspected fungal-cell and pure-ergosterol feeding interventions remain only a private proposal.

## Recommended Actions And Acceptance Checks

### R1

Apply the source-scope, structural hierarchy and bounded feeding-graph correction after preceding batch acceptance.

- Refresh exact input and finding heads after the preceding batch is repaired and accepted; preserve the review base and save the partial native assessment.
- Apply only the two reviewed decision/definition replacements and final overlay. Preserve identifier, slug, source label/path, TERRESTRIAL category, UNGROUNDED/REVIEWED derivation and frozen counts.
- Append one actual graph event and three native histories: overlay CREATE, decision EDIT and definition EDIT; record actual access and check outcomes.
- Validate all overlays; force and read the entire native canary; regenerate the complete corpus and inspect changed generated and rendered products.
- Pass evidence, current ontology-label, reproduction and fresh full QC gates, retaining the distinct experimental controls and species limits.
- Save an applied follow-up against the committed result before resolving F1, F2 and F3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/beehive_brood_combs.yaml; Whole maintained record | supports | The record defines an exclusively honeybee hexagonal wax comb, has an exact honeybee synonym, and lists animal habitation and insect nest as parents. It has no graph. |
| E2 | https://gold.jgi.doe.gov/download?mode=site_excel; Selected BioSamples Gb0315443, Gb0315444, Gb0315445, path7298; six sequencing projects; EMP500 studyGs0154244 | supports | All three names explicitly describe stingless-bee brood combs from La Selva, Costa Rica. They name no species. The current export supplies identity evidence; frozen source counts are not replaced. |
| E3 | .temp/soil-causal-20261210/brood-comb-gold-public-export-selected.json; Complete selected metadata read; also matched frozen gold_studies.tsv studyGs0154244 | supports | Three BioSamples and six sequencing projects refer to one selected study. A project is not another independent specimen. The neighboring report inferred Apis without this source-specific evidence. |
| E4 | https://www.nature.com/articles/s41598-018-19583-9; Complete main Introduction, Results, Discussion and Experimental Procedures; original Figures1/4 visually read | supports | The cultured fungal-cell and pure-ergosterol treatments independently increased plotted pupation readouts relative to their respective broth and solvent controls. Three runs of 16 larvae per treatment; Brazilian S. depilis colonies. The source shows a brood-cell structure and associated fungus, not a universal bee mechanism. |
| E5 | .temp/soil-causal-20261210/brood-comb-paludo2018-source-reading.json; Primary-original hash, figure assets, controlled comparisons and exclusions | supports | No exclusive ergosterol mediation, resolved steroid-isomer identity, biochemical conversion, fungicide response, adult survival or colony productivity is established by the selected assays. The supplementary material and movie were not inspected. |
| E6 | .temp/soil-causal-20261210/brood-comb-private/exact-context.json; Exact decision/definition rows, PATHS1536, GOLD path1617, BioSample lookup842, triads887-889; full captured ontology_terms.tsv includes ENVO:01001813 | supports | The only inherited source parent is insect nest; old animal habitation was the authored genus. A comb is a built component within a nest. Construction is a strictly broader structural genus, distinct from the sibling cerumen material. Preserve source and count roles. |
| E7 | .temp/soil-causal-20261210/brood-comb-projection-proof.json; Private native overlay/projection checks and complete-corpus comparison | supports | Two exact input-row replacements plus one proposed graph affect only this owner. All 3217 other concepts are unchanged. No maintained mutation or canonical save occurred. |
| E8 | .temp/soil-causal-20261210/brood-comb-proposal-reading.json; Whole current/projection, overlay, diff, row changes and check logs read | supports | The final five-node/four-edge graph has two context links and two causal feeding responses. Each response retains its separate comparator and assay. No mutation is represented as already applied. |
| E9 | .temp/soil-causal-20261210/brood-comb-library-state.json; Inspected terminal retrieval and ingestion receipts | supports | Paludo original acquisition succeeded; its first library retrieval and first ingestion failed. Ellis first library retrieval failed. No verified publication or successful local library import is claimed. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or comprehensive mechanism coverage.
- The current public GOLD export is evidence for sample identity only; no raw inventory refresh or count replacement was performed. Its selected sample names do not identify a bee species.
- The Brazilian S. depilis study is a scoped example in the broad brood-cell habitat class. The Costa Rican specimens are not equated with its colony, strain or mechanism.
- Only main-article feeding results and original Figures1/4 support the graph. Supplementary data, movie, full Figure2/3 pixels and Table1 cells were not inspected; no supplementary chemical, phylogenetic or protein inference is adopted.
- No exclusive ergosterol mediation, isotope-traced conversion, steroid-isomer resolution, fungicide response, adult survival or colony productivity is asserted.
- The old stored PMID/DOI pair is withdrawn as unsupported for this identity. Its original papers were not read and no guessed correspondence is assigned.
- Paludo2019 remains a partially read lead. Ellis2010 supplies no selected graph edge. Its copyright-marked PDF stays local; Paludo2018 ingestion failed generically.
- Maintained application, actual history, canonical save, current OAK label checks and full acceptance await the preceding QC.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T180026Z-brood-comb-stingless-feeding
kind: record
repository: CultureBotAI/HabitatMech
title: 'Beehive brood comb: stingless-bee scope and controlled feeding responses'
started_at: '2026-12-13T17:44:22.748559Z'
finished_at: '2026-12-13T18:00:26.066042Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of primary GOLD metadata, original
    main article and Figures1/4, complete current/projected records and input rows;
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/animal_habitation.yaml
    sha256: 895888f4731951e8d77e04040445391c83e8b9f276248ad046ef1e9d458c9141
    role: context
  - path: data/habitats/terrestrial/beehive_brood_combs.yaml
    sha256: b6778033eb3e78be02f66916e713df18a38730729810486cff213f5c1a6ec3f4
    role: target
  - path: data/habitats/terrestrial/beehive_cerumen.yaml
    sha256: 019677b1333fb3f28a1c9acc99f1070321f1a918b9cd4dcb9528f65524cb3ce9
    role: context
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: research/habitats/terrestrial/beehive-cerumen-habitatmech-gold-a3c5e2adba-deep-research-claude_code.md
    sha256: 68f7452b14862c8366b83861c9e328840b119b17a2c57660ae952c92449f9d2f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.230a05ae80
  path: data/habitats/terrestrial/beehive_brood_combs.yaml
  label: beehive brood comb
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
    path: curation/causal_graphs/beehive_brood_combs.yaml
    role: Maintained target input
summary: The current honeybee-only definition contradicts the source-linked stingless-bee
  samples. A private proposal repairs structural identity and containing-parent semantics
  and adds two controlled feeding responses in an explicitly scoped Brazilian S. depilis
  brood-cell example. Application and acceptance remain.
scope:
  description: One brood-comb structure and two laboratory feeding assays in Paludo
    et al.2018.
  selection: habitatmech:GOLD.230a05ae80 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.230a05ae80
  exclusions:
  - target: Sibling beehive cerumen material and parent nest graphs
    reason: Whole sibling/parent records were read for boundaries. Their mechanisms
      are neither inherited nor accepted by this assessment.
  - target: Costa Rican specimen species or mechanism
    reason: GOLD names stingless bees without a species; the Brazilian S. depilis
      laboratory experiment is not an experiment on those specimens.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/beehive_brood_combs.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: Actual private validation; log SHA256 84d8967c155df4a2c8a12c1dd52a68c1bb8863e3d9a837c6d5d3cce4784f36f1.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/brood-comb-private/beehive_brood_combs.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: Actual private validation; log SHA256 9404daff247db1533e77d0d76b52ca311ca3cb353358d70020e71e3406a3cc6e.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/brood-comb-private/projection-beehive_brood_combs.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: Actual private validation; log SHA256 288a2699cd1da756a3e1e756adebe60fa9f8e2d2fdf55a8090e9934e205c7e40.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/prepare_brood_comb_proposal.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: All 3217 other complete native concepts unchanged; this generated record
    changes only definition, synonyms, parent, graph and derived history.
- check_id: C5
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: Actual graph event, native histories, forced canary, full generation, rendered
    products and fresh QC remain. The active QC concerns the preceding fixed commit.
- check_id: C6
  name: Current ontology-label resolution on the applied change
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.230a05ae80
  summary: The frozen ENVO construction ID, label and definition were inspected and
    used by native projection. Fresh current OAK/product validation remains after
    application.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/beehive_brood_combs.yaml
  locator: Whole maintained record
  summary: The record defines an exclusively honeybee hexagonal wax comb, has an exact
    honeybee synonym, and lists animal habitation and insect nest as parents. It has
    no graph.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: b6778033eb3e78be02f66916e713df18a38730729810486cff213f5c1a6ec3f4
- evidence_id: E2
  kind: primary_source
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Selected BioSamples Gb0315443, Gb0315444, Gb0315445, path7298; six sequencing
    projects; EMP500 studyGs0154244
  summary: All three names explicitly describe stingless-bee brood combs from La Selva,
    Costa Rica. They name no species. The current export supplies identity evidence;
    frozen source counts are not replaced.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: 2aad593f3d47687db839940e1449f6faa3f15cd5b3df18bda84a7b6a2621ca64
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/brood-comb-gold-public-export-selected.json
  locator: Complete selected metadata read; also matched frozen gold_studies.tsv studyGs0154244
  summary: Three BioSamples and six sequencing projects refer to one selected study.
    A project is not another independent specimen. The neighboring report inferred
    Apis without this source-specific evidence.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: b68f58e8c5f4340ebd1322dd56dff64c972cc5169b5e03f89225920e576a4c9d
- evidence_id: E4
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-018-19583-9
  locator: Complete main Introduction, Results, Discussion and Experimental Procedures;
    original Figures1/4 visually read
  summary: The cultured fungal-cell and pure-ergosterol treatments independently increased
    plotted pupation readouts relative to their respective broth and solvent controls.
    Three runs of 16 larvae per treatment; Brazilian S. depilis colonies. The source
    shows a brood-cell structure and associated fungus, not a universal bee mechanism.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: aa7557886a1ac0c3f6a361b8b859080e8ac4c02794f022274d2b7897bdd407c8
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/brood-comb-paludo2018-source-reading.json
  locator: Primary-original hash, figure assets, controlled comparisons and exclusions
  summary: No exclusive ergosterol mediation, resolved steroid-isomer identity, biochemical
    conversion, fungicide response, adult survival or colony productivity is established
    by the selected assays. The supplementary material and movie were not inspected.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: f1f7917a478b78bfae8ba65120e1a7e4eeccbe81635743c397917ea9122933c3
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/brood-comb-private/exact-context.json
  locator: Exact decision/definition rows, PATHS1536, GOLD path1617, BioSample lookup842,
    triads887-889; full captured ontology_terms.tsv includes ENVO:01001813
  summary: The only inherited source parent is insect nest; old animal habitation
    was the authored genus. A comb is a built component within a nest. Construction
    is a strictly broader structural genus, distinct from the sibling cerumen material.
    Preserve source and count roles.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: 68dc85206f8b255fce7c6357bb300ecdb675e22fc259bb00638df586bc052430
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/brood-comb-projection-proof.json
  locator: Private native overlay/projection checks and complete-corpus comparison
  summary: Two exact input-row replacements plus one proposed graph affect only this
    owner. All 3217 other concepts are unchanged. No maintained mutation or canonical
    save occurred.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: c8213c721c107cc9ce2b926dae65003e5af39917a98e4ce331155105271b4305
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/brood-comb-proposal-reading.json
  locator: Whole current/projection, overlay, diff, row changes and check logs read
  summary: The final five-node/four-edge graph has two context links and two causal
    feeding responses. Each response retains its separate comparator and assay. No
    mutation is represented as already applied.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: c92ccf2648b9f861e52766a1d52542a7ea190ed1b5f7758e612500a911a05552
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/brood-comb-library-state.json
  locator: Inspected terminal retrieval and ingestion receipts
  summary: Paludo original acquisition succeeded; its first library retrieval and
    first ingestion failed. Ellis first library retrieval failed. No verified publication
    or successful local library import is claimed.
  accessed_at: '2026-12-13T18:00:26.066042Z'
  support: supports
  snapshot_sha256: 55c1f6c174d18061615d877dcee32635b088824191cf18679395839853f2fed4
assessments:
- assessment_id: A1
  area: identity
  topic: Bee brood-comb structure includes the source stingless-bee samples
  outcome: concern
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Remove the unsupported honeybee/hexagonal restriction and exact honeybee
    synonym. Keep the identifier, label, source synonym and brood-comb structure distinct
    from cerumen material.
- assessment_id: A2
  area: grounding
  topic: Comb component versus containing nest
  outcome: concern
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  summary: Replace whole-dwelling genus with construction and remove the only inherited
    containing-nest parent using REPLACE. The record remains minted/UNGROUNDED, REVIEWED
    by the item decision, and TERRESTRIAL.
- assessment_id: A3
  area: graph
  topic: Two controlled feeding responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E4
  - E5
  - E7
  - E8
  summary: Five nodes and four edges distinguish habitat context, fungal-cell and
    ergosterol interventions, and their separate pupation readouts. The graph does
    not collapse them into a proven mediation chain.
- assessment_id: A4
  area: evidence
  topic: Taxon, experimental-unit and endpoint scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E2
  - E4
  - E5
  summary: The three runs each used 16 larvae; they are not 48 colonies. Figure axes
    report pupation. The species is S. depilis only in the Brazilian experiment; native
    Costa Rican bee species remains unspecified.
- assessment_id: A5
  area: provenance
  topic: Source counts, absence scope and literature access
  outcome: supported
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E3
  - E6
  - E9
  summary: One vocabulary node, three separate BioSamples and three-sample/one-study
    triads retain their units. Ignored/hidden-inclusive exact-owner search in four
    native trees found only the neighboring research report. No shared publication
    is claimed.
- assessment_id: A6
  area: completeness
  topic: Private proposal awaiting maintained acceptance
  outcome: concern
  target_ids:
  - habitatmech:GOLD.230a05ae80
  evidence_ids:
  - E7
  - E8
  summary: The source-supported correction and graph are ready for later application.
    Actual histories, canonical review, applied ontology checks and fresh full QC
    remain.
findings:
- finding_id: F1
  issue_key: brood-comb-honeybee-only-scope
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Honeybee-only definition contradicts source-linked stingless-bee samples
  description: The authored definition and exact synonym narrow a generic brood-comb
    source to honeybees despite all three selected BioSample names explicitly naming
    stingless bees.
  target_ids:
  - habitatmech:GOLD.230a05ae80
  field_paths:
  - definition
  - synonyms
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The narrowing materially misrepresents supported source identity;
    no wrong bee species is substituted. Private validation resolves no maintained
    finding.
- finding_id: F2
  issue_key: brood-comb-containing-nest-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Containing nest is represented as a broader class of the comb
  description: The comb structure is a component within a nest. The inherited containing
    insect nest and authored whole-dwelling genus do not provide a strictly broader
    construction identity.
  target_ids:
  - habitatmech:GOLD.230a05ae80
  field_paths:
  - parent_habitats
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Invalid superclass semantics require a maintained hierarchy
    correction, not just wording. Private validation resolves no maintained finding.
- finding_id: F3
  issue_key: brood-comb-controlled-feeding-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported brood-cell feeding graph is not maintained
  description: The inspected fungal-cell and pure-ergosterol feeding interventions
    remain only a private proposal.
  target_ids:
  - habitatmech:GOLD.230a05ae80
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/beehive_brood_combs.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A bounded missing graph; this finding does not claim exhaustive
    mechanism coverage. Private validation resolves no maintained finding.
actions:
- action_id: R1
  description: Apply the source-scope, structural hierarchy and bounded feeding-graph
    correction after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.230a05ae80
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
    path: curation/causal_graphs/beehive_brood_combs.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh exact input and finding heads after the preceding batch is repaired and
    accepted; preserve the review base and save the partial native assessment.
  - Apply only the two reviewed decision/definition replacements and final overlay.
    Preserve identifier, slug, source label/path, TERRESTRIAL category, UNGROUNDED/REVIEWED
    derivation and frozen counts.
  - 'Append one actual graph event and three native histories: overlay CREATE, decision
    EDIT and definition EDIT; record actual access and check outcomes.'
  - Validate all overlays; force and read the entire native canary; regenerate the
    complete corpus and inspect changed generated and rendered products.
  - Pass evidence, current ontology-label, reproduction and fresh full QC gates, retaining
    the distinct experimental controls and species limits.
  - Save an applied follow-up against the committed result before resolving F1, F2
    and F3.
limitations:
- Same-agent partial review, not independent peer review or comprehensive mechanism
  coverage.
- The current public GOLD export is evidence for sample identity only; no raw inventory
  refresh or count replacement was performed. Its selected sample names do not identify
  a bee species.
- The Brazilian S. depilis study is a scoped example in the broad brood-cell habitat
  class. The Costa Rican specimens are not equated with its colony, strain or mechanism.
- Only main-article feeding results and original Figures1/4 support the graph. Supplementary
  data, movie, full Figure2/3 pixels and Table1 cells were not inspected; no supplementary
  chemical, phylogenetic or protein inference is adopted.
- No exclusive ergosterol mediation, isotope-traced conversion, steroid-isomer resolution,
  fungicide response, adult survival or colony productivity is asserted.
- The old stored PMID/DOI pair is withdrawn as unsupported for this identity. Its
  original papers were not read and no guessed correspondence is assigned.
- Paludo2019 remains a partially read lead. Ellis2010 supplies no selected graph edge.
  Its copyright-marked PDF stays local; Paludo2018 ingestion failed generically.
- Maintained application, actual history, canonical save, current OAK label checks
  and full acceptance await the preceding QC.
links:
- .temp/soil-causal-20261210/brood-comb-projection-proof.json
- .temp/soil-causal-20261210/brood-comb-proposal-reading.json
- https://www.nature.com/articles/s41598-018-19583-9
- https://gold.jgi.doe.gov/download?mode=site_excel
```
