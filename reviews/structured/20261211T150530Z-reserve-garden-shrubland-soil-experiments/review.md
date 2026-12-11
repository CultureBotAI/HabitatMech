# Nature-reserve, botanical-garden and shrubland soils: bounded experimental responses

- Review: 20261211T150530Z-reserve-garden-shrubland-soil-experiments
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:01:36.452157Z
- Finished UTC: 2026-12-11T15:05:30Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Explicit source settings support three soil-material examples. Reserve soil has a glucose-delivery priming contrast, botanical-garden soil has a complete-inoculum community contrast, and shrubland soil has a short before-and-after rewetting response. Prepared-material and experimental-design limits remain explicit.

## Scope And Provenance

Three whole maintained records, authoritative native rows, all six proposed edges and relevant original Methods/Results/supplemental tables.

Selection: Current nature-reserve, botanical-garden and shrubland soil owners outside the frozen thirty-owner batch.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.576e16fca0 | data/habitats/terrestrial/nature_reserve_soil.yaml | generated | nature reserve soil |
| habitatmech:GOLD.d47196cd59 | data/habitats/terrestrial/botanical_garden_soil.yaml | generated | botanical garden soil |
| habitatmech:GOLD.d4baa2c1f1 | data/habitats/terrestrial/shrubland_soil.yaml | generated | shrubland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.576e16fca0 | passed | True | habitatmech:GOLD.576e16fca0 | Terminal exit 0; log SHA256 e6c78dd283c2c303078f2eebb39048889ff4e86973b07e0191ccc4b773e6c278 |
| baseline-strict habitatmech:GOLD.576e16fca0 | passed | True | habitatmech:GOLD.576e16fca0 | Terminal exit 0; log SHA256 5fd45cad3d6bb769f938f02f82b13d0f56e95e2d599544bc5a6dcf4f2d3ec025 |
| candidate-schema habitatmech:GOLD.d47196cd59 | passed | True | habitatmech:GOLD.d47196cd59 | Terminal exit 0; log SHA256 aa8c9a72c93be4ff63f72114bbf499fa471121291b507ce05476e4edcd9e3db9 |
| baseline-strict habitatmech:GOLD.d47196cd59 | passed | True | habitatmech:GOLD.d47196cd59 | Terminal exit 0; log SHA256 9f91e1533fd8192095aad88a0dc430e687a737a6444e36b5544c7f27a243d997 |
| candidate-schema habitatmech:GOLD.d4baa2c1f1 | passed | True | habitatmech:GOLD.d4baa2c1f1 | Terminal exit 0; log SHA256 d6a86a13d68a6fcb4f7fcbeee6906f7c2092fbb1ed76c048fac34aa676dad1c1 |
| baseline-strict habitatmech:GOLD.d4baa2c1f1 | passed | True | habitatmech:GOLD.d4baa2c1f1 | Terminal exit 0; log SHA256 62f6ec932578e7e1ec4efc4889a6f40db8f2642253b765e75aac94290dd81ad8 |
| Three-owner native conservation proof | passed | True | habitatmech:GOLD.576e16fca0, habitatmech:GOLD.d47196cd59, habitatmech:GOLD.d4baa2c1f1 | Only causal_graphs changes; four source concepts and all original attestations preserved. |
| Actual application gates | skipped | True | habitatmech:GOLD.576e16fca0, habitatmech:GOLD.d47196cd59, habitatmech:GOLD.d4baa2c1f1 | Actual events/history, forced canaries, regeneration and applied quality gates remain pending. |

## Scientific And Domain Assessments

### Soil material and explicit source setting

identity: supported. Targets: habitatmech:GOLD.576e16fca0, habitatmech:GOLD.d47196cd59, habitatmech:GOLD.d4baa2c1f1.

Original sources explicitly identify the nature reserve, botanical garden or shrubland. Prepared samples represent these broader soil materials with assay qualifiers; they do not identify the original GOLD organisms or transfer a causal response to the surrounding area.

### Reserve-soil calculated priming

graph: supported. Targets: habitatmech:GOLD.576e16fca0.

Preserve the Ailaoshan site, complete glucose delivery schedules and isotope-based calculation. This reuses the subtropical forest-soil study arm and is not independent evidence or a protected-designation effect.

### Botanical-garden complete inoculum contrast

graph: supported. Targets: habitatmech:GOLD.d47196cd59.

P33 versus P147 preparations support a pre-plant community-composition contrast. Unequal bacterial loads prevent isolating protist identity or grazing. Non-significant pre-plant abundance/diversity endpoints and harvest-only findings are not turned into additional edges.

