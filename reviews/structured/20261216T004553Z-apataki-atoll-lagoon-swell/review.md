# Measured relative water-level surge in Apataki Atoll lagoon

- Review: 20261216T004553Z-apataki-atoll-lagoon-swell
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:43:24Z
- Finished UTC: 2026-12-16T00:45:53.829092Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During the mid-July 2022 swell, the southern seaward station recorded significant waves of approximately 4 m. Surge inside Apataki lagoon reached roughly +0.50 m relative to its local baseline, while the seaward surge was near zero at the lagoon peak.

## Scope And Provenance

A field graph can document the pressure-derived lagoon surge during the 2022 ocean swell.

Selection: One GOLD aquatic habitat for a lagoon surrounded by a coral atoll rim.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.603ed7e7eb | data/habitats/aquatic/atoll_lagoon.yaml | generated | atoll lagoon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original closed schema | passed | True | habitatmech:GOLD.603ed7e7eb | The complete owner passed. |
| Strict original record | passed | True | habitatmech:GOLD.603ed7e7eb | The original record passed. |
| Proposed overlay | passed | True | habitatmech:GOLD.603ed7e7eb | The two field evidence entries passed graph schema validation. |
| Projected owner | passed | True | habitatmech:GOLD.603ed7e7eb | Exactly one owner changed. The projected habitat passed strict validation. |

## Scientific And Domain Assessments

### Natural atoll lagoon in the western Tuamotu Archipelago

identity: supported. Targets: habitatmech:GOLD.603ed7e7eb.

The site map and field description place the lagoon within the coral rim of Apataki Atoll. The study does not change frozen organism counts.

### Measured lagoon response to a mid-July swell

graph: supported. Targets: habitatmech:GOLD.603ed7e7eb.

During the mid-July 2022 swell, the southern seaward station recorded significant waves of approximately 4 m. Surge inside Apataki lagoon reached roughly +0.50 m relative to its local baseline, while the seaward surge was near zero at the lagoon peak.

### Datum, event count and panel labels

evidence: supported. Targets: habitatmech:GOLD.603ed7e7eb.

The observed surge is referenced to the local time series mean. The figure axes distinguish surge from the oscillating water-level trace. The text and caption disagree about the lagoon station and panel. The graph retains the site-level attribution.

## Findings

### F1: Measured relative water-level surge in Apataki Atoll lagoon

minor / open / confirmed; issue key: gold-603ed7e7eb-apataki-lagoon-swell.

A field graph can document the pressure-derived lagoon surge during the 2022 ocean swell.

## Recommended Actions And Acceptance Checks

### A1

Add the direct Apataki field comparison with its site, time window and relative datum.

- Check the southern offshore significant wave height and interior surge separately against the original Figure 11. Preserve the panel attribution caveat.
- Force the one-owner canary, validate the two evidence fields and retain all previous identity and attestation fields.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/atoll_lagoon.yaml; Native lagoon definition, parent, records and earlier events | supports | Two frozen GOLD ecosystem identifiers share the marine atoll lagoon path, with zero direct occurrences. The native record uses the generic lagoon as parent. |
| E2 | reviews/structured/20261011T225500Z-atoll_lagoon/review.yaml; Earlier internal scientific review of the aquatic record | supports | The older review recorded no findings. The lagoon remains distinct from both the atoll landform and a coastal lagoon impounded by a sand barrier. |
| E3 | https://essd.copernicus.org/articles/15/5553/2023/essd-15-5553-2023.pdf; Bruyère et al. (2023), §3.3, Figures 1 and 6 and Table A1 | supports | The natural coral rim around Apataki includes a southern reef flat and two western passes. Ocean and lagoon pressure sensors operated during the same large July swell. |
| E4 | https://essd.copernicus.org/articles/15/5553/2023/essd-15-5553-2023.pdf; Sections 5 and 6.3, original Figure 11a–c, p. 5566 | supports | At the southern outer reef, significant wave height reached approximately 4 m. The surge trace inside the lagoon reached approximately +0.50 m near 15 July. The outer-reef surge was near its own baseline at the same time. |

## Limits And Additional Notes

- The original panel axes show oscillatory water elevation in b and surge in c, while the caption describes b as surge and c as the tidal signal. The caption gives different lagoon station labels. The graph uses the lagoon trace and the panel quantity; an exact logger assignment was unnecessary.
- This single natural event involved time-series measurements inside and outside the lagoon, without assignment or independent event replication. Offshore wave height and lagoon surge have different meanings and baselines. No water-volume exchange, reef-transport or sediment effect is inferred.
- The two frozen GOLD identifiers attest the habitat path. The field site is an independent example and has no observed crosswalk to either of these identifiers.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T004553Z-apataki-atoll-lagoon-swell
kind: record
repository: CultureBotAI/HabitatMech
title: Measured relative water-level surge in Apataki Atoll lagoon
started_at: '2026-12-16T00:43:24Z'
finished_at: '2026-12-16T00:45:53.829092Z'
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
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/aquatic/atoll_lagoon.yaml
    sha256: 80e62596801387172c7f4a49d9c526c14140df1d1e796b4bf0ef81420de1b807
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261011T225500Z-atoll_lagoon/review.yaml
    sha256: c13af0fb2be2c475d1cac5522a04eb0406f9f03cdc01dcd1b4dd05c11b99e2cd
    role: context
targets:
- target_id: habitatmech:GOLD.603ed7e7eb
  path: data/habitats/aquatic/atoll_lagoon.yaml
  kind: generated
  label: atoll lagoon
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll_lagoon.yaml
    role: Authoritative atoll lagoon mechanism overlay
scope:
  description: A field graph can document the pressure-derived lagoon surge during
    the 2022 ocean swell.
  selection: One GOLD aquatic habitat for a lagoon surrounded by a coral atoll rim.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.603ed7e7eb
