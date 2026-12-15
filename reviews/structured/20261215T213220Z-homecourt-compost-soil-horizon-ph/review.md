# Two-year pH changes in compost-derived surface soil at Homécourt

- Review: 20261215T213220Z-homecourt-compost-soil-horizon-ph
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:30:33.671473Z
- Finished UTC: 2026-12-15T21:32:20.274987Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Homécourt, the upper horizons of two field plots were constructed from green-waste compost. Between May 2004 and May 2006, surface-horizon pH fell from 8.6 to 8.1 in one profile and to 8.0 in the other. The measurements document the chemical change in each profile under field conditions.

## Scope And Provenance

The field-measured pH of the soil formed in the two upper compost horizons.

Selection: Green-waste compost was the parent material of each selected surface horizon. The experiment describes its source and measures the resulting soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:00005747 | The existing record passed closed-schema validation. |
| Candidate overlay | passed | True | ENVO:00005747 | The proposed two-graph overlay passed validation. |
| Projected record | passed | True | ENVO:00005747 | The projected record passed strict validation. |
| Whole-corpus projection | passed | True | ENVO:00005747 | The native generator changed only compost soil among 3,218 records. Every assigned path and the earlier graph were preserved. |

## Scientific And Domain Assessments

### Material in the field profiles

identity: supported. Targets: ENVO:00005747.

Only the compost-derived surface horizon in each plot meets this record’s material definition. The underlying engineered materials supply context. The site adds no observations to the PREGO taxon count.

### Direct soil chemistry during field development

graph: supported. Targets: ENVO:00005747.

The measured pH values came from the soil horizon in two profile designs. The three subsamples per horizon formed one composite. Repeated dates follow individual profiles.

### Independent scientific studies

completeness: supported. Targets: ENVO:00005747.

The field study adds direct measurements of the soil. The previously curated laboratory provenance and preparation assay remain a separate graph.

## Findings

### F1: The direct pH observations on compost-derived soil are missing

minor / open / confirmed; issue key: envo-00005747-homecourt-compost-horizon-ph.

The native graph concerns an isolate preparation. Séré and colleagues sampled the soil itself from surface horizons built with green-waste compost and measured a change in each profile over two years.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed field pH changes as a second graph for compost soil.

- Reproduce the 6- and 30-month surface-horizon values and the one-plot sampling design.
- Check that the native forced canary matches the proposed record plus the new event and preserves the earlier graph and events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; ENVO identity, PREGO attestation, prior isolate-assay graph and history | supports | The native material is soil derived from compost. PREGO contributes 105 taxon assertions. The existing graph reports laboratory observations made on an isolate preparation. |
| E2 | reviews/structured/20261210T200801Z-potting-extract-applied-graph-compost-gap/review.yaml; Previous compost-soil and potting-medium distinction | supports | The commercial potting extract was associated with a potting mixture. Its composition did not demonstrate that the assayed sample was compost-derived soil. |
| E3 | https://doi.org/10.1007/s11368-010-0206-6; Methods §§2.1–2.3, pp. 1247–1248, and Fig. 1 | supports | The surface soil horizon in each constructed field profile formed from a 10 cm layer of green-waste compost. The rest of the profile had a different composition. Annual May pits supplied three subsamples per horizon for a composite analysis. |
| E4 | https://doi.org/10.1007/s11368-010-0206-6; Results §3.4 and Fig. 4a–b, p. 1251, left axes in the uppermost horizon | supports | The observed pH in profile T fell from 8.6 to 8.1 between the six- and thirty-month campaigns. In profile P pH fell from 8.6 to 8.0 over that interval. Both profiles remained alkaline. |
| E5 | https://docnum.univ-lorraine.fr/public/INPL/2007_SERE_G.pdf; Séré (2007), dissertation field pH observations for the Homécourt lysimetric plots, text with Figs. 57–59 | supports | The dissertation records the 2004 and 2006 campaign dates and measured surface pH for this work. The thesis and journal article describe the same research program. |
| E6 | reviews/structured/20261211T194027Z-compost-soil-isolate-biofilm-assay/review.yaml; Earlier review of the Pan preparation, source and assay scope | supports | The existing graph has its own biological endpoints and source provenance. The field chemical observations form a separate study. |

