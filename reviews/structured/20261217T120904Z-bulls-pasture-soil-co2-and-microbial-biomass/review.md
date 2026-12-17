# Atmospheric CO₂, soil microbial biomass nitrogen and mineralization in grazed pasture at Bulls

- Review: 20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:07:13.762460Z
- Finished UTC: 2026-12-17T12:09:04.111497Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface soil from CO₂-enriched pasture rings produced more mineral nitrogen during days 14–56 of a standardized incubation than soil from ambient rings. Soil microbial biomass nitrogen and 14-day carbon release were also higher in fifth-year samples, with weaker treatment tests across the full five years.

## Scope And Provenance

Microbial biomass nitrogen and incubated soil carbon and nitrogen mineralization in the first five years of free-air CO₂ enrichment in a grazed pasture.

Selection: The GOLD path identifies agricultural land used as pasture and counts one organism. The Bulls trial is an independent example from a managed, fertilized and sheep-grazed pasture in New Zealand.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e7080e54ba10d7d6511717c99f47004a3f4068d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Atmospheric carbon dioxide, microbial biomass nitrogen and mineralization in pasture agricultural soil

evidence: supported. Targets: habitatmech:GOLD.b43776b642.

Ross and colleagues studied the upper 5 cm of sandy soil in a managed pasture near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled. Seasonal sampling covered October 1997 to July 2002, with no winter visit in 2000. Six rings were paired into three blocks by vegetation and soil properties. Within each pair, one ring was randomly assigned daytime CO₂ enrichment and one ambient air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All rings were intermittently grazed by sheep. In the fifth year, annual mean soil microbial biomass N was 176 ± 1 mg N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in enriched rings (means ± SEM, three rings per arm). The treatment P value of 0.071 and treatment-by-year P of 0.387 apply to the five-year series. Field-moist soil from year five released 638 ± 44 mg CO₂–C/kg dry soil over 14 days after collection under ambient field CO₂ and 831 ± 18 mg/kg under enriched field CO₂ (annual means ± SEM). The treatment P value of 0.063 and treatment-by-year P of 0.516 apply to all five years. Over incubation days 14–56 at 60% water-holding capacity, soil from ambient and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral N/kg total soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063).

## Findings

### F1: Long-term field CO₂ enrichment altered potential net nitrogen mineralization in Bulls pasture soil

minor / open / confirmed; issue key: bulls-pasture-soil-co2-and-microbial-biomass.

Ross and colleagues studied the upper 5 cm of sandy soil in a managed pasture near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled. Seasonal sampling covered October 1997 to July 2002, with no winter visit in 2000. Six rings were paired into three blocks by vegetation and soil properties. Within each pair, one ring was randomly assigned daytime CO₂ enrichment and one ambient air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All rings were intermittently grazed by sheep. In the fifth year, annual mean soil microbial biomass N was 176 ± 1 mg N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in enriched rings (means ± SEM, three rings per arm). The treatment P value of 0.071 and treatment-by-year P of 0.387 apply to the five-year series. Field-moist soil from year five released 638 ± 44 mg CO₂–C/kg dry soil over 14 days after collection under ambient field CO₂ and 831 ± 18 mg/kg under enriched field CO₂ (annual means ± SEM). The treatment P value of 0.063 and treatment-by-year P of 0.516 apply to all five years. Over incubation days 14–56 at 60% water-holding capacity, soil from ambient and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral N/kg total soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063).

## Recommended Actions And Acceptance Checks

### ACT1

Add the five-year Bulls pasture experiment and distinguish replicated field effects from incubation outcomes.

- Read the primary sampling design and the two native pasture-soil studies, and verify assignment and repeated field-ring sampling.
- Read Tables 1 and 3 for their distinct numeric denominators, moisture states, annual group means and tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml; Native identity and source attestation | supports | The GOLD path identifies agricultural land used as pasture and counts one organism. The Bulls trial is an independent example from a managed, fertilized and sheep-grazed pasture in New Zealand. |
| E2 | https://doi.org/10.1023/B:PLSO.0000030188.77365.46; Methods, pasture and soil sampling, pp. 184–185 | supports | Ross and colleagues studied the upper 5 cm of sandy soil in a managed pasture near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled. Seasonal sampling covered October 1997 to July 2002, with no winter visit in 2000. |
| E3 | https://doi.org/10.1023/B:PLSO.0000030188.77365.46; Methods, FACE experiment and duration, pp. 184–185 | supports | Six rings were paired into three blocks by vegetation and soil properties. Within each pair, one ring was randomly assigned daytime CO₂ enrichment and one ambient air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All rings were intermittently grazed by sheep. |
| E4 | https://doi.org/10.1023/B:PLSO.0000030188.77365.46; Table 1, microbial N in year 5 and repeated-measures tests | supports | In the fifth year, annual mean soil microbial biomass N was 176 ± 1 mg N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in enriched rings (means ± SEM, three rings per arm). The treatment P value of 0.071 and treatment-by-year P of 0.387 apply to the five-year series. |
| E5 | https://doi.org/10.1023/B:PLSO.0000030188.77365.46; Table 1, 14-day carbon release from field-moist soil in year 5 | supports | Field-moist soil from year five released 638 ± 44 mg CO₂–C/kg dry soil over 14 days after collection under ambient field CO₂ and 831 ± 18 mg/kg under enriched field CO₂ (annual means ± SEM). The treatment P value of 0.063 and treatment-by-year P of 0.516 apply to all five years. |
| E6 | https://doi.org/10.1023/B:PLSO.0000030188.77365.46; Table 3, 14–56-day rows at field moisture and 60% water-holding capacity | supports | Over incubation days 14–56 at 60% water-holding capacity, soil from ambient and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral N/kg total soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063). |

