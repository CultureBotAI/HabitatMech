# High nitrogen addition and total soil PLFA in a subtropical forest A horizon

- Review: 20261215T101513Z-subtropical-forest-a-horizon-total-plfa-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:12:15Z
- Finished UTC: 2026-12-15T10:15:13Z
- Reviewer: Codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A separate graph is warranted for the reduction in A-horizon total PLFA under high ammonium nitrate addition in a randomized subtropical forest field trial.

## Scope And Provenance

Material identity, prior review and the measured high-N versus water-control response.

Selection: One subtropical forest A-horizon record with an existing nitrogen-transfer model.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.224d905e99 | data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml | generated | subtropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-causal | passed | True | habitatmech:GOLD.224d905e99 | Targeted schema validation of the complete overlay passed. |
| validate-strict | passed | True | habitatmech:GOLD.224d905e99 | Targeted closed-schema validation of the full generated record passed. |

## Scientific And Domain Assessments

### Mineral A horizon in a subtropical forest

identity: supported. Targets: habitatmech:GOLD.224d905e99.

The stand was a natural mixed forest in the Castanopsis kawakamii Nature Reserve in Fujian, dominated by Castanopsis carlesii and Schima superba. The authors explicitly sampled the A horizon beneath removed surface litter. This is an independently documented habitat example.

### Direction, measurement and replication

graph: supported. Targets: habitatmech:GOLD.224d905e99.

High-N addition lowered the measured sum of PLFA biomarkers relative to the water control. The trial units were 20 × 20 m plots. The multiple cores were subsamples. Plot-level replication was four in each treatment, and one-way ANOVA with Tukey’s HSD provided the treatment comparison.

### Contrast with the pre-existing experiment

scope: supported. Targets: habitatmech:GOLD.224d905e99.

The Zhang study inferred nitrogen transfers from tracer records. The Zhou study measured soil lipid concentration after a field intervention. The two studies contribute distinct outcomes.

## Findings

### F1: Measured total PLFA response of the subtropical forest A horizon

minor / open / confirmed; issue key: subtropical-forest-a-horizon-zhou2019-total-plfa.

The mineral A-horizon record supports a field comparison between the high-nitrogen and water-control plots in Zhou et al. (2019).

## Recommended Actions And Acceptance Checks

### R1

Add the direct field treatment comparison to the overlay and regenerate the A-horizon record.

- Check the Table S3 total row, units, experimental units and control against the original study.
- Preserve existing overlay graph bytes and prior history, append a native event and session history, and compare the complete forced canary with its reviewed projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD node 8093, Laurel/Subtropical forest &gt; A horizon/Topsoil | supports | GOLD designates the forest A horizon. The maintained definition identifies a mineral surface horizon under ENVO:03600030. The item-level decision preserves the habitat identity separately from generic surface soil. |
| E2 | curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml; Existing Zhang et al. 2013 isotope-constrained nitrogen-transfer graph | supports | The original graph covers modeled gross mineralization and nitrate immobilization under the conditions of a separate laboratory experiment. |
| E3 | https://doi.org/10.3390/f10050435; Zhou et al. 2019, sections 2.1–2.3, 2.5 and 2.8 | supports | The Fujian trial randomized 12 plots across three treatments. The four high-N plots and four controls received monthly treatments of equal volume, starting in November 2012. Five cores per subplot sampled the litter-cleared mineral A horizon (0–10 cm) in January 2016. The authors summed 23 consistently detected PLFA biomarkers. The publisher supplies this article under CC BY 4.0. |
| E4 | https://mdpi-res.com/d_attachment/forests/forests-10-00435/article_deploy/forests-10-00435-s001.pdf; Figure 3 and section 3.3 in the article, supplemental Table S3, Total row | supports | Mean total PLFA was 48.37 ± 4.09 in controls, 47.13 ± 1.80 under low N and 32.01 ± 2.33 under high N, in nmol/g soil (mean ± SD, four plots per treatment). Table S3 groups control and low N together and high N separately at p &lt; 0.05. Figure 3 marks the high-N comparison against the control. |
| E5 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F33 and its predecessor F1 in the December 11 review | supports | The resolved joint finding concerned the Zhang isotope-model graph in subtropical soil and a separate boreal experiment. The new measured PLFA finding has its own issue key. |
| E6 | .temp/forest-a/proposal/causal_graphs/subtropical_forest_soil_a_horizon.yaml; Proposed complete overlay at the scientific review | supports | The complete overlay preserves the original bytes and adds one graph with four nodes and three edges. The full projected record differs from its source only by the additional graph. |

