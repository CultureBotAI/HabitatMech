# Phosphorus fertilization and the estimated active carbon fraction of a Hawaiian forest A horizon

- Review: 20261216T021639Z-thurston-a-horizon-fertilization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:13:25.486200Z
- Finished UTC: 2026-12-16T02:16:39.240847Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thurston forest A horizons from long-term phosphorus-fertilized plots had an estimated active carbon fraction of about 5–6% of total soil C, compared with about 15% in unfertilized plots. These fractions were calculated from respiration during laboratory incubations.

## Scope And Provenance

Thurston, Hawai‘i, phosphorus-only and control plots. The observed samples are first mineral horizons collected during the July 1996 field campaign.

Selection: The paper explicitly distinguishes the A horizon from its overlying O horizon and the Hawaiian field site from the separate older Kaua‘i experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d97b60653f6d47ad805c511f9ee18eedbf275570.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Source record | passed | True | habitatmech:GOLD.160a1f9808 | The pre-application A-horizon record passed native schema validation. |
| Proposed overlay | passed | True | habitatmech:GOLD.160a1f9808 | All three graphs passed overlay validation, including one field treatment edge and one laboratory response edge in the new study. |
| Projected record | passed | True | habitatmech:GOLD.160a1f9808 | Strict validation returned zero error rows for the proposed record. |
| Native before and after projection | passed | True | habitatmech:GOLD.160a1f9808 | The full native seeder changed only this A-horizon owner among 3,218. The two older graphs and the record paths were preserved. |

## Scientific And Domain Assessments

### Field-delineated mineral forest A horizon

identity: supported. Targets: habitatmech:GOLD.160a1f9808.

The Thurston site fits the qualified GOLD habitat as a separate published example. The paper provides no link to the organism assertion in the source export.

### Experimental treatment and incubation estimate

evidence: supported. Targets: habitatmech:GOLD.160a1f9808.

For the mineral A horizon in the young forest, Figure 5b places the phosphorus-only mean below the unfertilized mean. Equation 2 defines the respiration-based quantity as a percentage of total carbon.

### Independent contribution alongside existing studies

completeness: supported. Targets: habitatmech:GOLD.160a1f9808.

The earlier Panamanian incubation and Brazilian profile comparison remain separately identifiable. The new finding adds one independent Hawaiian experimental site.

## Findings

### F1: The tropical forest A horizon lacks the Thurston field fertilization contrast

minor / open / confirmed; issue key: thurston-tropical-a-estimated-active-carbon.

A long-term Hawaiian field trial and laboratory estimates on its sampled A horizons provide an independent test of how the active fraction of soil carbon differed between phosphorus-treated and unfertilized plots.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Thurston field fertilization and incubation result to the tropical forest A-horizon overlay.

- Check the phosphorus-only and control A-horizon bars, the denominator and the operational estimate.
- Force the native canary, verify prior graph and history bytes, and run strict record, overlay and history validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml; Source attestation and causal graphs | supports | The sole source is GOLD ecosystem 6019, with one organism assertion. The native definition identifies the first mineral surface horizon of a tropical forest soil. Current graphs cover carbon mineralization in a Panamanian incubation and field differences between two Brazilian A horizons. |
| E2 | reviews/structured/20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons/review.yaml; F1, União Bandeirantes A-horizon field comparison | supports | The prior joint review concerns the organic carbon and bulk density of A horizons sampled from distinct Brazilian soil profiles. Its separate F2 concerns B horizons. |
| E3 | https://doi.org/10.1007/s10021-004-0259-8; Thurston site, Methods pp. 354–356 and Tables 4b and 5b. Digest identifies the local primary-source reading. | supports | Field phosphorus additions began in 1985. The July 1996 sampling separated organic and first mineral horizons, collecting one composite of three cores from each of four field plots per treatment. |
| E4 | https://doi.org/10.1007/s10021-004-0259-8; Active soil organic matter C, Eq. 2 and Fertilization Treatment, p. 365. Digest identifies the local primary-source reading. | supports | The authors integrated respiration above their slow-pool baseline over the first 60 days of incubation to estimate the active share of total carbon. They report an overall A-horizon fertilization result of P &lt; 0.01. |
| E5 | https://link.springer.com/article/10.1007/s10021-004-0259-8/figures/5; Figure 5b, light bars at Thurston for control and P alone. Digest identifies the publisher’s original figure. | supports | The untreated A-horizon mean is approximately 15% of total soil C. The phosphorus-only mean is about 5–6%. The caption labels the error bars as one standard error and reports n = 10. |

