# Extractable nitrogen in a boreal spruce forest A horizon after field fertilization

- Review: 20261216T091453Z-finnish-boreal-a-horizon-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T08:54:07.786769Z
- Finished UTC: 2026-12-16T09:14:53.657824Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

KCl-extractable ammonium-N in the A horizon averaged 2.3 µg N/g dry soil in the unfertilized controls and 25.0 µg N/g dry soil after nitrogen addition. KCl-extractable nitrate-N in the A horizon averaged 0.3 µg N/g dry soil in the unfertilized controls and 14.0 µg N/g dry soil after nitrogen addition.

## Scope And Provenance

Maljanen and colleagues distinguished the upper mineral A horizon from the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol in southern Finland.

Selection: The reviewed native definition designates the mineral A horizon of boreal forest soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish forest provides a field example independent of the five Scots pine stands in the existing Klimek substrate assay.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.43959eab56 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml | generated | boreal forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |

## Scientific And Domain Assessments

### Mineral A-horizon ammonium and nitrate following field nitrogen application

evidence: supported. Targets: habitatmech:GOLD.43959eab56.

A randomized factorial experiment had three blocks, each containing four 30 × 30 m plots. The comparison uses the unfertilized control and nitrogen alone (200 kg N/ha as ammonium nitrate, equal amounts of N in the two forms). Neither arm received wood ash. The caption reports pooling ten random subsamples and gives treatment means. Block-specific values, errors and a treatment significance test for these A-horizon concentrations are unreported. The Methods place fertilizer application in early June 2000. The Table 2 caption gives autumn 2001 for sampling and also describes it as three months after application. The elapsed interval is unresolved.

## Findings

### F1: Boreal forest A horizon lacks a measured response to field nitrogen addition

minor / open / confirmed; issue key: finnish-boreal-a-horizon-nitrogen.

Maljanen and colleagues distinguished the upper mineral A horizon from the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol in southern Finland. A randomized factorial experiment had three blocks, each containing four 30 × 30 m plots. The comparison uses the unfertilized control and nitrogen alone (200 kg N/ha as ammonium nitrate, equal amounts of N in the two forms). Neither arm received wood ash.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of extractable ammonium-N and nitrate-N in a boreal spruce forest A horizon after nitrogen fertilization.

- Verify the N-only and control A-horizon concentrations, original dry-mass units, randomized field blocks and timing discrepancy against Table 2 and the Methods.
- Retain the complete Klimek assay, previous history, source and definition rows and all nonowner records.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml; Native mineral A-horizon definition, source path, parent and existing Klimek assay | supports | The reviewed native definition designates the mineral A horizon of boreal forest soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish forest provides a field example independent of the five Scots pine stands in the existing Klimek substrate assay. The existing laboratory graph measures the basal-corrected four-hour carbon dioxide response to D-malic acid. The applied review and the existing graph and history retain their original scope. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Applied review covering the existing soil assay | supports | The existing laboratory graph measures the basal-corrected four-hour carbon dioxide response to D-malic acid. The applied review and the existing graph and history retain their original scope. |
| E3 | https://doi.org/10.1111/j.1475-2743.2006.00029.x; Study site and randomized field design, p. 152 | supports | Maljanen and colleagues distinguished the upper mineral A horizon from the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol in southern Finland. A randomized factorial experiment had three blocks, each containing four 30 × 30 m plots. The comparison uses the unfertilized control and nitrogen alone (200 kg N/ha as ammonium nitrate, equal amounts of N in the two forms). Neither arm received wood ash. The Methods place fertilizer application in early June 2000. The Table 2 caption gives autumn 2001 for sampling and also describes it as three months after application. The elapsed interval is unresolved. |
| E4 | https://doi.org/10.1111/j.1475-2743.2006.00029.x; Table 2, p. 152, A horizon, control and N-only rows and extraction caption | supports | KCl-extractable ammonium-N in the A horizon averaged 2.3 µg N/g dry soil in the unfertilized controls and 25.0 µg N/g dry soil after nitrogen addition. KCl-extractable nitrate-N in the A horizon averaged 0.3 µg N/g dry soil in the unfertilized controls and 14.0 µg N/g dry soil after nitrogen addition. The caption reports pooling ten random subsamples and gives treatment means. Block-specific values, errors and a treatment significance test for these A-horizon concentrations are unreported. |

