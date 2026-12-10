# Vegetable garden soil and Cambisol: combined amendment and extractable lead

- Review: 20261210T190520Z-vegetable-cambisol-combined-amendment-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:00:46Z
- Finished UTC: 2026-12-10T19:05:20Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two private candidates retain a narrowly scoped combined-amendment response, supported by the original paper and checked source data. Both use the same experiment, with four beds and two sampled halves per bed. No maintained record defect was confirmed, and no graph has yet been applied. Full publication QC remains unavailable.

## Scope And Provenance

Both complete records and source projections; four prospective graph edges, original methods/tables and selected source-workbook cells.

Selection: Next two soil-priority records with no maintained causal graph.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 34ea8f19a2e98c721a63896a2fce860b3b818ae4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete current target strict validation | passed | True | ENVO:00005779, ENVO:00002235 | Both whole records scanned with zero structural errors. |
| Private candidate validation | passed | True | ENVO:00005779, ENVO:00002235 | Two private graphs, each with one context edge and one treatment-response edge; complete candidate prose and identity differences read. |
| Source and sampling-design crosscheck | passed | True | ENVO:00005779, ENVO:00002235 | Original article methods/results/tables and preserved workbook values inspected. Means and pooled-half SDs agree. Initial analytical-replication conflict is retained as a limitation; eight half-bed samples are not described as independent replicates. |
| Complete publication QC | unavailable | True | ENVO:00005779, ENVO:00002235 | Earlier retained-base publication block unresolved; no full-QC or whole-corpus completion claim. |

## Scientific And Domain Assessments

### Material origin and experimental preparation

identity: supported. Targets: ENVO:00005779, ENVO:00002235.

The source identifies pasture Cambisol subsequently prepared and used in vegetable beds. Each graph explicitly represents that experimental material; it does not assert that all pedological properties survive washing. Native habitat identities, source projections and broader parents remain unchanged.

### Combined amendment and operational lead pool

graph: supported. Targets: ENVO:00005779, ENVO:00002235.

The comparison is washed/amended versus washed-only material, with both vermicompost and biochar added together. Lower reported NH4NO3-extractable Pb is supported; total lead destruction, isolated components and specific mediators are not.

### Four beds, eight half-bed observations

quantity: supported. Targets: ENVO:00005779, ENVO:00002235.

The workbook resolves how the 2020 mean and SD were aggregated. It does not validate the source significance analysis or supply explicit bed-ID pairing. The graph therefore retains the directional response without a P-value claim.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vegetable_garden_soil.yaml; data/habitats/terrestrial/cambisol.yaml; Whole records, PREGO habitat rows 710/713 and taxon rows 6382/6996, ontology rows 7305/7465 and subclass rows 5427/5593, PATHS rows 682/729 and source-mint decision checks | supports | Both are EXACT/SEEDED, each with one PREGO TAXON assertion, score 3 and annotated_genomes_isolates channel. Vegetable garden soil projects Streptosporangium roseum DSM 43021 and its broader garden-soil parent. Cambisol projects Methylocella silvestris BL2 and its broader soil parent. All are source projections, not experimental mediators. No matched decision or definition-request rows were found for these IDs or their PREGO mints in complete table scans. Bounded ignored-inclusive graph-owner and directly targeted structured-review searches found no existing owners or predecessor bundles. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/36355942/; Original Europe PMC JATS, Methods 2.1-2.5, Results 3.2 and Tables 1-3; DOI 10.3390/toxics10110652 and CC BY 4.0 identity notice verified | supports | The experiment used washed pasture-derived Cambisol in vegetable-growing beds. Four randomized beds per treatment compared washed soil with the same preparation receiving both vermicompost and biochar. May 2020 NH4NO3-extractable Pb was lower in the combined-amendment treatment. The graph uses that operational response without attributing it to a single amendment, microorganism or chemical mediator. Original Methods and table captions disagree about initial analytical replication; no initial endpoint is selected. |
| E3 | https://doi.org/10.6084/m9.figshare.20449251.v1; Author-linked version 1 Mastersheet.xlsx; Soil Data A1:D38 and X1:X38, especially X23:X38; original file size and Figshare MD5 verified | supports | The workbook has four yes-manure and four no-manure half-bed rows per soil treatment in 2020. The eight measurements represent halves of four beds, not eight independent beds. Means are 0.8725 mg/kg for washed soil and 0.4775 mg/kg for amended soil; pooled sample SDs match the published rounded values. No bed IDs or P values were inferred. The 2019 three nonempty pH and extractable-Pb values confirm the initial analytical-replicate ambiguity, so the candidate uses only the later directional comparison. |
| E4 | https://api.figshare.com/v2/articles/20449251/versions/1; Original public API metadata, published dataset title/authors/version/file ID 36593595, computed MD5 and null license fields | supports | The source workbook is the exact file linked by the paper and published dataset. Its original bytes are preserved privately because version 1 specifies no reuse license. Public factual metadata and the CC BY paper have durable library imports with Drive publication pending; no shared-copy claim is made for either, and the workbook itself was not submitted for publication. |