## Limits And Additional Notes

- The annual means are computed from field-ring composites. The fifth-year observations came from November 2001 and February, May and July 2002. The four visits, the 18 cores per ring and duplicate assays do not increase field replication beyond three rings per treatment.
- Table 1 gives repeated-measures tests across the entire five-year study. It does not report a separate treatment test for the two fifth-year biomass-N or 14-day carbon-release means. The treatment effect on microbial biomass C had P = 0.468.
- Table 3 compares the fifth-year annual means using t-tests. Its mineral N is the change in extractable inorganic N during each incubation interval, expressed per kilogram of total soil N. Neither the laboratory carbon release nor the mineral-N increase measures an in situ pasture flux or partitions gross production and consumption.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Atmospheric CO₂, soil microbial biomass nitrogen and mineralization in grazed
  pasture at Bulls
started_at: '2026-12-17T12:07:13.762460Z'
finished_at: '2026-12-17T12:09:04.111497Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original tables and checked independent ring replication,
    sampling years and statistical limits with a second reader. The two older native
    graphs concern wetting and urine deposition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface soil from CO₂-enriched pasture rings produced more mineral nitrogen
  during days 14–56 of a standardized incubation than soil from ambient rings. Soil
  microbial biomass nitrogen and 14-day carbon release were also higher in fifth-year
  samples, with weaker treatment tests across the full five years.
