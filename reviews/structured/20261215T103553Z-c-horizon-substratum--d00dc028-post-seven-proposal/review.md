# Field wetting of a named tropical forest soil C horizon

- Review: 20261215T103553Z-c-horizon-substratum--d00dc028-post-seven-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:32:59.957195Z
- Finished UTC: 2026-12-15T10:35:53.310454Z
- Reviewer: Codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A field infiltration test recorded delayed wetting in the interior of a gravelly C horizon in Costa Rican cloud forest. The private graph captures the site-specific physical response. The existing joint microbial evidence finding retains its open status and its two targets. curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon scientific inputs and projected graph unchanged.

## Scope And Provenance

Whole current and projected C-horizon records, the published hydrology comparison as inspected by the source reviewer, and native lineage relevant to that target.

Selection: Graphless tropical forest C horizon. The E horizon is context for earlier joint findings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. The retained log reports successful validation. |
| validate-strict | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. The retained log reports successful validation. |
| validate-causal | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. The retained log reports successful validation. |
| validate-strict | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. The retained log reports successful validation. |
| Standalone full-corpus projection | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. All 3,218 concepts were compared. Only the C-horizon graph changed. |
| Combined prospective generation | passed | True | habitatmech:GOLD.c1dd680dc7 | Earlier proposal check at c384dd71b791. The C-horizon record matches its standalone output. The composed corpus preserves all 90 earlier prospective records and the current 13. The plan projects 91 active changed owners, 79 graph events and 169 histories. |
| Maintained application and acceptance | skipped | True | habitatmech:GOLD.c1dd680dc7 | This review covers a private candidate. Full acceptance of the maintained graph follows application. |
| Post-seven context, lineage and native projection | passed | True | habitatmech:GOLD.c1dd680dc7 | Checked all 32 bound inputs, current native heads, the seven scoped records and byte equality of the four private projected records. |

## Scientific And Domain Assessments

### A named C horizon in a tropical forest

identity: supported. Targets: habitatmech:GOLD.c1dd680dc7.

The hydrology study sampled volcanic soil beneath the San Gerardo tropical montane cloud forest in Costa Rica. The authors place the 25 cm probe within a gravelly C layer between the Bw and buried Ab horizons. The explicit designation establishes the sampled horizon. The curated habitat definition also allows C horizons with other lithologies and depths.

### An intervention with a repeated physical measurement

graph: supported. Targets: habitatmech:GOLD.c1dd680dc7.

During a March 2004 dry spell the researchers applied water under a surface tension-disc infiltrometer and repeatedly measured volumetric water content directly below it. The graph links the C habitat to the 25 cm measurement and sustained application to its delayed rise. The comparison is between early and later readings during one wetting sequence.

### Field design and interpretation of Figure 5

quantity: supported. Targets: habitatmech:GOLD.c1dd680dc7.

Methods report 30 mm applied over 270 minutes with successive supply heads of −15, −10 and −5 cm and readings every five minutes. The Figure 5 caption identifies the displayed infiltration curves with −5 cm. The five-location mean at 25 cm begins rising around 120 minutes and flattens near 180 minutes. Error bars belong to infiltration rate. Site-specific lag times and a concurrent unwatered comparison are unavailable.

### Distinct field and microbial evidence

scope: supported. Targets: habitatmech:GOLD.c1dd680dc7.

The field study measured water content. Its results do not quantify microbial activity or lateral transport. The preserved joint E/C microbial finding concerns an incubation with no clear respiration trend. The E-only kaolinite example has a different substrate preparation and endpoint. This review introduces one C-specific finding about field hydrology.

### Native source fields and private proposal

provenance: supported. Targets: habitatmech:GOLD.c1dd680dc7.

The proposed output retains the minted identifier, REVIEWED and UNGROUNDED statuses, sole ENVO:03600030 soil-horizon genus and one GOLD attestation. The unqualified source label stays in that attestation. The source row has zero organism, study and BioSample counts, and the selected path has no matches in the frozen BioSample, triad or study tables. No organism or environmental measurement is imported into the native inventories.

