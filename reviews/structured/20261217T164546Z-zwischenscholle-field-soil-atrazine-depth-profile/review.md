# Depth profiles of legacy atrazine in Krauthausen field soil

- Review: 20261217T164546Z-zwischenscholle-field-soil-atrazine-depth-profile
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:44:13.217083Z
- Finished UTC: 2026-12-17T16:45:46.043947Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three soil cores from a previously treated field retained measurable atrazine 21 years after the ban. Concentrations declined with depth, and the metabolite varied more across cores than the parent compound. Regional groundwater concentrations were estimated by a separate mixing calculation.

## Scope And Provenance

One previously treated agricultural field near Jülich, western Germany, sampled 21 years after the German atrazine ban.

Selection: The native GOLD path denotes pesticide-contaminated soil, with nine organism assertions. At Krauthausen the authors measured parent herbicide above nearby topsoil comparison values and followed it through three cores. The German field is an independent example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3f542a70d23ff909b52f4c1aabd3877bab36f8a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8ebd2ee3c5 | data/habitats/terrestrial/pesticide.yaml | generated | pesticide-contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |

## Scientific And Domain Assessments

### Parent herbicide and metabolite residues across one field and through the soil profile

evidence: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

Three cores from one 1.98 ha field at Krauthausen were divided into eight depth intervals reaching 3 m. The farmer recalled two or three atrazine applications before the 1991 ban. The field was sampled 21 years after the ban. Figure 3. Extractable parent atrazine was 0.15–0.20 µg/kg in the top layer and 0.01–0.02 µg/kg in the deepest layer. Topsoil concentrations were 2.3–3 times those in the comparison samples from Selhausen, which the authors considered possible regional background. Table 3. Across the three cores, coefficients of variation within a depth interval ranged from 0.07 to 0.36 for atrazine and from 0.24 to 0.65 for 2-hydroxy-atrazine. At 250–300 cm the corresponding coefficients were 0.15 and 0.65.

## Findings

### F1: The Krauthausen study provides an independently measured legacy-herbicide depth profile

minor / open / confirmed; issue key: zwischenscholle-field-soil-atrazine-depth-profile.

Three cores from one 1.98 ha field at Krauthausen were divided into eight depth intervals reaching 3 m. The farmer recalled two or three atrazine applications before the 1991 ban. The field was sampled 21 years after the ban. Figure 3. Extractable parent atrazine was 0.15–0.20 µg/kg in the top layer and 0.01–0.02 µg/kg in the deepest layer. Topsoil concentrations were 2.3–3 times those in the comparison samples from Selhausen, which the authors considered possible regional background. Table 3. Across the three cores, coefficients of variation within a depth interval ranged from 0.07 to 0.36 for atrazine and from 0.24 to 0.65 for 2-hydroxy-atrazine. At 250–300 cm the corresponding coefficients were 0.15 and 0.65.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed soil profiles and distinguish the authors’ historical mass and groundwater calculations from direct measurements.

- Read Figure 3 alongside its original concentration units and match Table 3 to the eight depth intervals.
- Keep both groundwater estimates conditional on complete release and mixing.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pesticide.yaml; Native identity and source attestation | supports | The native GOLD path denotes pesticide-contaminated soil, with nine organism assertions. At Krauthausen the authors measured parent herbicide above nearby topsoil comparison values and followed it through three cores. The German field is an independent example. |
| E2 | https://doi.org/10.2134/jeq2013.12.0497; Figure 1 and Soil Samples, Study Area, and Atrazine Application | supports | Three cores from one 1.98 ha field at Krauthausen were divided into eight depth intervals reaching 3 m. The farmer recalled two or three atrazine applications before the 1991 ban. The field was sampled 21 years after the ban. |
| E3 | https://doi.org/10.2134/jeq2013.12.0497; Figure 3 and Results, pp. 1454–1455 | supports | Figure 3. Extractable parent atrazine was 0.15–0.20 µg/kg in the top layer and 0.01–0.02 µg/kg in the deepest layer. Topsoil concentrations were 2.3–3 times those in the comparison samples from Selhausen, which the authors considered possible regional background. |
| E4 | https://doi.org/10.2134/jeq2013.12.0497; Table 3, coefficients of variation by depth | supports | Table 3. Across the three cores, coefficients of variation within a depth interval ranged from 0.07 to 0.36 for atrazine and from 0.24 to 0.65 for 2-hydroxy-atrazine. At 250–300 cm the corresponding coefficients were 0.15 and 0.65. |
| E5 | https://doi.org/10.2134/jeq2013.12.0497; Results, pp. 1455–1456, mass recovery and mixing scenarios | supports | With three assumed historical applications, the authors estimated that extractable parent atrazine represented 0.01% of applied mass in the surface layer and 0.07% across the entire profile. The number of applications was based on farmer recall. Assuming complete instantaneous release and mixing, the authors calculated 0.068 µg/L beneath a representative treated hectare. Scaling by the 2.8% potential treatment area gave about 0.002 µg/L across the aquifer. These are scenario outputs. |

