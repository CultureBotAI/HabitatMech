# Freshwater-marsh transition soil: site-matched assay evidence and unresolved replication

- Review: 20261212T071938Z-freshwater-transition-assay-evidence-gap
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T04:33:27Z
- Finished UTC: 2026-12-12T07:19:38.868845Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain the freshwater-marsh/upland soil identity. An additional original study establishes a matching transition-soil setting and a glucose-addition assay, but the inspected data contain one vial per dose and unexplained exclusions. No well-supported causal graph is selected from this follow-up. Maintained inputs and graphs remain unchanged.

## Scope And Provenance

One complete current owner and exact input rows, with bounded original-source screening. Follow-up reads original Patel et al. (2024) sampling and assay methods, selected results and model limitations, its author-generated calibration figure and analysis code, and the complete matching Transition-A rows in the linked egm worksheet.

Selection: One graphless owner in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current schema validation | passed | True | habitatmech:GOLD.04d1069c2d | Actual terminal exit 0; structural validity is separate from scientific evidence. |
| Current strict validation | passed | True | habitatmech:GOLD.04d1069c2d | Actual terminal exit 0; structural validity is separate from scientific evidence. |
| Captured source verification | passed | True | habitatmech:GOLD.04d1069c2d | All captured input hashes match the inspected commit and current bytes. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.04d1069c2d | The separate full-QC run has no terminal result at assessment time. |

## Scientific And Domain Assessments

### Material and ecotone specificity

identity: supported. Targets: habitatmech:GOLD.04d1069c2d.

The qualified soil identity follows the complete GOLD path. It is narrower than the soil and generic transition-soil parents; a freshwater-marsh ecosystem term is not the sampled material identity.

### Source counts and evidence roles

provenance: supported. Targets: habitatmech:GOLD.04d1069c2d.

Zero source organism, study and BioSample counts are omitted as assertion counters. No exact-path BioSample or triad row occurs in the inspected complete tables. Current notes correctly distinguish the cited separate-soil experiment from GOLD ecotone identity.

### Intervention and microbial attribution

graph: unknown. Targets: habitatmech:GOLD.04d1069c2d.

A directly matching ecotone and glucose intervention are now established. The inspected SIR data have one vial per dose and five unexplained exclusions, so the calibration curve is retained as preliminary assay evidence without claiming a replicated population response, microbial biomass increase, glucose-derived carbon flux or experimental separation of biotic and abiotic oxygen demand. No graph is selected.

## Findings

### F1: No selected causal graph from the inspected source set

minor / open / confirmed; issue key: gold-04d1069c2d-bounded-microbial-causal-evidence-gap.

The current owner lacks a graph. The new Patel study establishes exact habitat applicability and an assay intervention, but independent SIR replication and exclusion justification remain unestablished in the inspected original text, code and linked data. The Day meeting abstract does not supply a clear transition-specific treatment contrast. This is a bounded evidence gap, not proof that suitable literature does not exist.

## Recommended Actions And Acceptance Checks

### A1

Retain the gap until suitable original causal evidence is inspected.

