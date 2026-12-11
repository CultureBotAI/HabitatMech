# Sandy grassland soil and agricultural loam soil: scoped experimental graphs

- Review: 20261211T145056Z-texture-qualified-soil-experiments
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:48:09.745732Z
- Finished UTC: 2026-12-11T14:50:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two distinct experiments support additions to two qualified soil habitats. A sandy-grassland assay supports a pH-treatment contrast in an operational N2O ratio. A cultivated-loam DNA-SIP experiment supports four parallel DCD responses. Both retain exact material/use scope, replication and measurement limits.

## Scope And Provenance

Two whole current records, exact native input rows, all seven proposed edges and original source Methods/Results/figures.

Selection: Current sandy-grassland and agricultural-loam soil owners, outside the frozen thirty-owner batch.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.71d0a34937 | data/habitats/terrestrial/sandy_grassland_soil.yaml | generated | sandy grassland soil |
| habitatmech:GOLD.842c30e44d | data/habitats/terrestrial/agricultural_loam_soil.yaml | generated | agricultural loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.71d0a34937 | passed | True | habitatmech:GOLD.71d0a34937 | Terminal exit 0; log SHA256 7277ee714661cfe1bdb77c69c65b938b298ca5cddb42e7887556483d675d03c9 |
| baseline-strict habitatmech:GOLD.71d0a34937 | passed | True | habitatmech:GOLD.71d0a34937 | Terminal exit 0; log SHA256 88f2b1b08407409e0cc4b4241b65d099139cbb57910be8be588fd35febc164b8 |
| candidate-schema habitatmech:GOLD.842c30e44d | passed | True | habitatmech:GOLD.842c30e44d | Terminal exit 0; log SHA256 da67f765e7052906608f6b22e379ce66843ecc94a351df9b322955e65863dff9 |
| baseline-strict habitatmech:GOLD.842c30e44d | passed | True | habitatmech:GOLD.842c30e44d | Terminal exit 0; log SHA256 7653776204b844b13e23330ecd66ef295aa96f1eff623d3c672843681fdff92c |
| sandy-grassland-ph complete native proof | passed | True | habitatmech:GOLD.71d0a34937 | Isolated graph-only change; 3218 other complete concepts unchanged. |
| agricultural-loam complete native proof | passed | True | habitatmech:GOLD.842c30e44d | Isolated graph-only change; 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.71d0a34937, habitatmech:GOLD.842c30e44d | Private preparation only; actual events/history, canaries, regeneration and applied checks remain pending. |

## Scientific And Domain Assessments

### Qualified soil boundaries

identity: supported. Targets: habitatmech:GOLD.71d0a34937, habitatmech:GOLD.842c30e44d.

Preserve sandy grassland soil versus particulate sand, and agricultural loam soil versus agricultural land. The sandy classification is reported by the laboratory; loam is explicitly inferred from the tea-soil particle proportions. No parent, definition or source observation changes.

### Sandy-grassland pH contrast

graph: supported. Targets: habitatmech:GOLD.71d0a34937.

The selected pH 8 versus pH 5 contrast supports a lower assay ratio. Keep strong-acid/base additions, glucose/nitrate amendments, pooled site soil and indirect denitrification measurement explicit.

### Parallel DCD responses

graph: supported. Targets: habitatmech:GOLD.842c30e44d.

Retain all four measured pool, gene-copy and isotope-label responses. No causal chain connects these endpoints, and no field flux, crop yield, enzyme activity, dominant species or exact protein identity is inferred.

### Shared evidence and distinct counts

provenance: supported. Targets: habitatmech:GOLD.71d0a34937, habitatmech:GOLD.842c30e44d.

Sandy and loam grassland examples share one published study but use distinct sampled sites. Agricultural-loam, generic-loam and orchard-soil examples reuse the same Hangzhou experiment. Graph multiplicity is not independent study replication. Native organism and BioSample counts remain separate.

## Findings

### F1: Two qualified soil owners lack supported experimental graphs

