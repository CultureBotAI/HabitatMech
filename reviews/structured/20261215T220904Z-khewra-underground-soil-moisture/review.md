# Soil moisture and pH at three underground positions in the Khewra Salt Mine

- Review: 20261215T220904Z-khewra-underground-soil-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:06:06.098206Z
- Finished UTC: 2026-12-15T22:09:04.725939Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing Chinese isolate experiment addresses broth optical density. Khewra field samples provide an independently documented, position-specific comparison in the soil material itself.

## Scope And Provenance

The three underground soil samples identified in the original Table 1, within one mine.

Selection: Three soil samples from inside the Khewra Salt Mine, Punjab, Pakistan. Table 1 identifies 1A beside a roof drip, 2A attached to wall halite and 3A at the cutting face.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |

## Scientific And Domain Assessments

### Field-collected salt-mine soil moisture and pH

evidence: supported. Targets: habitatmech:GOLD.a73e965336.

Soil moisture content was 26.59%, 10% and 8.27%, respectively. Soil-suspension pH was 7.9, 8.2 and 8.65. The values represent the three specific soil samples in Table 1 (p. 7).

## Findings

### F1: The salt mine soil record lacks a direct comparison of the sampled soil material

minor / open / confirmed; issue key: khewra-underground-soil-moisture.

The original overlay concerns the medium response of a soil-derived isolate. The Khewra field study directly compared measured properties of three identified soils inside a salt mine.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Khewra three-position comparison of measured soil moisture and pH and preserve the Chinese laboratory isolate graph.

- Verify the three soil labels and all six moisture and pH values against original Table 1, with the brine observations kept separate.
- Check the soil suspension ratio and gravimetric moisture method in §2.4. Scope this to a spatial comparison in one mine.
- Check all native paths and concepts, historical graph and event bytes, exact canary generation, strict validation and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__1b8be4ed.yaml; Definition, frozen GOLD salt mine soil source, existing medium-response graph and events | supports | This is soil within a subsurface salt mine. The existing graph concerns a specific soil-derived isolate. |
| E2 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; F18, salt mine soil | supports | The prior studies trace a Chinese tunnel-wall isolate to Qiaohou and measure optical density under laboratory medium changes. The earlier Khewra screen concerned recovery of isolates. Neither establishes water content or pH at these specific Pakistani sampling positions. |
| E3 | https://doi.org/10.3390/biology14030316; Figure 1, §§2.2 and 2.4 and Table 1 material codes | supports | Three soil samples from inside the Khewra Salt Mine, Punjab, Pakistan. Table 1 identifies 1A beside a roof drip, 2A attached to wall halite and 3A at the cutting face. The investigators compared fresh and dry weights for moisture. The paper does not specify the moisture denominator. The pH measurements used distilled-water soil suspensions at a 1:5 mass-to-volume ratio. These are field-sampled materials with laboratory measurements. |
| E4 | https://doi.org/10.3390/biology14030316; Results §3.1 and original Table 1, p. 7, three soil rows and key below the table | supports | Soil moisture content was 26.59%, 10% and 8.27%, respectively. Soil-suspension pH was 7.9, 8.2 and 8.65. The values represent the three specific soil samples in Table 1 (p. 7). This spatial comparison has one printed value per sample position. It supports no independent treatment effect of dripping water or of mineral composition. Table 1 reports variability among the three entries. Neither an independent-replicate count at each position nor a soil sampling depth is given. |

## Limits And Additional Notes

- This spatial comparison has one printed value per sample position. It supports no independent treatment effect of dripping water or of mineral composition. Table 1 reports variability among the three entries. Neither an independent-replicate count at each position nor a soil sampling depth is given.
- Section 2.2 gives a general two-site description. The three soil positions are those explicitly listed in Table 1.
- The study-specific observations do not identify specimens from the frozen GOLD classification. The original isolate evidence and independent resolved issues remain in place.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T220904Z-khewra-underground-soil-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture and pH at three underground positions in the Khewra Salt Mine
started_at: '2026-12-15T22:06:06.098206Z'
finished_at: '2026-12-15T22:09:04.725939Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher original, checked the material labels beside
    Table 1 and the soil measurement methods, and matched each sample to its recorded
    values. An independent reader checked both endpoints and replication limits against
    the original study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing Chinese isolate experiment addresses broth optical density.
  Khewra field samples provide an independently documented, position-specific comparison
  in the soil material itself.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: e73285bba5ae7ea4d3f1f2aab7fcfc6a1385286a62e263b5c00d676fcbcef40c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
