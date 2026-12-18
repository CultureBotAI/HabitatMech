# Tree girdling and carbon in root-free boreal forest soil at Åheden

- Review: 20261218T194947Z-aheden-boreal-bulk-soil-carbon-after-pine-girdling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:47:42.464279Z
- Finished UTC: 2026-12-18T19:49:47.251929Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Girdling pines reduced extractable dissolved organic carbon and microbial biomass C:N in both treatments. The August treatment also showed a significant decline in microbial biomass carbon by September.

## Scope And Provenance

Three control, three June-girdled and three August-girdled Scots pine plots in the northern Swedish boreal forest in 2000.

Selection: The native record covers boreal forest bulk soil. The sampled material consisted of composite F and H horizon soil after the researchers removed roots. Frozen GOLD occurrences and study plots have independent provenance.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 492111834d014d960329b39448843ec35bce1b2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a964ef903a | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml | generated | boreal forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |

## Scientific And Domain Assessments

### Tree girdling and carbon in root-free boreal forest soil at Åheden

evidence: supported. Targets: habitatmech:GOLD.a964ef903a.

The investigators collected five composites of ten cores per plot in the organic F and H horizons of a Scots pine stand. They removed roots by hand. The sampling unit for treatment comparisons was the plot. Nine 900 m² plots were divided among three blocks. Three plots were girdled in early June, three in mid-August and three retained intact trees. All soil samples were collected on 12 September 2000. Compared with controls, fumigation–extraction estimates of microbial biomass carbon were 41% lower one month after August girdling (P &lt; 0.05). The June treatment was 23% lower after three months and did not differ significantly from controls. Extractable dissolved organic carbon in unfumigated soil was 49% lower after June girdling and 41% lower after August girdling than in control plots. The endpoint was a salt-extractable pool in sampled soil. Microbial biomass C:N was lower in both girdling treatments than in controls (P &lt; 0.05), with a significant block effect. Microbial biomass nitrogen did not differ significantly among treatments.

## Findings

### F1: The three existing boreal bulk-soil graphs omit belowground carbon responses to experimental tree girdling

minor / open / confirmed; issue key: aheden-boreal-bulk-soil-carbon-after-pine-girdling.

The investigators collected five composites of ten cores per plot in the organic F and H horizons of a Scots pine stand. They removed roots by hand. The sampling unit for treatment comparisons was the plot. Nine 900 m² plots were divided among three blocks. Three plots were girdled in early June, three in mid-August and three retained intact trees. All soil samples were collected on 12 September 2000. Compared with controls, fumigation–extraction estimates of microbial biomass carbon were 41% lower one month after August girdling (P &lt; 0.05). The June treatment was 23% lower after three months and did not differ significantly from controls. Extractable dissolved organic carbon in unfumigated soil was 49% lower after June girdling and 41% lower after August girdling than in control plots. The endpoint was a salt-extractable pool in sampled soil. Microbial biomass C:N was lower in both girdling treatments than in controls (P &lt; 0.05), with a significant block effect. Microbial biomass nitrogen did not differ significantly among treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add experimental girdling contrasts for microbial biomass carbon, extractable dissolved carbon and microbial C:N in the root-free mor horizon.

- Check the soil fraction, season and three independent plots per treatment.
- Verify four separate percentages and the nonsignificant June microbial-carbon result.
- Preserve the three prior study graphs, existing source claims and dated history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml; Native identity and source attestation | supports | The native record covers boreal forest bulk soil. The sampled material consisted of composite F and H horizon soil after the researchers removed roots. Frozen GOLD occurrences and study plots have independent provenance. |
| E2 | https://doi.org/10.1046/j.1469-8137.2002.00417.x; Methods, field site and soil sampling, p. 792 | supports | The investigators collected five composites of ten cores per plot in the organic F and H horizons of a Scots pine stand. They removed roots by hand. The sampling unit for treatment comparisons was the plot. |
| E3 | https://doi.org/10.1046/j.1469-8137.2002.00417.x; Methods, Figure 1 and experimental design, p. 792 | supports | Nine 900 m² plots were divided among three blocks. Three plots were girdled in early June, three in mid-August and three retained intact trees. All soil samples were collected on 12 September 2000. |
| E4 | https://doi.org/10.1046/j.1469-8137.2002.00417.x; Figure 2a, Results, p. 793 | supports | Compared with controls, fumigation–extraction estimates of microbial biomass carbon were 41% lower one month after August girdling (P &lt; 0.05). The June treatment was 23% lower after three months and did not differ significantly from controls. |
| E5 | https://doi.org/10.1046/j.1469-8137.2002.00417.x; Figure 2c and Results, pp. 793–794 | supports | Extractable dissolved organic carbon in unfumigated soil was 49% lower after June girdling and 41% lower after August girdling than in control plots. The endpoint was a salt-extractable pool in sampled soil. |
| E6 | https://doi.org/10.1046/j.1469-8137.2002.00417.x; Figure 2b,d and Results, p. 793 | supports | Microbial biomass C:N was lower in both girdling treatments than in controls (P &lt; 0.05), with a significant block effect. Microbial biomass nitrogen did not differ significantly among treatments. |

