# Macroporosity of mechanically loosened pasture mineral soil at Ruakura

- Review: 20261215T222708Z-ruakura-pasture-soil-macroporosity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:25:09.191653Z
- Finished UTC: 2026-12-15T22:27:08.498823Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Forty weeks after mechanical loosening at Ruakura, the 10–15 and 15–20 cm layers of grazed pasture mineral soil had greater macroporosity than the respective control layers. The four plots per treatment came from one farm.

## Scope And Provenance

Mechanical loosening and the two 40-week macroporosity comparisons at Ruakura.

Selection: The original documents mineral Te Kowhai silt loam beneath an established grazed ryegrass and white-clover pasture.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.debc272058 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml | generated | pasture mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.debc272058 | Native validation passed for the existing record. |
| Candidate overlay | passed | True | habitatmech:GOLD.debc272058 | The current and proposed graphs passed native overlay validation. |
| Projected record | passed | True | habitatmech:GOLD.debc272058 | The proposed record passed strict validation. |
| Full native projection | passed | True | habitatmech:GOLD.debc272058 | The proposal changed one of 3,218 records. The assigned paths, prior Irish graph and event history were preserved. |

## Scientific And Domain Assessments

### Pasture mineral material at depth

identity: supported. Targets: habitatmech:GOLD.debc272058.

Both Ruakura sites had the same named mineral silt loam. The selected 10–20 cm material under established grazing fits this owner. The GOLD record provides no link to any trial plot.

### Treatment allocation and measured pore fraction

graph: supported. Targets: habitatmech:GOLD.debc272058.

One field intervention, followed by measurements on intact cores, supports one treatment-response edge at two depths. The field plots supply replication. The statistical test used the subsample averages.

### Distinct evidence for a field response

completeness: supported. Targets: habitatmech:GOLD.debc272058.

The New Zealand trial adds a soil physical response independent of the older Irish laboratory incubation. The previously resolved citation finding is outside this new finding.

## Findings

### F1: Pasture mineral soil lacks the Ruakura field macroporosity comparison

minor / open / confirmed; issue key: gold-debc272058-ruakura-field-macroporosity.

The record currently describes an Irish laboratory incubation. The separate randomized field trial directly measured subsurface pore volume beneath a long-established grazed pasture in New Zealand.

## Recommended Actions And Acceptance Checks

### ACT1

Append the two supported field edges, their native graph event and one session history.

- Verify the printed 40-week percentages, depth ordering, significance and pore diameter against the original Methods and Results.
- Require exact agreement of the single-owner forced canary with the projected scientific content plus the new event. Preserve the prior graph, events, source rows and other records.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml; GOLD 8079, definition and existing Jahangir et al. graph | supports | The retained GOLD path denotes the mineral soil in a pasture. The existing graph measures gaseous nitrogen from pasture subsoil cores collected in Ireland and incubated with carbon amendments. |
| E2 | reviews/structured/20261211T012005Z-pasture-mineral-soil-applied-carbon-assay/review.yaml; F1, gold-debc272058-unverified-citation-pair | supports | The review resolved the prior citation fault after both curator notes were verified. No source-note change is required for the independent New Zealand experiment. |
| E3 | https://doi.org/10.1080/00288233.2000.9513428; Burgess et al. (2000), pp. 280–281, site, design and aeration | supports | The investigators worked in two sites of long-established dairy pasture on the same farm at Ruakura. Both had Te Kowhai silt loam with halloysite. Four 17 × 6 m plots per treatment were allocated in a randomized incomplete plot design. Aerated plots received tine loosening to 22 cm on 7 November 1996. The controls followed the same grazing regime. |
| E4 | https://doi.org/10.1080/00288233.2000.9513428; Methods pp. 282–283, soil bulk density, soil porosity and statistical analysis | supports | The investigators calculated the fraction of the core occupied by pores larger than 30 µm after equilibration at −10 kPa. They averaged subsamples within plots. At 40 weeks, the aerated group included cores from the closed slot and from 10 and 25 cm on both sides. Controls contributed one core per plot and depth. |
| E5 | https://doi.org/10.1080/00288233.2000.9513428; Results p. 285, Macroporosity paragraph and Figure 3 caption | supports | At 40 weeks the authors report 14% versus 10% for loosened versus control plots at 10–15 cm, and 18% versus 13% at 15–20 cm (P &lt; 0.05). The separate Figure 3 plots eight-week measurements. Measurements of total porosity at 40 weeks showed no significant treatment difference (p. 284). |

