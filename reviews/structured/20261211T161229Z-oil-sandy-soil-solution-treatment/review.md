# Oil-contaminated sandy soil: bounded solution-treatment CO2 response

- Review: 20261211T161229Z-oil-sandy-soil-solution-treatment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T16:10:59.523036Z
- Finished UTC: 2026-12-11T16:12:29Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A graph records higher measured bulk CO2 under the published N/P solution-treatment protocol in historically diesel-contaminated sandy soil. The comparison includes unresolved moisture and pH effects and is not represented as improved diesel mineralization or TPH removal.

## Scope And Provenance

Whole target, exact native inputs, both proposed edges, original Methods/Results, Tables 1-2 and Figure 1, and complete projected components.

Selection: One oil-contaminated sandy-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.b689001db7 | Terminal exit 0; log SHA256 0898a51a8943f831dc93eff840cbf8d6c75367d37053c1df10cb72d9fe2f3cf8 |
| baseline-strict | passed | True | habitatmech:GOLD.b689001db7 | Terminal exit 0; log SHA256 86b2813a10acdebe3b025d86599177924e05f96a939e3c7a376e334484da94aa |
| Complete native conservation proof | passed | True | habitatmech:GOLD.b689001db7 | 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.b689001db7 | Actual events/history, forced canary, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Historical contamination and sandy-soil context

identity: supported. Targets: habitatmech:GOLD.b689001db7.

The source explicitly describes historical diesel leakage and measured sandy texture. Soil remains distinct from particulate sand; all native fields and source observations are conserved.

### Implemented treatment and measured endpoint

graph: supported. Targets: habitatmech:GOLD.b689001db7.

The treatment factor includes the implemented N/P solution protocol. Moisture and pH changes are not separated from the causal package. The response is cumulative bulk CO2, directly measured by alkali trapping and titration.

### Removal, mineralization and replication limits

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

The modeled biodegradation-efficiency index assumes a carbon conversion fraction and does not partition diesel carbon. Final TPH measurements pooled replicates and did not improve in the selected nutrient-only arm. Neither modeled mineralization nor TPH-removal or detoxification edges are added.

### Original PDF and access provenance

provenance: supported. Targets: habitatmech:GOLD.b689001db7.

The complete original PDF was acquired through the native OpenAlex access route, verified against publisher identity and visually inspected for the relevant tables and figure. The publisher article page states CC BY-NC 4.0. Local registration is hash-verified, with publication pending.

## Findings

### F1: Oil-contaminated sandy soil lacks a bounded treatment-response graph

minor / open / confirmed; issue key: oil-sandy-soil-bounded-co2-graph-gap.

Add the three-node, two-edge graph using the measured CO2 endpoint and explicit treatment-package limits. Preserve sandy-soil identity, the particulate-sand parent exclusion and original source observations.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the single bounded soil graph against the actual later base.

