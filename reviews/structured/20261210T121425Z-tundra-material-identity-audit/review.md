# Tundra soil and organic horizon: material boundaries before causal enrichment

- Review: 20261210T121425Z-tundra-material-identity-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T12:05:02Z
- Finished UTC: 2026-12-10T12:14:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three major findings affect the area/soil merge and organic-horizon definition/parent. Three private overlays contain four graphs and sixteen edges; none is applied, and the new soil owner still requires a reviewed unmerge.

## Scope And Provenance

Two complete maintained/generated owners and exact source/ontology context were inspected before preparing causal enrichment and an associated GOLD-source unmerge.

Selection: Explicit tundra area and organic-horizon targets encountered during soil-priority causal-graph curation.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 470dd5166c3c8c863fec0c1f7422f74a9a3ef8eb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000112 | data/habitats/terrestrial/area_of_tundra.yaml | generated | area of tundra |
| habitatmech:GOLD.9c5489a2c7 | data/habitats/terrestrial/organic_layer.yaml | generated | tundra soil organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict current-record validation: area_of_tundra | passed | True | ENVO:00000112 | One file scanned; zero error rows. |
| Strict current-record validation: organic_layer | passed | True | habitatmech:GOLD.9c5489a2c7 | One file scanned; zero error rows. |
| Private overlay schema: area_of_tundra | passed | False | ENVO:00000112, habitatmech:GOLD.9c5489a2c7 | Private draft passed LinkML schema validation. Owner existence and scientific support are separate checks. |
| Private overlay schema: organic_layer | passed | False | ENVO:00000112, habitatmech:GOLD.9c5489a2c7 | Private draft passed LinkML schema validation. Owner existence and scientific support are separate checks. |
| Private overlay schema: tundra_soil | passed | False | ENVO:00000112, habitatmech:GOLD.9c5489a2c7 | Private draft passed LinkML schema validation. Owner existence and scientific support are separate checks. |
| Private overlay owner-integrity check | failed | False | ENVO:00000112, habitatmech:GOLD.9c5489a2c7 | Correctly rejected missing live HabitatRecord habitatmech:GOLD.d808a23d62. The unmerge and its forced canary remain prerequisites; no owner guard was weakened. |
| Full offline quality gates | unavailable | True | ENVO:00000112, habitatmech:GOLD.9c5489a2c7 | The prior science-batch QC run remains active and has reported a citation-format failure. Review-base publication approval is pending. No final scientific completion is claimed. |

## Scientific And Domain Assessments

### Soil versus geographic area

identity: concern. Targets: ENVO:00000112.

GOLD and PREGO do not describe coterminous habitat identities in the current merge.

### Organic-horizon definition and citation identity

evidence: concern. Targets: habitatmech:GOLD.9c5489a2c7.

The primary studies support a tundra organic horizon and explicit experimental examples; the existing citation and universal vertical profile need correction.

### Strictly broader layer parent

grounding: concern. Targets: habitatmech:GOLD.9c5489a2c7.

Organic horizon supplies the material-layer genus; a containing area is not a valid is-a parent.

### Scoped graph candidates

graph: supported. Targets: ENVO:00000112, habitatmech:GOLD.9c5489a2c7.

Prepared area/soil field-DNA examples and soil/horizon isotope-incorporation examples keep measured endpoints and habitat owners explicit. They are drafts, not applied or scientifically completed records.

### Identifier and published-URL continuity

provenance: supported. Targets: ENVO:00000112.

Reuse the existing GOLD source-concept identity for the same concept. Regenerate its retained historical redirect after unmerging; do not allocate an unrelated sequential identifier or edit the generated retirement map.

## Findings

### F1: A GOLD soil concept is merged into a vegetated-area identity

major / open / confirmed; issue key: tundra-gold-soil-area-conflation.

Separate the GOLD soil source using its existing source-derived identifier. Retain PREGO under ENVO:00000112 and preserve each source count and unit. Regenerate the false soil parent and inspect all child-parent and historical-redirect effects.

