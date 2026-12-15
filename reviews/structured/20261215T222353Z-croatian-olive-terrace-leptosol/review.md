# Field erosion evidence for olive orchard Leptosol in Croatia

- Review: 20261215T222353Z-croatian-olive-terrace-leptosol
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:22:56.485669Z
- Finished UTC: 2026-12-15T22:23:53.452029Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In established olive orchards at Polača, mean soil loss from grass-covered Leptosol was 1.8 g/m² during a simulated storm. The tilled orchard lost 31.5 g/m² under the same rainfall protocol.

## Scope And Provenance

The two olive orchard management systems monitored in the 2019 Polača rainfall simulations.

Selection: The study identifies the soil as Leptosol. It tested an endpoint distinct from the glucose-amendment assay already represented for this soil class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002241 | data/habitats/terrestrial/leptosol.yaml | generated | leptosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002241 | The native validation passed. |
| overlay | passed | True | ENVO:00002241 | The native validation passed. |
| strict | passed | True | ENVO:00002241 | The native validation passed. |

## Scientific And Domain Assessments

### Influence of established land management on sediment loss under imposed rainfall

evidence: supported. Targets: ENVO:00002241.

The field team sampled eight positions per management type. Soil loss during the same 30-minute rain treatment was lower in the grass-covered orchard. Each site's management history is part of the comparison.

## Findings

### F1: The existing graph lacks a measured field erosion response for Leptosol

minor / open / confirmed; issue key: croatian-olive-terrace-leptosol.

The native owner has a glucose-addition microcosm graph. The Croatian orchard study measured soil carried from plots under imposed rain.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed comparison of grass-covered and tilled orchard Leptosol under the shared rainfall simulation.

- Retain the two orchard management systems and the within-site sampling design.
- Report sediment mass per unit area for the same 30-minute event.
- Preserve the existing microcosm graph and avoid attributing the outcome to tillage or vegetation alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/leptosol.yaml; Ontology identity and existing glucose-addition graph | supports | The native owner is Leptosol. |
| E2 | https://doi.org/10.2478/johh-2020-0033; Site and field methods on pages 329–330, erosion results on page 331, and Figure 2D | supports | The authors report significantly lower sediment loss under grass-covered olive management than in tilled olives during the same rainfall simulation. |
| E3 | https://doi.org/10.2478/johh-2020-0033; Curator transcription of the sampling design and reported sediment-loss ranges and means | supports | Mean soil loss was 1.8 and 31.5 g/m² for grass-covered and tilled orchards respectively. |

## Limits And Additional Notes

- The management systems were observed at established sites. Individual soil-loss sampling points are not independent orchard replicates.
- The comparison covers one set of simulated storms under wet initial soil conditions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T222353Z-croatian-olive-terrace-leptosol
kind: record
repository: CultureBotAI/HabitatMech
title: Field erosion evidence for olive orchard Leptosol in Croatia
started_at: '2026-12-15T22:22:56.485669Z'
finished_at: '2026-12-15T22:23:53.452029Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the soil classification, experimental area, rainfall
    protocol, management histories, group means and soil-loss contrast against the
    published methods, results and Figure 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In established olive orchards at Polača, mean soil loss from grass-covered
  Leptosol was 1.8 g/m² during a simulated storm. The tilled orchard lost 31.5 g/m²
  under the same rainfall protocol.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/leptosol.yaml
    sha256: 277ac2ebacbc36abf40c36160ac6af0f26c7884e1043dd5938a2cea7bcf72b4b
    role: target
  - path: reviews/structured/20261211T124329Z-leptosol-eutric-solonetz-rebased/review.yaml
    sha256: 97312dc19fe3fc99cac9f0b1db368ecb73f6fa33ad96caf14740931053a3099f
    role: context
targets:
- target_id: ENVO:00002241
  label: leptosol
  path: data/habitats/terrestrial/leptosol.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
scope:
  description: The two olive orchard management systems monitored in the 2019 Polača
    rainfall simulations.
  selection: The study identifies the soil as Leptosol. It tested an endpoint distinct
    from the glucose-amendment assay already represented for this soil class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002241
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/leptosol.yaml
  locator: Ontology identity and existing glucose-addition graph
  summary: The native owner is Leptosol.
  snapshot_sha256: 277ac2ebacbc36abf40c36160ac6af0f26c7884e1043dd5938a2cea7bcf72b4b
  accessed_at: '2026-12-15T22:23:53.452029Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2020-0033
  locator: Site and field methods on pages 329–330, erosion results on page 331, and
    Figure 2D
  summary: The authors report significantly lower sediment loss under grass-covered
    olive management than in tilled olives during the same rainfall simulation.
  snapshot_sha256: 8744d702e3f45ddc1e422df2a21769d1a9c9b64c33d24b5550f37b445bf895f2
  accessed_at: '2026-12-15T22:23:53.452029Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2020-0033
  locator: Curator transcription of the sampling design and reported sediment-loss
    ranges and means
  summary: Mean soil loss was 1.8 and 31.5 g/m² for grass-covered and tilled orchards
    respectively.
  snapshot_sha256: ab7900a661a1475a4485534a4c8109df59896465cad427af6d8e9ba6d268618a
  accessed_at: '2026-12-15T22:23:53.452029Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/leptosol.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/croatian-olive-terrace-leptosol/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/croatian-olive-terrace-leptosol/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/croatian-olive-terrace-leptosol/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Influence of established land management on sediment loss under imposed rainfall
  outcome: supported
  summary: The field team sampled eight positions per management type. Soil loss during
    the same 30-minute rain treatment was lower in the grass-covered orchard. Each
    site's management history is part of the comparison.
  target_ids:
  - ENVO:00002241
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: croatian-olive-terrace-leptosol
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing graph lacks a measured field erosion response for Leptosol
  description: The native owner has a glucose-addition microcosm graph. The Croatian
    orchard study measured soil carried from plots under imposed rain.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed comparison of grass-covered and tilled orchard Leptosol
    under the shared rainfall simulation.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two orchard management systems and the within-site sampling design.
  - Report sediment mass per unit area for the same 30-minute event.
  - Preserve the existing microcosm graph and avoid attributing the outcome to tillage
    or vegetation alone.
  target_ids:
  - ENVO:00002241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
limitations:
- The management systems were observed at established sites. Individual soil-loss
  sampling points are not independent orchard replicates.
- The comparison covers one set of simulated storms under wet initial soil conditions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T124329Z-leptosol-eutric-solonetz-rebased
  relationship: The earlier review examined soil incubation assays. The Croatian field
    experiment addresses a physical soil response to rainfall.
```
