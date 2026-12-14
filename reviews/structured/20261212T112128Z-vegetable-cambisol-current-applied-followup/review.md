# Cambisol and vegetable garden soil: current combined-amendment follow-up

- Review: 20261212T112128Z-vegetable-cambisol-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:01:09.972209Z
- Finished UTC: 2026-12-12T11:21:28.814321Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both unchanged graphs retain four supported context and treatment-response edges from one combined-amendment experiment. Current REVIEWED status follows the two exact ITEM decisions. Native projections match both complete current records; final current gates and review persistence remain pending.

## Scope And Provenance

Both whole current records, exact PREGO and ontology rows, maintained overlays and all four edges.

Selection: Explicit pair from the earlier soil-owner review queue; current continuity with the prior applied assessment.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Cambisol strict validation | passed | True | ENVO:00002235 | Observed terminal session 6731 exit 0; log SHA256 31f759215c13cc6a5f4ba6751433c6b3ee7c33b23f6328ec519e08b227742483. |
| Vegetable soil strict validation | passed | True | ENVO:00005779 | Observed terminal session 99743 exit 0; log SHA256 b5ecbf74ca5e26c18fa8c4cfa81557d1a0e79bea09f34109049e485bfcaee4cf. |
| Cambisol overlay validation | passed | True | ENVO:00002235 | Observed terminal session 58012 exit 0; log SHA256 e471386f120fe0a95a912df9dc98173d3d68b3630227d31e74e266db1b01480f. |
| Vegetable soil overlay validation | passed | True | ENVO:00005779 | Observed terminal session 35648 exit 0; log SHA256 f5f6a7bf1dcca69cdc1775dd3df20de1e32bb04b2868e327f9ce522d73dba2de. |
| Native current and historical continuity | passed | True | ENVO:00005779, ENVO:00002235 | Observed terminal session 44103 exit 0; bridge SHA256 882664ac02b359d1336aae438a8bb30b1fe41bfaf363021c13e8a7cc85bd091a. |
| Complete current quality gate | unavailable | True | ENVO:00005779, ENVO:00002235 | Frozen-base session 32292 remains live. No current full-QC pass or review publication is claimed. |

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

### Native source status and units

provenance: supported. Targets: ENVO:00005779, ENVO:00002235.

Both REVIEWED statuses derive from exact source ITEM decisions. Source counts, scoring, taxa, related synonyms and strictly broader soil parents retain their previous meanings. There is no multi-source merge or transfer from source taxon association to a graph mediator.

### Final current checks and persistence

completeness: unknown. Targets: ENVO:00005779, ENVO:00002235.

