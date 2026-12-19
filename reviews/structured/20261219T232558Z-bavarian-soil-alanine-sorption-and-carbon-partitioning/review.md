# Respiration and microbial retention of sorbed alanine in a Bavarian Luvisol

- Review: 20261219T232558Z-bavarian-soil-alanine-sorption-and-carbon-partitioning
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T23:23:07.412271Z
- Finished UTC: 2026-12-19T23:25:58.272577Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In microcosms of a Bavarian agricultural soil, pre-sorbed alanine produced a lower initial peak of labelled carbon dioxide than alanine added in solution. More of its C-2 label was recovered in the operational microbial biomass pool on days 1, 3 and 10.

## Scope And Provenance

Carbon allocation in microcosms containing topsoil from one cultivated Luvisol in northern Bavaria.

Selection: Both experimental treatments contained living field-derived soil. The experiment compared alternative delivery forms of the same amino acid and measured its carbon in gas and microbial biomass.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 41c437952cc6254786c91ca54d00d0ba7d634b2f.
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

### How did the initial form of alanine affect respiration and biomass tracer recovery in this soil?

evidence: supported. Targets: ENVO:00001998.

Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon soil from one cultivated loamy Luvisol in northern Bavaria. One treatment received alanine in solution. The other received alanine pre-sorbed to a prepared fraction of soil from the same site. Both were incubated with living soil. Separate tracers labelled carbon positions 1, 2 and 3. Figure 1 and Results §3.1. Maximum rates of labelled carbon dioxide release over the first six hours were four to five times higher when alanine was added in solution. For its carboxyl carbon (C-1), the maxima were approximately 22% of applied tracer per hour for dissolved alanine and 4% per hour for the pre-sorbed treatment. Figure 3 and Results §3.3. The tracer recovered in the operational microbial biomass pool from pre-sorbed alanine C-2 was nearly four times the recovery from dissolved alanine C-2 on days 1 and 3. The authors describe a roughly twofold difference on day 10. Biomass tracer was estimated from the difference between fumigated and unfumigated extracts, with an extraction correction. Figure 3 expresses this pool as a percentage of applied tracer. Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors estimated carbon use efficiency from biomass tracer divided by the sum of biomass tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment yielded estimates 20–60% higher than the solution treatment. The study detected no corresponding difference for C-1.

## Findings

### F1: A soil tracer comparison separates early respiration from microbial biomass retention

minor / open / confirmed; issue key: bavarian-soil-alanine-sorption-and-carbon-partitioning.

Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon soil from one cultivated loamy Luvisol in northern Bavaria. One treatment received alanine in solution. The other received alanine pre-sorbed to a prepared fraction of soil from the same site. Both were incubated with living soil. Separate tracers labelled carbon positions 1, 2 and 3. Figure 1 and Results §3.1. Maximum rates of labelled carbon dioxide release over the first six hours were four to five times higher when alanine was added in solution. For its carboxyl carbon (C-1), the maxima were approximately 22% of applied tracer per hour for dissolved alanine and 4% per hour for the pre-sorbed treatment. Figure 3 and Results §3.3. The tracer recovered in the operational microbial biomass pool from pre-sorbed alanine C-2 was nearly four times the recovery from dissolved alanine C-2 on days 1 and 3. The authors describe a roughly twofold difference on day 10. Biomass tracer was estimated from the difference between fumigated and unfumigated extracts, with an extraction correction. Figure 3 expresses this pool as a percentage of applied tracer. Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors estimated carbon use efficiency from biomass tracer divided by the sum of biomass tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment yielded estimates 20–60% higher than the solution treatment. The study detected no corresponding difference for C-1.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Luvisol alanine experiment with its early respiration rate, microbial biomass tracer recovery and calculated carbon use efficiency.

- Check the soil horizon and the preparation of both treatments.
- Verify carbon position, endpoint, time and denominator in Figures 1, 3 and 4.
- Retain the previous seven graphs and their history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil.yaml; Native identity and source attestation | supports | Both experimental treatments contained living field-derived soil. The experiment compared alternative delivery forms of the same amino acid and measured its carbon in gas and microbial biomass. |
| E2 | https://doi.org/10.1016/j.geoderma.2017.01.016; Methods §§2.1–2.3 and Table 1, soil and tracer treatments. | supports | Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon soil from one cultivated loamy Luvisol in northern Bavaria. One treatment received alanine in solution. The other received alanine pre-sorbed to a prepared fraction of soil from the same site. Both were incubated with living soil. Separate tracers labelled carbon positions 1, 2 and 3. |
| E3 | https://doi.org/10.1016/j.geoderma.2017.01.016; Figure 1 and §3.1, early position-specific respiration rates. | supports | Figure 1 and Results §3.1. Maximum rates of labelled carbon dioxide release over the first six hours were four to five times higher when alanine was added in solution. For its carboxyl carbon (C-1), the maxima were approximately 22% of applied tracer per hour for dissolved alanine and 4% per hour for the pre-sorbed treatment. |
| E4 | https://doi.org/10.1016/j.geoderma.2017.01.016; Figure 3 and §§2.4.3 and 3.3, fumigation-extractable microbial tracer. | supports | Figure 3 and Results §3.3. The tracer recovered in the operational microbial biomass pool from pre-sorbed alanine C-2 was nearly four times the recovery from dissolved alanine C-2 on days 1 and 3. The authors describe a roughly twofold difference on day 10. Biomass tracer was estimated from the difference between fumigated and unfumigated extracts, with an extraction correction. Figure 3 expresses this pool as a percentage of applied tracer. |
| E5 | https://doi.org/10.1016/j.geoderma.2017.01.016; Figure 4 and §§2.5 and 4.3, calculated position-specific carbon use efficiency. | supports | Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors estimated carbon use efficiency from biomass tracer divided by the sum of biomass tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment yielded estimates 20–60% higher than the solution treatment. The study detected no corresponding difference for C-1. |

