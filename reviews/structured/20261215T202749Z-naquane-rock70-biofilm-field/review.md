# Forty-month field fluorescence contrast on the engraved surface of Naquane Rock 70

- Review: 20261215T202749Z-naquane-rock70-biofilm-field
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T20:26:07.984518Z
- Finished UTC: 2026-12-15T20:27:49.105199Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 40 months, basal chlorophyll fluorescence and maximum quantum efficiency of photosystem II were lower on the wall-protected area of cleaned Rock 70 than on its unprotected area. At 20 months the two areas shared a statistical grouping for both outcomes. The earlier graph also contains a separately unsupported statement that the biofilm maintains the external stress regime.

## Scope And Provenance

A field comparison of phototrophic recolonization on one exposed Italian rock and the independent evidence-direction question in the current graph.

Selection: The source material is a cyanobacteria-dominated biofilm on an atmosphere-exposed engraved outcrop. The two new endpoints are field fluorescence measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.02bb8b9d08 | data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml | generated | subaerial rock biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record | passed | True | habitatmech:GOLD.02bb8b9d08 | Baseline validation passed. |
| Two-graph overlay | passed | True | habitatmech:GOLD.02bb8b9d08 | The proposed field graph and existing graph passed overlay validation. |
| Prospective record | passed | True | habitatmech:GOLD.02bb8b9d08 | Strict validation passed on the reviewed projection. |
| Complete native projection | passed | True | habitatmech:GOLD.02bb8b9d08 | Only the biofilm owner changed among 3,218 concepts. All paths and the original graph were preserved. |

## Scientific And Domain Assessments

### Owner and sampling design

identity: supported. Targets: habitatmech:GOLD.02bb8b9d08.

One engraved rock had a sheltered and an unsheltered area after cleaning, with several sampled parcels in each area. Adjacent uncleaned Rock 71 is a separate reference.

### Direct observations and timing

graph: supported. Targets: habitatmech:GOLD.02bb8b9d08.

Approximate median values were read from Fig. 5. Different letters within the 40-month column support the two spatial contrasts, and shared earlier letters limit interpretation at 20 months.

### Separate direction of the original water-activity edge

graph: supported. Targets: habitatmech:GOLD.02bb8b9d08.

The external environment was monitored at the two US monuments. Its cited model can estimate water activity from temperature, humidity and geometry; the native maintenance predicate reverses this relationship.

## Findings

### F1: Measured recovery indicators on an exposed engraved rock are missing

minor / open / confirmed; issue key: subaerial-rock-biofilm-naquane-recolonization.

A monitored wall-protected and unprotected comparison on Rock 70 supplies a field example on the target material, including an earlier within-date comparison.

### F2: The existing water-activity edge attributes environmental maintenance to the rock biofilm

major / open / confirmed; issue key: subaerial-rock-biofilm-water-activity-edge-direction.

Tenore et al. derive biofilm water activity from environmental inputs and biofilm geometry. This source supports environmental context and model estimates, while the current direction and wording ascribe maintenance of the full external regime to the biofilm.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Naquane field graph with one context edge and two directly supported fluorescence outcomes.

- Inspect native forced output against the prospective record and new event.
- Retain the 20-month comparison, the one-wall design, the separately located uncleaned control and all pre-existing graph evidence.

### ACT2

Review the cited original monument study separately and correct the first legacy edge’s predicate, model scope and attribution through a distinct native event.

- Distinguish measured field conditions from estimated biofilm water activity and avoid implying a measured ultraviolet response.
- Preserve the stable edge ID and independently supported field-study graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml; Native biofilm definition, GOLD source 3495 and mechanism graph | supports | The source leaf denotes a biofilm at the rock-air interface. The 103 GOLD organism assertions are not linked to the sampled Italian outcrop. Its single graph includes an unrated relationship between the biofilm and its environment. |
| E2 | https://doi.org/10.1017/S0024282923000452; Favero-Longo et al. (2023), Rock 70 methods, p. 412, and Fig. 5 caption, p. 418 | supports | After cleaning one engraved outcrop, investigators partly shielded it from upslope water and pruned or removed nearby trees. At 20 and 40 months they monitored six protected and four unprotected parcels. Three separate uncleaned reference parcels were located on Rock 71. |
| E3 | https://doi.org/10.1017/S0024282923000452; Results, pp. 416–418, Fig. 5A, March 2021 and November 2022 | supports | In November 2022 median basal fluorescence was about 3 on protected and 19 on unprotected surfaces, estimated from the horizontal median lines. Within-date letter groups differed at 40 months and were shared at 20 months. |
| E4 | https://doi.org/10.1017/S0024282923000452; Results, pp. 416–418, Fig. 5B | supports | At 40 months the median Fv/Fm was approximately zero on the protected and 0.34 on the unprotected area, with different Tukey groups. At 20 months they shared a letter. One protected parcel near the foot of the outcrop remained responsive. |
| E5 | curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml; Existing edge subaerial_rock_biofilm_experiences_desiccation_and_uv_regime | supports | The machine predicate maintains places the habitat as the agent maintaining environmental stress. Its descriptive sentence instead describes exposure to that environment. |
| E6 | https://doi.org/10.1016/j.scitotenv.2023.165790; Tenore et al. (2023), abstract and field observations at the Thomas Jefferson Memorial and Federal Hall National Memorial | supports | The cited study uses environmental measurements and a physical model to estimate water activity. It does not show that rock biofilm maintains the site’s desiccation or ultraviolet radiation regime. |