minor / open / confirmed; issue key: texture-qualified-soil-experimental-graph-gaps.

Add the sandy-grassland pH-assay context/response and the agricultural-loam DCD context/four responses. Retain explicit texture assignment, land-use evidence, native identity and actual measurement scope. Private preparation has not yet changed the corpus.

## Recommended Actions And Acceptance Checks

### A1

Apply both graphs after re-proving the actual later base.

- Re-prove both graphs after the conservative batch; preserve all unrelated fields and existing graphs.
- Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
- Inspect two forced canaries and retain all seven supported edges and their scope.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sandy_grassland_soil.yaml; Whole record and exact native input rows | supports | Sandy grassland soil remains a minted soil habitat with a grassland-soil parent. The earlier replacement of a particulate-sand parent and exclusion of bare Grasslands as an exact synonym are retained. Its two ORGANISM observations are distinct from 33 raw BioSamples. |
| E2 | data/habitats/terrestrial/agricultural_loam_soil.yaml; Whole record and exact native input rows | supports | Agricultural loam soil retains its agricultural-soil and loam parents and 77 ORGANISM observations, distinct from 32 raw BioSamples. It is distinct from the loam-agricultural-land ecosystem record. Native definitions and qualifiers remain unchanged. |
| E3 | https://doi.org/10.3389/fsoil.2024.1342986; Original Methods, Table 1 and Figure 1 | supports | Woods County soil from natural grassland was analytically classified as sand and had natural pH 5.4. Field cores were pooled; triplicate nutrient-amended acid/base assays are laboratory subsamples. Acetylene inhibition estimates a denitrification potential from N2O accumulation rather than directly measuring N2. |
| E4 | https://doi.org/10.3389/fsoil.2024.1342986; Original Figure 2, visually inspected, sand series | supports | The sand-textured grassland soil has a lower operational N2O ratio at pH 8 than at pH 5. The selected contrast is qualitative and does not describe a monotonic response over the complete pH range or a field-emission reduction. |
| E5 | https://doi.org/10.1038/ismej.2011.168; Original article, Soil sampling, Table 1 and DNA-SIP Methods | supports | Hangzhou soil came from a fertilized 50-year-old tea orchard. Table 1 reports 43.4% sand, 41.2% silt and 15.4% clay, supporting a loam inference against the native definition. DNA-SIP bottles contained 10 g prepared soil with 12CO2 or 13CO2, with or without DCD, at 28 degrees Celsius in darkness. Treatment samples were triplicated. |
| E6 | https://doi.org/10.1038/ismej.2011.168; Original Figure 5 and DNA-SIP Results, visually inspected | supports | DCD-treated microcosms show less nitrate accumulation, greater ammonium accumulation and lower thaumarchaeal amoA copy abundance than matched untreated microcosms. These are parallel pool and DNA-count responses. Bacterial amoA declined across treatments and is not assigned a DCD-specific response. |
| E7 | https://doi.org/10.1038/ismej.2011.168; Original Figure 6 and accompanying Results, visually inspected | supports | 13CO2 shifted thaumarchaeal amoA signal to heavier DNA fractions relative to 12CO2 controls. DCD reduced the heavy-fraction signal. This supports inhibitor-sensitive carbon incorporation in the assayed population without identifying a protein accession or DCD binding target. |
| E8 | src/habitatmech/seed.py; Sandy-grassland isolated complete-corpus proof | supports | One graph-only change with three nodes and two edges; all 3218 other complete concepts and all other target fields unchanged. |
| E9 | src/habitatmech/seed.py; Agricultural-loam isolated complete-corpus proof | supports | One graph-only change with six nodes and five edges; all 3218 other complete concepts and all other target fields unchanged. Existing loam and orchard-soil graphs remain untouched. |

## Limits And Additional Notes

