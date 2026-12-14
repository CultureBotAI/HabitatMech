# Farm, meadow, tropical and bulk soils: source transfers and retained graph scope (historical commit 3c42fa4)

- Review: 20261214T055721Z-historical-four-soil-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T05:57:21Z
- Finished UTC: 2026-12-14T05:57:21Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This review preserves the scientific assessment of commit 3c42fa4 from 12 December 2026. Four maintained soil graphs retain fifteen scoped edges after source/status changes. Four GOLD source transfers conserve counts and units; farm and meadow site aliases have related scope. No new graph, finding disposition or completed-enrichment credit is claimed. The matching complete quality run subsequently passed and its full log has now been inspected. No result from the later d44 run is substituted.

## Scope And Provenance

Historical observation of commit 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7. Four complete current soil records, their changed source/status/history fields and unchanged causal graphs, with exact predecessor provenance.

Selection: The four soil owners selected by the frozen source-followup routing ledger at commit 3c42fa4.
Coverage: partial; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native source capture and four-document reproduction | passed | True | ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802 | Observed session 75038 exited zero; exact historical snapshots, four unique source transfers, unchanged graph/PREGO content and native reproduction verified. |
| Strict validation of four current records | passed | True | ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802 | Observed session 84544 exited zero; four files and zero errors. The retained TSV contains its header only. |
| Applied complete corpus reproduction | passed | True | ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802 | Actual applied records lane passed; its command log hashes were rechecked. Four current target hashes still match the captured committed state. |
| Complete committed QC | passed | True | ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802 | Historical run at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7 finished 2026-12-12T18:30:39.755367+00:00 with exit 0: 1303 tests passed, 27 skipped, 1463 histories valid, 3218 records valid and exact corpus/site reproduction. Complete log SHA256 929c0e83180b07eb8cddb1ae5ee74680754c12a7cf23de892927a092bcd7d514 and terminal SHA256 48893bc418c9f427cca0d5455ba0c434fe8698abebc2b1866c897d85a306192e verified. This is the matching historical technical gate, not a fresh biological experiment or current d44 validation. |
| Context citation library retrieval | unavailable | False | ENVO:00005749, ENVO:00005802 | Historical access observation at the original assessment time (2026-12-12T14:34:02Z): Exact local DOI lists returned empty objects. After a read-only probe found the transfer lock released, the farm citation get was started as session 48080 and remains pending. The bulk citation get awaits that sequential operation. No new source file or shared availability is claimed. No fresh retrieval or current shared availability is asserted in this persistence update. |

## Scientific And Domain Assessments

### Material identity, parent and source conservation

identity: supported. Targets: ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802.

Current source routing is consistent with the soil hierarchy and sampled-medium corroboration. Counts and units are conserved; the surviving meadow ecosystem remains a separate habitat. Contextual paper identities are verified without claiming a sample-level crosswalk.

### Farm nitrogen-pool intervention

graph: supported. Targets: ENVO:00005749.

One contextual edge and two nitrogen-pool responses retain the amended cropped-soil incubation, acetylene contrast and day-28 scope. They do not identify an organism-specific causal mediator.

### Meadow drought and tracer response

graph: supported. Targets: ENVO:00005761.

One contextual edge and three drought responses retain the constructed mesocosm and carbon-pool distinctions. Lower microbial tracer enrichment does not become lower total microbial biomass.

### Tropical glucose timing and carbon accounting

graph: supported. Targets: ENVO:00005778.

Three contextual edges and three measured or calculated responses retain equal total carbon, distinct addition regimes and the 170-day laboratory endpoint. No general field carbon-storage claim is inferred.

### Bulk-soil mesh contrast

graph: supported. Targets: ENVO:00005802.

One contextual edge and one third-harvest nitrogen-loss response retain the root-excluding mesh contrast. Neither a significant soil-organic-matter response for this contrast nor a specific nitrogen-loss route is asserted.

### Association and derived status

evidence: supported. Targets: ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802.

