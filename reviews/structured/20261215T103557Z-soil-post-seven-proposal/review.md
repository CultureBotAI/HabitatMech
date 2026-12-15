# Full-text evidence for soil resource patchiness

- Review: 20261215T103557Z-soil-post-seven-proposal
- Repository: culturebotai/HabitatMech
- Started UTC: 2026-12-15T10:32:59.957195Z
- Finished UTC: 2026-12-15T10:35:57.345479Z
- Reviewer: Codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two valid excerpts from the Introduction exceed the scope of the abstract-only quote gate. The candidate keeps the source, states its review design, locates the claims and retires the two exceptions. All 14 captured file hashes for soil match the earlier review, including the two assessed evidence cells and their exception keys.

## Scope And Provenance

Two evidence items in the soil pore and organic matter graph and their two exception rows.

Selection: Exact PMID, snippet digests, graph edge IDs and owner path associated with issue 2284.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-causal | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. Native validation passed on the identified current or projected input. |
| validate-strict | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. Native validation passed on the identified current or projected input. |
| validate-causal | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. Native validation passed on the identified current or projected input. |
| validate-strict | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. Native validation passed on the identified current or projected input. |
| Standalone native projection | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. The generator reproduced the current record and compared every complete concept. |
| Pinned evidence validation | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. The full private corpus passed strict validation after the two ledger retirements. |
| Combined native generation | passed | True | ENVO:00001998 | Earlier proposal check at c384dd71b791. The generated soil record is byte-identical to the standalone projection. |
| Maintained application and acceptance | skipped | True | ENVO:00001998 | The review concerns a private candidate. Maintained acceptance follows authorized application. |
| Post-seven context, lineage and native projection | passed | True | ENVO:00001998 | Checked all 14 bound inputs, current native heads, the seven scoped records and byte equality of the four private projected records. |

## Scientific And Domain Assessments

### Verbatim support in original full text

evidence: supported. Targets: ENVO:00001998.

The first edge describes unevenly distributed organic resources. The second qualifies their contribution to local environmental conditions alongside variation in soil water availability. These are statements synthesized in a scientific review.

### Scope of the abstract cache

provenance: supported. Targets: ENVO:00001998.

The committed abstract is complete at the normalized-word level. Both exact snippets occur outside it in the Introduction. Removing the snippet fields and recording locators keeps the evidence auditable under the shared policy.

### Preservation of the scientific graph

graph: supported. Targets: ENVO:00001998.

The same soil habitat, nodes, edge direction, predicates and references appear in the candidate. Other soil graphs were included only in the preservation checks.

### Two independent ledger retirements

consistency: supported. Targets: ENVO:00001998.

Both rows reproduce in the maintained state. They become stale after the candidate record is generated. The gate returns NO_QUOTE for the revised notes, which records the absence of a checkable quoted excerpt.

### Source changes and finding lineage after the seven regenerated records

provenance: supported. Targets: ENVO:00001998.

All 14 captured file hashes for soil match the earlier review, including the two assessed evidence cells and their exception keys.

## Findings

### F1: Two soil evidence excerpts come from the Introduction outside the abstract quote gate

minor / open / confirmed; issue key: soil-tecon2017-resource-patchiness-fulltext-quotations.

Both excerpts accurately reproduce the original review. The maintained graph presents them as snippets checked against a complete abstract that lacks those words. The active exceptions track that provenance mismatch. The source supports both existing scientific relationships.

## Recommended Actions And Acceptance Checks

### R1

Apply the two section-specific evidence notes and retire the two corresponding abstract-quote exceptions.

