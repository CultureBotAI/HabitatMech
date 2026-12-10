# Vegetable garden soil and Cambisol: applied combined-amendment graphs

- Review: 20261210T191621Z-vegetable-cambisol-applied-soil-graphs
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:08:08Z
- Finished UTC: 2026-12-10T19:16:21Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two applied graphs retain four evidence-supported context and treatment-response edges. Complete regeneration preserves source identities and associations, prepared-material scope and half-bed sampling limitations. No confirmed new defect was found in the bounded diff; complete publication QC remains unavailable.

## Scope And Provenance

Both complete applied records, exact native source projections and all four graph edges.

Selection: Exact application of the two preceding reviewed candidates.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base fe473838e28f98d24f602592a3d07cad81f73584.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native affected checks and full generation | passed | True | ENVO:00005779, ENVO:00002235 | Both forced canaries, strict targets, exact 3210-record reproduction, 167 overlays/181 graphs, 1050 histories, 36 affected existing tests, ontology, evidence with unchanged exception ledger, lint, floor, complete semantic bundle and native generated-site check passed. |
| Complete publication QC | unavailable | True | ENVO:00005779, ENVO:00002235 | The earlier retained-base publication block remains unresolved. No full-QC or whole-corpus scientific pass is claimed. |
| affected-tests | passed | True | ENVO:00005779, ENVO:00002235 | 36 passed in 50.39s. Terminal exit 0 verified; command log SHA256 cf27ac01c7459a1e7eb1c62860500c123fbd09e22c93999ba8c7f1719c43ffd9. |
| history-final | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 8346c2259a0ab777b43a6ebb6b239d69996290662afd43d5d42c4c169b53416a. |
| overlays-final | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 465b660f3158b3c4279541731ec4524aca4d1734f4e593185c698b22b03ba9d2. |
| lint | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 52be9e696d9b455dbb63deb11213edf1036f36087585bb5eaed0aa82afd9eaf0. |
| evidence | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 6ac26fc54e5ef844331e6a6b6364252a16d84476e19146459a035230505675fd. |
| generated-site | passed | True | ENVO:00005779, ENVO:00002235 | Terminal exit 0 verified; command log SHA256 20c56775f135152709a1ea609dc22be3bd17cda91ebd42386a8c1821d37cc523. |
| Diff whitespace against trusted branch base | failed | True | ENVO:00005779, ENVO:00002235 | Reports decisions.tsv row 1339, changed earlier in commit 0ba8e478c0319bde85b83cb21e0fe732cd2f9888. The terminal tabs encode empty category/relation fields in the 11-column table and were present before that citation repair; this table is unchanged by the current batch. The current-batch diff check passed, but a clean branch-wide result is not claimed. |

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
| E1 | data/habitats/terrestrial/vegetable_garden_soil.yaml; data/habitats/terrestrial/cambisol.yaml; Both complete actual forced-canary records, maintained overlays, native histories and exact full-regeneration diff; source rows from preceding assessment retained | supports | Both whole generated records and all four graph edges were inspected after forced canaries. Full 3210-record regeneration preserved those bytes and changed only these two records. Only causal_graphs and curation_history changed; exact PREGO source assertions, count units, score/channel, strain projections, synonyms, original garden-soil/soil parents and EXACT/SEEDED lifecycle remain intact. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/36355942/; Original Europe PMC JATS, Methods 2.1-2.5, Results 3.2 and Tables 1-3; DOI 10.3390/toxics10110652 and CC BY 4.0 identity notice verified | supports | The experiment used washed pasture-derived Cambisol in vegetable-growing beds. Four randomized beds per treatment compared washed soil with the same preparation receiving both vermicompost and biochar. May 2020 NH4NO3-extractable Pb was lower in the combined-amendment treatment. The graph uses that operational response without attributing it to a single amendment, microorganism or chemical mediator. Original Methods and table captions disagree about initial analytical replication; no initial endpoint is selected. |
| E3 | https://doi.org/10.6084/m9.figshare.20449251.v1; Author-linked version 1 Mastersheet.xlsx; Soil Data A1:D38 and X1:X38, especially X23:X38; original file size and Figshare MD5 verified | supports | The workbook has four yes-manure and four no-manure half-bed rows per soil treatment in 2020. The eight measurements represent halves of four beds, not eight independent beds. Means are 0.8725 mg/kg for washed soil and 0.4775 mg/kg for amended soil; pooled sample SDs match the published rounded values. No bed IDs or P values were inferred. The 2019 three nonempty pH and extractable-Pb values confirm the initial analytical-replicate ambiguity, so the candidate uses only the later directional comparison. |
| E4 | https://api.figshare.com/v2/articles/20449251/versions/1; Original public API metadata, published dataset title/authors/version/file ID 36593595, computed MD5 and null license fields | supports | The source workbook is the exact file linked by the paper and published dataset. Its original bytes are preserved privately because version 1 specifies no reuse license. Public factual metadata and the CC BY paper have durable library imports with Drive publication pending; no shared-copy claim is made for either, and the workbook itself was not submitted for publication. |
| E5 | reviews/structured/20261210T190520Z-vegetable-cambisol-combined-amendment-audit/review.yaml; Immediate preceding two-record scientific assessment | supports | Applied both reviewed candidates without expanding their experimental or biological scope. The predecessor has no findings to retire. |