## Limits And Additional Notes

- The single farm supplied two sites and four replicate plots per arm. Cores and depths within a plot do not supply independent treatment replication.
- The macroporosity contrast concerns pores larger than 30 µm. It supplies no estimate of whole-farm infiltration, solute loss or pasture productivity.
- The published 40-week percentages are rounded treatment values. The authors plotted the separate eight-week data in Figure 3.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T222708Z-ruakura-pasture-soil-macroporosity
kind: record
repository: CultureBotAI/HabitatMech
title: Macroporosity of mechanically loosened pasture mineral soil at Ruakura
started_at: '2026-12-15T22:25:09.191653Z'
finished_at: '2026-12-15T22:27:08.498823Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original publisher Methods and Results,
    the sampled pasture material, both depths and the intervention. A second reader
    independently checked the study design, core positions, timing and depth-specific
    treatment contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Forty weeks after mechanical loosening at Ruakura, the 10–15 and 15–20 cm
  layers of grazed pasture mineral soil had greater macroporosity than the respective
  control layers. The four plots per treatment came from one farm.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    sha256: ee7ba4ebcfea02d43bd1455f7364c650cfb570580e2d6659b9e707516a7093ba
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
    sha256: da170e3a4ee841d8262d91116cd196354b4b4940dd7d3585462b605c9bfbe6dc
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T010835Z-pasture-mineral-soil-carbon-assay-audit/review.yaml
    sha256: e2f4805676d3e16f43fecca84a438d9a08447ce00f75c2eaeab9e57987d56014
    role: context
  - path: reviews/structured/20261211T012005Z-pasture-mineral-soil-applied-carbon-assay/review.yaml
    sha256: f2e2be03a6b3ce5036f1b6e075bcd837bd8222d188046757b89bb548ee162e38
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.debc272058
  label: pasture mineral soil
  path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Pasture mineral soil causal graph overlay
