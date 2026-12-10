# Farm and meadow soils: applied nitrogen-pool and carbon-tracer graphs

- Review: 20261210T175129Z-farm-meadow-applied-graph-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T17:44:18Z
- Finished UTC: 2026-12-10T17:51:29Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both applied experimental graphs have inspected primary-source support within their specified soil and endpoint scope. All seven edges and both generated projections are verified. Full publication QC remains unavailable; no corpus-wide or taxon-residency completion is declared.

## Scope And Provenance

Both applied graphs and complete regenerated target records, with source assertions and identities preserved.

Selection: Exact two-record application of the farm and meadow candidates assessed in the preceding review.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base 265988241fb04c735bde15a8cf1c3dae206765d6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native affected checks and complete generation | passed | True | ENVO:00005749, ENVO:00005761 | Two forced canaries, strict validation, exact 3210-record reproduction, all 158 overlays/171 graphs, 1032 history records, ontology correspondence, unchanged evidence exceptions, 36 affected tests, lint, curation floor, complete semantic bundle and native generated-site check passed. Evidence-note support comes from inspected sources; the seven new items have no quote to validate. |
| Complete publication quality gate | unavailable | True | ENVO:00005749, ENVO:00005761 | The previously rejected retained-base publication prerequisite remains unresolved. Full QC was not rerun or claimed passed; unchanged raw-data and other broad phases were not needlessly repeated. |
| affected-tests | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 753e3efc9b3056738c145047ebd543a450bdbc3cf9ec442e7a56260386ec1ee3. |
| history-final | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 6fc03dde8c796ec4a0048e395976726426c7b250ebfaa0728f64b491d4cedb6f. |
| overlays-final | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 12e29557bd20328e449a731c81998bc8668bbffaeffff5573548e32e3c88bf5a. |
| lint | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 ef2f5062c1a0356e16f257dbe992e1f451acbbb745e625ca702c03c1ba5e9df7. |
| evidence | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 e51a0417c70569cca625b528bc0b95ac9d2cf050fc722e29803c4b589dc2f188. |
| generated-site | passed | True | ENVO:00005749, ENVO:00005761 | Terminal exit 0 verified; local command log SHA256 afdaa7b42fea50beaf7ae779d38b3fc305fce487432a50c65b494d40de4f2b1d. |

## Scientific And Domain Assessments

### Farm-soil acetylene incubation

graph: supported. Targets: ENVO:00005749.

The graph retains a cropped subsurface-soil incubation, the complete acetylene exposure and two KCl-extractable nitrogen-pool responses. It does not infer an enzyme mediator, taxon contribution, gross nitrogen rate or loss route.

### Meadow-derived drought mesocosms

graph: supported. Targets: ENVO:00005761.

The graph preserves constructed planted-mesocosm scope, matched-pair selection and three parallel concentration/tracer endpoints. It does not infer exudation rate, total microbial biomass decline, isolated microbial physiology or post-rewetting carbon fate.

### Scientific and publication boundaries

completeness: unknown. Targets: ENVO:00005749, ENVO:00005761.

Selected experimental claims are supported; full publication QC, independent ecological taxon validation and exhaustive mechanism coverage remain incomplete.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Both complete target records and maintained overlays, including all seven edges and generated history | supports | Read actual forced canaries and their complete overlays. The same bytes persisted through full regeneration; only causal_graphs and curation_history changed. The 461/232 TAXON attestations, 50 ranked source associations, EXACT/SEEDED statuses, native definitions and soil parents are preserved. |
| E2 | https://doi.org/10.1111/j.1462-2920.2009.01891.x; Jia and Conrad 2009, original publisher PDF Experimental procedures pp.1666-1667 and Figure 1A/B p.1660; Valency PMID19236445 identity cross-check | supports | Maize/wheat/barley plot rotation establishes explicit farm-soil scope. The selected 40-50 cm NH4HCO3-fed, 100 Pa acetylene contrast supports smaller nitrate and larger ammonium extractable pools after 28 days. Original images verify microgram units and significant endpoint contrasts. Triplicate incubation chemistry is distinct from pooled molecular assays; no gene-copy-based taxon dominance or gross rate is inferred. |
| E3 | https://doi.org/10.3389/fpls.2018.01593; Karlowsky et al. 2018 original Methods, peak-drought Results, Table 3 p.9 and Figure 2A/B p.10; PMC6234839 metadata | supports | Sieved meadow subsoil with transplanted plants in on-site mesocosms supports a meadow-derived experimental case. The four-week drought increased EOC concentration and tracer incorporation into EOC while reducing tracer in fumigation-extractable microbial biomass. Total biomass C did not significantly decrease. Randomized block placement and visually selected matched labeling pairs are distinguished; canopy assimilation also changes, so microbial physiology is not isolated. |

## Limits And Additional Notes

