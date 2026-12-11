# Leptosol, eutric leptosol and solonetz: scoped laboratory evidence

- Review: 20261211T113302Z-leptosol-eutric-solonetz-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T11:33:02Z
- Finished UTC: 2026-12-11T11:33:02Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three original controlled soil assays support eight scoped edges. Correct the eutric definition and bare-qualifier alias while retaining the distinct soil identities and source counts. Private native projection passes; upstream reconciliation and maintained application remain pending.

## Scope And Provenance

Whole three soil-class records, all five proposed authoritative rows and every proposed graph edge.

Selection: Three true soil classes in the expanded frozen 225-record soil-priority roster, chosen after the narrower filename-based inventory was exhausted.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base d14b0d2af73c50e6e360023132c4942c75685bda.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002241 | data/habitats/terrestrial/leptosol.yaml | generated | leptosol |
| habitatmech:GOLD.bfd28de801 | data/habitats/terrestrial/eutric.yaml | generated | eutric leptosol |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private candidate or current record schema | passed | True | ENVO:00002241 | Observed terminal exit 0; log SHA256 03767c94504c66fd557ee559d13f491f9a58a122bcc99007c9baa448212c4edf |
| Private candidate or current record schema | passed | True | ENVO:00002241 | Observed terminal exit 0; log SHA256 b080bf5b5811af3c8bd6ce0aab36a5b1b1073befa458682692203c91f59e16bd |
| Private candidate or current record schema | passed | True | habitatmech:GOLD.bfd28de801 | Observed terminal exit 0; log SHA256 46c213bdd231c0a8ef2b37f5a8c832e2759ec5dcde6b2dbe462109028b360131 |
| Private candidate or current record schema | passed | True | habitatmech:GOLD.bfd28de801 | Observed terminal exit 0; log SHA256 21bc41b27e489fca2f2dee9c8ff66445a28a95773edf474022226b1632d3997b |
| Private candidate or current record schema | passed | True | ENVO:00002255 | Observed terminal exit 0; log SHA256 c0a74d117350312e26dee2391d3b0dc1d4ffa8e96da1f37c452e7fdad09b4e88 |
| Private candidate or current record schema | passed | True | ENVO:00002255 | Observed terminal exit 0; log SHA256 f1409ddc896fddd5a36bc16fb732c01b74820cfbe622af3966ce8dd859fcd9a0 |
| Complete native projection | passed | True | ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255 | Observed terminal exit 0: 3209 concepts, 206 graph owners, 225 graphs. Only three owners change and all source counts remain intact. |
| Current baseline full quality check | failed | True | ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255 | The baseline completed 1283 tests with 27 skips, then failed the curation-floor gate after origin/main advanced to b90814a97 with additional soil-curation rows. This does not validate applied candidates. Upstream reconciliation, regenerated canaries and fresh applied gates are pending. |

## Scientific And Domain Assessments

### Canonical classes and the qualified Eutric source

identity: supported. Targets: ENVO:00002241, habitatmech:GOLD.bfd28de801, ENVO:00002255.

Leptosol and solonetz retain exact canonical identities. Eutric remains a minted qualified leptosol with a current definition whose edition is explicit; historical samples are not rediagnosed.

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

Reconcile upstream soil changes, re-prove, and apply the three candidates.

