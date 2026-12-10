# Farm and meadow soils: evidence-scoped nitrogen and carbon responses

- Review: 20261210T174305Z-farm-meadow-soil-causal-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T17:35:00.662763Z
- Finished UTC: 2026-12-10T17:43:05Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both private graph candidates have inspected primary-source support within their exact soil, intervention and endpoint scope. No new confirmed maintained-data defect is established in this bounded assessment. Graph application and full publication QC remain unfinished.

## Scope And Provenance

Whole exact target records, raw source projection and ontology inputs, existing related overlays and selected primary experiments.

Selection: The next two graph-free named soil materials in the frozen soil-priority cohort.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base f963d548863e3204eebc70f804264c4cd00f32c8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current target structure | passed | True | ENVO:00005749, ENVO:00005761 | Both complete current records pass closed-schema validation; structure does not certify ecological associations. |
| Private candidate schema and owner validation | passed | False | ENVO:00005749, ENVO:00005761 | Two target-specific private overlays with seven edges pass native closed-schema and owner checks. They remain unapplied. |
| Complete publication QC | unavailable | True | ENVO:00005749, ENVO:00005761 | The existing retained-base publication prerequisite remains unresolved after automatic rejection; no full-QC or whole-record completion claim is made. |

## Scientific And Domain Assessments

### Soil identity and source scope

identity: supported. Targets: ENVO:00005749, ENVO:00005761.

Preserve exact material identities, strictly broader soil parents, source units and native statuses.

### Farm-soil acetylene contrast

graph: supported. Targets: ENVO:00005749.

The proposed three-edge graph retains a cropped subsurface soil incubation and two chemical pools. It does not infer an isolated enzyme, taxon contribution or gross nitrogen flux.

### Meadow-derived planted drought mesocosms

graph: supported. Targets: ENVO:00005761.

The proposed four-edge graph treats carbon concentration and tracer endpoints as parallel treatment responses. It retains constructed-compartment, pair-selection, canopy-assimilation and recovery-cohort limits.

### Pending application and publication

completeness: unknown. Targets: ENVO:00005749, ENVO:00005761.

No maintained overlay has been added yet. Shared experiment reuse is explicit, library publication is pending and required full QC remains unavailable.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### R1

Apply the two inspected target-specific candidates through native overlays, append history and regenerate with forced canaries.

- Preserve exact experimental material, intervention, operational endpoint and replication limits.
- Inspect both complete forced canaries and confirm only causal_graphs and curation_history change.
- Validate all overlays, native history, exact corpus reproduction, evidence, ontology correspondence and rendered site.
- Retain pending publication prerequisites and do not certify source-projected taxa through graph addition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Complete farm_soil.yaml and meadow_soil.yaml; exact PREGO and ontology rows; owner traversal | supports | Both current whole records were read. Farm soil is cropland/rangeland material; meadow soil is meadow-associated material. Each retains a soil superclass, exact ontology identity and SEEDED status. PREGO reports 461 and 232 TAXON assertions respectively; each emitted 25-row taxon projection was read against the raw source. These associations are not certified residents or participants in the selected experiments. Recursive overlay traversal and rg -uu included hidden and ignored inputs and found no existing maintained overlay or prior native review for these exact targets. |
| E2 | https://doi.org/10.1111/j.1462-2920.2009.01891.x; Jia and Conrad 2009, original publisher PDF Experimental procedures pp.1666-1667 and Figure 1A/B p.1660; Valency PMID19236445 identity cross-check | supports | Maize/wheat/barley plot rotation establishes explicit farm-soil scope. The selected 40-50 cm NH4HCO3-fed, 100 Pa acetylene contrast supports smaller nitrate and larger ammonium extractable pools after 28 days. Original images verify microgram units and significant endpoint contrasts. Triplicate incubation chemistry is distinct from pooled molecular assays; no gene-copy-based taxon dominance or gross rate is inferred. |
| E3 | https://doi.org/10.3389/fpls.2018.01593; Karlowsky et al. 2018 original Methods, peak-drought Results, Table 3 p.9 and Figure 2A/B p.10; PMC6234839 metadata | supports | Sieved meadow subsoil with transplanted plants in on-site mesocosms supports a meadow-derived experimental case. The four-week drought increased EOC concentration and tracer incorporation into EOC while reducing tracer in fumigation-extractable microbial biomass. Total biomass C did not significantly decrease. Randomized block placement and visually selected matched labeling pairs are distinguished; canopy assimilation also changes, so microbial physiology is not isolated. |
| E4 | curation/causal_graphs/; Existing agricultural_soil.yaml and grassland_soil.yaml; selected literature registration receipts | supports | Both existing overlays were read as context. Reuse of the Jia or Karlowsky experiment across habitat classes is explicit and is not independent replication. Original selected source PDFs already have durable shared-library imports, with publication pending according to their earlier exit-2 receipts; no new acquisition or shared-copy claim is made. |

