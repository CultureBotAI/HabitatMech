# Light response in algal tufts from a thermal spring runoff margin

- Review: 20261215T103556Z-adjacent-soil-post-seven-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:32:59.957195Z
- Finished UTC: 2026-12-15T10:35:56.139805Z
- Reviewer: Codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A Zygogonium mat northwest of Norris Junction reached the confluence of two hot-spring effluents. The authors identified this mat as the source of the tufts tested in vials. Radiocarbon uptake increased with the tested sunlight levels. The proposed graph records the partial spatial overlap, material source and measured response. curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel adjacent soil scientific inputs and projected graph unchanged.

## Scope And Provenance

The current and standalone projected thermal spring runoff channel adjacent soil record, its contributing native source, finding lineage and the named Yellowstone mat and light assay.

Selection: Graphless runoff-channel adjacent soil with an open exact-context evidence finding.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.245555f695 | data/habitats/aquatic/adjacent_soil.yaml | generated | thermal spring runoff channel adjacent soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate | passed | True | habitatmech:GOLD.245555f695 | Earlier proposal check at c384dd71b791. The retained log reports successful validation of the named target. |
| validate-strict | passed | True | habitatmech:GOLD.245555f695 | Earlier proposal check at c384dd71b791. The retained log reports successful validation of the named target. |
| validate-causal | passed | True | habitatmech:GOLD.245555f695 | Earlier proposal check at c384dd71b791. The retained log reports successful validation of the named target. |
| validate-strict | passed | True | habitatmech:GOLD.245555f695 | Earlier proposal check at c384dd71b791. The retained log reports successful validation of the named target. |
| Complete standalone projection | passed | True | habitatmech:GOLD.245555f695 | Earlier proposal check at c384dd71b791. All 3,218 concepts were compared. Only the selected owner's causal graph changed. |
| Maintained application and acceptance | skipped | True | habitatmech:GOLD.245555f695 | This proposal was reviewed through its standalone projection. Maintained acceptance follows application. |
| Post-seven context, lineage and native projection | passed | True | habitatmech:GOLD.245555f695 | Checked all 30 bound inputs, current native heads, the seven scoped records and byte equality of the four private projected records. |

## Scientific And Domain Assessments

### A mapped soil-surface mat at a runoff-channel margin

identity: supported. Targets: habitatmech:GOLD.245555f695.

The authors describe mats growing on moist acidic soil. The lower boundary of the mat in Figures 3–4 meets two warm effluents. The mapped mat extends inland. The habitat therefore underlies part of this mat. The authors explicitly name the Norris Junction mat as the material source for the following experiments.

### Sunlight intensity and radiocarbon uptake by mat tufts

graph: supported. Targets: habitatmech:GOLD.245555f695.

Replicate counts are unavailable. The tested material was algal tufts in filtered mat water at pH 2.4. The authors used neutral-density filters to attenuate sunlight and included darkness. Figure 6 shows increasing uptake across the plotted light levels. Radioactivity and chlorophyll were measured on aliquots of the same samples and expressed as counts per minute per microgram of chlorophyll.

### Spatial and taxonomic precision

scope: supported. Targets: habitatmech:GOLD.245555f695.

The study did not identify the collection point of an individual tuft or demonstrate sampling at a specific distance from a channel. Reproductive structures required for a species determination were absent, and the authors retained Zygogonium at genus rank. The measurement concerns photosynthetic uptake in tuft material. It does not quantify bulk-soil fixation, a channel-proximity effect, growth or an isolated species response. Sylvan Springs is the separate Figure 5 site.

### Source metadata and review lineage

provenance: supported. Targets: habitatmech:GOLD.245555f695.

The maintained AQUATIC classification follows the GOLD source path and the material definition has the sole broader parent ENVO:00001998, soil. The frozen vocabulary record has zero occurrence counts. A later inventory separately lists four BioSamples and one study across four paths. Neither identifies the historical Yellowstone tufts. The existing context-parent correction stays resolved. F3 remains open pending application of the assessed graph.

### Source changes and finding lineage after the seven regenerated records

provenance: supported. Targets: habitatmech:GOLD.245555f695.

curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel adjacent soil scientific inputs and projected graph unchanged.

## Findings

### F3: The source-linked mat light response awaits application

minor / open / confirmed; issue key: thermal-runoff-adjacent-soil-causal-evidence-gap.