The current scientific comparison supports the unchanged graphs. Required full gates, final native saving and publication remain pending; no completed-enrichment credit is assigned.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cambisol.yaml; data/habitats/terrestrial/vegetable_garden_soil.yaml; Whole current records and all graph elements | supports | Graph bytes, raw source inventories and ontology rows are unchanged from the earlier assessment. Only mapping status and REVIEW history changed. Exact ITEM decisions for PREGO.9c729e93a7 and PREGO.dbf2f44397 explain current REVIEWED status. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/36355942/; Original Europe PMC JATS; complete Methods 2.1-2.5 and Table 3 reread in this follow-up; earlier full-paper assessment reused | supports | The experiment used washed pasture-derived Cambisol in vegetable-growing beds. Four randomized beds per treatment compared washed soil with the same preparation receiving both vermicompost and biochar. May 2020 NH4NO3-extractable Pb was lower in the combined-amendment treatment. The graph uses that operational response without attributing it to a single amendment, microorganism or chemical mediator. Original Methods and table captions disagree about initial analytical replication; no initial endpoint is selected. |
| E3 | https://doi.org/10.6084/m9.figshare.20449251.v1; Author-linked version 1 Mastersheet.xlsx; Soil Data A1:D38 and X1:X38, especially X23:X38; original file size and Figshare MD5 verified | supports | The workbook has four yes-manure and four no-manure half-bed rows per soil treatment in 2020. The eight measurements represent halves of four beds, not eight independent beds. Means are 0.8725 mg/kg for washed soil and 0.4775 mg/kg for amended soil; pooled sample SDs match the published rounded values. No bed IDs or P values were inferred. The 2019 three nonempty pH and extractable-Pb values confirm the initial analytical-replicate ambiguity, so the candidate uses only the later directional comparison. |
| E4 | https://api.figshare.com/v2/articles/20449251/versions/1; Original public API metadata, published dataset title/authors/version/file ID 36593595, computed MD5 and null license fields | supports | The source workbook is the exact file linked by the paper and published dataset. Its original bytes are preserved privately because version 1 specifies no reuse license. Public factual metadata and the CC BY paper have durable library imports with Drive publication pending; no shared-copy claim is made for either, and the workbook itself was not submitted for publication. |
| E5 | reviews/structured/20261210T191621Z-vegetable-cambisol-applied-soil-graphs/review.yaml; Complete earlier applied assessment | supports | The earlier assessment has no scientific finding to retire. Its failed trusted-base whitespace check and unavailable full QC remain historical observations, not current passing checks. |
| E6 | .temp/soil-causal-20261210/vegetable-cambisol-current-bridge-98f7b6.json; Native construction, exact current projections and historical comparison | supports | The current native construction contains 3218 records. Both selected records reproduce byte-for-byte through the native writer, with graphs unchanged and only decision-derived status/history differences from the earlier targets. |
| E7 | .temp/soil-causal-20261210/vegetable-cambisol-current-native-rows.json; Exact decision, PREGO, ontology and slug rows | supports | Each owner retains one taxon assertion, PREGO score 3 in the annotated-genomes/isolates channel and one ranked taxon. Soil remains the broader Cambisol parent; garden soil remains the broader vegetable-soil parent. Taxon association does not identify a mediator of the selected experiment. |

## Limits And Additional Notes

- Full QC is running at the frozen base. This validated private draft is unsaved and is not publication or whole-goal completion.
- Same-agent assessment. Original Methods and Table 3 were reread; detailed earlier workbook analysis and source-identity checks are reused with their limits.
- One source soil location, four beds per treatment and eight half-bed observations do not establish independent site, washing-batch or eight-bed replication. No bed pairing or new P value is inferred.
- Both graphs reuse one experiment. Combined vermicompost and biochar amendment does not isolate either component or identify chemical or microbial mediation.
- The endpoint is NH4NO3-extractable lead concentration. Total destruction, plant uptake, risk reduction and generalization to all Cambisols or garden soils are not asserted.
- Initial Methods and table captions disagree on analytical replication; the selected graph excludes the 2019 endpoint. Prior bulk-density and pH discrepancies remain outside the selected claim.
- Washed source Cambisol and prepared vegetable-bed material are distinguished. Washing is not proof that every original pedological property survives.
- Publisher supplement access and prior browser-interstitial limits remain historical. The selected JATS is original source evidence; uninspected supplementary evidence is not declared nonexistent.
- The workbook remains private because the inspected version has null license fields. Earlier paper and public-metadata imports had publication pending; no registration retry or new shared-copy claim occurred.
- Earlier unavailable gates and the failed trusted-base whitespace check are not relabeled as passes. No new remote tag check, external issue change or ontology-wide reassessment occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T112128Z-vegetable-cambisol-current-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Cambisol and vegetable garden soil: current combined-amendment follow-up'
started_at: '2026-12-12T11:01:09.972209Z'
finished_at: '2026-12-12T11:21:28.814321Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current-source and native-input follow-up; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: Both unchanged graphs retain four supported context and treatment-response
  edges from one combined-amendment experiment. Current REVIEWED status follows the
  two exact ITEM decisions. Native projections match both complete current records;
  final current gates and review persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/cambisol.yaml
    sha256: 40bc1f4dcbe6f8b022ba4e8195d80a3dfa1ed223152b9291bdd0621afb9be87b
    role: context
  - path: curation/causal_graphs/vegetable_garden_soil.yaml
    sha256: 5b860375d2328da119cc0c3713aa3058df3f6bab18e7195e81789e9e5e282b7b
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: 28963fc115b6ec0b8b82284fe450f2055e2fee109d029247238b0f324503324d
    role: target
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: 718d3b0cc63c4155848745ad8095d4da5cfd5bfdff7ea1b39b3b8077eed56b0b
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
  - path: reviews/structured/20261210T191621Z-vegetable-cambisol-applied-soil-graphs/review.yaml
    sha256: a5a847046a408f33acb0665acdbf79589c22d1be6ec8770ace8852417cd8c229
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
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
  description: Both whole current records, exact PREGO and ontology rows, maintained
    overlays and all four edges.
  selection: Explicit pair from the earlier soil-owner review queue; current continuity
    with the prior applied assessment.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005779
  - ENVO:00002235
  exclusions:
  - target: Other soil owners, new mechanisms, independent taxon-genome and full statistical
      reanalysis
    reason: Outside the current comparison; the same experiment is not independent
      evidence when attached twice.