- Establish exact freshwater-marsh/upland transition provenance for the sampled material.
- Inspect the intervention or process tracing, comparator, replication and measured endpoint supporting every proposed edge.
- For the Patel SIR lead, establish independent treatment replication and the reasons for the five excluded transition-soil vials, or inspect another well-supported owner-matched intervention. Do not infer these from the oxygen-incubation replicate counts or pooled field grabs.
- Preserve distinctions among assay measurement, environmental association and microbial mediation; do not add edges merely to fill the graph field.
- Validate an evidence-backed native overlay, append actual history, regenerate and read the owner, and pass applicable quality gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml; Whole owner, exact selected source rows, and complete broader transition-soil record | context_only | GOLD specifies soil at a freshwater-marsh/upland boundary. The minted identity, soil and transition-soil parents, qualified label and source-label exclusion preserve that meaning. GOLD has one ecosystem node and zero organism, study or BioSample counts. |
| E2 | https://doi.org/10.1111/fwb.70313; Original PDF Methods 2.1-2.6; Results 3.4; Figures 1 and 3 visually inspected; Discussion 4.2 root-enzyme paragraph | context_only | The intermittently inundated wet-meadow belt lies between marsh and upland. Three soil cores per plot supplied assays with technical replicates, blanks and substrate controls. Potential phosphatase activity was positive. Hydrology and vegetation were observed, not experimentally assigned; plant-root enzyme contributions were explicitly considered. No microbial-specific manipulation or mediator was established. |
| E3 | https://doi.org/10.1128/aem.00724-24; Publisher Table 1 and Materials and Methods, Experimental procedures; PubMed PMID 38771053 identity | context_only | Martinez et al. sampled an Arizona upland forest and a Maryland freshwater marsh separately. The source supports the current notes describing separate samples, not a single freshwater-marsh/upland ecotone experiment. |
| E4 | https://doi.org/10.3389/fmicb.2024.1472792; Publisher Methods 2.1-2.3 | context_only | Wu et al. used nutrient-addition plots in a Gahai alpine wet meadow. The inspected site description does not establish the selected plots as freshwater-marsh/upland transition soil. |
| E5 | https://doi.org/10.1023/A:1019993510737; Springer and Lund University bibliographic records and abstract only | context_only | Olde Venterink et al. report drying and rewetting experiments using southern Swedish wet-meadow soil. Exact ecotone provenance and original experimental details were not established; the full text was not acquired. |
| E6 | doi:10.1111/fwb.70313; Actual literature ingest terminal and verified local object | context_only | Exit 2 confirms durable local import. Drive publication remains pending; shared availability is not claimed. |
| E7 | https://ess.science.energy.gov/abstract/how-does-prolonged-flooding-alter-microbial-carbon-and-nutrient-demands-across-coastal-terrestrial-aquatic-interfaces-in-the-great-lakes/; Day et al., original 2023 DOE PI-meeting abstract | context_only | Flooded versus nonflooded microcosms included Old Woman Creek transition forest soil. The early significant carbon-turnover and DOC decline was reported for upland and wetland soils, explicitly not transition soils. Later episodic changes and microbial-turnover correspondence do not isolate a transition-soil mediator. No full paper or treatment figure was established for this abstract. |
| E8 | https://doi.org/10.1016/j.geoderma.2024.116854; Original author-posted article text: Methods 2.1-2.3, Table 1, Results 3.1-3.2, Appendix A2 and Discussion 4.3-4.4 limitations; additional model methods and results passages | context_only | Patel et al. distinguish an intermittently flooded transition forest between upland forest and freshwater emergent marsh. Surface A-horizon samples were 0-10 cm; the sampling protocol pooled eight grabs per location. The SIR assay used 1.5 g dry-equivalent subsamples, 0-32 mg glucose per g soil and one-hour CO2 measurements. No independent SIR replication is specified in these passages. Oxygen-consumption partitions are model-dependent; the authors explicitly state that sensitivity analysis does not provide direct evidence of chemical oxygen consumption. |
| E9 | https://github.com/COMPASS-DOE/cmps-time_to_anoxia/tree/be7aea41df1448f7b94cdb574d86fb70f9a53e07; Author repository README, _targets.R, 2-code/4-functions_sir.R, 3-reports/anoxia_report.md and visually inspected sir_cal_curve-1.png | context_only | The workflow reads the egm worksheet and removes rows whose notes equal skip before computing ambient-corrected CO2 per dry soil mass. The plotted Transition-A curve contains five points, including zero glucose, rises at intermediate doses and declines at high doses. The inspected processing function does not explain exclusion criteria or compute replicated treatment uncertainty. The original PNG matches Git blob 28c18397447aa91cf2a7c3c6119352c25460caf3. |
| E10 | https://docs.google.com/spreadsheets/d/1aKSpp3FVN90XfWjUt-P2Zwtcokhos1g3KzMpsnjfPls/edit; Read-only connected metadata and egm!A1:T12, A13:K50; complete bounded Transition-A search of egm!A1:K891 (9801 cells, ten matches, no truncation) | context_only | Rows 24-33 are ten Transition-A vials, one at each nominal glucose amount. Five are marked skip (45, 180, 720, 1440 and 5760 micrograms per vial); the retained rows use 0, 2880, 11520, 23040 and 46080 micrograms per vial. Retained preparation notes describe 400 microlitres total liquid. There is no replicate dose in these matching rows. Exclusion reasons are not stated in the returned row fields. This establishes the published curve data structure, not that no additional experimental records exist elsewhere. |

