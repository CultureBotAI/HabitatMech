# Moss-associated microbial diversity along a field warming gradient at Marcell

- Review: 20261219T045335Z-marcell-peat-moss-community-and-whole-ecosystem-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:52:17.066888Z
- Finished UTC: 2026-12-19T04:53:35.937868Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial diversity of living moss declined with warming in both years. A 2016 test detected no significant relationship with diazotroph marker abundance. A separate 2017 isotope assay measured decreased nitrogen incorporation by the moss-associated assemblage.

## Scope And Provenance

Living Sphagnum shoots in the S1 bog at the Marcell Experimental Forest in Minnesota, sampled in June 2016 and 2017.

Selection: GOLD identifies a living peat moss habitat. Investigators collected green stem segments from hollows dominated by Sphagnum fallax and acknowledged difficulty distinguishing it from S. angustifolium.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base afbe674ba42c9307cd520a1973d42e91213cc864.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f57b82cab | data/habitats/host_associated/peat_moss.yaml | generated | peat moss-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |

## Scientific And Domain Assessments

### Moss-associated microbial diversity along a field warming gradient at Marcell

evidence: supported. Targets: habitatmech:GOLD.7f57b82cab.

Investigators sampled living green shoot segments from hollows dominated by Sphagnum fallax. The other locally occurring species, S. angustifolium, could be difficult to distinguish in the field. The experiment used five warming levels. Researchers sampled ten plots in June 2016 and five ambient-CO₂ plots in June 2017, then averaged individual measurements within plots. Figure 2 reports Pearson r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P = 0.0099) in 2017 for overall microbial diversity. These comparisons use ten and five plot means, respectively. The 2016 quantitative marker assay detected no significant change in diazotroph abundance across the warming gradient (r = −0.45, P = 0.188). In 2017 nitrogen isotope incorporation was approximately 50% lower in the three warmer treatments than in the two cooler treatments. The five treatment means gave r = −0.93 and P = 0.02. The measurement applies to the moss-associated assemblage. At ambient temperature in 2016 the study detected no significant enclosure effect on SSU rRNA alpha diversity (P = 0.51).

## Findings

### F1: The peat_moss record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: marcell-peat-moss-community-and-whole-ecosystem-warming.

Investigators sampled living green shoot segments from hollows dominated by Sphagnum fallax. The other locally occurring species, S. angustifolium, could be difficult to distinguish in the field. The experiment used five warming levels. Researchers sampled ten plots in June 2016 and five ambient-CO₂ plots in June 2017, then averaged individual measurements within plots. Figure 2 reports Pearson r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P = 0.0099) in 2017 for overall microbial diversity. These comparisons use ten and five plot means, respectively. The 2016 quantitative marker assay detected no significant change in diazotroph abundance across the warming gradient (r = −0.45, P = 0.188). In 2017 nitrogen isotope incorporation was approximately 50% lower in the three warmer treatments than in the two cooler treatments. The five treatment means gave r = −0.93 and P = 0.02. The measurement applies to the moss-associated assemblage. At ambient temperature in 2016 the study detected no significant enclosure effect on SSU rRNA alpha diversity (P = 0.51).

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Carrell et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/peat_moss.yaml; Native identity and source attestation | supports | GOLD identifies a living peat moss habitat. Investigators collected green stem segments from hollows dominated by Sphagnum fallax and acknowledged difficulty distinguishing it from S. angustifolium. |
| E2 | https://doi.org/10.1111/gcb.14715; Methods §§2.1–2.2, site and plant collection. | supports | Investigators sampled living green shoot segments from hollows dominated by Sphagnum fallax. The other locally occurring species, S. angustifolium, could be difficult to distinguish in the field. |
| E3 | https://doi.org/10.1111/gcb.14715; Methods §§2.1–2.2 and Table 1, plot design. | supports | The experiment used five warming levels. Researchers sampled ten plots in June 2016 and five ambient-CO₂ plots in June 2017, then averaged individual measurements within plots. |
| E4 | https://doi.org/10.1111/gcb.14715; Figure 2a,b, overall SSU rRNA Shannon diversity. | supports | Figure 2 reports Pearson r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P = 0.0099) in 2017 for overall microbial diversity. These comparisons use ten and five plot means, respectively. |
| E5 | https://doi.org/10.1111/gcb.14715; Results §3.2 and Figure S4, 2016 abundance. | supports | The 2016 quantitative marker assay detected no significant change in diazotroph abundance across the warming gradient (r = −0.45, P = 0.188). |
| E6 | https://doi.org/10.1111/gcb.14715; Results §3.2 and Figure 4a, 2017 isotope measurements. | supports | In 2017 nitrogen isotope incorporation was approximately 50% lower in the three warmer treatments than in the two cooler treatments. The five treatment means gave r = −0.93 and P = 0.02. The measurement applies to the moss-associated assemblage. |
| E7 | https://doi.org/10.1111/gcb.14715; Results §3.3 and Figure S7, ambient-temperature comparison. | supports | At ambient temperature in 2016 the study detected no significant enclosure effect on SSU rRNA alpha diversity (P = 0.51). |

