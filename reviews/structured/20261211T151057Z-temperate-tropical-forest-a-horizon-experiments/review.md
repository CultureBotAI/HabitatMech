# Temperate and tropical forest A horizons: compartment-specific experimental evidence

- Review: 20261211T151057Z-temperate-tropical-forest-a-horizon-experiments
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:09:02.241703Z
- Finished UTC: 2026-12-11T15:10:57Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Explicit horizon designations support two A-horizon examples. Temperate Ah soil shows inhibitor-sensitive chloromethane consumption. Tropical A-horizon samples produce CO2 in controlled laboratory conditions, interpreted as soil-carbon mineralization with attribution limits. A positive B-horizon glucose-growth result is not transferred to A.

## Scope And Provenance

Two whole records, authoritative input rows, all five proposed edges and relevant original Methods/Results/figures, with the tropical-model erratum.

Selection: Explicitly sampled temperate and tropical forest A-horizon owners, outside frozen thirty-owner batch.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.673a4b9b7b | passed | True | habitatmech:GOLD.673a4b9b7b | Terminal exit 0; log SHA256 8523149829cda3833e2705e2aefc794ef2e69f8da0d068631ecfc27db6c5e280 |
| baseline-strict habitatmech:GOLD.673a4b9b7b | passed | True | habitatmech:GOLD.673a4b9b7b | Terminal exit 0; log SHA256 a0b69fcfffd29a58150b58b8f2c0e916551051dd4e25c12cde3f3b3af1309028 |
| candidate-schema habitatmech:GOLD.160a1f9808 | passed | True | habitatmech:GOLD.160a1f9808 | Terminal exit 0; log SHA256 03b0f14a2d1274058d1b1f93b2d2d6c7715d69af2d3688714ad4e7d1290029b1 |
| baseline-strict habitatmech:GOLD.160a1f9808 | passed | True | habitatmech:GOLD.160a1f9808 | Terminal exit 0; log SHA256 a18dd4397a3509750685deec884fecbaffe612e688281a76d9e81c474e30b318 |
| Two-owner native conservation proof | passed | True | habitatmech:GOLD.673a4b9b7b, habitatmech:GOLD.160a1f9808 | Only causal_graphs changes; all unrelated concepts and all other fields preserved. |
| Actual application gates | skipped | True | habitatmech:GOLD.673a4b9b7b, habitatmech:GOLD.160a1f9808 | Actual events/history, forced canaries, regeneration and applied quality gates remain pending. |

## Scientific And Domain Assessments

### Explicit horizon identity

identity: supported. Targets: habitatmech:GOLD.673a4b9b7b, habitatmech:GOLD.160a1f9808.

Author-designated Ah and A compartments establish the required horizon setting. Surface depth alone is not used. The soil-horizon parent and displaced-label exclusions remain intact.

### Temperate inhibitor-sensitive consumption

graph: supported. Targets: habitatmech:GOLD.673a4b9b7b.

The complete KCN treatment inhibits headspace chloromethane loss in the selected 2016 Ah assay. This supports a biological contribution while retaining chemical-treatment ambiguity. No Ah-specific mineralization, taxon, cmuA mechanism, methanol stimulation or atmospheric field rate is inferred.

### Tropical observed carbon-mineralization assay

graph: supported. Targets: habitatmech:GOLD.160a1f9808.

The two explicitly designated A intervals have separate measured cumulative CO2 endpoints. The graph retains the authors mineralization interpretation and lack of a microbial-versus-abiotic partition. It does not treat observational depth or land-cover differences as causes, or adopt the corrected two-pool model as a mechanism.

### Rejected positive-result transfer

evidence: supported. Targets: habitatmech:GOLD.673a4b9b7b.

Tate 1985 does not support a significant A-horizon glucose lipid-label increase. Its positive B-horizon 16-hour contrast remains excluded. An invalid PDF response is not evidence; original scan pages were inspected.

### Replication and conservation

provenance: supported. Targets: habitatmech:GOLD.673a4b9b7b, habitatmech:GOLD.160a1f9808.

Pooled Ah locations are not independently treated sites; the tropical n = 3 refers to profiles rather than duplicate aliquots. All native observations, both existing B-horizon overlays and unrelated concepts are conserved. Reusing a study for a different measured horizon does not create independent studies.

## Findings

### F1: Two designated A horizons lack bounded experimental graphs

minor / open / confirmed; issue key: temperate-tropical-a-horizon-experimental-graph-gaps.

Add the Ah chloromethane-consumption/KCN-inhibition example and the tropical A-horizon incubation-mineralization example. Preserve horizon identity, compartment scope, source observations and assay limitations. No significant A-horizon glucose-growth effect is inferred from the separate B result.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two horizon-specific graphs on the actual later base.