- Retain PMID 28961933 on both edges with REVIEW and SUPPORT and the verified second-paragraph Introduction locator.
- Inspect the forced soil canary and the entire generated evidence diff. Preserve all other evidence, stable identifiers, predicates and nodes.
- Validate the two ledger retirements with the pinned evidence policy, append the native curation event and history, and run the repository acceptance checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil.yaml; Environmental physics graph, edges 4 and 5 | supports | The generated soil record contains two snippets under the Tecon and Or citation. The remaining graph structure and evidence were compared against the private projection. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5812502/fullTextXML; Introduction, second paragraph. Article DOI 10.1093/femsre/fux039, PMID 28961933, PMCID PMC5812502. | supports | The original article is a review. Both quoted phrases occur in the same sentence. The preceding sentence concerns changes in water availability across space and time and their effects on diffusion. The authors then describe organic-resource patchiness and water variation together. |
| E3 | references_cache/PMID_28961933.md; Full committed PubMed abstract | supports | All 194 normalized word tokens agree in sequence with the original abstract. Neither flagged phrase occurs there. The three other Tecon and Or snippets in this graph occur verbatim in the abstract. |
| E4 | https://github.com/CultureBotAI/HabitatMech/issues/2284; Issue body, repair instructions, and maintainer comment | supports | For evidence drawn from the full text, the issue directs curators to retain the citation and explanation, omit the quote field, and retire newly stale ledger entries. |
| E5 | curation/evidence_known_findings.tsv; Two soil entries under PMID 28961933 and issue 2284 | supports | The evidence comparison binds each active snippet by digest to its edge and its individual exception row. Every other ledger line is conserved. |
| E6 | .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/finding-head-reading.json; Two current selected native issue families and their prior occurrences | supports | The graph-direction and genomic-subunit findings already have resolved heads. Neither family deals with these full-text quote locations. |
| E7 | .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/proposal/terminal.json; Native generation from the revised overlay | supports | Among 3,218 complete concepts only the soil record differs, and its differences are confined to two evidence objects in one graph. |
| E8 | .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/evidence-terminal.json; Pinned full-corpus evidence validation on private generated inputs | supports | Keeping the previous ledger produces exactly two stale entries. The native ledger planner removes precisely the designated entries. The revised full corpus passes strict evidence checking. The two evidence items report NO_QUOTE. |
| E9 | .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/composed/terminal.json; Prospective composition with all previously queued records | supports | The revised soil record matches its standalone projection byte for byte. The complete previously queued records survive composition. |
| E10 | .temp/four-live/refreshed/seven-context-rows.json; row-by-row source comparison | supports | All 14 captured file hashes for soil match the earlier review, including the two assessed evidence cells and their exception keys. |
| E11 | .temp/four-live/refreshed/soil/lineage-delta.json; current canonical finding heads | supports | soil-en76-subunit-and-habitat-scope 20261212T130430Z-thirty-soil-owners-applied-scientific-followup/F40 resolved; soil-synthesis-direction-and-conditional-scope 20261212T130430Z-thirty-soil-owners-applied-scientific-followup/F41 resolved |
| E12 | .temp/four-live/refreshed/native-projection.json; current native projection | supports | The post-seven generator reproduced a1093848ad6f26d20c2096c04ad55e57a05ea6ae4d1c1a4c4c2adf7856e6a2f7 for this owner. Exactly four of 3218 concepts changed in the shared projection. |

## Limits And Additional Notes

