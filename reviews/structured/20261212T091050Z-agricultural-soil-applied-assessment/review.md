# Agricultural soil: applied pathway and acetylene experiment assessment

- Review: 20261212T091050Z-agricultural-soil-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:05:30.526572Z
- Finished UTC: 2026-12-12T09:10:50.489836Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The conceptual pathway explicitly uses review evidence and retains conditional scope. The separate acetylene graph is supported by the stated Craibstone bottle experiment, with Jia/Conrad supplying an independent inhibitor example. Native context and displayed source projections agree. No new curation finding was identified in this bounded assessment; full QC and final native persistence remain pending.

## Scope And Provenance

Whole current record and overlay; both graphs, thirteen node occurrences, twelve edges and thirteen evidence items; five source concepts, identity, hierarchy, source units, parameters, all displayed taxa and history; cited review sections and relevant original experiment Methods/Figure 1 pages.

Selection: One exact owner among thirteen earlier graph additions awaiting final native assessment in the soil screen.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | ENVO:00002259 | Observed terminal exit 0; .temp/soil-causal-20261210/early-agricultural-strict.log; SHA256 27debe82b91e4193433bfa8f1f34b0671919cbcf266de9db2fb4626ec673903f |
| overlay | passed | True | ENVO:00002259 | Observed terminal exit 0; .temp/soil-causal-20261210/early-agricultural-overlay.log; SHA256 114b1a6a2d0213ddba2330f3dfc2071eb145d905557c7631a4863c1d43377763 |
| Native provenance capture and committed-byte comparison | passed | True | ENVO:00002259 | Native inspect completed at the declared base. Every captured input matches both the current file and the committed bytes. |
| Complete graph, taxon and parameter projection comparison | passed | True | ENVO:00002259 | Both complete graphs equal their maintained overlay. All 50 displayed taxon entries and all ten qualitative parameter entries match the exact frozen native source rows. |
| Complete repository quality gate | skipped | True | ENVO:00002259 | Existing session 32292 remains active at this frozen base; no terminal success or final acceptance is claimed. |

## Scientific And Domain Assessments

### Material identity, hierarchy and noninterchangeable source units

identity: supported. Targets: ENVO:00002259.

The native ontology definition and soil parent match the agricultural material identity. All five contributing source concepts have ITEM decisions. The two GOLD paths retain separate 364 and 138 ORGANISM assertions, while MADIN and PREGO retain 117 and 1767 TAXON assertions. Counts with distinct units are not summed. Agricultural land is a RELATED synonym. Normalized-path BioSamples and MIxS summaries cannot apportion support to the individual GOLD nodes; both corrected decision notes explicitly preserve that limitation.

### Nine-edge review-supported pathway

graph: supported. Targets: ENVO:00002259.

Fertilizer context, conditional substrate supply and nitrifier response, microbial nitrification and nitrate production are supported at the stated conceptual level. The ammonium pool supplies ammonia through equilibrium; it is not depicted as direct AMO oxidation of NH4+. Nitrate production is distinct from net accumulation and subsequent leaching. N2O is a possible contribution, not an attribution of all soil emissions. Inhibitor efficacy is conditional.

### Three-edge Craibstone experiment

graph: supported. Targets: ENVO:00002259.

The habitat attachment identifies the sampled agricultural soil and laboratory conditions. Acetylene supports two parallel pool responses: lower combined nitrite-plus-nitrate accumulation and greater ammonium accumulation. The endpoint is not nitrate alone, and ammonium accumulation does not isolate gross mineralization. No causal chain is inferred between the two pools or extrapolated to field N loss.

### Independent inhibitor example and replication

evidence: supported. Targets: ENVO:00002259.

Jia/Conrad supplies a second, separately described agricultural-soil inhibitor example; it is not merged with the Craibstone treatment design. Biological chemical replicates are distinguished from molecular assays on pooled soil. Neither study is used to establish universal bacterial or archaeal dominance.

### Parameters, taxa and protein scope

provenance: supported. Targets: ENVO:00002259.

The ten parameters are qualitative inventory bands, not measured universal agricultural-soil constants. The fifty taxon associations are exact native projections and do not identify the experimentally active nitrifiers. There is no accession-specific protein or exact-strain activity claim, so no iModulonDB cross-check is implied.