## Limits And Additional Notes

- This is a private, unsaved assessment of commit 69588b4. Full QC is still active, so required full-repository verification is pending and completion remains partial.
- Identifier, exact label and slug searches of curation/causal_graphs and reviews/structured included hidden and ignored files and found no matching overlay or saved owner review. Complete private session content was not exhaustively searched.
- All selected source rows and the complete current owner and broader transition-soil record were read. The ontology soil label was checked in the frozen slice, not through a new network audit.
- Only the cited portions of the earlier DOI 10.1111/fwb.70313 PDF were inspected. Its sixteen-page structure, DOI, title and first-page Creative Commons Attribution-NonCommercial-NoDerivs notice were verified. The stated license version was not inferred.
- Potential enzyme assays can document aggregate hydrolysis. The decision here does not deny that measurement; it avoids selecting it as the requested microbial mechanism without suitable attribution or intervention evidence.
- The other new source checks were limited to the stated publisher methods or abstract. No full-paper or figure audit is claimed for Wu or Olde Venterink.
- Cached prior CBORG discovery is retained; the paid allocation is exhausted. The earlier assessment used public primary web sources and a native Wiley TDM route. This follow-up used public primary article text, the author repository and read-only connected Google Sheets tools.
- The earlier DOI 10.1111/fwb.70313 PDF is durably local with Drive publication pending. User-directed local-only originals remain local. No native curation event, status change, new graph or completion credit is claimed.
- Patel article text and the specified author data were inspected, but no complete paper or all-figure audit is claimed. The SIR author figure was visually read; the publisher PDF could not be downloaded through the attempted author-PDF route (HTTP 403). The printed paper carries CC BY-NC-ND 4.0; no separate license for the repository PNG or live worksheet is inferred.
- The Patel DOI catalog lookup returned an empty object (session 46132, exit 0); get failed generically (session 67367, exit 1). The subsequent local status check succeeded (session 98574, exit 0), while its reported last Drive get attempt was failed. The cause and remote availability remain unresolved. Selected figure and data evidence are preserved privately; shared availability is not claimed. Their registration state is tracked separately.
- The worksheet was read without modification. Its last-modified timestamp was 2024-01-04T20:20:18.087Z. The bounded search covers the current egm grid, not other worksheet tabs or undisclosed laboratory records. No source data were reanalysed as an independently replicated experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T071938Z-freshwater-transition-assay-evidence-gap
kind: record
repository: CultureBotAI/HabitatMech
title: 'Freshwater-marsh transition soil: site-matched assay evidence and unresolved
  replication'
started_at: '2026-12-12T04:33:27Z'
finished_at: '2026-12-12T07:19:38.868845Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole owner, exact native
    context and specified primary-source passages; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Retain the freshwater-marsh/upland soil identity. An additional original
  study establishes a matching transition-soil setting and a glucose-addition assay,
  but the inspected data contain one vial per dose and unexplained exclusions. No
  well-supported causal graph is selected from this follow-up. Maintained inputs and
  graphs remain unchanged.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/causal_graphs/wetland_upland_transition.yaml
    sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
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
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 69ef184919554d5583c2891040fea114bcf2caa1f02bfffaeb0798424d9dcbab
    role: context
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: ab91a3245633dd7852cab9560b283c285375527c826d837861209632f1f5a2f4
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  label: wetland-upland transition freshwater marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: One complete current owner and exact input rows, with bounded original-source
    screening. Follow-up reads original Patel et al. (2024) sampling and assay methods,
    selected results and model limitations, its author-generated calibration figure
    and analysis code, and the complete matching Transition-A rows in the linked egm
    worksheet.
  selection: One graphless owner in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
  exclusions:
  - target: Other wetland, wet-meadow and salt-marsh owners
    reason: Broader or neighboring habitats do not establish evidence transfer to
      this exact ecotone.