- The scientific source is a review. It supports conditional synthesis of heterogeneous resource distributions and water availability.
- The repository evidence gate tests abstract quote occurrence. The scientific assessment depends on direct reading of the original Introduction.
- The historical library receipt confirms a local source and recorded pending publication. It supplies no fresh verification of sharing.
- The evidence pass applies to a private full-corpus snapshot containing this standalone soil candidate. The separate combined check establishes generated-record compatibility.
- The two previous resolved findings continue to use their established native lineage. The review awaits canonical saving. Maintained acceptance checks follow application and regeneration.
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169. The current evidence documents the context delta, current finding lineage and four-owner native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T103557Z-soil-post-seven-proposal
kind: record
repository: culturebotai/HabitatMech
title: Full-text evidence for soil resource patchiness
started_at: '2026-12-15T10:32:59.957195Z'
finished_at: '2026-12-15T10:35:57.345479Z'
reviewer:
  identity: Codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent inspected the locally archived original, prepared
    the scoped evidence edit and verified its native projections.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two valid excerpts from the Introduction exceed the scope of the abstract-only
  quote gate. The candidate keeps the source, states its review design, locates the
  claims and retires the two exceptions. All 14 captured file hashes for soil match
  the earlier review, including the two assessed evidence cells and their exception
  keys.
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil.yaml
    sha256: 09ef06058d7503bc7bdcbc44c69d9c4f3754e767d2d985a5bc2885c22860d451
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: data/habitats/terrestrial/soil.yaml
    sha256: c07a0ef8957ba834a450826842665593c7262b43eab67b37e77d2b498bfeee28
    role: target
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: references_cache/PMID_28961933.md
    sha256: c28d0db546ca007ee068b0b91519b9010052bc1b6e742bcbe1c3a3294ddf684d
    role: context
  - path: reviews/structured/20261211T124012Z-soil-surface-pair-graph-rebased/review.yaml
    sha256: 669d8a0dc130fecaf77834d1b483efa689c258a833b2086c4a64258d265aa927
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/run_shared_evidence_validator.py
    sha256: a2b2674a6dbea52a6ae256c9e445ff06118bc7565d9054a1587cbf2ddb3cba38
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
- target_id: ENVO:00001998
  path: data/habitats/terrestrial/soil.yaml
  label: soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained causal overlay supplying the two environmental synthesis edges
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Independent evidence exception ledger keyed to exact snippets
  - repository: CultureBotAI/HabitatMech
    path: references_cache/PMID_28961933.md
    role: Published PubMed abstract used by the pinned evidence gate
scope:
  description: Two evidence items in the soil pore and organic matter graph and their
    two exception rows.
  selection: Exact PMID, snippet digests, graph edge IDs and owner path associated
    with issue 2284.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
  exclusions: []
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil.yaml
  locator: Environmental physics graph, edges 4 and 5
  summary: The generated soil record contains two snippets under the Tecon and Or
    citation. The remaining graph structure and evidence were compared against the
    private projection.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: c07a0ef8957ba834a450826842665593c7262b43eab67b37e77d2b498bfeee28
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5812502/fullTextXML
  locator: Introduction, second paragraph. Article DOI 10.1093/femsre/fux039, PMID
    28961933, PMCID PMC5812502.
  summary: The original article is a review. Both quoted phrases occur in the same
    sentence. The preceding sentence concerns changes in water availability across
    space and time and their effects on diffusion. The authors then describe organic-resource
    patchiness and water variation together.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 7770abcec1a4eb7b86e63cd0c60a3815d9690a303c9ed0188bf0070f2545b5e6
- evidence_id: E3
  kind: record_content
  reference: references_cache/PMID_28961933.md
  locator: Full committed PubMed abstract
  summary: All 194 normalized word tokens agree in sequence with the original abstract.
    Neither flagged phrase occurs there. The three other Tecon and Or snippets in
    this graph occur verbatim in the abstract.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: c28d0db546ca007ee068b0b91519b9010052bc1b6e742bcbe1c3a3294ddf684d
- evidence_id: E4
  kind: authority
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2284
  locator: Issue body, repair instructions, and maintainer comment
  summary: For evidence drawn from the full text, the issue directs curators to retain
    the citation and explanation, omit the quote field, and retire newly stale ledger
    entries.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 0f3e6530647cc544ec8b4f268dcf3598eb107cb6bb8ebddb8636f00200b44de6
- evidence_id: E5
  kind: record_content
  reference: curation/evidence_known_findings.tsv
  locator: Two soil entries under PMID 28961933 and issue 2284
  summary: The evidence comparison binds each active snippet by digest to its edge
    and its individual exception row. Every other ledger line is conserved.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
