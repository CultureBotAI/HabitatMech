# Leptosol, eutric leptosol and solonetz: preserve reviews and add scoped assays

- Review: 20261211T124329Z-leptosol-eutric-solonetz-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:43:29Z
- Finished UTC: 2026-12-11T12:43:29Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Preserve the two equivalent upstream soil-class reviews. Correct the remaining Eutric definition and alias, then add the three inspected experimental graphs. Current private joint projection passes; maintained application and fresh applied checks remain pending.

## Scope And Provenance

Same three complete targets and scientific findings as the saved predecessor, with current source-review state checked.

Selection: Three soil-class owners in the current thirty-record batch.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002241 | data/habitats/terrestrial/leptosol.yaml | generated | leptosol |
| habitatmech:GOLD.bfd28de801 | data/habitats/terrestrial/eutric.yaml | generated | eutric leptosol |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Conservative complete joint native projection | passed | True | ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255 | Observed terminal exit 0; two equivalent upstream reviews retain attribution, while the three scientific Eutric rows and all candidate graphs compose correctly. |
| Committed baseline full quality gate | unavailable | True | ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255 | Still running at the captured commit; fresh applied candidate checks remain required. |

## Scientific And Domain Assessments

### Canonical classes and the qualified Eutric source

identity: supported. Targets: ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255.

Retain the exact leptosol and solonetz identities and their equivalent upstream ITEM reviews with original attribution. Eutric remains a minted qualified leptosol; the proposed correction states the modern WRB edition and shallow-layer branch explicitly without rediagnosing historical samples.

### Controlled treatment responses

graph: supported. Targets: ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255.

Selected contrasts support laboratory microbial-carbon, N2O-accumulation/consumption, and net-oxidized-N responses. Field and molecular mediation claims remain outside their support.

## Findings

### F1: Eutric definition omits the corrected shallow-soil criterion

minor / open / confirmed; issue key: eutric-definition-shallow-layer-and-alias.

Update the native definition to the corrected WRB criterion and exclude the bare Eutric qualifier as an exact alias. Preserve the source mint and leptosol genus. Replace universal ontology-absence language with a bounded statement, and keep historical classification and later sample counts distinct.

### F2: Three supported laboratory examples are unrepresented

minor / open / confirmed; issue key: soil-class-controlled-assay-graphs.

Add the glucose/microbial-carbon response, the two Eutric Leptosol acetylene assays and the solonetz net-oxidized-N response with their distinct study context. Do not generalize field effects, historical classification chemistry, exact proteins or unverified endpoints.

## Recommended Actions And Acceptance Checks

### A1

Retain the equivalent upstream reviews, apply only the three Eutric input rows, and add the three scoped assay graphs.