checks:
- check_id: C1
  name: Current schema validation
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: Actual terminal exit 0; structural validity is separate from scientific
    evidence.
- check_id: C2
  name: Current strict validation
  command: just validate-strict data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: Actual terminal exit 0; structural validity is separate from scientific
    evidence.
- check_id: C3
  name: Captured source verification
  command: Native inspect and assert_current_source against the exact committed snapshot
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: All captured input hashes match the inspected commit and current bytes.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The separate full-QC run has no terminal result at assessment time.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  locator: Whole owner, exact selected source rows, and complete broader transition-soil
    record
  summary: GOLD specifies soil at a freshwater-marsh/upland boundary. The minted identity,
    soil and transition-soil parents, qualified label and source-label exclusion preserve
    that meaning. GOLD has one ecosystem node and zero organism, study or BioSample
    counts.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
  snapshot_sha256: 451c092ef9fd5634bdc3055e0646557d31ae97f59961cca37d555f127e3c1efa
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/fwb.70313
  locator: Original PDF Methods 2.1-2.6; Results 3.4; Figures 1 and 3 visually inspected;
    Discussion 4.2 root-enzyme paragraph
  summary: The intermittently inundated wet-meadow belt lies between marsh and upland.
    Three soil cores per plot supplied assays with technical replicates, blanks and
    substrate controls. Potential phosphatase activity was positive. Hydrology and
    vegetation were observed, not experimentally assigned; plant-root enzyme contributions
    were explicitly considered. No microbial-specific manipulation or mediator was
    established.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
  snapshot_sha256: 071ac6c4e28674511d6d4c6df73a411dd64cd5a8a127b47fa51e67ab1062c3f7
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00724-24
  locator: Publisher Table 1 and Materials and Methods, Experimental procedures; PubMed
    PMID 38771053 identity
  summary: Martinez et al. sampled an Arizona upland forest and a Maryland freshwater
    marsh separately. The source supports the current notes describing separate samples,
    not a single freshwater-marsh/upland ecotone experiment.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2024.1472792
  locator: Publisher Methods 2.1-2.3
  summary: Wu et al. used nutrient-addition plots in a Gahai alpine wet meadow. The
    inspected site description does not establish the selected plots as freshwater-marsh/upland
    transition soil.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1023/A:1019993510737
  locator: Springer and Lund University bibliographic records and abstract only
  summary: Olde Venterink et al. report drying and rewetting experiments using southern
    Swedish wet-meadow soil. Exact ecotone provenance and original experimental details
    were not established; the full text was not acquired.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
- evidence_id: E6
  kind: validation
  reference: doi:10.1111/fwb.70313
  locator: Actual literature ingest terminal and verified local object
  summary: Exit 2 confirms durable local import. Drive publication remains pending;
    shared availability is not claimed.
  accessed_at: '2026-12-12T04:35:23Z'
  support: context_only
  snapshot_sha256: 2eba37403bb241205ce3306680d54da934d036cd458cdc89af821adc25ac7978
- evidence_id: E7
  kind: primary_source
  reference: https://ess.science.energy.gov/abstract/how-does-prolonged-flooding-alter-microbial-carbon-and-nutrient-demands-across-coastal-terrestrial-aquatic-interfaces-in-the-great-lakes/
  locator: Day et al., original 2023 DOE PI-meeting abstract
  summary: Flooded versus nonflooded microcosms included Old Woman Creek transition
    forest soil. The early significant carbon-turnover and DOC decline was reported
    for upland and wetland soils, explicitly not transition soils. Later episodic
    changes and microbial-turnover correspondence do not isolate a transition-soil
    mediator. No full paper or treatment figure was established for this abstract.
  accessed_at: '2026-12-12T07:19:38.868845Z'
  support: context_only
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2024.116854
  locator: 'Original author-posted article text: Methods 2.1-2.3, Table 1, Results
    3.1-3.2, Appendix A2 and Discussion 4.3-4.4 limitations; additional model methods
    and results passages'
  summary: Patel et al. distinguish an intermittently flooded transition forest between
    upland forest and freshwater emergent marsh. Surface A-horizon samples were 0-10
    cm; the sampling protocol pooled eight grabs per location. The SIR assay used
    1.5 g dry-equivalent subsamples, 0-32 mg glucose per g soil and one-hour CO2 measurements.
    No independent SIR replication is specified in these passages. Oxygen-consumption
    partitions are model-dependent; the authors explicitly state that sensitivity
    analysis does not provide direct evidence of chemical oxygen consumption.
  accessed_at: '2026-12-12T07:19:38.868845Z'
  support: context_only
