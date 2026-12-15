# Dissolved organic carbon in water from the tropical forest soil E horizon

- Review: 20261215T215041Z-alto-rio-negro-tropical-e-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:49:21.927319Z
- Finished UTC: 2026-12-15T21:50:41.398240Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The maintained study used calcined material from a Restinga E horizon in columns. The Alto Rio Negro study independently measured free water in a forest Es horizon across three rainfall periods.

## Scope And Provenance

Horizon-specific free water at two sampling stations within the Alto Rio Negro forest study area.

Selection: Near São Gabriel da Cachoeira in the upper Rio Negro region of Brazil, W2-150 sampled water at 150 cm in sandy Es beneath campinarana forest, 50 cm above Bh. Figure 1 and Methods place W2 outside the surveyed catena. S1-240 was a separate on-transect station in sandy-clay Bhs at 240 cm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cd2c75c5f4 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml | generated | tropical forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |

## Scientific And Domain Assessments

### Field water chemistry in the eluvial horizon and a deeper spodic horizon

evidence: supported. Targets: habitatmech:GOLD.cd2c75c5f4.

Table 2 gives Es water 40 mg/L (35–52) and Bhs water 15 mg/L (12–19), mean and observed range. Supplementary Table S1 has nine and twelve valid measurements, respectively. The Es concentration was higher on every one of the nine dates when both stations yielded water.

## Findings

### F1: The tropical forest E-horizon record lacks a measured field comparison of soil water

minor / open / confirmed; issue key: alto-rio-negro-tropical-e-horizon.

The Restinga column graph addresses the pyrolysis profile of leachate. A primary field study also quantifies DOC in actual eluvial-horizon water relative to a deeper Bhs station.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed Alto Rio Negro soil-water DOC contrast and retain the existing Restinga column graph.

- Check the native owner, GOLD 6020 source and earlier applied kaolinite finding and open C/E biological-process finding.
- Verify lysimeter location, horizon, depth and campaign dates against Methods and Figures 1–2. Reconcile Table 2 station means and ranges against the twelve dates of original Table S1.
- Prove prior graph and event bytes unchanged, a one-owner native projection, exact forced canary, validated overlay, record and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml; Definition, GOLD path 6020, strict parent and dos Santos column graph | supports | The owner denotes the eluviated mineral horizon of a tropical forest soil. Its current column study concerns calcined E-derived material. |
| E2 | reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml; Joint tropical C and E horizons, F1 | supports | The joint microbial-response issue is independent of the measured chemical field contrast. |
| E3 | https://doi.org/10.5194/bg-9-3705-2012; Sections 2.1–2.2.3, Figures 1–2 and Tables 1–2, pp. 3706–3712 | supports | Near São Gabriel da Cachoeira in the upper Rio Negro region of Brazil, W2-150 sampled water at 150 cm in sandy Es beneath campinarana forest, 50 cm above Bh. Figure 1 and Methods place W2 outside the surveyed catena. S1-240 was a separate on-transect station in sandy-clay Bhs at 240 cm. Table 2 gives Es water 40 mg/L (35–52) and Bhs water 15 mg/L (12–19), mean and observed range. Supplementary Table S1 has nine and twelve valid measurements, respectively. The Es concentration was higher on every one of the nine dates when both stations yielded water. |
| E4 | https://bg.copernicus.org/articles/9/3705/2012/bg-9-3705-2012-supplement.pdf; Table S1, twelve sampling dates, W2-150 and S1-240 rows | supports | Nine quantified Es water samples and twelve Bhs samples reproduce the Table 2 concentration comparison. The three Es entries without water are confined to the July campaign. |

## Limits And Additional Notes

- The two stations differ in both horizon and horizontal position. W2 was outside the transect. S1 was on it. It measures water concentration; it cannot apportion irreversible retention, sorption to a particular mineral, solid-phase carbon loss, transport flux or a microbial effect. Three missing Es samples in July reflect the sampler being in the vadose zone.
- No field microbial-process measurements were made in this study. The joint tropical C/E process finding retains its earlier status. The independent column study and forest-context parent exclusion retain their earlier scope.
- The study illustrates horizon-specific measurements at two separate field stations. Its samples have no documented relationship to individual GOLD organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T215041Z-alto-rio-negro-tropical-e-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Dissolved organic carbon in water from the tropical forest soil E horizon
started_at: '2026-12-15T21:49:21.927319Z'
finished_at: '2026-12-15T21:50:41.398240Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Lucas and colleagues’ original article and supplement,
    checked soil horizon and site assignments, and independently computed the published
    DOC summaries from Table S1. A second reader checked the same station assignments,
    observations and sample counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The maintained study used calcined material from a Restinga E horizon in
  columns. The Alto Rio Negro study independently measured free water in a forest
  Es horizon across three rainfall periods.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
    sha256: a7897468a9c5ce1ba01100bb879be03a8b9363981f3115c747d181c9a169da94
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
    sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
