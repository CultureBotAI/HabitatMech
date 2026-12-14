# Tundra soil: applied tracer and field-warming graph assessment

- Review: 20261212T093042Z-tundra-soil-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:25:51.466674Z
- Finished UTC: 2026-12-12T09:30:42.105532Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both current graphs are supported as scoped experimental examples: isotope-carbon recovery in microbial lipids and field-warming effects on DNA-derived relative abundance. Soil identity and source units are distinct from the surrounding vegetated area. No new finding was identified; final QC, issue acceptance and native review persistence remain pending.

## Scope And Provenance

Whole current record, two graphs, ten node occurrences and eight edges; exact native identity/source/history surfaces; Rinnan main Methods, relevant Results/Discussion, original Tables 1-3 and Figures 1/3; Johnston main Methods, selected Results and original Figures 1/3. Limited comparison to the separate area owner and retired URL map.

Selection: Exact early soil-graph owner lacking a saved exact-target native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d808a23d62 | data/habitats/terrestrial/tundra_soil.yaml | generated | tundra soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.d808a23d62 | Observed terminal exit 0; .temp/soil-causal-20261210/early-tundra_soil-strict.log; SHA256 8799c41eaa3b8068578fd45feddea88c1ba22d65f5d1692eb43be0fa1c89330e |
| overlay | passed | True | habitatmech:GOLD.d808a23d62 | Observed terminal exit 0; .temp/soil-causal-20261210/early-tundra_soil-overlay.log; SHA256 f79890b532324a295b6753a73bfed1dd4947f12f71e2f25d48a99e5ea881d7f5 |
| Native source and graph projection | passed | True | habitatmech:GOLD.d808a23d62 | Captured input bytes match current and committed source. Both complete graphs equal the overlay; no characteristic taxa or environmental-parameter projection is present. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.d808a23d62 | Existing full-QC session 32292 remains active at the frozen base. No terminal success, multi-owner issue acceptance or final persistence is claimed. |

## Scientific And Domain Assessments

### Soil identity, area separation and provenance

identity: supported. Targets: habitatmech:GOLD.d808a23d62.

The GOLD Soil &gt; Tundra source retains its minted material identity and soil parent ENVO:00001998. Two source nodes (5902 and 5950) contribute 98 ORGANISM assertions. The later 455 BioSamples and ten triad-slot samples from two studies are different inventories; medium is soil, while broad/local fields describe context. The bare Tundra label is excluded as an exact material synonym, with the verbatim attestation preserved. The current separate ENVO:00000112 area owner retains PREGO 73 TAXON assertions and an area parent, not soil.

### Five tracer-graph edges

graph: supported. Targets: habitatmech:GOLD.d808a23d62.

Two habitat-to-experiment attachments and three supplies_carbon_to edges agree with the sampled material and isotope results. Glucose-derived PLFA, glucose-derived NLFA 18:1 omega 9 and starch-derived PLFA remain separate endpoints. The graph does not infer total growth from lipid recovery, assign initial starch hydrolysis to a species, or confuse NLFA and PLFA biomarkers.

### Tracer interpretation and replication

evidence: supported. Targets: habitatmech:GOLD.d808a23d62.

Each substrate/time combination has six plot-level samples; cores pooled within a plot are not independent treatment replicates. No unamended-control growth contrast is asserted. Unknown substrate-pool dilution, precursor roles and recycling restrict cross-substrate rates and primary-degrader assignment. The source distinguishes more label at seven days from greater total lipid concentration.

### Three field-warming graph edges

graph: supported. Targets: habitatmech:GOLD.d808a23d62.

One habitat attachment and two treatment-to-DNA endpoints are supported at their separate depths. Snow accumulation and spring snow removal change the field environment, with accompanying thaw and ecological changes; the intervention does not isolate enzyme kinetics. DNA-relative abundance is neither transcription nor absolute organism abundance. Correlations with methane or ecosystem respiration are not graph mediation edges.

### Shared experiment and molecular limits