- evidence_id: E9
  kind: primary_source
  reference: https://github.com/COMPASS-DOE/cmps-time_to_anoxia/tree/be7aea41df1448f7b94cdb574d86fb70f9a53e07
  locator: Author repository README, _targets.R, 2-code/4-functions_sir.R, 3-reports/anoxia_report.md
    and visually inspected sir_cal_curve-1.png
  summary: The workflow reads the egm worksheet and removes rows whose notes equal
    skip before computing ambient-corrected CO2 per dry soil mass. The plotted Transition-A
    curve contains five points, including zero glucose, rises at intermediate doses
    and declines at high doses. The inspected processing function does not explain
    exclusion criteria or compute replicated treatment uncertainty. The original PNG
    matches Git blob 28c18397447aa91cf2a7c3c6119352c25460caf3.
  accessed_at: '2026-12-12T07:19:38.868845Z'
  support: context_only
  snapshot_sha256: f9b39fd802d1e45f54ac7c00f315d178796b1aaab1e03e88d90dc8978f2619e9
- evidence_id: E10
  kind: primary_source
  reference: https://docs.google.com/spreadsheets/d/1aKSpp3FVN90XfWjUt-P2Zwtcokhos1g3KzMpsnjfPls/edit
  locator: Read-only connected metadata and egm!A1:T12, A13:K50; complete bounded
    Transition-A search of egm!A1:K891 (9801 cells, ten matches, no truncation)
  summary: Rows 24-33 are ten Transition-A vials, one at each nominal glucose amount.
    Five are marked skip (45, 180, 720, 1440 and 5760 micrograms per vial); the retained
    rows use 0, 2880, 11520, 23040 and 46080 micrograms per vial. Retained preparation
    notes describe 400 microlitres total liquid. There is no replicate dose in these
    matching rows. Exclusion reasons are not stated in the returned row fields. This
    establishes the published curve data structure, not that no additional experimental
    records exist elsewhere.
  accessed_at: '2026-12-12T07:19:38.868845Z'
  support: context_only
  snapshot_sha256: 53095e9bbb2e9ccff75ed307670a65302c7919620c61707a3cb4e24525d8173d
assessments:
- assessment_id: A1
  area: identity
  topic: Material and ecotone specificity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E3
  summary: The qualified soil identity follows the complete GOLD path. It is narrower
    than the soil and generic transition-soil parents; a freshwater-marsh ecosystem
    term is not the sampled material identity.
- assessment_id: A2
  area: provenance
  topic: Source counts and evidence roles
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E3
  summary: Zero source organism, study and BioSample counts are omitted as assertion
    counters. No exact-path BioSample or triad row occurs in the inspected complete
    tables. Current notes correctly distinguish the cited separate-soil experiment
    from GOLD ecotone identity.
- assessment_id: A3
  area: graph
  topic: Intervention and microbial attribution
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  summary: A directly matching ecotone and glucose intervention are now established.
    The inspected SIR data have one vial per dose and five unexplained exclusions,
    so the calibration curve is retained as preliminary assay evidence without claiming
    a replicated population response, microbial biomass increase, glucose-derived
    carbon flux or experimental separation of biotic and abiotic oxygen demand. No
    graph is selected.
findings:
- finding_id: F1
  issue_key: gold-04d1069c2d-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: No selected causal graph from the inspected source set
  description: The current owner lacks a graph. The new Patel study establishes exact
    habitat applicability and an assay intervention, but independent SIR replication
    and exclusion justification remain unestablished in the inspected original text,
    code and linked data. The Day meeting abstract does not supply a clear transition-specific
    treatment contrast. This is a bounded evidence gap, not proof that suitable literature
    does not exist.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Future owner-specific causal overlay; absent at assessment
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not an invalid identity or schema
    violation.