- Keep both upstream REVIEW rows and their curator/date/notes byte-identical; the additional scientific rationale belongs in this review and graph evidence.
- Correct the Eutric shallow-layer criterion and qualifier alias without changing its source identity, original observations or leptosol genus.
- Record three actual ADD_CAUSAL_GRAPH events and six append-only session histories; inspect all three complete forced canaries.
- Retain all primary-source assay, classification-edition, replication and inference limitations.
- Complete applied schema, causal, ontology, evidence, history, reproduction, site and full quality gates and save linked applied dispositions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/rebased-soil-class-review/current-records-and-delta.json; Complete current targets and bounded changes since the saved predecessor | supports | All three source identities are now ITEM-reviewed. Upstream added the leptosol and solonetz reviews without changing their scientific fields, and those exact rows and attribution are retained. Eutric is byte-identical to the predecessor state, so its shallow-layer definition and bare-qualifier alias findings remain open. Original source observations and count units, taxa, parents and identities are preserved. |
| E2 | https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf; WRB 2022 with September 2024 corrections, pages 2, 99 and 133; page 133 visually inspected | supports | The current non-Histosol Eutric criterion compares summed exchangeable base cations with aluminium in charge units and explicitly handles a limiting layer within 25 cm using the lowermost 5 cm of mineral material. The prior below-20-cm-only definition omits this branch. The qualifier applies to multiple soil groups, so bare Eutric is not an exact alias for eutric leptosol. |
| E3 | https://doi.org/10.1016/j.soilbio.2013.02.013; Spohn and Kuzyakov 2013 original main Methods, Results and Discussion; Figure 3C visually inspected | supports | A glucose amendment increases fumigation-extraction microbial carbon in rendzic Leptosol subsoil at 27 and 64 hours after tracer addition. The source pH is 4.8 and it is not demonstrated to be eutric. No carbon-only limitation, phosphate-processing location or exact gene mechanism is established. |
| E4 | https://doi.org/10.1051/agro:2001165; Hénault et al. 2001 original complete Methods, Results and Discussion; Figure 3 visually inspected | supports | In the author-classified Eutric Leptosol, 2.5% acetylene increases accumulated N2O in nitrate-fed anaerobic slurries and suppresses disappearance of separately added N2O. Three replicate flasks, 20 degrees C and separate nitrate/N2O arms bound the inference. The Gleyic Luvisol carbon experiment and observational field ranking are not transferred. Modern diagnostic chemistry is insufficient to reclassify the historical sample. |
| E5 | https://doi.org/10.1038/s41396-021-01079-6; Sun et al. original PMC main Methods, selected Results and Discussion | supports | Triplicate Da'an solonetz microcosms receive weekly urea, with or without 100 Pa acetylene, at 28 degrees C and 60% maximum water-holding capacity. The endpoint is net nitrite-plus-nitrate nitrogen accumulation over 56 days. Farmland contrasts do not isolate salinity, and gene presence does not establish mechanistic mediation. Both supplied CO2 and urea were labeled in the 13C design. |
| E6 | https://doi.org/10.1038/s41396-021-01079-6; Original Figure 2a and complete caption, visually inspected | supports | Solonetz urea-only and urea-plus-acetylene bars differ in net oxidized-N accumulation and carry letters a and c, respectively, with P &lt; 0.05 under the paper's ANOVA/Duncan comparisons. Initial and inhibitor-treated NOx pools remain nonzero. The N2O endpoint is excluded because its supplemental measurement and aggregation details were inaccessible. |
| E7 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FENVO_00002241; Complete current OLS term response | supports | ENVO:00002241 is active with canonical label leptosol and the maintained definition. Gravelly soil and stony soil are returned as untyped synonym strings and obo_synonym is null; this response does not validate their exact relation types. The GOLD canonical label supplies the grounding independently. |
| E8 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Revised soil-class component and complete thirty-record joint projection | supports | Observed terminal exit 0 for the conservative component and complete joint projection. Leptosol and solonetz receive graph additions only; their existing ITEM-review rows remain exact. Only the Eutric source decision, corrected definition and guarded bare-label exclusion change. Three graph events and six session histories are required for this component. The complete batch now has 24 authoritative rows, 31 graph events and 55 histories; its source observations and unrelated complete records remain conserved. |

## Limits And Additional Notes