## Limits And Additional Notes

- One 10 × 10 m plot represented each design. The profiles differed below the surface horizons, and plant cover changed during the study. Individual drivers and between-design effects cannot be isolated.
- Soil pH was measured in water using composited horizon samples. The study provides no horizon-specific inferential test for the two pH changes.
- The native 105 PREGO taxon assertions are independent of the Homécourt field material. The present work does not reopen the previous potting-medium or isolate study assessments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T213220Z-homecourt-compost-soil-horizon-ph
kind: record
repository: CultureBotAI/HabitatMech
title: Two-year pH changes in compost-derived surface soil at Homécourt
started_at: '2026-12-15T21:30:33.671473Z'
finished_at: '2026-12-15T21:32:20.274987Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original scientific article, visually inspected
    the publisher figure and checked the original author dissertation. A second reader
    independently checked the material, study design, dates and pH results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Homécourt, the upper horizons of two field plots were constructed from
  green-waste compost. Between May 2004 and May 2006, surface-horizon pH fell from
  8.6 to 8.1 in one profile and to 8.0 in the other. The measurements document the
  chemical change in each profile under field conditions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/compost_soil.yaml
    sha256: 0f578373a5d00841ae038ccf1cd1d96a0ed6ca68d5ae301eacb4eae9da439251
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: afbf38cb2c3887f657b6f3e22ae9b3f5afe7247e99f1033749852534f62111b1
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: reviews/structured/20261210T200801Z-potting-extract-applied-graph-compost-gap/review.yaml
    sha256: 537c5d6f6dbb84c94deac0b0bb4fe9b01e6f1c158ca7b77cf3ec790d3f79ac44
    role: context
  - path: reviews/structured/20261211T194027Z-compost-soil-isolate-biofilm-assay/review.yaml
    sha256: d6e06717d608d9ab003b2b0919042157c0b1ef329db48ec5615db0dfcb678e90
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005747
  label: compost soil
  path: data/habitats/terrestrial/compost_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Maintained causal overlay for compost soil
scope:
  description: The field-measured pH of the soil formed in the two upper compost horizons.
  selection: Green-waste compost was the parent material of each selected surface
    horizon. The experiment describes its source and measures the resulting soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml
  locator: ENVO identity, PREGO attestation, prior isolate-assay graph and history
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The native material is soil derived from compost. PREGO contributes 105
    taxon assertions. The existing graph reports laboratory observations made on an
    isolate preparation.
  snapshot_sha256: afbf38cb2c3887f657b6f3e22ae9b3f5afe7247e99f1033749852534f62111b1
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261210T200801Z-potting-extract-applied-graph-compost-gap/review.yaml
  locator: Previous compost-soil and potting-medium distinction
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The commercial potting extract was associated with a potting mixture. Its
    composition did not demonstrate that the assayed sample was compost-derived soil.
  snapshot_sha256: 537c5d6f6dbb84c94deac0b0bb4fe9b01e6f1c158ca7b77cf3ec790d3f79ac44
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11368-010-0206-6
  locator: Methods §§2.1–2.3, pp. 1247–1248, and Fig. 1
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The surface soil horizon in each constructed field profile formed from
    a 10 cm layer of green-waste compost. The rest of the profile had a different
    composition. Annual May pits supplied three subsamples per horizon for a composite
    analysis.
  snapshot_sha256: f5183f1d980e6f60ce524c757073cc6f06bcc608e7e3fe691e00128f58133326
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11368-010-0206-6
  locator: Results §3.4 and Fig. 4a–b, p. 1251, left axes in the uppermost horizon
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The observed pH in profile T fell from 8.6 to 8.1 between the six- and
    thirty-month campaigns. In profile P pH fell from 8.6 to 8.0 over that interval.
    Both profiles remained alkaline.
  snapshot_sha256: d9636d5176ffa4aee0a121801b929086f1f09a42a60898264579db00e816926e