## Limits And Additional Notes

- These are spatial contrasts within one rock, accompanied by tree management and without independently replicated walls or measured local runoff flux. The results do not separately identify the effect of water diversion.
- The graph encodes chlorophyll fluorescence indicators of phototrophic recolonization. It does not attribute a species-specific outcome, lichen recolonization or carbon fixation.
- The first proposed change adds only the independent field graph. The original microclimate claim is a distinct finding. Remaining culture-specific edges require separate source-level assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T202749Z-naquane-rock70-biofilm-field
kind: record
repository: CultureBotAI/HabitatMech
title: Forty-month field fluorescence contrast on the engraved surface of Naquane
  Rock 70
started_at: '2026-12-15T20:26:07.984518Z'
finished_at: '2026-12-15T20:27:49.105199Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original publication and inspected Fig.
    5. A second reader independently verified sampling units, within-date comparisons
    and the plotted medians.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 40 months, basal chlorophyll fluorescence and maximum quantum efficiency
  of photosystem II were lower on the wall-protected area of cleaned Rock 70 than
  on its unprotected area. At 20 months the two areas shared a statistical grouping
  for both outcomes. The earlier graph also contains a separately unsupported statement
  that the biofilm maintains the external stress regime.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    sha256: eaa67b564f996056e0ed74077501b19709e8557b606f5fe1fb1ae4830b69f1bc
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
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml
    sha256: 0a7fd9ae9131c5f932939f8283f184b288f3a13a8e4a6030847ff6d4ea778909
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.02bb8b9d08
  label: subaerial rock biofilm
  path: data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    role: Authoritative causal graph overlay for subaerial rock biofilm
scope:
  description: A field comparison of phototrophic recolonization on one exposed Italian
    rock and the independent evidence-direction question in the current graph.
  selection: The source material is a cyanobacteria-dominated biofilm on an atmosphere-exposed
    engraved outcrop. The two new endpoints are field fluorescence measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.02bb8b9d08
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml
  locator: Native biofilm definition, GOLD source 3495 and mechanism graph
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: The source leaf denotes a biofilm at the rock-air interface. The 103 GOLD
    organism assertions are not linked to the sampled Italian outcrop. Its single
    graph includes an unrated relationship between the biofilm and its environment.
  snapshot_sha256: 0a7fd9ae9131c5f932939f8283f184b288f3a13a8e4a6030847ff6d4ea778909
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/S0024282923000452
  locator: Favero-Longo et al. (2023), Rock 70 methods, p. 412, and Fig. 5 caption,
    p. 418
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: After cleaning one engraved outcrop, investigators partly shielded it from
    upslope water and pruned or removed nearby trees. At 20 and 40 months they monitored
    six protected and four unprotected parcels. Three separate uncleaned reference
    parcels were located on Rock 71.
  snapshot_sha256: f49e454d9c2e5495da5f6d6967dd2f02923d225720b954de511993ec1c4a2b92
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/S0024282923000452
  locator: Results, pp. 416–418, Fig. 5A, March 2021 and November 2022
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: In November 2022 median basal fluorescence was about 3 on protected and
    19 on unprotected surfaces, estimated from the horizontal median lines. Within-date
    letter groups differed at 40 months and were shared at 20 months.
  snapshot_sha256: f49e454d9c2e5495da5f6d6967dd2f02923d225720b954de511993ec1c4a2b92
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1017/S0024282923000452
  locator: Results, pp. 416–418, Fig. 5B
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: At 40 months the median Fv/Fm was approximately zero on the protected and
    0.34 on the unprotected area, with different Tukey groups. At 20 months they shared
    a letter. One protected parcel near the foot of the outcrop remained responsive.
  snapshot_sha256: f49e454d9c2e5495da5f6d6967dd2f02923d225720b954de511993ec1c4a2b92