## Limits And Additional Notes

- The soil came from one agricultural topsoil. The pre-sorbed treatment combined about 10 g of irradiated, extracted carrier soil with 80 g of nonsterile soil. The solution treatment used about 90 g of nonsterile soil. The comparison includes these preparation differences.
- The ten-day incubation measured the fate of alanine carbon. The fumigation-extractable biomass tracer does not identify a microbial taxon or a particular storage compound. The free C-3 biomass estimate on day 10 was unreliable and was omitted from Figure 3.
- Carbon use efficiency was calculated. The pathway allocations in Figure 5 were interpretations of position-specific tracer patterns. The study did not measure long-term storage of soil carbon.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T232558Z-bavarian-soil-alanine-sorption-and-carbon-partitioning
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration and microbial retention of sorbed alanine in a Bavarian Luvisol
started_at: '2026-12-19T23:23:07.412271Z'
finished_at: '2026-12-19T23:25:58.272577Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods and figure captions and checked the
    tracer denominators, treatment preparation and distinction between measured pools
    and inferred pathways.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In microcosms of a Bavarian agricultural soil, pre-sorbed alanine produced
  a lower initial peak of labelled carbon dioxide than alanine added in solution.
  More of its C-2 label was recovered in the operational microbial biomass pool on
  days 1, 3 and 10.