## Limits And Additional Notes

- The caption reports pooling ten random subsamples and gives treatment means. Block-specific values, errors and a treatment significance test for these A-horizon concentrations are unreported.
- The Methods place fertilizer application in early June 2000. The Table 2 caption gives autumn 2001 for sampling and also describes it as three months after application. The elapsed interval is unresolved.
- The measurements characterize extractable soil nitrogen following field application. They do not quantify a nitrogen transformation rate or attribute a whole-profile gas flux to the A horizon. The 3–10 cm depth stated elsewhere belongs to a separate autumn 2003 incubation sample.
- The reviewed native definition designates the mineral A horizon of boreal forest soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish forest provides a field example independent of the five Scots pine stands in the existing Klimek substrate assay.
- The existing laboratory graph measures the basal-corrected four-hour carbon dioxide response to D-malic acid. The applied review and the existing graph and history retain their original scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T091453Z-finnish-boreal-a-horizon-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Extractable nitrogen in a boreal spruce forest A horizon after field fertilization
started_at: '2026-12-16T08:54:07.786769Z'
finished_at: '2026-12-16T09:14:53.657824Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two curators independently checked the original Table 2, the
    field treatment and horizon designation, dry-mass concentration units and the
    internally inconsistent elapsed time.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: KCl-extractable ammonium-N in the A horizon averaged 2.3 µg N/g dry soil
  in the unfertilized controls and 25.0 µg N/g dry soil after nitrogen addition. KCl-extractable
  nitrate-N in the A horizon averaged 0.3 µg N/g dry soil in the unfertilized controls
  and 14.0 µg N/g dry soil after nitrogen addition.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
    sha256: 7f9aa45c2927438b5ed6a1cd2b4b0c6d4066de5bad19a66c92d61c9012f08fa4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence/review.yaml
    sha256: acbbe33fe364a93fff35ea8a3f26c2164996cf384b0135aaa5a2ee767b71fc09
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.43959eab56
  label: boreal forest soil A horizon
  path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Maljanen and colleagues distinguished the upper mineral A horizon from
    the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol
    in southern Finland.
  selection: The reviewed native definition designates the mineral A horizon of boreal
    forest soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish
    forest provides a field example independent of the five Scots pine stands in the
    existing Klimek substrate assay.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.43959eab56
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  locator: Native mineral A-horizon definition, source path, parent and existing Klimek
    assay
  summary: The reviewed native definition designates the mineral A horizon of boreal
    forest soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish
    forest provides a field example independent of the five Scots pine stands in the
    existing Klimek substrate assay. The existing laboratory graph measures the basal-corrected
    four-hour carbon dioxide response to D-malic acid. The applied review and the
    existing graph and history retain their original scope.
  snapshot_sha256: 7f9aa45c2927438b5ed6a1cd2b4b0c6d4066de5bad19a66c92d61c9012f08fa4
  accessed_at: '2026-12-16T09:14:53.657824Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Applied review covering the existing soil assay
  summary: The existing laboratory graph measures the basal-corrected four-hour carbon
    dioxide response to D-malic acid. The applied review and the existing graph and
    history retain their original scope.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T09:14:53.657824Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2006.00029.x
  locator: Study site and randomized field design, p. 152
  summary: Maljanen and colleagues distinguished the upper mineral A horizon from
    the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol
    in southern Finland. A randomized factorial experiment had three blocks, each
    containing four 30 × 30 m plots. The comparison uses the unfertilized control
    and nitrogen alone (200 kg N/ha as ammonium nitrate, equal amounts of N in the
    two forms). Neither arm received wood ash. The Methods place fertilizer application
    in early June 2000. The Table 2 caption gives autumn 2001 for sampling and also
    describes it as three months after application. The elapsed interval is unresolved.
  snapshot_sha256: 42c2f9de7ff324bf35a6a4a8dab6fe972a2c211625babcbd4f365125314eedc2
  accessed_at: '2026-12-16T09:14:53.657824Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2006.00029.x
  locator: Table 2, p. 152, A horizon, control and N-only rows and extraction caption
  summary: KCl-extractable ammonium-N in the A horizon averaged 2.3 µg N/g dry soil
    in the unfertilized controls and 25.0 µg N/g dry soil after nitrogen addition.
    KCl-extractable nitrate-N in the A horizon averaged 0.3 µg N/g dry soil in the
    unfertilized controls and 14.0 µg N/g dry soil after nitrogen addition. The caption
    reports pooling ten random subsamples and gives treatment means. Block-specific
    values, errors and a treatment significance test for these A-horizon concentrations
    are unreported.
  snapshot_sha256: 42c2f9de7ff324bf35a6a4a8dab6fe972a2c211625babcbd4f365125314eedc2
  accessed_at: '2026-12-16T09:14:53.657824Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/finnish-boreal-a-horizon-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/finnish-boreal-a-horizon-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/finnish-boreal-a-horizon-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mineral A-horizon ammonium and nitrate following field nitrogen application
  outcome: supported
  summary: A randomized factorial experiment had three blocks, each containing four
    30 × 30 m plots. The comparison uses the unfertilized control and nitrogen alone
    (200 kg N/ha as ammonium nitrate, equal amounts of N in the two forms). Neither
    arm received wood ash. The caption reports pooling ten random subsamples and gives
    treatment means. Block-specific values, errors and a treatment significance test
    for these A-horizon concentrations are unreported. The Methods place fertilizer
    application in early June 2000. The Table 2 caption gives autumn 2001 for sampling
    and also describes it as three months after application. The elapsed interval
    is unresolved.
  target_ids:
  - habitatmech:GOLD.43959eab56
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: finnish-boreal-a-horizon-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Boreal forest A horizon lacks a measured response to field nitrogen addition
  description: Maljanen and colleagues distinguished the upper mineral A horizon from
    the partly mixed organic surface horizon of a Norway spruce-dominated Haplic Podzol
    in southern Finland. A randomized factorial experiment had three blocks, each
    containing four 30 × 30 m plots. The comparison uses the unfertilized control
    and nitrogen alone (200 kg N/ha as ammonium nitrate, equal amounts of N in the
    two forms). Neither arm received wood ash.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison of extractable ammonium-N and nitrate-N in
    a boreal spruce forest A horizon after nitrogen fertilization.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the N-only and control A-horizon concentrations, original dry-mass units,
    randomized field blocks and timing discrepancy against Table 2 and the Methods.
  - Retain the complete Klimek assay, previous history, source and definition rows
    and all nonowner records.
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The caption reports pooling ten random subsamples and gives treatment means. Block-specific
  values, errors and a treatment significance test for these A-horizon concentrations
  are unreported.
- The Methods place fertilizer application in early June 2000. The Table 2 caption
  gives autumn 2001 for sampling and also describes it as three months after application.
  The elapsed interval is unresolved.
- The measurements characterize extractable soil nitrogen following field application.
  They do not quantify a nitrogen transformation rate or attribute a whole-profile
  gas flux to the A horizon. The 3–10 cm depth stated elsewhere belongs to a separate
  autumn 2003 incubation sample.
- The reviewed native definition designates the mineral A horizon of boreal forest
  soil. Frozen GOLD ecosystem 6029 has no organism occurrences. The Finnish forest
  provides a field example independent of the five Scots pine stands in the existing
  Klimek substrate assay.
- The existing laboratory graph measures the basal-corrected four-hour carbon dioxide
  response to D-malic acid. The applied review and the existing graph and history
  retain their original scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The existing laboratory graph measures the basal-corrected four-hour
    carbon dioxide response to D-malic acid. The applied review and the existing graph
    and history retain their original scope.
```