### Supported bounded example and pending acceptance

completeness: supported. Targets: ENVO:00002259.

Both graphs are represented completely and focused native checks pass. This supports the present scientific content within its declared scope, but does not finish the running repository QC or the broader graph-curation goal.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_soil.yaml; Whole current record, both complete graphs and history; maintained overlay | supports | The review pathway has nine nodes and nine edges; the separate acetylene experiment has four nodes and three edges. The habitat node is reused across graphs. No accession-specific protein example is asserted. |
| E2 | curation/decisions.tsv; All exact owner/source rows, ontology term and parent, PATHS, source counts, parameters and associations | supports | The native ontology definition and soil parent match the agricultural material identity. All five contributing source concepts have ITEM decisions. The two GOLD paths retain separate 364 and 138 ORGANISM assertions, while MADIN and PREGO retain 117 and 1767 TAXON assertions. Counts with distinct units are not summed. Agricultural land is a RELATED synonym. Normalized-path BioSamples and MIxS summaries cannot apportion support to the individual GOLD nodes; both corrected decision notes explicitly preserve that limitation. |
| E3 | https://doi.org/10.3389/fmicb.2019.01931; Norton and Ouyang 2019, PMID:31543867; Introduction, substrate-supply, management and concluding sections | supports | This is a review. The inspected sections support conditional fertilizer/substrate management, competing ammonium sinks, concentration-dependent nitrifier responses, complete versus partial nitrification and the difference between production and net nitrate accumulation. |
| E4 | https://doi.org/10.3389/fmicb.2012.00296; Shen et al. 2012, PMID:22936929; Introduction, nitrification inhibition and concluding sections | supports | This is a review. It supports ammonia oxidation as the initial nitrification step, possible downstream nitrate leaching and N2O production, and conditional inhibitor responses. It does not establish a universal lineage contribution or field-specific flux. |
| E5 | https://doi.org/10.1038/nrmicro.2018.9; Kuypers et al. 2018, PMID:29398704; institutional author manuscript, ammonia-, hydroxylamine- and nitrite-oxidation sections | supports | This is a review. The inspected manuscript sections distinguish successive ammonia and nitrite oxidation and include comammox organisms. The evidence supports a biochemical pathway, not a measured agricultural-field rate. |
| E6 | https://doi.org/10.1111/j.1574-6941.2009.00725.x; Offre et al. 2009, PMID:19656195; soil microcosms, chemical assays, statistical analysis and Figure 1 with chemical Results | supports | Craibstone agricultural-plot surface soil was pooled from ten subsamples, sieved and incubated at 30 C in darkness with 0, 10, 100 or 1000 Pa acetylene. There were three destructive bottle replicates per treatment/time. No ammonium fertilizer was added. The Figure 1 page was visually inspected: control combined nitrite plus nitrate increased from about 13 to 47 micrograms N/g, whereas acetylene groups did not increase significantly; ammonium accumulated under inhibition. SEM is reported, and doses did not differ significantly. |
| E7 | https://doi.org/10.1111/j.1462-2920.2009.01891.x; Jia and Conrad 2009, PMID:19236445; Experimental procedures and original Figure 1A with legend | supports | Giessen maize-crop soil from 40-50 cm was incubated in matched ammonium-bicarbonate treatments, with or without 100 Pa acetylene, at 25 C and 60% maximum water holding capacity. Figure 1A was visually inspected and supports inhibition of nitrate accumulation. Three biological incubation replicates underlie the chemical assay. Molecular subsamples were pooled, so subsequent PCR replicates are not independent biological replicates. |
| E8 | curation/causal_graphs/agricultural_soil.yaml; Complete graph and frozen native projection comparison | supports | Both generated graphs are identical to the maintained overlay. Fifty associations, their provenance, candidate pools, applicable ranks/scores and corroboration, and ten qualitative parameter values match the source rows. |
| E9 | reviews/causal_graphs/20261210-soil-priority/progress.yaml; Exact owner in hidden/ignored-inclusive native review coverage audit | supports | Agricultural soil is among thirteen earlier owners without an exact-target saved native scientific assessment in the current coverage audit. This private draft does not yet change native persistence or completion credit. |

