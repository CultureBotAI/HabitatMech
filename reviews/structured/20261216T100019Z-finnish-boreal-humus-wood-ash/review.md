# Wood ash raised pH and base saturation in the humus of a Finnish Scots pine stand

- Review: 20261216T100019Z-finnish-boreal-humus-wood-ash
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:55:01.581486Z
- Finished UTC: 2026-12-16T10:00:19.540774Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Sixteen years after loose wood ash was applied to plots in a Scots pine stand, their humus had higher pH and base saturation than untreated humus in the same stand.

## Scope And Provenance

Saarsalmi and colleagues compared surface applications of loose wood ash with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots pine stand of the Calluna site type grew on podzolic soil over glacial till. The experiment used replicated 25 × 25 m plots. The authors sampled the humus and mineral layers separately and pooled twenty humus cores within each plot for analysis.

Selection: The source identifies the sampled compartment as the distinct humus layer of a boreal Scots pine stand. No frozen GOLD organism or collection locality is assigned to this independent study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Long-term effects of wood ash on boreal humus chemistry at Vuorisjärvi

evidence: supported. Targets: habitatmech:GOLD.68f93ab25d.

Saarsalmi and colleagues compared surface applications of loose wood ash with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots pine stand of the Calluna site type grew on podzolic soil over glacial till. The experiment used replicated 25 × 25 m plots. The authors sampled the humus and mineral layers separately and pooled twenty humus cores within each plot for analysis. Table 4, CTpine, humus layer. In 1998, sixteen years after ash application, the mean pH was 4.9 on treated plots (range 4.7–5.2) and 3.9 on controls (range 3.7–4.2). The authors mark this treatment contrast as significant at the 1% level. At the same site, mean base saturation of the humus was 95% in treated plots and 47% in controls (Table 4, CTpine, P &lt; 0.001). The authors calculated base saturation as the percentage of effective cation exchange capacity accounted for by extracted calcium, magnesium, potassium and sodium. These endpoints describe the sampled organic material in a single pine stand and the response to the wood ash mixture. In two more fertile stands a distinct raw humus layer could no longer be identified at the 1998 sampling; values from those fixed-depth samples are outside this graph.

## Findings

### F1: The Keuruu experiment documents a long-term field response in a separately sampled boreal humus layer

minor / open / confirmed; issue key: finnish-boreal-humus-wood-ash.

Saarsalmi and colleagues compared surface applications of loose wood ash with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots pine stand of the Calluna site type grew on podzolic soil over glacial till. The experiment used replicated 25 × 25 m plots. The authors sampled the humus and mineral layers separately and pooled twenty humus cores within each plot for analysis. Table 4, CTpine, humus layer. In 1998, sixteen years after ash application, the mean pH was 4.9 on treated plots (range 4.7–5.2) and 3.9 on controls (range 3.7–4.2). The authors mark this treatment contrast as significant at the 1% level. At the same site, mean base saturation of the humus was 95% in treated plots and 47% in controls (Table 4, CTpine, P &lt; 0.001). The authors calculated base saturation as the percentage of effective cation exchange capacity accounted for by extracted calcium, magnesium, potassium and sodium. These endpoints describe the sampled organic material in a single pine stand and the response to the wood ash mixture. In two more fertile stands a distinct raw humus layer could no longer be identified at the 1998 sampling; values from those fixed-depth samples are outside this graph.

## Recommended Actions And Acceptance Checks

### ACT1

Add the replicated plot comparison for humus pH and base saturation at the Vuorisjärvi Calluna pine site.

- Verify the site type and stand against Table 1 and compare the control and ash rows for the CTpine humus layer in Table 4.
- Keep the existing fungal recolonization study and the single GOLD organism assertion intact.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/humus__4ab1afcf.yaml; Native identity and source attestation | supports | The source identifies the sampled compartment as the distinct humus layer of a boreal Scots pine stand. No frozen GOLD organism or collection locality is assigned to this independent study. |
| E2 | https://doi.org/10.14214/sf.590; Table 1 (Vuorisjärvi site), Methods 2.1–2.4, Table 4 (CTpine humus) and Results 3.2. | supports | The report identifies the field site and treatment, the separate humus cores, and the sixteen-year comparisons in pH and base saturation. |

## Limits And Additional Notes

- These endpoints describe the sampled organic material in a single pine stand and the response to the wood ash mixture. In two more fertile stands a distinct raw humus layer could no longer be identified at the 1998 sampling; values from those fixed-depth samples are outside this graph.
- The study measured chemical properties. Its ash effect does not by itself establish a change in microbial activity, decomposition or carbon storage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T100019Z-finnish-boreal-humus-wood-ash
kind: record
repository: CultureBotAI/HabitatMech
title: Wood ash raised pH and base saturation in the humus of a Finnish Scots pine
  stand