actions:
- action_id: A1
  description: Retain the gap until suitable original causal evidence is inspected.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Future owner-specific causal overlay; absent at assessment
  acceptance_checks:
  - Establish exact freshwater-marsh/upland transition provenance for the sampled
    material.
  - Inspect the intervention or process tracing, comparator, replication and measured
    endpoint supporting every proposed edge.
  - For the Patel SIR lead, establish independent treatment replication and the reasons
    for the five excluded transition-soil vials, or inspect another well-supported
    owner-matched intervention. Do not infer these from the oxygen-incubation replicate
    counts or pooled field grabs.
  - Preserve distinctions among assay measurement, environmental association and microbial
    mediation; do not add edges merely to fill the graph field.
  - Validate an evidence-backed native overlay, append actual history, regenerate
    and read the owner, and pass applicable quality gates.
limitations:
- This is a private, unsaved assessment of commit 69588b4. Full QC is still active,
  so required full-repository verification is pending and completion remains partial.
- Identifier, exact label and slug searches of curation/causal_graphs and reviews/structured
  included hidden and ignored files and found no matching overlay or saved owner review.
  Complete private session content was not exhaustively searched.
- All selected source rows and the complete current owner and broader transition-soil
  record were read. The ontology soil label was checked in the frozen slice, not through
  a new network audit.
- Only the cited portions of the earlier DOI 10.1111/fwb.70313 PDF were inspected.
  Its sixteen-page structure, DOI, title and first-page Creative Commons Attribution-NonCommercial-NoDerivs
  notice were verified. The stated license version was not inferred.
- Potential enzyme assays can document aggregate hydrolysis. The decision here does
  not deny that measurement; it avoids selecting it as the requested microbial mechanism
  without suitable attribution or intervention evidence.
- The other new source checks were limited to the stated publisher methods or abstract.
  No full-paper or figure audit is claimed for Wu or Olde Venterink.
- Cached prior CBORG discovery is retained; the paid allocation is exhausted. The
  earlier assessment used public primary web sources and a native Wiley TDM route.
  This follow-up used public primary article text, the author repository and read-only
  connected Google Sheets tools.
- The earlier DOI 10.1111/fwb.70313 PDF is durably local with Drive publication pending.
  User-directed local-only originals remain local. No native curation event, status
  change, new graph or completion credit is claimed.
- Patel article text and the specified author data were inspected, but no complete
  paper or all-figure audit is claimed. The SIR author figure was visually read; the
  publisher PDF could not be downloaded through the attempted author-PDF route (HTTP
  403). The printed paper carries CC BY-NC-ND 4.0; no separate license for the repository
  PNG or live worksheet is inferred.
- The Patel DOI catalog lookup returned an empty object (session 46132, exit 0); get
  failed generically (session 67367, exit 1). The subsequent local status check succeeded
  (session 98574, exit 0), while its reported last Drive get attempt was failed. The
  cause and remote availability remain unresolved. Selected figure and data evidence
  are preserved privately; shared availability is not claimed. Their registration
  state is tracked separately.
- The worksheet was read without modification. Its last-modified timestamp was 2024-01-04T20:20:18.087Z.
  The bounded search covers the current egm grid, not other worksheet tabs or undisclosed
  laboratory records. No source data were reanalysed as an independently replicated
  experiment.
links:
- https://doi.org/10.1111/fwb.70313
- https://doi.org/10.1128/aem.00724-24
- https://doi.org/10.3389/fmicb.2024.1472792
- https://doi.org/10.1023/A:1019993510737
- https://ess.science.energy.gov/abstract/how-does-prolonged-flooding-alter-microbial-carbon-and-nutrient-demands-across-coastal-terrestrial-aquatic-interfaces-in-the-great-lakes/
- https://doi.org/10.1016/j.geoderma.2024.116854
- https://github.com/COMPASS-DOE/cmps-time_to_anoxia/tree/be7aea41df1448f7b94cdb574d86fb70f9a53e07
- https://docs.google.com/spreadsheets/d/1aKSpp3FVN90XfWjUt-P2Zwtcokhos1g3KzMpsnjfPls/edit
```