scope: supported. Targets: habitatmech:GOLD.d808a23d62.

The same primary experiments appear on other properly scoped material/area owners, which does not constitute independent replication. No accession-specific protein, present-day taxonomic reclassification, or molecular causal chain is claimed. Study-specific microbial names retain their original analytical context.

### Current support and unresolved final acceptance

completeness: supported. Targets: habitatmech:GOLD.d808a23d62.

No new curation finding was identified for these eight current edges or this exact owner. Focused checks passed. Issue #2388 also concerns an organic-horizon owner and remains open; this partial same-agent assessment does not close it or substitute for full QC and generated-product acceptance.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tundra_soil.yaml; Whole current record, both overlays and complete displayed append-only owner history | supports | Two graphs contain eight cited edges and no exact protein-instance claim. Native identity, parent, source label and assertion units were inspected. |
| E2 | curation/decisions.tsv; Exact current decisions, term requests, source-label exclusion, PATHS, GOLD inventories and soil ontology row | supports | The GOLD Soil &gt; Tundra source retains its minted material identity and soil parent ENVO:00001998. Two source nodes (5902 and 5950) contribute 98 ORGANISM assertions. The later 455 BioSamples and ten triad-slot samples from two studies are different inventories; medium is soil, while broad/local fields describe context. The bare Tundra label is excluded as an exact material synonym, with the verbatim attestation preserved. The current separate ENVO:00000112 area owner retains PREGO 73 TAXON assertions and an area parent, not soil. |
| E3 | https://doi.org/10.1128/AEM.02865-08; Rinnan and Baath 2009, PMID:19363072; cached original HTML metadata, Methods, Tables 1-3 and relevant Results/Discussion | supports | Six untreated field plots in Abisko each supplied a composite of three upper-five-centimetre organic-soil cores. Labelled glucose or starch was added at 0.5 mg substrate/g wet soil; separate subsamples were incubated 24 h or seven days at 15 C in darkness. Lipid fractions were separated before isotope analysis. Tables distinguish amount of recovered label from total lipid concentration. |
| E4 | https://doi.org/10.1128/AEM.02865-08; Original Figure 1, especially panels B/E, visually read with Figure 3B and Table 3 | supports | Glucose and starch label appears in PLFAs; glucose also labels NLFA 18:1 omega 9. Seven-day total PLFA recovery is 98% of one-day recovery for glucose and 311% for starch. NLFA storage interpretation and later recycling are distinct from measured population growth. |
| E5 | https://doi.org/10.1073/pnas.1901307116; Johnston et al. 2019, PMID:31285347; cached original HTML metadata, design and key Results/statistics passages; complete main Methods read in cached extraction | supports | Three blocks each contained two paired snow-fence comparisons. Cores were collected in May after 4.5 years; depths 15-25 and 45-55 cm were analyzed separately. Metagenome 16S fragments and normalized functional annotations measure DNA composition. Fences enter the mixed model as within-subject factors; Tukey tests compare groups. |
| E6 | https://doi.org/10.1073/pnas.1901307116; Original Figures 1/3 visually read with full legends and relevant Results | supports | At 45-55 cm, Methanosarcinales relative abundance increased from 0.54 to 1.61%; at 15-25 cm, CAZy-relative abundance increased by 7.9%. Figure 1C relates thaw duration to the taxonomic endpoint observationally. Figure 3 normalization uses Swiss-Prot annotations and does not measure enzyme activity. |
| E7 | data/habitats/terrestrial/area_of_tundra.yaml; Limited identity, parent and attestation comparison; issue #2388 current body read and state OPEN | supports | The area record retains PREGO 73 TAXON assertions separately. The retired map routes the historical tundra-habitatmech-gold-d808a23d62 slug to the same live GOLD soil identifier. This is a source-preservation check, not a complete new area-record or live-site review. |

## Limits And Additional Notes