- Preserve native identity, parent exclusion, source observations and existing history.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
- Inspect both edges in a forced canary, retaining treatment-package and bulk-CO2 scope.
- Pass causal, strict, evidence, history, reproduction, rendering and full QC gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native rows | supports | The owner denotes oil-contaminated sandy soil, with oil-contaminated-soil parent and seven ORGANISM assertions. The guarded exclusion of particulate sand as a broader parent remains in force. |
| E2 | https://doi.org/10.1590/S1517-83822007000200030; Original PDF pages 347-348, Tables 1-2 and Methods | supports | The soil was collected at 1.60 m in a petrol-station capillary fringe after historical diesel leakage. The measured texture is 78.7% sand, 16.3% silt and 5.0% clay. Treatment 7 adds N/P solutions without surfactant or inoculum; treatment 8 has no amendments. |
| E3 | https://doi.org/10.1590/S1517-83822007000200030; Original Figure 1 on page 349, visually inspected | supports | Cumulative bulk CO2 production is higher in treatment 7 than 8 during the 55-day incubation. Error bars are one SD of three microcosm replicates. No independent-site replication or separate pairwise P value is asserted. |
| E4 | https://doi.org/10.1590/S1517-83822007000200030; Original Methods and Results on pages 348-351 | supports | Reported water content changes from 16.6% in the starting soil to 21.9% after amendments, without a clearly described water-only control; pH also changes with nutrient treatment. The edge represents the implemented solution-treatment package. Modeled mineralization assumes 50% conversion of degraded carbon to CO2, and final TPH analyses pool replicates; treatment 7 does not improve TPH removal over treatment 8. |
| E5 | src/habitatmech/seed.py; Complete one-owner conservation proof | supports | Only the target causal_graphs field changes. All 3218 other complete concepts and all other target fields are identical. Two causal/strict checks and a closed-schema projected write pass. |
| E6 | reviews/structured; Ignored-inclusive prior-review search | supports | All 4954 regular review files, including hidden and ignored entries, were searched for the exact identifier, label and source path with no match or read error. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner/twenty-eight-review application plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original measurements were not reanalyzed.
- Matched water-only treatment is not clearly documented. Nutrient, moisture and pH contributions cannot be separated by this graph.
- No direct partition of diesel-derived, soil-organic, microbial or abiotic CO2 is available.
- Three biometers derive from one homogenized field sample; final non-gas analyses pool replicates.
- Publisher-licensed PDF is locally registered; publication remains pending.
- Full clean-baseline QC remains active; actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T161229Z-oil-sandy-soil-solution-treatment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil-contaminated sandy soil: bounded solution-treatment CO2 response'
started_at: '2026-12-11T16:10:59.523036Z'
finished_at: '2026-12-11T16:12:29Z'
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
summary: A graph records higher measured bulk CO2 under the published N/P solution-treatment
  protocol in historically diesel-contaminated sandy soil. The comparison includes
  unresolved moisture and pH effects and is not represented as improved diesel mineralization
  or TPH removal.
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
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: 763a557d9ec741f66258e4449afbcaa2ab5cca0916b4b45b52d8399464f65817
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
- target_id: habitatmech:GOLD.b689001db7
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  label: oil-contaminated sandy soil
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
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole target, exact native inputs, both proposed edges, original Methods/Results,
    Tables 1-2 and Figure 1, and complete projected components.
  selection: One oil-contaminated sandy-soil owner outside the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
  exclusions:
  - target: Surfactant/inoculum arms, TPH removal, detoxification and carbon-source
      partition
    reason: The selected comparison is treatment 7 versus 8. Those additional responses
      or interventions are distinct, unpartitioned, unreplicated or unsupported for
      that contrast.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native rows
  summary: The owner denotes oil-contaminated sandy soil, with oil-contaminated-soil
    parent and seven ORGANISM assertions. The guarded exclusion of particulate sand
    as a broader parent remains in force.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: c325fa220be7a3f5bdf25733f73c2cf25dd29a5a32e0d1bee0af82669c221284
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822007000200030
  locator: Original PDF pages 347-348, Tables 1-2 and Methods
  summary: The soil was collected at 1.60 m in a petrol-station capillary fringe after
    historical diesel leakage. The measured texture is 78.7% sand, 16.3% silt and
    5.0% clay. Treatment 7 adds N/P solutions without surfactant or inoculum; treatment
    8 has no amendments.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: 8113fa81331eb68a42103b2daf012f24eef045fa72a8baec2042a3b69152f379
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822007000200030
  locator: Original Figure 1 on page 349, visually inspected
  summary: Cumulative bulk CO2 production is higher in treatment 7 than 8 during the
    55-day incubation. Error bars are one SD of three microcosm replicates. No independent-site
    replication or separate pairwise P value is asserted.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: 8113fa81331eb68a42103b2daf012f24eef045fa72a8baec2042a3b69152f379
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822007000200030
  locator: Original Methods and Results on pages 348-351
  summary: Reported water content changes from 16.6% in the starting soil to 21.9%
    after amendments, without a clearly described water-only control; pH also changes
    with nutrient treatment. The edge represents the implemented solution-treatment
    package. Modeled mineralization assumes 50% conversion of degraded carbon to CO2,
    and final TPH analyses pool replicates; treatment 7 does not improve TPH removal
    over treatment 8.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: 8113fa81331eb68a42103b2daf012f24eef045fa72a8baec2042a3b69152f379
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete one-owner conservation proof
  summary: Only the target causal_graphs field changes. All 3218 other complete concepts
    and all other target fields are identical. Two causal/strict checks and a closed-schema
    projected write pass.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: 9bacd80524b3664ab22a109f4604824952fc23f71887c5c5678133d244c4259e