source:
  git_revision: 5e7080e54ba10d7d6511717c99f47004a3f4068d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 3f2e75f986f1dcca018caa1a73227ed5a120b2a4834938120dd11995ab1588e6
    role: target
  - path: reviews/structured/20261216T052704Z-soil-study-node-semantics/review.yaml
    sha256: 16117cfc003cd3a5797199c86e7bde7a81a5e4cf1e78fc27cc5b0dc364d88285
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: Microbial biomass nitrogen and incubated soil carbon and nitrogen mineralization
    in the first five years of free-air CO₂ enrichment in a grazed pasture.
  selection: The GOLD path identifies agricultural land used as pasture and counts
    one organism. The Bulls trial is an independent example from a managed, fertilized
    and sheep-grazed pasture in New Zealand.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies agricultural land used as pasture and counts one
    organism. The Bulls trial is an independent example from a managed, fertilized
    and sheep-grazed pasture in New Zealand.
  snapshot_sha256: 3f2e75f986f1dcca018caa1a73227ed5a120b2a4834938120dd11995ab1588e6
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1023/B:PLSO.0000030188.77365.46
  locator: Methods, pasture and soil sampling, pp. 184–185
  summary: Ross and colleagues studied the upper 5 cm of sandy soil in a managed pasture
    near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled. Seasonal
    sampling covered October 1997 to July 2002, with no winter visit in 2000.
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/B:PLSO.0000030188.77365.46
  locator: Methods, FACE experiment and duration, pp. 184–185
  summary: Six rings were paired into three blocks by vegetation and soil properties.
    Within each pair, one ring was randomly assigned daytime CO₂ enrichment and one
    ambient air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All
    rings were intermittently grazed by sheep.
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1023/B:PLSO.0000030188.77365.46
  locator: Table 1, microbial N in year 5 and repeated-measures tests
  summary: In the fifth year, annual mean soil microbial biomass N was 176 ± 1 mg
    N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in enriched rings (means ±
    SEM, three rings per arm). The treatment P value of 0.071 and treatment-by-year
    P of 0.387 apply to the five-year series.
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1023/B:PLSO.0000030188.77365.46
  locator: Table 1, 14-day carbon release from field-moist soil in year 5
  summary: Field-moist soil from year five released 638 ± 44 mg CO₂–C/kg dry soil
    over 14 days after collection under ambient field CO₂ and 831 ± 18 mg/kg under
    enriched field CO₂ (annual means ± SEM). The treatment P value of 0.063 and treatment-by-year
    P of 0.516 apply to all five years.
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1023/B:PLSO.0000030188.77365.46
  locator: Table 3, 14–56-day rows at field moisture and 60% water-holding capacity
  summary: Over incubation days 14–56 at 60% water-holding capacity, soil from ambient
    and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral N/kg total
    soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding
    amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063).
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-17T12:09:04.111497Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bulls-pasture-soil-co2-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bulls-pasture-soil-co2-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bulls-pasture-soil-co2-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Atmospheric carbon dioxide, microbial biomass nitrogen and mineralization
    in pasture agricultural soil
  outcome: supported
  summary: Ross and colleagues studied the upper 5 cm of sandy soil in a managed pasture
    near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled. Seasonal
    sampling covered October 1997 to July 2002, with no winter visit in 2000. Six
    rings were paired into three blocks by vegetation and soil properties. Within
    each pair, one ring was randomly assigned daytime CO₂ enrichment and one ambient
    air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All rings were
    intermittently grazed by sheep. In the fifth year, annual mean soil microbial
    biomass N was 176 ± 1 mg N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in
    enriched rings (means ± SEM, three rings per arm). The treatment P value of 0.071
    and treatment-by-year P of 0.387 apply to the five-year series. Field-moist soil
    from year five released 638 ± 44 mg CO₂–C/kg dry soil over 14 days after collection
    under ambient field CO₂ and 831 ± 18 mg/kg under enriched field CO₂ (annual means
    ± SEM). The treatment P value of 0.063 and treatment-by-year P of 0.516 apply
    to all five years. Over incubation days 14–56 at 60% water-holding capacity, soil
    from ambient and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral
    N/kg total soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding
    amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063).
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: bulls-pasture-soil-co2-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Long-term field CO₂ enrichment altered potential net nitrogen mineralization
    in Bulls pasture soil
  description: Ross and colleagues studied the upper 5 cm of sandy soil in a managed
    pasture near Bulls, New Zealand. At each visit, 18 cores from each ring were pooled.
    Seasonal sampling covered October 1997 to July 2002, with no winter visit in 2000.
    Six rings were paired into three blocks by vegetation and soil properties. Within
    each pair, one ring was randomly assigned daytime CO₂ enrichment and one ambient
    air. Mean CO₂ concentrations were 470 and 366 µL/L, respectively. All rings were
    intermittently grazed by sheep. In the fifth year, annual mean soil microbial
    biomass N was 176 ± 1 mg N/kg dry soil in ambient rings and 203 ± 11 mg N/kg in
    enriched rings (means ± SEM, three rings per arm). The treatment P value of 0.071
    and treatment-by-year P of 0.387 apply to the five-year series. Field-moist soil
    from year five released 638 ± 44 mg CO₂–C/kg dry soil over 14 days after collection
    under ambient field CO₂ and 831 ± 18 mg/kg under enriched field CO₂ (annual means
    ± SEM). The treatment P value of 0.063 and treatment-by-year P of 0.516 apply
    to all five years. Over incubation days 14–56 at 60% water-holding capacity, soil
    from ambient and enriched rings produced 26.3 ± 2.5 and 35.1 ± 1.9 g net mineral
    N/kg total soil N (fifth-year means ± SEM, P = 0.047). At field moisture the corresponding
    amounts were 17.7 ± 1.7 and 24.6 ± 2.1 g/kg (P = 0.063).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the five-year Bulls pasture experiment and distinguish replicated
    field effects from incubation outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the primary sampling design and the two native pasture-soil studies, and
    verify assignment and repeated field-ring sampling.
  - Read Tables 1 and 3 for their distinct numeric denominators, moisture states,
    annual group means and tests.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- The annual means are computed from field-ring composites. The fifth-year observations
  came from November 2001 and February, May and July 2002. The four visits, the 18
  cores per ring and duplicate assays do not increase field replication beyond three
  rings per treatment.
- Table 1 gives repeated-measures tests across the entire five-year study. It does
  not report a separate treatment test for the two fifth-year biomass-N or 14-day
  carbon-release means. The treatment effect on microbial biomass C had P = 0.468.
- Table 3 compares the fifth-year annual means using t-tests. Its mineral N is the
  change in extractable inorganic N during each incubation interval, expressed per
  kilogram of total soil N. Neither the laboratory carbon release nor the mineral-N
  increase measures an in situ pasture flux or partitions gross production and consumption.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T052704Z-soil-study-node-semantics
  relationship: follows_up
```
