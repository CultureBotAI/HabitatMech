# Soil phosphate and arbuscular mycorrhizal colonization of maize lateral roots

- Review: 20261219T020621Z-beijing-field-phosphate-and-maize-lateral-root-mycorrhizas
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:04:29.660250Z
- Finished UTC: 2026-12-19T02:06:21.333688Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Higher phosphorus supply reduced arbuscular mycorrhizal colonization in first-order maize lateral roots at flowering. The study detected no significant treatment effect in second-order lateral roots.

## Scope And Provenance

Arbuscular mycorrhizal colonization of first- and second-order lateral roots of field-grown Zhengdan958 maize in northern China.

Selection: BTO:0005441 identifies the lateral root. Its two PREGO taxon associations are independent of the field experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 67fe9ef7731dbe80792e2d8860c907106bcd8048.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0005441 | data/habitats/host_associated/lateral_root.yaml | generated | lateral root |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0005441 | The native validation passed. |
| overlay | passed | True | BTO:0005441 | The native validation passed. |
| strict | passed | True | BTO:0005441 | The native validation passed. |

## Scientific And Domain Assessments

### Soil phosphate and arbuscular mycorrhizal colonization of maize lateral roots

evidence: supported. Targets: BTO:0005441.

Yu and colleagues sampled maize at flowering from calcareous alluvial silt loam in 2015. Four independent plots per group received either 0 or 150 kg P/ha in a randomized long-term trial. The authors sampled the upper 30 cm and scored arbuscular mycorrhizal colonization in stained roots by branching order. Figure 3a shows approximate colonization frequencies of 60% and 36% for first-order lateral roots under low and high phosphorus supply, respectively. The paired comparison within this root order gave P &lt; 0.01. The corresponding frequencies for second-order lateral roots were approximately 21% and 18%. The authors detected no significant difference between phosphorus regimes for this root order. First-order laterals had a higher mean colonization frequency than second-order laterals under both regimes.

## Findings

### F1: The lateral-root record lacks the measured field phosphate response of mycorrhizal colonization

minor / open / confirmed; issue key: beijing-field-phosphate-and-maize-lateral-root-mycorrhizas.

Yu and colleagues sampled maize at flowering from calcareous alluvial silt loam in 2015. Four independent plots per group received either 0 or 150 kg P/ha in a randomized long-term trial. The authors sampled the upper 30 cm and scored arbuscular mycorrhizal colonization in stained roots by branching order. Figure 3a shows approximate colonization frequencies of 60% and 36% for first-order lateral roots under low and high phosphorus supply, respectively. The paired comparison within this root order gave P &lt; 0.01. The corresponding frequencies for second-order lateral roots were approximately 21% and 18%. The authors detected no significant difference between phosphorus regimes for this root order. First-order laterals had a higher mean colonization frequency than second-order laterals under both regimes.

## Recommended Actions And Acceptance Checks

### ACT1

Add the first- and second-order lateral-root colonization measurements and their paired phosphorus comparisons.

- Verify the soil phosphorus levels, field replication, root orders and Figure 3a comparisons.
- Preserve both prior graphs, source associations and existing curation events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/lateral_root.yaml; Native identity and source attestation | supports | BTO:0005441 identifies the lateral root. Its two PREGO taxon associations are independent of the field experiment. |
| E2 | https://doi.org/10.1111/nph.14893; Field design and sample collection, pp. 1241–1242. Microscopy methods, p. 1243. | supports | Yu and colleagues sampled maize at flowering from calcareous alluvial silt loam in 2015. Four independent plots per group received either 0 or 150 kg P/ha in a randomized long-term trial. The authors sampled the upper 30 cm and scored arbuscular mycorrhizal colonization in stained roots by branching order. |
| E3 | https://doi.org/10.1111/nph.14893; Figure 3a (p. 1246) and Results (p. 1244), first-order lateral roots. | supports | Figure 3a shows approximate colonization frequencies of 60% and 36% for first-order lateral roots under low and high phosphorus supply, respectively. The paired comparison within this root order gave P &lt; 0.01. |
| E4 | https://doi.org/10.1111/nph.14893; Figure 3a (p. 1246) and Results (pp. 1244–1245), second-order lateral roots. | supports | The corresponding frequencies for second-order lateral roots were approximately 21% and 18%. The authors detected no significant difference between phosphorus regimes for this root order. First-order laterals had a higher mean colonization frequency than second-order laterals under both regimes. |

## Limits And Additional Notes

- The field study used one maize hybrid at flowering. The four independent replicates per phosphorus regime were field plots.
- The percentages are approximate readings of Figure 3a. The microscopy endpoint was colonization frequency. The study did not measure fungal biomass or phosphorus transfer in the scored root samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T020621Z-beijing-field-phosphate-and-maize-lateral-root-mycorrhizas
kind: record
repository: CultureBotAI/HabitatMech
title: Soil phosphate and arbuscular mycorrhizal colonization of maize lateral roots
started_at: '2026-12-19T02:04:29.660250Z'
finished_at: '2026-12-19T02:06:21.333688Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published field design, microscopy methods, Figure
    3a and paired tests. Checked the axes and bars, both earlier graphs and the PREGO
    source rows.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Higher phosphorus supply reduced arbuscular mycorrhizal colonization in first-order
  maize lateral roots at flowering. The study detected no significant treatment effect
  in second-order lateral roots.
