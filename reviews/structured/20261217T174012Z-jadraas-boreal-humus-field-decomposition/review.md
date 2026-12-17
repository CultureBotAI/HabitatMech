# Review pine root exclusion and shrub removal in Jädraås mor humus

- Review: 20261217T174012Z-jadraas-boreal-humus-field-decomposition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:38:13.516843Z
- Finished UTC: 2026-12-17T17:40:12.803073Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the second field installation, 17-month humus bags in shrub-removal plots had more fungal ITS2 copies and greater net mass loss where surrounding pine roots retained access. Pine and shrub treatments also shifted fungal community composition.

## Scope And Provenance

Assess factorial treatment effects in field-deployed native boreal humus.

Selection: The investigators collected humus from the deeper, fully organic part of the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden. They mixed the material, removed coarse roots and redeployed it in the same forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9607a99387165a783f68ba334a2dd7b13c724fa8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.68f93ab25d | data/habitats/terrestrial/humus__4ab1afcf.yaml | generated | boreal forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.68f93ab25d | The native validation passed. |

## Scientific And Domain Assessments

### Fungal communities and mass loss in boreal humus under pine root exclusion and shrub removal

evidence: supported. Targets: habitatmech:GOLD.68f93ab25d.

The investigators collected humus from the deeper, fully organic part of the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden. They mixed the material, removed coarse roots and redeployed it in the same forest. Eight field blocks each held five plots. Four crossed shrub presence or removal with pine root access or exclusion in the surrounding soil. A fifth plot had an initial root cut and allowed regrowth. Humus bags at 5–10 cm admitted fungal hyphae and fine ericaceous roots while excluding pine roots themselves. Sets installed in June 2017 and June 2018 had separate 5- and 17-month harvests. With shrubs removed, mean fungal ITS2 abundance in humus was 3.94 ± 0.50 billion copies per g dry substrate with pine roots in the surrounding plot and 1.58 ± 0.28 billion with pine roots excluded. The June 2018 set was harvested on 20 November 2019 after 17 months. Each mean and SE uses eight bags, one per field block. The paper reports an overall positive pine effect on this marker for this set and harvest. Gene copies estimate fungal abundance. In the same shrub-removal plots, humus bags lost 30.43 ± 2.09% and 26.27 ± 0.47% of initial dry mass with and without pine root access in the surrounding plot. With shrubs present the corresponding means were 23.24% and 25.48%. The second-set model found a pine × shrub × incubation interaction (F = 12.9, denominator df = 27, P = 0.001). The recorded mass change includes material entering and leaving the bags. Across field sets and incubation times, humus fungal community composition differed with pine root access (PERMANOVA F = 3.49, R² = 0.021, P = 0.001), shrub presence (F = 2.05, R² = 0.012, P = 0.001) and their interaction (F = 1.57, R² = 0.009, P = 0.007). The pine-by-duration interaction was also significant (P = 0.011). These tests use the four factorial treatments across both installations and harvests. The eight blocks replicated treatments within one stand. The disturbed control was displayed outside the primary factorial tests. The mass and copy-number contrasts describe recovered material in mesh bags. Drought varied between years, plot root exclusions affected multiple processes, and neither marker concentrations nor net dry-mass changes apportioned carbon loss to individual fungi. Guild relationships with decomposition were modeled.

## Findings

### F1: Jädraås field exclusions support a distinct boreal humus study

minor / open / confirmed; issue key: jadraas-boreal-humus-field-decomposition.

In the second field installation, 17-month humus bags in shrub-removal plots had more fungal ITS2 copies and greater net mass loss where surrounding pine roots retained access. Pine and shrub treatments also shifted fungal community composition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched field substrate, treatments, fungal marker, net mass loss and fungal community comparisons.