- Linked reassessment on 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The original immutable review remains unchanged. Its primary evidence and original access times/hashes are reused; only current source-review completion and the conservative application plan are updated.
- Same-agent scientific assessment, not independent peer review.
- Spohn PDF is all rights reserved; Hénault HAL PDF and Sun article/figure have no inspected explicit redistribution permission. These originals remain private and unregistered. The three user-specified local-only papers are unrelated and remain local.
- The official CC Attribution WRB original and public OLS metadata were durably registered, independently hash-verified, with exit 2 publication pending; neither is reported shared.
- Sun supplementary DOCX download returned 1816-byte HTML and was rejected; publisher extraction also failed. N2O measurement/aggregation details and exact protein mediation are not inferred.
- OLS confirms the canonical leptosol identity but does not expose typed synonym annotations. Existing gravelly/stony exact aliases are preserved without claiming their relation types independently verified.
- The MDPI Land 12:2107 candidate conflicts between Eutric and Dystric in its Methods and was not selected as Eutric evidence.
- The GOLD classification edition is unspecified. Hénault does not provide all chemical/horizon data needed for a modern Eutric diagnosis.
- The committed baseline full quality gate is running. These drafts and projections are private, with no maintained graph mutation, actual graph event, session history or completion credit. Existing upstream leptosol and solonetz review provenance is retained rather than replaced by equivalent decisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T124329Z-leptosol-eutric-solonetz-rebased
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Leptosol, eutric leptosol and solonetz: preserve reviews and add scoped assays'
started_at: '2026-12-11T12:43:29Z'
finished_at: '2026-12-11T12:43:29Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Preserve the two equivalent upstream soil-class reviews. Correct the remaining
  Eutric definition and alias, then add the three inspected experimental graphs. Current
  private joint projection passes; maintained application and fresh applied checks
  remain pending.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/eutric.yaml
    sha256: dee3966c3e07ab70499276feb1a8a0a7d85dcb0fd260d6e64853d81ba09f2a7e
    role: target
  - path: data/habitats/terrestrial/leptosol.yaml
    sha256: db057b28c2a20261c545e5e95a06ea3c2b78b038fa0c9affc833ca2040df4786
    role: target
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: 00e47971af568bd5b1acb2917e406439e9e328683e7bbc84544d91fb715526be
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261211T113302Z-leptosol-eutric-solonetz-assays/review.yaml
    sha256: 02be5a2ecafa5f5d4191a53bc5e9190c7504c41e7e1983c682af0f7694b48ef3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002241
  path: data/habitats/terrestrial/leptosol.yaml
  label: leptosol
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Scoped laboratory graph
- target_id: habitatmech:GOLD.bfd28de801
  path: data/habitats/terrestrial/eutric.yaml
  label: eutric leptosol
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Scoped laboratory graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Necessary Eutric scientific correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Necessary Eutric scientific correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Necessary Eutric scientific correction
- target_id: ENVO:00002255
  path: data/habitats/terrestrial/solonetz.yaml
  label: solonetz
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Scoped laboratory graph
scope:
  description: Same three complete targets and scientific findings as the saved predecessor,
    with current source-review state checked.
  selection: Three soil-class owners in the current thirty-record batch.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  exclusions:
  - target: Whole-corpus scientific completion
    reason: Three records do not establish coverage of the expanded priority roster
      or the remaining full corpus.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-soil-class-review/current-records-and-delta.json
  locator: Complete current targets and bounded changes since the saved predecessor
  summary: All three source identities are now ITEM-reviewed. Upstream added the leptosol
    and solonetz reviews without changing their scientific fields, and those exact
    rows and attribution are retained. Eutric is byte-identical to the predecessor
    state, so its shallow-layer definition and bare-qualifier alias findings remain
    open. Original source observations and count units, taxa, parents and identities
    are preserved.
  accessed_at: '2026-12-11T12:43:29Z'
  support: supports
  snapshot_sha256: c6473d0942facbcf3e4d922983e9f62e792a33a47d47cc67095d5fce057dc80f