## Limits And Additional Notes

- The Methods and treatment tables identify four plots per treatment at Thurston. The caption to Figure 5 labels its error bars as one standard error and states n = 10. The article separately describes ten unfertilized soil pits per site in the chronosequence. The denominator behind the figure’s error bars is unresolved.
- Results give P &lt; 0.01 for the A-horizon fertilization result across treatments. The authors give no pairwise probability for the selected two bars. The plotted heights are approximate.
- The active pool is an incubation-based estimate. These data do not give a field carbon-loss rate, a carbon stock difference or a treatment-specific microbial mechanism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T021639Z-thurston-a-horizon-fertilization
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphorus fertilization and the estimated active carbon fraction of a Hawaiian
  forest A horizon
started_at: '2026-12-16T02:13:25.486200Z'
finished_at: '2026-12-16T02:16:39.240847Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the university-hosted primary article and the
    publisher’s original figure. A second curator independently checked the plotted
    values, estimate, experimental unit and reported significance.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Thurston forest A horizons from long-term phosphorus-fertilized plots had
  an estimated active carbon fraction of about 5–6% of total soil C, compared with
  about 15% in unfertilized plots. These fractions were calculated from respiration
  during laboratory incubations.
source:
  git_revision: d97b60653f6d47ad805c511f9ee18eedbf275570
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    sha256: cf555df041df43e8cf76a5cf208d7506168aae565db2c9183aa5ba1efcd8cc07
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 7d4d5b565db7a65985faf6f3082f29930966c9e3a4c77ee4e6917411fa30bb52
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons/review.yaml
    sha256: 195a34060a0f534b25e929842502d28212edcd24b83e1edca70e300923d33750
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.160a1f9808
  label: tropical forest soil A horizon
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Causal graph overlay for the tropical forest A horizon
scope:
  description: Thurston, Hawai‘i, phosphorus-only and control plots. The observed
    samples are first mineral horizons collected during the July 1996 field campaign.
  selection: The paper explicitly distinguishes the A horizon from its overlying O
    horizon and the Hawaiian field site from the separate older Kaua‘i experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.160a1f9808
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  locator: Source attestation and causal graphs
  accessed_at: '2026-12-16T02:16:39.240847Z'
  support: supports
  summary: The sole source is GOLD ecosystem 6019, with one organism assertion. The
    native definition identifies the first mineral surface horizon of a tropical forest
    soil. Current graphs cover carbon mineralization in a Panamanian incubation and
    field differences between two Brazilian A horizons.
  snapshot_sha256: 7d4d5b565db7a65985faf6f3082f29930966c9e3a4c77ee4e6917411fa30bb52
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons/review.yaml
  locator: F1, União Bandeirantes A-horizon field comparison
  accessed_at: '2026-12-16T02:16:39.240847Z'
  support: supports
  summary: The prior joint review concerns the organic carbon and bulk density of
    A horizons sampled from distinct Brazilian soil profiles. Its separate F2 concerns
    B horizons.
  snapshot_sha256: 195a34060a0f534b25e929842502d28212edcd24b83e1edca70e300923d33750
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-004-0259-8
  locator: Thurston site, Methods pp. 354–356 and Tables 4b and 5b. Digest identifies
    the local primary-source reading.
  accessed_at: '2026-12-16T02:16:39.240847Z'
  support: supports
  summary: Field phosphorus additions began in 1985. The July 1996 sampling separated
    organic and first mineral horizons, collecting one composite of three cores from
    each of four field plots per treatment.
  snapshot_sha256: 957a74c3bc0921d27c2fba2579809429d512b187e88b2893579f2e3916c05d44
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-004-0259-8
  locator: Active soil organic matter C, Eq. 2 and Fertilization Treatment, p. 365.
    Digest identifies the local primary-source reading.
  accessed_at: '2026-12-16T02:16:39.240847Z'
  support: supports
  summary: The authors integrated respiration above their slow-pool baseline over
    the first 60 days of incubation to estimate the active share of total carbon.
    They report an overall A-horizon fertilization result of P < 0.01.
  snapshot_sha256: 957a74c3bc0921d27c2fba2579809429d512b187e88b2893579f2e3916c05d44