The graphless maintained record omits the experimentally measured light response in tufts from a mat partly overlying runoff-adjacent soil. The 1969 paper resolves mat identity at the named site and supplies a direct light contrast. The exact tuft coordinates, bulk-soil response and any effect of channel proximity remain unresolved.

## Recommended Actions And Acceptance Checks

### R1

Apply the assessed soil-margin mat graph and inspect the regenerated record.

- Refresh the current source and lineage bindings, then save the single-target review. Preserve the guarded runoff-channel parent exclusion and preserve F1 as resolved.
- Check the spatial qualifier, genus designation, source-mat statement, vial treatment and quantitative units against the original article.
- Append the actual graph event and one native history of kind other. Force and read the target canary, regenerate the corpus and site, and pass applicable maintained acceptance checks before changing F3's disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/adjacent_soil.yaml; Entire current generated record | supports | One reviewed GOLD soil concept retains the native definition, single soil parent and verbatim source-path attestation. Current graph coverage is empty. |
| E2 | .temp/soil-causal-20261210/thermal-lynn1969-c384/native-context.json; Decision 323, definition 691, source parent exclusion 521, source label exclusion 380 and GOLD path 1585 | supports | The parent contribution for the runoff channel and the context-dependent source synonym are explicitly excluded. One native path node and four independently reported BioSamples describe the source inventory. The experimental study supplies a new site example. |
| E3 | https://doi.org/10.1111/j.1529-8817.1969.tb02600.x; pp. 181–183, distribution and experimental methods, Figures 3, 4 and 6 | supports | The field map and collection statement identify the experimental mat northwest of Norris Junction. The light treatment increased the measured tracer uptake of material from this mat. |
| E4 | .temp/soil-causal-20261210/thermal-lynn1969-c384/primary-source-reading.json; Independent primary-source reading and direct inspection of rendered figures | supports | Figure 4 locates the lower edge of the soil-surface mat at the confluence. The exact tuft collection positions are unspecified. Figure 6 shows very low dark uptake and the highest plotted value at full sunlight, with no reported uncertainty bars or replicate counts. |
| E5 | reviews/structured/20261211T125646Z-adjacent-soil-evidence-rebased/review.yaml; The F1 context-parent correction and F3 causal evidence gap | supports | Prior observations concerned other microbial comparisons, sampling regimes or sites with uncertain channel adjacency. The maintained soil genus and resolved context-parent issue persist. The source identified here advances F3 to a specific proposal. |
| E6 | .temp/soil-causal-20261210/thermal-lynn1969-c384/proposal/terminal.json; Native projection including every complete concept and target-specific validator logs | supports | All other 3,217 complete concepts were preserved and the candidate affects only causal_graphs. |
| E7 | .temp/four-live/refreshed/seven-context-rows.json; row-by-row source comparison | supports | curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel adjacent soil scientific inputs and projected graph unchanged. |
| E8 | .temp/four-live/refreshed/adjacent_soil/lineage-delta.json; current canonical finding heads | supports | habitatmech-gold.245555f695-context-parent 20261211T125646Z-adjacent-soil-evidence-rebased/F1 resolved; thermal-runoff-adjacent-soil-causal-evidence-gap 20261211T125646Z-adjacent-soil-evidence-rebased/F3 open |
| E9 | .temp/four-live/refreshed/native-projection.json; current native projection | supports | The post-seven generator reproduced 400c4738b1cde0c3ff37e6ac1db54204b869100bc03314d1f69088d23269d479 for this owner. Exactly four of 3218 concepts changed in the shared projection. |

## Limits And Additional Notes

