# Field tillage and measured phosphorus in maize rhizosphere soil at Qingshan

- Review: 20261217T010559Z-jilin-maize-rhizosphere-tillage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:04:31.580212Z
- Finished UTC: 2026-12-17T01:05:59.241924Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 1a shows approximately 38 versus 22 mg available P/kg soil under annual rotary tillage versus continuous no-till at the seedling stage (6 May 2018), and 11 versus 7 mg/kg at maturity (2 October). The letters for rotary and no-till differ at each of these two stages (ab/c and d/e). Figure 3a shows approximately 6,800 versus 6,000 mg p-nitrophenol/kg soil/hour under annual rotary tillage versus continuous no-till at the seedling stage (groups b/c). At maturity both means are approximately 2,000 in the same units and both belong to group i.

## Scope And Provenance

Xomphoutheb and colleagues compared annual rotary tillage with continuous no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China. The authors described the field soil as a sandy, loamy chernozem.

Selection: The frozen GOLD leaf Host-associated &gt; Plants &gt; Roots &gt; Rhizosphere &gt; Soil records 614 organism assignments without identifying the Chinese field site. The authors sampled soil still attached to maize roots after removal of loose soil at the field site. The native record describes soil immediately surrounding living plant roots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce2a46e134ebb1c41f2402d8d3ac1a6bc3993662.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.067f7f5e2a | data/habitats/host_associated/soil__1a78b418.yaml | generated | rhizosphere soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.067f7f5e2a | The native validation passed. |

## Scientific And Domain Assessments

### Available soil phosphorus and alkaline phosphatase activity in the root-adhering fraction

evidence: supported. Targets: habitatmech:GOLD.067f7f5e2a.

Three 500 m² plots received each of four tillage regimes from 2016 through 2018. Annual rotary tillage reached about 10–12 cm. The no-till treatment used direct seeding. All plots retained crop residues and received the same compound basal fertilizer. The paper does not specify random allocation. The researchers removed loose soil and collected the earth that remained attached to excavated maize roots. The 40 cm depth refers to the excavation. It does not identify a specific depth within the root-adhering sample. Plant roots were subsamples within plots. Figures 1a and 3a show means and standard errors from three field plots per treatment. Duncan groups use a 0.05 threshold. Stage-specific values were read from the printed bars, and no pair-specific P value is provided.

## Findings

### F1: The rhizosphere soil record lacks a field tillage comparison for phosphorus in the soil adhering to roots

minor / open / confirmed; issue key: jilin-maize-rhizosphere-tillage.

Xomphoutheb and colleagues compared annual rotary tillage with continuous no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China. The authors described the field soil as a sandy, loamy chernozem. The existing oat study examined a controlled detritus addition, and the ryegrass experiment traced plant carbon. Both earlier graphs are preserved. This field study compares tillage and operationally measured phosphorus in the root-adhering soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Qingshan maize field tillage study and its two measurements in root-adhering soil.

- Preserve the two existing graph IDs and their evidence, prior events and source rows.
- Keep the sampled soil distinct from roots and non-rhizosphere soil and identify the experimental plots.
- Report the plotted stage-specific comparisons and the maturity-stage absence of a phosphatase difference, including the reversal in the Discussion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD 5302, Host-associated &gt; Plants &gt; Roots &gt; Rhizosphere &gt; Soil | supports | The frozen GOLD leaf Host-associated &gt; Plants &gt; Roots &gt; Rhizosphere &gt; Soil records 614 organism assignments without identifying the Chinese field site. The authors sampled soil still attached to maize roots after removal of loose soil at the field site. The native record describes soil immediately surrounding living plant roots. |
| E2 | reviews/structured/20261216T112508Z-ryegrass-rhizosphere-measurement-types/review.yaml; Previous ryegrass measurement-type correction and the two preserved native studies | supports | The existing oat study examined a controlled detritus addition, and the ryegrass experiment traced plant carbon. Both earlier graphs are preserved. This field study compares tillage and operationally measured phosphorus in the root-adhering soil. |
| E3 | https://doi.org/10.1038/s41598-020-63567-7; Methods, experimental design, collection and soil determination, pp. 6–7 | supports | Xomphoutheb and colleagues compared annual rotary tillage with continuous no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China. The authors described the field soil as a sandy, loamy chernozem. Three 500 m² plots received each of four tillage regimes from 2016 through 2018. Annual rotary tillage reached about 10–12 cm. The no-till treatment used direct seeding. All plots retained crop residues and received the same compound basal fertilizer. The paper does not specify random allocation. The researchers removed loose soil and collected the earth that remained attached to excavated maize roots. The 40 cm depth refers to the excavation. It does not identify a specific depth within the root-adhering sample. Plant roots were subsamples within plots. |
| E4 | https://doi.org/10.1038/s41598-020-63567-7; Fig. 1a, available phosphorus in root-adhering soil | supports | Figure 1a shows approximately 38 versus 22 mg available P/kg soil under annual rotary tillage versus continuous no-till at the seedling stage (6 May 2018), and 11 versus 7 mg/kg at maturity (2 October). The letters for rotary and no-till differ at each of these two stages (ab/c and d/e). Figures 1a and 3a show means and standard errors from three field plots per treatment. Duncan groups use a 0.05 threshold. Stage-specific values were read from the printed bars, and no pair-specific P value is provided. |
| E5 | https://doi.org/10.1038/s41598-020-63567-7; Fig. 3a for root-adhering soil, Results and Discussion | supports | Figure 3a shows approximately 6,800 versus 6,000 mg p-nitrophenol/kg soil/hour under annual rotary tillage versus continuous no-till at the seedling stage (groups b/c). At maturity both means are approximately 2,000 in the same units and both belong to group i. The alkaline phosphatase assay measures potential activity in field-collected soil. Figure 3a and the Results place the seedling no-till mean below the rotary-tillage mean, although the Discussion reverses the ranking. Root uptake, phosphorus mineralization in place and an organism-specific contribution were not measured by these two endpoints. |

