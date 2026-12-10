# Grassland soil: source compartment and causal inference audit

- Review: 20261210T102156Z-grassland-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T10:16:00Z
- Finished UTC: 2026-12-10T10:21:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed major findings: incorrect habitat/compartment transfer and causal claims beyond measured endpoints. Direct grassland drought responses are available for a narrower replacement, which has not been applied.

## Scope And Provenance

Entire generated record and 17-edge overlay read. Assessment targets causal evidence, habitat attachment, measurement scope and the current gene-node compartment statement.

Selection: Exact ENVO:00005750 chosen in the soil-priority existing-graph audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 14112be3fc10210456ed4bdda59b20f4650af43b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005750 | data/habitats/terrestrial/grassland_soil.yaml | generated | grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current overlay closed-schema validation | passed | True | ENVO:00005750 | Observed exit 0. Structural validity is not scientific support. |
| Current record closed-schema validation | passed | True | ENVO:00005750 | Observed exit 0. Structural validity is not scientific support. |
| Full offline QC | unavailable | True | ENVO:00005750 | The previously started corpus QC has no terminal result. This partial audit does not assert a pass. |

## Scientific And Domain Assessments

### Grassland-soil owner

identity: supported. Targets: ENVO:00005750.

Canonical identity and source scope support a grassland soil record, with compartment-specific experimental examples kept explicit.

### Experimental habitat and assay compartment

graph: concern. Targets: ENVO:00005750.

The maintained graph misassigns wheat-field and surface-litter evidence to grassland bulk soil.

### Causal strength and measured endpoints

graph: concern. Targets: ENVO:00005750.

N transformation and carbon-fate mechanisms exceed the profile/tracer observations; narrower treatment effects remain usable.

## Findings

### F1: Wheat-field and surface-litter experiments are mislabeled as grassland bulk-soil evidence

major / open / confirmed; issue key: grassland-soil-causal-source-scope.

Four edges cite Wang 2022 as grassland drying-rewetting support although its actual target is a wheat agroecosystem. The extracellular_enzymes node and associated edge notes call Alster 2013 a bulk-soil enzyme assay although its sample material was senesced aboveground litter in manipulated bags. These studies can inform explicitly scoped examples in suitable records, but their current habitat and compartment labels are incorrect. Correct or replace the affected nodes and edges through the maintained overlay.

### F2: Community profiles and unresolved carbon fate are encoded as demonstrated causal functions

major / open / confirmed; issue key: grassland-soil-causal-endpoint-inference.

Wang 2022 amplicon relative abundances do not establish decomposition-derived N release, microbial N-cycling activity or a controlled rewetting effect independent of season and crop development. Karlowsky 2018 demonstrates treatment-associated carbon-pool and tracer-uptake differences, but expressly leaves the fate of accumulated carbon after rewetting unresolved; rewetting_releases_carbon_pulse and exudates_select_rhizosphere_bacteria exceed those measured contrasts. Retain supported drought responses with exact measurement definitions and separate them from proposed mediation.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained overlay with explicit habitat, sample compartment and treatment-response scope; regenerate and re-review.