- The investigators identified the mat used for the experiments but supplied no mapped individual tuft sites. Direct sampling of bank soil at a known distance from either channel was not demonstrated.
- The plotted uptake is descriptive. The figure reports neither uncertainty bars nor a treatment sample size. The authors identified a genus and performed the exposure on tufts rather than bulk soil.
- The original was inspected in memory through Wiley. Private figure renderings were inspected locally. The historical archive check predates this source commit. Canonical persistence and maintained application and acceptance are pending.
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169. The current evidence documents the context delta, current finding lineage and four-owner native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T103556Z-adjacent-soil-post-seven-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: Light response in algal tufts from a thermal spring runoff margin
started_at: '2026-12-15T10:32:59.957195Z'
finished_at: '2026-12-15T10:35:56.139805Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: The reviewer independently inspected the primary paper and original
    figures, compared their observations with the submitted overlay and standalone
    native projection, and prepared this scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A Zygogonium mat northwest of Norris Junction reached the confluence of two
  hot-spring effluents. The authors identified this mat as the source of the tufts
  tested in vials. Radiocarbon uptake increased with the tested sunlight levels. The
  proposed graph records the partial spatial overlap, material source and measured
  response. curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
  excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial > Deep
  subsurface > Oil well. curation/record_annotation_corrections.tsv added 2 row(s)
  and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to
  RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
  to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel adjacent
  soil scientific inputs and projected graph unchanged.
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: be919befb2045d83e8397d5cfdcd9e46a881f30ef5a7801650ef700ec2ad4913
    role: context
  - path: curation/input_retirements.tsv
    sha256: 30e52f83d8ce30ce8e87bbb40a68e8dfcfc728abff4b0bc374cdf9b2fdfeffc2
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 7b75acc2e3b53d71d86bb9a4c4870afb83c54a6f9fc5c050c60ac4ac85d3f9af
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/aquatic/adjacent_soil.yaml
    sha256: ee1f38723973f982262750528fe6ad066e75b1d9e2fdbd95840c3a65f0fa2bce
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261011T212823Z-adjacent_soil/review.yaml
    sha256: 26e5be00d8d645e3500d01f377743424a5d78d947423a77cd49ebc7129dbe6dc
    role: context
  - path: reviews/structured/20261011T220011Z-adjacent_soil-followup/review.yaml
    sha256: 4e49ccfd82a57a427e51aff872db425b4bf4f3706171c7c4c56f391dc1ab4c9e
    role: context
  - path: reviews/structured/20261211T125646Z-adjacent-soil-evidence-rebased/review.yaml
    sha256: e9a8c02903330c850c4af2a3aedf7ebc2b0bbb2e02496ed42f4a70b54e3ce68a
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.245555f695
  path: data/habitats/aquatic/adjacent_soil.yaml
  label: thermal spring runoff channel adjacent soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Proposed mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level grounding decision
scope:
  description: The current and standalone projected thermal spring runoff channel
    adjacent soil record, its contributing native source, finding lineage and the
    named Yellowstone mat and light assay.
  selection: Graphless runoff-channel adjacent soil with an open exact-context evidence
    finding.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.245555f695
  exclusions: []
checks:
- check_id: C1
  name: validate
  command: just validate data/habitats/aquatic/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation of the named target.
- check_id: C2
  name: validate-strict
  command: just validate-strict data/habitats/aquatic/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation of the named target.
- check_id: C3
  name: validate-causal
  command: just validate-causal .temp/soil-causal-20261210/thermal-lynn1969-c384/proposal/causal_graphs/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation of the named target.
- check_id: C4
  name: validate-strict
  command: just validate-strict .temp/soil-causal-20261210/thermal-lynn1969-c384/proposal/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation of the named target.
- check_id: C5
  name: Complete standalone projection
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  command: uv run python .temp/soil-causal-20261210/project_one_graph_c384.py .temp/soil-causal-20261210/thermal-lynn1969-c384
    .temp/soil-causal-20261210/thermal-lynn1969-c384/assessed-overlay.yaml 4440afec51ba5a38b3ff5829ec81489e9742a9d4ef76aa17031ad739773d04f0
  summary: Earlier proposal check at c384dd71b791. All 3,218 concepts were compared.
    Only the selected owner's causal graph changed.
- check_id: C6
  name: Maintained application and acceptance
  required: true
  status: skipped
  target_ids:
  - habitatmech:GOLD.245555f695
  command: just qc
  summary: This proposal was reviewed through its standalone projection. Maintained
    acceptance follows application.