## Limits And Additional Notes

- The researchers removed loose soil and collected the earth that remained attached to excavated maize roots. The 40 cm depth refers to the excavation. It does not identify a specific depth within the root-adhering sample. Plant roots were subsamples within plots.
- Figures 1a and 3a show means and standard errors from three field plots per treatment. Duncan groups use a 0.05 threshold. Stage-specific values were read from the printed bars, and no pair-specific P value is provided.
- The alkaline phosphatase assay measures potential activity in field-collected soil. Figure 3a and the Results place the seedling no-till mean below the rotary-tillage mean, although the Discussion reverses the ranking. Root uptake, phosphorus mineralization in place and an organism-specific contribution were not measured by these two endpoints.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T010559Z-jilin-maize-rhizosphere-tillage
kind: record
repository: CultureBotAI/HabitatMech
title: Field tillage and measured phosphorus in maize rhizosphere soil at Qingshan
started_at: '2026-12-17T01:04:31.580212Z'
finished_at: '2026-12-17T01:05:59.241924Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I independently checked the original figures, sampling stages,
    fertilizer and tillage histories, soil texture, and the disagreement between the
    Results and Discussion. A second reader checked the root-adhering panels, units
    and plot counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 1a shows approximately 38 versus 22 mg available P/kg soil under annual
  rotary tillage versus continuous no-till at the seedling stage (6 May 2018), and
  11 versus 7 mg/kg at maturity (2 October). The letters for rotary and no-till differ
  at each of these two stages (ab/c and d/e). Figure 3a shows approximately 6,800
  versus 6,000 mg p-nitrophenol/kg soil/hour under annual rotary tillage versus continuous
  no-till at the seedling stage (groups b/c). At maturity both means are approximately
  2,000 in the same units and both belong to group i.
source:
  git_revision: ce2a46e134ebb1c41f2402d8d3ac1a6bc3993662
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__1a78b418.yaml
    sha256: 3d193243fcbe983fb19f02943ec906639a0bf1f38dda75d7c46c4d292310c667
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T112508Z-ryegrass-rhizosphere-measurement-types/review.yaml
    sha256: 403a4208b61268f329a2b582fab0ff869768ac263e0c43524c7f68995d1272cc
    role: context
targets:
- target_id: habitatmech:GOLD.067f7f5e2a
  label: rhizosphere soil
  path: data/habitats/host_associated/soil__1a78b418.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