The 461, 232, 29 and 2036 TAXON PREGO assertions and ranked annotations remain source associations. They are not combined with ORGANISM or STRAIN counts and are not experimental mediators. REVIEWED is derived from item decisions, not granted by this assessment.

### Remaining review scope and full QC

completeness: unknown. Targets: ENVO:00005749, ENVO:00005761, ENVO:00005778, ENVO:00005802.

The retained examples have bounded primary-source support. Exhaustive mechanisms, raw taxon correspondence and the complete current QC outcome are outside the established result.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Four whole current records; exact current-versus-reviewed semantic deltas | supports | Farm, meadow, tropical and bulk soil retain their four graphs and fifteen edges, complete PREGO attestations and twenty-five ranked taxon annotations each. Their changes are source routing, mapping status, history and, for farm and meadow, related site aliases. The compared historical target hashes match the actual earlier review snapshots; a working-tree review base alone would omit then-uncommitted graphs. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Four exact historical-to-current source transfers | supports | Farm preserves 113 ORGANISM assertions; direct Meadow preserves one ORGANISM assertion and its two-node note; unclassified Meadow preserves the absence of a count from a zero-organism raw row; Bulk soil preserves one ORGANISM assertion. Every exact source path occurs once in the current corpus. The separate meadow ecosystem survives with its 52-STRAIN BacDive attestation. |
| E3 | data/raw/gold_path_triads.tsv; Selected native decisions, ontology rows, typed synonyms and nine normalized triad rows | supports | All current owners retain soil as their broader parent. Soil-branch Farm and Meadow aliases are related, not exact site/material synonyms. Normalized complete MIxS samples support meadow medium in 25 samples from three studies and bulk medium in 15 samples from two studies; farm soil is the leading medium at share 0.66 in 29 samples from two studies. Normalization removes interior Unclassified levels and cannot apportion samples among GOLD nodes. These are sampled-medium corroboration, not organism counts or evidence of mechanisms. |
| E4 | reviews/structured/; Three exact predecessor reviews listed in links and captured inputs; evidence and limitations reread | supports | The earlier graph assessments and original Methods reading remain applicable to unchanged graph bytes. No predecessor finding affects these four targets. Findings about other targets in the broader predecessor batches are outside this follow-up and receive no new disposition. |
| E5 | https://doi.org/10.1111/j.1462-2920.2009.01891.x; Retained Jia 2009 PDF; Figure 1 on page 1660 re-inspected | supports | At day 28 in NH4HCO3-amended soil, acetylene treatment retains lower nitrate and higher ammonium than the corresponding no-acetylene condition, with different significance letters. The graph keeps the sampled 40–50 cm cropped soil and incubation intervention. Chemical endpoints use three incubation replicates; pooled molecular measurements do not provide additional biological replication. |
| E6 | https://doi.org/10.3389/fpls.2018.01593; Retained Karlowsky 2018 PDF; Table 3 and Figure 2 on pages 9–10 re-inspected | supports | Drought retains increased extractable organic carbon, higher tracer enrichment in that pool and lower tracer enrichment of microbial biomass in the constructed meadow-soil mesocosms. Total microbial biomass carbon does not differ significantly. The six-replicate measurements and differing pulse-label timings prevent interpreting the tracer decrease as loss of total microbial biomass or comparing absolute tracer uptake between drought and recovery cohorts. |
| E7 | https://doi.org/10.1111/gcb.12458; Retained Qiao 2014 PDF; Methods, Figure 1, Results and net-carbon calculations | supports | Equal total glucose carbon, four replicate incubations and 170-day treatment duration remain essential. The tropical-soil Results report greater final glucose-derived CO2 under monthly additions, greater cumulative priming under the single addition, and higher final net carbon balance under weekly than single addition. Net balance is calculated from isotope-partitioned losses and retained glucose carbon; it is not measured stable field sequestration. Main-text contrasts were reread; supporting Tables S1–S3 remain unavailable. |
| E8 | https://doi.org/10.1038/s41467-019-11993-1; Retained original JATS and Figure 2; third-harvest panel b and caption re-inspected | supports | The 50 micrometre and 1 micrometre treatments both exclude roots. The former permits hyphal ingrowth and has greater third-harvest nitrogen loss in Figure 2b; the corresponding soil-organic-matter contrast shares a significance letter and is not used as an effect. The intervention combines mesh and access differences at one field site. The reporting summary does not resolve exact per-harvest replication or establish field randomization. Nitrogen loss route and a specific fungal mechanism remain unidentified. |
| E9 | https://link.springer.com/article/10.1007/s11356-014-3354-1; Publisher title and abstract; PubMed identity cross-check | supports | PMID 25065481 matches the cited DOI and the profenofos study using organisms enriched from contaminated chili farm soil. This supports the material context of the farm citation; enrichment-culture outcomes do not identify the frozen GOLD sample set or add a farm-soil mechanism. |
| E10 | https://www.ars.usda.gov/research/publications/publication/?seqNo115=340587; USDA ARS publication record and technical abstract; PubMed identity cross-check | supports | PMID 30058369 matches DOI 10.1139/cjm-2018-0134 and the long-term organic/conventional bulk-soil management study. The abstract supports bulk-soil context but supplies neither an exact GOLD sample crosswalk nor measured gas-flux mediation for the maintained mesh experiment. |
| E11 | src/habitatmech/seed.py; Actual native generation and applied full-corpus reproduction | supports | The four native documents reproduce exactly. The previous applied records lane passed complete corpus reproduction, and these four target bytes remain unchanged by the eighteen-owner application. Strict validation of these four current records exited zero with no errors. These are representation and reproduction checks, not scientific proof. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or complete mechanism coverage.
- Earlier full Methods and source assessments are reused. Renewed reading is limited to the named original figures, table, captions and Results; it is not a fresh complete-paper review.
- Qiao supporting Tables S1–S3 remain unavailable. Adamczyk per-harvest replication and field randomization remain unresolved. These limits are preserved in the maintained graph notes.
- The separate mapping citations were checked through publisher, PubMed metadata and USDA abstract views. They do not establish membership in the exact GOLD organism sets and add no causal edge.
- PREGO taxa remain associations and have not received a new individual accession or characteristic-presence audit.
- Retained source files were hash-verified. Their earlier local-import and pending-publication receipts are historical observations; no fresh publication or sharing is claimed.
- The historical complete QC run at 3c42fa4 passed after the original assessment. The later d44 run is separate. This remains a scoped partial scientific review, without whole-goal completion or external issue mutation.
- All uses of current records or input ownership in the retained scientific assessment refer to the captured historical commit 3c42fa4. Later record changes and current library publication states are outside this update.
- The original private assessment 20261212T143402Z-four-soil-source-and-graph-followup is retained unchanged locally (SHA256 61b9035699a2a1be59f7267f4d82539a2f4651e7a0927af941f1bc34f07ab8ef). The new document updates only identity/timing, historical framing, the matching QC result and access-status scope. Findings, predecessor identities, evidence access dates, scientific assessments, actions and boundary decisions are unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T055721Z-historical-four-soil-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Farm, meadow, tropical and bulk soils: source transfers and retained graph
  scope (historical commit 3c42fa4)'
