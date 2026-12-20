# Net nitrate and ammonium accumulation in Eutric Leptosol beneath a Czech black locust stand

- Review: 20261220T100643Z-bohemian-eutric-leptosol-and-net-inorganic-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T10:05:31.211047Z
- Finished UTC: 2026-12-20T10:06:43.002397Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and 27.5 mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay. Their sum was the reported 327.1 mg/kg increase in mineral nitrogen.

## Scope And Provenance

The April 2000 surface sample from the Czech Eutric Leptosol on spilite in plot 1.

Selection: Table 1 classifies plot 1 as Eutric Leptosol on spilite. Section 3.2.6 assigns the nitrogen measurements to that stand. Plot 2 is a separate Eutric Leptosol on basalt.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8545116769a1724f53edd6c002996f1378dbf697.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bfd28de801 | data/habitats/terrestrial/eutric.yaml | generated | eutric leptosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |

## Scientific And Domain Assessments

### How did extractable mineral nitrogen change during incubation of the plot 1 soil?

evidence: supported. Targets: habitatmech:GOLD.bfd28de801.

Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and 27.5 mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay. Their sum was the reported 327.1 mg/kg increase in mineral nitrogen.

## Findings

### F1: Eutric Leptosol lacks the measured incubation response of the Czech spilite site

minor / open / confirmed; issue key: bohemian-eutric-leptosol-and-net-inorganic-nitrogen.

Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and 27.5 mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay. Their sum was the reported 327.1 mg/kg increase in mineral nitrogen.

## Recommended Actions And Acceptance Checks

### ACT1

Add the nitrate and ammonium changes and their reported sum for the surface sample.

- Verify the spilite plot and April surface sample.
- Check the nitrate and ammonium changes and their sum.
- Keep laboratory net pool changes distinct from field fluxes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/eutric.yaml; Native identity and source attestation | supports | Table 1 classifies plot 1 as Eutric Leptosol on spilite. Section 3.2.6 assigns the nitrogen measurements to that stand. Plot 2 is a separate Eutric Leptosol on basalt. |
| E2 | https://doi.org/10.1016/j.scitotenv.2014.09.104; Methods section 2.2 and Table 1, plot 1. Table 2, Czech April surface-soil measurements. | supports | The investigators sampled the upper 10 cm in April 2000. Plot 1 supported a mature black locust stand on an Eutric Leptosol developed on spilite. Five points contributed to the soil sample. The laboratory assay used air-dried fine earth that had been moistened and preincubated. |
| E3 | https://doi.org/10.1016/j.scitotenv.2014.09.104; Table 2, nitrification at 0–10 cm in April. Results section 3.2.6 identifies the stand on spilite. | supports | Nitrate-N increased by 299.6 mg per kg dry soil over 28 days. This was the largest net nitrate increase among the surveyed stands. The increase represents the balance of production and consumption during the assay. |
| E4 | https://doi.org/10.1016/j.scitotenv.2014.09.104; Results section 3.2.6, ammonification in the moist Eutric Leptosol on spilite. | supports | The same soil accumulated 27.5 mg ammonium-N per kg dry soil during incubation. The larger ammonium increase reported at the base of a lydite outcrop came from another stand. |
| E5 | https://doi.org/10.1016/j.scitotenv.2014.09.104; Table 2, N mineralization at 0–10 cm in April, and Results section 3.2.6. | supports | The combined mineral N pool increased by 327.1 mg N per kg dry soil over 28 days. This total sums the nitrate and ammonium changes in the same sample and incubation. |

## Limits And Additional Notes

- Net changes in extracted nitrogen pools cannot separate gross production from simultaneous uptake or loss.
- The paper reports one site-specific result for the spilite stand. Five within-plot collection points do not replicate stands.
- The laboratory experiment did not measure field nitrogen turnover or assign a causal effect to black locust, soil classification or bedrock.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T100643Z-bohemian-eutric-leptosol-and-net-inorganic-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Net nitrate and ammonium accumulation in Eutric Leptosol beneath a Czech black
  locust stand
started_at: '2026-12-20T10:05:31.211047Z'
finished_at: '2026-12-20T10:06:43.002397Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the plot, depths, methods and numerical results against
    Tables 1 and 2 and section 3.2.6. An independent reader verified the plot, units
    and denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and 27.5
  mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay. Their
  sum was the reported 327.1 mg/kg increase in mineral nitrogen.
source:
  git_revision: 8545116769a1724f53edd6c002996f1378dbf697
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/eutric.yaml
    sha256: 34ca314f254fde5e6dceff2b74a54983d27281003ccfb0cc27a2f655a3f16cf9
    role: target
  - path: reviews/structured/20261219T143413Z-vila-flor-eutric-leptosol-compost-and-nutrient-pools/review.yaml
    sha256: 7f15e9812953c090cc780b901e49f163b550844fbcb9c167f0f1e9fb4b52c670
    role: context
