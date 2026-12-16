# Bacterial and archaeal community shifts under prolonged throughfall exclusion in Panamanian tropical forest bulk soil

- Review: 20261216T125026Z-panama-tropical-bulk-soil-throughfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:48:20.856570Z
- Finished UTC: 2026-12-16T12:50:26.698824Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Prolonged exclusion of about half the throughfall shifted bacterial and archaeal community profiles in nutrient-poor forest bulk soil, most clearly at Buena Vista P12 and Gigante. The nearby nutrient-rich site showed no comparable separation.

## Scope And Provenance

Chacon et al. installed slatted roofs that diverted about half of the throughfall in four lowland tropical forests in Panama. Each site had four paired blocks, each containing a 10 × 10 m treatment plot and a control plot of the same size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth into two composite samples.

Selection: The original study identifies its sampled compartment as bulk soil in four tropical forests. These experimental plots document a separate field example for the GOLD tropical forest bulk-soil path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2ed60169c | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml | generated | tropical forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |

## Scientific And Domain Assessments

### Throughfall exclusion and bulk-soil microbial composition in Panama

evidence: supported. Targets: habitatmech:GOLD.e2ed60169c.

Chacon et al. installed slatted roofs that diverted about half of the throughfall in four lowland tropical forests in Panama. Each site had four paired blocks, each containing a 10 × 10 m treatment plot and a control plot of the same size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth into two composite samples. After 18 months at Buena Vista P12 and 12 months at Gigante, bacterial and archaeal communities in exclusion plots separated from controls in the 16S ordination. The greatest separation occurred at P12. At Sherman Crane after 18 months, treated samples shifted toward the other two nutrient-poor sites. At nutrient-rich P13 the treated samples showed no comparable divergence. The short-term comparison in May 2019 showed no detectable treatment difference in community composition at any site. It followed three months of exclusion at Gigante and nine months at the other sites. Prolonged treatment was sampled in January 2020, so duration and sampling season differed together. The roof manipulated throughfall. The ordination measured relative community composition. The study reported similar plot-scale volumetric water content in treated and control plots after prolonged exclusion.

## Findings

### F1: The Panama experiment measured community changes in bulk soil at nutrient-poor forest sites

minor / open / confirmed; issue key: panama-tropical-bulk-soil-throughfall.

Chacon et al. installed slatted roofs that diverted about half of the throughfall in four lowland tropical forests in Panama. Each site had four paired blocks, each containing a 10 × 10 m treatment plot and a control plot of the same size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth into two composite samples. After 18 months at Buena Vista P12 and 12 months at Gigante, bacterial and archaeal communities in exclusion plots separated from controls in the 16S ordination. The greatest separation occurred at P12. At Sherman Crane after 18 months, treated samples shifted toward the other two nutrient-poor sites. At nutrient-rich P13 the treated samples showed no comparable divergence. The short-term comparison in May 2019 showed no detectable treatment difference in community composition at any site. It followed three months of exclusion at Gigante and nine months at the other sites. Prolonged treatment was sampled in January 2020, so duration and sampling season differed together. The roof manipulated throughfall. The ordination measured relative community composition. The study reported similar plot-scale volumetric water content in treated and control plots after prolonged exclusion.

## Recommended Actions And Acceptance Checks

### ACT1

Add the site-specific comparison of prokaryotic composition under partial throughfall exclusion.

- Check field replication, sampling depths, time at each site and the explicit bulk-soil statement.
- Compare both ordinations with section 3.3, including the nutrient-rich P13 comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml; Native identity and source attestation | supports | The original study identifies its sampled compartment as bulk soil in four tropical forests. These experimental plots document a separate field example for the GOLD tropical forest bulk-soil path. |
| E2 | https://doi.org/10.1016/j.soilbio.2022.108924; Methods 2.1, 2.2 and 2.4.1–2.4.2, site design, soil sampling and molecular analyses. | supports | Chacon et al. installed slatted roofs that diverted about half of the throughfall in four lowland tropical forests in Panama. Each site had four paired blocks, each containing a 10 × 10 m treatment plot and a control plot of the same size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth into two composite samples. |
| E3 | https://doi.org/10.1016/j.soilbio.2022.108924; Results 3.3 and Figure 3A–B, short and prolonged treatment ordinations. | supports | After 18 months at Buena Vista P12 and 12 months at Gigante, bacterial and archaeal communities in exclusion plots separated from controls in the 16S ordination. The greatest separation occurred at P12. At Sherman Crane after 18 months, treated samples shifted toward the other two nutrient-poor sites. At nutrient-rich P13 the treated samples showed no comparable divergence. |

## Limits And Additional Notes

- The short-term comparison in May 2019 showed no detectable treatment difference in community composition at any site. It followed three months of exclusion at Gigante and nine months at the other sites. Prolonged treatment was sampled in January 2020, so duration and sampling season differed together.
- The roof manipulated throughfall. The ordination measured relative community composition. The study reported similar plot-scale volumetric water content in treated and control plots after prolonged exclusion.
- Soil fertility varied among sites. The study did not independently manipulate nutrient availability.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T125026Z-panama-tropical-bulk-soil-throughfall
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial and archaeal community shifts under prolonged throughfall exclusion
  in Panamanian tropical forest bulk soil
started_at: '2026-12-16T12:48:20.856570Z'
finished_at: '2026-12-16T12:50:26.698824Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original sampling design, soil compartment, relative-abundance
    method and site-specific patterns in Figure 3 against the existing bulk-soil record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Prolonged exclusion of about half the throughfall shifted bacterial and archaeal
  community profiles in nutrient-poor forest bulk soil, most clearly at Buena Vista
  P12 and Gigante. The nearby nutrient-rich site showed no comparable separation.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
    sha256: 3342b9c5813f4892a6c87e672d2ac8e7fe85e0aa4bae29293a921738aefcc082
    role: target
  - path: reviews/structured/20261212T125641Z-qualified-bulk-five-current-applied-followup/review.yaml
    sha256: 50f4f42cc55371de1b0517e61bf4f0aa6dfd6d3ad6c626a9654c1f2bbe8830ff
    role: context