started_at: '2026-12-14T05:57:21Z'
finished_at: '2026-12-14T05:57:21Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current-record and source-transfer follow-up, with
    retained prior source assessments and renewed selected figure/results reading.
    Not independent peer review. Historical scientific reading is reused through exact
    draft and preview hashes. This update inspects the matching completed quality
    log and corrects persistence wording; it is not a new primary-source or current-d44
    scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: This review preserves the scientific assessment of commit 3c42fa4 from 12
  December 2026. Four maintained soil graphs retain fifteen scoped edges after source/status
  changes. Four GOLD source transfers conserve counts and units; farm and meadow site
  aliases have related scope. No new graph, finding disposition or completed-enrichment
  credit is claimed. The matching complete quality run subsequently passed and its
  full log has now been inspected. No result from the later d44 run is substituted.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil.yaml
    sha256: b5a6972ab11bfe76246151177466dfd9f6c08ea12b0d77c6ad642111b259b9ef
    role: context
  - path: curation/causal_graphs/farm_soil.yaml
    sha256: 61c54831b680e3b1df1ab7babf024f7730c30d0f34bfd2b06e4206c2143cfd92
    role: context
  - path: curation/causal_graphs/meadow_soil.yaml
    sha256: 51302430275aa8e2c38115aa250338ddf8bd4569425ba61af487e8b24388f287
    role: context
  - path: curation/causal_graphs/tropical_soil.yaml
    sha256: a5bd81902bc785c2a8c560a1ed9514e86623daaaece0fe82a1e7e2105c19896a
    role: context
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: 86fe7b9d94a0a7cb9ce0afa089f4842997955e52c499977b006f8219839e77e9
    role: target
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: ba6035e27d9c57c13b475e09868af2cdaa2bb9c4e07a7029609392ecb41bab33
    role: target
  - path: data/habitats/terrestrial/meadow_ecosystem.yaml
    sha256: 7ca45b926b2606993587f488705e42a4140aba120ea50d0a9758cb3e787f58e1
    role: context
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: 894f30ec5c482eafb476200afcdb330353b70b2fbe81caa8f480f5e5868a846e
    role: target
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: 060bd6c9113e7e43f6282ebbb1c398651736c735a672cb263fd8678debca3ebf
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
  - path: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
    sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
    role: context
  - path: reviews/structured/20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment/review.yaml
    sha256: ac81cbc8de1b52597a914fd2cdcaf1aa522c0cca591aeabb4ffead62ad008285
    role: context
  - path: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
    sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00005749
  path: data/habitats/terrestrial/farm_soil.yaml
  label: farm soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Unchanged causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