- Every retained edge matches inspected primary evidence and its exact measured endpoint.
- Wheat soil, surface litter, constructed mesocosm soil and in situ grassland soil remain distinguished.
- History, generated records/pages, required native checks and final scientific assessment are complete.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/grassland_soil.yaml; Entire overlay, all 17 edges, gene-node description and full generated record | supports | The current graph combines root carbon, litter enzymes, mycorrhizal effects and drying-rewetting into a general grassland-soil mechanism. It explicitly calls Alster assays bulk-soil enzyme measurements and calls the Wang experiment grassland soil. The graph also promotes community-relative abundances and inferred carbon fates to functional causal claims. |
| E2 | https://doi.org/10.1128/msystems.00247-22; Materials and Methods: Field experiment and sampling, DNA sequencing and statistical analysis; Discussion of temporal effects | supports | Wang et al. 2022 studied two wheat cultivars in Laval, Quebec, with four randomized rainfall-exclusion regimes in six blocks, sampling upper 10-cm soil on seven dates. The major July drying-rewetting event was weather-associated; sampling date also co-varied with crop stage and temperature. The study measured 16S/ITS amplicon composition and relative abundance, soil moisture, grain yield/protein, not nitrogen transformation rates. The authors discuss nitrogen-cycle consequences as potential and explicitly acknowledge alternate explanations for time effects. |
| E3 | https://doi.org/10.1016/j.soilbio.2013.03.034; Pages 69-71, sections 2.1-2.4; reciprocal transplant and extracellular enzyme assay material | supports | Alster et al. 2013 used senesced aboveground plant litter in sterilized and reinoculated litter bags at Loma Ridge grassland. Plot treatment, litter origin and microbial origin were crossed in separate drought and nitrogen experiments. Nine enzyme potentials were assayed in litter homogenates. This is genuine experimental evidence, but it is not the bulk-soil assay stated in the graph, nor a direct experiment selecting enzyme-producing microbes through soil polymers. |
| E4 | https://doi.org/10.3389/fpls.2018.01593; Materials and Methods: mesocosms, drought, pulse labeling, soil carbon/lipid assays; Results; Conclusion | supports | Karlowsky et al. 2018 used constructed grassland mesocosms with sieved meadow subsoil, six plant species and paired drought/control treatments. Separate peak-drought and ten-day-recovery cohorts received 13CO2 pulses of different duration. Drought increased extractable plant-derived carbon while reducing microbial tracer uptake. Carbon uptake recovered later, but the conclusion explicitly says the cause of depletion of drought-accumulated carbon remains unresolved and calls for tracing drought-applied label after rewetting. The paper does not directly establish the overlay's mobilization-to-microbial-use mechanism or a root-exudate selection intervention. |
| E5 | https://doi.org/10.1007/s10705-009-9314-3; Primary publisher abstract | context_only | Millard and Singh review plant-microbe relationships at several scales and emphasize contrasting, spatially heterogeneous field findings. The preview supplies context but does not independently verify every detailed root/litter edge; the full text was unavailable through the native legal-access ladder. |
| E6 | data/raw/ontology_terms.tsv; Exact ENVO:00005750 row and generated source attestations | supports | The canonical term and definition denote soil in a grassland. The generated target is attested by MADIN, PREGO and an environmental-parameter table. Wheat-field soil and an experimental surface-litter fraction must not silently become grassland bulk-soil evidence. |

## Limits And Additional Notes

- Partial scientific audit; neither completion of this record nor corpus-wide support is asserted.
- The native full-text ladder returned NO_LEGAL_OA for Millard/Singh and an HTTP 403 failure for Jia 2021; the latter paper's two AM-fungal edges are not judged unsupported solely because its methods were unavailable.
- No exhaustive UniProt coverage audit or species-specific assignment was performed for the mixed enzyme pool.
- Validated source originals were registered with the literature CLI: Karlowsky publisher PDF, Wang PMC HTML and Alster author-hosted PDF. Each registration returned exit 2, indicating durable local import with Drive publication pending; none is asserted shared.
- Existing issue #2306 concerns taxon identifiers separately; this observation does not duplicate or close that issue.
- Self-review; full offline QC remains running.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T102156Z-grassland-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Grassland soil: source compartment and causal inference audit'
started_at: '2026-12-10T10:16:00Z'
finished_at: '2026-12-10T10:21:56Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate primary-source assessment by the agent pursuing the
    curation goal; no independent human or second-agent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Two confirmed major findings: incorrect habitat/compartment transfer and
  causal claims beyond measured endpoints. Direct grassland drought responses are
  available for a narrower replacement, which has not been applied.'
source:
  git_revision: 14112be3fc10210456ed4bdda59b20f4650af43b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/causal_graphs/grassland_soil.yaml
    sha256: eda04bc64cd4ed8941785548f93eb48b48b9de8b9bba8468f20d3e677f6c6cfd
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 48ff908a3f3fc79c57fb50eeeda6bd9c48bb0ecca43524aadfdecb3bf28de4c0
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005750
  path: data/habitats/terrestrial/grassland_soil.yaml
  label: grassland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