- Same-agent scientific assessment of selected experimental claims, not independent peer review.
- The Jia and Karlowsky experiments also appear in related habitat records; reuse is explicit and does not constitute independent replication.
- Original source PDFs have durable shared-library imports with publication pending according to individual receipts; no blanket shared-copy claim is made.
- The 50 PREGO associations and native SEEDED statuses are preserved. Source-projection fidelity is not independent certification of taxon residency or causal participation.
- Working-tree hashes attest exact applied bytes before this bundle is committed. Full publication QC remains unavailable under the existing retained-base publication prerequisite.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T175129Z-farm-meadow-applied-graph-assessment
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Farm and meadow soils: applied nitrogen-pool and carbon-tracer graphs'
started_at: '2026-12-10T17:44:18Z'
finished_at: '2026-12-10T17:51:29Z'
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
summary: Both applied experimental graphs have inspected primary-source support within
  their specified soil and endpoint scope. All seven edges and both generated projections
  are verified. Full publication QC remains unavailable; no corpus-wide or taxon-residency
  completion is declared.
source:
  git_revision: 265988241fb04c735bde15a8cf1c3dae206765d6
  state: working_tree
  inputs:
  - path: curation/causal_graphs/farm_soil.yaml
    sha256: 61c54831b680e3b1df1ab7babf024f7730c30d0f34bfd2b06e4206c2143cfd92
    role: context
  - path: curation/causal_graphs/meadow_soil.yaml
    sha256: 51302430275aa8e2c38115aa250338ddf8bd4569425ba61af487e8b24388f287
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: f6a6239efa00e2d2b2dde37f56fea9a3ef7f4cc8c70439a6b290619087bbe23a
    role: target
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: 8c5818d13b120560e5c1418ee5a363f3a45f1ac87e19438ed53c84d464714c2f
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
    role: Maintained mechanism overlay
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
    role: Maintained mechanism overlay
scope:
  description: Both applied graphs and complete regenerated target records, with source
    assertions and identities preserved.
  selection: Exact two-record application of the farm and meadow candidates assessed
    in the preceding review.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005749
  - ENVO:00005761
  exclusions:
  - target: Every ecological mechanism and independent field-site replication
    reason: The graphs describe the selected intervention contrasts; one study per
      graph does not establish universal behavior.
checks:
- check_id: C1
  name: Native affected checks and complete generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Two forced canaries, strict validation, exact 3210-record reproduction,
    all 158 overlays/171 graphs, 1032 history records, ontology correspondence, unchanged
    evidence exceptions, 36 affected tests, lint, curation floor, complete semantic
    bundle and native generated-site check passed. Evidence-note support comes from
    inspected sources; the seven new items have no quote to validate.
- check_id: C2
  name: Complete publication quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: The previously rejected retained-base publication prerequisite remains
    unresolved. Full QC was not rerun or claimed passed; unchanged raw-data and other
    broad phases were not needlessly repeated.
- check_id: C3
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 753e3efc9b3056738c145047ebd543a450bdbc3cf9ec442e7a56260386ec1ee3.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 6fc03dde8c796ec4a0048e395976726426c7b250ebfaa0728f64b491d4cedb6f.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 12e29557bd20328e449a731c81998bc8668bbffaeffff5573548e32e3c88bf5a.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 ef2f5062c1a0356e16f257dbe992e1f451acbbb745e625ca702c03c1ba5e9df7.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/farm-meadow-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 e51a0417c70569cca625b528bc0b95ac9d2cf050fc722e29803c4b589dc2f188.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  summary: Terminal exit 0 verified; local command log SHA256 afdaa7b42fea50beaf7ae779d38b3fc305fce487432a50c65b494d40de4f2b1d.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Both complete target records and maintained overlays, including all seven
    edges and generated history
  summary: Read actual forced canaries and their complete overlays. The same bytes
    persisted through full regeneration; only causal_graphs and curation_history changed.
    The 461/232 TAXON attestations, 50 ranked source associations, EXACT/SEEDED statuses,
    native definitions and soil parents are preserved.
  accessed_at: '2026-12-10T17:51:29Z'
  support: supports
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
assessments:
- assessment_id: A1
  area: graph
  topic: Farm-soil acetylene incubation
  outcome: supported
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  summary: The graph retains a cropped subsurface-soil incubation, the complete acetylene
    exposure and two KCl-extractable nitrogen-pool responses. It does not infer an
    enzyme mediator, taxon contribution, gross nitrogen rate or loss route.
- assessment_id: A2
  area: graph
  topic: Meadow-derived drought mesocosms
  outcome: supported
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E1
  - E3
  summary: The graph preserves constructed planted-mesocosm scope, matched-pair selection
    and three parallel concentration/tracer endpoints. It does not infer exudation
    rate, total microbial biomass decline, isolated microbial physiology or post-rewetting
    carbon fate.
- assessment_id: A3
  area: completeness
  topic: Scientific and publication boundaries
  outcome: unknown
  target_ids:
  - ENVO:00005749
  - ENVO:00005761
  evidence_ids:
  - E1
  summary: Selected experimental claims are supported; full publication QC, independent
    ecological taxon validation and exhaustive mechanism coverage remain incomplete.
findings: []
actions: []
limitations:
- Same-agent scientific assessment of selected experimental claims, not independent
  peer review.
- The Jia and Karlowsky experiments also appear in related habitat records; reuse
  is explicit and does not constitute independent replication.
- Original source PDFs have durable shared-library imports with publication pending
  according to individual receipts; no blanket shared-copy claim is made.
- The 50 PREGO associations and native SEEDED statuses are preserved. Source-projection
  fidelity is not independent certification of taxon residency or causal participation.
- Working-tree hashes attest exact applied bytes before this bundle is committed.
  Full publication QC remains unavailable under the existing retained-base publication
  prerequisite.
```