- target_id: ENVO:00005761
  path: data/habitats/terrestrial/meadow_soil.yaml
  label: meadow soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Unchanged causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
- target_id: ENVO:00005778
  path: data/habitats/terrestrial/tropical_soil.yaml
  label: tropical soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Unchanged causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
- target_id: ENVO:00005802
  path: data/habitats/terrestrial/bulk_soil.yaml
  label: bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Unchanged causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
scope:
  description: Historical observation of commit 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
    Four complete current soil records, their changed source/status/history fields
    and unchanged causal graphs, with exact predecessor provenance.
  selection: The four soil owners selected by the frozen source-followup routing ledger
    at commit 3c42fa4.
  coverage: partial
  population_size: 4
  reviewed_target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  exclusions:
  - target: Other owners and predecessor findings
    reason: Historical source owners are context for migration only; broader predecessor
      batches contain other habitats and findings not reassessed here.
  - target: Exhaustive mechanisms and individual raw taxon verification
    reason: Current graph examples and source routing are assessed, without claiming
      complete ecological coverage or independent verification of each unchanged taxon
      association.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Four whole current records; exact current-versus-reviewed semantic deltas
  summary: Farm, meadow, tropical and bulk soil retain their four graphs and fifteen
    edges, complete PREGO attestations and twenty-five ranked taxon annotations each.
    Their changes are source routing, mapping status, history and, for farm and meadow,
    related site aliases. The compared historical target hashes match the actual earlier
    review snapshots; a working-tree review base alone would omit then-uncommitted
    graphs.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 1db18b4f31456673c46228397dbf0023f9a6b2c684a879b20880736be7905c5c
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Four exact historical-to-current source transfers
  summary: Farm preserves 113 ORGANISM assertions; direct Meadow preserves one ORGANISM
    assertion and its two-node note; unclassified Meadow preserves the absence of
    a count from a zero-organism raw row; Bulk soil preserves one ORGANISM assertion.
    Every exact source path occurs once in the current corpus. The separate meadow
    ecosystem survives with its 52-STRAIN BacDive attestation.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: fbf0faeb1189d7eadc3f53b012ee3fc0c20e15df29326caa45836b7fc9b08a19
