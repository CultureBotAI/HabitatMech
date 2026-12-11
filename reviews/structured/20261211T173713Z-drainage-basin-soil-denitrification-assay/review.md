# Drainage basin soil: a bounded stream-water amendment response

- Review: 20261211T173713Z-drainage-basin-soil-denitrification-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T17:32:55.965651Z
- Finished UTC: 2026-12-11T17:37:13Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A controlled water-addition experiment in floodplain soil inside the Shatto Ditch catchment supports one scoped drainage-basin-soil graph. The graph records the assay response without assigning it to an isolated mediator or claiming a catchment-wide effect.

## Scope And Provenance

Whole maintained owner, exact native inputs and contextual riparian-zone overlay, original Methods and selected Results, Figure 4a, every candidate component and complete generated projection.

Selection: One drainage-basin-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.f3498a50c0 | Terminal exit 0; log SHA256 1691b43735a879ccfc9a51efaca1be414d6d5cb358c562735c18c4623fc36f69 |
| baseline-strict | passed | True | habitatmech:GOLD.f3498a50c0 | Terminal exit 0; log SHA256 f8cd5eba38b399c8e0c4cbdae8f840bc183ea4e572e247ca296e3a2604669220 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.f3498a50c0 | Only the target graph changes; all 3218 other complete concepts remain identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.f3498a50c0 | Private preparation has no actual graph event, session history, forced canary or maintained application; final applied gates remain pending. |

## Scientific And Domain Assessments

### Catchment soil and the selected floodplain example

identity: supported. Targets: habitatmech:GOLD.f3498a50c0.

The original Methods place the sampled floodplain soil inside the Shatto Ditch catchment. This is a specific example of the current broad material class. Soil identity is not merged with a basin landform or inferred to occur on its drainage divide. Native source counts and all non-graph fields are conserved.

### Water-addition treatment and operational denitrification endpoint

graph: supported. Targets: habitatmech:GOLD.f3498a50c0.

The causal direction is the manipulated stream-water addition to increased assayed denitrification. Field flood timing is observational. No isolated nutrient/redox mediator, taxon, enzyme regulation, natural gas emission or catchment nitrogen removal is asserted.

### Reused primary evidence and complete conservation

provenance: supported. Targets: habitatmech:GOLD.f3498a50c0.

The existing original PDF was rehashed and its relevant Methods, Results and Figure 4 were reread. The same experiment supports related riverside, riparian-zone and floodplain-soil graphs; this is not independent replication. The private projection changes only one graph owner.

## Findings

### F1: Drainage basin soil lacks the supported scoped water-addition graph

minor / open / confirmed; issue key: drainage-basin-soil-streamwater-assay-graph-gap.

Add the measured water-addition response with the catchment-soil example, site composites, assay conditions and endpoint limitations preserved.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply this scoped drainage-basin-soil graph on the actual later base.