- evidence_id: E2
  kind: primary_source
  reference: https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf
  locator: WRB 2022 with September 2024 corrections, pages 2, 99 and 133; page 133
    visually inspected
  summary: The current non-Histosol Eutric criterion compares summed exchangeable
    base cations with aluminium in charge units and explicitly handles a limiting
    layer within 25 cm using the lowermost 5 cm of mineral material. The prior below-20-cm-only
    definition omits this branch. The qualifier applies to multiple soil groups, so
    bare Eutric is not an exact alias for eutric leptosol.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: 417a023329dca5d91e3e4ddc29ad8916a27d70da4d7ecc0b63c1259ab34a6e99
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2013.02.013
  locator: Spohn and Kuzyakov 2013 original main Methods, Results and Discussion;
    Figure 3C visually inspected
  summary: A glucose amendment increases fumigation-extraction microbial carbon in
    rendzic Leptosol subsoil at 27 and 64 hours after tracer addition. The source
    pH is 4.8 and it is not demonstrated to be eutric. No carbon-only limitation,
    phosphate-processing location or exact gene mechanism is established.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: b1b731885e54064d9dc869b622fd9c8656e6cd22635a5c2192988778a92549e2
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1051/agro:2001165
  locator: Hénault et al. 2001 original complete Methods, Results and Discussion;
    Figure 3 visually inspected
  summary: In the author-classified Eutric Leptosol, 2.5% acetylene increases accumulated
    N2O in nitrate-fed anaerobic slurries and suppresses disappearance of separately
    added N2O. Three replicate flasks, 20 degrees C and separate nitrate/N2O arms
    bound the inference. The Gleyic Luvisol carbon experiment and observational field
    ranking are not transferred. Modern diagnostic chemistry is insufficient to reclassify
    the historical sample.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: 3f01a68065db3a1b270eb7fdf60884fcb463bce89e03b44f2f327d842200b457
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-01079-6
  locator: Sun et al. original PMC main Methods, selected Results and Discussion
  summary: Triplicate Da'an solonetz microcosms receive weekly urea, with or without
    100 Pa acetylene, at 28 degrees C and 60% maximum water-holding capacity. The
    endpoint is net nitrite-plus-nitrate nitrogen accumulation over 56 days. Farmland
    contrasts do not isolate salinity, and gene presence does not establish mechanistic
    mediation. Both supplied CO2 and urea were labeled in the 13C design.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: 9b15f5c47bd8183eae75d5907b856ec04c80393d24b319f4745b9e5b8ec99f57
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-01079-6
  locator: Original Figure 2a and complete caption, visually inspected
  summary: Solonetz urea-only and urea-plus-acetylene bars differ in net oxidized-N
    accumulation and carry letters a and c, respectively, with P < 0.05 under the
    paper's ANOVA/Duncan comparisons. Initial and inhibitor-treated NOx pools remain
    nonzero. The N2O endpoint is excluded because its supplemental measurement and
    aggregation details were inaccessible.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: c99c57db2ff3d9ef950425f4989f2eab1a4212c576bea66d41d8e08905f7a322
- evidence_id: E7
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FENVO_00002241
  locator: Complete current OLS term response
  summary: ENVO:00002241 is active with canonical label leptosol and the maintained
    definition. Gravelly soil and stony soil are returned as untyped synonym strings
    and obo_synonym is null; this response does not validate their exact relation
    types. The GOLD canonical label supplies the grounding independently.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: 3a1078f467855caa248f7b7085bc62da2d241b80e7f6022b2941ae6dece4487d
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Revised soil-class component and complete thirty-record joint projection
  summary: Observed terminal exit 0 for the conservative component and complete joint
    projection. Leptosol and solonetz receive graph additions only; their existing
    ITEM-review rows remain exact. Only the Eutric source decision, corrected definition
    and guarded bare-label exclusion change. Three graph events and six session histories
    are required for this component. The complete batch now has 24 authoritative rows,
    31 graph events and 55 histories; its source observations and unrelated complete
    records remain conserved.
  accessed_at: '2026-12-11T12:43:29Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
findings:
- finding_id: F1
  issue_key: eutric-definition-shallow-layer-and-alias
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Eutric definition omits the corrected shallow-soil criterion
  description: Update the native definition to the corrected WRB criterion and exclude
    the bare Eutric qualifier as an exact alias. Preserve the source mint and leptosol
    genus. Replace universal ontology-absence language with a bounded statement, and
    keep historical classification and later sample counts distinct.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  field_paths:
  - definition
  - synonyms
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or constraint
  evidence_ids:
  - E1
  - E2
  - E4
  - E8
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded identity clarification and requested evidence enrichment;
    missing optional graphs are not universal schema violations.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261211T113302Z-leptosol-eutric-solonetz-assays
    finding_id: F1
