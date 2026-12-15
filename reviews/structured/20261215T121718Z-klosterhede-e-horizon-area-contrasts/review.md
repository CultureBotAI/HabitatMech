# Klosterhede E-horizon contrasts in the mineral-horizon and temperate-forest records

- Review: 20261215T121718Z-klosterhede-e-horizon-area-contrasts
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:17:12.162726Z
- Finished UTC: 2026-12-15T12:17:18.077787Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Encode both measured E-horizon differences as associations with the single nitrogen-treated area. The original area allocation confounds treatment with area identity. Preserve the field intervention and reported within-horizon comparisons for the relative fungal PLFA fraction and potential acid-phosphatase activity.

## Scope And Provenance

Field allocation and both measured predicates in the two records that reuse the same Klosterhede E-horizon observations.

Selection: Both maintained overlays that encode these E-horizon assay means.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600011 | data/habitats/terrestrial/mineral_horizon.yaml | generated | mineral horizon |
| habitatmech:GOLD.41da7f710b | data/habitats/terrestrial/e_horizon_subsurface.yaml | generated | temperate forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| mineral_horizon baseline-schema | passed | True | ENVO:03600011 | Validated the named file. |
| mineral_horizon baseline-overlay | passed | True | ENVO:03600011 | Validated the named file. |
| mineral_horizon candidate | passed | True | ENVO:03600011 | Validated the named file. |
| e_horizon_subsurface baseline-schema | passed | True | habitatmech:GOLD.41da7f710b | Validated the named file. |
| e_horizon_subsurface baseline-overlay | passed | True | habitatmech:GOLD.41da7f710b | Validated the named file. |
| e_horizon_subsurface candidate | passed | True | habitatmech:GOLD.41da7f710b | Validated the named file. |
| Native projection and strict record checks | passed | True | ENVO:03600011, habitatmech:GOLD.41da7f710b | Compared all 3,218 concepts and assigned paths. Only the two selected records differ. Each projected record passes strict validation and its differences are confined to the reviewed graph. |

## Scientific And Domain Assessments

### Original area allocation and later sampling

graph: concern. Targets: ENVO:03600011, habitatmech:GOLD.41da7f710b.

Both owners encode the same Klosterhede experiment. Pooled cores, paired subplots and the mixed model characterize within-site variation. The original treatment was assigned to a single area, so the observed differences could also reflect differences between the areas. The directional causal predicates exceed this design.

### Matched E-horizon biochemical measurements

evidence: supported. Targets: ENVO:03600011, habitatmech:GOLD.41da7f710b.

Both reported contrasts identify the selected horizon and their own measured scale. The lipid marker is a share of total PLFA. Potential phosphatase activity is a buffered assay endpoint.

### Earlier findings and reuse of the experimental data

evidence: supported. Targets: ENVO:03600011, habitatmech:GOLD.41da7f710b.

A gitignore-independent scan covered 2,795 canonical review YAMLs. The soil-material parent, forest-context parent and unrelated-citation families retain their resolved heads. The site, observations and article are shared across the two owners.

## Findings

### F1: Directional predicates assign the original field-area contrast to nitrogen

major / open / confirmed; issue key: klosterhede-e-horizon-single-treatment-area-attribution.

Both owners encode the same Klosterhede experiment. Pooled cores, paired subplots and the mixed model characterize within-site variation. The original treatment was assigned to a single area, so the observed differences could also reflect differences between the areas. The directional causal predicates exceed this design.

## Recommended Actions And Acceptance Checks

### ACT1

Use is_associated_with_lower for the fungal PLFA fraction and is_associated_with_higher for potential acid-phosphatase activity in both overlays. Name the field-area limitation alongside each assay result.