## Limits And Additional Notes

- The investigators averaged observations within plots. The 2017 series used one ambient-CO₂ plot per temperature level.
- Relative diversity, marker abundance and measured isotope incorporation are distinct endpoints. The isotope assay did not resolve individual taxa.
- Figure 2 gives exact P values for overall diversity. Its 2016 value differs from the significance annotation in Table 1. Methods and the table footnote also identify different sensor heights.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T045335Z-marcell-peat-moss-community-and-whole-ecosystem-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Moss-associated microbial diversity along a field warming gradient at Marcell
started_at: '2026-12-19T04:52:17.066888Z'
finished_at: '2026-12-19T04:53:35.937868Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Checked the living
    shoot identity, June plot counts, original figure, Table 1, and the enclosure
    control.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial diversity of living moss declined with warming in both years. A
  2016 test detected no significant relationship with diazotroph marker abundance.
  A separate 2017 isotope assay measured decreased nitrogen incorporation by the moss-associated
  assemblage.
source:
  git_revision: afbe674ba42c9307cd520a1973d42e91213cc864
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/peat_moss.yaml
    sha256: 4d1aa65fede7bed79953f1670b45146b4f57e3da97963e6c25f7df043c0f45c6
    role: target
  - path: reviews/structured/20261216T155243Z-peat-moss-capitulum-drawdown/review.yaml
    sha256: 18299e8ffa55eb3e2cb0eb129c4abd14cda11d54f93a42f2e1b4348a25a4fe2c
    role: context
targets:
- target_id: habitatmech:GOLD.7f57b82cab
  label: peat moss-associated environment
  path: data/habitats/host_associated/peat_moss.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