- Preserve the three previous studies and native grouping.
- Use the same substrate and harvest for the dry-mass and abundance contrasts and identify the complete plot denominator.
- State the factorial statistical scope and the limits of attributing mass loss to any fungal group.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.68f93ab25d; Reviewed boreal forest humus identity, native source and earlier studies. | supports | The investigators collected humus from the deeper, fully organic part of the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden. They mixed the material, removed coarse roots and redeployed it in the same forest. |
| E2 | DOI:10.1111/nph.70316; Methods, study site and ingrowth bag layout, Figures 1 and 4. | supports | Eight field blocks each held five plots. Four crossed shrub presence or removal with pine root access or exclusion in the surrounding soil. A fifth plot had an initial root cut and allowed regrowth. Humus bags at 5–10 cm admitted fungal hyphae and fine ericaceous roots while excluding pine roots themselves. Sets installed in June 2017 and June 2018 had separate 5- and 17-month harvests. |
| E3 | DOI:10.1111/nph.70316; Investigator metadata.txt set B, Humus, 17-month E/TE/C/T rows. Figures 1b, 4d, Table 1b and supplemental Table S3. | supports | With shrubs removed, mean fungal ITS2 abundance in humus was 3.94 ± 0.50 billion copies per g dry substrate with pine roots in the surrounding plot and 1.58 ± 0.28 billion with pine roots excluded. The June 2018 set was harvested on 20 November 2019 after 17 months. Each mean and SE uses eight bags, one per field block. The paper reports an overall positive pine effect on this marker for this set and harvest. Gene copies estimate fungal abundance. In the same shrub-removal plots, humus bags lost 30.43 ± 2.09% and 26.27 ± 0.47% of initial dry mass with and without pine root access in the surrounding plot. With shrubs present the corresponding means were 23.24% and 25.48%. The second-set model found a pine × shrub × incubation interaction (F = 12.9, denominator df = 27, P = 0.001). The recorded mass change includes material entering and leaving the bags. Across field sets and incubation times, humus fungal community composition differed with pine root access (PERMANOVA F = 3.49, R² = 0.021, P = 0.001), shrub presence (F = 2.05, R² = 0.012, P = 0.001) and their interaction (F = 1.57, R² = 0.009, P = 0.007). The pine-by-duration interaction was also significant (P = 0.011). These tests use the four factorial treatments across both installations and harvests. The eight blocks replicated treatments within one stand. The disturbed control was displayed outside the primary factorial tests. The mass and copy-number contrasts describe recovered material in mesh bags. Drought varied between years, plot root exclusions affected multiple processes, and neither marker concentrations nor net dry-mass changes apportioned carbon loss to individual fungi. Guild relationships with decomposition were modeled. |
| E4 | 20261217T152632Z-svartberget-boreal-humus-microbial-lipids; Earlier Svartberget study on the same owner. | supports | The earlier studies describe fungal recolonization of boreal humus at different placements, a Finnish wood ash treatment, and nitrogen-associated lipid markers at Svartberget. The Jädraås study crossed surrounding root and shrub treatments and recovered the humus itself at specified times. |

## Limits And Additional Notes

- The eight blocks replicated treatments within one stand. The disturbed control was displayed outside the primary factorial tests. The mass and copy-number contrasts describe recovered material in mesh bags. Drought varied between years, plot root exclusions affected multiple processes, and neither marker concentrations nor net dry-mass changes apportioned carbon loss to individual fungi. Guild relationships with decomposition were modeled.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T174012Z-jadraas-boreal-humus-field-decomposition
kind: record
repository: CultureBotAI/HabitatMech
title: Review pine root exclusion and shrub removal in Jädraås mor humus
started_at: '2026-12-17T17:38:13.516843Z'
finished_at: '2026-12-17T17:40:12.803073Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original study, supplement and native record, and
    recalculated the specified means and standard errors from eight field blocks per
    arm. Another reader independently reproduced both fungal ITS2 and dry-mass contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the second field installation, 17-month humus bags in shrub-removal plots
  had more fungal ITS2 copies and greater net mass loss where surrounding pine roots
  retained access. Pine and shrub treatments also shifted fungal community composition.
source:
  git_revision: 9607a99387165a783f68ba334a2dd7b13c724fa8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/humus__4ab1afcf.yaml
    sha256: 7524a107b070cf63e5b733930834635885d7f4a57d74c60847492fe09e9e4962
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/humus__4ab1afcf.yaml
    sha256: a725a1b946da0beaae43b56f1ecf9105eb14a3414369254c25922fbbcfee9d28
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T152632Z-svartberget-boreal-humus-microbial-lipids/review.yaml
    sha256: 0ff8af82fd0a6e77e58209dc66e8ef45a276509ad00ed65b00c6c0753c35ee9e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.68f93ab25d
  label: boreal forest humus
  path: data/habitats/terrestrial/humus__4ab1afcf.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
