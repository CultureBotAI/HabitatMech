# Ammonia-oxidizer community markers after lead chloride addition to Linan park soil

- Review: 20261219T165908Z-linan-city-park-soil-ammonia-oxidation-community-markers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T16:57:25.583040Z
- Finished UTC: 2026-12-19T16:59:08.732846Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At day 14 the authors found no difference from controls for either community marker under lead chloride. At day 28 the highest-dose soil had lower means than controls for both markers. The Fig. 5 letters and Results disagree about significance at day 28.

## Scope And Provenance

Liu and colleagues studied 0–20 cm soil from tree, shrub and herbaceous areas of six Linan parks. Eighteen field samples were pooled before the laboratory comparison. There were four bottles per treatment. The day-14 soil came from a destructive-sampling group and day-28 soil from the gas-monitoring group.

Selection: The GOLD city park soil owner covers the urban park surface soils pooled in the Linan experiment. The four prior graphs and source attestations are preserved.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ffde37bc50ff43dd4c44368d7331ec472ac0aec0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |

## Scientific And Domain Assessments

### Day-specific community marker abundance in urban park soil

evidence: supported. Targets: habitatmech:GOLD.046cccd783.

Liu and colleagues studied 0–20 cm soil from tree, shrub and herbaceous areas of six Linan parks. Eighteen field samples were pooled before the laboratory comparison. There were four bottles per treatment. The day-14 soil came from a destructive-sampling group and day-28 soil from the gas-monitoring group. At day 14 the authors found no difference from controls for either community marker under lead chloride. At day 28 the highest-dose soil had lower means than controls for both markers. The Fig. 5 letters and Results disagree about significance at day 28.

## Findings

### F1: The existing soil treatment graph lacks the corresponding community marker measurements.

minor / open / confirmed; issue key: linan-city-park-soil-ammonia-oxidation-community-markers.

The original article measured both archaeal and bacterial amoA in the same treated park soils as its gas measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the existing Linan soil graph with the day-14 null and descriptive day-28 decrease for each measured community marker.

- Retain all prior nodes and edges and the three neighboring graphs.
- Bind both day-14 nulls and both day-28 means to Fig. 5.
- Keep the day-28 statistical mismatch, measurement scale and soil replication explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/city_park.yaml; First graph, existing soil and high-dose exposure nodes | supports | The graph already records gas responses for this experiment. |
| E2 | https://castjournals.cast.org.cn/joweb/zghjkx/EN/1314918381740982374; Methods §§1.1–1.4 and Results §2.3, Fig. 5a–b, printed pp. 5663–5664. | supports | At day 14 the authors found no difference from controls for either community marker under lead chloride. At day 28 the highest-dose soil had lower means than controls for both markers. The Fig. 5 letters and Results disagree about significance at day 28. |
| E3 | https://castjournals.cast.org.cn/joweb/zghjkx/EN/1314918381740982374; Figure 5a (archaeal) and 5b (bacterial), 14- and 28-day groups and lowercase comparison letters. | supports | Both day-28 markers have lower plotted means at the highest dose and overlapping letters. |
| E4 | data/habitats/terrestrial/city_park.yaml; Native definition and GOLD source attestation | supports | The studied soil came from the vegetated parts of urban parks. |

## Limits And Additional Notes

- One pooled soil sample represented the six parks. The four treatment replicates were bottles.
- The assays measure archaeal and bacterial amoA gene abundance. Gene expression, microbial biomass, and a mechanism for the corresponding gas response remain unresolved.
- The high-dose contrast changed the whole salt; lead, chloride and solution acidity were not assigned separately.
- The plotted unit is log₁₀ copies per gram. The day-28 descriptive bar contrasts agree with the direction in the Results, although the figure’s lowercase letters overlap. The percentages compare logged values.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T165908Z-linan-city-park-soil-ammonia-oxidation-community-markers
kind: record
repository: CultureBotAI/HabitatMech
title: Ammonia-oxidizer community markers after lead chloride addition to Linan park
  soil
started_at: '2026-12-19T16:57:25.583040Z'
finished_at: '2026-12-19T16:59:08.732846Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The reviewer checked the Chinese Results against Fig. 5 and
    the native graph. A second reader independently checked panel units, means and
    group letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At day 14 the authors found no difference from controls for either community
  marker under lead chloride. At day 28 the highest-dose soil had lower means than
  controls for both markers. The Fig. 5 letters and Results disagree about significance
  at day 28.