targets:
- target_id: habitatmech:GOLD.cd2c75c5f4
  label: tropical forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
scope:
  description: Horizon-specific free water at two sampling stations within the Alto
    Rio Negro forest study area.
  selection: Near São Gabriel da Cachoeira in the upper Rio Negro region of Brazil,
    W2-150 sampled water at 150 cm in sandy Es beneath campinarana forest, 50 cm above
    Bh. Figure 1 and Methods place W2 outside the surveyed catena. S1-240 was a separate
    on-transect station in sandy-clay Bhs at 240 cm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cd2c75c5f4
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  locator: Definition, GOLD path 6020, strict parent and dos Santos column graph
  summary: The owner denotes the eluviated mineral horizon of a tropical forest soil.
    Its current column study concerns calcined E-derived material.
  snapshot_sha256: a7897468a9c5ce1ba01100bb879be03a8b9363981f3115c747d181c9a169da94
  accessed_at: '2026-12-15T21:50:41.398240Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
  locator: Joint tropical C and E horizons, F1
  summary: The joint microbial-response issue is independent of the measured chemical
    field contrast.
  snapshot_sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
  accessed_at: '2026-12-15T21:50:41.398240Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-3705-2012
  locator: Sections 2.1–2.2.3, Figures 1–2 and Tables 1–2, pp. 3706–3712
  summary: Near São Gabriel da Cachoeira in the upper Rio Negro region of Brazil,
    W2-150 sampled water at 150 cm in sandy Es beneath campinarana forest, 50 cm above
    Bh. Figure 1 and Methods place W2 outside the surveyed catena. S1-240 was a separate
    on-transect station in sandy-clay Bhs at 240 cm. Table 2 gives Es water 40 mg/L
    (35–52) and Bhs water 15 mg/L (12–19), mean and observed range. Supplementary
    Table S1 has nine and twelve valid measurements, respectively. The Es concentration
    was higher on every one of the nine dates when both stations yielded water.
  snapshot_sha256: 1540680bd2e128c70cb6a9b4c4afe5516fd1576bd575cfc263fda982473bc9d0
  accessed_at: '2026-12-15T21:50:41.398240Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://bg.copernicus.org/articles/9/3705/2012/bg-9-3705-2012-supplement.pdf
  locator: Table S1, twelve sampling dates, W2-150 and S1-240 rows
  summary: Nine quantified Es water samples and twelve Bhs samples reproduce the Table
    2 concentration comparison. The three Es entries without water are confined to
    the July campaign.
  snapshot_sha256: 5aef1919385f9722699cd8e89f34409a30dbd3228fe8ddb9afd02854a5d4ea94
  accessed_at: '2026-12-15T21:50:41.398240Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-tropical-e-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-tropical-e-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-tropical-e-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field water chemistry in the eluvial horizon and a deeper spodic horizon
  outcome: supported
  summary: Table 2 gives Es water 40 mg/L (35–52) and Bhs water 15 mg/L (12–19), mean
    and observed range. Supplementary Table S1 has nine and twelve valid measurements,
    respectively. The Es concentration was higher on every one of the nine dates when
    both stations yielded water.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: alto-rio-negro-tropical-e-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest E-horizon record lacks a measured field comparison of
    soil water
  description: The Restinga column graph addresses the pyrolysis profile of leachate.
    A primary field study also quantifies DOC in actual eluvial-horizon water relative
    to a deeper Bhs station.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed Alto Rio Negro soil-water DOC contrast and retain
    the existing Restinga column graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the native owner, GOLD 6020 source and earlier applied kaolinite finding
    and open C/E biological-process finding.
  - Verify lysimeter location, horizon, depth and campaign dates against Methods and
    Figures 1–2. Reconcile Table 2 station means and ranges against the twelve dates
    of original Table S1.
  - Prove prior graph and event bytes unchanged, a one-owner native projection, exact
    forced canary, validated overlay, record and history.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
limitations:
- The two stations differ in both horizon and horizontal position. W2 was outside
  the transect. S1 was on it. It measures water concentration; it cannot apportion
  irreversible retention, sorption to a particular mineral, solid-phase carbon loss,
  transport flux or a microbial effect. Three missing Es samples in July reflect the
  sampler being in the vadose zone.
- No field microbial-process measurements were made in this study. The joint tropical
  C/E process finding retains its earlier status. The independent column study and
  forest-context parent exclusion retain their earlier scope.
- The study illustrates horizon-specific measurements at two separate field stations.
  Its samples have no documented relationship to individual GOLD organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T022114Z-tropical-ce-horizons-bounded-evidence
  relationship: The earlier joint assessment identified the unresolved microbial process
    gap. These field chemical observations address a separate soil-water question.
```