### F2: Organic-horizon evidence includes a medical PMID and an unsupported universal soil profile

major / open / confirmed; issue key: tundra-organic-horizon-citation-and-profile.

Replace the mismatched citation and define the tundra organic horizon using inspected material evidence. Organic matter can occur within the active layer; the current mineral-active-layer/permafrost arrangement must not be imposed as the class definition.

### F3: The organic horizon inherits its containing area as a broader habitat

major / open / confirmed; issue key: tundra-organic-horizon-context-parent.

Use a strictly broader organic-horizon genus and remove the context-only area parent through authoritative definition/parent controls. Reassess the relation to the separately unmerged tundra soil; a containing whole is not automatically a superclass of its layer.

## Recommended Actions And Acceptance Checks

### R1

Unmerge only the exact GOLD soil source, correct the organic-horizon definition and broader genus, reconcile affected child-parent exclusions, append history, add scoped overlays and regenerate through forced canaries.

- Area, soil and horizon identities remain distinct, with original source units preserved.
- The existing source-derived identifier is retained and the historical redirect resolves to its live soil owner.
- The pending permafrost context exclusion is reconciled with the new soil parent after the unmerge.
- Individual schemas, all-overlay owner integrity, forced canaries, strict validation, ontology correspondence, reproduction, history, redirects, render and full QC pass before final scientific completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/area_of_tundra.yaml; Whole record; exact GOLD and PREGO source attestations, parents and curation history | supports | The exact ENVO vegetated-area owner carries both a GOLD soil-path source and a PREGO area source. It inherits soil as a broader class, although its ontology superclass is vegetated area. GOLD has 98 ORGANISM assertions; PREGO has 73 TAXON assertions and 25 emitted ranked source associations. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Terrestrial &gt; Soil &gt; Tundra; gold_path_triads.tsv and gold_path_biosamples.tsv at that exact path | supports | The GOLD source is a soil branch with bulk-soil, organic-layer and permafrost children. Its medium triad identifies soil, while broad/local values describe terrestrial and vegetation context. The triad corroborates the full path; it is not adopted as identity by itself. Separate biosample counts are not substituted for organism assertions. |
| E3 | data/raw/ontology_terms.tsv; ENVO:00000112, ENVO:01001305, ENVO:03600018, ENVO:03600030 and ENVO:06105266; corresponding subclass edges | supports | Area of tundra is a vegetated geographic area. Organic horizon is a soil horizon composed primarily of organic matter. These supplied definitions distinguish the containing area, soil material and organic layer; a context container is not a strictly broader class of a layer. |
| E4 | curation/term_requests.tsv; Identifier habitatmech:GOLD.9c5489a2c7 in term_requests.tsv and decisions.tsv; whole organic_layer record | supports | The organic-horizon definition cites an unrelated PMID and assumes a surface organic layer above a mineral active layer and permafrost. Its current parents include the containing tundra area. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/24603570/; Exact CBORG Valency lookup, corroborating the preceding permafrost-variant citation audit | supports | PMID 24603570 is an Alzheimer clinical-translation commentary with DOI 10.1136/bmj.g1853. It cannot support this soil definition. The separately written DOI 10.1038/nature13164 identifies a different methane-temperature meta-analysis, whose full methods were not assessed here. |
| E6 | https://doi.org/10.1073/pnas.1901307116; Johnston et al. 2019 original PMC HTML: Site Description, Sampling, and Respiration Measurements; Figures 1 and 3 | supports | The CiPEHR site has an organic-rich upper 45-65 cm and the 15-25 cm samples were in the active layer. Six paired plots experienced field snow warming. These observations support organic active-layer soil and separately scoped DNA endpoints, not a universal organic layer positioned above a wholly mineral active layer. |
| E7 | https://doi.org/10.1128/AEM.02865-08; Rinnan and Baath 2009 original PMC HTML: Methods, Results, Tables 1-3, Discussion; original Figures 1 and 3 visually inspected | supports | The Abisko heath samples came from the upper 5 cm within a 12-15 cm organic horizon; the source reports approximately 89% soil organic matter. Six independent plot samples each pooled three cores. Labeled glucose and starch carbon was recovered in microbial lipids at 15 C. Biomarker recovery does not establish total biomass stimulation, whole-soil decomposition, a particular species or an isolated enzyme mechanism. The original full text and both figures have durable local receipts with Drive publication pending. |
| E8 | data/habitats/RETIRED.tsv; Row tundra-habitatmech-gold-d808a23d62 and scripts/build_redirects.py::build | supports | The existing GOLD source identifier was previously merged into the area record and retains a published historical redirect. The native seeder reproduces that content-derived source identifier. A reviewed unmerge must preserve its concept identity and regenerate the historical redirect to the live soil owner; the builder has a live-identifier/label-change route. No redirect was changed in this audit. |
| E9 | .temp/soil-causal-20261210/tundra-material-draft-validation.log; Private native all-overlay checker, followed by three individual LinkML schema checks | supports | All three private overlays pass individual schema validation. The all-overlay checker correctly rejects the proposed tundra-soil overlay because its source concept has not yet been unmerged into a live record. The native owner-existence guard remains intact. |