## Limits And Additional Notes

- Same-agent scientific assessment, not independent peer review.
- Candidates remain private and do not increase maintained graph coverage.
- One soil-source location; plot replication is not independent site or washing-batch replication.
- Washing changed physical properties, so source Cambisol and prepared vegetable-bed material are explicitly distinguished.
- Both records reuse one experiment; duplicate attachment is not independent evidence.
- Eight half-bed observations come from four beds. No pairing was invented from row order and no significance claim is adopted.
- Initial Methods describes one treatment composite with triplicate analyses, while table captions say n=4. The 2019 endpoints are excluded.
- The paper prose and Table 2 disagree about bulk-density direction, and some initial pH means differ from workbook values. Those endpoints are excluded.
- The publisher supplement remained unavailable. Direct PMC HTML returned a browser-check interstitial, not an acquired article; the selected Europe PMC JATS is verified.
- The workbook license fields are null; its bytes remain private. Only public metadata and the CC BY paper were registered, both with Drive publication pending.
- Source taxon associations are preserved without an independent reanalysis of PREGO genome annotations or a causal taxon claim.
- Exact historical input hashes verified at 34ea8f19a2e98c721a63896a2fce860b3b818ae4. Full publication QC and whole-corpus scientific completion remain unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T190520Z-vegetable-cambisol-combined-amendment-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Vegetable garden soil and Cambisol: combined amendment and extractable lead'
started_at: '2026-12-10T19:00:46Z'
finished_at: '2026-12-10T19:05:20Z'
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
summary: Two private candidates retain a narrowly scoped combined-amendment response,
  supported by the original paper and checked source data. Both use the same experiment,
  with four beds and two sampled halves per bed. No maintained record defect was confirmed,
  and no graph has yet been applied. Full publication QC remains unavailable.
source:
  git_revision: 34ea8f19a2e98c721a63896a2fce860b3b818ae4
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/term_requests.tsv
    sha256: f9bcb7c07250a1f218d9e27644bd9a67545d532d17d822e15dc33737d262d2d8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: d6881c109a03d7512176cf2792cd852cdbe3288c71f721073d17d7d658a56a9b
    role: target
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: 5eb6f13ca8c44e30fb4a3986dffccad72889ce4f033c78f6f2d342b77b0666e5
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005779
  path: data/habitats/terrestrial/vegetable_garden_soil.yaml
  label: vegetable garden soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:00002235
  path: data/habitats/terrestrial/cambisol.yaml
  label: cambisol
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Prospective mechanism overlay
scope:
  description: Both complete records and source projections; four prospective graph
    edges, original methods/tables and selected source-workbook cells.
  selection: Next two soil-priority records with no maintained causal graph.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005779
  - ENVO:00002235
  exclusions:
  - target: Individual amendment effects, chemical or microbial mediation, food-safety
      thresholds and all possible mechanisms
    reason: The selected experiment supports the combined treatment and extractable-Pb
      response within its stated preparation and sampling scope.
checks:
- check_id: C1
  name: Complete current target strict validation
  command: just validate-strict data/habitats/terrestrial/vegetable_garden_soil.yaml
    data/habitats/terrestrial/cambisol.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Both whole records scanned with zero structural errors.
- check_id: C2
  name: Private candidate validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/vegetable-cambisol-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Two private graphs, each with one context edge and one treatment-response
    edge; complete candidate prose and identity differences read.