- Session 32292 remains active. This partial private assessment is not saved native evidence, final acceptance or goal-completion credit.
- The tracer experiment is one heath site; the field study is one paired snow-warming experiment. Neither establishes uniform behavior across tundra soils.
- Original Rinnan Figures 1/3 and Johnston Figures 1/3 were visually inspected. Johnston Figure 3 is a small source image; exact effects and statistical interpretation were taken from the accompanying original text and legend, not estimated from pixels.
- The Rinnan original tables, source metadata and key Johnston original HTML passages were checked alongside cached text extractions. No new raw-data, supplementary-file, taxonomic or protein-accession reanalysis was performed.
- Existing source and figure receipts remain durable local pending-publication receipts. No new download/upload or shared-availability claim is made.
- The comparison to the separate area record and retired URL map is limited to identity/provenance. Full issue #2388 acceptance, current rendered redirects and other owners remain under their separate validation workflow.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T093042Z-tundra-soil-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tundra soil: applied tracer and field-warming graph assessment'
started_at: '2026-12-12T09:25:51.466674Z'
finished_at: '2026-12-12T09:30:42.105532Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment of earlier applied graphs and
    current native evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: 'Both current graphs are supported as scoped experimental examples: isotope-carbon
  recovery in microbial lipids and field-warming effects on DNA-derived relative abundance.
  Soil identity and source units are distinct from the surrounding vegetated area.
  No new finding was identified; final QC, issue acceptance and native review persistence
  remain pending.'
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tundra_soil.yaml
    sha256: ad1f010c629190c8f87220b547c9f528427ca3403cbd6b3a6487794f0f241709
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/tundra_soil.yaml
    sha256: c6a34999fd9b50d4a5207ee4099aac54941ca22ab42248ee686cb64429545a06
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: history/other/tundra_soil/2026-12-10T123334Z-codex-gpt-6-179dc9.yaml
    sha256: 7d6ac7d36853a83f2bdb2f9684e3f1849099c2580320112d6dbe5e2b86861333
    role: context
  - path: history/other/tundra_soil/2026-12-10T123335Z-codex-gpt-6-dc8c1b.yaml
    sha256: be6365cd195faf9c5c994d93be2939d30c12ab0138204d348eb06b36c4bf4705
    role: context
  - path: history/other/tundra_soil/2026-12-10T123342Z-codex-gpt-6-bdbcb5.yaml
    sha256: f35b310c0ffabd36803ca55c1b111865acf65b8ae7beafe381fc8759d4637e88
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.d808a23d62
  path: data/habitats/terrestrial/tundra_soil.yaml
  label: tundra soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
scope:
  description: Whole current record, two graphs, ten node occurrences and eight edges;
    exact native identity/source/history surfaces; Rinnan main Methods, relevant Results/Discussion,
    original Tables 1-3 and Figures 1/3; Johnston main Methods, selected Results and
    original Figures 1/3. Limited comparison to the separate area owner and retired
    URL map.
  selection: Exact early soil-graph owner lacking a saved exact-target native assessment
    in the hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d808a23d62
  exclusions:
  - target: Full review of separate area/horizon owners, current taxonomic reanalysis
      and unmeasured molecular mediation
    reason: 'This assessment covers the exact tundra-soil owner; it does not close
      the broader multi-owner issue #2388.'
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/tundra_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-tundra_soil-strict.log;
    SHA256 8799c41eaa3b8068578fd45feddea88c1ba22d65f5d1692eb43be0fa1c89330e
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/tundra_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-tundra_soil-overlay.log;
    SHA256 f79890b532324a295b6753a73bfed1dd4947f12f71e2f25d48a99e5ea881d7f5