## Limits And Additional Notes

- Partial self-review; no scientific input or generated record changed during this assessment.
- Rinnan tracer endpoints are lipid incorporation, with pool dilution, biomarker specificity and label recycling limits. They do not establish global decomposition or total biomass stimulation.
- Johnston field warming changes the ecological and thaw context as well as temperature; DNA-relative abundance is not expression or biochemical mediation.
- The organic definition does not require assuming that Rinnan measured permafrost absence; only the supported organic-horizon identity is used.
- The native all-overlay check remains failed until the proposed source owner exists. No fake generated record was made to pass it.
- Retained-base publication awaits explicit approval. Both long-running QC and review-integrity processes are still active.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T121425Z-tundra-material-identity-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Tundra soil and organic horizon: material boundaries before causal enrichment'
started_at: '2026-12-10T12:05:02Z'
finished_at: '2026-12-10T12:14:25Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and identity assessment by the curation agent;
    no independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Three major findings affect the area/soil merge and organic-horizon definition/parent.
  Three private overlays contain four graphs and sixteen edges; none is applied, and
  the new soil owner still requires a reviewed unmerge.
source:
  git_revision: 470dd5166c3c8c863fec0c1f7422f74a9a3ef8eb
  state: git_commit
  inputs:
  - path: .claude/skills/add-yaml-record/SKILL.md
    sha256: cf0871b27771864c2551ebf281ddb6e2b7c735957029669c117236f5e27eeb03
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/manage-identifiers/SKILL.md
    sha256: 104633f97017afc436c14da21cf92d3949bab8e3b577f2af1004129901f290bd
    role: context
  - path: curation/decisions.tsv
    sha256: 087e894682b751e1ef88e476388ef5d15227feb048081c72958ea35805fb6fe9
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 84e5214713a21033312eb9c512fe38f44865662f934a4e679d45e827b16ff780
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4c1eac15d5a700b3687090f38cd08eb8d6434ba37772aa3c4e42c6df5433fda5
    role: context
  - path: curation/redirects_retracted.tsv
    sha256: 0f1e9af8881f5a5db19f87de06b3b3d1800cfac8101699b380388c0a1a1e9a19
    role: context
  - path: curation/term_requests.tsv
    sha256: b99f539310a00c91565502dce3cde8c523ffe964debfb04ea3ebd82e2163eefa
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: 77f729ea01ba7a584c5babd8e415ab4a89a75a296cf9421f79c24e3602b8e601
    role: context
  - path: data/habitats/terrestrial/area_of_tundra.yaml
    sha256: 1d1991bcb6236a2425a7c5f04bb60daeecc78f8dd240a2eb26823534cb8be142
    role: target
  - path: data/habitats/terrestrial/organic_layer.yaml
    sha256: 5657b2da00e9e65b5a070dd2b04e86c4eb1ffd0b0e1f158b77b0b1778715893f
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
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: scripts/build_redirects.py
    sha256: 4b15f3417fe03ae3cc8e884adcbc331281f8ee62999e7520b2761c976a0aa3b7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00000112
  path: data/habitats/terrestrial/area_of_tundra.yaml
  label: area of tundra
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
- target_id: habitatmech:GOLD.9c5489a2c7
  path: data/habitats/terrestrial/organic_layer.yaml
  label: tundra soil organic horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