targets:
- target_id: habitatmech:GOLD.bfd28de801
  label: eutric leptosol
  path: data/habitats/terrestrial/eutric.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
scope:
  description: The April 2000 surface sample from the Czech Eutric Leptosol on spilite
    in plot 1.
  selection: Table 1 classifies plot 1 as Eutric Leptosol on spilite. Section 3.2.6
    assigns the nitrogen measurements to that stand. Plot 2 is a separate Eutric Leptosol
    on basalt.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bfd28de801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/eutric.yaml
  locator: Native identity and source attestation
  summary: Table 1 classifies plot 1 as Eutric Leptosol on spilite. Section 3.2.6
    assigns the nitrogen measurements to that stand. Plot 2 is a separate Eutric Leptosol
    on basalt.
  snapshot_sha256: 34ca314f254fde5e6dceff2b74a54983d27281003ccfb0cc27a2f655a3f16cf9
  accessed_at: '2026-12-20T10:06:43.002397Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2014.09.104
  locator: Methods section 2.2 and Table 1, plot 1. Table 2, Czech April surface-soil
    measurements.
  summary: The investigators sampled the upper 10 cm in April 2000. Plot 1 supported
    a mature black locust stand on an Eutric Leptosol developed on spilite. Five points
    contributed to the soil sample. The laboratory assay used air-dried fine earth
    that had been moistened and preincubated.
  snapshot_sha256: 59d13b653b97bff9de44dd2fa484d14f1c10ad61493cf3e559600fc7a4b1cd47
  accessed_at: '2026-12-20T10:06:43.002397Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2014.09.104
  locator: Table 2, nitrification at 0–10 cm in April. Results section 3.2.6 identifies
    the stand on spilite.
  summary: Nitrate-N increased by 299.6 mg per kg dry soil over 28 days. This was
    the largest net nitrate increase among the surveyed stands. The increase represents
    the balance of production and consumption during the assay.
  snapshot_sha256: 59d13b653b97bff9de44dd2fa484d14f1c10ad61493cf3e559600fc7a4b1cd47
  accessed_at: '2026-12-20T10:06:43.002397Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2014.09.104
  locator: Results section 3.2.6, ammonification in the moist Eutric Leptosol on spilite.
  summary: The same soil accumulated 27.5 mg ammonium-N per kg dry soil during incubation.
    The larger ammonium increase reported at the base of a lydite outcrop came from
    another stand.
  snapshot_sha256: 59d13b653b97bff9de44dd2fa484d14f1c10ad61493cf3e559600fc7a4b1cd47
  accessed_at: '2026-12-20T10:06:43.002397Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2014.09.104
  locator: Table 2, N mineralization at 0–10 cm in April, and Results section 3.2.6.
  summary: The combined mineral N pool increased by 327.1 mg N per kg dry soil over
    28 days. This total sums the nitrate and ammonium changes in the same sample and
    incubation.
  snapshot_sha256: 59d13b653b97bff9de44dd2fa484d14f1c10ad61493cf3e559600fc7a4b1cd47
  accessed_at: '2026-12-20T10:06:43.002397Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/eutric.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-los-alamos-cellulose-dna/.temp/bohemian-eutric-leptosol-and-net-inorganic-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-los-alamos-cellulose-dna/.temp/bohemian-eutric-leptosol-and-net-inorganic-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-los-alamos-cellulose-dna/.temp/bohemian-eutric-leptosol-and-net-inorganic-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did extractable mineral nitrogen change during incubation of the plot
    1 soil?
  outcome: supported
  summary: Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and 27.5
    mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay. Their
    sum was the reported 327.1 mg/kg increase in mineral nitrogen.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bohemian-eutric-leptosol-and-net-inorganic-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Eutric Leptosol lacks the measured incubation response of the Czech spilite
    site
  description: Surface soil from the spilite plot accumulated 299.6 mg nitrate-N and
    27.5 mg ammonium-N per kg dry soil over 28 days in an aerobic laboratory assay.
    Their sum was the reported 327.1 mg/kg increase in mineral nitrogen.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the nitrate and ammonium changes and their reported sum for the
    surface sample.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the spilite plot and April surface sample.
  - Check the nitrate and ammonium changes and their sum.
  - Keep laboratory net pool changes distinct from field fluxes.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
limitations:
- Net changes in extracted nitrogen pools cannot separate gross production from simultaneous
  uptake or loss.
- The paper reports one site-specific result for the spilite stand. Five within-plot
  collection points do not replicate stands.
- The laboratory experiment did not measure field nitrogen turnover or assign a causal
  effect to black locust, soil classification or bedrock.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T143413Z-vila-flor-eutric-leptosol-compost-and-nutrient-pools
  relationship: The Vila Flor study measured nutrient pools under olive pomace compost.
    This study followed nitrogen pools during incubation of a separate soil.
```
