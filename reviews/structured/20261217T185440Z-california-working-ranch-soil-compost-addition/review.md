# Compost effects on California grazed rangeland soil carbon and nitrogen cycling

- Review: 20261217T185440Z-california-working-ranch-soil-compost-addition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:53:12.326570Z
- Finished UTC: 2026-12-17T18:54:40.625494Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across non-peat sites the surface mineral soil carbon stock in treated plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). Santa Barbara County soils from the treated plots had higher potential respiration in the laboratory than control soil in the 0–10 cm layer (P &lt; 0.05). In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control soil (P &lt; 0.05). Ammonification showed no significant treatment effect.

## Scope And Provenance

Field soil carbon stocks in California grazed rangelands and process assays of soil from one county.

Selection: The primary study documents grazed ranch soils and paired plots across sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9f50f7db57ac72f9494117525914da9f1584e68b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.84791b320c | data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml | generated | ranch agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |

## Scientific And Domain Assessments

### Ranch soil response to a surface compost amendment

evidence: supported. Targets: habitatmech:GOLD.84791b320c.

The investigators established paired treatment and control plots at California grazed rangeland sites. At the new sites they randomly assigned one side to receive a surface compost application in 2016. Two older sites had received compost in 2008. Across non-peat sites the surface mineral soil carbon stock in treated plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). The 2017 soil carbon concentrations did not differ significantly between treatments. The authors interpreted the stock result in light of both concentration and bulk density. Santa Barbara County soils from the treated plots had higher potential respiration in the laboratory than control soil in the 0–10 cm layer (P &lt; 0.05). In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control soil (P &lt; 0.05). Ammonification showed no significant treatment effect.

## Findings

### F1: Compost changed measured surface carbon stocks and potential nitrogen cycling

minor / open / confirmed; issue key: california-working-ranch-soil-compost-addition.

The investigators established paired treatment and control plots at California grazed rangeland sites. At the new sites they randomly assigned one side to receive a surface compost application in 2016. Two older sites had received compost in 2008. Across non-peat sites the surface mineral soil carbon stock in treated plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). The 2017 soil carbon concentrations did not differ significantly between treatments. The authors interpreted the stock result in light of both concentration and bulk density. Santa Barbara County soils from the treated plots had higher potential respiration in the laboratory than control soil in the 0–10 cm layer (P &lt; 0.05). In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control soil (P &lt; 0.05). Ammonification showed no significant treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field stock comparison and the site-specific respiration and nitrogen assays with their separate study designs.

- Distinguish the all-site estimate from the subset treated in 2016.
- Retain the null carbon concentration and ammonification results alongside the reported differences.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml; Native identity and source attestation | supports | The primary study documents grazed ranch soils and paired plots across sites. |
| E2 | https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf; Chapter 2 study objectives, sampling design and Figure 2.1 | supports | The investigators established paired treatment and control plots at California grazed rangeland sites. At the new sites they randomly assigned one side to receive a surface compost application in 2016. Two older sites had received compost in 2008. |
| E3 | https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf; Chapter 2 results and Figure 2.3, non-peat sites and new sites | supports | Across non-peat sites the surface mineral soil carbon stock in treated plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). The 2017 soil carbon concentrations did not differ significantly between treatments. The authors interpreted the stock result in light of both concentration and bulk density. |
| E4 | https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf; Santa Barbara County incubations, Chapter 2 results and Figures 2.5–2.6 | supports | Santa Barbara County soils from the treated plots had higher potential respiration in the laboratory than control soil in the 0–10 cm layer (P &lt; 0.05). In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control soil (P &lt; 0.05). Ammonification showed no significant treatment effect. |

## Limits And Additional Notes

- The new plots supplied a one-growing-season comparison. The all-site carbon-stock estimate also includes two older treatments. A flooded site and an unusually variable peat soil were excluded from the stock analysis.
- The Santa Barbara incubations measured potential rates. They do not quantify field emissions, nitrogen export, microbial taxa or long-term sequestration.
- The GOLD path is a hierarchy node with zero direct assertions. The working-ranch study is an independent example of the curated soil habitat.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T185440Z-california-working-ranch-soil-compost-addition
kind: record
repository: CultureBotAI/HabitatMech
title: Compost effects on California grazed rangeland soil carbon and nitrogen cycling
started_at: '2026-12-17T18:53:12.326570Z'
finished_at: '2026-12-17T18:54:40.625494Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the report design, exclusions, soil stock figure and discussion,
    and the Santa Barbara incubation results. Checked the historical GOLD row and
    both earlier graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across non-peat sites the surface mineral soil carbon stock in treated plots
  averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated
  sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). Santa
  Barbara County soils from the treated plots had higher potential respiration in
  the laboratory than control soil in the 0–10 cm layer (P < 0.05). In the Santa Barbara
  assays, potential net nitrification averaged 17 ± 1 micrograms nitrate N per gram
  over 30 days for compost-amended soil and 22 ± 1 for control soil (P < 0.05). Ammonification
  showed no significant treatment effect.
source:
  git_revision: 9f50f7db57ac72f9494117525914da9f1584e68b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
    sha256: 189fd51ed32375979879bfceec2336b37051426d3968392ba49579160a4d6b96
    role: target
  - path: reviews/structured/20261216T075250Z-san-joaquin-ranch-soil-bulk-density/review.yaml
    sha256: 0c15da93a3cc7d814ed1e1d211b486e131a4ad14d864b3931d2bd6517976f00b
    role: context