scope:
  description: Two complete maintained/generated owners and exact source/ontology
    context were inspected before preparing causal enrichment and an associated GOLD-source
    unmerge.
  selection: Explicit tundra area and organic-horizon targets encountered during soil-priority
    causal-graph curation.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  exclusions:
  - target: The future habitatmech:GOLD.d808a23d62 standalone record
    reason: Its source identity and proposed draft were inspected, but no live generated
      record exists yet.
  - target: Independent ecological validation of every PREGO taxon association
    reason: Source counts and ranked association provenance were inspected; all 73
      source taxa were not independently established as characteristic occupancy.
checks:
- check_id: C1
  name: 'Strict current-record validation: area_of_tundra'
  command: just validate-strict data/habitats/terrestrial/area_of_tundra.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000112
  summary: One file scanned; zero error rows.
- check_id: C2
  name: 'Strict current-record validation: organic_layer'
  command: just validate-strict data/habitats/terrestrial/organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  summary: One file scanned; zero error rows.
- check_id: C3
  name: 'Private overlay schema: area_of_tundra'
  command: just validate-causal .temp/soil-causal-20261210/tundra-material-next-drafts/area_of_tundra.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  summary: Private draft passed LinkML schema validation. Owner existence and scientific
    support are separate checks.
- check_id: C4
  name: 'Private overlay schema: organic_layer'
  command: just validate-causal .temp/soil-causal-20261210/tundra-material-next-drafts/organic_layer.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  summary: Private draft passed LinkML schema validation. Owner existence and scientific
    support are separate checks.
- check_id: C5
  name: 'Private overlay schema: tundra_soil'
  command: just validate-causal .temp/soil-causal-20261210/tundra-material-next-drafts/tundra_soil.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  summary: Private draft passed LinkML schema validation. Owner existence and scientific
    support are separate checks.
- check_id: C6
  name: Private overlay owner-integrity check
  command: just validate-causal-all --root .temp/soil-causal-20261210/tundra-material-next-drafts
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  summary: Correctly rejected missing live HabitatRecord habitatmech:GOLD.d808a23d62.
    The unmerge and its forced canary remain prerequisites; no owner guard was weakened.
- check_id: C7
  name: Full offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  summary: The prior science-batch QC run remains active and has reported a citation-format
    failure. Review-base publication approval is pending. No final scientific completion
    is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/area_of_tundra.yaml
  locator: Whole record; exact GOLD and PREGO source attestations, parents and curation
    history
  summary: The exact ENVO vegetated-area owner carries both a GOLD soil-path source
    and a PREGO area source. It inherits soil as a broader class, although its ontology
    superclass is vegetated area. GOLD has 98 ORGANISM assertions; PREGO has 73 TAXON
    assertions and 25 emitted ranked source associations.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Terrestrial > Soil > Tundra; gold_path_triads.tsv and gold_path_biosamples.tsv
    at that exact path
  summary: The GOLD source is a soil branch with bulk-soil, organic-layer and permafrost
    children. Its medium triad identifies soil, while broad/local values describe
    terrestrial and vegetation context. The triad corroborates the full path; it is
    not adopted as identity by itself. Separate biosample counts are not substituted
    for organism assertions.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