source:
  git_revision: ffde37bc50ff43dd4c44368d7331ec472ac0aec0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: 138fe7afef72f2371232970b1497eb9a6da725afd177365eacb8b75619e14f07
    role: target
  - path: reviews/structured/20261218T000714Z-krakow-park-path-distance-and-soil-compaction/review.yaml
    sha256: 578fc6dd2565748b10002458d5ba5c5fe502a156abc54f40cc70b0e1edff8b67
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  label: city park soil
  path: data/habitats/terrestrial/city_park.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
scope:
  description: Liu and colleagues studied 0–20 cm soil from tree, shrub and herbaceous
    areas of six Linan parks. Eighteen field samples were pooled before the laboratory
    comparison. There were four bottles per treatment. The day-14 soil came from a
    destructive-sampling group and day-28 soil from the gas-monitoring group.
  selection: The GOLD city park soil owner covers the urban park surface soils pooled
    in the Linan experiment. The four prior graphs and source attestations are preserved.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/city_park.yaml
  locator: First graph, existing soil and high-dose exposure nodes
  summary: The graph already records gas responses for this experiment.
  snapshot_sha256: 4405aacfac46c502972ad351514df6a46e9a742e1f1b2af31f0081996ea25834
  accessed_at: '2026-12-19T16:59:08.732846Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://castjournals.cast.org.cn/joweb/zghjkx/EN/1314918381740982374
  locator: Methods §§1.1–1.4 and Results §2.3, Fig. 5a–b, printed pp. 5663–5664.
  summary: At day 14 the authors found no difference from controls for either community
    marker under lead chloride. At day 28 the highest-dose soil had lower means than
    controls for both markers. The Fig. 5 letters and Results disagree about significance
    at day 28.
  snapshot_sha256: 2e22c2eb892e2fa7ecf839895085f386a992316c8bef900b1cd1888e6213f53e
  accessed_at: '2026-12-19T16:59:08.732846Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://castjournals.cast.org.cn/joweb/zghjkx/EN/1314918381740982374
  locator: Figure 5a (archaeal) and 5b (bacterial), 14- and 28-day groups and lowercase
    comparison letters.
  summary: Both day-28 markers have lower plotted means at the highest dose and overlapping
    letters.
  snapshot_sha256: b02c512d874c7a991848938964dbe4f68509a5829953bb398e90bc9d0da47c75
  accessed_at: '2026-12-19T16:59:08.732846Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml
  locator: Native definition and GOLD source attestation
  summary: The studied soil came from the vegetated parts of urban parks.
  snapshot_sha256: 138fe7afef72f2371232970b1497eb9a6da725afd177365eacb8b75619e14f07
  accessed_at: '2026-12-19T16:59:08.732846Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/city_park.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/linan-city-park-soil-ammonia-oxidation-community-markers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/linan-city-park-soil-ammonia-oxidation-community-markers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/linan-city-park-soil-ammonia-oxidation-community-markers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Day-specific community marker abundance in urban park soil
  outcome: supported
  summary: Liu and colleagues studied 0–20 cm soil from tree, shrub and herbaceous
    areas of six Linan parks. Eighteen field samples were pooled before the laboratory
    comparison. There were four bottles per treatment. The day-14 soil came from a
    destructive-sampling group and day-28 soil from the gas-monitoring group. At day
    14 the authors found no difference from controls for either community marker under
    lead chloride. At day 28 the highest-dose soil had lower means than controls for
    both markers. The Fig. 5 letters and Results disagree about significance at day
    28.
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: linan-city-park-soil-ammonia-oxidation-community-markers
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing soil treatment graph lacks the corresponding community marker
    measurements.
  description: The original article measured both archaeal and bacterial amoA in the
    same treated park soils as its gas measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the existing Linan soil graph with the day-14 null and descriptive
    day-28 decrease for each measured community marker.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all prior nodes and edges and the three neighboring graphs.
  - Bind both day-14 nulls and both day-28 means to Fig. 5.
  - Keep the day-28 statistical mismatch, measurement scale and soil replication explicit.
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
limitations:
- One pooled soil sample represented the six parks. The four treatment replicates
  were bottles.
- The assays measure archaeal and bacterial amoA gene abundance. Gene expression,
  microbial biomass, and a mechanism for the corresponding gas response remain unresolved.
- The high-dose contrast changed the whole salt; lead, chloride and solution acidity
  were not assigned separately.
- The plotted unit is log₁₀ copies per gram. The day-28 descriptive bar contrasts
  agree with the direction in the Results, although the figure’s lowercase letters
  overlap. The percentages compare logged values.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T000714Z-krakow-park-path-distance-and-soil-compaction
  relationship: A preceding study review addressed the same city park soil owner.
```
