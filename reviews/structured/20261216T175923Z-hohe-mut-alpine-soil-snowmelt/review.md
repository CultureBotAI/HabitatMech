# Snow removal and the timing of spring soil changes at Hohe Mut

- Review: 20261216T175923Z-hohe-mut-alpine-soil-snowmelt
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:58:06.667403Z
- Finished UTC: 2026-12-16T17:59:23.297883Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Removing snow from alpine grassland plots at Hohe Mut advanced snowmelt and the spring declines in soil microbial biomass and available ammonium.

## Scope And Provenance

Spring changes in alpine grassland soil under manipulated snow cover at Hohe Mut in 2017.

Selection: The researchers sampled shallow podzol beneath alpine grassland at 2,650 m. The samples belong to the alpine-soil record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cbd2fc2cd89a9420d278e8204e8f693ce96078d2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005741 | The native validation passed. |
| overlay | passed | True | ENVO:00005741 | The native validation passed. |
| strict | passed | True | ENVO:00005741 | The native validation passed. |

## Scientific And Domain Assessments

### Date of snowmelt and timing of changes in alpine soil microbial biomass and available ammonium

evidence: supported. Targets: ENVO:00005741.

In 2017, Broadbent and colleagues randomly assigned fifteen plots on shallow podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition or undisturbed snow. Each treatment had five plots. Snow disappeared from removal plots an average of three days before controls and ten days before addition plots. By 1 June, four of five removal plots and none of the addition plots had lost all their snow. The seasonal decline in soil microbial biomass occurred earlier on snow-removal plots than on controls. The authors estimated biomass from phospholipid fatty acids in soil samples. Available ammonium in soil declined earlier in the snow-removal plots than in the controls during the transition from winter to summer.

## Findings

### F1: Snow-removal plots show earlier transitions in alpine soil

minor / open / confirmed; issue key: hohe-mut-alpine-soil-snowmelt.

In 2017, Broadbent and colleagues randomly assigned fifteen plots on shallow podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition or undisturbed snow. Each treatment had five plots. Snow disappeared from removal plots an average of three days before controls and ten days before addition plots. By 1 June, four of five removal plots and none of the addition plots had lost all their snow. The seasonal decline in soil microbial biomass occurred earlier on snow-removal plots than on controls. The authors estimated biomass from phospholipid fatty acids in soil samples. Available ammonium in soil declined earlier in the snow-removal plots than in the controls during the transition from winter to summer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the differences in melt dates and timing of changes in soil microbial biomass and available ammonium measured at Hohe Mut.

- Identify the comparison group for each timing difference.
- Distinguish timing of the soil responses from their magnitude.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alpine_soil.yaml; Native identity and source attestation | supports | The researchers sampled shallow podzol beneath alpine grassland at 2,650 m. The samples belong to the alpine-soil record. |
| E2 | https://doi.org/10.1038/s41396-021-00922-0; Results on spring snow manipulation, Figures 1 and 4. | supports | Removing snow from alpine grassland plots at Hohe Mut advanced snowmelt and the spring declines in soil microbial biomass and available ammonium. |
| E3 | https://doi.org/10.1038/s41396-021-00922-0; Experimental design and soil sampling, pp. 2265–2266. | supports | In 2017, Broadbent and colleagues randomly assigned fifteen plots on shallow podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition or undisturbed snow. Each treatment had five plots. |
| E4 | https://doi.org/10.1038/s41396-021-00922-0; Results on snowmelt timing, p. 2271, and Supplementary Figure S1. | supports | Snow disappeared from removal plots an average of three days before controls and ten days before addition plots. By 1 June, four of five removal plots and none of the addition plots had lost all their snow. |
| E5 | https://doi.org/10.1038/s41396-021-00922-0; Figure 1a–b, PLFA methods and results on timing, p. 2271. | supports | The seasonal decline in soil microbial biomass occurred earlier on snow-removal plots than on controls. The authors estimated biomass from phospholipid fatty acids in soil samples. |
| E6 | https://doi.org/10.1038/s41396-021-00922-0; Figure 4 and results on available ammonium, p. 2271. | supports | Available ammonium in soil declined earlier in the snow-removal plots than in the controls during the transition from winter to summer. |

## Limits And Additional Notes

- The experiment covered a single spring and a single high-alpine grassland site.
- At comparable stages of melt (removal on 1 June, controls on 8 June and addition on 12 June), the authors found no significant treatment differences in the measured variables.
- The winter-to-summer percentage changes describe seasonal contrasts across treatments. The study did not attribute those percentages to snow removal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T175923Z-hohe-mut-alpine-soil-snowmelt
kind: record
repository: CultureBotAI/HabitatMech
title: Snow removal and the timing of spring soil changes at Hohe Mut
started_at: '2026-12-16T17:58:06.667403Z'
finished_at: '2026-12-16T17:59:23.297883Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published experiment, compared the snowmelt dates and
    soil response trajectories in the results and Figures 1 and 4, and checked the
    analysis at matched stages of melt.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Removing snow from alpine grassland plots at Hohe Mut advanced snowmelt and
  the spring declines in soil microbial biomass and available ammonium.
