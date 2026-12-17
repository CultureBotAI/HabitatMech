# Review the dry-season soil gas response to field wetting in a Brasília savanna

- Review: 20261217T020022Z-brasilia-savanna-soil-wetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:54:45.216010Z
- Finished UTC: 2026-12-17T02:00:22.831310Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A July 2000 water-addition experiment in an unburned, grass-dominated savanna produced short-lived increases in soil-surface nitric oxide and carbon dioxide flux.

## Scope And Provenance

Assess measured soil-surface flux responses to artificial rain in an unburned campo sujo savanna.

Selection: The field plot lay in the IBGE ecological reserve in the central Brazilian Cerrado, on acidic Oxisol under open grass-dominated savanna. The selected collars belong to the dry-season watering experiment. The researchers also sampled a woodier cerrado and separate prescribed-fire plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000261 | data/habitats/terrestrial/savanna.yaml | generated | savanna |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000261 | The native validation passed. |
| overlay | passed | True | ENVO:00000261 | The native validation passed. |
| strict | passed | True | ENVO:00000261 | The native validation passed. |

## Scientific And Domain Assessments

### Water addition and soil-atmosphere flux in a savanna field plot

evidence: supported. Targets: ENVO:00000261.

In July 2000, in a single unburned campo sujo plot 35 km south of Brasília, investigators applied water equivalent to 20 or 180 mm of rain, with three collars per treatment and three separate unwatered control rings. They measured flux before wetting, 30 minutes later, and after 1, 2, 3 and 5 days. Before wetting, mean soil nitric oxide flux was approximately 0.1 ng NO–N cm⁻² h⁻¹. At 30 minutes the 20 and 180 mm additions gave 8.1 and 10.5 ng NO–N cm⁻² h⁻¹, respectively. After one day the same treatments gave 1.1 and 2.8. Pinto’s thesis reports that by day 2 neither treated series differed significantly from its pre-wetting value. Individual collars varied. At 30 minutes soil-surface CO₂ flux was approximately 5.0 and 6.6 µmol CO₂ m⁻² s⁻¹ under 20 and 180 mm of water, respectively (Figure 7, means ± SE). Two days after wetting the reported fluxes were statistically indistinguishable from pre-wetting values of 1.6–2.0 µmol CO₂ m⁻² s⁻¹. The journal reports P &lt; 0.10 for the post-wetting increase (Nemenyi test); the two dose-specific means are read from the original plotted bars. No control bar is plotted at 30 minutes.

## Findings

### F1: The savanna record lacks the measured short-term soil gas response to dry-season field wetting in campo sujo

minor / open / confirmed; issue key: brasilia-savanna-soil-wetting.

A July 2000 water-addition experiment in an unburned, grass-dominated savanna produced short-lived increases in soil-surface nitric oxide and carbon dioxide flux.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field water-addition response beside the existing Australian soil-burial study.

- Preserve the earlier graph, append-only history, habitat identity and open synonym finding.
- Keep the two water amounts and both nitric oxide observation times explicit.
- Report the carbon dioxide observations on their published scale and limit inference to the one field plot.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000261; Savanna definition, source evidence and previous soil-burial graph. | supports | The PREGO savanna record has one taxon-source assertion. Its existing graph documents Australian savanna-soil burial microcosms. The new Brazilian field site is an independent example of the native habitat. The open F10 synonym-scope finding remains separate from its mechanism coverage. |
| E2 | https://doi.org/10.1029/2001JD000342; Original Methods §§2.1, 2.3–2.4; Results §§3.1–3.2 and Figures 4, 7. | supports | In July 2000, in a single unburned campo sujo plot 35 km south of Brasília, investigators applied water equivalent to 20 or 180 mm of rain, with three collars per treatment and three separate unwatered control rings. They measured flux before wetting, 30 minutes later, and after 1, 2, 3 and 5 days. At 30 minutes soil-surface CO₂ flux was approximately 5.0 and 6.6 µmol CO₂ m⁻² s⁻¹ under 20 and 180 mm of water, respectively (Figure 7, means ± SE). Two days after wetting the reported fluxes were statistically indistinguishable from pre-wetting values of 1.6–2.0 µmol CO₂ m⁻² s⁻¹. The journal reports P &lt; 0.10 for the post-wetting increase (Nemenyi test); the two dose-specific means are read from the original plotted bars. No control bar is plotted at 30 minutes. |
| E3 | https://www.repositorio.unb.br/handle/10482/37814; Pinto (2003), Chapter 1, Figure 1.8 and accompanying Results pp. 31–32. | supports | Before wetting, mean soil nitric oxide flux was approximately 0.1 ng NO–N cm⁻² h⁻¹. At 30 minutes the 20 and 180 mm additions gave 8.1 and 10.5 ng NO–N cm⁻² h⁻¹, respectively. After one day the same treatments gave 1.1 and 2.8. Pinto’s thesis reports that by day 2 neither treated series differed significantly from its pre-wetting value. Individual collars varied. |
| E4 | ENVO:00000261; Prior F10 and reviewed savanna material scope. | supports | The PREGO savanna record has one taxon-source assertion. Its existing graph documents Australian savanna-soil burial microcosms. The new Brazilian field site is an independent example of the native habitat. The open F10 synonym-scope finding remains separate from its mechanism coverage. |