started_at: '2026-12-16T09:55:01.581486Z'
finished_at: '2026-12-16T10:00:19.540774Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Silva Fennica article and distinguished
    the separate humus sample at Vuorisjärvi from the fixed-depth substitutes in the
    two Myrtillus stands.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Sixteen years after loose wood ash was applied to plots in a Scots pine stand,
  their humus had higher pH and base saturation than untreated humus in the same stand.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/humus__4ab1afcf.yaml
    sha256: d61b676cd955e6be70a1c87153b488c71f15b6d75b9633f22e1e9c866027b575
    role: target
  - path: reviews/structured/20261211T190736Z-boreal-humus-placement-colonization/review.yaml
    sha256: 894b9ec958346f1f3461aa1e1eb0de9228e9e6a7c49d5fcbacb720b63a3d050c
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
  description: Saarsalmi and colleagues compared surface applications of loose wood
    ash with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots
    pine stand of the Calluna site type grew on podzolic soil over glacial till. The
    experiment used replicated 25 × 25 m plots. The authors sampled the humus and
    mineral layers separately and pooled twenty humus cores within each plot for analysis.
  selection: The source identifies the sampled compartment as the distinct humus layer
    of a boreal Scots pine stand. No frozen GOLD organism or collection locality is
    assigned to this independent study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.68f93ab25d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/humus__4ab1afcf.yaml
  locator: Native identity and source attestation
  summary: The source identifies the sampled compartment as the distinct humus layer
    of a boreal Scots pine stand. No frozen GOLD organism or collection locality is
    assigned to this independent study.
  snapshot_sha256: d61b676cd955e6be70a1c87153b488c71f15b6d75b9633f22e1e9c866027b575
  accessed_at: '2026-12-16T10:00:19.540774Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.14214/sf.590
  locator: Table 1 (Vuorisjärvi site), Methods 2.1–2.4, Table 4 (CTpine humus) and
    Results 3.2.
  summary: The report identifies the field site and treatment, the separate humus
    cores, and the sixteen-year comparisons in pH and base saturation.
  snapshot_sha256: 04815bd985cbcbbb78271948a082ed0cefd80bba7555886d43a376db5d9d2c14
  accessed_at: '2026-12-16T10:00:19.540774Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/finnish-boreal-humus-wood-ash/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/finnish-boreal-humus-wood-ash/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/finnish-boreal-humus-wood-ash/projected.tsv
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
  topic: Long-term effects of wood ash on boreal humus chemistry at Vuorisjärvi
  outcome: supported
  summary: Saarsalmi and colleagues compared surface applications of loose wood ash
    with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots
    pine stand of the Calluna site type grew on podzolic soil over glacial till. The
    experiment used replicated 25 × 25 m plots. The authors sampled the humus and
    mineral layers separately and pooled twenty humus cores within each plot for analysis.
    Table 4, CTpine, humus layer. In 1998, sixteen years after ash application, the
    mean pH was 4.9 on treated plots (range 4.7–5.2) and 3.9 on controls (range 3.7–4.2).
    The authors mark this treatment contrast as significant at the 1% level. At the
    same site, mean base saturation of the humus was 95% in treated plots and 47%
    in controls (Table 4, CTpine, P < 0.001). The authors calculated base saturation
    as the percentage of effective cation exchange capacity accounted for by extracted
    calcium, magnesium, potassium and sodium. These endpoints describe the sampled
    organic material in a single pine stand and the response to the wood ash mixture.
    In two more fertile stands a distinct raw humus layer could no longer be identified
    at the 1998 sampling; values from those fixed-depth samples are outside this graph.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: finnish-boreal-humus-wood-ash
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Keuruu experiment documents a long-term field response in a separately
    sampled boreal humus layer
  description: Saarsalmi and colleagues compared surface applications of loose wood
    ash with untreated forest plots. At Vuorisjärvi in Keuruu, Finland, a young Scots
    pine stand of the Calluna site type grew on podzolic soil over glacial till. The
    experiment used replicated 25 × 25 m plots. The authors sampled the humus and
    mineral layers separately and pooled twenty humus cores within each plot for analysis.
    Table 4, CTpine, humus layer. In 1998, sixteen years after ash application, the
    mean pH was 4.9 on treated plots (range 4.7–5.2) and 3.9 on controls (range 3.7–4.2).
    The authors mark this treatment contrast as significant at the 1% level. At the
    same site, mean base saturation of the humus was 95% in treated plots and 47%
    in controls (Table 4, CTpine, P < 0.001). The authors calculated base saturation
    as the percentage of effective cation exchange capacity accounted for by extracted
    calcium, magnesium, potassium and sodium. These endpoints describe the sampled
    organic material in a single pine stand and the response to the wood ash mixture.
    In two more fertile stands a distinct raw humus layer could no longer be identified
    at the 1998 sampling; values from those fixed-depth samples are outside this graph.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the replicated plot comparison for humus pH and base saturation
    at the Vuorisjärvi Calluna pine site.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the site type and stand against Table 1 and compare the control and ash
    rows for the CTpine humus layer in Table 4.
  - Keep the existing fungal recolonization study and the single GOLD organism assertion
    intact.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Authoritative study graph
limitations:
- These endpoints describe the sampled organic material in a single pine stand and
  the response to the wood ash mixture. In two more fertile stands a distinct raw
  humus layer could no longer be identified at the 1998 sampling; values from those
  fixed-depth samples are outside this graph.
- The study measured chemical properties. Its ash effect does not by itself establish
  a change in microbial activity, decomposition or carbon storage.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T190736Z-boreal-humus-placement-colonization
  relationship: The earlier boreal humus graph describes fungal recolonization after
    bag placement. The treatment and physicochemical endpoints here are independent
    of that experiment.
```