- evidence_id: E5
  kind: record_content
  reference: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
  locator: Existing edge subaerial_rock_biofilm_experiences_desiccation_and_uv_regime
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: The machine predicate maintains places the habitat as the agent maintaining
    environmental stress. Its descriptive sentence instead describes exposure to that
    environment.
  snapshot_sha256: eaa67b564f996056e0ed74077501b19709e8557b606f5fe1fb1ae4830b69f1bc
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2023.165790
  locator: Tenore et al. (2023), abstract and field observations at the Thomas Jefferson
    Memorial and Federal Hall National Memorial
  accessed_at: '2026-12-15T20:27:49.105199Z'
  support: supports
  summary: The cited study uses environmental measurements and a physical model to
    estimate water activity. It does not show that rock biofilm maintains the site’s
    desiccation or ultraviolet radiation regime.
checks:
- check_id: C1
  name: Existing record
  command: just validate data/habitats/terrestrial/rock_dwelling_subaerial_biofilms.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  summary: Baseline validation passed.
- check_id: C2
  name: Two-graph overlay
  command: just validate-causal .temp/naquane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  summary: The proposed field graph and existing graph passed overlay validation.
- check_id: C3
  name: Prospective record
  command: just validate-strict .temp/naquane/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  summary: Strict validation passed on the reviewed projection.
- check_id: C4
  name: Complete native projection
  command: python .temp/naquane/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  summary: Only the biofilm owner changed among 3,218 concepts. All paths and the
    original graph were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Owner and sampling design
  outcome: supported
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  evidence_ids:
  - E1
  - E2
  summary: One engraved rock had a sheltered and an unsheltered area after cleaning,
    with several sampled parcels in each area. Adjacent uncleaned Rock 71 is a separate
    reference.
- assessment_id: A2
  area: graph
  topic: Direct observations and timing
  outcome: supported
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Approximate median values were read from Fig. 5. Different letters within
    the 40-month column support the two spatial contrasts, and shared earlier letters
    limit interpretation at 20 months.
- assessment_id: A3
  area: graph
  topic: Separate direction of the original water-activity edge
  outcome: supported
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  evidence_ids:
  - E5
  - E6
  summary: The external environment was monitored at the two US monuments. Its cited
    model can estimate water activity from temperature, humidity and geometry; the
    native maintenance predicate reverses this relationship.
findings:
- finding_id: F1
  issue_key: subaerial-rock-biofilm-naquane-recolonization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Measured recovery indicators on an exposed engraved rock are missing
  description: A monitored wall-protected and unprotected comparison on Rock 70 supplies
    a field example on the target material, including an earlier within-date comparison.
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    role: Authoritative causal graph overlay for subaerial rock biofilm
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- finding_id: F2
  issue_key: subaerial-rock-biofilm-water-activity-edge-direction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The existing water-activity edge attributes environmental maintenance to
    the rock biofilm
  description: Tenore et al. derive biofilm water activity from environmental inputs
    and biofilm geometry. This source supports environmental context and model estimates,
    while the current direction and wording ascribe maintenance of the full external
    regime to the biofilm.
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  field_paths:
  - causal_graphs.edges
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    role: Authoritative causal graph overlay for subaerial rock biofilm
  evidence_ids:
  - E5
  - E6
actions:
- action_id: ACT1
  description: Append the Naquane field graph with one context edge and two directly
    supported fluorescence outcomes.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    role: Authoritative causal graph overlay for subaerial rock biofilm
  acceptance_checks:
  - Inspect native forced output against the prospective record and new event.
  - Retain the 20-month comparison, the one-wall design, the separately located uncleaned
    control and all pre-existing graph evidence.
- action_id: ACT2
  description: Review the cited original monument study separately and correct the
    first legacy edge’s predicate, model scope and attribution through a distinct
    native event.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.02bb8b9d08
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_subaerial_biofilms.yaml
    role: Authoritative causal graph overlay for subaerial rock biofilm
  acceptance_checks:
  - Distinguish measured field conditions from estimated biofilm water activity and
    avoid implying a measured ultraviolet response.
  - Preserve the stable edge ID and independently supported field-study graph.
limitations:
- These are spatial contrasts within one rock, accompanied by tree management and
  without independently replicated walls or measured local runoff flux. The results
  do not separately identify the effect of water diversion.
- The graph encodes chlorophyll fluorescence indicators of phototrophic recolonization.
  It does not attribute a species-specific outcome, lichen recolonization or carbon
  fixation.
- The first proposed change adds only the independent field graph. The original microclimate
  claim is a distinct finding. Remaining culture-specific edges require separate source-level
  assessment.
```
