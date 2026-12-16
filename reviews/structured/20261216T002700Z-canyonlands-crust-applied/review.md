# Applied Canyonlands biological soil-crust recovery measurements

- Review: 20261216T002700Z-canyonlands-crust-applied
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:23:24.661704Z
- Finished UTC: 2026-12-16T00:27:00.251704Z
- Reviewer: codex-gpt-6 (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The applied Canyonlands graph records two concentration comparisons and the later field slake classes at their observed scope. Both predecessor acceptance checks passed.

## Scope And Provenance

Post-application assessment of the four Canyonlands field edges and both ACT1 criteria.

Selection: One applied field-recovery finding in the qualified GOLD soil crust record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fb50d523735fce7b2ae810e65aa582d02ccf1b81.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1b5044bde | data/habitats/terrestrial/soil_crust.yaml | generated | soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay | passed | True | habitatmech:GOLD.b1b5044bde | The committed overlay passed native validation. |
| record | passed | True | habitatmech:GOLD.b1b5044bde | The complete committed record passed closed-schema validation. |
| strict | passed | True | habitatmech:GOLD.b1b5044bde | Strict validation completed with zero errors. |
| history | passed | True | habitatmech:GOLD.b1b5044bde | The applied history passed the repository history schema. |
| canary | passed | True | habitatmech:GOLD.b1b5044bde | The independent forced seed wrote one owner and reproduced the applied bytes. |

## Scientific And Domain Assessments

### Field design, concentrations and plot-level stability

evidence: supported. Targets: habitatmech:GOLD.b1b5044bde.

The three endpoint claims match the original paper within the stated averaging, units and sampling design. Initial and later samples were stored differently. The reported chemistry is restricted to measured concentrations.

### Independent application and preservation of the previous graph

completeness: supported. Targets: habitatmech:GOLD.b1b5044bde.

The applied change adds one graph, four cited field edges, one curation event and a matching history. The original graph and all other owner fields reproduced in the canary.

## Findings

### F1: The record includes measured biological soil-crust recovery in Canyonlands

minor / resolved / confirmed; issue key: gold-b1b5044bde-canyonlands-field-recovery.

The applied field graph contains the three requested, correctly qualified observations from a two-site experiment.

Disposition: Both ACT1 acceptance checks passed. Independent reading agreed with the four edge citations, and a forced canary reproduced the exact applied owner and preserved its earlier graph.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | reviews/structured/20261216T001550Z-canyonlands-soil-crust-field-recovery/review.yaml; Canyonlands F1 and ACT1 acceptance checks | supports | The earlier review requested original units, treatment and plot sampling, later-only stability and a one-owner validated canary. |
| E2 | curation/causal_graphs/soil_crust.yaml; Applied graph and anchored source revision | supports | The graph limits its two chemistry edges to measured concentrations and its field stability edge to the 2019 site comparison. The addition preserves the preceding graph and historical observations. |
| E3 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1176760/pdf; Jech et al. (2023), Table 1, sections 2.1–2.4, Figures 1–3 and Results | supports | After physical removal in 48 plots at two sites, the article gives chlorophyll a of about 2.7 then 4.3 µg per gram of dry soil. Total extractable polysaccharide rose from about 560 to 1,126 µg glucose equivalents per gram. Nearby intact crust supplied the separate higher reference levels. |
| E4 | https://s3.amazonaws.com/pmc-oa-opendata/PMC10434622.1/Data_Sheet_1.pdf; Supplementary Figures 1–2 and Tables 1, 2 and 4 | supports | Table 4 contrasts scraped soils with the four recovering sizes together. P = 0.001 for chlorophyll a and P = 2.89 × 10⁻¹⁰ for total EPS. Tables 1 and 2 label size-specific means per cubic centimetre, so those entries cannot be substituted for the main paper’s dry-mass results. |
| E5 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1176760/pdf; Jech et al., field methods, Figure 3, Results and §3.1 | supports | Three or five locations per plot supplied May 2019 slake scores. The analysis used a plot median. Greasewood and Sagebrush site medians were classes 6 and 5; the authors report Fisher’s exact P = 0.035 for the site comparison. They explicitly state that no field stability measure was taken in 2017. |
| E6 | data/habitats/terrestrial/soil_crust.yaml; Generated owner validated independently after force-seeding | supports | The regenerated owner matched the applied bytes at the original source and in the integration receipt. Two laboratory/culture comparisons and the prior wetting evidence remain in the older graph. |
| E7 | history/other/soil_crust/2026-12-16T001825Z-codex-gpt-6-9ad685.yaml; Native append-only Canyonlands overlay history | supports | The history refers to the exact applied overlay and records the source-bound addition. |

## Limits And Additional Notes

- One experiment included 48 disturbed plots in six blocks at each of two sites. Initial pooled soil samples were frozen, whereas recovery samples were air-dried and refrigerated. Results describe observed concentration differences across these collections.
- The main paper gives concentrations on a dry-soil-mass basis. Supplementary size-specific tables use a volume label. The comparison uses the main article’s units and the matching Table 4 statistical contrasts.
- The field aggregate-stability test provides an ordinal score for 2019. There was no 2017 slake measurement, and the treatment did not isolate the causes of between-site differences.
- The separate earlier graph and definition findings retain their recorded dispositions. Whole-branch QC and generated-site acceptance are outside this finding’s stated acceptance checks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T002700Z-canyonlands-crust-applied
kind: record
repository: CultureBotAI/HabitatMech
title: Applied Canyonlands biological soil-crust recovery measurements
started_at: '2026-12-16T00:23:24.661704Z'
finished_at: '2026-12-16T00:27:00.251704Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: independent
  independence_basis: A separate agent, using the same model as the proposal curator,
    read the original article and supplement, inspected the relevant figures and table,
    confirmed finding heads and independently regenerated the applied owner.
skill: .claude/skills/review-yaml-record/SKILL.md
scientific_review: true
completion: completed
verdict: pass_with_limitations
source:
  git_revision: fb50d523735fce7b2ae810e65aa582d02ccf1b81
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_crust.yaml
    sha256: 60c2731137520a0f71f86ce3e5811666c161f2bedce9d4e9947da9429025ee32
    role: context
  - path: data/habitats/terrestrial/soil_crust.yaml
    sha256: 2b067642fee10564d1a9eda9f80ab9402619197df4a3f832efcb6fe0afe978f4
    role: target
  - path: history/other/soil_crust/2026-12-16T001825Z-codex-gpt-6-9ad685.yaml
    sha256: c1d1a0983defb035843770a0be967e715063c45619759e010fedd3ac833cdb48
    role: context
  - path: reviews/structured/20261212T124552Z-soil-crust-current-applied-followup/review.yaml
    sha256: 3016bd98462e0e8a4d08794a0150886490de9484a8e27b9f16d2fb71a895fd31
    role: context
  - path: reviews/structured/20261216T001550Z-canyonlands-soil-crust-field-recovery/review.yaml
    sha256: 43976665578575a3483e5f3e6eaa73a7a8ed35736be0871dc6d0be0031073e99
    role: context
targets:
- target_id: habitatmech:GOLD.b1b5044bde
  label: soil crust
  path: data/habitats/terrestrial/soil_crust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Soil crust causal graph overlay
scope:
  description: Post-application assessment of the four Canyonlands field edges and
    both ACT1 criteria.
  selection: One applied field-recovery finding in the qualified GOLD soil crust record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1b5044bde
summary: The applied Canyonlands graph records two concentration comparisons and the
  later field slake classes at their observed scope. Both predecessor acceptance checks
  passed.
evidence:
- evidence_id: E1
  kind: prior_review
  reference: reviews/structured/20261216T001550Z-canyonlands-soil-crust-field-recovery/review.yaml
  locator: Canyonlands F1 and ACT1 acceptance checks
  summary: The earlier review requested original units, treatment and plot sampling,
    later-only stability and a one-owner validated canary.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: 43976665578575a3483e5f3e6eaa73a7a8ed35736be0871dc6d0be0031073e99
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/soil_crust.yaml
  locator: Applied graph and anchored source revision
  summary: The graph limits its two chemistry edges to measured concentrations and
    its field stability edge to the 2019 site comparison. The addition preserves the
    preceding graph and historical observations.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: 60c2731137520a0f71f86ce3e5811666c161f2bedce9d4e9947da9429025ee32
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1176760/pdf
  locator: Jech et al. (2023), Table 1, sections 2.1–2.4, Figures 1–3 and Results
  summary: After physical removal in 48 plots at two sites, the article gives chlorophyll
    a of about 2.7 then 4.3 µg per gram of dry soil. Total extractable polysaccharide
    rose from about 560 to 1,126 µg glucose equivalents per gram. Nearby intact crust
    supplied the separate higher reference levels.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: 7273bfc0f7f61edc0742d4f2b993485a0f8a06c7ca14c0a05241da521dd638ac
- evidence_id: E4
  kind: primary_source
  reference: https://s3.amazonaws.com/pmc-oa-opendata/PMC10434622.1/Data_Sheet_1.pdf
  locator: Supplementary Figures 1–2 and Tables 1, 2 and 4
  summary: Table 4 contrasts scraped soils with the four recovering sizes together.
    P = 0.001 for chlorophyll a and P = 2.89 × 10⁻¹⁰ for total EPS. Tables 1 and 2
    label size-specific means per cubic centimetre, so those entries cannot be substituted
    for the main paper’s dry-mass results.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: a29a56e30b5400182c98545b368b8d89cadd40fc12710f75d62b75e859fdf470
- evidence_id: E5
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1176760/pdf
  locator: Jech et al., field methods, Figure 3, Results and §3.1
  summary: Three or five locations per plot supplied May 2019 slake scores. The analysis
    used a plot median. Greasewood and Sagebrush site medians were classes 6 and 5;
    the authors report Fisher’s exact P = 0.035 for the site comparison. They explicitly
    state that no field stability measure was taken in 2017.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: 7273bfc0f7f61edc0742d4f2b993485a0f8a06c7ca14c0a05241da521dd638ac
- evidence_id: E6
  kind: record_content
  reference: data/habitats/terrestrial/soil_crust.yaml
  locator: Generated owner validated independently after force-seeding
  summary: The regenerated owner matched the applied bytes at the original source
    and in the integration receipt. Two laboratory/culture comparisons and the prior
    wetting evidence remain in the older graph.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: 2b067642fee10564d1a9eda9f80ab9402619197df4a3f832efcb6fe0afe978f4
- evidence_id: E7
  kind: record_content
  reference: history/other/soil_crust/2026-12-16T001825Z-codex-gpt-6-9ad685.yaml
  locator: Native append-only Canyonlands overlay history
  summary: The history refers to the exact applied overlay and records the source-bound
    addition.
  accessed_at: '2026-12-16T00:27:00.251704Z'
  support: supports
  snapshot_sha256: c1d1a0983defb035843770a0be967e715063c45619759e010fedd3ac833cdb48
checks:
- check_id: C1
  name: overlay
  command: just validate-causal curation/causal_graphs/soil_crust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The committed overlay passed native validation.
- check_id: C2
  name: record
  command: just validate data/habitats/terrestrial/soil_crust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The complete committed record passed closed-schema validation.
- check_id: C3
  name: strict
  command: just validate-strict data/habitats/terrestrial/soil_crust.yaml --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/canyonlands-applied-review/strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: Strict validation completed with zero errors.
- check_id: C4
  name: history
  command: just validate-history history/other/soil_crust/2026-12-16T001825Z-codex-gpt-6-9ad685.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The applied history passed the repository history schema.
- check_id: C5
  name: canary
  command: just seed-canary habitatmech:GOLD.b1b5044bde --force
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The independent forced seed wrote one owner and reproduced the applied
    bytes.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field design, concentrations and plot-level stability
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The three endpoint claims match the original paper within the stated averaging,
    units and sampling design. Initial and later samples were stored differently.
    The reported chemistry is restricted to measured concentrations.
- assessment_id: A2
  area: completeness
  topic: Independent application and preservation of the previous graph
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The applied change adds one graph, four cited field edges, one curation
    event and a matching history. The original graph and all other owner fields reproduced
    in the canary.
findings:
- finding_id: F1
  issue_key: gold-b1b5044bde-canyonlands-field-recovery
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: The record includes measured biological soil-crust recovery in Canyonlands
  description: The applied field graph contains the three requested, correctly qualified
    observations from a two-site experiment.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Soil crust causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261216T001550Z-canyonlands-soil-crust-field-recovery
    finding_id: F1
  disposition_reason: Both ACT1 acceptance checks passed. Independent reading agreed
    with the four edge citations, and a forced canary reproduced the exact applied
    owner and preserved its earlier graph.
actions: []
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T001550Z-canyonlands-soil-crust-field-recovery
  relationship: Resolves only F1 on the Canyonlands field addition.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T124552Z-soil-crust-current-applied-followup
  relationship: Retains the separate resolved definition-citation and earlier graph-scope
    findings.
limitations:
- One experiment included 48 disturbed plots in six blocks at each of two sites. Initial
  pooled soil samples were frozen, whereas recovery samples were air-dried and refrigerated.
  Results describe observed concentration differences across these collections.
- The main paper gives concentrations on a dry-soil-mass basis. Supplementary size-specific
  tables use a volume label. The comparison uses the main article’s units and the
  matching Table 4 statistical contrasts.
- The field aggregate-stability test provides an ordinal score for 2019. There was
  no 2017 slake measurement, and the treatment did not isolate the causes of between-site
  differences.
- The separate earlier graph and definition findings retain their recorded dispositions.
  Whole-branch QC and generated-site acceptance are outside this finding’s stated
  acceptance checks.
```