## Limits And Additional Notes

- Same-agent scientific assessment, not independent peer review.
- One soil-source location; plot replication is not independent site or washing-batch replication.
- Washing changed physical properties, so source Cambisol and prepared vegetable-bed material are explicitly distinguished.
- Both records reuse one experiment; duplicate attachment is not independent evidence.
- Eight half-bed observations come from four beds. No pairing was invented from row order and no significance claim is adopted.
- Initial Methods describes one treatment composite with triplicate analyses, while table captions say n=4. The 2019 endpoints are excluded.
- The paper prose and Table 2 disagree about bulk-density direction, and some initial pH means differ from workbook values. Those endpoints are excluded.
- The publisher supplement remained unavailable. Direct PMC HTML returned a browser-check interstitial, not an acquired article; the selected Europe PMC JATS is verified.
- The workbook license fields are null; its bytes remain private. Only public metadata and the CC BY paper were registered, both with Drive publication pending.
- Source taxon associations are preserved without an independent reanalysis of PREGO genome annotations or a causal taxon claim.
- Both graphs reuse the same supported combined-amendment example, with one context and one response edge per record; this is not independent replication. Exhaustive mechanisms and whole-corpus scientific completion are not established.
- Exact working-tree input hashes attest the applied bytes at base fe473838e28f98d24f602592a3d07cad81f73584; these bytes were not committed at this observation. Full publication QC remains unavailable.
- The trusted-base diff check reports preserved empty trailing TSV columns in a prior citation-correction row. No clean branch-wide whitespace result is claimed; no source table or saved review was rewritten to hide that diagnostic.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T191621Z-vegetable-cambisol-applied-soil-graphs
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Vegetable garden soil and Cambisol: applied combined-amendment graphs'
started_at: '2026-12-10T19:08:08Z'
finished_at: '2026-12-10T19:16:21Z'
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
summary: Two applied graphs retain four evidence-supported context and treatment-response
  edges. Complete regeneration preserves source identities and associations, prepared-material
  scope and half-bed sampling limitations. No confirmed new defect was found in the
  bounded diff; complete publication QC remains unavailable.
source:
  git_revision: fe473838e28f98d24f602592a3d07cad81f73584
  state: working_tree
  inputs:
  - path: curation/causal_graphs/cambisol.yaml
    sha256: 40bc1f4dcbe6f8b022ba4e8195d80a3dfa1ed223152b9291bdd0621afb9be87b
    role: context
  - path: curation/causal_graphs/vegetable_garden_soil.yaml
    sha256: 5b860375d2328da119cc0c3713aa3058df3f6bab18e7195e81789e9e5e282b7b
    role: context
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/term_requests.tsv
    sha256: f9bcb7c07250a1f218d9e27644bd9a67545d532d17d822e15dc33737d262d2d8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: bac01d38d30255f81bb25c75c9279066249c9779acc659ee5beb734ff9cf65ec
    role: target
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: 4fd04a671d4b2c59bfcb2d9644df74d54c47a379fa5baa95292ca921a5c2bd24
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
  - path: reviews/structured/20261210T190520Z-vegetable-cambisol-combined-amendment-audit/review.yaml
    sha256: 9e4ea971cada82a359ddb5932f9cb65baa732de594d61ebf69678a63436d11f0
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
    role: Maintained mechanism overlay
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
    role: Maintained mechanism overlay