- Preserve each habitat, graph, node and edge identifier, both direction-specific assays, the context edges and existing FIELD_STUDY and SUPPORT evidence.
- Verify the complete generated canaries differ only in the two reviewed predicates, their notes and the new native revision event per owner. Validate overlays, records and histories.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.3389/ffgc.2019.00073; Methods, Sites and Experimental Design, Soil Sampling and Analysis, and Statistics | supports | One 15 × 15 m area received nitrogen. Two flanking control areas received ambient precipitation. The authors divided the treated and combined control areas into four plots each, paired plots by proximity, and sampled three locations per plot. Four mineral cores made one horizon-specific composite per location. The mixed model included block and replicate within block and treatment. Original area allocation still supplies only one nitrogen-treated area. |
| E2 | https://doi.org/10.3389/ffgc.2019.00073; Table 4, Klosterhede E horizon, Fungi column, and Results on community composition | supports | The fungal marker averaged 9.6 mol% of total PLFA in control soil and 7.4 mol% in nitrogen-treated soil. The authors report about 24% lower relative abundance and a within-horizon post-hoc P = 0.01. Both groups had twelve composites. |
| E3 | https://doi.org/10.3389/ffgc.2019.00073; Table 6, Klosterhede E horizon, AP column and table footnote, and Methods on potential enzyme activities | supports | Potential acid-phosphatase activity averaged 0.38 in the controls and 0.78 µmol per gram soil per hour in treated soil. The bold entries denote within-horizon post-hoc P &lt; 0.05. Both groups contributed twelve composites to the buffered assay. |
| E4 | curation/causal_graphs/mineral_horizon.yaml; mineral_horizon_forstner2019_assay_responses / mineral_horizon_forstner2019_marker_decrease, mineral_horizon_forstner2019_phosphatase_increase | supports | The graph describes one original treated area but currently assigns direct decrease and increase predicates to the two assay contrasts. |
| E5 | curation/causal_graphs/e_horizon_subsurface.yaml; temperate_e_forstner2019_assay_responses / temperate_e_forstner2019_marker_decrease, temperate_e_forstner2019_phosphatase_increase | supports | The graph describes one original treated area but currently assigns direct decrease and increase predicates to the two assay contrasts. |
| E6 | reviews/structured/20261211T033309Z-temperate-ec-horizons-assay-audit/review.yaml; Findings and scientific assessments of the relevant soil horizon | context_only | This review assessed the field assay and its context. Recorded finding occurrences: F1 temperate-ec-context-forest-parents (open), F2 temperate-ec-unrelated-citation-pair (open), F3 temperate-c-overrestrictive-definition (open). |
| E7 | reviews/structured/20261211T035452Z-temperate-ec-horizons-applied-assays/review.yaml; Findings and scientific assessments of the relevant soil horizon | context_only | This review assessed the field assay and its context. Recorded finding occurrences: F1 temperate-ec-context-forest-parents (resolved), F2 temperate-ec-unrelated-citation-pair (resolved), F3 temperate-c-overrestrictive-definition (resolved). |
| E8 | reviews/structured/20261211T044006Z-generic-horizons-mechanisms-audit/review.yaml; Findings and scientific assessments of the relevant soil horizon | context_only | This review assessed the field assay and its context. Recorded finding occurrences: F1 generic-horizons-soil-material-parent (open). |
| E9 | reviews/structured/20261211T045839Z-generic-horizons-applied-experiments/review.yaml; Findings and scientific assessments of the relevant soil horizon | context_only | This review assessed the field assay and its context. Recorded finding occurrences: F1 generic-horizons-soil-material-parent (resolved). |

## Limits And Additional Notes

- Inference is limited to these E-horizon material samples at Klosterhede. The study did not separately identify an area-independent nitrogen effect.
- The assay endpoints do not quantify absolute fungal biomass, field phosphorus supply or the contribution of particular organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T121718Z-klosterhede-e-horizon-area-contrasts
kind: batch
repository: CultureBotAI/HabitatMech
title: Klosterhede E-horizon contrasts in the mineral-horizon and temperate-forest
  records