checks:
- check_id: C1
  name: Cambisol strict validation
  command: just validate-strict data/habitats/terrestrial/cambisol.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: Observed terminal session 6731 exit 0; log SHA256 31f759215c13cc6a5f4ba6751433c6b3ee7c33b23f6328ec519e08b227742483.
- check_id: C2
  name: Vegetable soil strict validation
  command: just validate-strict data/habitats/terrestrial/vegetable_garden_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Observed terminal session 99743 exit 0; log SHA256 b5ecbf74ca5e26c18fa8c4cfa81557d1a0e79bea09f34109049e485bfcaee4cf.
- check_id: C3
  name: Cambisol overlay validation
  command: just validate-causal curation/causal_graphs/cambisol.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: Observed terminal session 58012 exit 0; log SHA256 e471386f120fe0a95a912df9dc98173d3d68b3630227d31e74e266db1b01480f.
- check_id: C4
  name: Vegetable soil overlay validation
  command: just validate-causal curation/causal_graphs/vegetable_garden_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Observed terminal session 35648 exit 0; log SHA256 f5f6a7bf1dcca69cdc1775dd3df20de1e32bb04b2868e327f9ce522d73dba2de.
- check_id: C5
  name: Native current and historical continuity
  command: uv run python .temp/soil-causal-20261210/bridge_vegetable_cambisol_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Observed terminal session 44103 exit 0; bridge SHA256 882664ac02b359d1336aae438a8bb30b1fe41bfaf363021c13e8a7cc85bd091a.