scope:
  description: Xomphoutheb and colleagues compared annual rotary tillage with continuous
    no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China.
    The authors described the field soil as a sandy, loamy chernozem.
  selection: The frozen GOLD leaf Host-associated > Plants > Roots > Rhizosphere >
    Soil records 614 organism assignments without identifying the Chinese field site.
    The authors sampled soil still attached to maize roots after removal of loose
    soil at the field site. The native record describes soil immediately surrounding
    living plant roots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.067f7f5e2a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD 5302, Host-associated > Plants > Roots > Rhizosphere > Soil
  summary: The frozen GOLD leaf Host-associated > Plants > Roots > Rhizosphere > Soil
    records 614 organism assignments without identifying the Chinese field site. The
    authors sampled soil still attached to maize roots after removal of loose soil
    at the field site. The native record describes soil immediately surrounding living
    plant roots.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T01:05:59.241924Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T112508Z-ryegrass-rhizosphere-measurement-types/review.yaml
  locator: Previous ryegrass measurement-type correction and the two preserved native
    studies
  summary: The existing oat study examined a controlled detritus addition, and the
    ryegrass experiment traced plant carbon. Both earlier graphs are preserved. This
    field study compares tillage and operationally measured phosphorus in the root-adhering
    soil.
  snapshot_sha256: 403a4208b61268f329a2b582fab0ff869768ac263e0c43524c7f68995d1272cc
  accessed_at: '2026-12-17T01:05:59.241924Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-63567-7
  locator: Methods, experimental design, collection and soil determination, pp. 6–7
  summary: Xomphoutheb and colleagues compared annual rotary tillage with continuous
    no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China.
    The authors described the field soil as a sandy, loamy chernozem. Three 500 m²
    plots received each of four tillage regimes from 2016 through 2018. Annual rotary
    tillage reached about 10–12 cm. The no-till treatment used direct seeding. All
    plots retained crop residues and received the same compound basal fertilizer.
    The paper does not specify random allocation. The researchers removed loose soil
    and collected the earth that remained attached to excavated maize roots. The 40
    cm depth refers to the excavation. It does not identify a specific depth within
    the root-adhering sample. Plant roots were subsamples within plots.
  snapshot_sha256: a5bb7699528957f58d7ea1dced5b358c3e69465b952f8130e5375f01c911f61d
  accessed_at: '2026-12-17T01:05:59.241924Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-63567-7
  locator: Fig. 1a, available phosphorus in root-adhering soil
  summary: Figure 1a shows approximately 38 versus 22 mg available P/kg soil under
    annual rotary tillage versus continuous no-till at the seedling stage (6 May 2018),
    and 11 versus 7 mg/kg at maturity (2 October). The letters for rotary and no-till
    differ at each of these two stages (ab/c and d/e). Figures 1a and 3a show means
    and standard errors from three field plots per treatment. Duncan groups use a
    0.05 threshold. Stage-specific values were read from the printed bars, and no
    pair-specific P value is provided.
  snapshot_sha256: d49404fac4778dfe45e7bc570b48643c3f20c62c1c3dcb7aafd02238d4804b9d
  accessed_at: '2026-12-17T01:05:59.241924Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-63567-7
  locator: Fig. 3a for root-adhering soil, Results and Discussion
  summary: Figure 3a shows approximately 6,800 versus 6,000 mg p-nitrophenol/kg soil/hour
    under annual rotary tillage versus continuous no-till at the seedling stage (groups
    b/c). At maturity both means are approximately 2,000 in the same units and both
    belong to group i. The alkaline phosphatase assay measures potential activity
    in field-collected soil. Figure 3a and the Results place the seedling no-till
    mean below the rotary-tillage mean, although the Discussion reverses the ranking.
    Root uptake, phosphorus mineralization in place and an organism-specific contribution
    were not measured by these two endpoints.
  snapshot_sha256: e7e23dfa07d64d86aef6549816445d865665fe7538edf31bade3fe75376c3b54
  accessed_at: '2026-12-17T01:05:59.241924Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__1a78b418.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/jilin-maize-rhizosphere-tillage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/jilin-maize-rhizosphere-tillage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/jilin-maize-rhizosphere-tillage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Available soil phosphorus and alkaline phosphatase activity in the root-adhering
    fraction
  outcome: supported
  summary: Three 500 m² plots received each of four tillage regimes from 2016 through
    2018. Annual rotary tillage reached about 10–12 cm. The no-till treatment used
    direct seeding. All plots retained crop residues and received the same compound
    basal fertilizer. The paper does not specify random allocation. The researchers
    removed loose soil and collected the earth that remained attached to excavated
    maize roots. The 40 cm depth refers to the excavation. It does not identify a
    specific depth within the root-adhering sample. Plant roots were subsamples within
    plots. Figures 1a and 3a show means and standard errors from three field plots
    per treatment. Duncan groups use a 0.05 threshold. Stage-specific values were
    read from the printed bars, and no pair-specific P value is provided.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: jilin-maize-rhizosphere-tillage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rhizosphere soil record lacks a field tillage comparison for phosphorus
    in the soil adhering to roots
  description: Xomphoutheb and colleagues compared annual rotary tillage with continuous
    no-till in maize rhizosphere soil at Qingshan Town in Baicheng, Jilin, China.
    The authors described the field soil as a sandy, loamy chernozem. The existing
    oat study examined a controlled detritus addition, and the ryegrass experiment
    traced plant carbon. Both earlier graphs are preserved. This field study compares
    tillage and operationally measured phosphorus in the root-adhering soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Qingshan maize field tillage study and its two measurements
    in root-adhering soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two existing graph IDs and their evidence, prior events and source
    rows.
  - Keep the sampled soil distinct from roots and non-rhizosphere soil and identify
    the experimental plots.
  - Report the plotted stage-specific comparisons and the maturity-stage absence of
    a phosphatase difference, including the reversal in the Discussion.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative study graph
limitations:
- The researchers removed loose soil and collected the earth that remained attached
  to excavated maize roots. The 40 cm depth refers to the excavation. It does not
  identify a specific depth within the root-adhering sample. Plant roots were subsamples
  within plots.
- Figures 1a and 3a show means and standard errors from three field plots per treatment.
  Duncan groups use a 0.05 threshold. Stage-specific values were read from the printed
  bars, and no pair-specific P value is provided.
- The alkaline phosphatase assay measures potential activity in field-collected soil.
  Figure 3a and the Results place the seedling no-till mean below the rotary-tillage
  mean, although the Discussion reverses the ranking. Root uptake, phosphorus mineralization
  in place and an organism-specific contribution were not measured by these two endpoints.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T112508Z-ryegrass-rhizosphere-measurement-types
  relationship: follows_up
```