- Reconcile main b90814a97 and preserve both branches' authoritative row identities before reusing private plans.
- Re-prove candidates against the resulting source commit; existing guarded unified13 helpers cannot run under their original failed-baseline precondition.
- Apply only supported native rows and three actual ADD_CAUSAL_GRAPH events, with corresponding append-only histories.
- Read complete forced canaries and preserve source counts, labels, slugs, parents, old events and the separation of classification editions.
- Run causal, strict, evidence, ontology-label, relevant regression, reproduction, site, history and full-QC gates; save linked applied assessments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Whole three maintained records and exact native source/ontology rows | supports | Leptosol and Solonetz match canonical soil classes; Eutric is a qualified Leptosol source mint. Frozen zero counts remain omitted for the first two source leaves; Solonetz has four ORGANISM assertions across two nodes. The later Eutric inventory reports three BioSamples and one study without changing the frozen counts. |
| E2 | https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf; WRB 2022 with September 2024 corrections, pages 2, 99 and 133; page 133 visually inspected | supports | The current non-Histosol Eutric criterion compares summed exchangeable base cations with aluminium in charge units and explicitly handles a limiting layer within 25 cm using the lowermost 5 cm of mineral material. The prior below-20-cm-only definition omits this branch. The qualifier applies to multiple soil groups, so bare Eutric is not an exact alias for eutric leptosol. |
| E3 | https://doi.org/10.1016/j.soilbio.2013.02.013; Spohn and Kuzyakov 2013 original main Methods, Results and Discussion; Figure 3C visually inspected | supports | A glucose amendment increases fumigation-extraction microbial carbon in rendzic Leptosol subsoil at 27 and 64 hours after tracer addition. The source pH is 4.8 and it is not demonstrated to be eutric. No carbon-only limitation, phosphate-processing location or exact gene mechanism is established. |
| E4 | https://doi.org/10.1051/agro:2001165; Hénault et al. 2001 original complete Methods, Results and Discussion; Figure 3 visually inspected | supports | In the author-classified Eutric Leptosol, 2.5% acetylene increases accumulated N2O in nitrate-fed anaerobic slurries and suppresses disappearance of separately added N2O. Three replicate flasks, 20 degrees C and separate nitrate/N2O arms bound the inference. The Gleyic Luvisol carbon experiment and observational field ranking are not transferred. Modern diagnostic chemistry is insufficient to reclassify the historical sample. |
| E5 | https://doi.org/10.1038/s41396-021-01079-6; Sun et al. original PMC main Methods, selected Results and Discussion | supports | Triplicate Da'an solonetz microcosms receive weekly urea, with or without 100 Pa acetylene, at 28 degrees C and 60% maximum water-holding capacity. The endpoint is net nitrite-plus-nitrate nitrogen accumulation over 56 days. Farmland contrasts do not isolate salinity, and gene presence does not establish mechanistic mediation. Both supplied CO2 and urea were labeled in the 13C design. |
| E6 | https://doi.org/10.1038/s41396-021-01079-6; Original Figure 2a and complete caption, visually inspected | supports | Solonetz urea-only and urea-plus-acetylene bars differ in net oxidized-N accumulation and carry letters a and c, respectively, with P &lt; 0.05 under the paper's ANOVA/Duncan comparisons. Initial and inhibitor-treated NOx pools remain nonzero. The N2O endpoint is excluded because its supplemental measurement and aggregation details were inaccessible. |
| E7 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FENVO_00002241; Complete current OLS term response | supports | ENVO:00002241 is active with canonical label leptosol and the maintained definition. Gravelly soil and stony soil are returned as untyped synonym strings and obo_synonym is null; this response does not validate their exact relation types. The GOLD canonical label supplies the grounding independently. |
| E8 | src/habitatmech/seed.py; Complete private projection with all 203 maintained overlays | supports | Only the three intended complete concepts change among 3209. All source identity/count fields, taxa, labels, paths, parents and grounding statuses remain intact. Three candidate graphs contain eleven nodes and eight edges. Eutric loses only the displaced bare qualifier synonym and gains the corrected definition. |

## Limits And Additional Notes