## Limits And Additional Notes

- Root removal was a laboratory sample-preparation step. The field plots included roots.
- The sampling date was shared, so girdling season and time since girdling covaried. The June and August arms are individual contrasts with the intact plots.
- Microbial carbon was measured by fumigation–extraction. The authors inferred a contribution from fungal mycelium. The measurement did not separate fungal from bacterial carbon or identify which organisms made the dissolved carbon.
- Carbon extracted from sampled soil is a pool. The study did not measure a dissolved-carbon production flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T194947Z-aheden-boreal-bulk-soil-carbon-after-pine-girdling
kind: record
repository: CultureBotAI/HabitatMech
title: Tree girdling and carbon in root-free boreal forest soil at Åheden
started_at: '2026-12-18T19:47:42.464279Z'
finished_at: '2026-12-18T19:49:47.251929Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the licensed primary paper at LBNL, checked sampling and
    root removal in Methods and the two separately dated treatment comparisons against
    Results and Figure 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Girdling pines reduced extractable dissolved organic carbon and microbial
  biomass C:N in both treatments. The August treatment also showed a significant decline
  in microbial biomass carbon by September.
source:
  git_revision: 492111834d014d960329b39448843ec35bce1b2a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
    sha256: 769be53678ab28be626b5d01cf149050bb81a388b494fa4b456f09b57316c524
    role: target
  - path: reviews/structured/20261218T053632Z-hyytiala-boreal-soil-bag-nitrogen/review.yaml
    sha256: ed475b296f407121ef94e1f8258e91803bbe16f1a82aa20c3766736d54995d74
    role: context
targets:
- target_id: habitatmech:GOLD.a964ef903a
  label: boreal forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