### Source changes and finding lineage after the seven regenerated records

provenance: supported. Targets: habitatmech:GOLD.c1dd680dc7.

curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon scientific inputs and projected graph unchanged.

## Findings

### F1: The measured C-horizon wetting response awaits application

minor / open / confirmed; issue key: tropical-c-tobon2021-infiltration-response-unrepresented.

The current record lacks a field example of water movement into an explicitly identified gravelly C horizon under a tropical forest. The candidate represents the measurement location and wetting trajectory during a surface infiltration test.

## Recommended Actions And Acceptance Checks

### R1

Apply the assessed C-horizon hydrology graph and inspect its generated output.

- Refresh the source capture and finding heads, then save the scoped review. Preserve the previous joint C/E findings with both original targets.
- Retain the 25 cm interior probe, five-location mean, within-sequence comparison and approximate timings. Keep the response specific to the field application and measured water content.
- Append the actual graph event and native history, run a forced canary and inspect the complete C-horizon record, then regenerate the corpus and site and run the acceptance checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml; Entire current C-horizon record | supports | The minted, reviewed and ungrounded material has the soil-horizon genus and one path-specific GOLD attestation. It has no graph. |
| E2 | .temp/soil-causal-20261210/tropical-c-tobon2021-c384/native-context.json; Exact primary input records for the generated habitat | supports | The ITEM decision at row 1103 confirms the ungrounded identity. Definition row 357 supplies the diagnostic criteria, genus and scoped synonym. The exact parent and source-label exclusions reproduce. GOLD row 1700 supplies zero counts and the exact tropical forest path. |
| E3 | https://doi.org/10.1002/hyp.14426; Methods p. 5, Results §4.3 pp. 7–8, Figure 5 and caption p. 11 | supports | The source reviewer inspected the licensed article in memory and read the original figure. At five locations, the mean 25 cm trace in the gravelly C layer rose during sustained surface application. The hash identifies the original PDF inspected. |
| E4 | .temp/soil-causal-20261210/tropical-horizon-new-source-c384/reading.yaml; Delegated source reading, DOI 10.1002/hyp.14426 | supports | The original Figure 5 and sampling and infiltration methods support an approximately 120-minute delay and flattening around 180 minutes in the mean interior C-layer water-content trace. The reading records distinct interface probes and the limits on controls and uncertainty. |
| E5 | reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml; Joint E/C F1 for the five-matric-potential incubation | supports | The study assessed in this earlier review reported no clear respiration trend for either horizon. It supplied a joint, open microbial evidence finding. Positive results in Bh material were outside both target horizons. |
| E6 | .temp/soil-causal-20261210/tropical-c-tobon2021-c384/finding-head-reading.json; Verified complete current selected issue families | supports | The native archive aggregation selected three resolved major families and one open minor family. The resolved parent and citation issues and the open respiration issue have joint C/E scope. Only the resolved definition issue is C-specific. |
| E7 | .temp/soil-causal-20261210/tropical-c-tobon2021-c384/proposal/terminal.json; Standalone native projection and complete-concept comparison | supports | Only the causal_graphs field of the current C-horizon record changes under the candidate. All other 3,217 complete concepts reproduce identically. |
| E8 | .temp/soil-causal-20261210/tropical-c-tobon2021-c384/composed/terminal.json; Prospective corpus, composed with earlier queued owners | supports | The C-horizon record matches its standalone output. The composed corpus preserves all 90 earlier prospective records and the current 13. The plan projects 91 active changed owners, 79 graph events and 169 histories. |
| E9 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml; Current E-horizon graph and separate E-only finding history | supports | The E-horizon graph records a physicochemical kaolinite treatment in columns made from calcined E material. That separate E-only finding was resolved. The E record remains outside this single-target proposal. |
| E10 | .temp/four-live/refreshed/seven-context-rows.json; row-by-row source comparison | supports | curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon scientific inputs and projected graph unchanged. |
| E11 | .temp/four-live/refreshed/c_horizon_substratum__d00dc028/lineage-delta.json; current canonical finding heads | supports | tropical-c-overrestrictive-definition 20261211T043621Z-tropical-ec-horizons-applied-identity/F3 resolved; tropical-ec-context-forest-parents 20261211T043621Z-tropical-ec-horizons-applied-identity/F1 resolved; tropical-ec-unrelated-citation-pair 20261211T043621Z-tropical-ec-horizons-applied-identity/F2 resolved; tropical-ce-horizons-causal-evidence-gap 20261212T022114Z-tropical-ce-horizons-bounded-evidence/F1 open |
| E12 | .temp/four-live/refreshed/native-projection.json; current native projection | supports | The post-seven generator reproduced 31d374496b97f0fff076d0823de3d2c97864504229ef2fb3eb28d46c50845858 for this owner. Exactly four of 3218 concepts changed in the shared projection. |