started_at: '2026-12-15T12:17:12.162726Z'
finished_at: '2026-12-15T12:17:18.077787Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator re-read the publisher’s Methods and original table
    cells, then compared their design to the two maintained graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/e_horizon_subsurface.yaml
    sha256: 71f79a8c5dacceb9a272be60710465775a41612e55a4bdffb4b1ed88bb35cbc2
    role: context
  - path: curation/causal_graphs/mineral_horizon.yaml
    sha256: b2069df26143998fa1cc864ee3583c1388a91b2dcd632babdd5acf0ea0625461
    role: context
  - path: data/habitats/terrestrial/e_horizon_subsurface.yaml
    sha256: fe47e1ccba0c2bb3d0eb91e8bd9a35f403eb4c139c1b95f5477436505c935afe
    role: target
  - path: data/habitats/terrestrial/mineral_horizon.yaml
    sha256: bcf461ba61066c636ccd3373328cf57e5b1ed4cc4abec4c21e3b048f5f234551
    role: target
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T033309Z-temperate-ec-horizons-assay-audit/review.yaml
    sha256: 127f405d6fe36233427ee93cdc684fc3e85293d3b8891b81bfc8c689c066450b
    role: context
  - path: reviews/structured/20261211T035452Z-temperate-ec-horizons-applied-assays/review.yaml
    sha256: 8d29c8321214e1016daaaeaf67320bc8ee2f5532cc5e169cc68d87c84b48fd7e
    role: context
  - path: reviews/structured/20261211T044006Z-generic-horizons-mechanisms-audit/review.yaml
    sha256: c8e9b1493e1054df70d700740016a83c3c92e6dbed90dd334957c90627676318
    role: context
  - path: reviews/structured/20261211T045839Z-generic-horizons-applied-experiments/review.yaml
    sha256: 7647e02763d451a7dbe778caf8997fe3f04d6df6d896ee5c1bebaffcb3234060
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03600011
  path: data/habitats/terrestrial/mineral_horizon.yaml
  label: mineral horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
- target_id: habitatmech:GOLD.41da7f710b
  path: data/habitats/terrestrial/e_horizon_subsurface.yaml
  label: temperate forest soil E horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
summary: Encode both measured E-horizon differences as associations with the single
  nitrogen-treated area. The original area allocation confounds treatment with area
  identity. Preserve the field intervention and reported within-horizon comparisons
  for the relative fungal PLFA fraction and potential acid-phosphatase activity.
scope:
  description: Field allocation and both measured predicates in the two records that
    reuse the same Klosterhede E-horizon observations.
  selection: Both maintained overlays that encode these E-horizon assay means.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
checks:
- check_id: C1
  name: mineral_horizon baseline-schema
  command: just validate data/habitats/terrestrial/mineral_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: Validated the named file.
- check_id: C2
  name: mineral_horizon baseline-overlay
  command: just validate-causal curation/causal_graphs/mineral_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: Validated the named file.
- check_id: C3
  name: mineral_horizon candidate
  command: just validate-causal .temp/klosterhede/mineral_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: Validated the named file.
- check_id: C4
  name: e_horizon_subsurface baseline-schema
  command: just validate data/habitats/terrestrial/e_horizon_subsurface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41da7f710b
  summary: Validated the named file.
- check_id: C5
  name: e_horizon_subsurface baseline-overlay
  command: just validate-causal curation/causal_graphs/e_horizon_subsurface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41da7f710b
  summary: Validated the named file.
- check_id: C6
  name: e_horizon_subsurface candidate
  command: just validate-causal .temp/klosterhede/e_horizon_subsurface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41da7f710b
  summary: Validated the named file.