- evidence_id: E3
  kind: authority
  reference: data/raw/gold_path_triads.tsv
  locator: Selected native decisions, ontology rows, typed synonyms and nine normalized
    triad rows
  summary: All current owners retain soil as their broader parent. Soil-branch Farm
    and Meadow aliases are related, not exact site/material synonyms. Normalized complete
    MIxS samples support meadow medium in 25 samples from three studies and bulk medium
    in 15 samples from two studies; farm soil is the leading medium at share 0.66
    in 29 samples from two studies. Normalization removes interior Unclassified levels
    and cannot apportion samples among GOLD nodes. These are sampled-medium corroboration,
    not organism counts or evidence of mechanisms.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 68ddc998fe61a2aa6b6b80fc7e1838cdc76f32a48fe32561f62a92dda35900ca
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/
  locator: Three exact predecessor reviews listed in links and captured inputs; evidence
    and limitations reread
  summary: The earlier graph assessments and original Methods reading remain applicable
    to unchanged graph bytes. No predecessor finding affects these four targets. Findings
    about other targets in the broader predecessor batches are outside this follow-up
    and receive no new disposition.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 6701b5c0652fc13d25ead7e5836d2f1809fb90815e900fb21fb6ec72b002a1e2
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.01891.x
  locator: Retained Jia 2009 PDF; Figure 1 on page 1660 re-inspected
  summary: At day 28 in NH4HCO3-amended soil, acetylene treatment retains lower nitrate
    and higher ammonium than the corresponding no-acetylene condition, with different
    significance letters. The graph keeps the sampled 40–50 cm cropped soil and incubation
    intervention. Chemical endpoints use three incubation replicates; pooled molecular
    measurements do not provide additional biological replication.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 79628c0ce084873adba0c7125c89b20c3c96b52d9680930df782e98688135a58
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2018.01593
  locator: Retained Karlowsky 2018 PDF; Table 3 and Figure 2 on pages 9–10 re-inspected
  summary: Drought retains increased extractable organic carbon, higher tracer enrichment
    in that pool and lower tracer enrichment of microbial biomass in the constructed
    meadow-soil mesocosms. Total microbial biomass carbon does not differ significantly.
    The six-replicate measurements and differing pulse-label timings prevent interpreting
    the tracer decrease as loss of total microbial biomass or comparing absolute tracer
    uptake between drought and recovery cohorts.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 75db62bab7b9078c5440f5c41586ec527740f18127cdbc35b4dc98cb3a4d4b25
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: Retained Qiao 2014 PDF; Methods, Figure 1, Results and net-carbon calculations
  summary: Equal total glucose carbon, four replicate incubations and 170-day treatment
    duration remain essential. The tropical-soil Results report greater final glucose-derived
    CO2 under monthly additions, greater cumulative priming under the single addition,
    and higher final net carbon balance under weekly than single addition. Net balance
    is calculated from isotope-partitioned losses and retained glucose carbon; it
    is not measured stable field sequestration. Main-text contrasts were reread; supporting
    Tables S1–S3 remain unavailable.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Retained original JATS and Figure 2; third-harvest panel b and caption
    re-inspected
  summary: The 50 micrometre and 1 micrometre treatments both exclude roots. The former
    permits hyphal ingrowth and has greater third-harvest nitrogen loss in Figure
    2b; the corresponding soil-organic-matter contrast shares a significance letter
    and is not used as an effect. The intervention combines mesh and access differences
    at one field site. The reporting summary does not resolve exact per-harvest replication
    or establish field randomization. Nitrogen loss route and a specific fungal mechanism
    remain unidentified.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: 1806f6c72d9e7a13f5e9a818b8ce6de1c4146ea5d2831d8166720d8fe3a2f954
