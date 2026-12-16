# Winter net ammonification under natural snow treatments in a Davos Cambisol

- Review: 20261216T101719Z-davos-cambisol-snow-ammonification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:15:10.904587Z
- Finished UTC: 2026-12-16T10:17:19.430737Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE). The authors calculated the winter increment in extractable ammonium-N from initially analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out.

## Scope And Provenance

In winter 1999–2000 Rixen et al. manipulated snow cover over a subalpine meadow Cambisol near Davos, Switzerland. The soil had a 10-cm organic-rich surface horizon. The selected arms had natural snow compacted by a grooming vehicle and natural snow left uncompacted. The three compacted treatments were randomized within blocks. The untouched plots were distributed around the treated area.

Selection: The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO source has one taxon assertion. The authors explicitly identify the field soil as a Cambisol. This is an independent environmental example; the PREGO assertion provides no organism-specific attribution for the result.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 25c3d2e08cccb26f029828f3441c52c8011ef0d7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002235 | The native validation passed. |
| overlay | passed | True | ENVO:00002235 | The native validation passed. |
| strict | passed | True | ENVO:00002235 | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal net ammonification measured in field-incubated Cambisol

evidence: supported. Targets: ENVO:00002235.

Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE). The authors calculated the winter increment in extractable ammonium-N from initially analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out. This is net accumulation of ammonium-N over the incubation period. The bags excluded plant uptake and constrained exchange with surrounding soil. The four-treatment omnibus test was F(3,15) = 14.5, P &lt; 0.001. The compacted versus uncompacted comparison also differed in plot placement, snow thickness and snow density. Gross mineralization, taxon contributions and a daily flux were not measured by this endpoint.

## Findings

### F1: Cambisol lacks direct field evidence for winter net ammonification under natural snow treatments

minor / open / confirmed; issue key: davos-cambisol-snow-ammonification.

The prior graphs cover lead extractability in amended washed soil and carbon stocks under long-term fertilization at Czech sites. The present comparison concerns winter net ammonification at Davos. The Czech review’s existing finding retains its recorded status. Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE). The authors calculated the winter increment in extractable ammonium-N from initially analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Davos in situ winter net ammonification comparison beneath compacted and uncompacted natural snow.

- Confirm Cambisol classification, sampled horizon, winter exposure, denominator, net assay and uncertainty against the original.
- Distinguish the plot allocation and the omnibus test from the two selected means.
- Preserve both earlier graphs, PREGO attestation, soil grounding and earlier histories. Verify the projected record, forced canary, strict record, complete overlay set and native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cambisol.yaml; Grounded soil-class owner, existing two graphs and original attestation | supports | The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO source has one taxon assertion. The authors explicitly identify the field soil as a Cambisol. This is an independent environmental example; the PREGO assertion provides no organism-specific attribution for the result. |
| E2 | ENVO:00002235; Exact ontology, PREGO habitat, taxon assertion and path lock | supports | The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO source has one taxon assertion. The authors explicitly identify the field soil as a Cambisol. This is an independent environmental example; the PREGO assertion provides no organism-specific attribution for the result. |
| E3 | reviews/structured/20261215T233312Z-czech-cambisol-field-fertilization/review.yaml; Czech fertilization study on the same native soil class | supports | The prior graphs cover lead extractability in amended washed soil and carbon stocks under long-term fertilization at Czech sites. The present comparison concerns winter net ammonification at Davos. The Czech review’s existing finding retains its recorded status. |
| E4 | https://doi.org/10.1657/1523-0430%2807-044%29%5BRIXEN%5D2.0.CO%3B2; Original experimental design, p. 569, Figure 1, and soil nitrogen dynamics, p. 570; digest of original | supports | In winter 1999–2000 Rixen et al. manipulated snow cover over a subalpine meadow Cambisol near Davos, Switzerland. The soil had a 10-cm organic-rich surface horizon. The selected arms had natural snow compacted by a grooming vehicle and natural snow left uncompacted. The three compacted treatments were randomized within blocks. The untouched plots were distributed around the treated area. Forty plots formed four arms of ten plots. Methods describe one topsoil core collected per plot, with half the 40 samples analyzed initially and half returned in bags. The paper does not give an exact final bag count for each arm. Its separately reported five plots per treatment for soil-temperature sensors cannot establish the nitrogen endpoint denominator. |
| E5 | https://doi.org/10.1657/1523-0430%2807-044%29%5BRIXEN%5D2.0.CO%3B2; Figure 4, accompanying Results and four-treatment analysis, p. 571; digest of original | supports | Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE). The authors calculated the winter increment in extractable ammonium-N from initially analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out. This is net accumulation of ammonium-N over the incubation period. The bags excluded plant uptake and constrained exchange with surrounding soil. The four-treatment omnibus test was F(3,15) = 14.5, P &lt; 0.001. The compacted versus uncompacted comparison also differed in plot placement, snow thickness and snow density. Gross mineralization, taxon contributions and a daily flux were not measured by this endpoint. |

