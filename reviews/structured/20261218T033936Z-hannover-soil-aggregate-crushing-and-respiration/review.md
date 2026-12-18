# Aggregate disruption and carbon mineralization in German topsoils

- Review: 20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:37:46.009605Z
- Finished UTC: 2026-12-18T03:39:36.172764Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Disrupting macroaggregates increased measured respiration in three German topsoils. Four others showed no significant effect of crushing. The headspace carbon dioxide measurements support a conditional aggregate effect. Substrate accessibility is one proposed explanation.

## Scope And Provenance

One primary evidence item on the existing aggregate-occlusion and substrate-access edge, in the first of four soil graphs. Independent soil examples do not establish a match to archived organisms or sites.

Selection: The eight-edge soil synthesis includes one aggregate-access relationship supported by Schimel and Schaeffer’s review. The study directly tested disruption in field-sourced topsoils.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 42ec689f34c02e32c23548f52321030dec3999eb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Paired fractions of intact and crushed macroaggregates

evidence: supported. Targets: ENVO:00001998.

Seven topsoil variants came from six German sites. Rotthalmünster wheat Ap and grassland Ah were sampled separately. The Chorin forest material was from an Ah horizon. The study used three incubation replicates at Chorin and two at Waldstein and Steinkreuz. For the agricultural soils, independent flask and field sample counts were unspecified. Duplicate gas samples and dates represent repeated measurements. The aggregation test in Chorin was significant across sizes and at 2–4 mm (P &lt; 0.001), but nonsignificant at 4–8 mm. Neither Halle, Banteln, Waldstein nor Steinkreuz showed a significant aggregation effect. Only aggregate size differed at Steinkreuz. Figure 2 plots the cumulative crushed-minus-intact difference in CO₂-C per gram of initial soil organic carbon. The separately reported percentage of protected carbon is based on mineralization. The printed equation uses a denominator subscript H although it defines C and A in the preceding sentence. Changes in substrate access, water, nutrients, oxygen and mineral sorption were not individually measured.

## Findings

### F1: The conditional aggregate-access relationship lacks a controlled primary comparison

minor / open / confirmed; issue key: hannover-soil-aggregate-crushing-and-respiration.

One primary evidence item on the existing aggregate-occlusion and substrate-access edge, in the first of four soil graphs. Independent soil examples do not establish a match to archived organisms or sites. Disrupting macroaggregates increased measured respiration in three German topsoils. Four others showed no significant effect of crushing. The headspace carbon dioxide measurements support a conditional aggregate effect. Substrate accessibility is one proposed explanation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the intact and crushed German topsoil comparison as partial primary evidence for the existing physical access relationship.

- Only the aggregate-occlusion edge receives one new PARTIAL laboratory item.
- Preserve all previous graph content, measured units, experimental scope, state of the mineral-sorption claim, and historical events.
- Check regeneration, the new input at its commit, and native causal regressions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; First graph, mineral_occlusion_limits_organic_access | supports | One primary evidence item on the existing aggregate-occlusion and substrate-access edge, in the first of four soil graphs. Independent soil examples do not establish a match to archived organisms or sites. |
| E2 | reviews/structured/20261216T054310Z-kellogg-soil-pore-microsites/review.yaml; Kellogg F1 and its study specific limitations | supports | The Michigan experiments address pore geometry, water content and particulate matter. The aggregate-access relationship retained its synthesis citation. |
| E3 | DOI:10.2478/s11756-009-0065-z; Goebel et al. (2009), Methods pp. 443–444, Table 1 and Figures 1–2 | supports | Disrupting macroaggregates increased measured respiration in three German topsoils. Four others showed no significant effect of crushing. The headspace carbon dioxide measurements support a conditional aggregate effect. Substrate accessibility is one proposed explanation. The aggregation test in Chorin was significant across sizes and at 2–4 mm (P &lt; 0.001), but nonsignificant at 4–8 mm. Neither Halle, Banteln, Waldstein nor Steinkreuz showed a significant aggregation effect. Only aggregate size differed at Steinkreuz. |

## Limits And Additional Notes

- Figure 2 plots the cumulative crushed-minus-intact difference in CO₂-C per gram of initial soil organic carbon. The separately reported percentage of protected carbon is based on mineralization. The printed equation uses a denominator subscript H although it defines C and A in the preceding sentence. Changes in substrate access, water, nutrients, oxygen and mineral sorption were not individually measured.
- Seven topsoil variants came from six German sites. Rotthalmünster wheat Ap and grassland Ah were sampled separately. The Chorin forest material was from an Ah horizon. The study used three incubation replicates at Chorin and two at Waldstein and Steinkreuz. For the agricultural soils, independent flask and field sample counts were unspecified. Duplicate gas samples and dates represent repeated measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T033936Z-hannover-soil-aggregate-crushing-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Aggregate disruption and carbon mineralization in German topsoils
started_at: '2026-12-18T03:37:46.009605Z'
finished_at: '2026-12-18T03:39:36.172764Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original methods, results, graphs and
    prior native review. A second reader independently checked measurement scope,
    the soil and size comparisons, significance and sample units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Disrupting macroaggregates increased measured respiration in three German
  topsoils. Four others showed no significant effect of crushing. The headspace carbon
  dioxide measurements support a conditional aggregate effect. Substrate accessibility
  is one proposed explanation.