- check_id: C7
  name: Native projection and strict record checks
  command: python .temp/klosterhede/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  summary: Compared all 3,218 concepts and assigned paths. Only the two selected records
    differ. Each projected record passes strict validation and its differences are
    confined to the reviewed graph.
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2019.00073
  locator: Methods, Sites and Experimental Design, Soil Sampling and Analysis, and
    Statistics
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: supports
  snapshot_sha256: 7c1eb9ed0df7eba2311799beac921d2bc7d5933caa7558ad4aeb206d3ece2441
  summary: One 15 × 15 m area received nitrogen. Two flanking control areas received
    ambient precipitation. The authors divided the treated and combined control areas
    into four plots each, paired plots by proximity, and sampled three locations per
    plot. Four mineral cores made one horizon-specific composite per location. The
    mixed model included block and replicate within block and treatment. Original
    area allocation still supplies only one nitrogen-treated area.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2019.00073
  locator: Table 4, Klosterhede E horizon, Fungi column, and Results on community
    composition
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: supports
  snapshot_sha256: 7c1eb9ed0df7eba2311799beac921d2bc7d5933caa7558ad4aeb206d3ece2441
  summary: The fungal marker averaged 9.6 mol% of total PLFA in control soil and 7.4
    mol% in nitrogen-treated soil. The authors report about 24% lower relative abundance
    and a within-horizon post-hoc P = 0.01. Both groups had twelve composites.
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/ffgc.2019.00073
  locator: Table 6, Klosterhede E horizon, AP column and table footnote, and Methods
    on potential enzyme activities
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: supports
  snapshot_sha256: 7c1eb9ed0df7eba2311799beac921d2bc7d5933caa7558ad4aeb206d3ece2441
  summary: Potential acid-phosphatase activity averaged 0.38 in the controls and 0.78
    µmol per gram soil per hour in treated soil. The bold entries denote within-horizon
    post-hoc P < 0.05. Both groups contributed twelve composites to the buffered assay.
- evidence_id: E4
  kind: record_content
  reference: curation/causal_graphs/mineral_horizon.yaml
  locator: mineral_horizon_forstner2019_assay_responses / mineral_horizon_forstner2019_marker_decrease,
    mineral_horizon_forstner2019_phosphatase_increase
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: supports
  snapshot_sha256: b2069df26143998fa1cc864ee3583c1388a91b2dcd632babdd5acf0ea0625461
  summary: The graph describes one original treated area but currently assigns direct
    decrease and increase predicates to the two assay contrasts.
- evidence_id: E5
  kind: record_content
  reference: curation/causal_graphs/e_horizon_subsurface.yaml
  locator: temperate_e_forstner2019_assay_responses / temperate_e_forstner2019_marker_decrease,
    temperate_e_forstner2019_phosphatase_increase
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: supports
  snapshot_sha256: 71f79a8c5dacceb9a272be60710465775a41612e55a4bdffb4b1ed88bb35cbc2
  summary: The graph describes one original treated area but currently assigns direct
    decrease and increase predicates to the two assay contrasts.
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261211T033309Z-temperate-ec-horizons-assay-audit/review.yaml
  locator: Findings and scientific assessments of the relevant soil horizon
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: context_only
  snapshot_sha256: 127f405d6fe36233427ee93cdc684fc3e85293d3b8891b81bfc8c689c066450b
  summary: 'This review assessed the field assay and its context. Recorded finding
    occurrences: F1 temperate-ec-context-forest-parents (open), F2 temperate-ec-unrelated-citation-pair
    (open), F3 temperate-c-overrestrictive-definition (open).'
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261211T035452Z-temperate-ec-horizons-applied-assays/review.yaml
  locator: Findings and scientific assessments of the relevant soil horizon
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: context_only
  snapshot_sha256: 8d29c8321214e1016daaaeaf67320bc8ee2f5532cc5e169cc68d87c84b48fd7e
  summary: 'This review assessed the field assay and its context. Recorded finding
    occurrences: F1 temperate-ec-context-forest-parents (resolved), F2 temperate-ec-unrelated-citation-pair
    (resolved), F3 temperate-c-overrestrictive-definition (resolved).'