- Preserve exact A-horizon identities, all unrelated fields and existing B-horizon graphs.
- Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
- Inspect two forced canaries with all five supported edges and their compartment/measurement limits.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole current records and exact native input rows | supports | Both records are designated A horizons under soil horizon, not generic soil material or a surface-depth bin. Each has one reviewed source concept. Temperate soil has an uncounted source attestation and 12 separately recorded BioSamples; tropical soil has one ORGANISM observation. Existing synonym exclusions and replacement parents remain unchanged. |
| E2 | https://doi.org/10.1038/s41396-018-0228-4; Original compartment Methods and Results; Figure 2C visually inspected | supports | The study explicitly samples Ah separately from Of and B horizons. The selected July 2016 Ah sample pools three field locations and receives 200 ppm chloromethane. KCN-treated controls retain chloromethane while untreated Ah samples lose it. The duplicate/triplicate wording inconsistency is retained. The separate mixed-topsoil SIP and gene experiments do not prove an Ah-specific pathway. |
| E3 | https://doi.org/10.1007/s00374-008-0294-2; Original sampling/incubation Methods, Figure 1 and Table 1 | supports | Tropical forest A horizon is explicitly sampled at 0-5 and 5-10 cm. Three profiles with duplicate aliquots yield separate integrated CO2-C endpoints of 1151 ± 479 and 480 ± 196 micrograms per gram dry soil over 180 days. The measurements are interpreted as carbon mineralization, with no sterilized-soil partition, causal depth contrast or field-conversion manipulation. |
| E4 | https://doi.org/10.1007/s00374-008-0343-x; Publisher erratum text and corrected Equation 2 | supports | The erratum adds pool-specific rate coefficients to the two-pool model equation. The proposed graph uses measured integrated CO2, not inferred pool sizes or residence times. |
| E5 | https://doi.org/10.1128/aem.50.2.454-459.1985; Original Table 2 on scanned page 457 and Results page 458 | supports | The Lakehurst A-horizon glucose lipid-label comparisons are not marked significant; only the B-horizon 16-hour contrast has the P&lt;0.05 marker. The positive B response is therefore excluded from the A graph. The rejected PDF response is not used; original PMC scans provide the evidence. |
| E6 | src/habitatmech/seed.py; Two-owner isolated complete-corpus proof | supports | Two graphs contain six nodes and five edges. All 3,217 other complete concepts, every other target field, the existing B-horizon graphs and all source observations are unchanged. Four causal/strict checks and both closed-schema projected writes pass. |
| E7 | reviews/structured; Ignored-inclusive identifier traversal | supports | All 4,954 maintained structured-review files, including hidden and ignored entries, were traversed. No exact-target or contextual identifier match was found for these two current owners. This is not an external-review or literature absence claim. |

## Limits And Additional Notes

- Private partial preparation outside frozen thirty-owner/twenty-eight-review plans. No maintained mutation or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant original evidence were inspected; raw experimental data were not reanalyzed.
- Chaignaud Methods say duplicate bottles and later triplicate treatments; no definitive replicate count is invented. Figure 2C supports the qualitative response; unresolved rate normalization is not supplied as a numerical constant.
- The 2013 and 2016 Ah assays use different chloromethane doses. Only 2016 is selected; year and dose are not treated as a matched comparison. Mixed-topsoil isotope, gene and taxon experiments are excluded from the Ah-specific graph.
- Tropical mineralization is the authors interpretation of integrated CO2 production. No matched sterilized-soil control identifies the microbial fraction, and no warming, water-addition or forest-conversion treatment effect is asserted.
- Original Pendall PDF and Chaignaud PDF match verified local library objects with prior publication-pending receipts. The erratum is preserved as an actual publisher-page extraction. No new upload/sync attempt or sharing success is claimed.
- The local Tate filename ending in .pdf is an invalid 1,816-byte response; it is not used as an original. Verified original PMC scan pages provide the rejected-transfer evidence and remain local.
- Boreal and subtropical A horizons still require exact-horizon evidence. The present pair does not complete the whole A-horizon cohort or the soil goal.
- Full clean-baseline QC is still live; actual application gates and linked applied assessments remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T151057Z-temperate-tropical-forest-a-horizon-experiments
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Temperate and tropical forest A horizons: compartment-specific experimental
  evidence'