- evidence_id: E9
  kind: authority
  reference: https://link.springer.com/article/10.1007/s11356-014-3354-1
  locator: Publisher title and abstract; PubMed identity cross-check
  summary: PMID 25065481 matches the cited DOI and the profenofos study using organisms
    enriched from contaminated chili farm soil. This supports the material context
    of the farm citation; enrichment-culture outcomes do not identify the frozen GOLD
    sample set or add a farm-soil mechanism.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
- evidence_id: E10
  kind: authority
  reference: https://www.ars.usda.gov/research/publications/publication/?seqNo115=340587
  locator: USDA ARS publication record and technical abstract; PubMed identity cross-check
  summary: PMID 30058369 matches DOI 10.1139/cjm-2018-0134 and the long-term organic/conventional
    bulk-soil management study. The abstract supports bulk-soil context but supplies
    neither an exact GOLD sample crosswalk nor measured gas-flux mediation for the
    maintained mesh experiment.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
- evidence_id: E11
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Actual native generation and applied full-corpus reproduction
  summary: The four native documents reproduce exactly. The previous applied records
    lane passed complete corpus reproduction, and these four target bytes remain unchanged
    by the eighteen-owner application. Strict validation of these four current records
    exited zero with no errors. These are representation and reproduction checks,
    not scientific proof.
  accessed_at: '2026-12-12T14:34:02Z'
  support: supports
  snapshot_sha256: ec98a4437387b4bebe6aa3de13913aaf8ce031674e4a4b417b3108030e53dce0
checks:
- check_id: C1
  name: Native source capture and four-document reproduction
  command: uv run python .temp/soil-causal-20261210/capture_four_source_followups_3c42fa4.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  summary: Observed session 75038 exited zero; exact historical snapshots, four unique
    source transfers, unchanged graph/PREGO content and native reproduction verified.
- check_id: C2
  name: Strict validation of four current records
  command: uv run python scripts/validate_strict.py data/habitats/terrestrial/farm_soil.yaml
    data/habitats/terrestrial/meadow_soil.yaml data/habitats/terrestrial/tropical_soil.yaml
    data/habitats/terrestrial/bulk_soil.yaml --workers 4 --out .temp/soil-causal-20261210/four-source-target-strict.tsv
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  summary: Observed session 84544 exited zero; four files and zero errors. The retained
    TSV contains its header only.
- check_id: C3
  name: Applied complete corpus reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  summary: Actual applied records lane passed; its command log hashes were rechecked.
    Four current target hashes still match the captured committed state.
- check_id: C4
  name: Complete committed QC
  command: just qc
  status: passed
  required: true
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  summary: 'Historical run at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7 finished 2026-12-12T18:30:39.755367+00:00
    with exit 0: 1303 tests passed, 27 skipped, 1463 histories valid, 3218 records
    valid and exact corpus/site reproduction. Complete log SHA256 929c0e83180b07eb8cddb1ae5ee74680754c12a7cf23de892927a092bcd7d514
    and terminal SHA256 48893bc418c9f427cca0d5455ba0c434fe8698abebc2b1866c897d85a306192e
    verified. This is the matching historical technical gate, not a fresh biological
    experiment or current d44 validation.'
  exit_code: 0
- check_id: C5
  name: Context citation library retrieval
  status: unavailable
  required: false
  target_ids:
  - ENVO:00005749
  - ENVO:00005802
  summary: 'Historical access observation at the original assessment time (2026-12-12T14:34:02Z):
    Exact local DOI lists returned empty objects. After a read-only probe found the
    transfer lock released, the farm citation get was started as session 48080 and
    remains pending. The bulk citation get awaits that sequential operation. No new
    source file or shared availability is claimed. No fresh retrieval or current shared
    availability is asserted in this persistence update.'
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity, parent and source conservation
  outcome: supported
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E3
  - E9
  - E10
  summary: Current source routing is consistent with the soil hierarchy and sampled-medium
    corroboration. Counts and units are conserved; the surviving meadow ecosystem
    remains a separate habitat. Contextual paper identities are verified without claiming
    a sample-level crosswalk.