summary: During the mid-July 2022 swell, the southern seaward station recorded significant
  waves of approximately 4 m. Surge inside Apataki lagoon reached roughly +0.50 m
  relative to its local baseline, while the seaward surge was near zero at the lagoon
  peak.
checks:
- check_id: C1
  name: Original closed schema
  command: just validate data/habitats/aquatic/atoll_lagoon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  summary: The complete owner passed.
- check_id: C2
  name: Strict original record
  command: just validate-strict data/habitats/aquatic/atoll_lagoon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  summary: The original record passed.
- check_id: C3
  name: Proposed overlay
  command: just validate-causal .temp/apataki-atoll-lagoon-swell/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  summary: The two field evidence entries passed graph schema validation.
- check_id: C4
  name: Projected owner
  command: just validate-strict .temp/apataki-atoll-lagoon-swell/atoll_lagoon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  summary: Exactly one owner changed. The projected habitat passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/atoll_lagoon.yaml
  locator: Native lagoon definition, parent, records and earlier events
  summary: Two frozen GOLD ecosystem identifiers share the marine atoll lagoon path,
    with zero direct occurrences. The native record uses the generic lagoon as parent.
  support: supports
  accessed_at: '2026-12-16T00:45:53.729554Z'
  snapshot_sha256: 80e62596801387172c7f4a49d9c526c14140df1d1e796b4bf0ef81420de1b807
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261011T225500Z-atoll_lagoon/review.yaml
  locator: Earlier internal scientific review of the aquatic record
  summary: The older review recorded no findings. The lagoon remains distinct from
    both the atoll landform and a coastal lagoon impounded by a sand barrier.
  support: supports
  accessed_at: '2026-12-16T00:45:53.729554Z'
  snapshot_sha256: c13af0fb2be2c475d1cac5522a04eb0406f9f03cdc01dcd1b4dd05c11b99e2cd
- evidence_id: E3
  kind: primary_source
  reference: https://essd.copernicus.org/articles/15/5553/2023/essd-15-5553-2023.pdf
  locator: Bruyère et al. (2023), §3.3, Figures 1 and 6 and Table A1
  summary: The natural coral rim around Apataki includes a southern reef flat and
    two western passes. Ocean and lagoon pressure sensors operated during the same
    large July swell.
  support: supports
  accessed_at: '2026-12-16T00:45:53.729554Z'
  snapshot_sha256: 46c932a3d443157287e51343543433acb4d0f519c802ee8c8a9a8851cd19db85
- evidence_id: E4
  kind: primary_source
  reference: https://essd.copernicus.org/articles/15/5553/2023/essd-15-5553-2023.pdf
  locator: Sections 5 and 6.3, original Figure 11a–c, p. 5566
  summary: At the southern outer reef, significant wave height reached approximately
    4 m. The surge trace inside the lagoon reached approximately +0.50 m near 15 July.
    The outer-reef surge was near its own baseline at the same time.
  support: supports
  accessed_at: '2026-12-16T00:45:53.729554Z'
  snapshot_sha256: 46c932a3d443157287e51343543433acb4d0f519c802ee8c8a9a8851cd19db85
assessments:
- assessment_id: A1
  area: identity
  topic: Natural atoll lagoon in the western Tuamotu Archipelago
  outcome: supported
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The site map and field description place the lagoon within the coral rim
    of Apataki Atoll. The study does not change frozen organism counts.
- assessment_id: A2
  area: graph
  topic: Measured lagoon response to a mid-July swell
  outcome: supported
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  evidence_ids:
  - E3
  - E4
  summary: During the mid-July 2022 swell, the southern seaward station recorded significant
    waves of approximately 4 m. Surge inside Apataki lagoon reached roughly +0.50
    m relative to its local baseline, while the seaward surge was near zero at the
    lagoon peak.
- assessment_id: A3
  area: evidence
  topic: Datum, event count and panel labels
  outcome: supported
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  evidence_ids:
  - E3
  - E4
  summary: The observed surge is referenced to the local time series mean. The figure
    axes distinguish surge from the oscillating water-level trace. The text and caption
    disagree about the lagoon station and panel. The graph retains the site-level
    attribution.
findings:
- finding_id: F1
  issue_key: gold-603ed7e7eb-apataki-lagoon-swell
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Measured relative water-level surge in Apataki Atoll lagoon
  description: A field graph can document the pressure-derived lagoon surge during
    the 2022 ocean swell.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll_lagoon.yaml
    role: Authoritative atoll lagoon mechanism overlay
actions:
- action_id: A1
  description: Add the direct Apataki field comparison with its site, time window
    and relative datum.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.603ed7e7eb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll_lagoon.yaml
    role: Authoritative atoll lagoon mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the southern offshore significant wave height and interior surge separately
    against the original Figure 11. Preserve the panel attribution caveat.
  - Force the one-owner canary, validate the two evidence fields and retain all previous
    identity and attestation fields.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T225500Z-atoll_lagoon
  relationship: The earlier source review assessed this owner and recorded no findings.
limitations:
- The original panel axes show oscillatory water elevation in b and surge in c, while
  the caption describes b as surge and c as the tidal signal. The caption gives different
  lagoon station labels. The graph uses the lagoon trace and the panel quantity; an
  exact logger assignment was unnecessary.
- This single natural event involved time-series measurements inside and outside the
  lagoon, without assignment or independent event replication. Offshore wave height
  and lagoon surge have different meanings and baselines. No water-volume exchange,
  reef-transport or sediment effect is inferred.
- The two frozen GOLD identifiers attest the habitat path. The field site is an independent
  example and has no observed crosswalk to either of these identifiers.
```