scope:
  description: Both complete applied records, exact native source projections and
    all four graph edges.
  selection: Exact application of the two preceding reviewed candidates.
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
  name: Native affected checks and full generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Both forced canaries, strict targets, exact 3210-record reproduction, 167
    overlays/181 graphs, 1050 histories, 36 affected existing tests, ontology, evidence
    with unchanged exception ledger, lint, floor, complete semantic bundle and native
    generated-site check passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: The earlier retained-base publication block remains unresolved. No full-QC
    or whole-corpus scientific pass is claimed.
- check_id: C3
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: 36 passed in 50.39s. Terminal exit 0 verified; command log SHA256 cf27ac01c7459a1e7eb1c62860500c123fbd09e22c93999ba8c7f1719c43ffd9.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 8346c2259a0ab777b43a6ebb6b239d69996290662afd43d5d42c4c169b53416a.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 465b660f3158b3c4279541731ec4524aca4d1734f4e593185c698b22b03ba9d2.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 52be9e696d9b455dbb63deb11213edf1036f36087585bb5eaed0aa82afd9eaf0.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/vegetable-cambisol-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 6ac26fc54e5ef844331e6a6b6364252a16d84476e19146459a035230505675fd.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Terminal exit 0 verified; command log SHA256 20c56775f135152709a1ea609dc22be3bd17cda91ebd42386a8c1821d37cc523.
- check_id: C11
  name: Diff whitespace against trusted branch base
  command: git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Reports decisions.tsv row 1339, changed earlier in commit 0ba8e478c0319bde85b83cb21e0fe732cd2f9888.
    The terminal tabs encode empty category/relation fields in the 11-column table
    and were present before that citation repair; this table is unchanged by the current
    batch. The current-batch diff check passed, but a clean branch-wide result is
    not claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vegetable_garden_soil.yaml; data/habitats/terrestrial/cambisol.yaml
  locator: Both complete actual forced-canary records, maintained overlays, native
    histories and exact full-regeneration diff; source rows from preceding assessment
    retained
  summary: Both whole generated records and all four graph edges were inspected after
    forced canaries. Full 3210-record regeneration preserved those bytes and changed
    only these two records. Only causal_graphs and curation_history changed; exact
    PREGO source assertions, count units, score/channel, strain projections, synonyms,
    original garden-soil/soil parents and EXACT/SEEDED lifecycle remain intact.
  accessed_at: '2026-12-10T19:16:21Z'
  support: supports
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
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T190520Z-vegetable-cambisol-combined-amendment-audit/review.yaml
  locator: Immediate preceding two-record scientific assessment
  summary: Applied both reviewed candidates without expanding their experimental or
    biological scope. The predecessor has no findings to retire.
  accessed_at: '2026-12-10T19:16:21Z'
  support: supports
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
- Both graphs reuse the same supported combined-amendment example, with one context
  and one response edge per record; this is not independent replication. Exhaustive
  mechanisms and whole-corpus scientific completion are not established.
- Exact working-tree input hashes attest the applied bytes at base fe473838e28f98d24f602592a3d07cad81f73584;
  these bytes were not committed at this observation. Full publication QC remains
  unavailable.
- The trusted-base diff check reports preserved empty trailing TSV columns in a prior
  citation-correction row. No clean branch-wide whitespace result is claimed; no source
  table or saved review was rewritten to hide that diagnostic.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T190520Z-vegetable-cambisol-combined-amendment-audit
  relationship: Applies both scientifically assessed candidates; no prior finding
    disposition changes
```