- evidence_id: E3
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000112, ENVO:01001305, ENVO:03600018, ENVO:03600030 and ENVO:06105266;
    corresponding subclass edges
  summary: Area of tundra is a vegetated geographic area. Organic horizon is a soil
    horizon composed primarily of organic matter. These supplied definitions distinguish
    the containing area, soil material and organic layer; a context container is not
    a strictly broader class of a layer.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Identifier habitatmech:GOLD.9c5489a2c7 in term_requests.tsv and decisions.tsv;
    whole organic_layer record
  summary: The organic-horizon definition cites an unrelated PMID and assumes a surface
    organic layer above a mineral active layer and permafrost. Its current parents
    include the containing tundra area.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/24603570/
  locator: Exact CBORG Valency lookup, corroborating the preceding permafrost-variant
    citation audit
  summary: PMID 24603570 is an Alzheimer clinical-translation commentary with DOI
    10.1136/bmj.g1853. It cannot support this soil definition. The separately written
    DOI 10.1038/nature13164 identifies a different methane-temperature meta-analysis,
    whose full methods were not assessed here.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
  snapshot_sha256: 27b3f4f139cba0ce82290fd0fbcfd5803e8fb4438a18009a98dcee16b85cb956
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1901307116
  locator: 'Johnston et al. 2019 original PMC HTML: Site Description, Sampling, and
    Respiration Measurements; Figures 1 and 3'
  summary: The CiPEHR site has an organic-rich upper 45-65 cm and the 15-25 cm samples
    were in the active layer. Six paired plots experienced field snow warming. These
    observations support organic active-layer soil and separately scoped DNA endpoints,
    not a universal organic layer positioned above a wholly mineral active layer.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
  snapshot_sha256: ccd387f743758b05273bb0c0dd8c51246bee7a3735d8c12bd94a02e2a080d170
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.02865-08
  locator: 'Rinnan and Baath 2009 original PMC HTML: Methods, Results, Tables 1-3,
    Discussion; original Figures 1 and 3 visually inspected'
  summary: The Abisko heath samples came from the upper 5 cm within a 12-15 cm organic
    horizon; the source reports approximately 89% soil organic matter. Six independent
    plot samples each pooled three cores. Labeled glucose and starch carbon was recovered
    in microbial lipids at 15 C. Biomarker recovery does not establish total biomass
    stimulation, whole-soil decomposition, a particular species or an isolated enzyme
    mechanism. The original full text and both figures have durable local receipts
    with Drive publication pending.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
  snapshot_sha256: c9f45419dc4d40dc94487b0940a3cbec2b6e5186fb121c2dca58485985a55299
- evidence_id: E8
  kind: record_content
  reference: data/habitats/RETIRED.tsv
  locator: Row tundra-habitatmech-gold-d808a23d62 and scripts/build_redirects.py::build
  summary: The existing GOLD source identifier was previously merged into the area
    record and retains a published historical redirect. The native seeder reproduces
    that content-derived source identifier. A reviewed unmerge must preserve its concept
    identity and regenerate the historical redirect to the live soil owner; the builder
    has a live-identifier/label-change route. No redirect was changed in this audit.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/tundra-material-draft-validation.log
  locator: Private native all-overlay checker, followed by three individual LinkML
    schema checks
  summary: All three private overlays pass individual schema validation. The all-overlay
    checker correctly rejects the proposed tundra-soil overlay because its source
    concept has not yet been unmerged into a live record. The native owner-existence
    guard remains intact.
  accessed_at: '2026-12-10T12:13:57Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil versus geographic area
  outcome: concern
  summary: GOLD and PREGO do not describe coterminous habitat identities in the current
    merge.
  target_ids:
  - ENVO:00000112
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: evidence
  topic: Organic-horizon definition and citation identity
  outcome: concern
  summary: The primary studies support a tundra organic horizon and explicit experimental
    examples; the existing citation and universal vertical profile need correction.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
- assessment_id: A3
  area: grounding
  topic: Strictly broader layer parent
  outcome: concern
  summary: Organic horizon supplies the material-layer genus; a containing area is
    not a valid is-a parent.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  evidence_ids:
  - E3
  - E4