started_at: '2026-12-11T15:09:02.241703Z'
finished_at: '2026-12-11T15:10:57Z'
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
summary: Explicit horizon designations support two A-horizon examples. Temperate Ah
  soil shows inhibitor-sensitive chloromethane consumption. Tropical A-horizon samples
  produce CO2 in controlled laboratory conditions, interpreted as soil-carbon mineralization
  with attribution limits. A positive B-horizon glucose-growth result is not transferred
  to A.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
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
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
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
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: 342768bddd4b1a719202ec850f8875171c440ccf8fa34a129c324a7bf72fb4d7
    role: target
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 9797134c4a18e12dc11322e17afc54b3c71751d9fd14555bf354a8b54f5a5de0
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
- target_id: habitatmech:GOLD.673a4b9b7b
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  label: temperate forest soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.160a1f9808
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  label: tropical forest soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved B-horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
scope:
  description: Two whole records, authoritative input rows, all five proposed edges
    and relevant original Methods/Results/figures, with the tropical-model erratum.
  selection: Explicitly sampled temperate and tropical forest A-horizon owners, outside
    frozen thirty-owner batch.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  exclusions:
  - target: Boreal and subtropical forest A horizons; mixed topsoil SIP
    reason: The selected studies do not establish those distinct horizon contexts
      or an Ah-specific isotope/gene mechanism.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole current records and exact native input rows
  summary: Both records are designated A horizons under soil horizon, not generic
    soil material or a surface-depth bin. Each has one reviewed source concept. Temperate
    soil has an uncounted source attestation and 12 separately recorded BioSamples;
    tropical soil has one ORGANISM observation. Existing synonym exclusions and replacement
    parents remain unchanged.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: bb2f89a48557acf80a5e007c309d971f33dd7479373cfbde1f7610b6cbd5cd48
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0228-4
  locator: Original compartment Methods and Results; Figure 2C visually inspected
  summary: The study explicitly samples Ah separately from Of and B horizons. The
    selected July 2016 Ah sample pools three field locations and receives 200 ppm
    chloromethane. KCN-treated controls retain chloromethane while untreated Ah samples
    lose it. The duplicate/triplicate wording inconsistency is retained. The separate
    mixed-topsoil SIP and gene experiments do not prove an Ah-specific pathway.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: 66deb74956aac28fc0e3768c4c5aebb53f58b9175f111a2bdb443d4f2803ae95
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-008-0294-2
  locator: Original sampling/incubation Methods, Figure 1 and Table 1
  summary: Tropical forest A horizon is explicitly sampled at 0-5 and 5-10 cm. Three
    profiles with duplicate aliquots yield separate integrated CO2-C endpoints of
    1151 ± 479 and 480 ± 196 micrograms per gram dry soil over 180 days. The measurements
    are interpreted as carbon mineralization, with no sterilized-soil partition, causal
    depth contrast or field-conversion manipulation.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: 39cf9e10ca36d175c4ef78fd4845b0a0de1777bdc95c4fbdd5b6528896192151
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s00374-008-0343-x
  locator: Publisher erratum text and corrected Equation 2
  summary: The erratum adds pool-specific rate coefficients to the two-pool model
    equation. The proposed graph uses measured integrated CO2, not inferred pool sizes
    or residence times.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: 69292daeb64a176dc601681806aa2266acfbf9851c6cd1fd3dfc9c51b7db8bb3
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/aem.50.2.454-459.1985
  locator: Original Table 2 on scanned page 457 and Results page 458
  summary: The Lakehurst A-horizon glucose lipid-label comparisons are not marked
    significant; only the B-horizon 16-hour contrast has the P<0.05 marker. The positive
    B response is therefore excluded from the A graph. The rejected PDF response is
    not used; original PMC scans provide the evidence.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: 48e4a1568d9cd5f78bd92536869a78ae86a593c5302fc10b476593e8bf817bce
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Two-owner isolated complete-corpus proof
  summary: Two graphs contain six nodes and five edges. All 3,217 other complete concepts,
    every other target field, the existing B-horizon graphs and all source observations
    are unchanged. Four causal/strict checks and both closed-schema projected writes
    pass.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: e190abde78c3c84b26fef35c5cc963629f1bc668ee1bdd2855d99a2bacce5e02
- evidence_id: E7
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive identifier traversal
  summary: All 4,954 maintained structured-review files, including hidden and ignored
    entries, were traversed. No exact-target or contextual identifier match was found
    for these two current owners. This is not an external-review or literature absence
    claim.
  accessed_at: '2026-12-11T15:10:57Z'
  support: supports
  snapshot_sha256: fcf05fe9e2a4ef7b9874acfc7e468fd3213ac9304a97660fe10fd7e4dbe5037c
findings:
- finding_id: F1
  issue_key: temperate-tropical-a-horizon-experimental-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Two designated A horizons lack bounded experimental graphs
  description: Add the Ah chloromethane-consumption/KCN-inhibition example and the
    tropical A-horizon incubation-mineralization example. Preserve horizon identity,
    compartment scope, source observations and assay limitations. No significant A-horizon
    glucose-growth effect is inferred from the separate B result.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.673a4b9b7b
  command: just validate-causal .temp/soil-causal-20261210/forest-a-horizon-pair-drafts/temperate_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: Terminal exit 0; log SHA256 8523149829cda3833e2705e2aefc794ef2e69f8da0d068631ecfc27db6c5e280