- check_id: C3
  name: Source and sampling-design crosscheck
  status: passed
  required: true
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Original article methods/results/tables and preserved workbook values inspected.
    Means and pooled-half SDs agree. Initial analytical-replication conflict is retained
    as a limitation; eight half-bed samples are not described as independent replicates.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Earlier retained-base publication block unresolved; no full-QC or whole-corpus
    completion claim.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vegetable_garden_soil.yaml; data/habitats/terrestrial/cambisol.yaml
  locator: Whole records, PREGO habitat rows 710/713 and taxon rows 6382/6996, ontology
    rows 7305/7465 and subclass rows 5427/5593, PATHS rows 682/729 and source-mint
    decision checks
  summary: Both are EXACT/SEEDED, each with one PREGO TAXON assertion, score 3 and
    annotated_genomes_isolates channel. Vegetable garden soil projects Streptosporangium
    roseum DSM 43021 and its broader garden-soil parent. Cambisol projects Methylocella
    silvestris BL2 and its broader soil parent. All are source projections, not experimental
    mediators. No matched decision or definition-request rows were found for these
    IDs or their PREGO mints in complete table scans. Bounded ignored-inclusive graph-owner
    and directly targeted structured-review searches found no existing owners or predecessor
    bundles.
  accessed_at: '2026-12-10T19:05:20Z'
  support: supports
  snapshot_sha256: 0254685767df4d85a6d69607ce894e5e97ce0278120d11fedfaa854bd1009f29
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/36355942/
  locator: Original Europe PMC JATS, Methods 2.1-2.5, Results 3.2 and Tables 1-3;
    DOI 10.3390/toxics10110652 and CC BY 4.0 identity notice verified
  summary: The experiment used washed pasture-derived Cambisol in vegetable-growing
    beds. Four randomized beds per treatment compared washed soil with the same preparation
    receiving both vermicompost and biochar. May 2020 NH4NO3-extractable Pb was lower
    in the combined-amendment treatment. The graph uses that operational response
    without attributing it to a single amendment, microorganism or chemical mediator.
    Original Methods and table captions disagree about initial analytical replication;
    no initial endpoint is selected.
  accessed_at: '2026-12-10T19:05:20Z'
  support: supports
  snapshot_sha256: a028acf483641fe49913c25c87475da0022b2c60d2fb29c09df4217c585c7f99
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.20449251.v1
  locator: Author-linked version 1 Mastersheet.xlsx; Soil Data A1:D38 and X1:X38,
    especially X23:X38; original file size and Figshare MD5 verified
  summary: The workbook has four yes-manure and four no-manure half-bed rows per soil
    treatment in 2020. The eight measurements represent halves of four beds, not eight
    independent beds. Means are 0.8725 mg/kg for washed soil and 0.4775 mg/kg for
    amended soil; pooled sample SDs match the published rounded values. No bed IDs
    or P values were inferred. The 2019 three nonempty pH and extractable-Pb values
    confirm the initial analytical-replicate ambiguity, so the candidate uses only
    the later directional comparison.
  accessed_at: '2026-12-10T19:05:20Z'
  support: supports
  snapshot_sha256: b8c3c4e59bbe1c787eece4f664f405598de6d61c4da3af8f4e2662e24f87b489
- evidence_id: E4
  kind: database
  reference: https://api.figshare.com/v2/articles/20449251/versions/1
  locator: Original public API metadata, published dataset title/authors/version/file
    ID 36593595, computed MD5 and null license fields
  summary: The source workbook is the exact file linked by the paper and published
    dataset. Its original bytes are preserved privately because version 1 specifies
    no reuse license. Public factual metadata and the CC BY paper have durable library
    imports with Drive publication pending; no shared-copy claim is made for either,
    and the workbook itself was not submitted for publication.
  accessed_at: '2026-12-10T19:05:20Z'
  support: supports
  snapshot_sha256: fa28a3b9f61f39185b4953f062ef82b8e7d337fde3629ee594a2f83140f52a1f
assessments:
- assessment_id: A1
  area: identity
  topic: Material origin and experimental preparation
  outcome: supported
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  evidence_ids:
  - E1
  - E2
  summary: The source identifies pasture Cambisol subsequently prepared and used in
    vegetable beds. Each graph explicitly represents that experimental material; it
    does not assert that all pedological properties survive washing. Native habitat
    identities, source projections and broader parents remain unchanged.
- assessment_id: A2
  area: graph
  topic: Combined amendment and operational lead pool
  outcome: supported
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  evidence_ids:
  - E2
  - E3
  summary: The comparison is washed/amended versus washed-only material, with both
    vermicompost and biochar added together. Lower reported NH4NO3-extractable Pb
    is supported; total lead destruction, isolated components and specific mediators
    are not.
- assessment_id: A3
  area: quantity
  topic: Four beds, eight half-bed observations
  outcome: supported
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  evidence_ids:
  - E2
  - E3
  summary: The workbook resolves how the 2020 mean and SD were aggregated. It does
    not validate the source significance analysis or supply explicit bed-ID pairing.
    The graph therefore retains the directional response without a P-value claim.
findings: []
actions: []
limitations:
- Same-agent scientific assessment, not independent peer review.
- Candidates remain private and do not increase maintained graph coverage.
- One soil-source location; plot replication is not independent site or washing-batch
  replication.
- Washing changed physical properties, so source Cambisol and prepared vegetable-bed
  material are explicitly distinguished.
- Both records reuse one experiment; duplicate attachment is not independent evidence.
- Eight half-bed observations come from four beds. No pairing was invented from row
  order and no significance claim is adopted.
- Initial Methods describes one treatment composite with triplicate analyses, while
  table captions say n=4. The 2019 endpoints are excluded.
- The paper prose and Table 2 disagree about bulk-density direction, and some initial
  pH means differ from workbook values. Those endpoints are excluded.
- The publisher supplement remained unavailable. Direct PMC HTML returned a browser-check
  interstitial, not an acquired article; the selected Europe PMC JATS is verified.
- The workbook license fields are null; its bytes remain private. Only public metadata
  and the CC BY paper were registered, both with Drive publication pending.
- Source taxon associations are preserved without an independent reanalysis of PREGO
  genome annotations or a causal taxon claim.
- Exact historical input hashes verified at 34ea8f19a2e98c721a63896a2fce860b3b818ae4.
  Full publication QC and whole-corpus scientific completion remain unavailable.
```