- Pre-application assessment at d14: no scientific record changes, graph events, histories or coverage increment. This bundle preserves the inspected evidence while upstream reconciliation remains pending.
- Same-agent scientific assessment, not independent peer review.
- Spohn PDF is all rights reserved; Hénault HAL PDF and Sun article/figure have no inspected explicit redistribution permission. These originals remain private and unregistered. The three user-specified local-only papers are unrelated and remain local.
- The official CC Attribution WRB original and public OLS metadata were durably registered, independently hash-verified, with exit 2 publication pending; neither is reported shared.
- Sun supplementary DOCX download returned 1816-byte HTML and was rejected; publisher extraction also failed. N2O measurement/aggregation details and exact protein mediation are not inferred.
- OLS confirms the canonical leptosol identity but does not expose typed synonym annotations. Existing gravelly/stony exact aliases are preserved without claiming their relation types independently verified.
- The MDPI Land 12:2107 candidate conflicts between Eutric and Dystric in its Methods and was not selected as Eutric evidence.
- The GOLD classification edition is unspecified. Hénault does not provide all chemical/horizon data needed for a modern Eutric diagnosis.
- The baseline full quality check failed its curation-floor gate because newly landed main changes are absent from this branch; existing private preparation must be re-proved after reconciliation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T113302Z-leptosol-eutric-solonetz-assays
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Leptosol, eutric leptosol and solonetz: scoped laboratory evidence'
started_at: '2026-12-11T11:33:02Z'
finished_at: '2026-12-11T11:33:02Z'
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
summary: Three original controlled soil assays support eight scoped edges. Correct
  the eutric definition and bare-qualifier alias while retaining the distinct soil
  identities and source counts. Private native projection passes; upstream reconciliation
  and maintained application remain pending.
source:
  git_revision: d14b0d2af73c50e6e360023132c4942c75685bda
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: d7952120d3b3d9eb670a19ff2daabc988281cc14943f4861498548f96f73bfb5
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5a8e82b6a301a13be7109674aceeb23a361d276ac0944047fd7e39a37e67e1be
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 08eb8f73da4d186eff5717d9e710f15ca6d4249921d25c523f7624a8470c3ed3
    role: context
  - path: curation/term_requests.tsv
    sha256: 4e19c0fdcd6bba306b8d45f3e8a42fcde3f7bad653a300b49a6007e241b1e20d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/eutric.yaml
    sha256: dee3966c3e07ab70499276feb1a8a0a7d85dcb0fd260d6e64853d81ba09f2a7e
    role: target
  - path: data/habitats/terrestrial/leptosol.yaml
    sha256: d5968dd0dd8c37d7972ae9ef9b6541188b88318148cabc24aa149f873fa7a336
    role: target
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: e1729c4590797db551887436d4db4285060b0a248edcdf585db78c454319a876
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
    sha256: 4826173349f21c20f2609e39a227c08d2389c8e95fe3f656dcf2b1b77cd754e4
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00002241
  path: data/habitats/terrestrial/leptosol.yaml
  label: leptosol
  kind: generated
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
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
- target_id: habitatmech:GOLD.bfd28de801
  path: data/habitats/terrestrial/eutric.yaml
  label: eutric leptosol
  kind: generated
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
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
- target_id: ENVO:00002255
  path: data/habitats/terrestrial/solonetz.yaml
  label: solonetz
  kind: generated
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
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
scope:
  description: Whole three soil-class records, all five proposed authoritative rows
    and every proposed graph edge.
  selection: Three true soil classes in the expanded frozen 225-record soil-priority
    roster, chosen after the narrower filename-based inventory was exhausted.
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
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Whole three maintained records and exact native source/ontology rows
  summary: Leptosol and Solonetz match canonical soil classes; Eutric is a qualified
    Leptosol source mint. Frozen zero counts remain omitted for the first two source
    leaves; Solonetz has four ORGANISM assertions across two nodes. The later Eutric
    inventory reports three BioSamples and one study without changing the frozen counts.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: 6461015bbb891836997adadd539d46d6510147902a9c36bef7638ef6406aaa5d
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
  kind: primary_source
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
  reference: src/habitatmech/seed.py
  locator: Complete private projection with all 203 maintained overlays
  summary: Only the three intended complete concepts change among 3209. All source
    identity/count fields, taxa, labels, paths, parents and grounding statuses remain
    intact. Three candidate graphs contain eleven nodes and eight edges. Eutric loses
    only the displaced bare qualifier synonym and gains the corrected definition.
  accessed_at: '2026-12-11T11:33:02Z'
  support: supports
  snapshot_sha256: ffa51f21da39f3f9a830ec58603f6616d1fd3f81083cb46d3587d936eac0c4c9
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
checks:
- check_id: C1
  name: Private candidate or current record schema
  command: just validate-causal .temp/soil-causal-20261210/leptosol-soil-class-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: Observed terminal exit 0; log SHA256 03767c94504c66fd557ee559d13f491f9a58a122bcc99007c9baa448212c4edf