- Preserve source-defined identity, source attestations and all non-graph fields.
- Append an actual graph event and append-only session history.
- Inspect a forced canary with site composites, assay conditions, unresolved source date inconsistency and non-independence of reused evidence retained.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native rows | supports | Drainage basin soil denotes soil within land draining to a common outlet. It is distinct from a whole drainage-basin landform and from drainage-divide soil. One GOLD source node has zero upstream ORGANISM assertions, omitted from the generated attestation. The exact path has no matching rows in the inspected BioSample, study or triad inventories; descendant records are not added as owner attestations. |
| E2 | https://doi.org/10.1029/2012JG001950; Original Methods 2.1, 2.2 and 2.4, pages 3-5 | supports | The restored lateral floodplain soil lies along Shatto Ditch in a catchment dominated by tile-drained row crops. Five sites supplied fifteen pooled 5-cm cores each. Experiment 2 used 45 mL soil per assay. At base flow the Dry comparison retained field moisture; the treatment received unfiltered stream water. Nitrogen sparging, chloramphenicol and acetylene define the operational assay. |
| E3 | https://doi.org/10.1029/2012JG001950; Original Results 3.2 paragraph 39 and visually inspected Figure 4a, pages 8-9 | supports | The stream-water treatment had higher assayed denitrification than Dry at both base-flow dates. Within-date ANOVA/Tukey comparisons and distinct letter groups support this direction. The figure has standard-error bars and an almost invisible post-flood Dry mean. No bar heights are digitized. |
| E4 | https://doi.org/10.1029/2012JG001950; Original Methods 2.4, Results 3.2 and Figure 4 caption | supports | The intervention changes water, nutrients and potentially other factors together. It does not isolate nitrate, moisture, microbial inoculation or redox mediation. The acetylene-block endpoint is not a natural N2O emission or catchment nitrogen-removal flux. Figure 4 labels July 2010 whereas Methods describe one month after the May 5 flood; no exact elapsed interval is inferred. |
| E5 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only the target causal_graphs changes. All 3218 other complete concepts and every non-graph target field remain identical. Candidate schema, baseline strict validation and closed-schema projection pass. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner batch; no maintained application or completion credit.
- Same-agent assessment, not independent peer review or reanalysis of experimental data.
- One constructed floodplain in one agricultural catchment. Reuse across overlapping habitat classes does not add independent experiments.
- Water addition changes multiple factors and the assay uses controlled redox conditions, acetylene and chloramphenicol; it does not quantify field nitrogen removal or natural N2O emission.
- Methods and the figure disagree on the interval after the May flood. The graph retains the inconsistency and does not invent an exact elapsed time.
- The existing all-rights-reserved Roley PDF remains private under the established local-only handling. No new acquisition, registration or shared-publication claim is made. The current catalog query returned no entries; a prior get failed generically.
- The native definition reference PMID40252793/DOI10.1016/j.envres.2025.121609 was checked through primary bibliographic metadata and abstract; its full text was not inspected and it is not used as causal evidence.
- An ignored-inclusive exact-owner search of structured reviews found only a parent-context mention in the separate drainage-bulk-soil assessment; no duplicate target assessment was found.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused regressions passed. Full applied QC remains pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T173713Z-drainage-basin-soil-denitrification-assay
kind: record
repository: CultureBotAI/HabitatMech
title: 'Drainage basin soil: a bounded stream-water amendment response'
started_at: '2026-12-11T17:32:55.965651Z'
finished_at: '2026-12-11T17:37:13Z'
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
summary: A controlled water-addition experiment in floodplain soil inside the Shatto
  Ditch catchment supports one scoped drainage-basin-soil graph. The graph records
  the assay response without assigning it to an isolated mediator or claiming a catchment-wide
  effect.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/causal_graphs/riparian_zone.yaml
    sha256: 95c90f23dcd4763286087eff14ae5096a7fd9feef2dc6eef3b05b77b464e4295
    role: context
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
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
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 06668a2389b86032e32ab1732a26f01f92f69ac4d82fe51de2c4097c4797f1b9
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
- target_id: habitatmech:GOLD.f3498a50c0
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  label: drainage basin soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained owner, exact native inputs and contextual riparian-zone
    overlay, original Methods and selected Results, Figure 4a, every candidate component
    and complete generated projection.
  selection: One drainage-basin-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f3498a50c0
  exclusions:
  - target: Drainage-divide soil, whole watershed landforms and field nitrogen-removal
      effects
    reason: The selected material is restored lateral floodplain soil within one catchment
      and the outcome comes from a laboratory assay.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native rows
  summary: Drainage basin soil denotes soil within land draining to a common outlet.
    It is distinct from a whole drainage-basin landform and from drainage-divide soil.
    One GOLD source node has zero upstream ORGANISM assertions, omitted from the generated
    attestation. The exact path has no matching rows in the inspected BioSample, study
    or triad inventories; descendant records are not added as owner attestations.
  accessed_at: '2026-12-11T17:37:13Z'
  support: supports
  snapshot_sha256: 1f701a587315a1d6e2cd66b9ccb0d983d4477fe01e8126e1b3c01d0cddffd3c7
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.1, 2.2 and 2.4, pages 3-5
  summary: The restored lateral floodplain soil lies along Shatto Ditch in a catchment
    dominated by tile-drained row crops. Five sites supplied fifteen pooled 5-cm cores
    each. Experiment 2 used 45 mL soil per assay. At base flow the Dry comparison
    retained field moisture; the treatment received unfiltered stream water. Nitrogen
    sparging, chloramphenicol and acetylene define the operational assay.
  accessed_at: '2026-12-11T17:37:13Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Results 3.2 paragraph 39 and visually inspected Figure 4a, pages
    8-9
  summary: The stream-water treatment had higher assayed denitrification than Dry
    at both base-flow dates. Within-date ANOVA/Tukey comparisons and distinct letter
    groups support this direction. The figure has standard-error bars and an almost
    invisible post-flood Dry mean. No bar heights are digitized.
  accessed_at: '2026-12-11T17:37:13Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.4, Results 3.2 and Figure 4 caption
  summary: The intervention changes water, nutrients and potentially other factors
    together. It does not isolate nitrate, moisture, microbial inoculation or redox
    mediation. The acetylene-block endpoint is not a natural N2O emission or catchment
    nitrogen-removal flux. Figure 4 labels July 2010 whereas Methods describe one
    month after the May 5 flood; no exact elapsed interval is inferred.
  accessed_at: '2026-12-11T17:37:13Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only the target causal_graphs changes. All 3218 other complete concepts
    and every non-graph target field remain identical. Candidate schema, baseline
    strict validation and closed-schema projection pass.
  accessed_at: '2026-12-11T17:37:13Z'
  support: supports
  snapshot_sha256: ff7edd6fa164345bce54ceffac2b9326f475e0ce54411909ba44c83570d640f6