- evidence_id: E6
  kind: prior_review
  reference: .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/finding-head-reading.json
  locator: Two current selected native issue families and their prior occurrences
  summary: The graph-direction and genomic-subunit findings already have resolved
    heads. Neither family deals with these full-text quote locations.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 340d905aa65b9f42e8d4fc23d20715bd397bb5c5f44014d2ac32d380e769d058
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/proposal/terminal.json
  locator: Native generation from the revised overlay
  summary: Among 3,218 complete concepts only the soil record differs, and its differences
    are confined to two evidence objects in one graph.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 1ae86034e694693ec010a90a4819d65be7fa1182b2fe4291e7f234a83885f12c
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/evidence-terminal.json
  locator: Pinned full-corpus evidence validation on private generated inputs
  summary: Keeping the previous ledger produces exactly two stale entries. The native
    ledger planner removes precisely the designated entries. The revised full corpus
    passes strict evidence checking. The two evidence items report NO_QUOTE.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: a654db61a073804ef3e6b796c443e71f080990dc57e1f333e43d7a2dca03953b
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/composed/terminal.json
  locator: Prospective composition with all previously queued records
  summary: The revised soil record matches its standalone projection byte for byte.
    The complete previously queued records survive composition.
  accessed_at: '2026-12-15T09:27:21.898257Z'
  support: supports
  snapshot_sha256: 8983b8a74a91cad9588fba4f9fc01a071b2906f6dcfee51f0e54deb8907c4b2e
- evidence_id: E10
  kind: validation
  reference: .temp/four-live/refreshed/seven-context-rows.json
  locator: row-by-row source comparison
  summary: All 14 captured file hashes for soil match the earlier review, including
    the two assessed evidence cells and their exception keys.
  accessed_at: '2026-12-15T10:35:57.345479Z'
  support: supports
  snapshot_sha256: 632ab422974d1108a3f441fe5b87862498e7fe49f07d265e3812e3d04e2906cd
- evidence_id: E11
  kind: validation
  reference: .temp/four-live/refreshed/soil/lineage-delta.json
  locator: current canonical finding heads
  summary: soil-en76-subunit-and-habitat-scope 20261212T130430Z-thirty-soil-owners-applied-scientific-followup/F40
    resolved; soil-synthesis-direction-and-conditional-scope 20261212T130430Z-thirty-soil-owners-applied-scientific-followup/F41
    resolved
  accessed_at: '2026-12-15T10:35:57.345479Z'
  support: supports
  snapshot_sha256: 36440ddc34d0cb88854d06a18f6dad2acf7318c18590240db2be0109a17e6b89
- evidence_id: E12
  kind: validation
  reference: .temp/four-live/refreshed/native-projection.json
  locator: current native projection
  summary: The post-seven generator reproduced a1093848ad6f26d20c2096c04ad55e57a05ea6ae4d1c1a4c4c2adf7856e6a2f7
    for this owner. Exactly four of 3218 concepts changed in the shared projection.
  accessed_at: '2026-12-15T10:35:57.345479Z'
  support: supports
  snapshot_sha256: 56a39dcdb690daa5f22bf6fccbcafc87e5484502fa83ab0d4763930ef60e0f9b
checks:
- check_id: C1
  name: validate-causal
  command: just validate-causal curation/causal_graphs/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. Native validation passed on the
    identified current or projected input.
- check_id: C2
  name: validate-strict
  command: just validate-strict data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. Native validation passed on the
    identified current or projected input.
- check_id: C3
  name: validate-causal
  command: just validate-causal .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/proposal/causal_graphs/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. Native validation passed on the
    identified current or projected input.
- check_id: C4
  name: validate-strict
  command: just validate-strict .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/proposal/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. Native validation passed on the
    identified current or projected input.
- check_id: C5
  name: Standalone native projection
  command: uv run python .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. The generator reproduced the current
    record and compared every complete concept.
- check_id: C6
  name: Pinned evidence validation
  command: .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/evidence.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. The full private corpus passed
    strict validation after the two ledger retirements.
- check_id: C7
  name: Combined native generation
  command: uv run python .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/compose.py
    .temp/soil-causal-20261210/queued106-plan-index-c384.json .temp/soil-causal-20261210/soil-tecon2017-quotation-c384/proposal/terminal.json
    --queue-sha 2232bac606f99da3f814419486e04ae6f8a5a1f7b7e673336b60565ee07b71c5
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Earlier proposal check at c384dd71b791. The generated soil record is byte-identical
    to the standalone projection.
