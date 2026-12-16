# Phosphate treatment and lead extractability in Joplin field soil

- Review: 20261216T133112Z-joplin-field-soil-phosphate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:29:19.895468Z
- Finished UTC: 2026-12-16T13:31:12.109215Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Brown et al. assigned field treatments in four randomized blocks at one former smelter site in March 1997. The selected comparison uses plots receiving 1% phosphorus by dry soil mass as phosphoric acid and plots without a phosphate amendment. Plots measured 2 × 4 m. Treatment-specific lime additions eight weeks later targeted a common field soil pH of 7. The authors collected soil from field plots and measured the percentage of total lead released by a buffered glycine extraction. The total soil Pb denominator was measured by aqua regia digestion. Figure 1 gives means ± SE across the fall 1997 and 1998 collections, 0.5 and 1.5 years after treatment. At extractant pH 1.5, 73% of the total soil lead was extracted from control samples and 55% from the phosphoric-acid amendment samples. The reported fractions are means for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of total soil lead was extracted from control samples and 26% from the phosphoric-acid amendment samples. These are the two-year pooled means in Fig. 1; the selected fields and dates match the pH 1.5 comparison.

## Scope And Provenance

Assess one four-block field amendment experiment and a matched two-pH extraction of its soil.

Selection: The generic contaminated soil owner has three GOLD path attestations and one PREGO attestation. Brown et al. studied soil contaminated by smelter emissions on a vacant lot in Joplin, Missouri. This independently sampled field site meets the ENVO definition. The article does not classify its soil texture or connect the lot to any contributing archive sample.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0ffae89d0e357ebd3bd13aa7384065deb9f0d2bf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002116 | data/habitats/terrestrial/contaminated_soil.yaml | generated | contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002116 | The native validation passed. |
| overlay | passed | True | ENVO:00002116 | The native validation passed. |
| strict | passed | True | ENVO:00002116 | The native validation passed. |

## Scientific And Domain Assessments

### Two pH-specific lead extraction outcomes following field amendment

evidence: supported. Targets: ENVO:00002116.

At extractant pH 1.5, 73% of the total soil lead was extracted from control samples and 55% from the phosphoric-acid amendment samples. The reported fractions are means for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of total soil lead was extracted from control samples and 26% from the phosphoric-acid amendment samples. These are the two-year pooled means in Fig. 1; the selected fields and dates match the pH 1.5 comparison.

## Findings

### F1: The contaminated soil record lacks a field comparison of lead extractability following amendment

minor / open / confirmed; issue key: joplin-field-soil-phosphate.

The existing nutrient-amended hydrocarbon and Bushehr crude-oil graphs concern independent petroleum experiments. Neither reports a controlled field comparison of lead release from smelter-contaminated soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched field comparison of lead fractions released from phosphate-amended and control soil at the two reported extraction pH values.

- Verify four field blocks, timing of treatment and collection, lime co-treatment, assay pH and the total Pb denominator.
- Retain both previous graphs and histories and the source hierarchy, and run the controlled projection, canary, schema and evidence checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_soil.yaml; ENVO definition, four existing source attestations and both older graphs | supports | The generic contaminated soil owner has three GOLD path attestations and one PREGO attestation. Brown et al. studied soil contaminated by smelter emissions on a vacant lot in Joplin, Missouri. This independently sampled field site meets the ENVO definition. The article does not classify its soil texture or connect the lot to any contributing archive sample. The existing nutrient-amended hydrocarbon and Bushehr crude-oil graphs concern independent petroleum experiments. Neither reports a controlled field comparison of lead release from smelter-contaminated soil. |
| E2 | PMID:15074803; Brown et al., Methods pp. 523–524, field installation, collection and lead assays | supports | Brown et al. assigned field treatments in four randomized blocks at one former smelter site in March 1997. The selected comparison uses plots receiving 1% phosphorus by dry soil mass as phosphoric acid and plots without a phosphate amendment. Plots measured 2 × 4 m. Treatment-specific lime additions eight weeks later targeted a common field soil pH of 7. The authors collected soil from field plots and measured the percentage of total lead released by a buffered glycine extraction. The total soil Pb denominator was measured by aqua regia digestion. Figure 1 gives means ± SE across the fall 1997 and 1998 collections, 0.5 and 1.5 years after treatment. |
| E3 | https://semspub.epa.gov/work/07/40168749.pdf#page=5; Original Figure 1, two extractant pH values and field-sample Results, p. 526 | supports | At extractant pH 1.5, 73% of the total soil lead was extracted from control samples and 55% from the phosphoric-acid amendment samples. The reported fractions are means for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of total soil lead was extracted from control samples and 26% from the phosphoric-acid amendment samples. These are the two-year pooled means in Fig. 1; the selected fields and dates match the pH 1.5 comparison. |
| E4 | https://semspub.epa.gov/work/07/40168749.pdf#page=6; Table 4 field-amended, in vitro rows and Discussion p. 527 | supports | One vacant urban lot supplied four field blocks. The treatment comparison includes the field protocol's pH adjustment. The two extraction pH values refer to laboratory solutions. The fractions describe operationally extractable lead and give no mass balance for field Pb loss. Results p. 526 and Table 4 p. 527 give slightly different rounded relative reductions (65% and 66%) at pH 2.2; Figure 1 and the text support the reported fractions of total lead. |