## Limits And Additional Notes

- Same-agent assessment; original experiments do not provide independent replication across all members of either habitat class.
- Selected papers already have durable local originals and prior registration receipts. Pending Drive publication is not successful sharing.
- Chemical-pool changes do not by themselves quantify gross nitrification, molecular mediation or nitrogen loss pathways.
- Meadow mesocosm treatment changes plants and soil together. No exudation rate, total microbial biomass loss or post-rewetting carbon fate is inferred.
- The captured input hashes match historical base f963d548863e3204eebc70f804264c4cd00f32c8; separate bulk/plantation edits do not affect these target inputs.
- Full publication QC and exact target application remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T174305Z-farm-meadow-soil-causal-assessment
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Farm and meadow soils: evidence-scoped nitrogen and carbon responses'
started_at: '2026-12-10T17:35:00.662763Z'
finished_at: '2026-12-10T17:43:05Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and input assessment by the curation agent;
    no independent peer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Both private graph candidates have inspected primary-source support within
  their exact soil, intervention and endpoint scope. No new confirmed maintained-data
  defect is established in this bounded assessment. Graph application and full publication
  QC remain unfinished.
source:
  git_revision: f963d548863e3204eebc70f804264c4cd00f32c8
  state: git_commit
  inputs:
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: 7ee57f3f643c3895024d453120e7c64b8af6bad8cd7d05206a925468b311557f
    role: target
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: 655af022e61bec96dab0b7c33a44795512d5518d298bb5227facbd39bd59dd73
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005749
  path: data/habitats/terrestrial/farm_soil.yaml
  label: farm soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:00005761
  path: data/habitats/terrestrial/meadow_soil.yaml
  label: meadow soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole exact target records, raw source projection and ontology inputs,
    existing related overlays and selected primary experiments.
  selection: The next two graph-free named soil materials in the frozen soil-priority
    cohort.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005749
  - ENVO:00005761
  exclusions:
  - target: Independent ecological verification of all PREGO associations
    reason: Raw projection fidelity was checked; an unusual source association alone
      is not sufficient to replace or delete it.
  - target: Every mechanism in all farm and meadow soils
    reason: Selected experimental cases are not universal class-level causal laws.
checks:
- check_id: C1
  name: Current target structure
  command: just validate-strict data/habitats/terrestrial/farm_soil.yaml data/habitats/terrestrial/meadow_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Both complete current records pass closed-schema validation; structure
    does not certify ecological associations.