## Limits And Additional Notes

- Full QC session 32292 is still active. This is a private partial draft, not final acceptance or a saved native bundle.
- The conceptual pathway is a synthesis of reviews; it does not represent one controlled experiment or a universal effect size.
- The primary studies use pooled site soils and bottle incubations. Laboratory replication does not establish among-site generality or field leaching/N2O effects.
- Relevant review sections, primary Methods/Results and the two original Figure 1 pages were inspected. No claim is made to fresh inspection of all other figures, supplements or raw data.
- Existing original source files match their durable local ingestion receipts. Publication remains pending for all five sources; no upload or shared-availability claim is made.
- Native labels and taxon projections were checked against the committed inventory, including historical source labels. No external taxonomy reclassification was performed.
- Normalized GOLD path aggregates cannot separate the individual source nodes. The current decision notes explicitly retain this limitation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T091050Z-agricultural-soil-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural soil: applied pathway and acetylene experiment assessment'
started_at: '2026-12-12T09:05:30.526572Z'
finished_at: '2026-12-12T09:10:50.489836Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of the earlier applied graphs, current
    complete record and cited evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The conceptual pathway explicitly uses review evidence and retains conditional
  scope. The separate acetylene graph is supported by the stated Craibstone bottle
  experiment, with Jia/Conrad supplying an independent inhibitor example. Native context
  and displayed source projections agree. No new curation finding was identified in
  this bounded assessment; full QC and final native persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_soil.yaml
    sha256: 656b2e7939028f98563c198aaecb857424db9eaceab005862bea6c6ab76f42f9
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
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 32d295be0c237d74c2dfb26711ea83769ab634a19ea7e1b6b8dd7ebc49ad223d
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
  - path: history/other/agricultural_soil/2026-12-10T111459Z-codex-gpt-6-ee6304.yaml
    sha256: fc0b15d69937e06a445a4d670bbafe31aee3e70d3137a5733b275bda7a5401f5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002259
  path: data/habitats/terrestrial/agricultural_soil.yaml
  label: agricultural soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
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
  description: Whole current record and overlay; both graphs, thirteen node occurrences,
    twelve edges and thirteen evidence items; five source concepts, identity, hierarchy,
    source units, parameters, all displayed taxa and history; cited review sections
    and relevant original experiment Methods/Figure 1 pages.
  selection: One exact owner among thirteen earlier graph additions awaiting final
    native assessment in the soil screen.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
  exclusions:
  - target: Field-effect extrapolation, fresh taxonomy releases, raw-data reanalysis
      and unrelated habitat owners
    reason: The current graph does not assert these results; displayed associations
      are checked against the committed native inventory.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/agricultural_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-agricultural-strict.log;
    SHA256 27debe82b91e4193433bfa8f1f34b0671919cbcf266de9db2fb4626ec673903f
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/agricultural_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-agricultural-overlay.log;
    SHA256 114b1a6a2d0213ddba2330f3dfc2071eb145d905557c7631a4863c1d43377763
- check_id: C3
  name: Native provenance capture and committed-byte comparison
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: Native inspect completed at the declared base. Every captured input matches
    both the current file and the committed bytes.
- check_id: C4
  name: Complete graph, taxon and parameter projection comparison
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: Both complete graphs equal their maintained overlay. All 50 displayed taxon
    entries and all ten qualitative parameter entries match the exact frozen native
    source rows.
- check_id: C5
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00002259
  summary: Existing session 32292 remains active at this frozen base; no terminal
    success or final acceptance is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_soil.yaml
  locator: Whole current record, both complete graphs and history; maintained overlay
  summary: The review pathway has nine nodes and nine edges; the separate acetylene
    experiment has four nodes and three edges. The habitat node is reused across graphs.
    No accession-specific protein example is asserted.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 32d295be0c237d74c2dfb26711ea83769ab634a19ea7e1b6b8dd7ebc49ad223d
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: All exact owner/source rows, ontology term and parent, PATHS, source counts,
    parameters and associations
  summary: The native ontology definition and soil parent match the agricultural material
    identity. All five contributing source concepts have ITEM decisions. The two GOLD
    paths retain separate 364 and 138 ORGANISM assertions, while MADIN and PREGO retain
    117 and 1767 TAXON assertions. Counts with distinct units are not summed. Agricultural
    land is a RELATED synonym. Normalized-path BioSamples and MIxS summaries cannot
    apportion support to the individual GOLD nodes; both corrected decision notes
    explicitly preserve that limitation.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 5b15364bc74e94942d6d145be6b7eb9502e4294423eb3cc55d69dadc78a580ec