## Limits And Additional Notes

- The sampling description gives five cores per subplot and leaves the method of combining cores unspecified.
- Section 2.2 prints an anomalous ha⁻² dose denominator. The graph identifies the authors’ high-N treatment by name.
- The lipid measurement supports a biomarker concentration difference. Microbial cell counts, direct biomass measurements and causal mediation of respiration by lipids or pH fall outside this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T101513Z-subtropical-forest-a-horizon-total-plfa-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: High nitrogen addition and total soil PLFA in a subtropical forest A horizon
started_at: '2026-12-15T10:12:15Z'
finished_at: '2026-12-15T10:15:13Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: The curating agent read the original article, Figure 3 and supplemental
    Table S3. A second agent independently checked the field design and Table S3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: A separate graph is warranted for the reduction in A-horizon total PLFA under
  high ammonium nitrate addition in a randomized subtropical forest field trial.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    sha256: 030b99a822151ae0f1bd4ea402dc957ef5393478b47eef9b05cd72757dc0718a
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
  - path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
    sha256: 9080ae70c286435f09763c1c26388115e01fe384b8683ed25841f3df8a4e2751
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence/review.yaml
    sha256: acbbe33fe364a93fff35ea8a3f26c2164996cf384b0135aaa5a2ee767b71fc09
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.224d905e99
  path: data/habitats/terrestrial/subtropical_forest_soil_a_horizon.yaml
  label: subtropical forest soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Maintained mechanism overlay
scope:
  description: Material identity, prior review and the measured high-N versus water-control
    response.
  selection: One subtropical forest A-horizon record with an existing nitrogen-transfer
    model.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.224d905e99
  exclusions: []
checks:
- check_id: C1
  name: validate-causal
  command: just validate-causal .temp/forest-a/proposal/causal_graphs/subtropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: Targeted schema validation of the complete overlay passed.
- check_id: C2
  name: validate-strict
  command: just validate-strict .temp/forest-a/proposal/subtropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.224d905e99
  summary: Targeted closed-schema validation of the full generated record passed.
evidence:
- evidence_id: E1
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD node 8093, Laurel/Subtropical forest > A horizon/Topsoil
  summary: GOLD designates the forest A horizon. The maintained definition identifies
    a mineral surface horizon under ENVO:03600030. The item-level decision preserves
    the habitat identity separately from generic surface soil.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
  locator: Existing Zhang et al. 2013 isotope-constrained nitrogen-transfer graph
  summary: The original graph covers modeled gross mineralization and nitrate immobilization
    under the conditions of a separate laboratory experiment.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: 030b99a822151ae0f1bd4ea402dc957ef5393478b47eef9b05cd72757dc0718a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f10050435
  locator: Zhou et al. 2019, sections 2.1–2.3, 2.5 and 2.8
  summary: The Fujian trial randomized 12 plots across three treatments. The four
    high-N plots and four controls received monthly treatments of equal volume, starting
    in November 2012. Five cores per subplot sampled the litter-cleared mineral A
    horizon (0–10 cm) in January 2016. The authors summed 23 consistently detected
    PLFA biomarkers. The publisher supplies this article under CC BY 4.0.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: 4201b774943b7f519c8652a68632331126c8a332980e09d6e802267f046cd916
