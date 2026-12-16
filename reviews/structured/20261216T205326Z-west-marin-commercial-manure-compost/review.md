# Changes in solid compost during the 2016 West Marin commercial windrow study

- Review: 20261216T205326Z-west-marin-commercial-manure-compost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T20:51:33.702025Z
- Finished UTC: 2026-12-16T20:53:26.874692Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The solid carbon-to-nitrogen mass ratio was initially 26 across the three positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the pile base. Estimated pore volume fraction varied with week and sampling position. Values ranged from 0.59 to 0.84 over the study. The endpoints of this range have no assigned date in the Results.

## Scope And Provenance

Vergara and Silver followed one commercially managed windrow of predominantly cattle manure mixed with other manure and yard trimmings at the West Marin Composting Facility in Nicasio, California, in 2016. The pile was turned weekly and watered periodically over 98 days. Each week the investigators took six grabs from the windrow, one at each of three heights before and after turning. They measured total carbon and nitrogen by elemental analysis of dried, sieved and ground compost.

Selection: GOLD node 7698 names commercially produced mixed-feedstock compost. Its frozen inventory has no organism, project or BioSample counts identifying this windrow. The 2016 study provides a separate example of the material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f9bc260cd7 | data/habitats/engineered/commercial_compost.yaml | generated | commercial compost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon-to-nitrogen ratio and estimated pore space in a commercial mixed-manure and yard-waste windrow

evidence: supported. Targets: habitatmech:GOLD.f9bc260cd7.

Each week the investigators took six grabs from the windrow, one at each of three heights before and after turning. They measured total carbon and nitrogen by elemental analysis of dried, sieved and ground compost. The solid carbon-to-nitrogen mass ratio was initially 26 across the three positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the pile base. Pore space was estimated by adding water to removed compost, with five determinations per sample. Disturbing the material during collection could change its pore space.

## Findings

### F1: Commercial compost lacks direct evidence of change in the compost solids during production

minor / open / confirmed; issue key: west-marin-commercial-manure-compost.

The current study concerns a plant response after application. The West Marin study separately measures the solids during a commercial composting cycle. The solid carbon-to-nitrogen mass ratio was initially 26 across the three positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the pile base.

## Recommended Actions And Acceptance Checks

### ACT1

Add the 2016 West Marin windrow measurements of solid carbon-to-nitrogen ratio and estimated pore fraction.

- Retain the initial all-position C:N, the three final heights and values, one windrow and the range-only interpretation for sampled pore fraction.
- Preserve the previous cress study, its evidence, the historical events, and source identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/commercial_compost.yaml; GOLD node 7698 and current commercial-compost graph | supports | GOLD node 7698 names commercially produced mixed-feedstock compost. Its frozen inventory has no organism, project or BioSample counts identifying this windrow. The 2016 study provides a separate example of the material. |
| E2 | reviews/structured/20261211T185246Z-commercial-compost-citation-cress-response/review.yaml; December 11 commercial compost review | supports | The existing graph describes cress growth in a compost challenge. It remains an independent plant assay. A separate 2018 Nicasio food-and-yard-waste windrow belongs to the mixed-feedstock composting process study. |
| E3 | https://doi.org/10.1088/1748-9326/ab5262; Vergara and Silver (2019), pp. 2–3, Site description and Sensor system and laboratory analyses | supports | Vergara and Silver followed one commercially managed windrow of predominantly cattle manure mixed with other manure and yard trimmings at the West Marin Composting Facility in Nicasio, California, in 2016. The pile was turned weekly and watered periodically over 98 days. Each week the investigators took six grabs from the windrow, one at each of three heights before and after turning. They measured total carbon and nitrogen by elemental analysis of dried, sieved and ground compost. |
| E4 | https://doi.org/10.1088/1748-9326/ab5262; Biogeochemical characteristics, p. 5, with supplementary Tables S3b and S4 cited in the text | supports | The solid carbon-to-nitrogen mass ratio was initially 26 across the three positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the pile base. Estimated pore volume fraction varied with week and sampling position. Values ranged from 0.59 to 0.84 over the study. The endpoints of this range have no assigned date in the Results. Pore space was estimated by adding water to removed compost, with five determinations per sample. Disturbing the material during collection could change its pore space. |

## Limits And Additional Notes

- The six weekly grabs were subsamples of one windrow. The study did not isolate the effects of watering, turning or elapsed time. A separately reported pilot windrow provided an emissions comparison.
- Pore space was estimated by adding water to removed compost, with five determinations per sample. Disturbing the material during collection could change its pore space.
- The existing graph describes cress growth in a compost challenge. It remains an independent plant assay. A separate 2018 Nicasio food-and-yard-waste windrow belongs to the mixed-feedstock composting process study.
- The Results do not define the uncertainty statistic for the C:N and pore-fraction values.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T205326Z-west-marin-commercial-manure-compost
kind: record
repository: CultureBotAI/HabitatMech
title: Changes in solid compost during the 2016 West Marin commercial windrow study
started_at: '2026-12-16T20:51:33.702025Z'
finished_at: '2026-12-16T20:53:26.874692Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original CC BY 3.0 article, including
    its methods and numerical results. A second reader independently checked the height-specific
    C:N values, the porosity range and assay, and the single-pile design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The solid carbon-to-nitrogen mass ratio was initially 26 across the three
  positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the
  pile base. Estimated pore volume fraction varied with week and sampling position.
  Values ranged from 0.59 to 0.84 over the study. The endpoints of this range have
  no assigned date in the Results.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/commercial_compost.yaml
    sha256: 5f53966ae90873e43aff875f281ee33e75a5572ef2516a990726e62aa64fb2f1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T185246Z-commercial-compost-citation-cress-response/review.yaml
    sha256: ef88c4059f6fb8075ad2b43776f01c3fd62b34d04c9b6e0fad62c7cd10dc4188
    role: context