## Limits And Additional Notes

- One vacant urban lot supplied four field blocks. The treatment comparison includes the field protocol's pH adjustment. The two extraction pH values refer to laboratory solutions. The fractions describe operationally extractable lead and give no mass balance for field Pb loss. Results p. 526 and Table 4 p. 527 give slightly different rounded relative reductions (65% and 66%) at pH 2.2; Figure 1 and the text support the reported fractions of total lead.
- The generic contaminated soil owner has three GOLD path attestations and one PREGO attestation. Brown et al. studied soil contaminated by smelter emissions on a vacant lot in Joplin, Missouri. This independently sampled field site meets the ENVO definition. The article does not classify its soil texture or connect the lot to any contributing archive sample.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T133112Z-joplin-field-soil-phosphate
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphate treatment and lead extractability in Joplin field soil
started_at: '2026-12-16T13:29:19.895468Z'
finished_at: '2026-12-16T13:31:12.109215Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read Brown et al. and inspected the original Figure
    1 and Table 4. An independent reader confirmed the field allocation, common set
    of sampling years, assay pH, fractions of total lead and rounding discrepancy.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Brown et al. assigned field treatments in four randomized blocks at one former
  smelter site in March 1997. The selected comparison uses plots receiving 1% phosphorus
  by dry soil mass as phosphoric acid and plots without a phosphate amendment. Plots
  measured 2 × 4 m. Treatment-specific lime additions eight weeks later targeted a
  common field soil pH of 7. The authors collected soil from field plots and measured
  the percentage of total lead released by a buffered glycine extraction. The total
  soil Pb denominator was measured by aqua regia digestion. Figure 1 gives means ±
  SE across the fall 1997 and 1998 collections, 0.5 and 1.5 years after treatment.
  At extractant pH 1.5, 73% of the total soil lead was extracted from control samples
  and 55% from the phosphoric-acid amendment samples. The reported fractions are means
  for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of total soil
  lead was extracted from control samples and 26% from the phosphoric-acid amendment
  samples. These are the two-year pooled means in Fig. 1; the selected fields and
  dates match the pH 1.5 comparison.
source:
  git_revision: 0ffae89d0e357ebd3bd13aa7384065deb9f0d2bf
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_soil.yaml
    sha256: dcf29e6e7431ffcaff0c285c6b13e83b3eb82eebc0b045921a637ceaac52cc6c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261216T132108Z-bushehr-coastal-contaminated-soil/review.yaml
    sha256: 1da180cc164437ff29357a506d503558cbb458a297953f28620ac09f0df924cb
    role: context