### Shrubland short rewetting observation

graph: supported. Targets: habitatmech:GOLD.d4baa2c1f1.

An observed respiration rise follows a defined rewetting intervention in prepared shrubland soils. The design lacks a continuing-dry time-matched control, so the graph does not claim randomized causal isolation, a subgroup-specific effect size or dormancy mediation.

### Shared studies and source conservation

provenance: supported. Targets: habitatmech:GOLD.576e16fca0, habitatmech:GOLD.d47196cd59, habitatmech:GOLD.d4baa2c1f1.

The garden and shrubland graphs reuse experiments already prepared for their bulk-soil counterparts. Repeated graph application is not independent replication. All four native source concepts, parents, labels and original observations are conserved.

## Findings

### F1: Three soil-material owners lack bounded experimental graphs

minor / open / confirmed; issue key: reserve-garden-shrubland-soil-experimental-graph-gaps.

Add the source-qualified soil assay examples while preserving whole-area boundaries, source observations and design limits. The shrubland response remains a before-and-after observation, and the botanical-garden contrast concerns complete inocula rather than isolated protist action.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the three bounded graphs on the actual later base.

- Re-prove graph-only changes and conserve all four source concepts and every unrelated record field.
- Append three actual ADD_CAUSAL_GRAPH events and three append-only histories.
- Inspect three forced canaries, retaining preparation, measurement and design limits for all six edges.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Three whole maintained records and exact native input rows | supports | Nature-reserve soil, botanical-garden soil and shrubland soil are material identities distinct from their area or land-use classes. All retain soil parents; botanical-garden soil additionally retains garden soil. The merged shrubland owner has two reviewed source concepts, with one counted ORGANISM observation and one uncounted attestation. Reserve and garden zero counts remain omitted; raw garden and shrubland BioSample counts of 1 and 249 remain separate. |
| E2 | https://doi.org/10.1111/gcb.12458; Original Soils and Experimental design pages 3-4, Results page 5, Figure 1f and caption pages 6-7 | supports | The subtropical sample is explicitly from the Ailao Mountains Nature Reserve. Equal total glucose-C given once yields greater cumulative isotope-partitioned priming than monthly or weekly delivery in the 170-day laboratory assay. This is a soil response in a named reserve, not a causal effect of protected designation or a whole-reserve flux. |
| E3 | https://doi.org/10.1128/aem.00240-25; First-experiment Methods and sampling; original article page 11 Results | supports | Utrecht Botanical Garden soil was sterilized and reconstituted before inoculation. The day-9, pre-plant P33 versus P147 preparation contrast changes Bray-Curtis community composition, with reported pairwise F(1,23)=1.991 and adjusted P=0.021. The experiment has 13 pots per treatment distributed across eight boxes; random allocation is not explicitly reported. |
| E4 | https://doi.org/10.1128/aem.00240-25; Original supplemental DOCX, complete Tables S1 and S5 | supports | P33 and P147 preparations contain the same reported active protist density but different bacterial CFU loads. The pre-plant sequential treatment test for Bray-Curtis composition is significant after entering box; abundance and alpha-diversity tests are not. Thus the graph retains complete inocula and does not isolate protist identity, grazing or bacterial introduction. |
| E5 | https://doi.org/10.1016/j.soilbio.2017.10.017; Accepted-manuscript Methods pages 6-9, Table 1, Results page 16 and image page 40 | supports | Two site/table-designated shrubland soils were prepared by root removal and rewetted from 10% to 60% water-holding capacity. Results report a rapid respiration increase in all soils after rewetting. A continuing-dry time-matched control is not reported; model-based dormancy scenarios are not encoded. The Indiana grassland wording inconsistency and unavailable separate image legend are preserved as limits. |
| E6 | src/habitatmech/seed.py; Three-owner isolated complete-corpus proof | supports | Three graph-only additions contain nine nodes and six edges. All 3216 other complete concepts and every other target field are unchanged. Six causal/strict checks exit zero, and all projected records pass closed-schema writing. |
| E7 | reviews/structured; Ignored-inclusive prior-review traversal | supports | All 4954 maintained structured-review files, including hidden and ignored entries, were searched for the three owner identifiers. No exact-target or contextual identifier match was found; no external review or literature absence is implied. |

## Limits And Additional Notes