- check_id: C2
  name: baseline-strict habitatmech:GOLD.673a4b9b7b
  command: just validate-strict data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: Terminal exit 0; log SHA256 a0b69fcfffd29a58150b58b8f2c0e916551051dd4e25c12cde3f3b3af1309028
- check_id: C3
  name: candidate-schema habitatmech:GOLD.160a1f9808
  command: just validate-causal .temp/soil-causal-20261210/forest-a-horizon-pair-drafts/tropical_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: Terminal exit 0; log SHA256 03b0f14a2d1274058d1b1f93b2d2d6c7715d69af2d3688714ad4e7d1290029b1
- check_id: C4
  name: baseline-strict habitatmech:GOLD.160a1f9808
  command: just validate-strict data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: Terminal exit 0; log SHA256 a18dd4397a3509750685deec884fecbaffe612e688281a76d9e81c474e30b318
- check_id: C5
  name: Two-owner native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_forest_a_horizon_pair.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  summary: Only causal_graphs changes; all unrelated concepts and all other fields
    preserved.
- check_id: C6
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  summary: Actual events/history, forced canaries, regeneration and applied quality
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Explicit horizon identity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Author-designated Ah and A compartments establish the required horizon
    setting. Surface depth alone is not used. The soil-horizon parent and displaced-label
    exclusions remain intact.
- assessment_id: A2
  area: graph
  topic: Temperate inhibitor-sensitive consumption
  outcome: supported
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E2
  summary: The complete KCN treatment inhibits headspace chloromethane loss in the
    selected 2016 Ah assay. This supports a biological contribution while retaining
    chemical-treatment ambiguity. No Ah-specific mineralization, taxon, cmuA mechanism,
    methanol stimulation or atmospheric field rate is inferred.
- assessment_id: A3
  area: graph
  topic: Tropical observed carbon-mineralization assay
  outcome: supported
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E3
  - E4
  summary: The two explicitly designated A intervals have separate measured cumulative
    CO2 endpoints. The graph retains the authors mineralization interpretation and
    lack of a microbial-versus-abiotic partition. It does not treat observational
    depth or land-cover differences as causes, or adopt the corrected two-pool model
    as a mechanism.
- assessment_id: A4
  area: evidence
  topic: Rejected positive-result transfer
  outcome: supported
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E5
  summary: Tate 1985 does not support a significant A-horizon glucose lipid-label
    increase. Its positive B-horizon 16-hour contrast remains excluded. An invalid
    PDF response is not evidence; original scan pages were inspected.
- assessment_id: A5
  area: provenance
  topic: Replication and conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Pooled Ah locations are not independently treated sites; the tropical n
    = 3 refers to profiles rather than duplicate aliquots. All native observations,
    both existing B-horizon overlays and unrelated concepts are conserved. Reusing
    a study for a different measured horizon does not create independent studies.
actions:
- action_id: A1
  description: Re-prove and apply the two horizon-specific graphs on the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve exact A-horizon identities, all unrelated fields and existing B-horizon
    graphs.
  - Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
  - Inspect two forced canaries with all five supported edges and their compartment/measurement
    limits.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private partial preparation outside frozen thirty-owner/twenty-eight-review plans.
  No maintained mutation or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant
  original evidence were inspected; raw experimental data were not reanalyzed.
- Chaignaud Methods say duplicate bottles and later triplicate treatments; no definitive
  replicate count is invented. Figure 2C supports the qualitative response; unresolved
  rate normalization is not supplied as a numerical constant.
- The 2013 and 2016 Ah assays use different chloromethane doses. Only 2016 is selected;
  year and dose are not treated as a matched comparison. Mixed-topsoil isotope, gene
  and taxon experiments are excluded from the Ah-specific graph.
- Tropical mineralization is the authors interpretation of integrated CO2 production.
  No matched sterilized-soil control identifies the microbial fraction, and no warming,
  water-addition or forest-conversion treatment effect is asserted.
- Original Pendall PDF and Chaignaud PDF match verified local library objects with
  prior publication-pending receipts. The erratum is preserved as an actual publisher-page
  extraction. No new upload/sync attempt or sharing success is claimed.
- The local Tate filename ending in .pdf is an invalid 1,816-byte response; it is
  not used as an original. Verified original PMC scan pages provide the rejected-transfer
  evidence and remain local.
- Boreal and subtropical A horizons still require exact-horizon evidence. The present
  pair does not complete the whole A-horizon cohort or the soil goal.
- Full clean-baseline QC is still live; actual application gates and linked applied
  assessments remain pending.
links:
- https://doi.org/10.1038/s41396-018-0228-4
- https://doi.org/10.1007/s00374-008-0294-2
- https://doi.org/10.1007/s00374-008-0343-x
- https://pubmed.ncbi.nlm.nih.gov/16346862/
```
