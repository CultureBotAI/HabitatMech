# Glucose mineralization in deep Hanford and White Bluffs vadose-zone paleosols

- Review: 20261219T042327Z-hanford-vadose-soil-water-and-tracer-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:21:27.138646Z
- Finished UTC: 2026-12-19T04:23:27.664491Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Moisture treatment of two Hanford borehole samples and storage of two White Bluffs field materials changed how much supplied carbon the resident communities mineralized in laboratory assays. The White Bluffs storage response differed between the two outcrops.

## Scope And Provenance

Whole-community carbon mineralization in unsaturated field material from the Hanford region.

Selection: Previous evidence includes qualitative indicator reduction and soil chemistry. A tracer experiment measures carbon converted by the resident community.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 956a5399d437e64ea035058b62254e661ff75a19.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000328 | The native validation passed. |
| overlay | passed | True | ENVO:00000328 | The native validation passed. |
| strict | passed | True | ENVO:00000328 | The native validation passed. |

## Scientific And Domain Assessments

### Glucose mineralization in deep Hanford and White Bluffs vadose-zone paleosols

evidence: supported. Targets: ENVO:00000328.

The Hanford U-17 vadose-zone core included a calcic paleosol at the 186-ft sample and a paleosol at the top of the upper Ringold Formation at 209 ft. Kieft et al. compared portions of each field sample in a laboratory tracer assay. Each depth identifies material from the same borehole. After three weeks the air-dried portions from U-17 at 186 and 209 ft mineralized less labeled glucose to CO₂ than portions at their original moisture. Figure 3 reports cumulative percent of supplied tracer mineralized and one standard error. Each moisture group at each U-17 depth comprised two assay portions. The measurement quantifies use of the supplied carbon by the sampled community. The study did not measure native carbon emission at those depths. Fredrickson, Brockman and Stevens recovered Ringold paleosol about 10 m below the surface at a White Bluffs outcrop receiving irrigation drainage. Field water content was 30% by weight. Figure 5 shows approximately 10%, 35% and 42% of supplied labeled glucose mineralized around assay day 9 following 0, 15 and 42 days of sample storage, respectively. Around assay day 30 the respective curves were at about 27%, 46% and 47%. The study varied storage within one field material. It gives no independent field-site replication or uncertainty for these curves. The second White Bluffs paleosol received percolating precipitation and contained about 19% water by weight. With the same 0-, 15- and 42-day prior storage groups, Figure 6 gives approximately 33%, 24% and 30% tracer mineralization around assay day 9 and 44%, 48% and 51% around assay day 30. The investigators describe no storage effect in this material. The curves have no reported group test. Field water history varied between the two outcrops, so it was observational.

## Findings

### F1: Vadose-zone indicator and chemistry graphs lack the measured moisture contrast in microbial carbon mineralization

minor / open / confirmed; issue key: hanford-vadose-soil-water-and-tracer-carbon-mineralization.

Moisture treatment of two Hanford borehole samples and storage of two White Bluffs field materials changed how much supplied carbon the resident communities mineralized in laboratory assays. The White Bluffs storage response differed between the two outcrops.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled moisture and sample storage comparisons for vadose-zone tracer carbon mineralization.

- Keep each reported water history and storage interval with its original field material.
- Distinguish tracer percent mineralized in the laboratory from native field flux.
- Keep replicate portions and sample depths distinct from independent field locations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vadose_zone.yaml; Native vadose zone definition, field-collection identity and three existing graphs | supports | Existing records include qualitative sediment indicator response and field soil physical or chemical observations. |
| E2 | PMID:24189989; Table 1 and Results, Hanford U-17 core designations; Figure 3 field material | supports | The Hanford U-17 vadose-zone core included a calcic paleosol at the 186-ft sample and a paleosol at the top of the upper Ringold Formation at 209 ft. Kieft et al. compared portions of each field sample in a laboratory tracer assay. Each depth identifies material from the same borehole. |
| E3 | PMID:24189989; Microbial Activity Methods, Results and Figure 3, upper panel, U-17 186 and 209 | supports | After three weeks the air-dried portions from U-17 at 186 and 209 ft mineralized less labeled glucose to CO₂ than portions at their original moisture. Figure 3 reports cumulative percent of supplied tracer mineralized and one standard error. Each moisture group at each U-17 depth comprised two assay portions. The measurement quantifies use of the supplied carbon by the sampled community. The study did not measure native carbon emission at those depths. |
| E4 | https://www.osti.gov/servlets/purl/5765261; PNL-7600 Part 2, printed pp. 16–17, Ringold Surface Outcropping and Figure 5 | supports | Fredrickson, Brockman and Stevens recovered Ringold paleosol about 10 m below the surface at a White Bluffs outcrop receiving irrigation drainage. Field water content was 30% by weight. Figure 5 shows approximately 10%, 35% and 42% of supplied labeled glucose mineralized around assay day 9 following 0, 15 and 42 days of sample storage, respectively. Around assay day 30 the respective curves were at about 27%, 46% and 47%. The study varied storage within one field material. It gives no independent field-site replication or uncertainty for these curves. |
| E5 | https://www.osti.gov/servlets/purl/5765261; PNL-7600 Part 2, printed pp. 16–17, Ringold Surface Outcropping and Figure 6 | supports | The second White Bluffs paleosol received percolating precipitation and contained about 19% water by weight. With the same 0-, 15- and 42-day prior storage groups, Figure 6 gives approximately 33%, 24% and 30% tracer mineralization around assay day 9 and 44%, 48% and 51% around assay day 30. The investigators describe no storage effect in this material. The curves have no reported group test. Field water history varied between the two outcrops, so it was observational. |