## Limits And Additional Notes

- The field plot lay in the IBGE ecological reserve in the central Brazilian Cerrado, on acidic Oxisol under open grass-dominated savanna. The selected collars belong to the dry-season watering experiment. The researchers also sampled a woodier cerrado and separate prescribed-fire plots.
- Chamber concentration changes provide local surface flux estimates. The measurements do not partition root and microbial CO₂, identify the biochemical source of NO, or measure annual budgets. The figures give means and standard errors. Neither shows a 30-minute control bar. Figure 7 baseline bars read roughly 1.5 and 1.4 under 20 and 180 mm, whereas the Results give 1.6–2.0. The day-2 comparison concerns statistical significance rather than identical fluxes. The journal’s Nemenyi P &lt; 0.10 refers to the reported temporal response; the thesis figure letters compare time points within each arm. No between-dose significance is assigned. The original reports no detected N₂O increase after 180 mm and identifies a detection limit of 0.6 ng N₂O–N cm⁻² h⁻¹; a zero flux cannot be inferred.
- The PREGO savanna record has one taxon-source assertion. Its existing graph documents Australian savanna-soil burial microcosms. The new Brazilian field site is an independent example of the native habitat. The open F10 synonym-scope finding remains separate from its mechanism coverage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T020022Z-brasilia-savanna-soil-wetting
kind: record
repository: CultureBotAI/HabitatMech
title: Review the dry-season soil gas response to field wetting in a Brasília savanna
started_at: '2026-12-17T01:54:45.216010Z'
finished_at: '2026-12-17T02:00:22.831310Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the journal Methods, Results and figure captions against
    Pinto’s original doctoral account, retaining the experimental unit and within-arm
    comparisons. A second reader independently confirmed both dose-specific nitric
    oxide values at both times. I compared the native source evidence, prior graph
    and scientific finding head on the public base and principal.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A July 2000 water-addition experiment in an unburned, grass-dominated savanna
  produced short-lived increases in soil-surface nitric oxide and carbon dioxide flux.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/savanna.yaml
    sha256: 0ff9662aea1b7f3e808622c770cd6f4a3f5fed05c798e2056be5e963d18d90e4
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
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: ENVO:00000261
  label: savanna
  path: data/habitats/terrestrial/savanna.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/savanna.yaml
    role: Authoritative study graph