source:
  git_revision: 41c437952cc6254786c91ca54d00d0ba7d634b2f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 834d0c0bedac82c1dfc42ba914bb450650da7d9a253d27ea311ae398781816cf
    role: target
  - path: reviews/structured/20261219T201715Z-la-cage-soil-structure-and-microbial-community/review.yaml
    sha256: 18ab889698bd836602580502c2eaa12e43aded5613eae9799bf1982d7e629d32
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
  description: Carbon allocation in microcosms containing topsoil from one cultivated
    Luvisol in northern Bavaria.
  selection: Both experimental treatments contained living field-derived soil. The
    experiment compared alternative delivery forms of the same amino acid and measured
    its carbon in gas and microbial biomass.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil.yaml
  locator: Native identity and source attestation
  summary: Both experimental treatments contained living field-derived soil. The experiment
    compared alternative delivery forms of the same amino acid and measured its carbon
    in gas and microbial biomass.
  snapshot_sha256: 834d0c0bedac82c1dfc42ba914bb450650da7d9a253d27ea311ae398781816cf
  accessed_at: '2026-12-19T23:25:58.272577Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2017.01.016
  locator: Methods §§2.1–2.3 and Table 1, soil and tracer treatments.
  summary: Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon soil
    from one cultivated loamy Luvisol in northern Bavaria. One treatment received
    alanine in solution. The other received alanine pre-sorbed to a prepared fraction
    of soil from the same site. Both were incubated with living soil. Separate tracers
    labelled carbon positions 1, 2 and 3.
  snapshot_sha256: 7502541bfdccd3cef13ca420acf9c7833a8b73debfd41c86b90e4753372a83d2
  accessed_at: '2026-12-19T23:25:58.272577Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2017.01.016
  locator: Figure 1 and §3.1, early position-specific respiration rates.
  summary: Figure 1 and Results §3.1. Maximum rates of labelled carbon dioxide release
    over the first six hours were four to five times higher when alanine was added
    in solution. For its carboxyl carbon (C-1), the maxima were approximately 22%
    of applied tracer per hour for dissolved alanine and 4% per hour for the pre-sorbed
    treatment.
  snapshot_sha256: 7502541bfdccd3cef13ca420acf9c7833a8b73debfd41c86b90e4753372a83d2
  accessed_at: '2026-12-19T23:25:58.272577Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2017.01.016
  locator: Figure 3 and §§2.4.3 and 3.3, fumigation-extractable microbial tracer.
  summary: Figure 3 and Results §3.3. The tracer recovered in the operational microbial
    biomass pool from pre-sorbed alanine C-2 was nearly four times the recovery from
    dissolved alanine C-2 on days 1 and 3. The authors describe a roughly twofold
    difference on day 10. Biomass tracer was estimated from the difference between
    fumigated and unfumigated extracts, with an extraction correction. Figure 3 expresses
    this pool as a percentage of applied tracer.
  snapshot_sha256: 7502541bfdccd3cef13ca420acf9c7833a8b73debfd41c86b90e4753372a83d2
  accessed_at: '2026-12-19T23:25:58.272577Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2017.01.016
  locator: Figure 4 and §§2.5 and 4.3, calculated position-specific carbon use efficiency.
  summary: Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors
    estimated carbon use efficiency from biomass tracer divided by the sum of biomass
    tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment
    yielded estimates 20–60% higher than the solution treatment. The study detected
    no corresponding difference for C-1.
  snapshot_sha256: 7502541bfdccd3cef13ca420acf9c7833a8b73debfd41c86b90e4753372a83d2
  accessed_at: '2026-12-19T23:25:58.272577Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-bavarian-alanine-partition/.temp/bavarian-soil-alanine-sorption-and-carbon-partitioning/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-bavarian-alanine-partition/.temp/bavarian-soil-alanine-sorption-and-carbon-partitioning/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-bavarian-alanine-partition/.temp/bavarian-soil-alanine-sorption-and-carbon-partitioning/projected.tsv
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
  topic: How did the initial form of alanine affect respiration and biomass tracer
    recovery in this soil?
  outcome: supported
  summary: Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon soil
    from one cultivated loamy Luvisol in northern Bavaria. One treatment received
    alanine in solution. The other received alanine pre-sorbed to a prepared fraction
    of soil from the same site. Both were incubated with living soil. Separate tracers
    labelled carbon positions 1, 2 and 3. Figure 1 and Results §3.1. Maximum rates
    of labelled carbon dioxide release over the first six hours were four to five
    times higher when alanine was added in solution. For its carboxyl carbon (C-1),
    the maxima were approximately 22% of applied tracer per hour for dissolved alanine
    and 4% per hour for the pre-sorbed treatment. Figure 3 and Results §3.3. The tracer
    recovered in the operational microbial biomass pool from pre-sorbed alanine C-2
    was nearly four times the recovery from dissolved alanine C-2 on days 1 and 3.
    The authors describe a roughly twofold difference on day 10. Biomass tracer was
    estimated from the difference between fumigated and unfumigated extracts, with
    an extraction correction. Figure 3 expresses this pool as a percentage of applied
    tracer. Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors
    estimated carbon use efficiency from biomass tracer divided by the sum of biomass
    tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment
    yielded estimates 20–60% higher than the solution treatment. The study detected
    no corresponding difference for C-1.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bavarian-soil-alanine-sorption-and-carbon-partitioning
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A soil tracer comparison separates early respiration from microbial biomass
    retention
  description: Methods §§2.1–2.3 and Table 1. The experiment used sieved Ap-horizon
    soil from one cultivated loamy Luvisol in northern Bavaria. One treatment received
    alanine in solution. The other received alanine pre-sorbed to a prepared fraction
    of soil from the same site. Both were incubated with living soil. Separate tracers
    labelled carbon positions 1, 2 and 3. Figure 1 and Results §3.1. Maximum rates
    of labelled carbon dioxide release over the first six hours were four to five
    times higher when alanine was added in solution. For its carboxyl carbon (C-1),
    the maxima were approximately 22% of applied tracer per hour for dissolved alanine
    and 4% per hour for the pre-sorbed treatment. Figure 3 and Results §3.3. The tracer
    recovered in the operational microbial biomass pool from pre-sorbed alanine C-2
    was nearly four times the recovery from dissolved alanine C-2 on days 1 and 3.
    The authors describe a roughly twofold difference on day 10. Biomass tracer was
    estimated from the difference between fumigated and unfumigated extracts, with
    an extraction correction. Figure 3 expresses this pool as a percentage of applied
    tracer. Figure 4, Methods §2.5 and Discussion §4.3. On days 1 and 3 the authors
    estimated carbon use efficiency from biomass tracer divided by the sum of biomass
    tracer and cumulative respired tracer. For C-2 and C-3 the pre-sorbed treatment
    yielded estimates 20–60% higher than the solution treatment. The study detected
    no corresponding difference for C-1.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Luvisol alanine experiment with its early respiration rate,
    microbial biomass tracer recovery and calculated carbon use efficiency.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the soil horizon and the preparation of both treatments.
  - Verify carbon position, endpoint, time and denominator in Figures 1, 3 and 4.
  - Retain the previous seven graphs and their history.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- The soil came from one agricultural topsoil. The pre-sorbed treatment combined about
  10 g of irradiated, extracted carrier soil with 80 g of nonsterile soil. The solution
  treatment used about 90 g of nonsterile soil. The comparison includes these preparation
  differences.
- The ten-day incubation measured the fate of alanine carbon. The fumigation-extractable
  biomass tracer does not identify a microbial taxon or a particular storage compound.
  The free C-3 biomass estimate on day 10 was unreliable and was omitted from Figure
  3.
- Carbon use efficiency was calculated. The pathway allocations in Figure 5 were interpretations
  of position-specific tracer patterns. The study did not measure long-term storage
  of soil carbon.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T201715Z-la-cage-soil-structure-and-microbial-community
  relationship: follows_up
```