- check_id: C2
  name: Private candidate or current record schema
  command: just validate-strict data/habitats/terrestrial/leptosol.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: Observed terminal exit 0; log SHA256 b080bf5b5811af3c8bd6ce0aab36a5b1b1073befa458682692203c91f59e16bd
- check_id: C3
  name: Private candidate or current record schema
  command: just validate-causal .temp/soil-causal-20261210/eutric-soil-class-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: Observed terminal exit 0; log SHA256 46c213bdd231c0a8ef2b37f5a8c832e2759ec5dcde6b2dbe462109028b360131
- check_id: C4
  name: Private candidate or current record schema
  command: just validate-strict data/habitats/terrestrial/eutric.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: Observed terminal exit 0; log SHA256 21bc41b27e489fca2f2dee9c8ff66445a28a95773edf474022226b1632d3997b
- check_id: C5
  name: Private candidate or current record schema
  command: just validate-causal .temp/soil-causal-20261210/solonetz-soil-class-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: Observed terminal exit 0; log SHA256 c0a74d117350312e26dee2391d3b0dc1d4ffa8e96da1f37c452e7fdad09b4e88
- check_id: C6
  name: Private candidate or current record schema
  command: just validate-strict data/habitats/terrestrial/solonetz.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: Observed terminal exit 0; log SHA256 f1409ddc896fddd5a36bc16fb732c01b74820cfbe622af3966ce8dd859fcd9a0
- check_id: C7
  name: Complete native projection
  command: uv run python .temp/soil-causal-20261210/prove_soil_class_triad.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  summary: 'Observed terminal exit 0: 3209 concepts, 206 graph owners, 225 graphs.
    Only three owners change and all source counts remain intact.'
- check_id: C8
  name: Current baseline full quality check
  command: just qc
  status: failed
  required: true
  exit_code: 1
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
  summary: The baseline completed 1283 tests with 27 skips, then failed the curation-floor
    gate after origin/main advanced to b90814a97 with additional soil-curation rows.
    This does not validate applied candidates. Upstream reconciliation, regenerated
    canaries and fresh applied gates are pending.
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
  summary: Leptosol and solonetz retain exact canonical identities. Eutric remains
    a minted qualified leptosol with a current definition whose edition is explicit;
    historical samples are not rediagnosed.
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
  description: Reconcile upstream soil changes, re-prove, and apply the three candidates.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00002241
  - habitatmech:GOLD.bfd28de801
  - ENVO:00002255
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
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative input or constraint
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Reconcile main b90814a97 and preserve both branches' authoritative row identities
    before reusing private plans.
  - Re-prove candidates against the resulting source commit; existing guarded unified13
    helpers cannot run under their original failed-baseline precondition.
  - Apply only supported native rows and three actual ADD_CAUSAL_GRAPH events, with
    corresponding append-only histories.
  - Read complete forced canaries and preserve source counts, labels, slugs, parents,
    old events and the separation of classification editions.
  - Run causal, strict, evidence, ontology-label, relevant regression, reproduction,
    site, history and full-QC gates; save linked applied assessments.
limitations:
- 'Pre-application assessment at d14: no scientific record changes, graph events,
  histories or coverage increment. This bundle preserves the inspected evidence while
  upstream reconciliation remains pending.'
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
- The baseline full quality check failed its curation-floor gate because newly landed
  main changes are absent from this branch; existing private preparation must be re-proved
  after reconciliation.
links:
- https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf
- https://doi.org/10.1016/j.soilbio.2013.02.013
- https://doi.org/10.1051/agro:2001165
- https://doi.org/10.1038/s41396-021-01079-6
```