- evidence_id: E3
  kind: authority
  reference: https://doi.org/10.3389/fmicb.2019.01931
  locator: Norton and Ouyang 2019, PMID:31543867; Introduction, substrate-supply,
    management and concluding sections
  summary: This is a review. The inspected sections support conditional fertilizer/substrate
    management, competing ammonium sinks, concentration-dependent nitrifier responses,
    complete versus partial nitrification and the difference between production and
    net nitrate accumulation.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 569c1172ef910cf9c2aa5f2324114d687b2cd76ec824090160bb953721f7c07d
- evidence_id: E4
  kind: authority
  reference: https://doi.org/10.3389/fmicb.2012.00296
  locator: Shen et al. 2012, PMID:22936929; Introduction, nitrification inhibition
    and concluding sections
  summary: This is a review. It supports ammonia oxidation as the initial nitrification
    step, possible downstream nitrate leaching and N2O production, and conditional
    inhibitor responses. It does not establish a universal lineage contribution or
    field-specific flux.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 723059110bc99b8b039bf4b8742a1ab1f987174f996e6f563341bd38993ddb9e
- evidence_id: E5
  kind: authority
  reference: https://doi.org/10.1038/nrmicro.2018.9
  locator: Kuypers et al. 2018, PMID:29398704; institutional author manuscript, ammonia-,
    hydroxylamine- and nitrite-oxidation sections
  summary: This is a review. The inspected manuscript sections distinguish successive
    ammonia and nitrite oxidation and include comammox organisms. The evidence supports
    a biochemical pathway, not a measured agricultural-field rate.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: a1eac6078beb8cb2a992bca35d6349e80ef9b6bc21b1b3b8f399ef3b5b7703b5
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2009.00725.x
  locator: Offre et al. 2009, PMID:19656195; soil microcosms, chemical assays, statistical
    analysis and Figure 1 with chemical Results
  summary: 'Craibstone agricultural-plot surface soil was pooled from ten subsamples,
    sieved and incubated at 30 C in darkness with 0, 10, 100 or 1000 Pa acetylene.
    There were three destructive bottle replicates per treatment/time. No ammonium
    fertilizer was added. The Figure 1 page was visually inspected: control combined
    nitrite plus nitrate increased from about 13 to 47 micrograms N/g, whereas acetylene
    groups did not increase significantly; ammonium accumulated under inhibition.
    SEM is reported, and doses did not differ significantly.'
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: e2f445b0c9764a4d746f7127b635c60b321294145c59f31ef3029053bfcdfbf6
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.01891.x
  locator: Jia and Conrad 2009, PMID:19236445; Experimental procedures and original
    Figure 1A with legend
  summary: Giessen maize-crop soil from 40-50 cm was incubated in matched ammonium-bicarbonate
    treatments, with or without 100 Pa acetylene, at 25 C and 60% maximum water holding
    capacity. Figure 1A was visually inspected and supports inhibition of nitrate
    accumulation. Three biological incubation replicates underlie the chemical assay.
    Molecular subsamples were pooled, so subsequent PCR replicates are not independent
    biological replicates.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 79628c0ce084873adba0c7125c89b20c3c96b52d9680930df782e98688135a58
- evidence_id: E8
  kind: validation
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Complete graph and frozen native projection comparison
  summary: Both generated graphs are identical to the maintained overlay. Fifty associations,
    their provenance, candidate pools, applicable ranks/scores and corroboration,
    and ten qualitative parameter values match the source rows.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: 24aefad69ced1668891178d38498498349f49055261219c49df60679de89aa7f