- evidence_id: E8
  kind: prior_review
  reference: reviews/structured/20261211T044006Z-generic-horizons-mechanisms-audit/review.yaml
  locator: Findings and scientific assessments of the relevant soil horizon
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: context_only
  snapshot_sha256: c8e9b1493e1054df70d700740016a83c3c92e6dbed90dd334957c90627676318
  summary: 'This review assessed the field assay and its context. Recorded finding
    occurrences: F1 generic-horizons-soil-material-parent (open).'
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261211T045839Z-generic-horizons-applied-experiments/review.yaml
  locator: Findings and scientific assessments of the relevant soil horizon
  accessed_at: '2026-12-15T12:17:18.077787Z'
  support: context_only
  snapshot_sha256: 7647e02763d451a7dbe778caf8997fe3f04d6df6d896ee5c1bebaffcb3234060
  summary: 'This review assessed the field assay and its context. Recorded finding
    occurrences: F1 generic-horizons-soil-material-parent (resolved).'
assessments:
- assessment_id: A1
  area: graph
  topic: Original area allocation and later sampling
  outcome: concern
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: Both owners encode the same Klosterhede experiment. Pooled cores, paired
    subplots and the mixed model characterize within-site variation. The original
    treatment was assigned to a single area, so the observed differences could also
    reflect differences between the areas. The directional causal predicates exceed
    this design.
- assessment_id: A2
  area: evidence
  topic: Matched E-horizon biochemical measurements
  outcome: supported
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  evidence_ids:
  - E2
  - E3
  summary: Both reported contrasts identify the selected horizon and their own measured
    scale. The lipid marker is a share of total PLFA. Potential phosphatase activity
    is a buffered assay endpoint.
- assessment_id: A3
  area: evidence
  topic: Earlier findings and reuse of the experimental data
  outcome: supported
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  summary: A gitignore-independent scan covered 2,795 canonical review YAMLs. The
    soil-material parent, forest-context parent and unrelated-citation families retain
    their resolved heads. The site, observations and article are shared across the
    two owners.
findings:
- finding_id: F1
  issue_key: klosterhede-e-horizon-single-treatment-area-attribution
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Directional predicates assign the original field-area contrast to nitrogen
  description: Both owners encode the same Klosterhede experiment. Pooled cores, paired
    subplots and the mixed model characterize within-site variation. The original
    treatment was assigned to a single area, so the observed differences could also
    reflect differences between the areas. The directional causal predicates exceed
    this design.
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  field_paths:
  - causal_graphs.edges.predicate
  - causal_graphs.edges.evidence.notes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
actions:
- action_id: ACT1
  description: Use is_associated_with_lower for the fungal PLFA fraction and is_associated_with_higher
    for potential acid-phosphatase activity in both overlays. Name the field-area
    limitation alongside each assay result.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03600011
  - habitatmech:GOLD.41da7f710b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface.yaml
    role: Maintained overlay for the Klosterhede E-horizon comparison
  acceptance_checks:
  - Preserve each habitat, graph, node and edge identifier, both direction-specific
    assays, the context edges and existing FIELD_STUDY and SUPPORT evidence.
  - Verify the complete generated canaries differ only in the two reviewed predicates,
    their notes and the new native revision event per owner. Validate overlays, records
    and histories.
limitations:
- Inference is limited to these E-horizon material samples at Klosterhede. The study
  did not separately identify an area-independent nitrogen effect.
- The assay endpoints do not quantify absolute fungal biomass, field phosphorus supply
  or the contribution of particular organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T033309Z-temperate-ec-horizons-assay-audit
  relationship: Previous proposal or application review for this experiment and its
    habitat context.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T035452Z-temperate-ec-horizons-applied-assays
  relationship: Previous proposal or application review for this experiment and its
    habitat context.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T044006Z-generic-horizons-mechanisms-audit
  relationship: Previous proposal or application review for this experiment and its
    habitat context.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T045839Z-generic-horizons-applied-experiments
  relationship: Previous proposal or application review for this experiment and its
    habitat context.
```