- check_id: C8
  name: Maintained application and acceptance
  command: just qc
  required: true
  status: skipped
  target_ids:
  - ENVO:00001998
  summary: The review concerns a private candidate. Maintained acceptance follows
    authorized application.
- check_id: C9
  name: Post-seven context, lineage and native projection
  command: refresh_reviews.py --seven-commit 0b9c7e79e06f6997d006dec3b5c685498a89300d
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Checked all 14 bound inputs, current native heads, the seven scoped records
    and byte equality of the four private projected records.
findings:
- finding_id: F1
  issue_key: soil-tecon2017-resource-patchiness-fulltext-quotations
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two soil evidence excerpts come from the Introduction outside the abstract
    quote gate
  description: Both excerpts accurately reproduce the original review. The maintained
    graph presents them as snippets checked against a complete abstract that lacks
    those words. The active exceptions track that provenance mismatch. The source
    supports both existing scientific relationships.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained causal overlay supplying the two environmental synthesis edges
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Independent evidence exception ledger keyed to exact snippets
  field_paths:
  - causal_graphs[0].edges[3].evidence
  - causal_graphs[0].edges[4].evidence
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E8
actions:
- action_id: R1
  description: Apply the two section-specific evidence notes and retire the two corresponding
    abstract-quote exceptions.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained causal overlay supplying the two environmental synthesis edges
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Independent evidence exception ledger keyed to exact snippets
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Retain PMID 28961933 on both edges with REVIEW and SUPPORT and the verified second-paragraph
    Introduction locator.
  - Inspect the forced soil canary and the entire generated evidence diff. Preserve
    all other evidence, stable identifiers, predicates and nodes.
  - Validate the two ledger retirements with the pinned evidence policy, append the
    native curation event and history, and run the repository acceptance checks.
assessments:
- assessment_id: A1
  area: evidence
  topic: Verbatim support in original full text
  outcome: supported
  summary: The first edge describes unevenly distributed organic resources. The second
    qualifies their contribution to local environmental conditions alongside variation
    in soil water availability. These are statements synthesized in a scientific review.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
- assessment_id: A2
  area: provenance
  topic: Scope of the abstract cache
  outcome: supported
  summary: The committed abstract is complete at the normalized-word level. Both exact
    snippets occur outside it in the Introduction. Removing the snippet fields and
    recording locators keeps the evidence auditable under the shared policy.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
- assessment_id: A3
  area: graph
  topic: Preservation of the scientific graph
  outcome: supported
  summary: The same soil habitat, nodes, edge direction, predicates and references
    appear in the candidate. Other soil graphs were included only in the preservation
    checks.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E6
  - E7
  - E9
- assessment_id: A4
  area: consistency
  topic: Two independent ledger retirements
  outcome: supported
  summary: Both rows reproduce in the maintained state. They become stale after the
    candidate record is generated. The gate returns NO_QUOTE for the revised notes,
    which records the absence of a checkable quoted excerpt.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E4
  - E5
  - E7
  - E8
- assessment_id: A5
  area: provenance
  topic: Source changes and finding lineage after the seven regenerated records
  outcome: supported
  summary: All 14 captured file hashes for soil match the earlier review, including
    the two assessed evidence cells and their exception keys.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E10
  - E11
  - E12
limitations:
- The scientific source is a review. It supports conditional synthesis of heterogeneous
  resource distributions and water availability.
- The repository evidence gate tests abstract quote occurrence. The scientific assessment
  depends on direct reading of the original Introduction.
- The historical library receipt confirms a local source and recorded pending publication.
  It supplies no fresh verification of sharing.
- The evidence pass applies to a private full-corpus snapshot containing this standalone
  soil candidate. The separate combined check establishes generated-record compatibility.
- The two previous resolved findings continue to use their established native lineage.
  The review awaits canonical saving. Maintained acceptance checks follow application
  and regeneration.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2284
- https://doi.org/10.1093/femsre/fux039
notes:
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169.
  The current evidence documents the context delta, current finding lineage and four-owner
  native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.
```