## Limits And Additional Notes

- The three field cores came from one site. Two other fields supplied analytical or background comparisons.
- The farmer recalled the historical application count. Residue profiles do not establish a measured leaching rate, a soil half-life, or microbial causation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T164546Z-zwischenscholle-field-soil-atrazine-depth-profile
kind: record
repository: CultureBotAI/HabitatMech
title: Depth profiles of legacy atrazine in Krauthausen field soil
started_at: '2026-12-17T16:44:13.217083Z'
finished_at: '2026-12-17T16:45:46.043947Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the core depths, the background comparison, Table 3,
    units in the publisher abstract, and the assumptions behind the two groundwater
    scenarios.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Three soil cores from a previously treated field retained measurable atrazine
  21 years after the ban. Concentrations declined with depth, and the metabolite varied
  more across cores than the parent compound. Regional groundwater concentrations
  were estimated by a separate mixing calculation.
source:
  git_revision: 3f542a70d23ff909b52f4c1aabd3877bab36f8a9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pesticide.yaml
    sha256: 6e42e06a14fb8f72490eb8ddf5621b83e94069c3b079a0e0f4a310439b0a16cb
    role: target
  - path: reviews/structured/20261216T024448Z-martinique-pesticide-soil-field-trial/review.yaml
    sha256: 45c715e83655b7d6bcef3da4433f81906d23f1bf6a0d6e72bda63f647a823f07
    role: context
targets:
- target_id: habitatmech:GOLD.8ebd2ee3c5
  label: pesticide-contaminated soil
  path: data/habitats/terrestrial/pesticide.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