- evidence_id: E9
  kind: record_content
  reference: reviews/causal_graphs/20261210-soil-priority/progress.yaml
  locator: Exact owner in hidden/ignored-inclusive native review coverage audit
  summary: Agricultural soil is among thirteen earlier owners without an exact-target
    saved native scientific assessment in the current coverage audit. This private
    draft does not yet change native persistence or completion credit.
  accessed_at: '2026-12-12T09:10:50.489836Z'
  support: supports
  snapshot_sha256: ca3a3a531355b2b1c2c4a8e7020a3c6fb3bebba769c69a729b72c0ac9685abdc
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity, hierarchy and noninterchangeable source units
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  summary: The native ontology definition and soil parent match the agricultural material
    identity. All five contributing source concepts have ITEM decisions. The two GOLD
    paths retain separate 364 and 138 ORGANISM assertions, while MADIN and PREGO retain
    117 and 1767 TAXON assertions. Counts with distinct units are not summed. Agricultural
    land is a RELATED synonym. Normalized-path BioSamples and MIxS summaries cannot
    apportion support to the individual GOLD nodes; both corrected decision notes
    explicitly preserve that limitation.
- assessment_id: A2
  area: graph
  topic: Nine-edge review-supported pathway
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: Fertilizer context, conditional substrate supply and nitrifier response,
    microbial nitrification and nitrate production are supported at the stated conceptual
    level. The ammonium pool supplies ammonia through equilibrium; it is not depicted
    as direct AMO oxidation of NH4+. Nitrate production is distinct from net accumulation
    and subsequent leaching. N2O is a possible contribution, not an attribution of
    all soil emissions. Inhibitor efficacy is conditional.
- assessment_id: A3
  area: graph
  topic: Three-edge Craibstone experiment
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E6
  summary: 'The habitat attachment identifies the sampled agricultural soil and laboratory
    conditions. Acetylene supports two parallel pool responses: lower combined nitrite-plus-nitrate
    accumulation and greater ammonium accumulation. The endpoint is not nitrate alone,
    and ammonium accumulation does not isolate gross mineralization. No causal chain
    is inferred between the two pools or extrapolated to field N loss.'
- assessment_id: A4
  area: evidence
  topic: Independent inhibitor example and replication
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E6
  - E7
  summary: Jia/Conrad supplies a second, separately described agricultural-soil inhibitor
    example; it is not merged with the Craibstone treatment design. Biological chemical
    replicates are distinguished from molecular assays on pooled soil. Neither study
    is used to establish universal bacterial or archaeal dominance.
- assessment_id: A5
  area: provenance
  topic: Parameters, taxa and protein scope
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E2
  - E8
  summary: The ten parameters are qualitative inventory bands, not measured universal
    agricultural-soil constants. The fifty taxon associations are exact native projections
    and do not identify the experimentally active nitrifiers. There is no accession-specific
    protein or exact-strain activity claim, so no iModulonDB cross-check is implied.
- assessment_id: A6
  area: completeness
  topic: Supported bounded example and pending acceptance
  outcome: supported
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E8
  - E9
  summary: Both graphs are represented completely and focused native checks pass.
    This supports the present scientific content within its declared scope, but does
    not finish the running repository QC or the broader graph-curation goal.
findings: []
actions: []
limitations:
- Full QC session 32292 is still active. This is a private partial draft, not final
  acceptance or a saved native bundle.
- The conceptual pathway is a synthesis of reviews; it does not represent one controlled
  experiment or a universal effect size.
- The primary studies use pooled site soils and bottle incubations. Laboratory replication
  does not establish among-site generality or field leaching/N2O effects.
- Relevant review sections, primary Methods/Results and the two original Figure 1
  pages were inspected. No claim is made to fresh inspection of all other figures,
  supplements or raw data.
- Existing original source files match their durable local ingestion receipts. Publication
  remains pending for all five sources; no upload or shared-availability claim is
  made.
- Native labels and taxon projections were checked against the committed inventory,
  including historical source labels. No external taxonomy reclassification was performed.
- Normalized GOLD path aggregates cannot separate the individual source nodes. The
  current decision notes explicitly retain this limitation.
links:
- https://doi.org/10.3389/fmicb.2019.01931
- https://doi.org/10.3389/fmicb.2012.00296
- https://doi.org/10.1038/nrmicro.2018.9
- https://doi.org/10.1111/j.1574-6941.2009.00725.x
- https://doi.org/10.1111/j.1462-2920.2009.01891.x
related_reviews: []
```
