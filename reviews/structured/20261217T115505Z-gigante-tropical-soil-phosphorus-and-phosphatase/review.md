# Phosphorus addition, microbial biomass phosphorus and phosphomonoesterase in tropical soil at Gigante

- Review: 20261217T115505Z-gigante-tropical-soil-phosphorus-and-phosphatase
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:53:23.628234Z
- Finished UTC: 2026-12-17T11:55:05.721505Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After long-term phosphorus addition to tropical forest plots on the Gigante Peninsula, the surface soil contained more microbial biomass phosphorus and had lower potential phosphomonoesterase activity. The two responses were measured on soil composites from the same field trial.

## Scope And Provenance

Microbial biomass phosphorus and potential phosphomonoesterase activity after sustained field phosphorus addition in tropical surface soil.

Selection: The native ENVO term identifies soil in a tropical environment. The Gigante Peninsula field experiment sampled that material directly. PREGO reports 29 taxa and the ranked export retains 25. This independent field experiment does not identify its plot communities with those inventory taxa.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3ea715941b701e281765af2b1c3ed8d4c42e08c4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005778 | The native validation passed. |
| overlay | passed | True | ENVO:00005778 | The native validation passed. |
| strict | passed | True | ENVO:00005778 | The native validation passed. |

## Scientific And Domain Assessments

### Phosphorus availability, the microbial phosphorus pool and potential soil phosphomonoesterase activity

evidence: supported. Targets: ENVO:00005778.

Turner and Wright studied clay-rich surface soil in mature lowland tropical forest on the Gigante Peninsula, Panama. Nine cores from the central 20 × 20 m of each plot were composited to represent its upper 10 cm of soil. The nutrient trial began in 1998. The full factorial compared eight combinations of nitrogen, phosphorus and potassium in four 40 × 40 m plots each. All 32 plots were sampled four times between November 2006 and November 2007, giving 16 plots per phosphorus level when averaged across nitrogen and potassium. Soil microbial biomass phosphorus averaged 64.3 ± 3.1 mg P/kg dry soil in plots without added phosphorus and 95.9 ± 7.7 mg P/kg with phosphorus (means ± SE). The full factorial phosphorus main effect was F(1,18) = 14.5, P = 0.001. Potential soil phosphomonoesterase activity averaged 83.1 ± 3.5 without phosphorus addition and 27.0 ± 0.9 with it, in nmol methylumbelliferone released per gram of dry soil per minute (means ± SE). The phosphorus main effect was F(1,18) = 129, P &lt; 0.001.

## Findings

### F1: Field phosphorus addition increased the microbial phosphorus pool and reduced potential phosphomonoesterase activity at Gigante

minor / open / confirmed; issue key: gigante-tropical-soil-phosphorus-and-phosphatase.

Turner and Wright studied clay-rich surface soil in mature lowland tropical forest on the Gigante Peninsula, Panama. Nine cores from the central 20 × 20 m of each plot were composited to represent its upper 10 cm of soil. The nutrient trial began in 1998. The full factorial compared eight combinations of nitrogen, phosphorus and potassium in four 40 × 40 m plots each. All 32 plots were sampled four times between November 2006 and November 2007, giving 16 plots per phosphorus level when averaged across nitrogen and potassium. Soil microbial biomass phosphorus averaged 64.3 ± 3.1 mg P/kg dry soil in plots without added phosphorus and 95.9 ± 7.7 mg P/kg with phosphorus (means ± SE). The full factorial phosphorus main effect was F(1,18) = 14.5, P = 0.001. Potential soil phosphomonoesterase activity averaged 83.1 ± 3.5 without phosphorus addition and 27.0 ± 0.9 with it, in nmol methylumbelliferone released per gram of dry soil per minute (means ± SE). The phosphorus main effect was F(1,18) = 129, P &lt; 0.001.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured microbial phosphorus pool and potential enzyme responses to phosphorus addition at Gigante.

- Check tropical soil identity, core depth and the number of plots per nutrient combination and phosphorus level.
- Verify the treatment means, units and tests for biomass phosphorus and phosphomonoesterase, preserving the distinct monthly analysis.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_soil.yaml; Native identity and source attestation | supports | The native ENVO term identifies soil in a tropical environment. The Gigante Peninsula field experiment sampled that material directly. PREGO reports 29 taxa and the ranked export retains 25. This independent field experiment does not identify its plot communities with those inventory taxa. |
| E2 | https://doi.org/10.1007/s10533-013-9848-y; Methods, Gigante fertilization experiment and soil sampling | supports | Turner and Wright studied clay-rich surface soil in mature lowland tropical forest on the Gigante Peninsula, Panama. Nine cores from the central 20 × 20 m of each plot were composited to represent its upper 10 cm of soil. |
| E3 | https://doi.org/10.1007/s10533-013-9848-y; Methods, soil sampling and statistical analysis of the NPK design | supports | The nutrient trial began in 1998. The full factorial compared eight combinations of nitrogen, phosphorus and potassium in four 40 × 40 m plots each. All 32 plots were sampled four times between November 2006 and November 2007, giving 16 plots per phosphorus level when averaged across nitrogen and potassium. |
| E4 | https://doi.org/10.1007/s10533-013-9848-y; Results, soil microbial biomass and Figure 2e | supports | Soil microbial biomass phosphorus averaged 64.3 ± 3.1 mg P/kg dry soil in plots without added phosphorus and 95.9 ± 7.7 mg P/kg with phosphorus (means ± SE). The full factorial phosphorus main effect was F(1,18) = 14.5, P = 0.001. |
| E5 | https://doi.org/10.1007/s10533-013-9848-y; Results, phosphomonoesterase activity, Table 1 and Figure 4a | supports | Potential soil phosphomonoesterase activity averaged 83.1 ± 3.5 without phosphorus addition and 27.0 ± 0.9 with it, in nmol methylumbelliferone released per gram of dry soil per minute (means ± SE). The phosphorus main effect was F(1,18) = 129, P &lt; 0.001. |