scope:
  description: One previously treated agricultural field near Jülich, western Germany,
    sampled 21 years after the German atrazine ban.
  selection: The native GOLD path denotes pesticide-contaminated soil, with nine organism
    assertions. At Krauthausen the authors measured parent herbicide above nearby
    topsoil comparison values and followed it through three cores. The German field
    is an independent example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pesticide.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path denotes pesticide-contaminated soil, with nine organism
    assertions. At Krauthausen the authors measured parent herbicide above nearby
    topsoil comparison values and followed it through three cores. The German field
    is an independent example.
  snapshot_sha256: 6e42e06a14fb8f72490eb8ddf5621b83e94069c3b079a0e0f4a310439b0a16cb
  accessed_at: '2026-12-17T16:45:46.043947Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2013.12.0497
  locator: Figure 1 and Soil Samples, Study Area, and Atrazine Application
  summary: Three cores from one 1.98 ha field at Krauthausen were divided into eight
    depth intervals reaching 3 m. The farmer recalled two or three atrazine applications
    before the 1991 ban. The field was sampled 21 years after the ban.
  snapshot_sha256: 4cc42e53ce44541c44056da796ad46029a39bc72af55cb809c13a05d22308ba2
  accessed_at: '2026-12-17T16:45:46.043947Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2013.12.0497
  locator: Figure 3 and Results, pp. 1454–1455
  summary: Figure 3. Extractable parent atrazine was 0.15–0.20 µg/kg in the top layer
    and 0.01–0.02 µg/kg in the deepest layer. Topsoil concentrations were 2.3–3 times
    those in the comparison samples from Selhausen, which the authors considered possible
    regional background.
  snapshot_sha256: 4cc42e53ce44541c44056da796ad46029a39bc72af55cb809c13a05d22308ba2
  accessed_at: '2026-12-17T16:45:46.043947Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2013.12.0497
  locator: Table 3, coefficients of variation by depth
  summary: Table 3. Across the three cores, coefficients of variation within a depth
    interval ranged from 0.07 to 0.36 for atrazine and from 0.24 to 0.65 for 2-hydroxy-atrazine.
    At 250–300 cm the corresponding coefficients were 0.15 and 0.65.
  snapshot_sha256: 4cc42e53ce44541c44056da796ad46029a39bc72af55cb809c13a05d22308ba2
  accessed_at: '2026-12-17T16:45:46.043947Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2013.12.0497
  locator: Results, pp. 1455–1456, mass recovery and mixing scenarios
  summary: With three assumed historical applications, the authors estimated that
    extractable parent atrazine represented 0.01% of applied mass in the surface layer
    and 0.07% across the entire profile. The number of applications was based on farmer
    recall. Assuming complete instantaneous release and mixing, the authors calculated
    0.068 µg/L beneath a representative treated hectare. Scaling by the 2.8% potential
    treatment area gave about 0.002 µg/L across the aquifer. These are scenario outputs.
  snapshot_sha256: 4cc42e53ce44541c44056da796ad46029a39bc72af55cb809c13a05d22308ba2
  accessed_at: '2026-12-17T16:45:46.043947Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pesticide.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/zwischenscholle-field-soil-atrazine-depth-profile/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/zwischenscholle-field-soil-atrazine-depth-profile/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/zwischenscholle-field-soil-atrazine-depth-profile/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Parent herbicide and metabolite residues across one field and through the
    soil profile
  outcome: supported
  summary: Three cores from one 1.98 ha field at Krauthausen were divided into eight
    depth intervals reaching 3 m. The farmer recalled two or three atrazine applications
    before the 1991 ban. The field was sampled 21 years after the ban. Figure 3. Extractable
    parent atrazine was 0.15–0.20 µg/kg in the top layer and 0.01–0.02 µg/kg in the
    deepest layer. Topsoil concentrations were 2.3–3 times those in the comparison
    samples from Selhausen, which the authors considered possible regional background.
    Table 3. Across the three cores, coefficients of variation within a depth interval
    ranged from 0.07 to 0.36 for atrazine and from 0.24 to 0.65 for 2-hydroxy-atrazine.
    At 250–300 cm the corresponding coefficients were 0.15 and 0.65.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: zwischenscholle-field-soil-atrazine-depth-profile
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Krauthausen study provides an independently measured legacy-herbicide
    depth profile
  description: Three cores from one 1.98 ha field at Krauthausen were divided into
    eight depth intervals reaching 3 m. The farmer recalled two or three atrazine
    applications before the 1991 ban. The field was sampled 21 years after the ban.
    Figure 3. Extractable parent atrazine was 0.15–0.20 µg/kg in the top layer and
    0.01–0.02 µg/kg in the deepest layer. Topsoil concentrations were 2.3–3 times
    those in the comparison samples from Selhausen, which the authors considered possible
    regional background. Table 3. Across the three cores, coefficients of variation
    within a depth interval ranged from 0.07 to 0.36 for atrazine and from 0.24 to
    0.65 for 2-hydroxy-atrazine. At 250–300 cm the corresponding coefficients were
    0.15 and 0.65.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed soil profiles and distinguish the authors’ historical
    mass and groundwater calculations from direct measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Read Figure 3 alongside its original concentration units and match Table 3 to
    the eight depth intervals.
  - Keep both groundwater estimates conditional on complete release and mixing.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
limitations:
- The three field cores came from one site. Two other fields supplied analytical or
  background comparisons.
- The farmer recalled the historical application count. Residue profiles do not establish
  a measured leaching rate, a soil half-life, or microbial causation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T024448Z-martinique-pesticide-soil-field-trial
  relationship: The earlier record review concerns a chlordecone field trial in Martinique.
    The new study supplies independent atrazine soil profiles.
```