- assessment_id: A2
  area: graph
  topic: Farm nitrogen-pool intervention
  outcome: supported
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E4
  - E5
  summary: One contextual edge and two nitrogen-pool responses retain the amended
    cropped-soil incubation, acetylene contrast and day-28 scope. They do not identify
    an organism-specific causal mediator.
- assessment_id: A3
  area: graph
  topic: Meadow drought and tracer response
  outcome: supported
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E1
  - E4
  - E6
  summary: One contextual edge and three drought responses retain the constructed
    mesocosm and carbon-pool distinctions. Lower microbial tracer enrichment does
    not become lower total microbial biomass.
- assessment_id: A4
  area: graph
  topic: Tropical glucose timing and carbon accounting
  outcome: supported
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E4
  - E7
  summary: Three contextual edges and three measured or calculated responses retain
    equal total carbon, distinct addition regimes and the 170-day laboratory endpoint.
    No general field carbon-storage claim is inferred.
- assessment_id: A5
  area: graph
  topic: Bulk-soil mesh contrast
  outcome: supported
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E1
  - E4
  - E8
  summary: One contextual edge and one third-harvest nitrogen-loss response retain
    the root-excluding mesh contrast. Neither a significant soil-organic-matter response
    for this contrast nor a specific nitrogen-loss route is asserted.
- assessment_id: A6
  area: evidence
  topic: Association and derived status
  outcome: supported
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E3
  - E11
  summary: The 461, 232, 29 and 2036 TAXON PREGO assertions and ranked annotations
    remain source associations. They are not combined with ORGANISM or STRAIN counts
    and are not experimental mediators. REVIEWED is derived from item decisions, not
    granted by this assessment.
- assessment_id: A7
  area: completeness
  topic: Remaining review scope and full QC
  outcome: unknown
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  - ENVO:00005778
  - ENVO:00005802
  evidence_ids:
  - E4
  - E11
  summary: The retained examples have bounded primary-source support. Exhaustive mechanisms,
    raw taxon correspondence and the complete current QC outcome are outside the established
    result.
findings: []
actions: []
limitations:
- Same-agent partial review, not independent peer review or complete mechanism coverage.
- Earlier full Methods and source assessments are reused. Renewed reading is limited
  to the named original figures, table, captions and Results; it is not a fresh complete-paper
  review.
- Qiao supporting Tables S1–S3 remain unavailable. Adamczyk per-harvest replication
  and field randomization remain unresolved. These limits are preserved in the maintained
  graph notes.
- The separate mapping citations were checked through publisher, PubMed metadata and
  USDA abstract views. They do not establish membership in the exact GOLD organism
  sets and add no causal edge.
- PREGO taxa remain associations and have not received a new individual accession
  or characteristic-presence audit.
- Retained source files were hash-verified. Their earlier local-import and pending-publication
  receipts are historical observations; no fresh publication or sharing is claimed.
- The historical complete QC run at 3c42fa4 passed after the original assessment.
  The later d44 run is separate. This remains a scoped partial scientific review,
  without whole-goal completion or external issue mutation.
- All uses of current records or input ownership in the retained scientific assessment
  refer to the captured historical commit 3c42fa4. Later record changes and current
  library publication states are outside this update.
links:
- reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
- reviews/structured/20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment/review.yaml
- reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
- https://pubmed.ncbi.nlm.nih.gov/25065481/
- https://pubmed.ncbi.nlm.nih.gov/30058369/
notes:
- The original private assessment 20261212T143402Z-four-soil-source-and-graph-followup
  is retained unchanged locally (SHA256 61b9035699a2a1be59f7267f4d82539a2f4651e7a0927af941f1bc34f07ab8ef).
  The new document updates only identity/timing, historical framing, the matching
  QC result and access-status scope. Findings, predecessor identities, evidence access
  dates, scientific assessments, actions and boundary decisions are unchanged.
```