scope:
  description: Living Sphagnum shoots in the S1 bog at the Marcell Experimental Forest
    in Minnesota, sampled in June 2016 and 2017.
  selection: GOLD identifies a living peat moss habitat. Investigators collected green
    stem segments from hollows dominated by Sphagnum fallax and acknowledged difficulty
    distinguishing it from S. angustifolium.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f57b82cab
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/peat_moss.yaml
  locator: Native identity and source attestation
  summary: GOLD identifies a living peat moss habitat. Investigators collected green
    stem segments from hollows dominated by Sphagnum fallax and acknowledged difficulty
    distinguishing it from S. angustifolium.
  snapshot_sha256: 4d1aa65fede7bed79953f1670b45146b4f57e3da97963e6c25f7df043c0f45c6
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Methods §§2.1–2.2, site and plant collection.
  summary: Investigators sampled living green shoot segments from hollows dominated
    by Sphagnum fallax. The other locally occurring species, S. angustifolium, could
    be difficult to distinguish in the field.
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Methods §§2.1–2.2 and Table 1, plot design.
  summary: The experiment used five warming levels. Researchers sampled ten plots
    in June 2016 and five ambient-CO₂ plots in June 2017, then averaged individual
    measurements within plots.
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Figure 2a,b, overall SSU rRNA Shannon diversity.
  summary: Figure 2 reports Pearson r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P
    = 0.0099) in 2017 for overall microbial diversity. These comparisons use ten and
    five plot means, respectively.
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Results §3.2 and Figure S4, 2016 abundance.
  summary: The 2016 quantitative marker assay detected no significant change in diazotroph
    abundance across the warming gradient (r = −0.45, P = 0.188).
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Results §3.2 and Figure 4a, 2017 isotope measurements.
  summary: In 2017 nitrogen isotope incorporation was approximately 50% lower in the
    three warmer treatments than in the two cooler treatments. The five treatment
    means gave r = −0.93 and P = 0.02. The measurement applies to the moss-associated
    assemblage.
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.14715
  locator: Results §3.3 and Figure S7, ambient-temperature comparison.
  summary: At ambient temperature in 2016 the study detected no significant enclosure
    effect on SSU rRNA alpha diversity (P = 0.51).
  snapshot_sha256: a20411aa50ce340aa92c9f5c3acf1998f14199d0faa8d3c68a7f9187d017a412
  accessed_at: '2026-12-19T04:53:35.937868Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/peat_moss.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/marcell-peat-moss-community-and-whole-ecosystem-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/marcell-peat-moss-community-and-whole-ecosystem-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/marcell-peat-moss-community-and-whole-ecosystem-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Moss-associated microbial diversity along a field warming gradient at Marcell
  outcome: supported
  summary: Investigators sampled living green shoot segments from hollows dominated
    by Sphagnum fallax. The other locally occurring species, S. angustifolium, could
    be difficult to distinguish in the field. The experiment used five warming levels.
    Researchers sampled ten plots in June 2016 and five ambient-CO₂ plots in June
    2017, then averaged individual measurements within plots. Figure 2 reports Pearson
    r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P = 0.0099) in 2017 for overall
    microbial diversity. These comparisons use ten and five plot means, respectively.
    The 2016 quantitative marker assay detected no significant change in diazotroph
    abundance across the warming gradient (r = −0.45, P = 0.188). In 2017 nitrogen
    isotope incorporation was approximately 50% lower in the three warmer treatments
    than in the two cooler treatments. The five treatment means gave r = −0.93 and
    P = 0.02. The measurement applies to the moss-associated assemblage. At ambient
    temperature in 2016 the study detected no significant enclosure effect on SSU
    rRNA alpha diversity (P = 0.51).
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: marcell-peat-moss-community-and-whole-ecosystem-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The peat_moss record lacks a microbial measurement from this field comparison
  description: Investigators sampled living green shoot segments from hollows dominated
    by Sphagnum fallax. The other locally occurring species, S. angustifolium, could
    be difficult to distinguish in the field. The experiment used five warming levels.
    Researchers sampled ten plots in June 2016 and five ambient-CO₂ plots in June
    2017, then averaged individual measurements within plots. Figure 2 reports Pearson
    r = −0.68 (P = 0.0311) in 2016 and r = −0.96 (P = 0.0099) in 2017 for overall
    microbial diversity. These comparisons use ten and five plot means, respectively.
    The 2016 quantitative marker assay detected no significant change in diazotroph
    abundance across the warming gradient (r = −0.45, P = 0.188). In 2017 nitrogen
    isotope incorporation was approximately 50% lower in the three warmer treatments
    than in the two cooler treatments. The five treatment means gave r = −0.93 and
    P = 0.02. The measurement applies to the moss-associated assemblage. At ambient
    temperature in 2016 the study detected no significant enclosure effect on SSU
    rRNA alpha diversity (P = 0.51).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Carrell et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
limitations:
- The investigators averaged observations within plots. The 2017 series used one ambient-CO₂
  plot per temperature level.
- Relative diversity, marker abundance and measured isotope incorporation are distinct
  endpoints. The isotope assay did not resolve individual taxa.
- Figure 2 gives exact P values for overall diversity. Its 2016 value differs from
  the significance annotation in Table 1. Methods and the table footnote also identify
  different sensor heights.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T155243Z-peat-moss-capitulum-drawdown
  relationship: The prior studies examined Finnish isotope incorporation across light
    treatments and capitulum water retention. The Minnesota experiment compared shoot
    microbiomes among warmed field plots.
```