- assessment_id: A4
  area: graph
  topic: Scoped graph candidates
  outcome: supported
  summary: Prepared area/soil field-DNA examples and soil/horizon isotope-incorporation
    examples keep measured endpoints and habitat owners explicit. They are drafts,
    not applied or scientifically completed records.
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  evidence_ids:
  - E6
  - E7
  - E9
- assessment_id: A5
  area: provenance
  topic: Identifier and published-URL continuity
  outcome: supported
  summary: Reuse the existing GOLD source-concept identity for the same concept. Regenerate
    its retained historical redirect after unmerging; do not allocate an unrelated
    sequential identifier or edit the generated retirement map.
  target_ids:
  - ENVO:00000112
  evidence_ids:
  - E8
findings:
- finding_id: F1
  issue_key: tundra-gold-soil-area-conflation
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: A GOLD soil concept is merged into a vegetated-area identity
  description: Separate the GOLD soil source using its existing source-derived identifier.
    Retain PREGO under ENVO:00000112 and preserve each source count and unit. Regenerate
    the false soil parent and inspect all child-parent and historical-redirect effects.
  target_ids:
  - ENVO:00000112
  field_paths:
  - identifier
  - source_attestations
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2388
- finding_id: F2
  issue_key: tundra-organic-horizon-citation-and-profile
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Organic-horizon evidence includes a medical PMID and an unsupported universal
    soil profile
  description: Replace the mismatched citation and define the tundra organic horizon
    using inspected material evidence. Organic matter can occur within the active
    layer; the current mineral-active-layer/permafrost arrangement must not be imposed
    as the class definition.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2388
- finding_id: F3
  issue_key: tundra-organic-horizon-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: The organic horizon inherits its containing area as a broader habitat
  description: Use a strictly broader organic-horizon genus and remove the context-only
    area parent through authoritative definition/parent controls. Reassess the relation
    to the separately unmerged tundra soil; a containing whole is not automatically
    a superclass of its layer.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  field_paths:
  - parent_habitats
  evidence_ids:
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2388
actions:
- action_id: R1
  description: Unmerge only the exact GOLD soil source, correct the organic-horizon
    definition and broader genus, reconcile affected child-parent exclusions, append
    history, add scoped overlays and regenerate through forced canaries.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00000112
  - habitatmech:GOLD.9c5489a2c7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_of_tundra.yaml
    role: Proposed exact-owner mechanism overlay after identity correction
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_layer.yaml
    role: Proposed exact-owner mechanism overlay after identity correction
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Proposed exact-owner mechanism overlay after identity correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Suppress the displaced ambiguous GOLD Tundra label as an exact synonym of
      the new soil definition
  generator: src/habitatmech/seed.py via write_validated_habitat; native redirect
    and site builders
  acceptance_checks:
  - Area, soil and horizon identities remain distinct, with original source units
    preserved.
  - The existing source-derived identifier is retained and the historical redirect
    resolves to its live soil owner.
  - The pending permafrost context exclusion is reconciled with the new soil parent
    after the unmerge.
  - Individual schemas, all-overlay owner integrity, forced canaries, strict validation,
    ontology correspondence, reproduction, history, redirects, render and full QC
    pass before final scientific completion.
limitations:
- Partial self-review; no scientific input or generated record changed during this
  assessment.
- Rinnan tracer endpoints are lipid incorporation, with pool dilution, biomarker specificity
  and label recycling limits. They do not establish global decomposition or total
  biomass stimulation.
- Johnston field warming changes the ecological and thaw context as well as temperature;
  DNA-relative abundance is not expression or biochemical mediation.
- The organic definition does not require assuming that Rinnan measured permafrost
  absence; only the supported organic-horizon identity is used.
- The native all-overlay check remains failed until the proposed source owner exists.
  No fake generated record was made to pass it.
- Retained-base publication awaits explicit approval. Both long-running QC and review-integrity
  processes are still active.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2388
- https://github.com/CultureBotAI/HabitatMech/issues/2386
- https://github.com/CultureBotAI/HabitatMech/issues/2389
```
