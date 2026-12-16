# Recently fixed ryegrass carbon entered phospholipids in root-adhering soil

- Review: 20261216T101824Z-ryegrass-rhizosphere-carbon-flow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:16:20.639160Z
- Finished UTC: 2026-12-16T10:18:24.147853Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One day after an isotope pulse to ryegrass, two soil phospholipids showed greater carbon-13 enrichment near the roots than in the detached fraction. Enrichment in the root-adhering soil declined over the following week.

## Scope And Provenance

Butler and colleagues traced carbon fixed by greenhouse-grown annual ryegrass into lipids of its root-associated soil. For the first pulse they labeled plants 41 days after germination. Soil that stayed on the roots after shaking comprised about one fifth of the initial root–soil mass and was collected separately from the detached fraction. Four labeled plants were sampled at each date, with unlabeled plants providing background isotope values.

Selection: The GOLD record represents soil directly influenced by living plant roots. The investigators collected their measured soil while it remained attached to living ryegrass root systems.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.067f7f5e2a | data/habitats/host_associated/soil__1a78b418.yaml | generated | rhizosphere soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |

## Scientific And Domain Assessments

### Transfer of recently assimilated plant carbon into phospholipids of rhizosphere soil

evidence: supported. Targets: habitatmech:GOLD.067f7f5e2a.

Butler and colleagues traced carbon fixed by greenhouse-grown annual ryegrass into lipids of its root-associated soil. For the first pulse they labeled plants 41 days after germination. Soil that stayed on the roots after shaking comprised about one fifth of the initial root–soil mass and was collected separately from the detached fraction. Four labeled plants were sampled at each date, with unlabeled plants providing background isotope values. One day after the first pulse, the 18:2ω6,9 and 16:0 phospholipid fatty acids in the root-adhering soil were significantly more enriched in carbon-13 than the corresponding lipids in the detached soil fraction (Figure 2a). Both lipids retained a significant difference between fractions at day eight. During the first pulse-chase, the carbon isotope values of both 18:2ω6,9 and 16:0 in the rhizosphere fell significantly between days one and eight (Figure 2a–b). These measurements trace recently fixed carbon into community lipids; changes in their isotope ratios do not directly quantify an absolute carbon loss from the soil. The rhizosphere was operationally defined by root adherence. The authors considered incomplete separation and high root density possible reasons for overlap with the detached soil fraction. Individual phospholipids do not uniquely identify the organisms that assimilated the label.

## Findings

### F1: The greenhouse ryegrass tracer study resolves carbon flow into phospholipids in living-root-associated soil

minor / open / confirmed; issue key: ryegrass-rhizosphere-carbon-flow.

Butler and colleagues traced carbon fixed by greenhouse-grown annual ryegrass into lipids of its root-associated soil. For the first pulse they labeled plants 41 days after germination. Soil that stayed on the roots after shaking comprised about one fifth of the initial root–soil mass and was collected separately from the detached fraction. Four labeled plants were sampled at each date, with unlabeled plants providing background isotope values. One day after the first pulse, the 18:2ω6,9 and 16:0 phospholipid fatty acids in the root-adhering soil were significantly more enriched in carbon-13 than the corresponding lipids in the detached soil fraction (Figure 2a). Both lipids retained a significant difference between fractions at day eight. During the first pulse-chase, the carbon isotope values of both 18:2ω6,9 and 16:0 in the rhizosphere fell significantly between days one and eight (Figure 2a–b). These measurements trace recently fixed carbon into community lipids; changes in their isotope ratios do not directly quantify an absolute carbon loss from the soil. The rhizosphere was operationally defined by root adherence. The authors considered incomplete separation and high root density possible reasons for overlap with the detached soil fraction. Individual phospholipids do not uniquely identify the organisms that assimilated the label.

## Recommended Actions And Acceptance Checks

### ACT1

Add the first ryegrass pulse-chase and its measured transfer of recent photosynthate into root-adhering soil lipids.

- Check the root-adhering fraction, plant age, sample replication and unlabeled controls against the original methods.
- Confirm the day-one compartment comparison and day-one to day-eight change in both lipid signals in Figure 2a–b.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__1a78b418.yaml; Native identity and source attestation | supports | The GOLD record represents soil directly influenced by living plant roots. The investigators collected their measured soil while it remained attached to living ryegrass root systems. |
| E2 | https://doi.org/10.1128/AEM.69.11.6793-6800.2003; Materials and Methods, soil separation and isotope labeling; Results, Figure 2a–b and its statistical annotations. | supports | The original article traces plant-derived carbon into phospholipids of the root-adhering soil and reports significant within-fraction changes across two sampling dates. |

## Limits And Additional Notes

- The rhizosphere was operationally defined by root adherence. The authors considered incomplete separation and high root density possible reasons for overlap with the detached soil fraction. Individual phospholipids do not uniquely identify the organisms that assimilated the label.
- The first pulse is distinct from the second experiment nine days later. Tracer enrichment describes this greenhouse system and does not quantify field-scale carbon sequestration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T101824Z-ryegrass-rhizosphere-carbon-flow
kind: record
repository: CultureBotAI/HabitatMech
title: Recently fixed ryegrass carbon entered phospholipids in root-adhering soil
started_at: '2026-12-16T10:16:20.639160Z'
finished_at: '2026-12-16T10:18:24.147853Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the complete primary article and checked both panels and
    the significance annotations of Figure 2 against the authors’ operational soil
    fractions and interpretation of the lipid markers.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: One day after an isotope pulse to ryegrass, two soil phospholipids showed
  greater carbon-13 enrichment near the roots than in the detached fraction. Enrichment
  in the root-adhering soil declined over the following week.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__1a78b418.yaml
    sha256: e0c4f74d9bf7d8cc348b284d2ed9a5db6d097f75611498b47af347a033b140ec
    role: target
  - path: reviews/structured/20261211T123955Z-rhizosphere-soil-graph-rebased/review.yaml
    sha256: 9bc610530bfb2687054a0b8f5c3caa8fb65316b99f4073ff398afa159bee5c85
    role: context