targets:
- target_id: habitatmech:GOLD.a73e965336
  label: salt mine soil
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
scope:
  description: The three underground soil samples identified in the original Table
    1, within one mine.
  selection: Three soil samples from inside the Khewra Salt Mine, Punjab, Pakistan.
    Table 1 identifies 1A beside a roof drip, 2A attached to wall halite and 3A at
    the cutting face.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a73e965336
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__1b8be4ed.yaml
  locator: Definition, frozen GOLD salt mine soil source, existing medium-response
    graph and events
  summary: This is soil within a subsurface salt mine. The existing graph concerns
    a specific soil-derived isolate.
  snapshot_sha256: e73285bba5ae7ea4d3f1f2aab7fcfc6a1385286a62e263b5c00d676fcbcef40c
  accessed_at: '2026-12-15T22:09:04.725939Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: F18, salt mine soil
  summary: The prior studies trace a Chinese tunnel-wall isolate to Qiaohou and measure
    optical density under laboratory medium changes. The earlier Khewra screen concerned
    recovery of isolates. Neither establishes water content or pH at these specific
    Pakistani sampling positions.
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
  accessed_at: '2026-12-15T22:09:04.725939Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Figure 1, §§2.2 and 2.4 and Table 1 material codes
  summary: Three soil samples from inside the Khewra Salt Mine, Punjab, Pakistan.
    Table 1 identifies 1A beside a roof drip, 2A attached to wall halite and 3A at
    the cutting face. The investigators compared fresh and dry weights for moisture.
    The paper does not specify the moisture denominator. The pH measurements used
    distilled-water soil suspensions at a 1:5 mass-to-volume ratio. These are field-sampled
    materials with laboratory measurements.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-15T22:09:04.725939Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Results §3.1 and original Table 1, p. 7, three soil rows and key below
    the table
  summary: Soil moisture content was 26.59%, 10% and 8.27%, respectively. Soil-suspension
    pH was 7.9, 8.2 and 8.65. The values represent the three specific soil samples
    in Table 1 (p. 7). This spatial comparison has one printed value per sample position.
    It supports no independent treatment effect of dripping water or of mineral composition.
    Table 1 reports variability among the three entries. Neither an independent-replicate
    count at each position nor a soil sampling depth is given.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-15T22:09:04.725939Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil__1b8be4ed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field-collected salt-mine soil moisture and pH
  outcome: supported
  summary: Soil moisture content was 26.59%, 10% and 8.27%, respectively. Soil-suspension
    pH was 7.9, 8.2 and 8.65. The values represent the three specific soil samples
    in Table 1 (p. 7).
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: khewra-underground-soil-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The salt mine soil record lacks a direct comparison of the sampled soil material
  description: The original overlay concerns the medium response of a soil-derived
    isolate. The Khewra field study directly compared measured properties of three
    identified soils inside a salt mine.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Khewra three-position comparison of measured soil moisture
    and pH and preserve the Chinese laboratory isolate graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three soil labels and all six moisture and pH values against original
    Table 1, with the brine observations kept separate.
  - Check the soil suspension ratio and gravimetric moisture method in §2.4. Scope
    this to a spatial comparison in one mine.
  - Check all native paths and concepts, historical graph and event bytes, exact canary
    generation, strict validation and history.
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
limitations:
- This spatial comparison has one printed value per sample position. It supports no
  independent treatment effect of dripping water or of mineral composition. Table
  1 reports variability among the three entries. Neither an independent-replicate
  count at each position nor a soil sampling depth is given.
- Section 2.2 gives a general two-site description. The three soil positions are those
  explicitly listed in Table 1.
- The study-specific observations do not identify specimens from the frozen GOLD classification.
  The original isolate evidence and independent resolved issues remain in place.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: The historical F18 addressed the causal evidence gap with a source-linked
    isolate assay. This comparison gives a distinct direct, observational soil result.
    The previous finding remains resolved.
```