## Limits And Additional Notes

- One borehole at U-17, two distinct White Bluffs outcrops and multiple assays of each material. The 1991 and 1993 sources cover overlapping field settings.
- The 1993 original text supports the two directions shown in Figure 3. Individual U-17 bar percentages were not established. The figure on the disputed 143.2-ft sample is excluded.
- Day-30 values for unstored White Bluffs soil interpolate nearly level portions of the graph. Percentages are cumulative tracer recoveries. The authors provided no test of a drainage-history effect between outcrops.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T042327Z-hanford-vadose-soil-water-and-tracer-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Glucose mineralization in deep Hanford and White Bluffs vadose-zone paleosols
started_at: '2026-12-19T04:21:27.138646Z'
finished_at: '2026-12-19T04:23:27.664491Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two independent readings of the first-party White Bluffs figures
    and of the U-17 original text, with each sample and treatment denominator checked
    separately.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Moisture treatment of two Hanford borehole samples and storage of two White
  Bluffs field materials changed how much supplied carbon the resident communities
  mineralized in laboratory assays. The White Bluffs storage response differed between
  the two outcrops.
source:
  git_revision: 956a5399d437e64ea035058b62254e661ff75a19
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: df18fa835c6ef7a6a447f7bcafc2d29585f9624052b9986294885272bb0fd14c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T040022Z-salmon-gums-vadose-zone-soil-chemistry/review.yaml
    sha256: 7be3fc981dfabd20ca8f112ff667d92eeaa36253d2a98a25710c55ec70b2428a
    role: context
targets:
- target_id: ENVO:00000328
  label: vadose zone
  path: data/habitats/terrestrial/vadose_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
