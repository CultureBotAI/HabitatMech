# Add field measurements of salt-marsh soil carbon under sustained nutrient addition

- Review: 20261216T042524Z-north-inlet-salt-marsh-soil-nutrients-and-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T04:19:28.299277Z
- Finished UTC: 2026-12-16T04:25:24.409728Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

North Inlet field plots receiving nitrogen and phosphorus had a lower topsoil macroorganic carbon inventory in June 1996 and higher measured soil-surface CO₂ efflux in August 1996 than untreated plots.

## Scope And Provenance

The review covers the original North Inlet field treatment, June core measurements and August chamber flux, together with the native soil record and the prior Flax Pond finding family.

Selection: North Inlet salt-marsh soil in permanent nutrient-addition and control plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d17e0fdbe | data/habitats/terrestrial/salt_marsh__657e2c21.yaml | generated | wetland salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.3d17e0fdbe | The existing salt-marsh soil passed closed validation. |
| Strict baseline | passed | True | habitatmech:GOLD.3d17e0fdbe | The existing soil record passed strict validation. |
| Causal overlay | passed | True | habitatmech:GOLD.3d17e0fdbe | The candidate carrying the retained Flax Pond graph and the additional North Inlet field study passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.3d17e0fdbe | The full-corpus projection changed only this owner. The proposed owner passed strict validation. |

## Scientific And Domain Assessments

### Intact salt-marsh soil in a field nutrient experiment

identity: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

The treatments were applied to vegetated salt-marsh plots. The material and the chamber surface both match the soil compartment.

### Areal carbon inventory in June 1996

quantity: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

The 475 g C/m² difference compares separate treatment groups at the June 1996 sampling. The authors report no repeated decline at a constant annual rate for individual plots.

### Total surface carbon dioxide efflux in August 1996

graph: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

The measured chamber flux combines CO₂ sources at the soil surface. The graph makes no assignment to a specific microbial pathway or to root respiration.

### Independent field comparison and prior finding history

scope: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

The Flax Pond study, the resolved finding it addressed, native grounding status, parent and GOLD source assertion are all preserved.

## Findings

### F1: Add field measurements of salt-marsh soil carbon under sustained nutrient addition

minor / open / confirmed; issue key: wetland-saltmarsh-soil-north-inlet-nutrient-addition-carbon.

The review covers the original North Inlet field treatment, June core measurements and August chamber flux, together with the native soil record and the prior Flax Pond finding family.

## Recommended Actions And Acceptance Checks

### A1

Append the North Inlet field observations while retaining the complete earlier graph, site history and source record.

- Check treatment duration, comparison dates, units, the operational macroorganic fraction, site and error denominators, and the difference between a stock and a flux.
- Regenerate the complete native owner via forced canary, verify an otherwise identical record and validate schema, history and evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh__657e2c21.yaml; Complete native soil record and frozen GOLD path | supports | GOLD node 8216 designates soil in a salt marsh. The native graph describes a distinct laboratory study on soil from Flax Pond. |
| E2 | https://doi.org/10.4319/lo.1999.44.3.0699; Page 699, North Inlet field treatment | supports | Permanent plots in a Spartina alterniflora marsh received combined N and P monthly during growing seasons beginning in 1984. The controls were unfertilized plots in the same South Carolina marsh. |
| E3 | https://doi.org/10.4319/lo.1999.44.3.0699; Page 700, Figure 1 caption and adjacent field core results | supports | June 1996 soil cores represented five control and five fertilized sites. The macroorganic fraction retained on a 1 mm sieve was ash-corrected. The upper 5 cm contained 1,201 versus 726 g C/m² in controls versus fertilized sites (P &lt; 0.04). Figure 1 presents a depth profile as percentages of dry sediment. |
| E4 | https://doi.org/10.4319/lo.1999.44.3.0699; Page 700, Table 1, August 1996 row and field chamber paragraph | supports | Soil-surface CO₂ flux in controls and fertilized plots was 90 ± 13 and 217 ± 46 mL CO₂ m⁻² h⁻¹ (means ±1 SE). The P value and count in the heading refer to the overall six-date treatment comparison. |
| E5 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Flax Pond follow-up, finding F43 | supports | The earlier assessment resolved the Flax Pond graph finding for this owner. Its predecessor is F1 of the original December 11 scientific review. The new field comparison has an independent finding key. |

## Limits And Additional Notes

- The stock comparison is between field treatments in June 1996. The study gives no repeated measurements that establish a steady annual change in macroorganic carbon.
- The chambers measured total surface CO₂ flux. The contribution of roots, microbes and changes in production or accretion was unresolved by the selected field observations.
- The field treatment supplied both nitrogen and phosphorus at one marsh. The source does not give per-arm August chamber counts, random allocation details or an August-only significance test. The six-plot, twelve-year sampling design reported for aboveground plant production applies to a separate endpoint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T042524Z-north-inlet-salt-marsh-soil-nutrients-and-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Add field measurements of salt-marsh soil carbon under sustained nutrient addition
started_at: '2026-12-16T04:19:28.299277Z'
finished_at: '2026-12-16T04:25:24.409728Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    sha256: d478f573965c2500cc7a9193c5832d8f23c873791c49271b1304c21993b8ef8c
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
    sha256: 9dd8c0d4562769afcdefe33889e07b08ce5d5945642db909833c19589fb1a24c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T154247Z-wetland-saltmarsh-soil-aldicarb-experiment/review.yaml
    sha256: f19f24d58142818ec9b7b52497ea558ee3d4e090251e68d3cef5abb78e0adee7
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.3d17e0fdbe
  path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  kind: generated
  label: wetland salt marsh soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native wetland salt-marsh soil causal overlay