targets:
- target_id: habitatmech:GOLD.067f7f5e2a
  label: rhizosphere soil
  path: data/habitats/host_associated/soil__1a78b418.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
scope:
  description: Butler and colleagues traced carbon fixed by greenhouse-grown annual
    ryegrass into lipids of its root-associated soil. For the first pulse they labeled
    plants 41 days after germination. Soil that stayed on the roots after shaking
    comprised about one fifth of the initial root–soil mass and was collected separately
    from the detached fraction. Four labeled plants were sampled at each date, with
    unlabeled plants providing background isotope values.
  selection: The GOLD record represents soil directly influenced by living plant roots.
    The investigators collected their measured soil while it remained attached to
    living ryegrass root systems.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.067f7f5e2a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__1a78b418.yaml
  locator: Native identity and source attestation
  summary: The GOLD record represents soil directly influenced by living plant roots.
    The investigators collected their measured soil while it remained attached to
    living ryegrass root systems.
  snapshot_sha256: e0c4f74d9bf7d8cc348b284d2ed9a5db6d097f75611498b47af347a033b140ec
  accessed_at: '2026-12-16T10:18:24.147853Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.11.6793-6800.2003
  locator: Materials and Methods, soil separation and isotope labeling; Results, Figure
    2a–b and its statistical annotations.
  summary: The original article traces plant-derived carbon into phospholipids of
    the root-adhering soil and reports significant within-fraction changes across
    two sampling dates.
  snapshot_sha256: 1b5ea7d89871f8869c7b0c41def136d68b3d0a22a30c5139a33a94060dfbcf1f
  accessed_at: '2026-12-16T10:18:24.147853Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__1a78b418.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/ryegrass-rhizosphere-carbon-flow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/ryegrass-rhizosphere-carbon-flow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/ryegrass-rhizosphere-carbon-flow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Transfer of recently assimilated plant carbon into phospholipids of rhizosphere
    soil
  outcome: supported
  summary: Butler and colleagues traced carbon fixed by greenhouse-grown annual ryegrass
    into lipids of its root-associated soil. For the first pulse they labeled plants
    41 days after germination. Soil that stayed on the roots after shaking comprised
    about one fifth of the initial root–soil mass and was collected separately from
    the detached fraction. Four labeled plants were sampled at each date, with unlabeled
    plants providing background isotope values. One day after the first pulse, the
    18:2ω6,9 and 16:0 phospholipid fatty acids in the root-adhering soil were significantly
    more enriched in carbon-13 than the corresponding lipids in the detached soil
    fraction (Figure 2a). Both lipids retained a significant difference between fractions
    at day eight. During the first pulse-chase, the carbon isotope values of both
    18:2ω6,9 and 16:0 in the rhizosphere fell significantly between days one and eight
    (Figure 2a–b). These measurements trace recently fixed carbon into community lipids;
    changes in their isotope ratios do not directly quantify an absolute carbon loss
    from the soil. The rhizosphere was operationally defined by root adherence. The
    authors considered incomplete separation and high root density possible reasons
    for overlap with the detached soil fraction. Individual phospholipids do not uniquely
    identify the organisms that assimilated the label.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: ryegrass-rhizosphere-carbon-flow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The greenhouse ryegrass tracer study resolves carbon flow into phospholipids
    in living-root-associated soil
  description: Butler and colleagues traced carbon fixed by greenhouse-grown annual
    ryegrass into lipids of its root-associated soil. For the first pulse they labeled
    plants 41 days after germination. Soil that stayed on the roots after shaking
    comprised about one fifth of the initial root–soil mass and was collected separately
    from the detached fraction. Four labeled plants were sampled at each date, with
    unlabeled plants providing background isotope values. One day after the first
    pulse, the 18:2ω6,9 and 16:0 phospholipid fatty acids in the root-adhering soil
    were significantly more enriched in carbon-13 than the corresponding lipids in
    the detached soil fraction (Figure 2a). Both lipids retained a significant difference
    between fractions at day eight. During the first pulse-chase, the carbon isotope
    values of both 18:2ω6,9 and 16:0 in the rhizosphere fell significantly between
    days one and eight (Figure 2a–b). These measurements trace recently fixed carbon
    into community lipids; changes in their isotope ratios do not directly quantify
    an absolute carbon loss from the soil. The rhizosphere was operationally defined
    by root adherence. The authors considered incomplete separation and high root
    density possible reasons for overlap with the detached soil fraction. Individual
    phospholipids do not uniquely identify the organisms that assimilated the label.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the first ryegrass pulse-chase and its measured transfer of recent
    photosynthate into root-adhering soil lipids.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the root-adhering fraction, plant age, sample replication and unlabeled
    controls against the original methods.
  - Confirm the day-one compartment comparison and day-one to day-eight change in
    both lipid signals in Figure 2a–b.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
limitations:
- The rhizosphere was operationally defined by root adherence. The authors considered
  incomplete separation and high root density possible reasons for overlap with the
  detached soil fraction. Individual phospholipids do not uniquely identify the organisms
  that assimilated the label.
- The first pulse is distinct from the second experiment nine days later. Tracer enrichment
  describes this greenhouse system and does not quantify field-scale carbon sequestration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123955Z-rhizosphere-soil-graph-rebased
  relationship: The earlier graph reports a bacterial diversity response to root detritus
    in oat rhizosphere soil. This greenhouse experiment follows carbon from living
    ryegrass into soil lipids.
```