## Limits And Additional Notes

- The original PDF and Figure 5 were inspected in memory by the source reviewer. The record reviewer relied on the source-bound reading receipt for paper-level details. Shared-library retrieval exited 1 and the catalog returned an empty result. The team did not retain or publish a PDF.
- The response trace is averaged across five field locations. No concurrent untreated control, site-specific lag estimates or error bars for the moisture trajectory are supplied. Timing is approximate.
- The methods and figure differ in their descriptions of the 35 cm interface. The candidate uses only the unambiguous 25 cm C-horizon measurement.
- The graph describes physical changes in one studied setting. Convincing lateral-flow, microbial, taxon or protein responses would require additional measurements.
- Canonical persistence, maintained history, regeneration and acceptance of the private proposal remain pending. The native archive check used for finding aggregation predates the source revision.
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169. The current evidence documents the context delta, current finding lineage and four-owner native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T103553Z-c-horizon-substratum--d00dc028-post-seven-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: Field wetting of a named tropical forest soil C horizon
started_at: '2026-12-15T10:32:59.957195Z'
finished_at: '2026-12-15T10:35:53.310454Z'
reviewer:
  identity: Codex
  kind: agent
  model: gpt-6.2-astra
  independence: self_review
  independence_basis: The source reviewer inspected the licensed original and Figure
    5. The record reviewer compared that reading with the current record, candidate
    overlay, private projections and prior finding records.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A field infiltration test recorded delayed wetting in the interior of a gravelly
  C horizon in Costa Rican cloud forest. The private graph captures the site-specific
  physical response. The existing joint microbial evidence finding retains its open
  status and its two targets. curation/gold_parent_exclusions.tsv added 1 row(s) and
  removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519
  for Environmental > Terrestrial > Deep subsurface > Oil well. curation/record_annotation_corrections.tsv
  added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
  to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
  to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon
  scientific inputs and projected graph unchanged.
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
  - path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    sha256: db113173afeaa1b1f91e682d059f774a2b482aa71ee68c7c06bfb4e1354b8764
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
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: 6a1ad4dda36afb0fae5e43a831e849095c2fd27bd824be3c200bc467b98d5e14
    role: target
  - path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
    sha256: a7897468a9c5ce1ba01100bb879be03a8b9363981f3115c747d181c9a169da94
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
  - path: reviews/structured/20261211T041829Z-tropical-ec-horizons-identity-evidence-audit/review.yaml
    sha256: ef9dea49b13fdd277d91b709c7b6b11bc8f20fd01ee66ba78455df6768a1c9f1
    role: context
  - path: reviews/structured/20261211T043621Z-tropical-ec-horizons-applied-identity/review.yaml
    sha256: 703106d00ce4433a13bd97a61cbcfa11fcca2a2dcb7bbf1e4891fb2388aa2c3f
    role: context
  - path: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
    sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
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
- target_id: habitatmech:GOLD.c1dd680dc7
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  label: tropical forest soil C horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Prospective C-horizon mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current ITEM confirmation of UNGROUNDED
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native horizon definition and exact curated synonym
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Excluded context parent for this exact GOLD path
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Guarded omission of bare GOLD leaf from exact synonyms
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact GOLD source node, path and zero source counts
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Label and definition for the retained soil-horizon genus
scope:
  description: Whole current and projected C-horizon records, the published hydrology
    comparison as inspected by the source reviewer, and native lineage relevant to
    that target.
  selection: Graphless tropical forest C horizon. The E horizon is context for earlier
    joint findings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
  exclusions: []