- check_id: C2
  name: Private candidate schema and owner validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/farm-meadow-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Two target-specific private overlays with seven edges pass native closed-schema
    and owner checks. They remain unapplied.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: The existing retained-base publication prerequisite remains unresolved
    after automatic rejection; no full-QC or whole-record completion claim is made.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Complete farm_soil.yaml and meadow_soil.yaml; exact PREGO and ontology
    rows; owner traversal
  summary: Both current whole records were read. Farm soil is cropland/rangeland material;
    meadow soil is meadow-associated material. Each retains a soil superclass, exact
    ontology identity and SEEDED status. PREGO reports 461 and 232 TAXON assertions
    respectively; each emitted 25-row taxon projection was read against the raw source.
    These associations are not certified residents or participants in the selected
    experiments. Recursive overlay traversal and rg -uu included hidden and ignored
    inputs and found no existing maintained overlay or prior native review for these
    exact targets.
  accessed_at: '2026-12-10T17:43:05Z'
  support: supports
  snapshot_sha256: 9d0aa8d3cbb2e39bfcd2d8098f6eb6e21baeee13091b2366273824cf8cd046ea
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.01891.x
  locator: Jia and Conrad 2009, original publisher PDF Experimental procedures pp.1666-1667
    and Figure 1A/B p.1660; Valency PMID19236445 identity cross-check
  summary: Maize/wheat/barley plot rotation establishes explicit farm-soil scope.
    The selected 40-50 cm NH4HCO3-fed, 100 Pa acetylene contrast supports smaller
    nitrate and larger ammonium extractable pools after 28 days. Original images verify
    microgram units and significant endpoint contrasts. Triplicate incubation chemistry
    is distinct from pooled molecular assays; no gene-copy-based taxon dominance or
    gross rate is inferred.
  accessed_at: '2026-12-10T17:43:05Z'
  support: supports
  snapshot_sha256: 79628c0ce084873adba0c7125c89b20c3c96b52d9680930df782e98688135a58
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2018.01593
  locator: Karlowsky et al. 2018 original Methods, peak-drought Results, Table 3 p.9
    and Figure 2A/B p.10; PMC6234839 metadata
  summary: Sieved meadow subsoil with transplanted plants in on-site mesocosms supports
    a meadow-derived experimental case. The four-week drought increased EOC concentration
    and tracer incorporation into EOC while reducing tracer in fumigation-extractable
    microbial biomass. Total biomass C did not significantly decrease. Randomized
    block placement and visually selected matched labeling pairs are distinguished;
    canopy assimilation also changes, so microbial physiology is not isolated.
  accessed_at: '2026-12-10T17:43:05Z'
  support: supports
  snapshot_sha256: 75db62bab7b9078c5440f5c41586ec527740f18127cdbc35b4dc98cb3a4d4b25
- evidence_id: E4
  kind: authority
  reference: curation/causal_graphs/
  locator: Existing agricultural_soil.yaml and grassland_soil.yaml; selected literature
    registration receipts
  summary: Both existing overlays were read as context. Reuse of the Jia or Karlowsky
    experiment across habitat classes is explicit and is not independent replication.
    Original selected source PDFs already have durable shared-library imports, with
    publication pending according to their earlier exit-2 receipts; no new acquisition
    or shared-copy claim is made.
  accessed_at: '2026-12-10T17:43:05Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil identity and source scope
  outcome: supported
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  evidence_ids:
  - E1
  summary: Preserve exact material identities, strictly broader soil parents, source
    units and native statuses.
- assessment_id: A2
  area: graph
  topic: Farm-soil acetylene contrast
  outcome: supported
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E2
  summary: The proposed three-edge graph retains a cropped subsurface soil incubation
    and two chemical pools. It does not infer an isolated enzyme, taxon contribution
    or gross nitrogen flux.
- assessment_id: A3
  area: graph
  topic: Meadow-derived planted drought mesocosms
  outcome: supported
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E3
  summary: The proposed four-edge graph treats carbon concentration and tracer endpoints
    as parallel treatment responses. It retains constructed-compartment, pair-selection,
    canopy-assimilation and recovery-cohort limits.
- assessment_id: A4
  area: completeness
  topic: Pending application and publication
  outcome: unknown
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  evidence_ids:
  - E1
  - E4
  summary: No maintained overlay has been added yet. Shared experiment reuse is explicit,
    library publication is pending and required full QC remains unavailable.
findings: []
actions:
- action_id: R1
  finding_ids: []
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  description: Apply the two inspected target-specific candidates through native overlays,
    append history and regenerate with forced canaries.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Prospective mechanism overlay
  acceptance_checks:
  - Preserve exact experimental material, intervention, operational endpoint and replication
    limits.
  - Inspect both complete forced canaries and confirm only causal_graphs and curation_history
    change.
  - Validate all overlays, native history, exact corpus reproduction, evidence, ontology
    correspondence and rendered site.
  - Retain pending publication prerequisites and do not certify source-projected taxa
    through graph addition.
limitations:
- Same-agent assessment; original experiments do not provide independent replication
  across all members of either habitat class.
- Selected papers already have durable local originals and prior registration receipts.
  Pending Drive publication is not successful sharing.
- Chemical-pool changes do not by themselves quantify gross nitrification, molecular
  mediation or nitrogen loss pathways.
- Meadow mesocosm treatment changes plants and soil together. No exudation rate, total
  microbial biomass loss or post-rewetting carbon fate is inferred.
- The captured input hashes match historical base f963d548863e3204eebc70f804264c4cd00f32c8;
  separate bulk/plantation edits do not affect these target inputs.
- Full publication QC and exact target application remain pending.
```