- evidence_id: E4
  kind: primary_source
  reference: https://mdpi-res.com/d_attachment/forests/forests-10-00435/article_deploy/forests-10-00435-s001.pdf
  locator: Figure 3 and section 3.3 in the article, supplemental Table S3, Total row
  summary: Mean total PLFA was 48.37 ± 4.09 in controls, 47.13 ± 1.80 under low N
    and 32.01 ± 2.33 under high N, in nmol/g soil (mean ± SD, four plots per treatment).
    Table S3 groups control and low N together and high N separately at p < 0.05.
    Figure 3 marks the high-N comparison against the control.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: f9ff12b6b274b88281b3b2a9130d75845915cdcbf5bd2d2fb532ed3240ae10c6
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F33 and its predecessor F1 in the December 11 review
  summary: The resolved joint finding concerned the Zhang isotope-model graph in subtropical
    soil and a separate boreal experiment. The new measured PLFA finding has its own
    issue key.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E6
  kind: validation
  reference: .temp/forest-a/proposal/causal_graphs/subtropical_forest_soil_a_horizon.yaml
  locator: Proposed complete overlay at the scientific review
  summary: The complete overlay preserves the original bytes and adds one graph with
    four nodes and three edges. The full projected record differs from its source
    only by the additional graph.
  accessed_at: '2026-12-15T10:15:13Z'
  support: supports
  snapshot_sha256: 0f357cb53b1268533a68d0b76dc0b93072d5b389a3e4f0319ec610b910b404f5
assessments:
- assessment_id: A1
  area: identity
  topic: Mineral A horizon in a subtropical forest
  outcome: supported
  target_ids:
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E1
  - E3
  summary: The stand was a natural mixed forest in the Castanopsis kawakamii Nature
    Reserve in Fujian, dominated by Castanopsis carlesii and Schima superba. The authors
    explicitly sampled the A horizon beneath removed surface litter. This is an independently
    documented habitat example.
- assessment_id: A2
  area: graph
  topic: Direction, measurement and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E3
  - E4
  - E6
  summary: High-N addition lowered the measured sum of PLFA biomarkers relative to
    the water control. The trial units were 20 × 20 m plots. The multiple cores were
    subsamples. Plot-level replication was four in each treatment, and one-way ANOVA
    with Tukey’s HSD provided the treatment comparison.
- assessment_id: A3
  area: scope
  topic: Contrast with the pre-existing experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.224d905e99
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: The Zhang study inferred nitrogen transfers from tracer records. The Zhou
    study measured soil lipid concentration after a field intervention. The two studies
    contribute distinct outcomes.
findings:
- finding_id: F1
  issue_key: subtropical-forest-a-horizon-zhou2019-total-plfa
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Measured total PLFA response of the subtropical forest A horizon
  description: The mineral A-horizon record supports a field comparison between the
    high-nitrogen and water-control plots in Zhou et al. (2019).
  target_ids:
  - habitatmech:GOLD.224d905e99
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Maintained mechanism overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
actions:
- action_id: R1
  description: Add the direct field treatment comparison to the overlay and regenerate
    the A-horizon record.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.224d905e99
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil_a_horizon.yaml
    role: Maintained mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the Table S3 total row, units, experimental units and control against the
    original study.
  - Preserve existing overlay graph bytes and prior history, append a native event
    and session history, and compare the complete forced canary with its reviewed
    projection.
limitations:
- The sampling description gives five cores per subplot and leaves the method of combining
  cores unspecified.
- Section 2.2 prints an anomalous ha⁻² dose denominator. The graph identifies the
  authors’ high-N treatment by name.
- The lipid measurement supports a biomarker concentration difference. Microbial cell
  counts, direct biomass measurements and causal mediation of respiration by lipids
  or pH fall outside this comparison.
links:
- https://doi.org/10.3390/f10050435
- https://mdpi-res.com/d_attachment/forests/forests-10-00435/article_deploy/forests-10-00435-s001.pdf
```