targets:
- target_id: habitatmech:GOLD.84791b320c
  label: ranch agricultural soil
  path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
scope:
  description: Field soil carbon stocks in California grazed rangelands and process
    assays of soil from one county.
  selection: The primary study documents grazed ranch soils and paired plots across
    sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.84791b320c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  locator: Native identity and source attestation
  summary: The primary study documents grazed ranch soils and paired plots across
    sites.
  snapshot_sha256: 189fd51ed32375979879bfceec2336b37051426d3968392ba49579160a4d6b96
  accessed_at: '2026-12-17T18:54:40.625494Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf
  locator: Chapter 2 study objectives, sampling design and Figure 2.1
  summary: The investigators established paired treatment and control plots at California
    grazed rangeland sites. At the new sites they randomly assigned one side to receive
    a surface compost application in 2016. Two older sites had received compost in
    2008.
  snapshot_sha256: f08391064b9a61bfb41325173a0c18c05a42eb059e731c4dcb1a2cb253084281
  accessed_at: '2026-12-17T18:54:40.625494Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf
  locator: Chapter 2 results and Figure 2.3, non-peat sites and new sites
  summary: Across non-peat sites the surface mineral soil carbon stock in treated
    plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly
    treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P =
    0.05). The 2017 soil carbon concentrations did not differ significantly between
    treatments. The authors interpreted the stock result in light of both concentration
    and bulk density.
  snapshot_sha256: f08391064b9a61bfb41325173a0c18c05a42eb059e731c4dcb1a2cb253084281
  accessed_at: '2026-12-17T18:54:40.625494Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.energy.ca.gov/sites/default/files/2019-11/Agriculture_CCCA4-CNRA-2018-002_ADA.pdf
  locator: Santa Barbara County incubations, Chapter 2 results and Figures 2.5–2.6
  summary: Santa Barbara County soils from the treated plots had higher potential
    respiration in the laboratory than control soil in the 0–10 cm layer (P < 0.05).
    In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms
    nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control
    soil (P < 0.05). Ammonification showed no significant treatment effect.
  snapshot_sha256: f08391064b9a61bfb41325173a0c18c05a42eb059e731c4dcb1a2cb253084281
  accessed_at: '2026-12-17T18:54:40.625494Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/california-working-ranch-soil-compost-addition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/california-working-ranch-soil-compost-addition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/california-working-ranch-soil-compost-addition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ranch soil response to a surface compost amendment
  outcome: supported
  summary: The investigators established paired treatment and control plots at California
    grazed rangeland sites. At the new sites they randomly assigned one side to receive
    a surface compost application in 2016. Two older sites had received compost in
    2008. Across non-peat sites the surface mineral soil carbon stock in treated plots
    averaged 2.1 ± 1.0 megagrams C per hectare above paired controls. For newly treated
    sites alone the difference was 1.9 ± 1.1 megagrams C per hectare (P = 0.05). The
    2017 soil carbon concentrations did not differ significantly between treatments.
    The authors interpreted the stock result in light of both concentration and bulk
    density. Santa Barbara County soils from the treated plots had higher potential
    respiration in the laboratory than control soil in the 0–10 cm layer (P < 0.05).
    In the Santa Barbara assays, potential net nitrification averaged 17 ± 1 micrograms
    nitrate N per gram over 30 days for compost-amended soil and 22 ± 1 for control
    soil (P < 0.05). Ammonification showed no significant treatment effect.
  target_ids:
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: california-working-ranch-soil-compost-addition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Compost changed measured surface carbon stocks and potential nitrogen cycling
  description: The investigators established paired treatment and control plots at
    California grazed rangeland sites. At the new sites they randomly assigned one
    side to receive a surface compost application in 2016. Two older sites had received
    compost in 2008. Across non-peat sites the surface mineral soil carbon stock in
    treated plots averaged 2.1 ± 1.0 megagrams C per hectare above paired controls.
    For newly treated sites alone the difference was 1.9 ± 1.1 megagrams C per hectare
    (P = 0.05). The 2017 soil carbon concentrations did not differ significantly between
    treatments. The authors interpreted the stock result in light of both concentration
    and bulk density. Santa Barbara County soils from the treated plots had higher
    potential respiration in the laboratory than control soil in the 0–10 cm layer
    (P < 0.05). In the Santa Barbara assays, potential net nitrification averaged
    17 ± 1 micrograms nitrate N per gram over 30 days for compost-amended soil and
    22 ± 1 for control soil (P < 0.05). Ammonification showed no significant treatment
    effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field stock comparison and the site-specific respiration and
    nitrogen assays with their separate study designs.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish the all-site estimate from the subset treated in 2016.
  - Retain the null carbon concentration and ammonification results alongside the
    reported differences.
  target_ids:
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
limitations:
- The new plots supplied a one-growing-season comparison. The all-site carbon-stock
  estimate also includes two older treatments. A flooded site and an unusually variable
  peat soil were excluded from the stock analysis.
- The Santa Barbara incubations measured potential rates. They do not quantify field
  emissions, nitrogen export, microbial taxa or long-term sequestration.
- The GOLD path is a hierarchy node with zero direct assertions. The working-ranch
  study is an independent example of the curated soil habitat.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T075250Z-san-joaquin-ranch-soil-bulk-density
  relationship: The San Joaquin review documented another grazed ranch soil and its
    bulk-density comparison. This study experimentally assigned compost.
```