targets:
- target_id: habitatmech:GOLD.e2ed60169c
  label: tropical forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
scope:
  description: Chacon et al. installed slatted roofs that diverted about half of the
    throughfall in four lowland tropical forests in Panama. Each site had four paired
    blocks, each containing a 10 × 10 m treatment plot and a control plot of the same
    size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot
    and depth into two composite samples.
  selection: The original study identifies its sampled compartment as bulk soil in
    four tropical forests. These experimental plots document a separate field example
    for the GOLD tropical forest bulk-soil path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2ed60169c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  locator: Native identity and source attestation
  summary: The original study identifies its sampled compartment as bulk soil in four
    tropical forests. These experimental plots document a separate field example for
    the GOLD tropical forest bulk-soil path.
  snapshot_sha256: 3342b9c5813f4892a6c87e672d2ac8e7fe85e0aa4bae29293a921738aefcc082
  accessed_at: '2026-12-16T12:50:26.698824Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Methods 2.1, 2.2 and 2.4.1–2.4.2, site design, soil sampling and molecular
    analyses.
  summary: Chacon et al. installed slatted roofs that diverted about half of the throughfall
    in four lowland tropical forests in Panama. Each site had four paired blocks,
    each containing a 10 × 10 m treatment plot and a control plot of the same size.
    They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth
    into two composite samples.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-16T12:50:26.698824Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Results 3.3 and Figure 3A–B, short and prolonged treatment ordinations.
  summary: After 18 months at Buena Vista P12 and 12 months at Gigante, bacterial
    and archaeal communities in exclusion plots separated from controls in the 16S
    ordination. The greatest separation occurred at P12. At Sherman Crane after 18
    months, treated samples shifted toward the other two nutrient-poor sites. At nutrient-rich
    P13 the treated samples showed no comparable divergence.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-16T12:50:26.698824Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/panama-tropical-bulk-soil-throughfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/panama-tropical-bulk-soil-throughfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/panama-tropical-bulk-soil-throughfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Throughfall exclusion and bulk-soil microbial composition in Panama
  outcome: supported
  summary: Chacon et al. installed slatted roofs that diverted about half of the throughfall
    in four lowland tropical forests in Panama. Each site had four paired blocks,
    each containing a 10 × 10 m treatment plot and a control plot of the same size.
    They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot and depth
    into two composite samples. After 18 months at Buena Vista P12 and 12 months at
    Gigante, bacterial and archaeal communities in exclusion plots separated from
    controls in the 16S ordination. The greatest separation occurred at P12. At Sherman
    Crane after 18 months, treated samples shifted toward the other two nutrient-poor
    sites. At nutrient-rich P13 the treated samples showed no comparable divergence.
    The short-term comparison in May 2019 showed no detectable treatment difference
    in community composition at any site. It followed three months of exclusion at
    Gigante and nine months at the other sites. Prolonged treatment was sampled in
    January 2020, so duration and sampling season differed together. The roof manipulated
    throughfall. The ordination measured relative community composition. The study
    reported similar plot-scale volumetric water content in treated and control plots
    after prolonged exclusion.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: panama-tropical-bulk-soil-throughfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Panama experiment measured community changes in bulk soil at nutrient-poor
    forest sites
  description: Chacon et al. installed slatted roofs that diverted about half of the
    throughfall in four lowland tropical forests in Panama. Each site had four paired
    blocks, each containing a 10 × 10 m treatment plot and a control plot of the same
    size. They sampled bulk soil at 0–10 and 10–20 cm, pooling six cores per plot
    and depth into two composite samples. After 18 months at Buena Vista P12 and 12
    months at Gigante, bacterial and archaeal communities in exclusion plots separated
    from controls in the 16S ordination. The greatest separation occurred at P12.
    At Sherman Crane after 18 months, treated samples shifted toward the other two
    nutrient-poor sites. At nutrient-rich P13 the treated samples showed no comparable
    divergence. The short-term comparison in May 2019 showed no detectable treatment
    difference in community composition at any site. It followed three months of exclusion
    at Gigante and nine months at the other sites. Prolonged treatment was sampled
    in January 2020, so duration and sampling season differed together. The roof manipulated
    throughfall. The ordination measured relative community composition. The study
    reported similar plot-scale volumetric water content in treated and control plots
    after prolonged exclusion.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the site-specific comparison of prokaryotic composition under partial
    throughfall exclusion.
  finding_ids:
  - F1
  acceptance_checks:
  - Check field replication, sampling depths, time at each site and the explicit bulk-soil
    statement.
  - Compare both ordinations with section 3.3, including the nutrient-rich P13 comparison.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
limitations:
- The short-term comparison in May 2019 showed no detectable treatment difference
  in community composition at any site. It followed three months of exclusion at Gigante
  and nine months at the other sites. Prolonged treatment was sampled in January 2020,
  so duration and sampling season differed together.
- The roof manipulated throughfall. The ordination measured relative community composition.
  The study reported similar plot-scale volumetric water content in treated and control
  plots after prolonged exclusion.
- Soil fertility varied among sites. The study did not independently manipulate nutrient
  availability.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T125641Z-qualified-bulk-five-current-applied-followup
  relationship: The earlier review classified the existing soil-warming example. The
    Panama field study supplies an independent rainfall manipulation.
```
