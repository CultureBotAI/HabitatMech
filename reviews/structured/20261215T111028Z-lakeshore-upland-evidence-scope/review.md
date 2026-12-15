# Sampling context and culture evidence for Lake Syltran-Kel soil

- Review: 20261215T111028Z-lakeshore-upland-evidence-scope
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:06:05.462500Z
- Finished UTC: 2026-12-15T11:10:28.329266Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The paper and sampling photograph identify lakeshore soil on vegetated sloping ground. The upland designation is a geographic interpretation. The authors directly connect the isolate to the collected soil and report fewer recovered colonies after the culture treatment.

## Scope And Provenance

Explicit evidence typing and support for three items in the existing owner-specific graph.

Selection: One reviewed habitat at the tagged scientific source revision.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| schema | passed | True | habitatmech:GOLD.16ef0500e1 | Both complete baseline records pass strict validation. |
| baseline | passed | True | habitatmech:GOLD.16ef0500e1 | The maintained overlay validates at the reviewed commit. |
| proposal | passed | True | habitatmech:GOLD.16ef0500e1 | The candidate overlay passes native validation; comparison permits only the three specified evidence assessments and source typing where absent. |

## Scientific And Domain Assessments

### Habitat example at the reported site

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

The sampling account places the soil near Lake Syltran-Kel. Figure 8 shows vegetated ground above the shoreline. No direct hydrological classification or exact position on the photographed slope is reported.

### Material or isolate provenance

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

The paper and sampling photograph identify lakeshore soil on vegetated sloping ground. The upland designation is a geographic interpretation. The authors directly connect the isolate to the collected soil and report fewer recovered colonies after the culture treatment.

### Experimental endpoint

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

The existing IN_VITRO classification describes the recovery assay. The source directly supports the observed direction for the selected isolate.

## Findings

### F1: Distinguish inferred habitat context from direct assay evidence

minor / open / confirmed; issue key: lakeshore-upland-context-and-assay-evidence-annotations.

The paper and sampling photograph identify lakeshore soil on vegetated sloping ground. The upland designation is a geographic interpretation. The authors directly connect the isolate to the collected soil and report fewer recovered colonies after the culture treatment.

## Recommended Actions And Acceptance Checks

### A1

Add the reviewed evidence-source classifications and support values to the three entries.

- Preserve edge identities, predicates, endpoint descriptions and original citations.
- Verify that the forced native canary differs only in the assessed cells and its genuine revision event, and validate its history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/upland_zone.yaml; Complete record and the sole maintained causal graph at 0b9c7e79e06f | supports | The record is lakeshore upland zone soil. Three edge-evidence entries omit an explicit support assessment. Other evidence, grounding, identity and source attestations are outside the proposed changes. |
| E2 | https://doi.org/10.1128/spectrum.02919-25; Sample collection and storage, original Figure 8 and caption | partial | The sampling account places the soil near Lake Syltran-Kel. Figure 8 shows vegetated ground above the shoreline. No direct hydrological classification or exact position on the photographed slope is reported. |
| E3 | https://doi.org/10.1128/spectrum.02919-25; Sample collection and storage and Morphological characterization | supports | The Methods identify the isolate recovered from the soil and the separately tested culture. This is direct sample-to-assay provenance. |
| E4 | https://doi.org/10.1128/spectrum.02919-25; Morphological characteristics and original Figure 4, panels A and B | supports | The authors report lower colony-forming recovery in the treated aliquots than in matched room-temperature aliquots. Panel dilution labels differ. The reported counts and conversion, rather than unscaled appearance, give the comparison. |
| E5 | reviews/structured/20261215T102509Z-upland-zone-source-review/review.yaml; Prior graph proposal and its stated limits | context_only | The earlier review assessed the addition of the graph. The graph is present at this revision. Its original application finding has a separate scope and disposition. |
| E6 | https://doi.org/10.1128/spectrum.02919-25; Figure 8, original image | partial | The sampling-site photograph shows a vegetated lakeshore slope without a plot marker or hydrological measurement. |
| E7 | https://doi.org/10.1128/spectrum.02919-25; Figure 4, original panels A–B | supports | The two panels have different dilution labels; their three replicate columns and the Results together identify the recovery contrast. |