- Private partial preparation outside the frozen thirty-owner and twenty-eight-review plans. No maintained mutation, actual history or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant original Methods/Results/tables were inspected; raw experimental data were not reanalyzed.
- Nature-reserve soil uses one subtropical forest sample and shares the Qiao study arm already prepared for subtropical forest soil. It does not measure an effect of protection status, a reserve-level budget or a stable sequestration pool.
- Botanical-garden soil was sterilized and reconstituted for eleven weeks before the experiment. The selected day-9 contrast concerns complete preparations and relative amplicon composition, not an intact field community, protist-specific predation, absolute bacterial abundance or plant growth.
- The botanical experiment reports box effects and sequential analyses. Pairwise permutation restrictions and dispersion checks are not established; first-experiment random allocation is not explicitly reported.
- The shrubland experiment is before-and-after without a reported continuing-dry time-matched control. Its manuscript calls one Indiana example grassland despite the shrubland site/table assignment. The page-40 image lacks its separate legend; no subgroup values or error-bar interpretation are inferred.
- Salazar dormant-biomass and five-year scenarios are model results, not directly manipulated mechanisms. No microbial dormancy, enzyme, taxon or biomass-mediation edge is asserted.
- Previously acquired originals were reused without upload or sync retries. The Salazar accepted manuscript and Amacker supplement remain private and unregistered. The Amacker main article has a prior pending registration; Qiao has an old deferred receipt. No sharing success or permanent sync exclusion is claimed.
- Full clean-baseline QC remains live. Actual application gates and linked applied scientific assessments remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T150530Z-reserve-garden-shrubland-soil-experiments
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Nature-reserve, botanical-garden and shrubland soils: bounded experimental
  responses'
started_at: '2026-12-11T15:01:36.452157Z'
finished_at: '2026-12-11T15:05:30Z'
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
summary: Explicit source settings support three soil-material examples. Reserve soil
  has a glucose-delivery priming contrast, botanical-garden soil has a complete-inoculum
  community contrast, and shrubland soil has a short before-and-after rewetting response.
  Prepared-material and experimental-design limits remain explicit.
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
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/botanical_garden_soil.yaml
    sha256: 3159f081ebad949aa14e216fd8e7ef5f08baf50af93ef55d872a1d1b19468c78
    role: target
  - path: data/habitats/terrestrial/nature_reserve_soil.yaml
    sha256: 9242e93da086737346626bb99f9e3a9cdb8ca2cb7188849ebf128d7636ff285f
    role: target
  - path: data/habitats/terrestrial/shrubland_soil.yaml
    sha256: b6752f56301c27d63cdc4e7335a8d3ae1b75faaf94739a6af7c7a368c14587e1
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
- target_id: habitatmech:GOLD.576e16fca0
  path: data/habitats/terrestrial/nature_reserve_soil.yaml
  label: nature reserve soil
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
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.d47196cd59
  path: data/habitats/terrestrial/botanical_garden_soil.yaml
  label: botanical garden soil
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
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.d4baa2c1f1
  path: data/habitats/terrestrial/shrubland_soil.yaml
  label: shrubland soil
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
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Native causal overlay to create
scope:
  description: Three whole maintained records, authoritative native rows, all six
    proposed edges and relevant original Methods/Results/supplemental tables.
  selection: Current nature-reserve, botanical-garden and shrubland soil owners outside
    the frozen thirty-owner batch.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  exclusions:
  - target: Nature-reserve area, botanical garden and scrubland area
    reason: These soil-material assays do not establish responses of the corresponding
      whole area or ecosystem records.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Three whole maintained records and exact native input rows
  summary: Nature-reserve soil, botanical-garden soil and shrubland soil are material
    identities distinct from their area or land-use classes. All retain soil parents;
    botanical-garden soil additionally retains garden soil. The merged shrubland owner
    has two reviewed source concepts, with one counted ORGANISM observation and one
    uncounted attestation. Reserve and garden zero counts remain omitted; raw garden
    and shrubland BioSample counts of 1 and 249 remain separate.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: 56d8170c33fc4c3db4e2cf08ff4c4ea272a0408a3480bef4d01315ebca3275a3
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: Original Soils and Experimental design pages 3-4, Results page 5, Figure
    1f and caption pages 6-7
  summary: The subtropical sample is explicitly from the Ailao Mountains Nature Reserve.
    Equal total glucose-C given once yields greater cumulative isotope-partitioned
    priming than monthly or weekly delivery in the 170-day laboratory assay. This
    is a soil response in a named reserve, not a causal effect of protected designation
    or a whole-reserve flux.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00240-25
  locator: First-experiment Methods and sampling; original article page 11 Results
  summary: Utrecht Botanical Garden soil was sterilized and reconstituted before inoculation.
    The day-9, pre-plant P33 versus P147 preparation contrast changes Bray-Curtis
    community composition, with reported pairwise F(1,23)=1.991 and adjusted P=0.021.
    The experiment has 13 pots per treatment distributed across eight boxes; random
    allocation is not explicitly reported.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: 7b1bdf4f4cc18658eb9342250fa66618530e5fcbbba06bcb25622aae60d25fee
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00240-25
  locator: Original supplemental DOCX, complete Tables S1 and S5
  summary: P33 and P147 preparations contain the same reported active protist density
    but different bacterial CFU loads. The pre-plant sequential treatment test for
    Bray-Curtis composition is significant after entering box; abundance and alpha-diversity
    tests are not. Thus the graph retains complete inocula and does not isolate protist
    identity, grazing or bacterial introduction.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: 7b9742b31d9be0c977b48df95f6c7153098ad751ec14f557e026b8345fb7962b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.10.017
  locator: Accepted-manuscript Methods pages 6-9, Table 1, Results page 16 and image
    page 40
  summary: Two site/table-designated shrubland soils were prepared by root removal
    and rewetted from 10% to 60% water-holding capacity. Results report a rapid respiration
    increase in all soils after rewetting. A continuing-dry time-matched control is
    not reported; model-based dormancy scenarios are not encoded. The Indiana grassland
    wording inconsistency and unavailable separate image legend are preserved as limits.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: 2a6aad6563e0941d77f499d276fb258a10f108c8955bbbfab38c68b3750d0e5b
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Three-owner isolated complete-corpus proof
  summary: Three graph-only additions contain nine nodes and six edges. All 3216 other
    complete concepts and every other target field are unchanged. Six causal/strict
    checks exit zero, and all projected records pass closed-schema writing.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: 74b21dd5a1c9c56d9371583247af217e837ece94a354585cfdf6705e9f158a06