checks:
- check_id: C1
  name: validate
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation.
- check_id: C2
  name: validate-strict
  command: just validate-strict data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation.
- check_id: C3
  name: validate-causal
  command: just validate-causal .temp/soil-causal-20261210/tropical-c-tobon2021-c384/proposal/causal_graphs/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation.
- check_id: C4
  name: validate-strict
  command: just validate-strict .temp/soil-causal-20261210/tropical-c-tobon2021-c384/proposal/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. The retained log reports successful
    validation.
- check_id: C5
  name: Standalone full-corpus projection
  command: uv run python .temp/soil-causal-20261210/tropical-c-tobon2021-c384/project.py
    0df25c46f0dff56cdeb878cd50e1a1e64da64b5d0496a96d767c6d8d41fb2eb4
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. All 3,218 concepts were compared.
    Only the C-horizon graph changed.
- check_id: C6
  name: Combined prospective generation
  command: uv run python .temp/soil-causal-20261210/compose_graph_after_queue_c384.py
    .temp/soil-causal-20261210/queued103-plan-index-c384.json .temp/soil-causal-20261210/tropical-c-tobon2021-c384/proposal/terminal.json
    --queue-sha dccb6a3e4afe7e19aa145ed9349fe8f13c7aa3e47193b746268d76626bb13a98
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Earlier proposal check at c384dd71b791. The C-horizon record matches its
    standalone output. The composed corpus preserves all 90 earlier prospective records
    and the current 13. The plan projects 91 active changed owners, 79 graph events
    and 169 histories.
- check_id: C7
  name: Maintained application and acceptance
  command: just qc
  required: true
  status: skipped
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: This review covers a private candidate. Full acceptance of the maintained
    graph follows application.
- check_id: C8
  name: Post-seven context, lineage and native projection
  command: refresh_reviews.py --seven-commit 0b9c7e79e06f6997d006dec3b5c685498a89300d
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: Checked all 32 bound inputs, current native heads, the seven scoped records
    and byte equality of the four private projected records.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  locator: Entire current C-horizon record
  summary: The minted, reviewed and ungrounded material has the soil-horizon genus
    and one path-specific GOLD attestation. It has no graph.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: 6a1ad4dda36afb0fae5e43a831e849095c2fd27bd824be3c200bc467b98d5e14
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-c-tobon2021-c384/native-context.json
  locator: Exact primary input records for the generated habitat
  summary: The ITEM decision at row 1103 confirms the ungrounded identity. Definition
    row 357 supplies the diagnostic criteria, genus and scoped synonym. The exact
    parent and source-label exclusions reproduce. GOLD row 1700 supplies zero counts
    and the exact tropical forest path.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: e34d70ab1feeb0f2642b43142b61ce3a62b1caa4d0ffe8a966657c2ed173d062
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.14426
  locator: Methods p. 5, Results §4.3 pp. 7–8, Figure 5 and caption p. 11
  summary: The source reviewer inspected the licensed article in memory and read the
    original figure. At five locations, the mean 25 cm trace in the gravelly C layer
    rose during sustained surface application. The hash identifies the original PDF
    inspected.
  accessed_at: '2026-12-15T08:50:24Z'
  support: supports
  snapshot_sha256: a395a5ce73b94b3ad5984903d22188e62107c6a8f66889786a0ce1f4f0f4212a
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-horizon-new-source-c384/reading.yaml
  locator: Delegated source reading, DOI 10.1002/hyp.14426
  summary: The original Figure 5 and sampling and infiltration methods support an
    approximately 120-minute delay and flattening around 180 minutes in the mean interior
    C-layer water-content trace. The reading records distinct interface probes and
    the limits on controls and uncertainty.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: 27f54d21dfbbd271191898d2cbf2b03a84261daee7f260254ec8f63364e18374
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
  locator: Joint E/C F1 for the five-matric-potential incubation
  summary: The study assessed in this earlier review reported no clear respiration
    trend for either horizon. It supplied a joint, open microbial evidence finding.
    Positive results in Bh material were outside both target horizons.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-c-tobon2021-c384/finding-head-reading.json
  locator: Verified complete current selected issue families
  summary: The native archive aggregation selected three resolved major families and
    one open minor family. The resolved parent and citation issues and the open respiration
    issue have joint C/E scope. Only the resolved definition issue is C-specific.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: 03551f46c6a30801957bf012e5a47d40c10545fb178b86195bcaed33d087374b
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-c-tobon2021-c384/proposal/terminal.json
  locator: Standalone native projection and complete-concept comparison
  summary: Only the causal_graphs field of the current C-horizon record changes under
    the candidate. All other 3,217 complete concepts reproduce identically.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: 87446b21d40582ae3cc348b49dae7aff6a8e1f9f9e3c82a2a51dccac4a75a346
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-c-tobon2021-c384/composed/terminal.json
  locator: Prospective corpus, composed with earlier queued owners
  summary: The C-horizon record matches its standalone output. The composed corpus
    preserves all 90 earlier prospective records and the current 13. The plan projects
    91 active changed owners, 79 graph events and 169 histories.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: 0638e13298349f86935cae2f3515b4264b8aefe0b13c999d3e10da7beef2be87
