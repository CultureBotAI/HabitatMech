# Contaminated paddy soil: separate inhibitor and methyl-carbon tracer evidence

- Review: 20261211T163040Z-contaminated-paddy-soil-arsenic-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T16:29:10.071612Z
- Finished UTC: 2026-12-11T16:30:40Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two bounded graphs represent distinct experiments in arsenic-contaminated CZ paddy soil: parallel porewater responses to molybdate, and transfer of labeled DMAs methyl carbon to methane and CO2. Assay scale and temperature, net concentration versus flux, isotope source versus gas-production amount, and modeled versus measured carbon balance remain explicit.

## Scope And Provenance

Whole target, exact native rows including MIxS roles, all six proposed edges, original Methods/selected Results/Discussion/Table1, Figures1/6, supplementary Methods/FigureS10/TableS4 and complete projected components.

Selection: One contaminated paddy-field soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8dbd5ff857 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml | generated | contaminated paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.8dbd5ff857 | Terminal exit 0; log SHA256 b0c2fbe79c751fcecd9c2d0d0dc6574c203d2911815ad13ccfa738b1e549b0e6 |
| baseline-strict | passed | True | habitatmech:GOLD.8dbd5ff857 | Terminal exit 0; log SHA256 e6d9e0e8a23db43400f82fa25b815c5aa3f64decb8053f29e31f78c51f5d9e66 |
| Complete native conservation proof | passed | True | habitatmech:GOLD.8dbd5ff857 | 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.8dbd5ff857 | Actual graph events/history, forced canary, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Contaminant and soil context

identity: supported. Targets: habitatmech:GOLD.8dbd5ff857.

The selected source is arsenic-contaminated paddy soil. It is one contaminant-specific instance of the broader owner, whose cadmium-based identity example remains unchanged. Native synonyms, parents, source-label suppression and omitted zero-count semantics are preserved.

### Parallel inhibitor responses

graph: supported. Targets: habitatmech:GOLD.8dbd5ff857.

Molybdate produces lower net aqueous DMAs and higher remaining sulfate at day14 in the selected CZ assay. The graph does not turn net concentrations into gross process rates or sulfate retention into a demonstrated causal mediator.

### Methyl-carbon fate

graph: supported. Targets: habitatmech:GOLD.8dbd5ff857.

Purified doubly labeled DMAs supplies carbon recovered in both headspace gases. Isotope transfer does not show increased total gas production, a direct route in one genus, complete carbon recovery or destruction of arsenic. Reagent-synthesis proteins are not evidence of soil protein activity.

### Original evidence and prior-review continuity

provenance: supported. Targets: habitatmech:GOLD.8dbd5ff857.

Complete original JATS, Figures1/6 and the 18-page supplement are validated. The relevant original figures and supplementary chromatograms were visually inspected. Earlier generic-record and Hydrocarbon findings remain unchanged.

## Findings

### F1: Contaminated paddy soil lacks bounded arsenic-response graphs

minor / open / confirmed; issue key: contaminated-paddy-soil-bounded-arsenic-assay-gap.

Add the two separate assay graphs without asserting taxon-specific mediation, increased gas production from labeling, complete carbon recovery, or universal contaminant effects. Preserve all native source observations and the restored paddy-soil parent.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two assay graphs for this owner against the actual later base.