- finding_id: F2
  issue_key: soil-class-controlled-assay-graphs
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Three supported laboratory examples are unrepresented
  description: Add the glucose/microbial-carbon response, the two Eutric Leptosol
    acetylene assays and the solonetz net-oxidized-N response with their distinct
    study context. Do not generalize field effects, historical classification chemistry,
    exact proteins or unverified endpoints.
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative input or constraint
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E8
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded identity clarification and requested evidence enrichment;
    missing optional graphs are not universal schema violations.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261211T113302Z-leptosol-eutric-solonetz-assays
    finding_id: F2
checks:
- check_id: C1
  name: Conservative complete joint native projection
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  summary: Observed terminal exit 0; two equivalent upstream reviews retain attribution,
    while the three scientific Eutric rows and all candidate graphs compose correctly.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  summary: Still running at the captured commit; fresh applied candidate checks remain
    required.
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical classes and the qualified Eutric source
  outcome: supported
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: Retain the exact leptosol and solonetz identities and their equivalent
    upstream ITEM reviews with original attribution. Eutric remains a minted qualified
    leptosol; the proposed correction states the modern WRB edition and shallow-layer
    branch explicitly without rediagnosing historical samples.
- assessment_id: A2
  area: graph
  topic: Controlled treatment responses
  outcome: supported
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E8
  summary: Selected contrasts support laboratory microbial-carbon, N2O-accumulation/consumption,
    and net-oxidized-N responses. Field and molecular mediation claims remain outside
    their support.
actions:
- action_id: A1
  description: Retain the equivalent upstream reviews, apply only the three Eutric
    input rows, and add the three scoped assay graphs.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Scoped laboratory graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Scoped laboratory graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Necessary Eutric scientific correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Necessary Eutric scientific correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Necessary Eutric scientific correction
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Scoped laboratory graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Keep both upstream REVIEW rows and their curator/date/notes byte-identical; the
    additional scientific rationale belongs in this review and graph evidence.
  - Correct the Eutric shallow-layer criterion and qualifier alias without changing
    its source identity, original observations or leptosol genus.
  - Record three actual ADD_CAUSAL_GRAPH events and six append-only session histories;
    inspect all three complete forced canaries.
  - Retain all primary-source assay, classification-edition, replication and inference
    limitations.
  - Complete applied schema, causal, ontology, evidence, history, reproduction, site
    and full quality gates and save linked applied dispositions.
limitations:
- Linked reassessment on 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The original immutable
  review remains unchanged. Its primary evidence and original access times/hashes
  are reused; only current source-review completion and the conservative application
  plan are updated.
- Same-agent scientific assessment, not independent peer review.
- Spohn PDF is all rights reserved; Hénault HAL PDF and Sun article/figure have no
  inspected explicit redistribution permission. These originals remain private and
  unregistered. The three user-specified local-only papers are unrelated and remain
  local.
- The official CC Attribution WRB original and public OLS metadata were durably registered,
  independently hash-verified, with exit 2 publication pending; neither is reported
  shared.
- Sun supplementary DOCX download returned 1816-byte HTML and was rejected; publisher
  extraction also failed. N2O measurement/aggregation details and exact protein mediation
  are not inferred.
- OLS confirms the canonical leptosol identity but does not expose typed synonym annotations.
  Existing gravelly/stony exact aliases are preserved without claiming their relation
  types independently verified.
- The MDPI Land 12:2107 candidate conflicts between Eutric and Dystric in its Methods
  and was not selected as Eutric evidence.
- The GOLD classification edition is unspecified. Hénault does not provide all chemical/horizon
  data needed for a modern Eutric diagnosis.
- The committed baseline full quality gate is running. These drafts and projections
  are private, with no maintained graph mutation, actual graph event, session history
  or completion credit. Existing upstream leptosol and solonetz review provenance
  is retained rather than replaced by equivalent decisions.
links:
- https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf
- https://doi.org/10.1016/j.soilbio.2013.02.013
- https://doi.org/10.1051/agro:2001165
- https://doi.org/10.1038/s41396-021-01079-6
- reviews/structured/20261211T113302Z-leptosol-eutric-solonetz-assays/review.yaml
- reviews/structured/20261211T113302Z-leptosol-eutric-solonetz-assays/review.md
```