targets:
- target_id: ENVO:00002116
  label: contaminated soil
  path: data/habitats/terrestrial/contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess one four-block field amendment experiment and a matched two-pH
    extraction of its soil.
  selection: The generic contaminated soil owner has three GOLD path attestations
    and one PREGO attestation. Brown et al. studied soil contaminated by smelter emissions
    on a vacant lot in Joplin, Missouri. This independently sampled field site meets
    the ENVO definition. The article does not classify its soil texture or connect
    the lot to any contributing archive sample.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002116
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_soil.yaml
  locator: ENVO definition, four existing source attestations and both older graphs
  summary: The generic contaminated soil owner has three GOLD path attestations and
    one PREGO attestation. Brown et al. studied soil contaminated by smelter emissions
    on a vacant lot in Joplin, Missouri. This independently sampled field site meets
    the ENVO definition. The article does not classify its soil texture or connect
    the lot to any contributing archive sample. The existing nutrient-amended hydrocarbon
    and Bushehr crude-oil graphs concern independent petroleum experiments. Neither
    reports a controlled field comparison of lead release from smelter-contaminated
    soil.
  snapshot_sha256: dcf29e6e7431ffcaff0c285c6b13e83b3eb82eebc0b045921a637ceaac52cc6c
  accessed_at: '2026-12-16T13:31:12.109215Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:15074803
  locator: Brown et al., Methods pp. 523–524, field installation, collection and lead
    assays
  summary: Brown et al. assigned field treatments in four randomized blocks at one
    former smelter site in March 1997. The selected comparison uses plots receiving
    1% phosphorus by dry soil mass as phosphoric acid and plots without a phosphate
    amendment. Plots measured 2 × 4 m. Treatment-specific lime additions eight weeks
    later targeted a common field soil pH of 7. The authors collected soil from field
    plots and measured the percentage of total lead released by a buffered glycine
    extraction. The total soil Pb denominator was measured by aqua regia digestion.
    Figure 1 gives means ± SE across the fall 1997 and 1998 collections, 0.5 and 1.5
    years after treatment.
  snapshot_sha256: 36aedcadc6b4385cddac7bb0293012b1decc414d8707d62c734f744a57dd0e42
  accessed_at: '2026-12-16T13:31:12.109215Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://semspub.epa.gov/work/07/40168749.pdf#page=5
  locator: Original Figure 1, two extractant pH values and field-sample Results, p.
    526
  summary: At extractant pH 1.5, 73% of the total soil lead was extracted from control
    samples and 55% from the phosphoric-acid amendment samples. The reported fractions
    are means for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of
    total soil lead was extracted from control samples and 26% from the phosphoric-acid
    amendment samples. These are the two-year pooled means in Fig. 1; the selected
    fields and dates match the pH 1.5 comparison.
  snapshot_sha256: 0ec14d0c951c2a3da5f9c34d1859c2ef4b985c60412aa1af5d4ae2303bf7650d
  accessed_at: '2026-12-16T13:31:12.109215Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://semspub.epa.gov/work/07/40168749.pdf#page=6
  locator: Table 4 field-amended, in vitro rows and Discussion p. 527
  summary: One vacant urban lot supplied four field blocks. The treatment comparison
    includes the field protocol's pH adjustment. The two extraction pH values refer
    to laboratory solutions. The fractions describe operationally extractable lead
    and give no mass balance for field Pb loss. Results p. 526 and Table 4 p. 527
    give slightly different rounded relative reductions (65% and 66%) at pH 2.2; Figure
    1 and the text support the reported fractions of total lead.
  snapshot_sha256: 27fd7e0d9fe55d68a1917b3bcb0b22adfad7d6b19ef456f15d4220e1908fe9fe
  accessed_at: '2026-12-16T13:31:12.109215Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/joplin-field-soil-phosphate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/joplin-field-soil-phosphate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/joplin-field-soil-phosphate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Two pH-specific lead extraction outcomes following field amendment
  outcome: supported
  summary: At extractant pH 1.5, 73% of the total soil lead was extracted from control
    samples and 55% from the phosphoric-acid amendment samples. The reported fractions
    are means for the two fall collections in Fig. 1. At extractant pH 2.2, 77% of
    total soil lead was extracted from control samples and 26% from the phosphoric-acid
    amendment samples. These are the two-year pooled means in Fig. 1; the selected
    fields and dates match the pH 1.5 comparison.
  target_ids:
  - ENVO:00002116
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: joplin-field-soil-phosphate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The contaminated soil record lacks a field comparison of lead extractability
    following amendment
  description: The existing nutrient-amended hydrocarbon and Bushehr crude-oil graphs
    concern independent petroleum experiments. Neither reports a controlled field
    comparison of lead release from smelter-contaminated soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002116
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched field comparison of lead fractions released from phosphate-amended
    and control soil at the two reported extraction pH values.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify four field blocks, timing of treatment and collection, lime co-treatment,
    assay pH and the total Pb denominator.
  - Retain both previous graphs and histories and the source hierarchy, and run the
    controlled projection, canary, schema and evidence checks.
  target_ids:
  - ENVO:00002116
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- One vacant urban lot supplied four field blocks. The treatment comparison includes
  the field protocol's pH adjustment. The two extraction pH values refer to laboratory
  solutions. The fractions describe operationally extractable lead and give no mass
  balance for field Pb loss. Results p. 526 and Table 4 p. 527 give slightly different
  rounded relative reductions (65% and 66%) at pH 2.2; Figure 1 and the text support
  the reported fractions of total lead.
- The generic contaminated soil owner has three GOLD path attestations and one PREGO
  attestation. Brown et al. studied soil contaminated by smelter emissions on a vacant
  lot in Joplin, Missouri. This independently sampled field site meets the ENVO definition.
  The article does not classify its soil texture or connect the lot to any contributing
  archive sample.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T132108Z-bushehr-coastal-contaminated-soil
  relationship: The controlled field study adds lead extractability to the two previous
    hydrocarbon-related experiments.
```