- Preserve exact identity, both parents, synonyms, all source units and append-only history.
- Append actual graph event or events naming both additions and append-only curation history.
- Inspect all six edges in a forced canary, retaining separate assay conditions and operational endpoints.
- Pass causal, strict, evidence, history, reproduction, rendering and full QC gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole record and exact native rows, including all three MIxS roles | supports | The owner denotes contaminated paddy field soil, with contaminated-soil and paddy-field-soil parents. The frozen organism tally is zero and omitted; a separate table has two BioSamples and one study. These counts are not summed or substituted. Terrestrial biome, paddy field and contaminated soil have distinct broad/local/medium roles. |
| E2 | https://doi.org/10.1038/s41396-019-0451-7; Original JATS Sample collection, Soil incubation experiments and Table 1 | supports | CZ soil is 0-20 cm paddy soil contaminated by mining, with 86 mg/kg total arsenic, clay texture and pH 6.7. The graph selects this site; uncontaminated XY is excluded. The 25 C inhibitor assay and 30 C tracer assay have different material quantities and doses. |
| E3 | https://doi.org/10.1038/s41396-019-0451-7; Original Figure 1a,d and Results, visually inspected | supports | At day 14, 20 mmol/kg molybdate lowers net porewater DMAs and leaves higher porewater sulfate in CZ soil relative to inhibitor-free controls. Error bars are SE from three bottles. Parallel responses are not linked into an untested mediator chain. |
| E4 | https://doi.org/10.1038/s41396-019-0451-7; Original Figure 6 and isotope Results, visually inspected | supports | Labeled DMAs gives higher methane and CO2 carbon-isotope ratios than equal-dose unlabeled DMAs, supporting transfer of methyl carbon, especially at day 40. Figure 6a is loss from porewater, not residual DMAs. Methane recovery uses a stoichiometric assumption; CO2 concentration was not measured. |
| E5 | https://doi.org/10.1038/s41396-019-0451-7; Supplementary Methods pages S1-S3 and Figure S10 on S13; Table S4 on S17 | supports | Five repeated cation-exchange purification steps remove residual labeled SAM and methionine; HPLC-based measurements identify doubly labeled DMAs and report no detectable labeled precursors in the eluent. The separate 20 g, 25 C arsenic-phase experiment in Table S4 is not treated as a carbon balance for the 3 g, 30 C tracer assay. |
| E6 | https://doi.org/10.1038/s41396-019-0451-7; Original inhibitor Results and Discussion | supports | The authors discuss direct inhibitor effects, other arsenic-methylating groups and possible sequential transformations. No exact soil genus, protein, direct enzyme route, exclusive mediator or absence of cross-feeding follows from the selected whole-soil experiments. |
| E7 | src/habitatmech/seed.py; Complete one-owner projection proof | supports | Only causal_graphs changes. All 3218 other complete concepts and all other target fields remain identical. Two causal/strict checks and a closed-schema projected write pass. Two separate graphs contain eight node occurrences and six edges. |
| E8 | reviews/structured; Ignored-inclusive prior-review search | supports | Three historical bundles mention the source context: two generic contaminated/creosote-soil reviews and one distinct Hydrocarbon review. Their findings, targets, assessments and limitations were read; none is superseded by this new owner-specific graph preparation. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner/twenty-eight-review application plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent scientific assessment, not independent peer review; original raw measurements were not reanalyzed.
- One selected field soil with three laboratory replicates per treatment does not establish independent-site replication or a universal paddy-soil response.
- Molybdate effects do not isolate one taxon; net porewater concentrations are not gross reaction rates.
- The two graphs have different temperatures, soil masses, doses and durations. The separate arsenic-phase experiment is not a carbon balance for the tracer assay.
- The 95 +/- 11% isotope agreement assumes a methyl-carbon/methane stoichiometry. CO2 concentration was not measured; no complete carbon budget or unreported pairwise P value is claimed.
- Article XML is durably registered locally with publication pending; original-figure and supplement registrations are tracked separately. No shared-copy claim is made.
- Full clean-baseline QC remains active; actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T163040Z-contaminated-paddy-soil-arsenic-assays
kind: record
repository: CultureBotAI/HabitatMech
title: 'Contaminated paddy soil: separate inhibitor and methyl-carbon tracer evidence'
started_at: '2026-12-11T16:29:10.071612Z'
finished_at: '2026-12-11T16:30:40Z'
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
summary: 'Two bounded graphs represent distinct experiments in arsenic-contaminated
  CZ paddy soil: parallel porewater responses to molybdate, and transfer of labeled
  DMAs methyl carbon to methane and CO2. Assay scale and temperature, net concentration
  versus flux, isotope source versus gas-production amount, and modeled versus measured
  carbon balance remain explicit.'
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
  - path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
    sha256: c184b41a35632eabc91de6a717a61d9f79cf9ab7b2fb6fc18b5bc82618f5e061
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
- target_id: habitatmech:GOLD.8dbd5ff857
  path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  label: contaminated paddy field soil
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
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole target, exact native rows including MIxS roles, all six proposed
    edges, original Methods/selected Results/Discussion/Table1, Figures1/6, supplementary
    Methods/FigureS10/TableS4 and complete projected components.
  selection: One contaminated paddy-field soil owner outside the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8dbd5ff857
  exclusions:
  - target: QY/XY responses, pure cultures, recombinant proteins, rice disease, field
      remediation and other contaminants
    reason: Only CZ whole-soil assays are represented. The other sites, organisms
      and endpoints are not substituted for this selected context.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole record and exact native rows, including all three MIxS roles
  summary: The owner denotes contaminated paddy field soil, with contaminated-soil
    and paddy-field-soil parents. The frozen organism tally is zero and omitted; a
    separate table has two BioSamples and one study. These counts are not summed or
    substituted. Terrestrial biome, paddy field and contaminated soil have distinct
    broad/local/medium roles.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 032f5c0183f3807360a9c248ee3619007b8972459092570c1bb2c49c05b92546
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0451-7
  locator: Original JATS Sample collection, Soil incubation experiments and Table
    1
  summary: CZ soil is 0-20 cm paddy soil contaminated by mining, with 86 mg/kg total
    arsenic, clay texture and pH 6.7. The graph selects this site; uncontaminated
    XY is excluded. The 25 C inhibitor assay and 30 C tracer assay have different
    material quantities and doses.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 189b7447dadb1184d32c6b0ab5f7bebfcd159f3ccd4fe400bc302be5794782ff
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0451-7
  locator: Original Figure 1a,d and Results, visually inspected
  summary: At day 14, 20 mmol/kg molybdate lowers net porewater DMAs and leaves higher
    porewater sulfate in CZ soil relative to inhibitor-free controls. Error bars are
    SE from three bottles. Parallel responses are not linked into an untested mediator
    chain.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 7d92888ff60d5de9557491b82969cf85ef4978f84c05d33d7d0a17a1ea1878f3
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0451-7
  locator: Original Figure 6 and isotope Results, visually inspected
  summary: Labeled DMAs gives higher methane and CO2 carbon-isotope ratios than equal-dose
    unlabeled DMAs, supporting transfer of methyl carbon, especially at day 40. Figure
    6a is loss from porewater, not residual DMAs. Methane recovery uses a stoichiometric
    assumption; CO2 concentration was not measured.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: f1da49d5dbc3ef7a0b607407f943899838cd95d4fdd94eec7227dd03e953c14b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0451-7
  locator: Supplementary Methods pages S1-S3 and Figure S10 on S13; Table S4 on S17
  summary: Five repeated cation-exchange purification steps remove residual labeled
    SAM and methionine; HPLC-based measurements identify doubly labeled DMAs and report
    no detectable labeled precursors in the eluent. The separate 20 g, 25 C arsenic-phase
    experiment in Table S4 is not treated as a carbon balance for the 3 g, 30 C tracer
    assay.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 623c14aab56a8386cad236e35e05cb1302ca2805f4806097300050c52458c42a
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0451-7
  locator: Original inhibitor Results and Discussion
  summary: The authors discuss direct inhibitor effects, other arsenic-methylating
    groups and possible sequential transformations. No exact soil genus, protein,
    direct enzyme route, exclusive mediator or absence of cross-feeding follows from
    the selected whole-soil experiments.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 189b7447dadb1184d32c6b0ab5f7bebfcd159f3ccd4fe400bc302be5794782ff