source:
  git_revision: cbd2fc2cd89a9420d278e8204e8f693ce96078d2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 9c570b8f011f6e70bf53844fe3a9315f3fb6a994834c93efb53f218ebd17e7ee
    role: target
  - path: reviews/structured/20261216T080711Z-niwot-alpine-talus/review.yaml
    sha256: 21de00f9182f252f3aaf67224bf09e93426625efc3ca02b42df5ac6bb7123184
    role: context
targets:
- target_id: ENVO:00005741
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
scope:
  description: Spring changes in alpine grassland soil under manipulated snow cover
    at Hohe Mut in 2017.
  selection: The researchers sampled shallow podzol beneath alpine grassland at 2,650
    m. The samples belong to the alpine-soil record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alpine_soil.yaml
  locator: Native identity and source attestation
  summary: The researchers sampled shallow podzol beneath alpine grassland at 2,650
    m. The samples belong to the alpine-soil record.
  snapshot_sha256: 9c570b8f011f6e70bf53844fe3a9315f3fb6a994834c93efb53f218ebd17e7ee
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-00922-0
  locator: Results on spring snow manipulation, Figures 1 and 4.
  summary: Removing snow from alpine grassland plots at Hohe Mut advanced snowmelt
    and the spring declines in soil microbial biomass and available ammonium.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-00922-0
  locator: Experimental design and soil sampling, pp. 2265–2266.
  summary: In 2017, Broadbent and colleagues randomly assigned fifteen plots on shallow
    podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition or undisturbed
    snow. Each treatment had five plots.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-00922-0
  locator: Results on snowmelt timing, p. 2271, and Supplementary Figure S1.
  summary: Snow disappeared from removal plots an average of three days before controls
    and ten days before addition plots. By 1 June, four of five removal plots and
    none of the addition plots had lost all their snow.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-00922-0
  locator: Figure 1a–b, PLFA methods and results on timing, p. 2271.
  summary: The seasonal decline in soil microbial biomass occurred earlier on snow-removal
    plots than on controls. The authors estimated biomass from phospholipid fatty
    acids in soil samples.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-021-00922-0
  locator: Figure 4 and results on available ammonium, p. 2271.
  summary: Available ammonium in soil declined earlier in the snow-removal plots than
    in the controls during the transition from winter to summer.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-16T17:59:23.297883Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hohe-mut-alpine-soil-snowmelt/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hohe-mut-alpine-soil-snowmelt/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hohe-mut-alpine-soil-snowmelt/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Date of snowmelt and timing of changes in alpine soil microbial biomass and
    available ammonium
  outcome: supported
  summary: In 2017, Broadbent and colleagues randomly assigned fifteen plots on shallow
    podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition or undisturbed
    snow. Each treatment had five plots. Snow disappeared from removal plots an average
    of three days before controls and ten days before addition plots. By 1 June, four
    of five removal plots and none of the addition plots had lost all their snow.
    The seasonal decline in soil microbial biomass occurred earlier on snow-removal
    plots than on controls. The authors estimated biomass from phospholipid fatty
    acids in soil samples. Available ammonium in soil declined earlier in the snow-removal
    plots than in the controls during the transition from winter to summer.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: hohe-mut-alpine-soil-snowmelt
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Snow-removal plots show earlier transitions in alpine soil
  description: In 2017, Broadbent and colleagues randomly assigned fifteen plots on
    shallow podzol at Hohe Mut, Austria (2,650 m), to snow removal, snow addition
    or undisturbed snow. Each treatment had five plots. Snow disappeared from removal
    plots an average of three days before controls and ten days before addition plots.
    By 1 June, four of five removal plots and none of the addition plots had lost
    all their snow. The seasonal decline in soil microbial biomass occurred earlier
    on snow-removal plots than on controls. The authors estimated biomass from phospholipid
    fatty acids in soil samples. Available ammonium in soil declined earlier in the
    snow-removal plots than in the controls during the transition from winter to summer.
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
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the differences in melt dates and timing of changes in soil microbial
    biomass and available ammonium measured at Hohe Mut.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the comparison group for each timing difference.
  - Distinguish timing of the soil responses from their magnitude.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- The experiment covered a single spring and a single high-alpine grassland site.
- At comparable stages of melt (removal on 1 June, controls on 8 June and addition
  on 12 June), the authors found no significant treatment differences in the measured
  variables.
- The winter-to-summer percentage changes describe seasonal contrasts across treatments.
  The study did not attribute those percentages to snow removal.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T080711Z-niwot-alpine-talus
  relationship: The Niwot Ridge study compared soil cover and nitrogen mineralization
    on talus. This experiment manipulated snow cover on alpine grassland soil.
```