scope:
  description: Entire generated record and 17-edge overlay read. Assessment targets
    causal evidence, habitat attachment, measurement scope and the current gene-node
    compartment statement.
  selection: Exact ENVO:00005750 chosen in the soil-priority existing-graph audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005750
  exclusions:
  - target: Other 3208 records, exhaustive taxon/parameter review and protein enrichment
    reason: Outside this causal observation.
checks:
- check_id: C1
  name: Current overlay closed-schema validation
  command: just validate-causal curation/causal_graphs/grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: Observed exit 0. Structural validity is not scientific support.
- check_id: C2
  name: Current record closed-schema validation
  command: just validate-strict data/habitats/terrestrial/grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: Observed exit 0. Structural validity is not scientific support.
- check_id: C3
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005750
  summary: The previously started corpus QC has no terminal result. This partial audit
    does not assert a pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/grassland_soil.yaml
  locator: Entire overlay, all 17 edges, gene-node description and full generated
    record
  accessed_at: '2026-12-10T10:21:56Z'
  support: supports
  summary: The current graph combines root carbon, litter enzymes, mycorrhizal effects
    and drying-rewetting into a general grassland-soil mechanism. It explicitly calls
    Alster assays bulk-soil enzyme measurements and calls the Wang experiment grassland
    soil. The graph also promotes community-relative abundances and inferred carbon
    fates to functional causal claims.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00247-22
  locator: 'Materials and Methods: Field experiment and sampling, DNA sequencing and
    statistical analysis; Discussion of temporal effects'
  accessed_at: '2026-12-10T10:21:56Z'
  support: supports
  summary: Wang et al. 2022 studied two wheat cultivars in Laval, Quebec, with four
    randomized rainfall-exclusion regimes in six blocks, sampling upper 10-cm soil
    on seven dates. The major July drying-rewetting event was weather-associated;
    sampling date also co-varied with crop stage and temperature. The study measured
    16S/ITS amplicon composition and relative abundance, soil moisture, grain yield/protein,
    not nitrogen transformation rates. The authors discuss nitrogen-cycle consequences
    as potential and explicitly acknowledge alternate explanations for time effects.
  snapshot_sha256: 4445c3659b972bb37c85357e132625259bc44b7c61a87aba6e5e2fee35bde19c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2013.03.034
  locator: Pages 69-71, sections 2.1-2.4; reciprocal transplant and extracellular
    enzyme assay material
  accessed_at: '2026-12-10T10:21:56Z'
  support: supports
  summary: Alster et al. 2013 used senesced aboveground plant litter in sterilized
    and reinoculated litter bags at Loma Ridge grassland. Plot treatment, litter origin
    and microbial origin were crossed in separate drought and nitrogen experiments.
    Nine enzyme potentials were assayed in litter homogenates. This is genuine experimental
    evidence, but it is not the bulk-soil assay stated in the graph, nor a direct
    experiment selecting enzyme-producing microbes through soil polymers.
  snapshot_sha256: 5687d435275722b6b4175a97a2dc21ff570691a0c9c4b127cce45c4f336b33a9
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2018.01593
  locator: 'Materials and Methods: mesocosms, drought, pulse labeling, soil carbon/lipid
    assays; Results; Conclusion'
  accessed_at: '2026-12-10T10:21:56Z'
  support: supports
  summary: Karlowsky et al. 2018 used constructed grassland mesocosms with sieved
    meadow subsoil, six plant species and paired drought/control treatments. Separate
    peak-drought and ten-day-recovery cohorts received 13CO2 pulses of different duration.
    Drought increased extractable plant-derived carbon while reducing microbial tracer
    uptake. Carbon uptake recovered later, but the conclusion explicitly says the
    cause of depletion of drought-accumulated carbon remains unresolved and calls
    for tracing drought-applied label after rewetting. The paper does not directly
    establish the overlay's mobilization-to-microbial-use mechanism or a root-exudate
    selection intervention.
  snapshot_sha256: 75db62bab7b9078c5440f5c41586ec527740f18127cdbc35b4dc98cb3a4d4b25