- Private partial preparation outside the frozen thirty-owner application and twenty-eight-review save plan; no maintained change or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant original Methods/Results/figures were inspected; raw experimental data were not reanalyzed.
- The sandy-grassland result concerns one pooled Woods County soil. Laboratory triplicates are not geographically replicated field sites. Acid/base chemistry is part of the treatment.
- The N2O endpoint is an operational potential ratio estimated by separate assays; N2 was not directly measured. No field emission factor or enzyme-specific mechanism is established.
- The agricultural-loam assignment is a curator inference from measured sand/silt/clay proportions, not an author-provided class label. Agricultural use is documented by the fertilized tea orchard.
- DCD-associated pool, DNA-copy and isotope-label changes are parallel responses. They do not identify gross mineralization, in situ nitrogen loss, a direct protein binding target or the original GOLD organisms.
- No exact-target or contextual identifier match was found in an ignored-inclusive traversal of all 4,954 maintained structured-review files for either target. This is not a literature or external-issue absence claim.
- Original source files were reused from verified local library objects. Khalifah article and figures have pending publication receipts; Zhang article and figures also have prior pending receipts. No new upload or sync retry was made for these already retained Zhang files, and no sharing success is claimed.
- The full clean-baseline quality gate remains live; actual application checks are pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T145056Z-texture-qualified-soil-experiments
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Sandy grassland soil and agricultural loam soil: scoped experimental graphs'
started_at: '2026-12-11T14:48:09.745732Z'
finished_at: '2026-12-11T14:50:56Z'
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
summary: Two distinct experiments support additions to two qualified soil habitats.
  A sandy-grassland assay supports a pH-treatment contrast in an operational N2O ratio.
  A cultivated-loam DNA-SIP experiment supports four parallel DCD responses. Both
  retain exact material/use scope, replication and measurement limits.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/loam.yaml
    sha256: 3693d6a16369a3eaced761668a250bcca362cdc5834b26670c9191e5c984c348
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/agricultural_loam_soil.yaml
    sha256: 07aaa6568df2737df39246f66c4a91471c131a83360e3fe470692faeec8d1dc2
    role: target
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: 72afd685ee7ae51e9f94847e1da3785091f0bfcbb1eb141332564ca69564b9d4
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.71d0a34937
  path: data/habitats/terrestrial/sandy_grassland_soil.yaml
  label: sandy grassland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.842c30e44d
  path: data/habitats/terrestrial/agricultural_loam_soil.yaml
  label: agricultural loam soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Native causal overlay to create