- evidence_id: E9
  kind: record_content
  reference: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  locator: Current E-horizon graph and separate E-only finding history
  summary: The E-horizon graph records a physicochemical kaolinite treatment in columns
    made from calcined E material. That separate E-only finding was resolved. The
    E record remains outside this single-target proposal.
  accessed_at: '2026-12-15T08:54:57.934004Z'
  support: supports
  snapshot_sha256: a7897468a9c5ce1ba01100bb879be03a8b9363981f3115c747d181c9a169da94
- evidence_id: E10
  kind: validation
  reference: .temp/four-live/refreshed/seven-context-rows.json
  locator: row-by-row source comparison
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon
    scientific inputs and projected graph unchanged.
  accessed_at: '2026-12-15T10:35:53.310454Z'
  support: supports
  snapshot_sha256: 632ab422974d1108a3f441fe5b87862498e7fe49f07d265e3812e3d04e2906cd
- evidence_id: E11
  kind: validation
  reference: .temp/four-live/refreshed/c_horizon_substratum__d00dc028/lineage-delta.json
  locator: current canonical finding heads
  summary: tropical-c-overrestrictive-definition 20261211T043621Z-tropical-ec-horizons-applied-identity/F3
    resolved; tropical-ec-context-forest-parents 20261211T043621Z-tropical-ec-horizons-applied-identity/F1
    resolved; tropical-ec-unrelated-citation-pair 20261211T043621Z-tropical-ec-horizons-applied-identity/F2
    resolved; tropical-ce-horizons-causal-evidence-gap 20261212T022114Z-tropical-ce-horizons-bounded-evidence/F1
    open
  accessed_at: '2026-12-15T10:35:53.310454Z'
  support: supports
  snapshot_sha256: 7336f7028f569922524d3d6670e43a547add7030ab316cd006e28ab13ed37069
- evidence_id: E12
  kind: validation
  reference: .temp/four-live/refreshed/native-projection.json
  locator: current native projection
  summary: The post-seven generator reproduced 31d374496b97f0fff076d0823de3d2c97864504229ef2fb3eb28d46c50845858
    for this owner. Exactly four of 3218 concepts changed in the shared projection.
  accessed_at: '2026-12-15T10:35:53.310454Z'
  support: supports
  snapshot_sha256: 56a39dcdb690daa5f22bf6fccbcafc87e5484502fa83ab0d4763930ef60e0f9b
assessments:
- assessment_id: A1
  area: identity
  topic: A named C horizon in a tropical forest
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The hydrology study sampled volcanic soil beneath the San Gerardo tropical
    montane cloud forest in Costa Rica. The authors place the 25 cm probe within a
    gravelly C layer between the Bw and buried Ab horizons. The explicit designation
    establishes the sampled horizon. The curated habitat definition also allows C
    horizons with other lithologies and depths.