- check_id: C6
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  summary: Frozen-base session 32292 remains live. No current full-QC pass or review
    publication is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cambisol.yaml; data/habitats/terrestrial/vegetable_garden_soil.yaml
  locator: Whole current records and all graph elements
  summary: Graph bytes, raw source inventories and ontology rows are unchanged from
    the earlier assessment. Only mapping status and REVIEW history changed. Exact
    ITEM decisions for PREGO.9c729e93a7 and PREGO.dbf2f44397 explain current REVIEWED
    status.
  accessed_at: '2026-12-12T11:21:28.814321Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/36355942/
  locator: Original Europe PMC JATS; complete Methods 2.1-2.5 and Table 3 reread in
    this follow-up; earlier full-paper assessment reused
  summary: The experiment used washed pasture-derived Cambisol in vegetable-growing
    beds. Four randomized beds per treatment compared washed soil with the same preparation
    receiving both vermicompost and biochar. May 2020 NH4NO3-extractable Pb was lower
    in the combined-amendment treatment. The graph uses that operational response
    without attributing it to a single amendment, microorganism or chemical mediator.
    Original Methods and table captions disagree about initial analytical replication;
    no initial endpoint is selected.
  accessed_at: '2026-12-12T11:21:28.814321Z'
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
  reference: reviews/structured/20261210T191621Z-vegetable-cambisol-applied-soil-graphs/review.yaml
  locator: Complete earlier applied assessment
  summary: The earlier assessment has no scientific finding to retire. Its failed
    trusted-base whitespace check and unavailable full QC remain historical observations,
    not current passing checks.
  accessed_at: '2026-12-12T11:21:28.814321Z'
  support: supports
  snapshot_sha256: a5a847046a408f33acb0665acdbf79589c22d1be6ec8770ace8852417cd8c229
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/vegetable-cambisol-current-bridge-98f7b6.json
  locator: Native construction, exact current projections and historical comparison
  summary: The current native construction contains 3218 records. Both selected records
    reproduce byte-for-byte through the native writer, with graphs unchanged and only
    decision-derived status/history differences from the earlier targets.
  accessed_at: '2026-12-12T11:21:28.814321Z'
  support: supports
  snapshot_sha256: 882664ac02b359d1336aae438a8bb30b1fe41bfaf363021c13e8a7cc85bd091a
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/vegetable-cambisol-current-native-rows.json
  locator: Exact decision, PREGO, ontology and slug rows
  summary: Each owner retains one taxon assertion, PREGO score 3 in the annotated-genomes/isolates
    channel and one ranked taxon. Soil remains the broader Cambisol parent; garden
    soil remains the broader vegetable-soil parent. Taxon association does not identify
    a mediator of the selected experiment.
  accessed_at: '2026-12-12T11:21:28.814321Z'
  support: supports
  snapshot_sha256: 5d5cf6a5d5573d2a23728ec5c11211b8aea4fb872c7a07a6539d488784358a68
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
- assessment_id: A4
  area: provenance
  topic: Native source status and units
  outcome: supported
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  evidence_ids:
  - E1
  - E6
  - E7
  summary: Both REVIEWED statuses derive from exact source ITEM decisions. Source
    counts, scoring, taxa, related synonyms and strictly broader soil parents retain
    their previous meanings. There is no multi-source merge or transfer from source
    taxon association to a graph mediator.
- assessment_id: A5
  area: completeness
  topic: Final current checks and persistence
  outcome: unknown
  target_ids:
  - ENVO:00005779
  - ENVO:00002235
  evidence_ids:
  - E5
  - E6
  summary: The current scientific comparison supports the unchanged graphs. Required
    full gates, final native saving and publication remain pending; no completed-enrichment
    credit is assigned.
findings: []
actions: []
limitations:
- Full QC is running at the frozen base. This validated private draft is unsaved and
  is not publication or whole-goal completion.
- Same-agent assessment. Original Methods and Table 3 were reread; detailed earlier
  workbook analysis and source-identity checks are reused with their limits.
- One source soil location, four beds per treatment and eight half-bed observations
  do not establish independent site, washing-batch or eight-bed replication. No bed
  pairing or new P value is inferred.
- Both graphs reuse one experiment. Combined vermicompost and biochar amendment does
  not isolate either component or identify chemical or microbial mediation.
- The endpoint is NH4NO3-extractable lead concentration. Total destruction, plant
  uptake, risk reduction and generalization to all Cambisols or garden soils are not
  asserted.
- Initial Methods and table captions disagree on analytical replication; the selected
  graph excludes the 2019 endpoint. Prior bulk-density and pH discrepancies remain
  outside the selected claim.
- Washed source Cambisol and prepared vegetable-bed material are distinguished. Washing
  is not proof that every original pedological property survives.
- Publisher supplement access and prior browser-interstitial limits remain historical.
  The selected JATS is original source evidence; uninspected supplementary evidence
  is not declared nonexistent.
- The workbook remains private because the inspected version has null license fields.
  Earlier paper and public-metadata imports had publication pending; no registration
  retry or new shared-copy claim occurred.
- Earlier unavailable gates and the failed trusted-base whitespace check are not relabeled
  as passes. No new remote tag check, external issue change or ontology-wide reassessment
  occurred.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T191621Z-vegetable-cambisol-applied-soil-graphs
  relationship: Current applied follow-up retaining the original evidence scope and
    historical check limitations; no prior scientific findings to retire.
```