## Limits And Additional Notes

- The site photograph lacks a marked plot, water-table observations and flood history. Colony recovery describes the selected isolate under the recorded comparison and cannot establish viability of all cells or a community response.
- Application acceptance and whole-repository checks are reserved for integration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T111028Z-lakeshore-upland-evidence-scope
kind: record
repository: CultureBotAI/HabitatMech
title: Sampling context and culture evidence for Lake Syltran-Kel soil
started_at: '2026-12-15T11:06:05.462500Z'
finished_at: '2026-12-15T11:10:28.329266Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the selected original publications and figures
    and prepares the corresponding change.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/upland_zone.yaml
    sha256: c1f8ea1f0673cd69464b4856d52f48ab9277a59cab8e40cd6835a8681848f28e
    role: context
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: f787cffb0899b3eff2c0225dc034d299dbe8eda47dffd477f8ee58f1acd1583c
    role: target
  - path: reviews/structured/20261215T102509Z-upland-zone-source-review/review.yaml
    sha256: 036d5f06281074dff79e7db5b2e40e8c2219f09c9ccb65ff3bcaeb88df39d270
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
targets:
- target_id: habitatmech:GOLD.16ef0500e1
  label: lakeshore upland zone soil
  kind: generated
  path: data/habitats/terrestrial/upland_zone.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative mechanism overlay
summary: The paper and sampling photograph identify lakeshore soil on vegetated sloping
  ground. The upland designation is a geographic interpretation. The authors directly
  connect the isolate to the collected soil and report fewer recovered colonies after
  the culture treatment.
scope:
  description: Explicit evidence typing and support for three items in the existing
    owner-specific graph.
  selection: One reviewed habitat at the tagged scientific source revision.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
checks:
- check_id: C1
  name: schema
  command: just validate-strict data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    data/habitats/terrestrial/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: Both complete baseline records pass strict validation.
- check_id: C2
  name: baseline
  command: just validate-causal curation/causal_graphs/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The maintained overlay validates at the reviewed commit.