scope:
  description: Whole-community carbon mineralization in unsaturated field material
    from the Hanford region.
  selection: Previous evidence includes qualitative indicator reduction and soil chemistry.
    A tracer experiment measures carbon converted by the resident community.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000328
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vadose_zone.yaml
  locator: Native vadose zone definition, field-collection identity and three existing
    graphs
  summary: Existing records include qualitative sediment indicator response and field
    soil physical or chemical observations.
  snapshot_sha256: df18fa835c6ef7a6a447f7bcafc2d29585f9624052b9986294885272bb0fd14c
  accessed_at: '2026-12-19T04:23:27.664491Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:24189989
  locator: Table 1 and Results, Hanford U-17 core designations; Figure 3 field material
  summary: The Hanford U-17 vadose-zone core included a calcic paleosol at the 186-ft
    sample and a paleosol at the top of the upper Ringold Formation at 209 ft. Kieft
    et al. compared portions of each field sample in a laboratory tracer assay. Each
    depth identifies material from the same borehole.
  snapshot_sha256: 0cda67d98d5d93c5420a0255c5ca83969135b9cda479111382f50169e49e40e1
  accessed_at: '2026-12-19T04:23:27.664491Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:24189989
  locator: Microbial Activity Methods, Results and Figure 3, upper panel, U-17 186
    and 209
  summary: After three weeks the air-dried portions from U-17 at 186 and 209 ft mineralized
    less labeled glucose to CO₂ than portions at their original moisture. Figure 3
    reports cumulative percent of supplied tracer mineralized and one standard error.
    Each moisture group at each U-17 depth comprised two assay portions. The measurement
    quantifies use of the supplied carbon by the sampled community. The study did
    not measure native carbon emission at those depths.
  snapshot_sha256: 0cda67d98d5d93c5420a0255c5ca83969135b9cda479111382f50169e49e40e1
  accessed_at: '2026-12-19T04:23:27.664491Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.osti.gov/servlets/purl/5765261
  locator: PNL-7600 Part 2, printed pp. 16–17, Ringold Surface Outcropping and Figure
    5
  summary: Fredrickson, Brockman and Stevens recovered Ringold paleosol about 10 m
    below the surface at a White Bluffs outcrop receiving irrigation drainage. Field
    water content was 30% by weight. Figure 5 shows approximately 10%, 35% and 42%
    of supplied labeled glucose mineralized around assay day 9 following 0, 15 and
    42 days of sample storage, respectively. Around assay day 30 the respective curves
    were at about 27%, 46% and 47%. The study varied storage within one field material.
    It gives no independent field-site replication or uncertainty for these curves.
  snapshot_sha256: e881969442cea24f4cd7e805d39e5520441f505bff82af48996b25bd1cdfab50
  accessed_at: '2026-12-19T04:23:27.664491Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.osti.gov/servlets/purl/5765261
  locator: PNL-7600 Part 2, printed pp. 16–17, Ringold Surface Outcropping and Figure
    6
  summary: The second White Bluffs paleosol received percolating precipitation and
    contained about 19% water by weight. With the same 0-, 15- and 42-day prior storage
    groups, Figure 6 gives approximately 33%, 24% and 30% tracer mineralization around
    assay day 9 and 44%, 48% and 51% around assay day 30. The investigators describe
    no storage effect in this material. The curves have no reported group test. Field
    water history varied between the two outcrops, so it was observational.
  snapshot_sha256: e881969442cea24f4cd7e805d39e5520441f505bff82af48996b25bd1cdfab50
  accessed_at: '2026-12-19T04:23:27.664491Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vadose_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hanford-vadose-soil-water-and-tracer-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hanford-vadose-soil-water-and-tracer-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/hanford-vadose-soil-water-and-tracer-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Glucose mineralization in deep Hanford and White Bluffs vadose-zone paleosols
  outcome: supported
  summary: The Hanford U-17 vadose-zone core included a calcic paleosol at the 186-ft
    sample and a paleosol at the top of the upper Ringold Formation at 209 ft. Kieft
    et al. compared portions of each field sample in a laboratory tracer assay. Each
    depth identifies material from the same borehole. After three weeks the air-dried
    portions from U-17 at 186 and 209 ft mineralized less labeled glucose to CO₂ than
    portions at their original moisture. Figure 3 reports cumulative percent of supplied
    tracer mineralized and one standard error. Each moisture group at each U-17 depth
    comprised two assay portions. The measurement quantifies use of the supplied carbon
    by the sampled community. The study did not measure native carbon emission at
    those depths. Fredrickson, Brockman and Stevens recovered Ringold paleosol about
    10 m below the surface at a White Bluffs outcrop receiving irrigation drainage.
    Field water content was 30% by weight. Figure 5 shows approximately 10%, 35% and
    42% of supplied labeled glucose mineralized around assay day 9 following 0, 15
    and 42 days of sample storage, respectively. Around assay day 30 the respective
    curves were at about 27%, 46% and 47%. The study varied storage within one field
    material. It gives no independent field-site replication or uncertainty for these
    curves. The second White Bluffs paleosol received percolating precipitation and
    contained about 19% water by weight. With the same 0-, 15- and 42-day prior storage
    groups, Figure 6 gives approximately 33%, 24% and 30% tracer mineralization around
    assay day 9 and 44%, 48% and 51% around assay day 30. The investigators describe
    no storage effect in this material. The curves have no reported group test. Field
    water history varied between the two outcrops, so it was observational.
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hanford-vadose-soil-water-and-tracer-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Vadose-zone indicator and chemistry graphs lack the measured moisture contrast
    in microbial carbon mineralization
  description: Moisture treatment of two Hanford borehole samples and storage of two
    White Bluffs field materials changed how much supplied carbon the resident communities
    mineralized in laboratory assays. The White Bluffs storage response differed between
    the two outcrops.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled moisture and sample storage comparisons for vadose-zone
    tracer carbon mineralization.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep each reported water history and storage interval with its original field
    material.
  - Distinguish tracer percent mineralized in the laboratory from native field flux.
  - Keep replicate portions and sample depths distinct from independent field locations.
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
limitations:
- One borehole at U-17, two distinct White Bluffs outcrops and multiple assays of
  each material. The 1991 and 1993 sources cover overlapping field settings.
- The 1993 original text supports the two directions shown in Figure 3. Individual
  U-17 bar percentages were not established. The figure on the disputed 143.2-ft sample
  is excluded.
- Day-30 values for unstored White Bluffs soil interpolate nearly level portions of
  the graph. Percentages are cumulative tracer recoveries. The authors provided no
  test of a drainage-history effect between outcrops.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T040022Z-salmon-gums-vadose-zone-soil-chemistry
  relationship: follows_up
```