- check_id: C7
  name: Post-seven context, lineage and native projection
  command: refresh_reviews.py --seven-commit 0b9c7e79e06f6997d006dec3b5c685498a89300d
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: Checked all 30 bound inputs, current native heads, the seven scoped records
    and byte equality of the four private projected records.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/adjacent_soil.yaml
  locator: Entire current generated record
  summary: One reviewed GOLD soil concept retains the native definition, single soil
    parent and verbatim source-path attestation. Current graph coverage is empty.
  accessed_at: '2026-12-15T09:27:04.095194Z'
  support: supports
  snapshot_sha256: ee1f38723973f982262750528fe6ad066e75b1d9e2fdbd95840c3a65f0fa2bce
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/thermal-lynn1969-c384/native-context.json
  locator: Decision 323, definition 691, source parent exclusion 521, source label
    exclusion 380 and GOLD path 1585
  summary: The parent contribution for the runoff channel and the context-dependent
    source synonym are explicitly excluded. One native path node and four independently
    reported BioSamples describe the source inventory. The experimental study supplies
    a new site example.
  accessed_at: '2026-12-15T09:27:04.095194Z'
  support: supports
  snapshot_sha256: 197dca1015b9adc95bc9e1121d5fb945d7fd6186025830441e78b18a77cfc840
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1529-8817.1969.tb02600.x
  locator: pp. 181–183, distribution and experimental methods, Figures 3, 4 and 6
  summary: The field map and collection statement identify the experimental mat northwest
    of Norris Junction. The light treatment increased the measured tracer uptake of
    material from this mat.
  accessed_at: '2026-12-15T09:25:55.817586Z'
  support: supports
  snapshot_sha256: 0b7444427eb4826a85e56baffaffe4322f1e745320d5379fa4412386fd7b6285
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/thermal-lynn1969-c384/primary-source-reading.json
  locator: Independent primary-source reading and direct inspection of rendered figures
  summary: Figure 4 locates the lower edge of the soil-surface mat at the confluence.
    The exact tuft collection positions are unspecified. Figure 6 shows very low dark
    uptake and the highest plotted value at full sunlight, with no reported uncertainty
    bars or replicate counts.
  accessed_at: '2026-12-15T09:27:04.095194Z'
  support: supports
  snapshot_sha256: 1534f4f29ef43b11a1dbf2d4c991d8d454e4390fca215f152b997e8b4f756053
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261211T125646Z-adjacent-soil-evidence-rebased/review.yaml
  locator: The F1 context-parent correction and F3 causal evidence gap
  summary: Prior observations concerned other microbial comparisons, sampling regimes
    or sites with uncertain channel adjacency. The maintained soil genus and resolved
    context-parent issue persist. The source identified here advances F3 to a specific
    proposal.
  accessed_at: '2026-12-15T09:27:04.095194Z'
  support: supports
  snapshot_sha256: e9a8c02903330c850c4af2a3aedf7ebc2b0bbb2e02496ed42f4a70b54e3ce68a
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/thermal-lynn1969-c384/proposal/terminal.json
  locator: Native projection including every complete concept and target-specific
    validator logs
  summary: All other 3,217 complete concepts were preserved and the candidate affects
    only causal_graphs.
  accessed_at: '2026-12-15T09:27:04.095194Z'
  support: supports
  snapshot_sha256: 0da53cba933e79ece1a94f30992bc210d7c274a52f0169f191e74bacac3091f0
- evidence_id: E7
  kind: validation
  reference: .temp/four-live/refreshed/seven-context-rows.json
  locator: row-by-row source comparison
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel
    adjacent soil scientific inputs and projected graph unchanged.
  accessed_at: '2026-12-15T10:35:56.139805Z'
  support: supports
  snapshot_sha256: 632ab422974d1108a3f441fe5b87862498e7fe49f07d265e3812e3d04e2906cd
- evidence_id: E8
  kind: validation
  reference: .temp/four-live/refreshed/adjacent_soil/lineage-delta.json
  locator: current canonical finding heads
  summary: habitatmech-gold.245555f695-context-parent 20261211T125646Z-adjacent-soil-evidence-rebased/F1
    resolved; thermal-runoff-adjacent-soil-causal-evidence-gap 20261211T125646Z-adjacent-soil-evidence-rebased/F3
    open
  accessed_at: '2026-12-15T10:35:56.139805Z'
  support: supports
  snapshot_sha256: 3fab8352aed0da14aedc3d97147eba711db052592dac32a0e605c2b81b4858d8
- evidence_id: E9
  kind: validation
  reference: .temp/four-live/refreshed/native-projection.json
  locator: current native projection
  summary: The post-seven generator reproduced 400c4738b1cde0c3ff37e6ac1db54204b869100bc03314d1f69088d23269d479
    for this owner. Exactly four of 3218 concepts changed in the shared projection.
  accessed_at: '2026-12-15T10:35:56.139805Z'
  support: supports
  snapshot_sha256: 56a39dcdb690daa5f22bf6fccbcafc87e5484502fa83ab0d4763930ef60e0f9b