scope:
  description: Three control, three June-girdled and three August-girdled Scots pine
    plots in the northern Swedish boreal forest in 2000.
  selection: The native record covers boreal forest bulk soil. The sampled material
    consisted of composite F and H horizon soil after the researchers removed roots.
    Frozen GOLD occurrences and study plots have independent provenance.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a964ef903a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  locator: Native identity and source attestation
  summary: The native record covers boreal forest bulk soil. The sampled material
    consisted of composite F and H horizon soil after the researchers removed roots.
    Frozen GOLD occurrences and study plots have independent provenance.
  snapshot_sha256: 769be53678ab28be626b5d01cf149050bb81a388b494fa4b456f09b57316c524
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1046/j.1469-8137.2002.00417.x
  locator: Methods, field site and soil sampling, p. 792
  summary: The investigators collected five composites of ten cores per plot in the
    organic F and H horizons of a Scots pine stand. They removed roots by hand. The
    sampling unit for treatment comparisons was the plot.
  snapshot_sha256: 7f56f56bff3cc89c270ea4ddb7d7385be23fc1aa86b0d262c9f353e7dadc26df
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1046/j.1469-8137.2002.00417.x
  locator: Methods, Figure 1 and experimental design, p. 792
  summary: Nine 900 m² plots were divided among three blocks. Three plots were girdled
    in early June, three in mid-August and three retained intact trees. All soil samples
    were collected on 12 September 2000.
  snapshot_sha256: 7f56f56bff3cc89c270ea4ddb7d7385be23fc1aa86b0d262c9f353e7dadc26df
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1046/j.1469-8137.2002.00417.x
  locator: Figure 2a, Results, p. 793
  summary: Compared with controls, fumigation–extraction estimates of microbial biomass
    carbon were 41% lower one month after August girdling (P < 0.05). The June treatment
    was 23% lower after three months and did not differ significantly from controls.
  snapshot_sha256: 7f56f56bff3cc89c270ea4ddb7d7385be23fc1aa86b0d262c9f353e7dadc26df
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1046/j.1469-8137.2002.00417.x
  locator: Figure 2c and Results, pp. 793–794
  summary: Extractable dissolved organic carbon in unfumigated soil was 49% lower
    after June girdling and 41% lower after August girdling than in control plots.
    The endpoint was a salt-extractable pool in sampled soil.
  snapshot_sha256: 7f56f56bff3cc89c270ea4ddb7d7385be23fc1aa86b0d262c9f353e7dadc26df
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1046/j.1469-8137.2002.00417.x
  locator: Figure 2b,d and Results, p. 793
  summary: Microbial biomass C:N was lower in both girdling treatments than in controls
    (P < 0.05), with a significant block effect. Microbial biomass nitrogen did not
    differ significantly among treatments.
  snapshot_sha256: 7f56f56bff3cc89c270ea4ddb7d7385be23fc1aa86b0d262c9f353e7dadc26df
  accessed_at: '2026-12-18T19:49:47.251929Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/aheden-boreal-bulk-soil-carbon-after-pine-girdling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/aheden-boreal-bulk-soil-carbon-after-pine-girdling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/aheden-boreal-bulk-soil-carbon-after-pine-girdling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tree girdling and carbon in root-free boreal forest soil at Åheden
  outcome: supported
  summary: The investigators collected five composites of ten cores per plot in the
    organic F and H horizons of a Scots pine stand. They removed roots by hand. The
    sampling unit for treatment comparisons was the plot. Nine 900 m² plots were divided
    among three blocks. Three plots were girdled in early June, three in mid-August
    and three retained intact trees. All soil samples were collected on 12 September
    2000. Compared with controls, fumigation–extraction estimates of microbial biomass
    carbon were 41% lower one month after August girdling (P < 0.05). The June treatment
    was 23% lower after three months and did not differ significantly from controls.
    Extractable dissolved organic carbon in unfumigated soil was 49% lower after June
    girdling and 41% lower after August girdling than in control plots. The endpoint
    was a salt-extractable pool in sampled soil. Microbial biomass C:N was lower in
    both girdling treatments than in controls (P < 0.05), with a significant block
    effect. Microbial biomass nitrogen did not differ significantly among treatments.
  target_ids:
  - habitatmech:GOLD.a964ef903a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: aheden-boreal-bulk-soil-carbon-after-pine-girdling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The three existing boreal bulk-soil graphs omit belowground carbon responses
    to experimental tree girdling
  description: The investigators collected five composites of ten cores per plot in
    the organic F and H horizons of a Scots pine stand. They removed roots by hand.
    The sampling unit for treatment comparisons was the plot. Nine 900 m² plots were
    divided among three blocks. Three plots were girdled in early June, three in mid-August
    and three retained intact trees. All soil samples were collected on 12 September
    2000. Compared with controls, fumigation–extraction estimates of microbial biomass
    carbon were 41% lower one month after August girdling (P < 0.05). The June treatment
    was 23% lower after three months and did not differ significantly from controls.
    Extractable dissolved organic carbon in unfumigated soil was 49% lower after June
    girdling and 41% lower after August girdling than in control plots. The endpoint
    was a salt-extractable pool in sampled soil. Microbial biomass C:N was lower in
    both girdling treatments than in controls (P < 0.05), with a significant block
    effect. Microbial biomass nitrogen did not differ significantly among treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.a964ef903a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add experimental girdling contrasts for microbial biomass carbon, extractable
    dissolved carbon and microbial C:N in the root-free mor horizon.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the soil fraction, season and three independent plots per treatment.
  - Verify four separate percentages and the nonsignificant June microbial-carbon
    result.
  - Preserve the three prior study graphs, existing source claims and dated history.
  target_ids:
  - habitatmech:GOLD.a964ef903a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
limitations:
- Root removal was a laboratory sample-preparation step. The field plots included
  roots.
- The sampling date was shared, so girdling season and time since girdling covaried.
  The June and August arms are individual contrasts with the intact plots.
- Microbial carbon was measured by fumigation–extraction. The authors inferred a contribution
  from fungal mycelium. The measurement did not separate fungal from bacterial carbon
  or identify which organisms made the dissolved carbon.
- Carbon extracted from sampled soil is a pool. The study did not measure a dissolved-carbon
  production flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T053632Z-hyytiala-boreal-soil-bag-nitrogen
  relationship: follows_up
```