scope:
  description: Two whole current records, exact native input rows, all seven proposed
    edges and original source Methods/Results/figures.
  selection: Current sandy-grassland and agricultural-loam soil owners, outside the
    frozen thirty-owner batch.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  exclusions:
  - target: Particulate sand and loam-agricultural-land ecosystem
    reason: These are distinct identities and are not changed or credited by soil-material
      examples.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sandy_grassland_soil.yaml
  locator: Whole record and exact native input rows
  summary: Sandy grassland soil remains a minted soil habitat with a grassland-soil
    parent. The earlier replacement of a particulate-sand parent and exclusion of
    bare Grasslands as an exact synonym are retained. Its two ORGANISM observations
    are distinct from 33 raw BioSamples.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: fd815828a704e3a2bd71053407215ba9dfc9a717723d1e52204a8b067a06d441
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_loam_soil.yaml
  locator: Whole record and exact native input rows
  summary: Agricultural loam soil retains its agricultural-soil and loam parents and
    77 ORGANISM observations, distinct from 32 raw BioSamples. It is distinct from
    the loam-agricultural-land ecosystem record. Native definitions and qualifiers
    remain unchanged.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: 1078983420ff8f836f3abe2eeee34591d7a030c95d85c8d90bdf10caa8062627
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Original Methods, Table 1 and Figure 1
  summary: Woods County soil from natural grassland was analytically classified as
    sand and had natural pH 5.4. Field cores were pooled; triplicate nutrient-amended
    acid/base assays are laboratory subsamples. Acetylene inhibition estimates a denitrification
    potential from N2O accumulation rather than directly measuring N2.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: a1a7500132e630770545d058ca18ca2eca5d1f4e8390e6c85dc2a963b2a91863
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Original Figure 2, visually inspected, sand series
  summary: The sand-textured grassland soil has a lower operational N2O ratio at pH
    8 than at pH 5. The selected contrast is qualitative and does not describe a monotonic
    response over the complete pH range or a field-emission reduction.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: 70a06a550f11e81b9bbf0acdcda6bb158067e36f3783c35fea70eb06f5bdb125
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Original article, Soil sampling, Table 1 and DNA-SIP Methods
  summary: Hangzhou soil came from a fertilized 50-year-old tea orchard. Table 1 reports
    43.4% sand, 41.2% silt and 15.4% clay, supporting a loam inference against the
    native definition. DNA-SIP bottles contained 10 g prepared soil with 12CO2 or
    13CO2, with or without DCD, at 28 degrees Celsius in darkness. Treatment samples
    were triplicated.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: 82b8ddede26491e409e68106d2eef4e80ffd80de153d389ae861dbf4debd6fa6
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Original Figure 5 and DNA-SIP Results, visually inspected
  summary: DCD-treated microcosms show less nitrate accumulation, greater ammonium
    accumulation and lower thaumarchaeal amoA copy abundance than matched untreated
    microcosms. These are parallel pool and DNA-count responses. Bacterial amoA declined
    across treatments and is not assigned a DCD-specific response.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: d6a48de2c3e9ede76088f8b0add08baa3e4922727568d65ff9adf9e4ad0e6daa
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Original Figure 6 and accompanying Results, visually inspected
  summary: 13CO2 shifted thaumarchaeal amoA signal to heavier DNA fractions relative
    to 12CO2 controls. DCD reduced the heavy-fraction signal. This supports inhibitor-sensitive
    carbon incorporation in the assayed population without identifying a protein accession
    or DCD binding target.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: 02435a2db2b0dcd9724e0e96beb6256a24c49c7cb82ec667f8a9b7f77b1439b4
- evidence_id: E8
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Sandy-grassland isolated complete-corpus proof
  summary: One graph-only change with three nodes and two edges; all 3218 other complete
    concepts and all other target fields unchanged.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: dec061b9eaad42007b75ed24bbff61eaec6c788045a7148b0a0f87399f3d4293
- evidence_id: E9
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Agricultural-loam isolated complete-corpus proof
  summary: One graph-only change with six nodes and five edges; all 3218 other complete
    concepts and all other target fields unchanged. Existing loam and orchard-soil
    graphs remain untouched.
  accessed_at: '2026-12-11T14:50:56Z'
  support: supports
  snapshot_sha256: 5698f277556dfe9f8f165cde159d7e706a007dea55e349d6a21988f68c38d443
findings:
- finding_id: F1
  issue_key: texture-qualified-soil-experimental-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Two qualified soil owners lack supported experimental graphs
  description: Add the sandy-grassland pH-assay context/response and the agricultural-loam
    DCD context/four responses. Retain explicit texture assignment, land-use evidence,
    native identity and actual measurement scope. Private preparation has not yet
    changed the corpus.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal, not a structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.71d0a34937
  command: just validate-causal .temp/soil-causal-20261210/sandy-grassland-ph-drafts/sandy_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: Terminal exit 0; log SHA256 7277ee714661cfe1bdb77c69c65b938b298ca5cddb42e7887556483d675d03c9
- check_id: C2
  name: baseline-strict habitatmech:GOLD.71d0a34937
  command: just validate-strict data/habitats/terrestrial/sandy_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: Terminal exit 0; log SHA256 88f2b1b08407409e0cc4b4241b65d099139cbb57910be8be588fd35febc164b8
- check_id: C3
  name: candidate-schema habitatmech:GOLD.842c30e44d
  command: just validate-causal .temp/soil-causal-20261210/agricultural-loam-drafts/agricultural_loam_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Terminal exit 0; log SHA256 da67f765e7052906608f6b22e379ce66843ecc94a351df9b322955e65863dff9