- check_id: C3
  name: proposal
  command: just validate-causal .temp/paired/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The candidate overlay passes native validation; comparison permits only
    the three specified evidence assessments and source typing where absent.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/upland_zone.yaml
  locator: Complete record and the sole maintained causal graph at 0b9c7e79e06f
  accessed_at: '2026-12-15T11:10:21.086679Z'
  support: supports
  snapshot_sha256: f787cffb0899b3eff2c0225dc034d299dbe8eda47dffd477f8ee58f1acd1583c
  summary: The record is lakeshore upland zone soil. Three edge-evidence entries omit
    an explicit support assessment. Other evidence, grounding, identity and source
    attestations are outside the proposed changes.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.02919-25
  locator: Sample collection and storage, original Figure 8 and caption
  summary: The sampling account places the soil near Lake Syltran-Kel. Figure 8 shows
    vegetated ground above the shoreline. No direct hydrological classification or
    exact position on the photographed slope is reported.
  support: partial
  accessed_at: '2026-12-15T11:10:21.086679Z'
  snapshot_sha256: 1fbc3ac9b42114ab7630718955573156ef8be9e9a368a60d33b93d6c7002f2f0
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.02919-25
  locator: Sample collection and storage and Morphological characterization
  summary: The Methods identify the isolate recovered from the soil and the separately
    tested culture. This is direct sample-to-assay provenance.
  support: supports
  accessed_at: '2026-12-15T11:10:21.086679Z'
  snapshot_sha256: 1fbc3ac9b42114ab7630718955573156ef8be9e9a368a60d33b93d6c7002f2f0
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.02919-25
  locator: Morphological characteristics and original Figure 4, panels A and B
  summary: The authors report lower colony-forming recovery in the treated aliquots
    than in matched room-temperature aliquots. Panel dilution labels differ. The reported
    counts and conversion, rather than unscaled appearance, give the comparison.
  support: supports
  accessed_at: '2026-12-15T11:10:21.086679Z'
  snapshot_sha256: 1fbc3ac9b42114ab7630718955573156ef8be9e9a368a60d33b93d6c7002f2f0
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261215T102509Z-upland-zone-source-review/review.yaml
  locator: Prior graph proposal and its stated limits
  summary: The earlier review assessed the addition of the graph. The graph is present
    at this revision. Its original application finding has a separate scope and disposition.
  accessed_at: '2026-12-15T11:10:21.086679Z'
  support: context_only
  snapshot_sha256: 036d5f06281074dff79e7db5b2e40e8c2219f09c9ccb65ff3bcaeb88df39d270
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.02919-25
  locator: Figure 8, original image
  summary: The sampling-site photograph shows a vegetated lakeshore slope without
    a plot marker or hydrological measurement.
  accessed_at: '2026-12-15T11:10:21.086679Z'
  support: partial
  snapshot_sha256: 5117f753230c25e9cf06f970ab177d0ac345fa094bedab9a2b827e7ea2317c72
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.02919-25
  locator: Figure 4, original panels A–B
  summary: The two panels have different dilution labels; their three replicate columns
    and the Results together identify the recovery contrast.
  accessed_at: '2026-12-15T11:10:21.086679Z'
  support: supports
  snapshot_sha256: cc2a0a7b247774419decb2f71d9a53203d27e85f17a45520a2708a80123a7cb9
assessments:
- assessment_id: S1
  area: evidence
  topic: Habitat example at the reported site
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The sampling account places the soil near Lake Syltran-Kel. Figure 8 shows
    vegetated ground above the shoreline. No direct hydrological classification or
    exact position on the photographed slope is reported.
- assessment_id: S2
  area: evidence
  topic: Material or isolate provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  - E7
  summary: The paper and sampling photograph identify lakeshore soil on vegetated
    sloping ground. The upland designation is a geographic interpretation. The authors
    directly connect the isolate to the collected soil and report fewer recovered
    colonies after the culture treatment.
- assessment_id: S3
  area: evidence
  topic: Experimental endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E4
  - E7
  summary: The existing IN_VITRO classification describes the recovery assay. The
    source directly supports the observed direction for the selected isolate.
findings:
- finding_id: F1
  issue_key: lakeshore-upland-context-and-assay-evidence-annotations
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Distinguish inferred habitat context from direct assay evidence
  description: The paper and sampling photograph identify lakeshore soil on vegetated
    sloping ground. The upland designation is a geographic interpretation. The authors
    directly connect the isolate to the collected soil and report fewer recovered
    colonies after the culture treatment.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  field_paths:
  - causal_graphs[0].edges[0].evidence[0]
  - causal_graphs[0].edges[1].evidence[0]
  - causal_graphs[0].edges[2].evidence[0]
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative mechanism overlay
  normalization_reason: The scoped edge wording already distinguishes the observations
    and inference. The missing metadata leaves their different relations to the claims
    unassessed.
actions:
- action_id: A1
  description: Add the reviewed evidence-source classifications and support values
    to the three entries.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve edge identities, predicates, endpoint descriptions and original citations.
  - Verify that the forced native canary differs only in the assessed cells and its
    genuine revision event, and validate its history.
limitations:
- The site photograph lacks a marked plot, water-table observations and flood history.
  Colony recovery describes the selected isolate under the recorded comparison and
  cannot establish viability of all cells or a community response.
- Application acceptance and whole-repository checks are reserved for integration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T102509Z-upland-zone-source-review
  relationship: Prior scope and interpretation of the graph; independent finding family.
```
