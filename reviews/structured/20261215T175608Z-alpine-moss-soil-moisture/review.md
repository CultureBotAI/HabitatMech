# Active moss cover and surface water content in Yukon shrub tundra

- Review: 20261215T175608Z-alpine-moss-soil-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T17:54:45.865554Z
- Finished UTC: 2026-12-15T17:56:08.502564Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In paired shrub plots, clipping the green moss layer led to higher summer volumetric water content in the upper 12 cm below the plot surface. The original workbook reproduces the published 32% and 19% treatment averages.

## Scope And Provenance

The moss-associated environment in alpine shrub tundra of the Ruby Range in southwestern Yukon during the 2012–2013 field experiment.

Selection: Researchers manipulated the living moss layer under two shrub species. Its near-surface environment falls within the native definition of a bryophyte-associated environment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35beb98884 | data/habitats/host_associated/bryophytes.yaml | generated | bryophyte-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |

## Scientific And Domain Assessments

### Treatment assignment and water content measured relative to the plot surface

evidence: supported. Targets: habitatmech:GOLD.35beb98884.

Moss clipping was randomized within shrub pairs at ten sites. The 240 readings in the microhabitat worksheet represent repeated measurements from 40 plots. They reproduce the published treatment means, and the authors’ mixed model supports the contrast.

## Findings

### F1: The bryophyte-associated environment lacks the Yukon clipping experiment

minor / open / confirmed; issue key: alpine-moss-soil-moisture.

The existing record supports a moss-associated field habitat. A published randomized removal experiment measures the influence of its active layer on near-surface water content in one alpine valley.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired clipping experiment and its summer volumetric water-content contrast under Betula and Salix shrubs in the Ruby Range.

- Check the surface-relative probe depth, the 5 cm clipping treatment, the season and the number of independent plots.
- Reconcile both treatment averages with the S1 microhabitat worksheet and the moss term in Table 2.
- Keep inferred hydrological explanations separate from the observed water-content response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/bryophytes.yaml; Native plant-associated environment definition and GOLD host path | supports | The record covers environments associated with bryophytes, including the living moss layer studied in the Yukon. |
| E2 | https://doi.org/10.1371/journal.pone.0164143; Study area, experimental design, soil properties, Table 2 and Figure 3c | supports | Randomly clipping the green moss layer increased subsequent summer water content in the top 12 cm below the plot surface. |
| E3 | https://doi.org/10.1371/journal.pone.0164143.s002; S1 File, microhabitat worksheet, site, plotID, moss, spp, VWC and date1 columns | supports | Observations from 20 clipped plots averaged 31.55% across the summer visits. The 20 intact plots averaged 19.23%. |

## Limits And Additional Notes

- Clipping changed the height and composition of the surface. The probe sampled relative to that surface in each treatment.
- The treatment averages pool two shrub species and three summer dates in one Yukon valley.
- The study did not directly measure the infiltration and evaporation fluxes that could account for the moisture difference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T175608Z-alpine-moss-soil-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Active moss cover and surface water content in Yukon shrub tundra
started_at: '2026-12-15T17:54:45.865554Z'
finished_at: '2026-12-15T17:56:08.502564Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the field methods, Table 2, Figure 3c and accompanying
    results and recalculated both means directly from the authors’ workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In paired shrub plots, clipping the green moss layer led to higher summer
  volumetric water content in the upper 12 cm below the plot surface. The original
  workbook reproduces the published 32% and 19% treatment averages.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/bryophytes.yaml
    sha256: a66dd2e94ad1bfeb493f060c6bd65d6cde8ecaafe7be234f4ed2ab91c8d84aee
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261015T193009Z-bryophytes-record/review.yaml
    sha256: f16e0eae49616c1cb7ecf2cad206a19faf08b2d276cf3049a880a3738c258005
    role: context
targets:
- target_id: habitatmech:GOLD.35beb98884
  label: bryophyte-associated environment
  path: data/habitats/host_associated/bryophytes.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
scope:
  description: The moss-associated environment in alpine shrub tundra of the Ruby
    Range in southwestern Yukon during the 2012–2013 field experiment.
  selection: Researchers manipulated the living moss layer under two shrub species.
    Its near-surface environment falls within the native definition of a bryophyte-associated
    environment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35beb98884
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/bryophytes.yaml
  locator: Native plant-associated environment definition and GOLD host path
  summary: The record covers environments associated with bryophytes, including the
    living moss layer studied in the Yukon.
  snapshot_sha256: a66dd2e94ad1bfeb493f060c6bd65d6cde8ecaafe7be234f4ed2ab91c8d84aee
  accessed_at: '2026-12-15T17:56:08.502564Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0164143
  locator: Study area, experimental design, soil properties, Table 2 and Figure 3c
  summary: Randomly clipping the green moss layer increased subsequent summer water
    content in the top 12 cm below the plot surface.
  snapshot_sha256: cd542c62d105f6c5b5b2630170909aba1b82543f5cd138b92d9589d370ec93e4
  accessed_at: '2026-12-15T17:56:08.502564Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0164143.s002
  locator: S1 File, microhabitat worksheet, site, plotID, moss, spp, VWC and date1
    columns
  summary: Observations from 20 clipped plots averaged 31.55% across the summer visits.
    The 20 intact plots averaged 19.23%.
  snapshot_sha256: 80368a1f353847f283cd491ae8c235fc07af0f55aaf99706fd427aeb48adbde3
  accessed_at: '2026-12-15T17:56:08.502564Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/bryophytes.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/alpine-moss-soil-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/alpine-moss-soil-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/alpine-moss-soil-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Treatment assignment and water content measured relative to the plot surface
  outcome: supported
  summary: Moss clipping was randomized within shrub pairs at ten sites. The 240 readings
    in the microhabitat worksheet represent repeated measurements from 40 plots. They
    reproduce the published treatment means, and the authors’ mixed model supports
    the contrast.
  target_ids:
  - habitatmech:GOLD.35beb98884
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: alpine-moss-soil-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bryophyte-associated environment lacks the Yukon clipping experiment
  description: The existing record supports a moss-associated field habitat. A published
    randomized removal experiment measures the influence of its active layer on near-surface
    water content in one alpine valley.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.35beb98884
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired clipping experiment and its summer volumetric water-content
    contrast under Betula and Salix shrubs in the Ruby Range.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the surface-relative probe depth, the 5 cm clipping treatment, the season
    and the number of independent plots.
  - Reconcile both treatment averages with the S1 microhabitat worksheet and the moss
    term in Table 2.
  - Keep inferred hydrological explanations separate from the observed water-content
    response.
  target_ids:
  - habitatmech:GOLD.35beb98884
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
limitations:
- Clipping changed the height and composition of the surface. The probe sampled relative
  to that surface in each treatment.
- The treatment averages pool two shrub species and three summer dates in one Yukon
  valley.
- The study did not directly measure the infiltration and evaporation fluxes that
  could account for the moisture difference.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261015T193009Z-bryophytes-record
  relationship: Earlier scientific review of the GOLD bryophyte host record
```