## Limits And Additional Notes

- The marginal phosphorus means pool nitrogen and potassium arms in a replicated experiment at one forest site. Seasonal tests used a 16-plot monthly subset. Four separate dolomite and micronutrient plots lie outside the 32-plot factorial comparison.
- Microbial biomass phosphorus is a standing pool estimated by extraction, with correction for unrecovered biomass. The authors omitted a phosphate-sorption correction because recovery varied in phosphorus-treated soils.
- Phosphomonoesterase was assayed on soil after collection. Its potential activity does not quantify in situ phosphorus release, enzyme synthesis or the contribution of any individual organism. The authors detected seasonal variation in β-glucosidase activity but no significant nutrient-treatment effect on that enzyme.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T115505Z-gigante-tropical-soil-phosphorus-and-phosphatase
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphorus addition, microbial biomass phosphorus and phosphomonoesterase in
  tropical soil at Gigante
started_at: '2026-12-17T11:53:23.628234Z'
finished_at: '2026-12-17T11:55:05.721505Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher study and checked its pooled phosphorus comparisons
    and sampling design with a second reader. Both existing graphs remain independent
    of this field nutrient experiment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After long-term phosphorus addition to tropical forest plots on the Gigante
  Peninsula, the surface soil contained more microbial biomass phosphorus and had
  lower potential phosphomonoesterase activity. The two responses were measured on
  soil composites from the same field trial.
source:
  git_revision: 3ea715941b701e281765af2b1c3ed8d4c42e08c4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: 58f6569405ac996751c310d48a61ec28acdc1d17561c660081a27789753d38a0
    role: target
  - path: reviews/structured/20261216T020740Z-luquillo-tropical-soil-warming/review.yaml
    sha256: 810e8e94f29e2f33b07ef0a72e4a2dcc6f7dad1a182d4cb1c625655bf0c9e063
    role: context
targets:
- target_id: ENVO:00005778
  label: tropical soil
  path: data/habitats/terrestrial/tropical_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