- evidence_id: E5
  kind: primary_source
  reference: https://docnum.univ-lorraine.fr/public/INPL/2007_SERE_G.pdf
  locator: Séré (2007), dissertation field pH observations for the Homécourt lysimetric
    plots, text with Figs. 57–59
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The dissertation records the 2004 and 2006 campaign dates and measured
    surface pH for this work. The thesis and journal article describe the same research
    program.
  snapshot_sha256: 6a1383df6f29bdd0f3d9db5ff2040c98eb39c2467cd8e104e008a3afa0ef6979
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261211T194027Z-compost-soil-isolate-biofilm-assay/review.yaml
  locator: Earlier review of the Pan preparation, source and assay scope
  accessed_at: '2026-12-15T21:32:20.274987Z'
  support: supports
  summary: The existing graph has its own biological endpoints and source provenance.
    The field chemical observations form a separate study.
  snapshot_sha256: d6e06717d608d9ab003b2b0919042157c0b1ef329db48ec5615db0dfcb678e90
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/compost_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The existing record passed closed-schema validation.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/homecourt/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The proposed two-graph overlay passed validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/homecourt/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The projected record passed strict validation.
- check_id: C4
  name: Whole-corpus projection
  command: python .temp/homecourt/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native generator changed only compost soil among 3,218 records. Every
    assigned path and the earlier graph were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Material in the field profiles
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Only the compost-derived surface horizon in each plot meets this record’s
    material definition. The underlying engineered materials supply context. The site
    adds no observations to the PREGO taxon count.
- assessment_id: A2
  area: graph
  topic: Direct soil chemistry during field development
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The measured pH values came from the soil horizon in two profile designs.
    The three subsamples per horizon formed one composite. Repeated dates follow individual
    profiles.
- assessment_id: A3
  area: completeness
  topic: Independent scientific studies
  outcome: supported
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E4
  - E6
  summary: The field study adds direct measurements of the soil. The previously curated
    laboratory provenance and preparation assay remain a separate graph.
findings:
- finding_id: F1
  issue_key: envo-00005747-homecourt-compost-horizon-ph
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The direct pH observations on compost-derived soil are missing
  description: The native graph concerns an isolate preparation. Séré and colleagues
    sampled the soil itself from surface horizons built with green-waste compost and
    measured a change in each profile over two years.
  target_ids:
  - ENVO:00005747
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Maintained causal overlay for compost soil
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add the observed field pH changes as a second graph for compost soil.
  target_ids:
  - ENVO:00005747
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Maintained causal overlay for compost soil
  acceptance_checks:
  - Reproduce the 6- and 30-month surface-horizon values and the one-plot sampling
    design.
  - Check that the native forced canary matches the proposed record plus the new event
    and preserves the earlier graph and events.
limitations:
- One 10 × 10 m plot represented each design. The profiles differed below the surface
  horizons, and plant cover changed during the study. Individual drivers and between-design
  effects cannot be isolated.
- Soil pH was measured in water using composited horizon samples. The study provides
  no horizon-specific inferential test for the two pH changes.
- The native 105 PREGO taxon assertions are independent of the Homécourt field material.
  The present work does not reopen the previous potting-medium or isolate study assessments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T194027Z-compost-soil-isolate-biofilm-assay
  relationship: Reviewed the earlier compost-soil isolate and its laboratory assay.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T200801Z-potting-extract-applied-graph-compost-gap
  relationship: Established the separate scope of the potting-extract experiment.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Post-application review covering the existing soil graph.
```