- evidence_id: E7
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review traversal
  summary: All 4954 maintained structured-review files, including hidden and ignored
    entries, were searched for the three owner identifiers. No exact-target or contextual
    identifier match was found; no external review or literature absence is implied.
  accessed_at: '2026-12-11T15:05:30Z'
  support: supports
  snapshot_sha256: c55e3fe3f6d90cbd769c2b2173603c805a666337c730e384902c86c8556c970a
findings:
- finding_id: F1
  issue_key: reserve-garden-shrubland-soil-experimental-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Three soil-material owners lack bounded experimental graphs
  description: Add the source-qualified soil assay examples while preserving whole-area
    boundaries, source observations and design limits. The shrubland response remains
    a before-and-after observation, and the botanical-garden contrast concerns complete
    inocula rather than isolated protist action.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; not a structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.576e16fca0
  command: just validate-causal .temp/soil-causal-20261210/land-setting-soil-drafts/nature_reserve_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: Terminal exit 0; log SHA256 e6c78dd283c2c303078f2eebb39048889ff4e86973b07e0191ccc4b773e6c278
- check_id: C2
  name: baseline-strict habitatmech:GOLD.576e16fca0
  command: just validate-strict data/habitats/terrestrial/nature_reserve_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: Terminal exit 0; log SHA256 5fd45cad3d6bb769f938f02f82b13d0f56e95e2d599544bc5a6dcf4f2d3ec025
- check_id: C3
  name: candidate-schema habitatmech:GOLD.d47196cd59
  command: just validate-causal .temp/soil-causal-20261210/land-setting-soil-drafts/botanical_garden_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: Terminal exit 0; log SHA256 aa8c9a72c93be4ff63f72114bbf499fa471121291b507ce05476e4edcd9e3db9
- check_id: C4
  name: baseline-strict habitatmech:GOLD.d47196cd59
  command: just validate-strict data/habitats/terrestrial/botanical_garden_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: Terminal exit 0; log SHA256 9f91e1533fd8192095aad88a0dc430e687a737a6444e36b5544c7f27a243d997
- check_id: C5
  name: candidate-schema habitatmech:GOLD.d4baa2c1f1
  command: just validate-causal .temp/soil-causal-20261210/land-setting-soil-drafts/shrubland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: Terminal exit 0; log SHA256 d6a86a13d68a6fcb4f7fcbeee6906f7c2092fbb1ed76c048fac34aa676dad1c1