targets:
- target_id: habitatmech:GOLD.f9bc260cd7
  label: commercial compost
  path: data/habitats/engineered/commercial_compost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
scope:
  description: Vergara and Silver followed one commercially managed windrow of predominantly
    cattle manure mixed with other manure and yard trimmings at the West Marin Composting
    Facility in Nicasio, California, in 2016. The pile was turned weekly and watered
    periodically over 98 days. Each week the investigators took six grabs from the
    windrow, one at each of three heights before and after turning. They measured
    total carbon and nitrogen by elemental analysis of dried, sieved and ground compost.
  selection: GOLD node 7698 names commercially produced mixed-feedstock compost. Its
    frozen inventory has no organism, project or BioSample counts identifying this
    windrow. The 2016 study provides a separate example of the material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f9bc260cd7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/commercial_compost.yaml
  locator: GOLD node 7698 and current commercial-compost graph
  summary: GOLD node 7698 names commercially produced mixed-feedstock compost. Its
    frozen inventory has no organism, project or BioSample counts identifying this
    windrow. The 2016 study provides a separate example of the material.
  snapshot_sha256: 5f53966ae90873e43aff875f281ee33e75a5572ef2516a990726e62aa64fb2f1
  accessed_at: '2026-12-16T20:53:26.874692Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261211T185246Z-commercial-compost-citation-cress-response/review.yaml
  locator: December 11 commercial compost review
  summary: The existing graph describes cress growth in a compost challenge. It remains
    an independent plant assay. A separate 2018 Nicasio food-and-yard-waste windrow
    belongs to the mixed-feedstock composting process study.
  snapshot_sha256: ef88c4059f6fb8075ad2b43776f01c3fd62b34d04c9b6e0fad62c7cd10dc4188
  accessed_at: '2026-12-16T20:53:26.874692Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1088/1748-9326/ab5262
  locator: Vergara and Silver (2019), pp. 2–3, Site description and Sensor system
    and laboratory analyses
  summary: Vergara and Silver followed one commercially managed windrow of predominantly
    cattle manure mixed with other manure and yard trimmings at the West Marin Composting
    Facility in Nicasio, California, in 2016. The pile was turned weekly and watered
    periodically over 98 days. Each week the investigators took six grabs from the
    windrow, one at each of three heights before and after turning. They measured
    total carbon and nitrogen by elemental analysis of dried, sieved and ground compost.
  snapshot_sha256: 44bcda7d6230c943fd90fbb2f9bacbd25a66024518139412d3f6bc24b7bacd20
  accessed_at: '2026-12-16T20:53:26.874692Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1088/1748-9326/ab5262
  locator: Biogeochemical characteristics, p. 5, with supplementary Tables S3b and
    S4 cited in the text
  summary: The solid carbon-to-nitrogen mass ratio was initially 26 across the three
    positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the
    pile base. Estimated pore volume fraction varied with week and sampling position.
    Values ranged from 0.59 to 0.84 over the study. The endpoints of this range have
    no assigned date in the Results. Pore space was estimated by adding water to removed
    compost, with five determinations per sample. Disturbing the material during collection
    could change its pore space.
  snapshot_sha256: 44bcda7d6230c943fd90fbb2f9bacbd25a66024518139412d3f6bc24b7bacd20
  accessed_at: '2026-12-16T20:53:26.874692Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/commercial_compost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/west-marin-commercial-manure-compost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/west-marin-commercial-manure-compost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/west-marin-commercial-manure-compost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon-to-nitrogen ratio and estimated pore space in a commercial mixed-manure
    and yard-waste windrow
  outcome: supported
  summary: Each week the investigators took six grabs from the windrow, one at each
    of three heights before and after turning. They measured total carbon and nitrogen
    by elemental analysis of dried, sieved and ground compost. The solid carbon-to-nitrogen
    mass ratio was initially 26 across the three positions. At the end it was 21 at
    0.5 m, 21 at 1.0 m and 19 at 1.5 m above the pile base. Pore space was estimated
    by adding water to removed compost, with five determinations per sample. Disturbing
    the material during collection could change its pore space.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: west-marin-commercial-manure-compost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Commercial compost lacks direct evidence of change in the compost solids
    during production
  description: The current study concerns a plant response after application. The
    West Marin study separately measures the solids during a commercial composting
    cycle. The solid carbon-to-nitrogen mass ratio was initially 26 across the three
    positions. At the end it was 21 at 0.5 m, 21 at 1.0 m and 19 at 1.5 m above the
    pile base.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the 2016 West Marin windrow measurements of solid carbon-to-nitrogen
    ratio and estimated pore fraction.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the initial all-position C:N, the three final heights and values, one windrow
    and the range-only interpretation for sampled pore fraction.
  - Preserve the previous cress study, its evidence, the historical events, and source
    identity.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
limitations:
- The six weekly grabs were subsamples of one windrow. The study did not isolate the
  effects of watering, turning or elapsed time. A separately reported pilot windrow
  provided an emissions comparison.
- Pore space was estimated by adding water to removed compost, with five determinations
  per sample. Disturbing the material during collection could change its pore space.
- The existing graph describes cress growth in a compost challenge. It remains an
  independent plant assay. A separate 2018 Nicasio food-and-yard-waste windrow belongs
  to the mixed-feedstock composting process study.
- The Results do not define the uncertainty statistic for the C:N and pore-fraction
  values.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T185246Z-commercial-compost-citation-cress-response
  relationship: The earlier review addressed the cress assay and the source notes.
    The new field study measures the compost solids themselves.
```