## Limits And Additional Notes

- Forty plots formed four arms of ten plots. Methods describe one topsoil core collected per plot, with half the 40 samples analyzed initially and half returned in bags. The paper does not give an exact final bag count for each arm. Its separately reported five plots per treatment for soil-temperature sensors cannot establish the nitrogen endpoint denominator.
- This is net accumulation of ammonium-N over the incubation period. The bags excluded plant uptake and constrained exchange with surrounding soil. The four-treatment omnibus test was F(3,15) = 14.5, P &lt; 0.001. The compacted versus uncompacted comparison also differed in plot placement, snow thickness and snow density. Gross mineralization, taxon contributions and a daily flux were not measured by this endpoint.
- The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO source has one taxon assertion. The authors explicitly identify the field soil as a Cambisol. This is an independent environmental example; the PREGO assertion provides no organism-specific attribution for the result.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T101719Z-davos-cambisol-snow-ammonification
kind: record
repository: CultureBotAI/HabitatMech
title: Winter net ammonification under natural snow treatments in a Davos Cambisol
started_at: '2026-12-16T10:15:10.904587Z'
finished_at: '2026-12-16T10:17:19.430737Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original site description, snow allocation,
    nitrogen Methods, results and Figure 4 caption. Source-specific native inputs,
    current study graphs and finding lineage were checked separately.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted
  natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE).
  The authors calculated the winter increment in extractable ammonium-N from initially
  analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out.
source:
  git_revision: 25c3d2e08cccb26f029828f3441c52c8011ef0d7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: 985bbbafac40e56c303bb4efac3d57584a21c637ed9604aabef75059d89b1b61
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
targets:
- target_id: ENVO:00002235
  label: cambisol
  path: data/habitats/terrestrial/cambisol.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