assessments:
- assessment_id: A1
  area: identity
  topic: A mapped soil-surface mat at a runoff-channel margin
  outcome: supported
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The authors describe mats growing on moist acidic soil. The lower boundary
    of the mat in Figures 3–4 meets two warm effluents. The mapped mat extends inland.
    The habitat therefore underlies part of this mat. The authors explicitly name
    the Norris Junction mat as the material source for the following experiments.
- assessment_id: A2
  area: graph
  topic: Sunlight intensity and radiocarbon uptake by mat tufts
  outcome: supported
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E3
  - E4
  - E6
  summary: Replicate counts are unavailable. The tested material was algal tufts in
    filtered mat water at pH 2.4. The authors used neutral-density filters to attenuate
    sunlight and included darkness. Figure 6 shows increasing uptake across the plotted
    light levels. Radioactivity and chlorophyll were measured on aliquots of the same
    samples and expressed as counts per minute per microgram of chlorophyll.
- assessment_id: A3
  area: scope
  topic: Spatial and taxonomic precision
  outcome: supported
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E3
  - E4
  summary: The study did not identify the collection point of an individual tuft or
    demonstrate sampling at a specific distance from a channel. Reproductive structures
    required for a species determination were absent, and the authors retained Zygogonium
    at genus rank. The measurement concerns photosynthetic uptake in tuft material.
    It does not quantify bulk-soil fixation, a channel-proximity effect, growth or
    an isolated species response. Sylvan Springs is the separate Figure 5 site.
- assessment_id: A4
  area: provenance
  topic: Source metadata and review lineage
  outcome: supported
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The maintained AQUATIC classification follows the GOLD source path and
    the material definition has the sole broader parent ENVO:00001998, soil. The frozen
    vocabulary record has zero occurrence counts. A later inventory separately lists
    four BioSamples and one study across four paths. Neither identifies the historical
    Yellowstone tufts. The existing context-parent correction stays resolved. F3 remains
    open pending application of the assessed graph.
- assessment_id: A5
  area: provenance
  topic: Source changes and finding lineage after the seven regenerated records
  outcome: supported
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the thermal spring runoff channel
    adjacent soil scientific inputs and projected graph unchanged.
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E7
  - E8
  - E9
findings:
- finding_id: F3
  issue_key: thermal-runoff-adjacent-soil-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The source-linked mat light response awaits application
  description: The graphless maintained record omits the experimentally measured light
    response in tufts from a mat partly overlying runoff-adjacent soil. The 1969 paper
    resolves mat identity at the named site and supplies a direct light contrast.
    The exact tuft coordinates, bulk-soil response and any effect of channel proximity
    remain unresolved.
  target_ids:
  - habitatmech:GOLD.245555f695
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Proposed mechanism overlay
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261211T125646Z-adjacent-soil-evidence-rebased
    finding_id: F3
actions:
- action_id: R1
  description: Apply the assessed soil-margin mat graph and inspect the regenerated
    record.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Proposed mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Refresh the current source and lineage bindings, then save the single-target review.
    Preserve the guarded runoff-channel parent exclusion and preserve F1 as resolved.
  - Check the spatial qualifier, genus designation, source-mat statement, vial treatment
    and quantitative units against the original article.
  - Append the actual graph event and one native history of kind other. Force and
    read the target canary, regenerate the corpus and site, and pass applicable maintained
    acceptance checks before changing F3's disposition.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T125646Z-adjacent-soil-evidence-rebased
  relationship: Continues open F3 with a controlled light response and retains the
    resolved F1 channel-parent correction.
limitations:
- The investigators identified the mat used for the experiments but supplied no mapped
  individual tuft sites. Direct sampling of bank soil at a known distance from either
  channel was not demonstrated.
- The plotted uptake is descriptive. The figure reports neither uncertainty bars nor
  a treatment sample size. The authors identified a genus and performed the exposure
  on tufts rather than bulk soil.
- The original was inspected in memory through Wiley. Private figure renderings were
  inspected locally. The historical archive check predates this source commit. Canonical
  persistence and maintained application and acceptance are pending.
links:
- https://doi.org/10.1111/j.1529-8817.1969.tb02600.x
- https://pubmed.ncbi.nlm.nih.gov/27096335/
notes:
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169.
  The current evidence documents the context delta, current finding lineage and four-owner
  native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.
```