source:
  git_revision: 67fe9ef7731dbe80792e2d8860c907106bcd8048
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/lateral_root.yaml
    sha256: 6194f583b8a2af057b3ad0d04fcce36502982b9a15108a1e18cc46db7f1f4e0b
    role: target
  - path: reviews/structured/20261216T165232Z-bao-lateral-root-water-contact/review.yaml
    sha256: 026998bacde9462110e35454a990b051f2493c169651e7a29ba0ed3618708568
    role: context
targets:
- target_id: BTO:0005441
  label: lateral root
  path: data/habitats/host_associated/lateral_root.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
scope:
  description: Arbuscular mycorrhizal colonization of first- and second-order lateral
    roots of field-grown Zhengdan958 maize in northern China.
  selection: BTO:0005441 identifies the lateral root. Its two PREGO taxon associations
    are independent of the field experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0005441
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/lateral_root.yaml
  locator: Native identity and source attestation
  summary: BTO:0005441 identifies the lateral root. Its two PREGO taxon associations
    are independent of the field experiment.
  snapshot_sha256: 6194f583b8a2af057b3ad0d04fcce36502982b9a15108a1e18cc46db7f1f4e0b
  accessed_at: '2026-12-19T02:06:21.333688Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/nph.14893
  locator: Field design and sample collection, pp. 1241–1242. Microscopy methods,
    p. 1243.
  summary: Yu and colleagues sampled maize at flowering from calcareous alluvial silt
    loam in 2015. Four independent plots per group received either 0 or 150 kg P/ha
    in a randomized long-term trial. The authors sampled the upper 30 cm and scored
    arbuscular mycorrhizal colonization in stained roots by branching order.
  snapshot_sha256: 33f83df3181105f619d5d35b2f27a025af391adcdd97c80e4ec0a60db55ae9e0
  accessed_at: '2026-12-19T02:06:21.333688Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.14893
  locator: Figure 3a (p. 1246) and Results (p. 1244), first-order lateral roots.
  summary: Figure 3a shows approximate colonization frequencies of 60% and 36% for
    first-order lateral roots under low and high phosphorus supply, respectively.
    The paired comparison within this root order gave P < 0.01.
  snapshot_sha256: 33f83df3181105f619d5d35b2f27a025af391adcdd97c80e4ec0a60db55ae9e0
  accessed_at: '2026-12-19T02:06:21.333688Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/nph.14893
  locator: Figure 3a (p. 1246) and Results (pp. 1244–1245), second-order lateral roots.
  summary: The corresponding frequencies for second-order lateral roots were approximately
    21% and 18%. The authors detected no significant difference between phosphorus
    regimes for this root order. First-order laterals had a higher mean colonization
    frequency than second-order laterals under both regimes.
  snapshot_sha256: 33f83df3181105f619d5d35b2f27a025af391adcdd97c80e4ec0a60db55ae9e0
  accessed_at: '2026-12-19T02:06:21.333688Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/lateral_root.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/beijing-field-phosphate-and-maize-lateral-root-mycorrhizas/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/beijing-field-phosphate-and-maize-lateral-root-mycorrhizas/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/beijing-field-phosphate-and-maize-lateral-root-mycorrhizas/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0005441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil phosphate and arbuscular mycorrhizal colonization of maize lateral roots
  outcome: supported
  summary: Yu and colleagues sampled maize at flowering from calcareous alluvial silt
    loam in 2015. Four independent plots per group received either 0 or 150 kg P/ha
    in a randomized long-term trial. The authors sampled the upper 30 cm and scored
    arbuscular mycorrhizal colonization in stained roots by branching order. Figure
    3a shows approximate colonization frequencies of 60% and 36% for first-order lateral
    roots under low and high phosphorus supply, respectively. The paired comparison
    within this root order gave P < 0.01. The corresponding frequencies for second-order
    lateral roots were approximately 21% and 18%. The authors detected no significant
    difference between phosphorus regimes for this root order. First-order laterals
    had a higher mean colonization frequency than second-order laterals under both
    regimes.
  target_ids:
  - BTO:0005441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: beijing-field-phosphate-and-maize-lateral-root-mycorrhizas
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lateral-root record lacks the measured field phosphate response of mycorrhizal
    colonization
  description: Yu and colleagues sampled maize at flowering from calcareous alluvial
    silt loam in 2015. Four independent plots per group received either 0 or 150 kg
    P/ha in a randomized long-term trial. The authors sampled the upper 30 cm and
    scored arbuscular mycorrhizal colonization in stained roots by branching order.
    Figure 3a shows approximate colonization frequencies of 60% and 36% for first-order
    lateral roots under low and high phosphorus supply, respectively. The paired comparison
    within this root order gave P < 0.01. The corresponding frequencies for second-order
    lateral roots were approximately 21% and 18%. The authors detected no significant
    difference between phosphorus regimes for this root order. First-order laterals
    had a higher mean colonization frequency than second-order laterals under both
    regimes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - BTO:0005441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the first- and second-order lateral-root colonization measurements
    and their paired phosphorus comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the soil phosphorus levels, field replication, root orders and Figure 3a
    comparisons.
  - Preserve both prior graphs, source associations and existing curation events.
  target_ids:
  - BTO:0005441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lateral_root.yaml
    role: Authoritative study graph
limitations:
- The field study used one maize hybrid at flowering. The four independent replicates
  per phosphorus regime were field plots.
- The percentages are approximate readings of Figure 3a. The microscopy endpoint was
  colonization frequency. The study did not measure fungal biomass or phosphorus transfer
  in the scored root samples.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T165232Z-bao-lateral-root-water-contact
  relationship: Bao et al. scored lateral-root emergence. Yu et al. measured fungal
    colonization in the emerged root orders under contrasting field phosphorus supplies.
```