scope:
  description: Assess measured soil-surface flux responses to artificial rain in an
    unburned campo sujo savanna.
  selection: The field plot lay in the IBGE ecological reserve in the central Brazilian
    Cerrado, on acidic Oxisol under open grass-dominated savanna. The selected collars
    belong to the dry-season watering experiment. The researchers also sampled a woodier
    cerrado and separate prescribed-fire plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000261
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000261
  locator: Savanna definition, source evidence and previous soil-burial graph.
  summary: The PREGO savanna record has one taxon-source assertion. Its existing graph
    documents Australian savanna-soil burial microcosms. The new Brazilian field site
    is an independent example of the native habitat. The open F10 synonym-scope finding
    remains separate from its mechanism coverage.
  snapshot_sha256: 0ff9662aea1b7f3e808622c770cd6f4a3f5fed05c798e2056be5e963d18d90e4
  accessed_at: '2026-12-17T02:00:22.831310Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2001JD000342
  locator: Original Methods §§2.1, 2.3–2.4; Results §§3.1–3.2 and Figures 4, 7.
  summary: In July 2000, in a single unburned campo sujo plot 35 km south of Brasília,
    investigators applied water equivalent to 20 or 180 mm of rain, with three collars
    per treatment and three separate unwatered control rings. They measured flux before
    wetting, 30 minutes later, and after 1, 2, 3 and 5 days. At 30 minutes soil-surface
    CO₂ flux was approximately 5.0 and 6.6 µmol CO₂ m⁻² s⁻¹ under 20 and 180 mm of
    water, respectively (Figure 7, means ± SE). Two days after wetting the reported
    fluxes were statistically indistinguishable from pre-wetting values of 1.6–2.0
    µmol CO₂ m⁻² s⁻¹. The journal reports P < 0.10 for the post-wetting increase (Nemenyi
    test); the two dose-specific means are read from the original plotted bars. No
    control bar is plotted at 30 minutes.
  snapshot_sha256: 117b7d9ee4250bf930848a50bad31bf1c6192eb98a9b3fd1f182f0cb5217cfb3
  accessed_at: '2026-12-17T02:00:22.831310Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.repositorio.unb.br/handle/10482/37814
  locator: Pinto (2003), Chapter 1, Figure 1.8 and accompanying Results pp. 31–32.
  summary: Before wetting, mean soil nitric oxide flux was approximately 0.1 ng NO–N
    cm⁻² h⁻¹. At 30 minutes the 20 and 180 mm additions gave 8.1 and 10.5 ng NO–N
    cm⁻² h⁻¹, respectively. After one day the same treatments gave 1.1 and 2.8. Pinto’s
    thesis reports that by day 2 neither treated series differed significantly from
    its pre-wetting value. Individual collars varied.
  snapshot_sha256: feb1bde204a9e6edebcb100ceaa671a449a63b6b54cfcbd3378c8995bb973b01
  accessed_at: '2026-12-17T02:00:22.831310Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: ENVO:00000261
  locator: Prior F10 and reviewed savanna material scope.
  summary: The PREGO savanna record has one taxon-source assertion. Its existing graph
    documents Australian savanna-soil burial microcosms. The new Brazilian field site
    is an independent example of the native habitat. The open F10 synonym-scope finding
    remains separate from its mechanism coverage.
  snapshot_sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
  accessed_at: '2026-12-17T02:00:22.831310Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/savanna.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000261
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brasilia-savanna-soil-wetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brasilia-savanna-soil-wetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brasilia-savanna-soil-wetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000261
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water addition and soil-atmosphere flux in a savanna field plot
  outcome: supported
  summary: In July 2000, in a single unburned campo sujo plot 35 km south of Brasília,
    investigators applied water equivalent to 20 or 180 mm of rain, with three collars
    per treatment and three separate unwatered control rings. They measured flux before
    wetting, 30 minutes later, and after 1, 2, 3 and 5 days. Before wetting, mean
    soil nitric oxide flux was approximately 0.1 ng NO–N cm⁻² h⁻¹. At 30 minutes the
    20 and 180 mm additions gave 8.1 and 10.5 ng NO–N cm⁻² h⁻¹, respectively. After
    one day the same treatments gave 1.1 and 2.8. Pinto’s thesis reports that by day
    2 neither treated series differed significantly from its pre-wetting value. Individual
    collars varied. At 30 minutes soil-surface CO₂ flux was approximately 5.0 and
    6.6 µmol CO₂ m⁻² s⁻¹ under 20 and 180 mm of water, respectively (Figure 7, means
    ± SE). Two days after wetting the reported fluxes were statistically indistinguishable
    from pre-wetting values of 1.6–2.0 µmol CO₂ m⁻² s⁻¹. The journal reports P < 0.10
    for the post-wetting increase (Nemenyi test); the two dose-specific means are
    read from the original plotted bars. No control bar is plotted at 30 minutes.
  target_ids:
  - ENVO:00000261
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: brasilia-savanna-soil-wetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The savanna record lacks the measured short-term soil gas response to dry-season
    field wetting in campo sujo
  description: A July 2000 water-addition experiment in an unburned, grass-dominated
    savanna produced short-lived increases in soil-surface nitric oxide and carbon
    dioxide flux.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/savanna.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field water-addition response beside the existing Australian
    soil-burial study.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier graph, append-only history, habitat identity and open synonym
    finding.
  - Keep the two water amounts and both nitric oxide observation times explicit.
  - Report the carbon dioxide observations on their published scale and limit inference
    to the one field plot.
  target_ids:
  - ENVO:00000261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/savanna.yaml
    role: Authoritative study graph
limitations:
- The field plot lay in the IBGE ecological reserve in the central Brazilian Cerrado,
  on acidic Oxisol under open grass-dominated savanna. The selected collars belong
  to the dry-season watering experiment. The researchers also sampled a woodier cerrado
  and separate prescribed-fire plots.
- Chamber concentration changes provide local surface flux estimates. The measurements
  do not partition root and microbial CO₂, identify the biochemical source of NO,
  or measure annual budgets. The figures give means and standard errors. Neither shows
  a 30-minute control bar. Figure 7 baseline bars read roughly 1.5 and 1.4 under 20
  and 180 mm, whereas the Results give 1.6–2.0. The day-2 comparison concerns statistical
  significance rather than identical fluxes. The journal’s Nemenyi P < 0.10 refers
  to the reported temporal response; the thesis figure letters compare time points
  within each arm. No between-dose significance is assigned. The original reports
  no detected N₂O increase after 180 mm and identifies a detection limit of 0.6 ng
  N₂O–N cm⁻² h⁻¹; a zero flux cannot be inferred.
- The PREGO savanna record has one taxon-source assertion. Its existing graph documents
  Australian savanna-soil burial microcosms. The new Brazilian field site is an independent
  example of the native habitat. The open F10 synonym-scope finding remains separate
  from its mechanism coverage.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: The PREGO savanna record has one taxon-source assertion. Its existing
    graph documents Australian savanna-soil burial microcosms. The new Brazilian field
    site is an independent example of the native habitat. The open F10 synonym-scope
    finding remains separate from its mechanism coverage.
```