findings:
- finding_id: F1
  issue_key: drainage-basin-soil-streamwater-assay-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Drainage basin soil lacks the supported scoped water-addition graph
  description: Add the measured water-addition response with the catchment-soil example,
    site composites, assay conditions and endpoint limitations preserved.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; not an identity
    or schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/drainage-basin-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: Terminal exit 0; log SHA256 1691b43735a879ccfc9a51efaca1be414d6d5cb358c562735c18c4623fc36f69
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/drainage_basin_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: Terminal exit 0; log SHA256 f8cd5eba38b399c8e0c4cbdae8f840bc183ea4e572e247ca296e3a2604669220
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_drainage_basin_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: Only the target graph changes; all 3218 other complete concepts remain
    identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: Private preparation has no actual graph event, session history, forced
    canary or maintained application; final applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Catchment soil and the selected floodplain example
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E2
  summary: The original Methods place the sampled floodplain soil inside the Shatto
    Ditch catchment. This is a specific example of the current broad material class.
    Soil identity is not merged with a basin landform or inferred to occur on its
    drainage divide. Native source counts and all non-graph fields are conserved.
- assessment_id: A2
  area: graph
  topic: Water-addition treatment and operational denitrification endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The causal direction is the manipulated stream-water addition to increased
    assayed denitrification. Field flood timing is observational. No isolated nutrient/redox
    mediator, taxon, enzyme regulation, natural gas emission or catchment nitrogen
    removal is asserted.
- assessment_id: A3
  area: provenance
  topic: Reused primary evidence and complete conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The existing original PDF was rehashed and its relevant Methods, Results
    and Figure 4 were reread. The same experiment supports related riverside, riparian-zone
    and floodplain-soil graphs; this is not independent replication. The private projection
    changes only one graph owner.
actions:
- action_id: A1
  description: Re-prove and apply this scoped drainage-basin-soil graph on the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve source-defined identity, source attestations and all non-graph fields.
  - Append an actual graph event and append-only session history.
  - Inspect a forced canary with site composites, assay conditions, unresolved source
    date inconsistency and non-independence of reused evidence retained.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner batch; no maintained application
  or completion credit.
- Same-agent assessment, not independent peer review or reanalysis of experimental
  data.
- One constructed floodplain in one agricultural catchment. Reuse across overlapping
  habitat classes does not add independent experiments.
- Water addition changes multiple factors and the assay uses controlled redox conditions,
  acetylene and chloramphenicol; it does not quantify field nitrogen removal or natural
  N2O emission.
- Methods and the figure disagree on the interval after the May flood. The graph retains
  the inconsistency and does not invent an exact elapsed time.
- The existing all-rights-reserved Roley PDF remains private under the established
  local-only handling. No new acquisition, registration or shared-publication claim
  is made. The current catalog query returned no entries; a prior get failed generically.
- The native definition reference PMID40252793/DOI10.1016/j.envres.2025.121609 was
  checked through primary bibliographic metadata and abstract; its full text was not
  inspected and it is not used as causal evidence.
- An ignored-inclusive exact-owner search of structured reviews found only a parent-context
  mention in the separate drainage-bulk-soil assessment; no duplicate target assessment
  was found.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused
  regressions passed. Full applied QC remains pending.
links:
- https://doi.org/10.1029/2012JG001950
- https://pubmed.ncbi.nlm.nih.gov/40252793/
```