- assessment_id: A2
  area: graph
  topic: An intervention with a repeated physical measurement
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E3
  - E4
  summary: During a March 2004 dry spell the researchers applied water under a surface
    tension-disc infiltrometer and repeatedly measured volumetric water content directly
    below it. The graph links the C habitat to the 25 cm measurement and sustained
    application to its delayed rise. The comparison is between early and later readings
    during one wetting sequence.
- assessment_id: A3
  area: quantity
  topic: Field design and interpretation of Figure 5
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E3
  - E4
  summary: Methods report 30 mm applied over 270 minutes with successive supply heads
    of −15, −10 and −5 cm and readings every five minutes. The Figure 5 caption identifies
    the displayed infiltration curves with −5 cm. The five-location mean at 25 cm
    begins rising around 120 minutes and flattens near 180 minutes. Error bars belong
    to infiltration rate. Site-specific lag times and a concurrent unwatered comparison
    are unavailable.
- assessment_id: A4
  area: scope
  topic: Distinct field and microbial evidence
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E9
  summary: The field study measured water content. Its results do not quantify microbial
    activity or lateral transport. The preserved joint E/C microbial finding concerns
    an incubation with no clear respiration trend. The E-only kaolinite example has
    a different substrate preparation and endpoint. This review introduces one C-specific
    finding about field hydrology.
- assessment_id: A5
  area: provenance
  topic: Native source fields and private proposal
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E8
  summary: The proposed output retains the minted identifier, REVIEWED and UNGROUNDED
    statuses, sole ENVO:03600030 soil-horizon genus and one GOLD attestation. The
    unqualified source label stays in that attestation. The source row has zero organism,
    study and BioSample counts, and the selected path has no matches in the frozen
    BioSample, triad or study tables. No organism or environmental measurement is
    imported into the native inventories.
- assessment_id: A6
  area: provenance
  topic: Source changes and finding lineage after the seven regenerated records
  outcome: supported
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the tropical forest soil C horizon
    scientific inputs and projected graph unchanged.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E10
  - E11
  - E12
findings:
- finding_id: F1
  issue_key: tropical-c-tobon2021-infiltration-response-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The measured C-horizon wetting response awaits application
  description: The current record lacks a field example of water movement into an
    explicitly identified gravelly C horizon under a tropical forest. The candidate
    represents the measurement location and wetting trajectory during a surface infiltration
    test.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Prospective C-horizon mechanism overlay
actions:
- action_id: R1
  description: Apply the assessed C-horizon hydrology graph and inspect its generated
    output.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Prospective C-horizon mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Refresh the source capture and finding heads, then save the scoped review. Preserve
    the previous joint C/E findings with both original targets.
  - Retain the 25 cm interior probe, five-location mean, within-sequence comparison
    and approximate timings. Keep the response specific to the field application and
    measured water content.
  - Append the actual graph event and native history, run a forced canary and inspect
    the complete C-horizon record, then regenerate the corpus and site and run the
    acceptance checks.
limitations:
- The original PDF and Figure 5 were inspected in memory by the source reviewer. The
  record reviewer relied on the source-bound reading receipt for paper-level details.
  Shared-library retrieval exited 1 and the catalog returned an empty result. The
  team did not retain or publish a PDF.
- The response trace is averaged across five field locations. No concurrent untreated
  control, site-specific lag estimates or error bars for the moisture trajectory are
  supplied. Timing is approximate.
- The methods and figure differ in their descriptions of the 35 cm interface. The
  candidate uses only the unambiguous 25 cm C-horizon measurement.
- The graph describes physical changes in one studied setting. Convincing lateral-flow,
  microbial, taxon or protein responses would require additional measurements.
- Canonical persistence, maintained history, regeneration and acceptance of the private
  proposal remain pending. The native archive check used for finding aggregation predates
  the source revision.
links:
- https://doi.org/10.1002/hyp.14426
notes:
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169.
  The current evidence documents the context delta, current finding lineage and four-owner
  native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.
```