- evidence_id: E7
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete one-owner projection proof
  summary: Only causal_graphs changes. All 3218 other complete concepts and all other
    target fields remain identical. Two causal/strict checks and a closed-schema projected
    write pass. Two separate graphs contain eight node occurrences and six edges.
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 4a132b20e4496987037c39839b1fc90a23e30f748592b7b23cd8f1bf7a25c3f0
- evidence_id: E8
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: 'Three historical bundles mention the source context: two generic contaminated/creosote-soil
    reviews and one distinct Hydrocarbon review. Their findings, targets, assessments
    and limitations were read; none is superseded by this new owner-specific graph
    preparation.'
  accessed_at: '2026-12-11T16:30:40Z'
  support: supports
  snapshot_sha256: 0fcbc86a18c99d1239723cc61695d0d637313e7342f6520cb9623dac5604a052
findings:
- finding_id: F1
  issue_key: contaminated-paddy-soil-bounded-arsenic-assay-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Contaminated paddy soil lacks bounded arsenic-response graphs
  description: Add the two separate assay graphs without asserting taxon-specific
    mediation, increased gas production from labeling, complete carbon recovery, or
    universal contaminant effects. Preserve all native source observations and the
    restored paddy-soil parent.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/contaminated-paddy-soil-drafts/contaminated_paddy_field_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: Terminal exit 0; log SHA256 b0c2fbe79c751fcecd9c2d0d0dc6574c203d2911815ad13ccfa738b1e549b0e6
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: Terminal exit 0; log SHA256 e6d9e0e8a23db43400f82fa25b815c5aa3f64decb8053f29e31f78c51f5d9e66
- check_id: C3
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_contaminated_paddy_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: 3218 other complete concepts and all other target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: Actual graph events/history, forced canary, regeneration and applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Contaminant and soil context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E1
  - E2
  - E7
  summary: The selected source is arsenic-contaminated paddy soil. It is one contaminant-specific
    instance of the broader owner, whose cadmium-based identity example remains unchanged.
    Native synonyms, parents, source-label suppression and omitted zero-count semantics
    are preserved.