- check_id: C3
  name: Native source and graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: Captured input bytes match current and committed source. Both complete
    graphs equal the overlay; no characteristic taxa or environmental-parameter projection
    is present.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: Existing full-QC session 32292 remains active at the frozen base. No terminal
    success, multi-owner issue acceptance or final persistence is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tundra_soil.yaml
  locator: Whole current record, both overlays and complete displayed append-only
    owner history
  summary: Two graphs contain eight cited edges and no exact protein-instance claim.
    Native identity, parent, source label and assertion units were inspected.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: c6a34999fd9b50d4a5207ee4099aac54941ca22ab42248ee686cb64429545a06
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact current decisions, term requests, source-label exclusion, PATHS,
    GOLD inventories and soil ontology row
  summary: The GOLD Soil > Tundra source retains its minted material identity and
    soil parent ENVO:00001998. Two source nodes (5902 and 5950) contribute 98 ORGANISM
    assertions. The later 455 BioSamples and ten triad-slot samples from two studies
    are different inventories; medium is soil, while broad/local fields describe context.
    The bare Tundra label is excluded as an exact material synonym, with the verbatim
    attestation preserved. The current separate ENVO:00000112 area owner retains PREGO
    73 TAXON assertions and an area parent, not soil.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: 66248292503b347ac80d2c7741c07f9079fb4eb76fe0058581981ae05c6055eb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.02865-08
  locator: Rinnan and Baath 2009, PMID:19363072; cached original HTML metadata, Methods,
    Tables 1-3 and relevant Results/Discussion
  summary: Six untreated field plots in Abisko each supplied a composite of three
    upper-five-centimetre organic-soil cores. Labelled glucose or starch was added
    at 0.5 mg substrate/g wet soil; separate subsamples were incubated 24 h or seven
    days at 15 C in darkness. Lipid fractions were separated before isotope analysis.
    Tables distinguish amount of recovered label from total lipid concentration.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: c9f45419dc4d40dc94487b0940a3cbec2b6e5186fb121c2dca58485985a55299
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.02865-08
  locator: Original Figure 1, especially panels B/E, visually read with Figure 3B
    and Table 3
  summary: Glucose and starch label appears in PLFAs; glucose also labels NLFA 18:1
    omega 9. Seven-day total PLFA recovery is 98% of one-day recovery for glucose
    and 311% for starch. NLFA storage interpretation and later recycling are distinct
    from measured population growth.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: 9e2e626b7b921470be9bfe20dbd0e28ae0bb4bba0c749f03b6d2076f0afb03dc
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1901307116
  locator: Johnston et al. 2019, PMID:31285347; cached original HTML metadata, design
    and key Results/statistics passages; complete main Methods read in cached extraction
  summary: Three blocks each contained two paired snow-fence comparisons. Cores were
    collected in May after 4.5 years; depths 15-25 and 45-55 cm were analyzed separately.
    Metagenome 16S fragments and normalized functional annotations measure DNA composition.
    Fences enter the mixed model as within-subject factors; Tukey tests compare groups.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: ccd387f743758b05273bb0c0dd8c51246bee7a3735d8c12bd94a02e2a080d170
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1901307116
  locator: Original Figures 1/3 visually read with full legends and relevant Results
  summary: At 45-55 cm, Methanosarcinales relative abundance increased from 0.54 to
    1.61%; at 15-25 cm, CAZy-relative abundance increased by 7.9%. Figure 1C relates
    thaw duration to the taxonomic endpoint observationally. Figure 3 normalization
    uses Swiss-Prot annotations and does not measure enzyme activity.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: 21f6bf9caaf7a7303c464fa2c343b45b167b5e713b3f55b712844fba5d676e98
- evidence_id: E7
  kind: record_content
  reference: data/habitats/terrestrial/area_of_tundra.yaml
  locator: 'Limited identity, parent and attestation comparison; issue #2388 current
    body read and state OPEN'
  summary: The area record retains PREGO 73 TAXON assertions separately. The retired
    map routes the historical tundra-habitatmech-gold-d808a23d62 slug to the same
    live GOLD soil identifier. This is a source-preservation check, not a complete
    new area-record or live-site review.
  accessed_at: '2026-12-12T09:30:42.105532Z'
  support: supports
  snapshot_sha256: 4bc332f9a48945957a9a9713a1f081fa103e8b06f513d99274e53034c4bef241