- evidence_id: E5
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s10021-004-0259-8/figures/5
  locator: Figure 5b, light bars at Thurston for control and P alone. Digest identifies
    the publisher’s original figure.
  accessed_at: '2026-12-16T02:16:39.240847Z'
  support: supports
  summary: The untreated A-horizon mean is approximately 15% of total soil C. The
    phosphorus-only mean is about 5–6%. The caption labels the error bars as one standard
    error and reports n = 10.
  snapshot_sha256: 2c247b96554230d2659e69d7a02d1f3f7d0829f41759c7562667964521034abd
checks:
- check_id: C1
  name: Source record
  command: just validate data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The pre-application A-horizon record passed native schema validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/thurstonA/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: All three graphs passed overlay validation, including one field treatment
    edge and one laboratory response edge in the new study.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/thurstonA/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: Strict validation returned zero error rows for the proposed record.
- check_id: C4
  name: Native before and after projection
  command: python .temp/thurstonA/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The full native seeder changed only this A-horizon owner among 3,218. The
    two older graphs and the record paths were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Field-delineated mineral forest A horizon
  outcome: supported
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E3
  summary: The Thurston site fits the qualified GOLD habitat as a separate published
    example. The paper provides no link to the organism assertion in the source export.
- assessment_id: A2
  area: evidence
  topic: Experimental treatment and incubation estimate
  outcome: supported
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E3
  - E4
  - E5
  summary: For the mineral A horizon in the young forest, Figure 5b places the phosphorus-only
    mean below the unfertilized mean. Equation 2 defines the respiration-based quantity
    as a percentage of total carbon.
- assessment_id: A3
  area: completeness
  topic: Independent contribution alongside existing studies
  outcome: supported
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The earlier Panamanian incubation and Brazilian profile comparison remain
    separately identifiable. The new finding adds one independent Hawaiian experimental
    site.
findings:
- finding_id: F1
  issue_key: thurston-tropical-a-estimated-active-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest A horizon lacks the Thurston field fertilization contrast
  description: A long-term Hawaiian field trial and laboratory estimates on its sampled
    A horizons provide an independent test of how the active fraction of soil carbon
    differed between phosphorus-treated and unfertilized plots.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Causal graph overlay for the tropical forest A horizon
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the Thurston field fertilization and incubation result to the
    tropical forest A-horizon overlay.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Causal graph overlay for the tropical forest A horizon
  acceptance_checks:
  - Check the phosphorus-only and control A-horizon bars, the denominator and the
    operational estimate.
  - Force the native canary, verify prior graph and history bytes, and run strict
    record, overlay and history validation.
limitations:
- The Methods and treatment tables identify four plots per treatment at Thurston.
  The caption to Figure 5 labels its error bars as one standard error and states n
  = 10. The article separately describes ten unfertilized soil pits per site in the
  chronosequence. The denominator behind the figure’s error bars is unresolved.
- Results give P < 0.01 for the A-horizon fertilization result across treatments.
  The authors give no pairwise probability for the selected two bars. The plotted
  heights are approximate.
- The active pool is an incubation-based estimate. These data do not give a field
  carbon-loss rate, a carbon stock difference or a treatment-specific microbial mechanism.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons
  relationship: Prior review of the separate Brazilian field study on the A and B
    horizons.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Prior applied review resolves the earlier incubation-evidence finding
    for two A-horizon owners.
```