- assessment_id: A2
  area: graph
  topic: Parallel inhibitor responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E2
  - E3
  - E6
  summary: Molybdate produces lower net aqueous DMAs and higher remaining sulfate
    at day14 in the selected CZ assay. The graph does not turn net concentrations
    into gross process rates or sulfate retention into a demonstrated causal mediator.
- assessment_id: A3
  area: graph
  topic: Methyl-carbon fate
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E2
  - E4
  - E5
  - E6
  summary: Purified doubly labeled DMAs supplies carbon recovered in both headspace
    gases. Isotope transfer does not show increased total gas production, a direct
    route in one genus, complete carbon recovery or destruction of arsenic. Reagent-synthesis
    proteins are not evidence of soil protein activity.
- assessment_id: A4
  area: provenance
  topic: Original evidence and prior-review continuity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E8
  summary: Complete original JATS, Figures1/6 and the 18-page supplement are validated.
    The relevant original figures and supplementary chromatograms were visually inspected.
    Earlier generic-record and Hydrocarbon findings remain unchanged.
actions:
- action_id: A1
  description: Re-prove and apply the two assay graphs for this owner against the
    actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve exact identity, both parents, synonyms, all source units and append-only
    history.
  - Append actual graph event or events naming both additions and append-only curation
    history.
  - Inspect all six edges in a forced canary, retaining separate assay conditions
    and operational endpoints.
  - Pass causal, strict, evidence, history, reproduction, rendering and full QC gates,
    then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner/twenty-eight-review application
  plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent scientific assessment, not independent peer review; original raw measurements
  were not reanalyzed.
- One selected field soil with three laboratory replicates per treatment does not
  establish independent-site replication or a universal paddy-soil response.
- Molybdate effects do not isolate one taxon; net porewater concentrations are not
  gross reaction rates.
- The two graphs have different temperatures, soil masses, doses and durations. The
  separate arsenic-phase experiment is not a carbon balance for the tracer assay.
- The 95 +/- 11% isotope agreement assumes a methyl-carbon/methane stoichiometry.
  CO2 concentration was not measured; no complete carbon budget or unreported pairwise
  P value is claimed.
- Article XML is durably registered locally with publication pending; original-figure
  and supplement registrations are tracked separately. No shared-copy claim is made.
- Full clean-baseline QC remains active; actual application gates remain pending.
links:
- https://doi.org/10.1038/s41396-019-0451-7
- https://pubmed.ncbi.nlm.nih.gov/31227814/
```