- check_id: C4
  name: baseline-strict habitatmech:GOLD.842c30e44d
  command: just validate-strict data/habitats/terrestrial/agricultural_loam_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Terminal exit 0; log SHA256 7653776204b844b13e23330ecd66ef295aa96f1eff623d3c672843681fdff92c
- check_id: C5
  name: sandy-grassland-ph complete native proof
  command: uv run python .temp/soil-causal-20261210/prove_sandy_grassland_ph_graph.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: Isolated graph-only change; 3218 other complete concepts unchanged.
- check_id: C6
  name: agricultural-loam complete native proof
  command: uv run python .temp/soil-causal-20261210/prove_agricultural_loam_graph.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Isolated graph-only change; 3218 other complete concepts unchanged.
- check_id: C7
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  summary: Private preparation only; actual events/history, canaries, regeneration
    and applied checks remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified soil boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Preserve sandy grassland soil versus particulate sand, and agricultural
    loam soil versus agricultural land. The sandy classification is reported by the
    laboratory; loam is explicitly inferred from the tea-soil particle proportions.
    No parent, definition or source observation changes.
- assessment_id: A2
  area: graph
  topic: Sandy-grassland pH contrast
  outcome: supported
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E3
  - E4
  summary: The selected pH 8 versus pH 5 contrast supports a lower assay ratio. Keep
    strong-acid/base additions, glucose/nitrate amendments, pooled site soil and indirect
    denitrification measurement explicit.
- assessment_id: A3
  area: graph
  topic: Parallel DCD responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E5
  - E6
  - E7
  summary: Retain all four measured pool, gene-copy and isotope-label responses. No
    causal chain connects these endpoints, and no field flux, crop yield, enzyme activity,
    dominant species or exact protein identity is inferred.
- assessment_id: A4
  area: provenance
  topic: Shared evidence and distinct counts
  outcome: supported
  target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E2
  - E5
  - E8
  - E9
  summary: Sandy and loam grassland examples share one published study but use distinct
    sampled sites. Agricultural-loam, generic-loam and orchard-soil examples reuse
    the same Hangzhou experiment. Graph multiplicity is not independent study replication.
    Native organism and BioSample counts remain separate.
actions:
- action_id: A1
  description: Apply both graphs after re-proving the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.71d0a34937
  - habitatmech:GOLD.842c30e44d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove both graphs after the conservative batch; preserve all unrelated fields
    and existing graphs.
  - Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
  - Inspect two forced canaries and retain all seven supported edges and their scope.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private partial preparation outside the frozen thirty-owner application and twenty-eight-review
  save plan; no maintained change or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant
  original Methods/Results/figures were inspected; raw experimental data were not
  reanalyzed.
- The sandy-grassland result concerns one pooled Woods County soil. Laboratory triplicates
  are not geographically replicated field sites. Acid/base chemistry is part of the
  treatment.
- The N2O endpoint is an operational potential ratio estimated by separate assays;
  N2 was not directly measured. No field emission factor or enzyme-specific mechanism
  is established.
- The agricultural-loam assignment is a curator inference from measured sand/silt/clay
  proportions, not an author-provided class label. Agricultural use is documented
  by the fertilized tea orchard.
- DCD-associated pool, DNA-copy and isotope-label changes are parallel responses.
  They do not identify gross mineralization, in situ nitrogen loss, a direct protein
  binding target or the original GOLD organisms.
- No exact-target or contextual identifier match was found in an ignored-inclusive
  traversal of all 4,954 maintained structured-review files for either target. This
  is not a literature or external-issue absence claim.
- Original source files were reused from verified local library objects. Khalifah
  article and figures have pending publication receipts; Zhang article and figures
  also have prior pending receipts. No new upload or sync retry was made for these
  already retained Zhang files, and no sharing success is claimed.
- The full clean-baseline quality gate remains live; actual application checks are
  pending.
links:
- https://doi.org/10.3389/fsoil.2024.1342986
- https://doi.org/10.1038/ismej.2011.168
- https://pubmed.ncbi.nlm.nih.gov/22134644/
```