assessments:
- assessment_id: A1
  area: identity
  topic: Soil identity, area separation and provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E2
  - E7
  summary: The GOLD Soil > Tundra source retains its minted material identity and
    soil parent ENVO:00001998. Two source nodes (5902 and 5950) contribute 98 ORGANISM
    assertions. The later 455 BioSamples and ten triad-slot samples from two studies
    are different inventories; medium is soil, while broad/local fields describe context.
    The bare Tundra label is excluded as an exact material synonym, with the verbatim
    attestation preserved. The current separate ENVO:00000112 area owner retains PREGO
    73 TAXON assertions and an area parent, not soil.
- assessment_id: A2
  area: graph
  topic: Five tracer-graph edges
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Two habitat-to-experiment attachments and three supplies_carbon_to edges
    agree with the sampled material and isotope results. Glucose-derived PLFA, glucose-derived
    NLFA 18:1 omega 9 and starch-derived PLFA remain separate endpoints. The graph
    does not infer total growth from lipid recovery, assign initial starch hydrolysis
    to a species, or confuse NLFA and PLFA biomarkers.
- assessment_id: A3
  area: evidence
  topic: Tracer interpretation and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E3
  - E4
  summary: Each substrate/time combination has six plot-level samples; cores pooled
    within a plot are not independent treatment replicates. No unamended-control growth
    contrast is asserted. Unknown substrate-pool dilution, precursor roles and recycling
    restrict cross-substrate rates and primary-degrader assignment. The source distinguishes
    more label at seven days from greater total lipid concentration.
- assessment_id: A4
  area: graph
  topic: Three field-warming graph edges
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E5
  - E6
  summary: One habitat attachment and two treatment-to-DNA endpoints are supported
    at their separate depths. Snow accumulation and spring snow removal change the
    field environment, with accompanying thaw and ecological changes; the intervention
    does not isolate enzyme kinetics. DNA-relative abundance is neither transcription
    nor absolute organism abundance. Correlations with methane or ecosystem respiration
    are not graph mediation edges.
- assessment_id: A5
  area: scope
  topic: Shared experiment and molecular limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E3
  - E5
  summary: The same primary experiments appear on other properly scoped material/area
    owners, which does not constitute independent replication. No accession-specific
    protein, present-day taxonomic reclassification, or molecular causal chain is
    claimed. Study-specific microbial names retain their original analytical context.
- assessment_id: A6
  area: completeness
  topic: Current support and unresolved final acceptance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E2
  - E7
  summary: 'No new curation finding was identified for these eight current edges or
    this exact owner. Focused checks passed. Issue #2388 also concerns an organic-horizon
    owner and remains open; this partial same-agent assessment does not close it or
    substitute for full QC and generated-product acceptance.'
findings: []
actions: []
limitations:
- Session 32292 remains active. This partial private assessment is not saved native
  evidence, final acceptance or goal-completion credit.
- The tracer experiment is one heath site; the field study is one paired snow-warming
  experiment. Neither establishes uniform behavior across tundra soils.
- Original Rinnan Figures 1/3 and Johnston Figures 1/3 were visually inspected. Johnston
  Figure 3 is a small source image; exact effects and statistical interpretation were
  taken from the accompanying original text and legend, not estimated from pixels.
- The Rinnan original tables, source metadata and key Johnston original HTML passages
  were checked alongside cached text extractions. No new raw-data, supplementary-file,
  taxonomic or protein-accession reanalysis was performed.
- Existing source and figure receipts remain durable local pending-publication receipts.
  No new download/upload or shared-availability claim is made.
- 'The comparison to the separate area record and retired URL map is limited to identity/provenance.
  Full issue #2388 acceptance, current rendered redirects and other owners remain
  under their separate validation workflow.'
links:
- https://doi.org/10.1128/AEM.02865-08
- https://doi.org/10.1073/pnas.1901307116
- https://github.com/CultureBotAI/HabitatMech/issues/2388
related_reviews: []
```