- check_id: C6
  name: baseline-strict habitatmech:GOLD.d4baa2c1f1
  command: just validate-strict data/habitats/terrestrial/shrubland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: Terminal exit 0; log SHA256 62f6ec932578e7e1ec4efc4889a6f40db8f2642253b765e75aac94290dd81ad8
- check_id: C7
  name: Three-owner native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_land_setting_soil_graphs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  summary: Only causal_graphs changes; four source concepts and all original attestations
    preserved.
- check_id: C8
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  summary: Actual events/history, forced canaries, regeneration and applied quality
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material and explicit source setting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Original sources explicitly identify the nature reserve, botanical garden
    or shrubland. Prepared samples represent these broader soil materials with assay
    qualifiers; they do not identify the original GOLD organisms or transfer a causal
    response to the surrounding area.
- assessment_id: A2
  area: graph
  topic: Reserve-soil calculated priming
  outcome: supported
  target_ids:
  - habitatmech:GOLD.576e16fca0
  evidence_ids:
  - E2
  summary: Preserve the Ailaoshan site, complete glucose delivery schedules and isotope-based
    calculation. This reuses the subtropical forest-soil study arm and is not independent
    evidence or a protected-designation effect.
- assessment_id: A3
  area: graph
  topic: Botanical-garden complete inoculum contrast
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E3
  - E4
  summary: P33 versus P147 preparations support a pre-plant community-composition
    contrast. Unequal bacterial loads prevent isolating protist identity or grazing.
    Non-significant pre-plant abundance/diversity endpoints and harvest-only findings
    are not turned into additional edges.
- assessment_id: A4
  area: graph
  topic: Shrubland short rewetting observation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E5
  summary: An observed respiration rise follows a defined rewetting intervention in
    prepared shrubland soils. The design lacks a continuing-dry time-matched control,
    so the graph does not claim randomized causal isolation, a subgroup-specific effect
    size or dormancy mediation.
- assessment_id: A5
  area: provenance
  topic: Shared studies and source conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E1
  - E6
  summary: The garden and shrubland graphs reuse experiments already prepared for
    their bulk-soil counterparts. Repeated graph application is not independent replication.
    All four native source concepts, parents, labels and original observations are
    conserved.
actions:
- action_id: A1
  description: Re-prove and apply the three bounded graphs on the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.576e16fca0
  - habitatmech:GOLD.d47196cd59
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove graph-only changes and conserve all four source concepts and every unrelated
    record field.
  - Append three actual ADD_CAUSAL_GRAPH events and three append-only histories.
  - Inspect three forced canaries, retaining preparation, measurement and design limits
    for all six edges.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private partial preparation outside the frozen thirty-owner and twenty-eight-review
  plans. No maintained mutation, actual history or scientific-completion credit.
- Same-agent review, not independent peer review. Whole native records and relevant
  original Methods/Results/tables were inspected; raw experimental data were not reanalyzed.
- Nature-reserve soil uses one subtropical forest sample and shares the Qiao study
  arm already prepared for subtropical forest soil. It does not measure an effect
  of protection status, a reserve-level budget or a stable sequestration pool.
- Botanical-garden soil was sterilized and reconstituted for eleven weeks before the
  experiment. The selected day-9 contrast concerns complete preparations and relative
  amplicon composition, not an intact field community, protist-specific predation,
  absolute bacterial abundance or plant growth.
- The botanical experiment reports box effects and sequential analyses. Pairwise permutation
  restrictions and dispersion checks are not established; first-experiment random
  allocation is not explicitly reported.
- The shrubland experiment is before-and-after without a reported continuing-dry time-matched
  control. Its manuscript calls one Indiana example grassland despite the shrubland
  site/table assignment. The page-40 image lacks its separate legend; no subgroup
  values or error-bar interpretation are inferred.
- Salazar dormant-biomass and five-year scenarios are model results, not directly
  manipulated mechanisms. No microbial dormancy, enzyme, taxon or biomass-mediation
  edge is asserted.
- Previously acquired originals were reused without upload or sync retries. The Salazar
  accepted manuscript and Amacker supplement remain private and unregistered. The
  Amacker main article has a prior pending registration; Qiao has an old deferred
  receipt. No sharing success or permanent sync exclusion is claimed.
- Full clean-baseline QC remains live. Actual application gates and linked applied
  scientific assessments remain pending.
links:
- https://doi.org/10.1111/gcb.12458
- https://doi.org/10.1128/aem.00240-25
- https://doi.org/10.1016/j.soilbio.2017.10.017
```