scope:
  description: In winter 1999–2000 Rixen et al. manipulated snow cover over a subalpine
    meadow Cambisol near Davos, Switzerland. The soil had a 10-cm organic-rich surface
    horizon. The selected arms had natural snow compacted by a grooming vehicle and
    natural snow left uncompacted. The three compacted treatments were randomized
    within blocks. The untouched plots were distributed around the treated area.
  selection: The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO
    source has one taxon assertion. The authors explicitly identify the field soil
    as a Cambisol. This is an independent environmental example; the PREGO assertion
    provides no organism-specific attribution for the result.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002235
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cambisol.yaml
  locator: Grounded soil-class owner, existing two graphs and original attestation
  summary: The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO
    source has one taxon assertion. The authors explicitly identify the field soil
    as a Cambisol. This is an independent environmental example; the PREGO assertion
    provides no organism-specific attribution for the result.
  snapshot_sha256: 985bbbafac40e56c303bb4efac3d57584a21c637ed9604aabef75059d89b1b61
  accessed_at: '2026-12-16T10:17:19.430737Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: ENVO:00002235
  locator: Exact ontology, PREGO habitat, taxon assertion and path lock
  summary: The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO
    source has one taxon assertion. The authors explicitly identify the field soil
    as a Cambisol. This is an independent environmental example; the PREGO assertion
    provides no organism-specific attribution for the result.
  snapshot_sha256: 3073dd596203a896e46bb4da22e20d4d9f08dc97b4194dac230a66bb7a7aceb8
  accessed_at: '2026-12-16T10:17:19.430737Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261215T233312Z-czech-cambisol-field-fertilization/review.yaml
  locator: Czech fertilization study on the same native soil class
  summary: The prior graphs cover lead extractability in amended washed soil and carbon
    stocks under long-term fertilization at Czech sites. The present comparison concerns
    winter net ammonification at Davos. The Czech review’s existing finding retains
    its recorded status.
  snapshot_sha256: cd354e85fcd6f742c79ec69fc2258ee5e9b801881758461eaca97360fc02d6e6
  accessed_at: '2026-12-16T10:17:19.430737Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430%2807-044%29%5BRIXEN%5D2.0.CO%3B2
  locator: Original experimental design, p. 569, Figure 1, and soil nitrogen dynamics,
    p. 570; digest of original
  summary: In winter 1999–2000 Rixen et al. manipulated snow cover over a subalpine
    meadow Cambisol near Davos, Switzerland. The soil had a 10-cm organic-rich surface
    horizon. The selected arms had natural snow compacted by a grooming vehicle and
    natural snow left uncompacted. The three compacted treatments were randomized
    within blocks. The untouched plots were distributed around the treated area. Forty
    plots formed four arms of ten plots. Methods describe one topsoil core collected
    per plot, with half the 40 samples analyzed initially and half returned in bags.
    The paper does not give an exact final bag count for each arm. Its separately
    reported five plots per treatment for soil-temperature sensors cannot establish
    the nitrogen endpoint denominator.
  snapshot_sha256: 0d609a9cd6b10ea614efb6f7fd1ca04faa5594f9de0614e3a9a20c1db3333d1d
  accessed_at: '2026-12-16T10:17:19.430737Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430%2807-044%29%5BRIXEN%5D2.0.CO%3B2
  locator: Figure 4, accompanying Results and four-treatment analysis, p. 571; digest
    of original
  summary: Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted
    natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE).
    The authors calculated the winter increment in extractable ammonium-N from initially
    analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out.
    This is net accumulation of ammonium-N over the incubation period. The bags excluded
    plant uptake and constrained exchange with surrounding soil. The four-treatment
    omnibus test was F(3,15) = 14.5, P < 0.001. The compacted versus uncompacted comparison
    also differed in plot placement, snow thickness and snow density. Gross mineralization,
    taxon contributions and a daily flux were not measured by this endpoint.
  snapshot_sha256: 0d609a9cd6b10ea614efb6f7fd1ca04faa5594f9de0614e3a9a20c1db3333d1d
  accessed_at: '2026-12-16T10:17:19.430737Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cambisol.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/davos-cambisol-snow-ammonification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/davos-cambisol-snow-ammonification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/davos-cambisol-snow-ammonification/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal net ammonification measured in field-incubated Cambisol
  outcome: supported
  summary: Winter net ammonification averaged 45.9 ± 0.5 mg N/kg dry soil under compacted
    natural snow and 38.4 ± 1.6 mg N/kg under uncompacted natural snow (means ± SE).
    The authors calculated the winter increment in extractable ammonium-N from initially
    analyzed soil and cores incubated in buried bags from 1 December 1999 until melt-out.
    This is net accumulation of ammonium-N over the incubation period. The bags excluded
    plant uptake and constrained exchange with surrounding soil. The four-treatment
    omnibus test was F(3,15) = 14.5, P < 0.001. The compacted versus uncompacted comparison
    also differed in plot placement, snow thickness and snow density. Gross mineralization,
    taxon contributions and a daily flux were not measured by this endpoint.
  target_ids:
  - ENVO:00002235
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: davos-cambisol-snow-ammonification
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Cambisol lacks direct field evidence for winter net ammonification under
    natural snow treatments
  description: The prior graphs cover lead extractability in amended washed soil and
    carbon stocks under long-term fertilization at Czech sites. The present comparison
    concerns winter net ammonification at Davos. The Czech review’s existing finding
    retains its recorded status. Winter net ammonification averaged 45.9 ± 0.5 mg
    N/kg dry soil under compacted natural snow and 38.4 ± 1.6 mg N/kg under uncompacted
    natural snow (means ± SE). The authors calculated the winter increment in extractable
    ammonium-N from initially analyzed soil and cores incubated in buried bags from
    1 December 1999 until melt-out.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Davos in situ winter net ammonification comparison beneath
    compacted and uncompacted natural snow.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm Cambisol classification, sampled horizon, winter exposure, denominator,
    net assay and uncertainty against the original.
  - Distinguish the plot allocation and the omnibus test from the two selected means.
  - Preserve both earlier graphs, PREGO attestation, soil grounding and earlier histories.
    Verify the projected record, forced canary, strict record, complete overlay set
    and native history.
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
limitations:
- Forty plots formed four arms of ten plots. Methods describe one topsoil core collected
  per plot, with half the 40 samples analyzed initially and half returned in bags.
  The paper does not give an exact final bag count for each arm. Its separately reported
  five plots per treatment for soil-temperature sensors cannot establish the nitrogen
  endpoint denominator.
- This is net accumulation of ammonium-N over the incubation period. The bags excluded
  plant uptake and constrained exchange with surrounding soil. The four-treatment
  omnibus test was F(3,15) = 14.5, P < 0.001. The compacted versus uncompacted comparison
  also differed in plot placement, snow thickness and snow density. Gross mineralization,
  taxon contributions and a daily flux were not measured by this endpoint.
- The soil ontology record is grounded to ENVO:00002235. Its frozen PREGO source has
  one taxon assertion. The authors explicitly identify the field soil as a Cambisol.
  This is an independent environmental example; the PREGO assertion provides no organism-specific
  attribution for the result.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T233312Z-czech-cambisol-field-fertilization
  relationship: The Czech trial concerned long-term carbon measurements under fertilizer
    treatments.
```