- evidence_id: E5
  kind: authority
  reference: https://doi.org/10.1007/s10705-009-9314-3
  locator: Primary publisher abstract
  accessed_at: '2026-12-10T10:21:56Z'
  support: context_only
  summary: Millard and Singh review plant-microbe relationships at several scales
    and emphasize contrasting, spatially heterogeneous field findings. The preview
    supplies context but does not independently verify every detailed root/litter
    edge; the full text was unavailable through the native legal-access ladder.
- evidence_id: E6
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Exact ENVO:00005750 row and generated source attestations
  accessed_at: '2026-12-10T10:21:56Z'
  support: supports
  summary: The canonical term and definition denote soil in a grassland. The generated
    target is attested by MADIN, PREGO and an environmental-parameter table. Wheat-field
    soil and an experimental surface-litter fraction must not silently become grassland
    bulk-soil evidence.
assessments:
- assessment_id: A1
  area: identity
  topic: Grassland-soil owner
  outcome: supported
  summary: Canonical identity and source scope support a grassland soil record, with
    compartment-specific experimental examples kept explicit.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E6
- assessment_id: A2
  area: graph
  topic: Experimental habitat and assay compartment
  outcome: concern
  summary: The maintained graph misassigns wheat-field and surface-litter evidence
    to grassland bulk soil.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
- assessment_id: A3
  area: graph
  topic: Causal strength and measured endpoints
  outcome: concern
  summary: N transformation and carbon-fate mechanisms exceed the profile/tracer observations;
    narrower treatment effects remain usable.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  - E4
findings:
- finding_id: F1
  issue_key: grassland-soil-causal-source-scope
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Wheat-field and surface-litter experiments are mislabeled as grassland bulk-soil
    evidence
  description: Four edges cite Wang 2022 as grassland drying-rewetting support although
    its actual target is a wheat agroecosystem. The extracellular_enzymes node and
    associated edge notes call Alster 2013 a bulk-soil enzyme assay although its sample
    material was senesced aboveground litter in manipulated bags. These studies can
    inform explicitly scoped examples in suitable records, but their current habitat
    and compartment labels are incorrect. Correct or replace the affected nodes and
    edges through the maintained overlay.
  target_ids:
  - ENVO:00005750
  field_paths:
  - causal_graphs[0].nodes
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2381
- finding_id: F2
  issue_key: grassland-soil-causal-endpoint-inference
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Community profiles and unresolved carbon fate are encoded as demonstrated
    causal functions
  description: Wang 2022 amplicon relative abundances do not establish decomposition-derived
    N release, microbial N-cycling activity or a controlled rewetting effect independent
    of season and crop development. Karlowsky 2018 demonstrates treatment-associated
    carbon-pool and tracer-uptake differences, but expressly leaves the fate of accumulated
    carbon after rewetting unresolved; rewetting_releases_carbon_pulse and exudates_select_rhizosphere_bacteria
    exceed those measured contrasts. Retain supported drought responses with exact
    measurement definitions and separate them from proposed mediation.
  target_ids:
  - ENVO:00005750
  field_paths:
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2381
actions:
- action_id: R1
  description: Revise the maintained overlay with explicit habitat, sample compartment
    and treatment-response scope; regenerate and re-review.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00005750
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Every retained edge matches inspected primary evidence and its exact measured
    endpoint.
  - Wheat soil, surface litter, constructed mesocosm soil and in situ grassland soil
    remain distinguished.
  - History, generated records/pages, required native checks and final scientific
    assessment are complete.
limitations:
- Partial scientific audit; neither completion of this record nor corpus-wide support
  is asserted.
- The native full-text ladder returned NO_LEGAL_OA for Millard/Singh and an HTTP 403
  failure for Jia 2021; the latter paper's two AM-fungal edges are not judged unsupported
  solely because its methods were unavailable.
- No exhaustive UniProt coverage audit or species-specific assignment was performed
  for the mixed enzyme pool.
- 'Validated source originals were registered with the literature CLI: Karlowsky publisher
  PDF, Wang PMC HTML and Alster author-hosted PDF. Each registration returned exit
  2, indicating durable local import with Drive publication pending; none is asserted
  shared.'
- 'Existing issue #2306 concerns taxon identifiers separately; this observation does
  not duplicate or close that issue.'
- Self-review; full offline QC remains running.
```