scope:
  description: Microbial biomass phosphorus and potential phosphomonoesterase activity
    after sustained field phosphorus addition in tropical surface soil.
  selection: The native ENVO term identifies soil in a tropical environment. The Gigante
    Peninsula field experiment sampled that material directly. PREGO reports 29 taxa
    and the ranked export retains 25. This independent field experiment does not identify
    its plot communities with those inventory taxa.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005778
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_soil.yaml
  locator: Native identity and source attestation
  summary: The native ENVO term identifies soil in a tropical environment. The Gigante
    Peninsula field experiment sampled that material directly. PREGO reports 29 taxa
    and the ranked export retains 25. This independent field experiment does not identify
    its plot communities with those inventory taxa.
  snapshot_sha256: 58f6569405ac996751c310d48a61ec28acdc1d17561c660081a27789753d38a0
  accessed_at: '2026-12-17T11:55:05.721505Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-013-9848-y
  locator: Methods, Gigante fertilization experiment and soil sampling
  summary: Turner and Wright studied clay-rich surface soil in mature lowland tropical
    forest on the Gigante Peninsula, Panama. Nine cores from the central 20 × 20 m
    of each plot were composited to represent its upper 10 cm of soil.
  snapshot_sha256: 8a1a7cd643ed06260eceb259d992a006aa4379b234ccbd6c5de6f98f6b79dbf4
  accessed_at: '2026-12-17T11:55:05.721505Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-013-9848-y
  locator: Methods, soil sampling and statistical analysis of the NPK design
  summary: The nutrient trial began in 1998. The full factorial compared eight combinations
    of nitrogen, phosphorus and potassium in four 40 × 40 m plots each. All 32 plots
    were sampled four times between November 2006 and November 2007, giving 16 plots
    per phosphorus level when averaged across nitrogen and potassium.
  snapshot_sha256: 8a1a7cd643ed06260eceb259d992a006aa4379b234ccbd6c5de6f98f6b79dbf4
  accessed_at: '2026-12-17T11:55:05.721505Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-013-9848-y
  locator: Results, soil microbial biomass and Figure 2e
  summary: Soil microbial biomass phosphorus averaged 64.3 ± 3.1 mg P/kg dry soil
    in plots without added phosphorus and 95.9 ± 7.7 mg P/kg with phosphorus (means
    ± SE). The full factorial phosphorus main effect was F(1,18) = 14.5, P = 0.001.
  snapshot_sha256: 8a1a7cd643ed06260eceb259d992a006aa4379b234ccbd6c5de6f98f6b79dbf4
  accessed_at: '2026-12-17T11:55:05.721505Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-013-9848-y
  locator: Results, phosphomonoesterase activity, Table 1 and Figure 4a
  summary: Potential soil phosphomonoesterase activity averaged 83.1 ± 3.5 without
    phosphorus addition and 27.0 ± 0.9 with it, in nmol methylumbelliferone released
    per gram of dry soil per minute (means ± SE). The phosphorus main effect was F(1,18)
    = 129, P < 0.001.
  snapshot_sha256: 8a1a7cd643ed06260eceb259d992a006aa4379b234ccbd6c5de6f98f6b79dbf4
  accessed_at: '2026-12-17T11:55:05.721505Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gigante-tropical-soil-phosphorus-and-phosphatase/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gigante-tropical-soil-phosphorus-and-phosphatase/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/gigante-tropical-soil-phosphorus-and-phosphatase/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Phosphorus availability, the microbial phosphorus pool and potential soil
    phosphomonoesterase activity
  outcome: supported
  summary: Turner and Wright studied clay-rich surface soil in mature lowland tropical
    forest on the Gigante Peninsula, Panama. Nine cores from the central 20 × 20 m
    of each plot were composited to represent its upper 10 cm of soil. The nutrient
    trial began in 1998. The full factorial compared eight combinations of nitrogen,
    phosphorus and potassium in four 40 × 40 m plots each. All 32 plots were sampled
    four times between November 2006 and November 2007, giving 16 plots per phosphorus
    level when averaged across nitrogen and potassium. Soil microbial biomass phosphorus
    averaged 64.3 ± 3.1 mg P/kg dry soil in plots without added phosphorus and 95.9
    ± 7.7 mg P/kg with phosphorus (means ± SE). The full factorial phosphorus main
    effect was F(1,18) = 14.5, P = 0.001. Potential soil phosphomonoesterase activity
    averaged 83.1 ± 3.5 without phosphorus addition and 27.0 ± 0.9 with it, in nmol
    methylumbelliferone released per gram of dry soil per minute (means ± SE). The
    phosphorus main effect was F(1,18) = 129, P < 0.001.
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: gigante-tropical-soil-phosphorus-and-phosphatase
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field phosphorus addition increased the microbial phosphorus pool and reduced
    potential phosphomonoesterase activity at Gigante
  description: Turner and Wright studied clay-rich surface soil in mature lowland
    tropical forest on the Gigante Peninsula, Panama. Nine cores from the central
    20 × 20 m of each plot were composited to represent its upper 10 cm of soil. The
    nutrient trial began in 1998. The full factorial compared eight combinations of
    nitrogen, phosphorus and potassium in four 40 × 40 m plots each. All 32 plots
    were sampled four times between November 2006 and November 2007, giving 16 plots
    per phosphorus level when averaged across nitrogen and potassium. Soil microbial
    biomass phosphorus averaged 64.3 ± 3.1 mg P/kg dry soil in plots without added
    phosphorus and 95.9 ± 7.7 mg P/kg with phosphorus (means ± SE). The full factorial
    phosphorus main effect was F(1,18) = 14.5, P = 0.001. Potential soil phosphomonoesterase
    activity averaged 83.1 ± 3.5 without phosphorus addition and 27.0 ± 0.9 with it,
    in nmol methylumbelliferone released per gram of dry soil per minute (means ±
    SE). The phosphorus main effect was F(1,18) = 129, P < 0.001.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured microbial phosphorus pool and potential enzyme responses
    to phosphorus addition at Gigante.
  finding_ids:
  - F1
  acceptance_checks:
  - Check tropical soil identity, core depth and the number of plots per nutrient
    combination and phosphorus level.
  - Verify the treatment means, units and tests for biomass phosphorus and phosphomonoesterase,
    preserving the distinct monthly analysis.
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
limitations:
- The marginal phosphorus means pool nitrogen and potassium arms in a replicated experiment
  at one forest site. Seasonal tests used a 16-plot monthly subset. Four separate
  dolomite and micronutrient plots lie outside the 32-plot factorial comparison.
- Microbial biomass phosphorus is a standing pool estimated by extraction, with correction
  for unrecovered biomass. The authors omitted a phosphate-sorption correction because
  recovery varied in phosphorus-treated soils.
- Phosphomonoesterase was assayed on soil after collection. Its potential activity
  does not quantify in situ phosphorus release, enzyme synthesis or the contribution
  of any individual organism. The authors detected seasonal variation in β-glucosidase
  activity but no significant nutrient-treatment effect on that enzyme.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T020740Z-luquillo-tropical-soil-warming
  relationship: follows_up
```