scope:
  description: Mechanical loosening and the two 40-week macroporosity comparisons
    at Ruakura.
  selection: The original documents mineral Te Kowhai silt loam beneath an established
    grazed ryegrass and white-clover pasture.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.debc272058
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  locator: GOLD 8079, definition and existing Jahangir et al. graph
  accessed_at: '2026-12-15T22:27:08.498823Z'
  support: supports
  summary: The retained GOLD path denotes the mineral soil in a pasture. The existing
    graph measures gaseous nitrogen from pasture subsoil cores collected in Ireland
    and incubated with carbon amendments.
  snapshot_sha256: da170e3a4ee841d8262d91116cd196354b4b4940dd7d3585462b605c9bfbe6dc
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T012005Z-pasture-mineral-soil-applied-carbon-assay/review.yaml
  locator: F1, gold-debc272058-unverified-citation-pair
  accessed_at: '2026-12-15T22:27:08.498823Z'
  support: supports
  summary: The review resolved the prior citation fault after both curator notes were
    verified. No source-note change is required for the independent New Zealand experiment.
  snapshot_sha256: f2e2be03a6b3ce5036f1b6e075bcd837bd8222d188046757b89bb548ee162e38
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.2000.9513428
  locator: Burgess et al. (2000), pp. 280–281, site, design and aeration
  accessed_at: '2026-12-15T22:27:08.498823Z'
  support: supports
  summary: The investigators worked in two sites of long-established dairy pasture
    on the same farm at Ruakura. Both had Te Kowhai silt loam with halloysite. Four
    17 × 6 m plots per treatment were allocated in a randomized incomplete plot design.
    Aerated plots received tine loosening to 22 cm on 7 November 1996. The controls
    followed the same grazing regime.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.2000.9513428
  locator: Methods pp. 282–283, soil bulk density, soil porosity and statistical analysis
  accessed_at: '2026-12-15T22:27:08.498823Z'
  support: supports
  summary: The investigators calculated the fraction of the core occupied by pores
    larger than 30 µm after equilibration at −10 kPa. They averaged subsamples within
    plots. At 40 weeks, the aerated group included cores from the closed slot and
    from 10 and 25 cm on both sides. Controls contributed one core per plot and depth.
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.2000.9513428
  locator: Results p. 285, Macroporosity paragraph and Figure 3 caption
  accessed_at: '2026-12-15T22:27:08.498823Z'
  support: supports
  summary: At 40 weeks the authors report 14% versus 10% for loosened versus control
    plots at 10–15 cm, and 18% versus 13% at 15–20 cm (P < 0.05). The separate Figure
    3 plots eight-week measurements. Measurements of total porosity at 40 weeks showed
    no significant treatment difference (p. 284).
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: Native validation passed for the existing record.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/ruakura/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The current and proposed graphs passed native overlay validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/ruakura/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The proposed record passed strict validation.
- check_id: C4
  name: Full native projection
  command: python .temp/ruakura/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The proposal changed one of 3,218 records. The assigned paths, prior Irish
    graph and event history were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Pasture mineral material at depth
  outcome: supported
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Both Ruakura sites had the same named mineral silt loam. The selected 10–20
    cm material under established grazing fits this owner. The GOLD record provides
    no link to any trial plot.
- assessment_id: A2
  area: graph
  topic: Treatment allocation and measured pore fraction
  outcome: supported
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E3
  - E4
  - E5
  summary: One field intervention, followed by measurements on intact cores, supports
    one treatment-response edge at two depths. The field plots supply replication.
    The statistical test used the subsample averages.
- assessment_id: A3
  area: completeness
  topic: Distinct evidence for a field response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The New Zealand trial adds a soil physical response independent of the
    older Irish laboratory incubation. The previously resolved citation finding is
    outside this new finding.
findings:
- finding_id: F1
  issue_key: gold-debc272058-ruakura-field-macroporosity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Pasture mineral soil lacks the Ruakura field macroporosity comparison
  description: The record currently describes an Irish laboratory incubation. The
    separate randomized field trial directly measured subsurface pore volume beneath
    a long-established grazed pasture in New Zealand.
  target_ids:
  - habitatmech:GOLD.debc272058
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Pasture mineral soil causal graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the two supported field edges, their native graph event and
    one session history.
  target_ids:
  - habitatmech:GOLD.debc272058
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Pasture mineral soil causal graph overlay
  acceptance_checks:
  - Verify the printed 40-week percentages, depth ordering, significance and pore
    diameter against the original Methods and Results.
  - Require exact agreement of the single-owner forced canary with the projected scientific
    content plus the new event. Preserve the prior graph, events, source rows and
    other records.
limitations:
- The single farm supplied two sites and four replicate plots per arm. Cores and depths
  within a plot do not supply independent treatment replication.
- The macroporosity contrast concerns pores larger than 30 µm. It supplies no estimate
  of whole-farm infiltration, solute loss or pasture productivity.
- The published 40-week percentages are rounded treatment values. The authors plotted
  the separate eight-week data in Figure 3.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T010835Z-pasture-mineral-soil-carbon-assay-audit
  relationship: Review of the prior incubation and record notes.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T012005Z-pasture-mineral-soil-applied-carbon-assay
  relationship: Applied review resolving the earlier citation finding.
```