source:
  git_revision: 42ec689f34c02e32c23548f52321030dec3999eb
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 80a985506d255b36e12ef46394a9cdd07a6d484c4d376cc3ca7753de67d5250e
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261216T054310Z-kellogg-soil-pore-microsites/review.yaml
    sha256: e578efc6309fcc54b1e7e36385663b4508e172fe66ff0315c6c81347f76c4f57
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: One primary evidence item on the existing aggregate-occlusion and substrate-access
    edge, in the first of four soil graphs. Independent soil examples do not establish
    a match to archived organisms or sites.
  selection: The eight-edge soil synthesis includes one aggregate-access relationship
    supported by Schimel and Schaeffer’s review. The study directly tested disruption
    in field-sourced topsoils.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: First graph, mineral_occlusion_limits_organic_access
  summary: One primary evidence item on the existing aggregate-occlusion and substrate-access
    edge, in the first of four soil graphs. Independent soil examples do not establish
    a match to archived organisms or sites.
  snapshot_sha256: 999467b0d1e2b332248008fe696458944cb1dcd11542a306b67645e49a4a4613
  accessed_at: '2026-12-18T03:39:36.172764Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261216T054310Z-kellogg-soil-pore-microsites/review.yaml
  locator: Kellogg F1 and its study specific limitations
  summary: The Michigan experiments address pore geometry, water content and particulate
    matter. The aggregate-access relationship retained its synthesis citation.
  snapshot_sha256: e578efc6309fcc54b1e7e36385663b4508e172fe66ff0315c6c81347f76c4f57
  accessed_at: '2026-12-18T03:39:36.172764Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.2478/s11756-009-0065-z
  locator: Goebel et al. (2009), Methods pp. 443–444, Table 1 and Figures 1–2
  summary: Disrupting macroaggregates increased measured respiration in three German
    topsoils. Four others showed no significant effect of crushing. The headspace
    carbon dioxide measurements support a conditional aggregate effect. Substrate
    accessibility is one proposed explanation. The aggregation test in Chorin was
    significant across sizes and at 2–4 mm (P < 0.001), but nonsignificant at 4–8
    mm. Neither Halle, Banteln, Waldstein nor Steinkreuz showed a significant aggregation
    effect. Only aggregate size differed at Steinkreuz.
  snapshot_sha256: dfabd96abab733a23846b71a56710d8998e4b618211704e9c15858be0e36aac3
  accessed_at: '2026-12-18T03:39:36.172764Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hannover-soil-aggregate-crushing-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hannover-soil-aggregate-crushing-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hannover-soil-aggregate-crushing-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Paired fractions of intact and crushed macroaggregates
  outcome: supported
  summary: Seven topsoil variants came from six German sites. Rotthalmünster wheat
    Ap and grassland Ah were sampled separately. The Chorin forest material was from
    an Ah horizon. The study used three incubation replicates at Chorin and two at
    Waldstein and Steinkreuz. For the agricultural soils, independent flask and field
    sample counts were unspecified. Duplicate gas samples and dates represent repeated
    measurements. The aggregation test in Chorin was significant across sizes and
    at 2–4 mm (P < 0.001), but nonsignificant at 4–8 mm. Neither Halle, Banteln, Waldstein
    nor Steinkreuz showed a significant aggregation effect. Only aggregate size differed
    at Steinkreuz. Figure 2 plots the cumulative crushed-minus-intact difference in
    CO₂-C per gram of initial soil organic carbon. The separately reported percentage
    of protected carbon is based on mineralization. The printed equation uses a denominator
    subscript H although it defines C and A in the preceding sentence. Changes in
    substrate access, water, nutrients, oxygen and mineral sorption were not individually
    measured.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hannover-soil-aggregate-crushing-and-respiration
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The conditional aggregate-access relationship lacks a controlled primary
    comparison
  description: One primary evidence item on the existing aggregate-occlusion and substrate-access
    edge, in the first of four soil graphs. Independent soil examples do not establish
    a match to archived organisms or sites. Disrupting macroaggregates increased measured
    respiration in three German topsoils. Four others showed no significant effect
    of crushing. The headspace carbon dioxide measurements support a conditional aggregate
    effect. Substrate accessibility is one proposed explanation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the intact and crushed German topsoil comparison as partial primary
    evidence for the existing physical access relationship.
  finding_ids:
  - F1
  acceptance_checks:
  - Only the aggregate-occlusion edge receives one new PARTIAL laboratory item.
  - Preserve all previous graph content, measured units, experimental scope, state
    of the mineral-sorption claim, and historical events.
  - Check regeneration, the new input at its commit, and native causal regressions.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- Figure 2 plots the cumulative crushed-minus-intact difference in CO₂-C per gram
  of initial soil organic carbon. The separately reported percentage of protected
  carbon is based on mineralization. The printed equation uses a denominator subscript
  H although it defines C and A in the preceding sentence. Changes in substrate access,
  water, nutrients, oxygen and mineral sorption were not individually measured.
- Seven topsoil variants came from six German sites. Rotthalmünster wheat Ap and grassland
  Ah were sampled separately. The Chorin forest material was from an Ah horizon. The
  study used three incubation replicates at Chorin and two at Waldstein and Steinkreuz.
  For the agricultural soils, independent flask and field sample counts were unspecified.
  Duplicate gas samples and dates represent repeated measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T054310Z-kellogg-soil-pore-microsites
  relationship: The Kellogg review added pore imaging and local water observations.
    This study addresses separate aggregate-crushing evidence.
```