- evidence_id: E6
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: All 4954 regular review files, including hidden and ignored entries, were
    searched for the exact identifier, label and source path with no match or read
    error.
  accessed_at: '2026-12-11T16:12:29Z'
  support: supports
  snapshot_sha256: b78b46b79dd24bcea48236934aacec599154daf6ce82c53211b94e2a5c4df124
findings:
- finding_id: F1
  issue_key: oil-sandy-soil-bounded-co2-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Oil-contaminated sandy soil lacks a bounded treatment-response graph
  description: Add the three-node, two-edge graph using the measured CO2 endpoint
    and explicit treatment-package limits. Preserve sandy-soil identity, the particulate-sand
    parent exclusion and original source observations.
  target_ids:
  - habitatmech:GOLD.b689001db7
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/oil-sandy-soil-drafts/oil_contaminated_sandy_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: Terminal exit 0; log SHA256 0898a51a8943f831dc93eff840cbf8d6c75367d37053c1df10cb72d9fe2f3cf8
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: Terminal exit 0; log SHA256 86b2813a10acdebe3b025d86599177924e05f96a939e3c7a376e334484da94aa
- check_id: C3
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_oil_sandy_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: 3218 other complete concepts and all other target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: Actual events/history, forced canary, regeneration and applied gates remain
    pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Historical contamination and sandy-soil context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The source explicitly describes historical diesel leakage and measured
    sandy texture. Soil remains distinct from particulate sand; all native fields
    and source observations are conserved.
- assessment_id: A2
  area: graph
  topic: Implemented treatment and measured endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The treatment factor includes the implemented N/P solution protocol. Moisture
    and pH changes are not separated from the causal package. The response is cumulative
    bulk CO2, directly measured by alkali trapping and titration.
- assessment_id: A3
  area: evidence
  topic: Removal, mineralization and replication limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E3
  - E4
  summary: The modeled biodegradation-efficiency index assumes a carbon conversion
    fraction and does not partition diesel carbon. Final TPH measurements pooled replicates
    and did not improve in the selected nutrient-only arm. Neither modeled mineralization
    nor TPH-removal or detoxification edges are added.
- assessment_id: A4
  area: provenance
  topic: Original PDF and access provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The complete original PDF was acquired through the native OpenAlex access
    route, verified against publisher identity and visually inspected for the relevant
    tables and figure. The publisher article page states CC BY-NC 4.0. Local registration
    is hash-verified, with publication pending.
actions:
- action_id: A1
  description: Re-prove and apply the single bounded soil graph against the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native identity, parent exclusion, source observations and existing history.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
  - Inspect both edges in a forced canary, retaining treatment-package and bulk-CO2
    scope.
  - Pass causal, strict, evidence, history, reproduction, rendering and full QC gates,
    then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner/twenty-eight-review application
  plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original measurements were not
  reanalyzed.
- Matched water-only treatment is not clearly documented. Nutrient, moisture and pH
  contributions cannot be separated by this graph.
- No direct partition of diesel-derived, soil-organic, microbial or abiotic CO2 is
  available.
- Three biometers derive from one homogenized field sample; final non-gas analyses
  pool replicates.
- Publisher-licensed PDF is locally registered; publication remains pending.
- Full clean-baseline QC remains active; actual application gates remain pending.
links:
- https://doi.org/10.1590/S1517-83822007000200030
- https://www.scielo.br/j/bjm/a/SndhJHGn8mpWCDLWNcbLQBj
```