scope:
  description: The review covers the original North Inlet field treatment, June core
    measurements and August chamber flux, together with the native soil record and
    the prior Flax Pond finding family.
  selection: North Inlet salt-marsh soil in permanent nutrient-addition and control
    plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d17e0fdbe
summary: North Inlet field plots receiving nitrogen and phosphorus had a lower topsoil
  macroorganic carbon inventory in June 1996 and higher measured soil-surface CO₂
  efflux in August 1996 than untreated plots.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The existing salt-marsh soil passed closed validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The existing soil record passed strict validation.
- check_id: C3
  name: Causal overlay
  command: just validate-causal .temp/north-inlet-marsh-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The candidate carrying the retained Flax Pond graph and the additional
    North Inlet field study passed native validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/north-inlet-marsh-soil-carbon/salt_marsh__657e2c21.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The full-corpus projection changed only this owner. The proposed owner
    passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  locator: Complete native soil record and frozen GOLD path
  summary: GOLD node 8216 designates soil in a salt marsh. The native graph describes
    a distinct laboratory study on soil from Flax Pond.
  support: supports
  accessed_at: '2026-12-16T04:25:24.402502Z'
  snapshot_sha256: 9dd8c0d4562769afcdefe33889e07b08ce5d5945642db909833c19589fb1a24c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1999.44.3.0699
  locator: Page 699, North Inlet field treatment
  summary: Permanent plots in a Spartina alterniflora marsh received combined N and
    P monthly during growing seasons beginning in 1984. The controls were unfertilized
    plots in the same South Carolina marsh.
  support: supports
  accessed_at: '2026-12-16T04:25:24.402502Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1999.44.3.0699
  locator: Page 700, Figure 1 caption and adjacent field core results
  summary: June 1996 soil cores represented five control and five fertilized sites.
    The macroorganic fraction retained on a 1 mm sieve was ash-corrected. The upper
    5 cm contained 1,201 versus 726 g C/m² in controls versus fertilized sites (P
    < 0.04). Figure 1 presents a depth profile as percentages of dry sediment.
  support: supports
  accessed_at: '2026-12-16T04:25:24.402502Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4319/lo.1999.44.3.0699
  locator: Page 700, Table 1, August 1996 row and field chamber paragraph
  summary: Soil-surface CO₂ flux in controls and fertilized plots was 90 ± 13 and
    217 ± 46 mL CO₂ m⁻² h⁻¹ (means ±1 SE). The P value and count in the heading refer
    to the overall six-date treatment comparison.
  support: supports
  accessed_at: '2026-12-16T04:25:24.402502Z'
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Flax Pond follow-up, finding F43
  summary: The earlier assessment resolved the Flax Pond graph finding for this owner.
    Its predecessor is F1 of the original December 11 scientific review. The new field
    comparison has an independent finding key.
  support: supports
  accessed_at: '2026-12-16T04:25:24.402502Z'
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
assessments:
- assessment_id: A1
  area: identity
  topic: Intact salt-marsh soil in a field nutrient experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E2
  summary: The treatments were applied to vegetated salt-marsh plots. The material
    and the chamber surface both match the soil compartment.
- assessment_id: A2
  area: quantity
  topic: Areal carbon inventory in June 1996
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E3
  summary: The 475 g C/m² difference compares separate treatment groups at the June
    1996 sampling. The authors report no repeated decline at a constant annual rate
    for individual plots.
- assessment_id: A3
  area: graph
  topic: Total surface carbon dioxide efflux in August 1996
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E2
  - E4
  summary: The measured chamber flux combines CO₂ sources at the soil surface. The
    graph makes no assignment to a specific microbial pathway or to root respiration.
- assessment_id: A4
  area: scope
  topic: Independent field comparison and prior finding history
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E5
  summary: The Flax Pond study, the resolved finding it addressed, native grounding
    status, parent and GOLD source assertion are all preserved.
findings:
- finding_id: F1
  issue_key: wetland-saltmarsh-soil-north-inlet-nutrient-addition-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add field measurements of salt-marsh soil carbon under sustained nutrient
    addition
  description: The review covers the original North Inlet field treatment, June core
    measurements and August chamber flux, together with the native soil record and
    the prior Flax Pond finding family.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native wetland salt-marsh soil causal overlay
actions:
- action_id: A1
  description: Append the North Inlet field observations while retaining the complete
    earlier graph, site history and source record.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native wetland salt-marsh soil causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check treatment duration, comparison dates, units, the operational macroorganic
    fraction, site and error denominators, and the difference between a stock and
    a flux.
  - Regenerate the complete native owner via forced canary, verify an otherwise identical
    record and validate schema, history and evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T154247Z-wetland-saltmarsh-soil-aldicarb-experiment
  relationship: Original Flax Pond assay review, F1.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Applied Flax Pond follow-up, resolved finding F43.
limitations:
- The stock comparison is between field treatments in June 1996. The study gives no
  repeated measurements that establish a steady annual change in macroorganic carbon.
- The chambers measured total surface CO₂ flux. The contribution of roots, microbes
  and changes in production or accretion was unresolved by the selected field observations.
- The field treatment supplied both nitrogen and phosphorus at one marsh. The source
  does not give per-arm August chamber counts, random allocation details or an August-only
  significance test. The six-plot, twelve-year sampling design reported for aboveground
  plant production applies to a separate endpoint.
```