scope:
  description: Assess factorial treatment effects in field-deployed native boreal
    humus.
  selection: The investigators collected humus from the deeper, fully organic part
    of the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden.
    They mixed the material, removed coarse roots and redeployed it in the same forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.68f93ab25d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.68f93ab25d
  locator: Reviewed boreal forest humus identity, native source and earlier studies.
  summary: The investigators collected humus from the deeper, fully organic part of
    the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden.
    They mixed the material, removed coarse roots and redeployed it in the same forest.
  snapshot_sha256: a725a1b946da0beaae43b56f1ecf9105eb14a3414369254c25922fbbcfee9d28
  accessed_at: '2026-12-17T17:40:12.803073Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/nph.70316
  locator: Methods, study site and ingrowth bag layout, Figures 1 and 4.
  summary: Eight field blocks each held five plots. Four crossed shrub presence or
    removal with pine root access or exclusion in the surrounding soil. A fifth plot
    had an initial root cut and allowed regrowth. Humus bags at 5–10 cm admitted fungal
    hyphae and fine ericaceous roots while excluding pine roots themselves. Sets installed
    in June 2017 and June 2018 had separate 5- and 17-month harvests.
  snapshot_sha256: e3eb990986a61a41995628410b46bc3963c058607334cd93090e2bf90e15b01c
  accessed_at: '2026-12-17T17:40:12.803073Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/nph.70316
  locator: Investigator metadata.txt set B, Humus, 17-month E/TE/C/T rows. Figures
    1b, 4d, Table 1b and supplemental Table S3.
  summary: With shrubs removed, mean fungal ITS2 abundance in humus was 3.94 ± 0.50
    billion copies per g dry substrate with pine roots in the surrounding plot and
    1.58 ± 0.28 billion with pine roots excluded. The June 2018 set was harvested
    on 20 November 2019 after 17 months. Each mean and SE uses eight bags, one per
    field block. The paper reports an overall positive pine effect on this marker
    for this set and harvest. Gene copies estimate fungal abundance. In the same shrub-removal
    plots, humus bags lost 30.43 ± 2.09% and 26.27 ± 0.47% of initial dry mass with
    and without pine root access in the surrounding plot. With shrubs present the
    corresponding means were 23.24% and 25.48%. The second-set model found a pine
    × shrub × incubation interaction (F = 12.9, denominator df = 27, P = 0.001). The
    recorded mass change includes material entering and leaving the bags. Across field
    sets and incubation times, humus fungal community composition differed with pine
    root access (PERMANOVA F = 3.49, R² = 0.021, P = 0.001), shrub presence (F = 2.05,
    R² = 0.012, P = 0.001) and their interaction (F = 1.57, R² = 0.009, P = 0.007).
    The pine-by-duration interaction was also significant (P = 0.011). These tests
    use the four factorial treatments across both installations and harvests. The
    eight blocks replicated treatments within one stand. The disturbed control was
    displayed outside the primary factorial tests. The mass and copy-number contrasts
    describe recovered material in mesh bags. Drought varied between years, plot root
    exclusions affected multiple processes, and neither marker concentrations nor
    net dry-mass changes apportioned carbon loss to individual fungi. Guild relationships
    with decomposition were modeled.
  snapshot_sha256: 9cb8882e0d311364b34adee6b2cab0ca27e5016f636d76a1ef3297d86836154f
  accessed_at: '2026-12-17T17:40:12.803073Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261217T152632Z-svartberget-boreal-humus-microbial-lipids
  locator: Earlier Svartberget study on the same owner.
  summary: The earlier studies describe fungal recolonization of boreal humus at different
    placements, a Finnish wood ash treatment, and nitrogen-associated lipid markers
    at Svartberget. The Jädraås study crossed surrounding root and shrub treatments
    and recovered the humus itself at specified times.
  snapshot_sha256: 0ff8af82fd0a6e77e58209dc66e8ef45a276509ad00ed65b00c6c0753c35ee9e
  accessed_at: '2026-12-17T17:40:12.803073Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/humus__4ab1afcf.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jadraas-boreal-humus-field-decomposition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jadraas-boreal-humus-field-decomposition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jadraas-boreal-humus-field-decomposition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fungal communities and mass loss in boreal humus under pine root exclusion
    and shrub removal
  outcome: supported
  summary: The investigators collected humus from the deeper, fully organic part of
    the 10–20 cm mor horizon beneath old-growth Scots pine at Jädraås IhV, Sweden.
    They mixed the material, removed coarse roots and redeployed it in the same forest.
    Eight field blocks each held five plots. Four crossed shrub presence or removal
    with pine root access or exclusion in the surrounding soil. A fifth plot had an
    initial root cut and allowed regrowth. Humus bags at 5–10 cm admitted fungal hyphae
    and fine ericaceous roots while excluding pine roots themselves. Sets installed
    in June 2017 and June 2018 had separate 5- and 17-month harvests. With shrubs
    removed, mean fungal ITS2 abundance in humus was 3.94 ± 0.50 billion copies per
    g dry substrate with pine roots in the surrounding plot and 1.58 ± 0.28 billion
    with pine roots excluded. The June 2018 set was harvested on 20 November 2019
    after 17 months. Each mean and SE uses eight bags, one per field block. The paper
    reports an overall positive pine effect on this marker for this set and harvest.
    Gene copies estimate fungal abundance. In the same shrub-removal plots, humus
    bags lost 30.43 ± 2.09% and 26.27 ± 0.47% of initial dry mass with and without
    pine root access in the surrounding plot. With shrubs present the corresponding
    means were 23.24% and 25.48%. The second-set model found a pine × shrub × incubation
    interaction (F = 12.9, denominator df = 27, P = 0.001). The recorded mass change
    includes material entering and leaving the bags. Across field sets and incubation
    times, humus fungal community composition differed with pine root access (PERMANOVA
    F = 3.49, R² = 0.021, P = 0.001), shrub presence (F = 2.05, R² = 0.012, P = 0.001)
    and their interaction (F = 1.57, R² = 0.009, P = 0.007). The pine-by-duration
    interaction was also significant (P = 0.011). These tests use the four factorial
    treatments across both installations and harvests. The eight blocks replicated
    treatments within one stand. The disturbed control was displayed outside the primary
    factorial tests. The mass and copy-number contrasts describe recovered material
    in mesh bags. Drought varied between years, plot root exclusions affected multiple
    processes, and neither marker concentrations nor net dry-mass changes apportioned
    carbon loss to individual fungi. Guild relationships with decomposition were modeled.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: jadraas-boreal-humus-field-decomposition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Jädraås field exclusions support a distinct boreal humus study
  description: In the second field installation, 17-month humus bags in shrub-removal
    plots had more fungal ITS2 copies and greater net mass loss where surrounding
    pine roots retained access. Pine and shrub treatments also shifted fungal community
    composition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched field substrate, treatments, fungal marker, net mass
    loss and fungal community comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three previous studies and native grouping.
  - Use the same substrate and harvest for the dry-mass and abundance contrasts and
    identify the complete plot denominator.
  - State the factorial statistical scope and the limits of attributing mass loss
    to any fungal group.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
limitations:
- The eight blocks replicated treatments within one stand. The disturbed control was
  displayed outside the primary factorial tests. The mass and copy-number contrasts
  describe recovered material in mesh bags. Drought varied between years, plot root
  exclusions affected multiple processes, and neither marker concentrations nor net
  dry-mass changes apportioned carbon loss to individual fungi. Guild relationships
  with decomposition were modeled.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T152632Z-svartberget-boreal-humus-microbial-lipids
  relationship: The earlier studies describe fungal recolonization of boreal humus
    at different placements, a Finnish wood ash treatment, and nitrogen-associated
    lipid markers at Svartberget. The Jädraås study crossed surrounding root and shrub
    treatments and recovered the humus itself at specified times.
```
