# Wheat and nitrate-derived dinitrogen in Broadbalk arable soils

- Review: 20261219T021406Z-broadbalk-arable-soil-nitrate-and-denitrification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:11:56.218551Z
- Finished UTC: 2026-12-19T02:14:06.817481Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Wheat increased dinitrogen recovery from labelled nitrate in soil from the Broadbalk high-nitrogen plot. The low-nitrogen and manure plot soils had no significant planted-versus-bare difference.

## Scope And Provenance

Denitrification products recovered in a controlled planted-versus-bare experiment on topsoil from three continuous-wheat treatments at Rothamsted, England.

Selection: ENVO:00005742 denotes arable soil. The experiment used topsoil from cultivated Broadbalk wheat plots. The original GOLD attestation does not specify this field site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base db3b4624c227cb87c42999dcf6bb0a7c2228237d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005742 | The native validation passed. |
| overlay | passed | True | ENVO:00005742 | The native validation passed. |
| strict | passed | True | ENVO:00005742 | The native validation passed. |

## Scientific And Domain Assessments

### Wheat and nitrate-derived dinitrogen in Broadbalk arable soils

evidence: supported. Targets: ENVO:00005742.

Clark and colleagues moved the upper 20 cm of soil from three Broadbalk wheat plots into a randomized glasshouse experiment. At each field plot, ten cores from each of three subareas formed three composites. Planted and bare pots received labelled nitrate or water. The isotope measurements below compare the nitrate-treated pots during four days in closed chambers. Figure 4d reports dinitrogen nitrogen recovered after adding labelled nitrate. For soil from the plot receiving 288 kg N/ha annually (N6), the four-day mean was approximately 190 ng N/g dry soil without wheat and 1,130 ng N/g with wheat. The bars have distinct Tukey groups, a and c (P = 0.05 criterion). In the farmyard-manure plot soil the corresponding bare and planted means were both about 180 ng N/g dry soil, both in group a. The zero-nitrogen plot gave approximately 290 and 550 ng N/g, with overlapping groups ab and bc. Neither within-soil comparison met the figure’s significance criterion. In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell from about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups b and a to these means. The denominator is the sum of nitrous oxide nitrogen and dinitrogen nitrogen in the nitrate-treated chambers.

## Findings

### F1: Nitrate-derived dinitrogen in soil from the Broadbalk wheat plots is missing from the arable-soil graph set

minor / open / confirmed; issue key: broadbalk-arable-soil-nitrate-and-denitrification.

Clark and colleagues moved the upper 20 cm of soil from three Broadbalk wheat plots into a randomized glasshouse experiment. At each field plot, ten cores from each of three subareas formed three composites. Planted and bare pots received labelled nitrate or water. The isotope measurements below compare the nitrate-treated pots during four days in closed chambers. Figure 4d reports dinitrogen nitrogen recovered after adding labelled nitrate. For soil from the plot receiving 288 kg N/ha annually (N6), the four-day mean was approximately 190 ng N/g dry soil without wheat and 1,130 ng N/g with wheat. The bars have distinct Tukey groups, a and c (P = 0.05 criterion). In the farmyard-manure plot soil the corresponding bare and planted means were both about 180 ng N/g dry soil, both in group a. The zero-nitrogen plot gave approximately 290 and 550 ng N/g, with overlapping groups ab and bc. Neither within-soil comparison met the figure’s significance criterion. In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell from about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups b and a to these means. The denominator is the sum of nitrous oxide nitrogen and dinitrogen nitrogen in the nitrate-treated chambers.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured denitrification products for the three Broadbalk arable soil origins and their planted-versus-bare comparisons.

- Reproduce the direction and approximate size of the comparisons from the publisher’s figure.
- Retain the earlier six graphs and their underlying source decisions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; Native identity and source attestation | supports | ENVO:00005742 denotes arable soil. The experiment used topsoil from cultivated Broadbalk wheat plots. The original GOLD attestation does not specify this field site. |
| E2 | https://doi.org/10.1038/s41598-020-72679-z; Methods, Broadbalk sampling and glasshouse experiment. Figure 4 caption. | supports | Clark and colleagues moved the upper 20 cm of soil from three Broadbalk wheat plots into a randomized glasshouse experiment. At each field plot, ten cores from each of three subareas formed three composites. Planted and bare pots received labelled nitrate or water. The isotope measurements below compare the nitrate-treated pots during four days in closed chambers. |
| E3 | https://doi.org/10.1038/s41598-020-72679-z; Figure 4d, nitrate-treated bare and planted N6 pots. Results, gas measurements. | supports | Figure 4d reports dinitrogen nitrogen recovered after adding labelled nitrate. For soil from the plot receiving 288 kg N/ha annually (N6), the four-day mean was approximately 190 ng N/g dry soil without wheat and 1,130 ng N/g with wheat. The bars have distinct Tukey groups, a and c (P = 0.05 criterion). |
| E4 | https://doi.org/10.1038/s41598-020-72679-z; Figure 4d, N0 and FYM soils. Tukey letters above the bare and wheat bars. | supports | In the farmyard-manure plot soil the corresponding bare and planted means were both about 180 ng N/g dry soil, both in group a. The zero-nitrogen plot gave approximately 290 and 550 ng N/g, with overlapping groups ab and bc. Neither within-soil comparison met the figure’s significance criterion. |
| E5 | https://doi.org/10.1038/s41598-020-72679-z; Figure 4e, bare and planted N6 pots. Results, fraction of total gaseous nitrogen. | supports | In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell from about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups b and a to these means. The denominator is the sum of nitrous oxide nitrogen and dinitrogen nitrogen in the nitrate-treated chambers. |

## Limits And Additional Notes

- The three subareas per long-term field treatment are within-plot replicates. Differences among historical fertilizer plots also reflect site differences.
- The isotope measurements quantify nitrogen recovered in sealed pots during the four-day assay. They do not establish a field flux, identify a responsible microbial taxon or isolate a root-exudate mechanism.
- Plotted values are approximate. Woodland soil is outside the arable record. The published means pooled across all four field soils include the woodland samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T021406Z-broadbalk-arable-soil-nitrate-and-denitrification
kind: record
repository: CultureBotAI/HabitatMech
title: Wheat and nitrate-derived dinitrogen in Broadbalk arable soils
started_at: '2026-12-19T02:11:56.218551Z'
finished_at: '2026-12-19T02:14:06.817481Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods and results and inspected Figure 4d–e
    against the caption, dry-soil denominator, Tukey groups, replicate structure and
    arable habitat definition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Wheat increased dinitrogen recovery from labelled nitrate in soil from the
  Broadbalk high-nitrogen plot. The low-nitrogen and manure plot soils had no significant
  planted-versus-bare difference.
source:
  git_revision: db3b4624c227cb87c42999dcf6bb0a7c2228237d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: 8a740a5b0f344d2a017bf9f3f56149cdecd8841aa0585c78322d9e5402d6485c
    role: target
  - path: reviews/structured/20261218T235941Z-maize-root-cortex-and-compacted-field-soil/review.yaml
    sha256: cc30c7f36feeedac9bc027d33356dac32a14d8c5f3831e0cd5eedbb0e6823b81
    role: context
targets:
- target_id: ENVO:00005742
  label: arable soil
  path: data/habitats/terrestrial/arable_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
scope:
  description: Denitrification products recovered in a controlled planted-versus-bare
    experiment on topsoil from three continuous-wheat treatments at Rothamsted, England.
  selection: ENVO:00005742 denotes arable soil. The experiment used topsoil from cultivated
    Broadbalk wheat plots. The original GOLD attestation does not specify this field
    site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: Native identity and source attestation
  summary: ENVO:00005742 denotes arable soil. The experiment used topsoil from cultivated
    Broadbalk wheat plots. The original GOLD attestation does not specify this field
    site.
  snapshot_sha256: 8a740a5b0f344d2a017bf9f3f56149cdecd8841aa0585c78322d9e5402d6485c
  accessed_at: '2026-12-19T02:14:06.817481Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-72679-z
  locator: Methods, Broadbalk sampling and glasshouse experiment. Figure 4 caption.
  summary: Clark and colleagues moved the upper 20 cm of soil from three Broadbalk
    wheat plots into a randomized glasshouse experiment. At each field plot, ten cores
    from each of three subareas formed three composites. Planted and bare pots received
    labelled nitrate or water. The isotope measurements below compare the nitrate-treated
    pots during four days in closed chambers.
  snapshot_sha256: 19db0cc49a649e2e817248be36e4c8d1927686f5c247e7c1754d91a675c2317a
  accessed_at: '2026-12-19T02:14:06.817481Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-72679-z
  locator: Figure 4d, nitrate-treated bare and planted N6 pots. Results, gas measurements.
  summary: Figure 4d reports dinitrogen nitrogen recovered after adding labelled nitrate.
    For soil from the plot receiving 288 kg N/ha annually (N6), the four-day mean
    was approximately 190 ng N/g dry soil without wheat and 1,130 ng N/g with wheat.
    The bars have distinct Tukey groups, a and c (P = 0.05 criterion).
  snapshot_sha256: 19db0cc49a649e2e817248be36e4c8d1927686f5c247e7c1754d91a675c2317a
  accessed_at: '2026-12-19T02:14:06.817481Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-72679-z
  locator: Figure 4d, N0 and FYM soils. Tukey letters above the bare and wheat bars.
  summary: In the farmyard-manure plot soil the corresponding bare and planted means
    were both about 180 ng N/g dry soil, both in group a. The zero-nitrogen plot gave
    approximately 290 and 550 ng N/g, with overlapping groups ab and bc. Neither within-soil
    comparison met the figure’s significance criterion.
  snapshot_sha256: 19db0cc49a649e2e817248be36e4c8d1927686f5c247e7c1754d91a675c2317a
  accessed_at: '2026-12-19T02:14:06.817481Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-72679-z
  locator: Figure 4e, bare and planted N6 pots. Results, fraction of total gaseous
    nitrogen.
  summary: In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell
    from about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups
    b and a to these means. The denominator is the sum of nitrous oxide nitrogen and
    dinitrogen nitrogen in the nitrate-treated chambers.
  snapshot_sha256: 19db0cc49a649e2e817248be36e4c8d1927686f5c247e7c1754d91a675c2317a
  accessed_at: '2026-12-19T02:14:06.817481Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/broadbalk-arable-soil-nitrate-and-denitrification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/broadbalk-arable-soil-nitrate-and-denitrification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/broadbalk-arable-soil-nitrate-and-denitrification/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Wheat and nitrate-derived dinitrogen in Broadbalk arable soils
  outcome: supported
  summary: Clark and colleagues moved the upper 20 cm of soil from three Broadbalk
    wheat plots into a randomized glasshouse experiment. At each field plot, ten cores
    from each of three subareas formed three composites. Planted and bare pots received
    labelled nitrate or water. The isotope measurements below compare the nitrate-treated
    pots during four days in closed chambers. Figure 4d reports dinitrogen nitrogen
    recovered after adding labelled nitrate. For soil from the plot receiving 288
    kg N/ha annually (N6), the four-day mean was approximately 190 ng N/g dry soil
    without wheat and 1,130 ng N/g with wheat. The bars have distinct Tukey groups,
    a and c (P = 0.05 criterion). In the farmyard-manure plot soil the corresponding
    bare and planted means were both about 180 ng N/g dry soil, both in group a. The
    zero-nitrogen plot gave approximately 290 and 550 ng N/g, with overlapping groups
    ab and bc. Neither within-soil comparison met the figure’s significance criterion.
    In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell from
    about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups b
    and a to these means. The denominator is the sum of nitrous oxide nitrogen and
    dinitrogen nitrogen in the nitrate-treated chambers.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: broadbalk-arable-soil-nitrate-and-denitrification
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Nitrate-derived dinitrogen in soil from the Broadbalk wheat plots is missing
    from the arable-soil graph set
  description: Clark and colleagues moved the upper 20 cm of soil from three Broadbalk
    wheat plots into a randomized glasshouse experiment. At each field plot, ten cores
    from each of three subareas formed three composites. Planted and bare pots received
    labelled nitrate or water. The isotope measurements below compare the nitrate-treated
    pots during four days in closed chambers. Figure 4d reports dinitrogen nitrogen
    recovered after adding labelled nitrate. For soil from the plot receiving 288
    kg N/ha annually (N6), the four-day mean was approximately 190 ng N/g dry soil
    without wheat and 1,130 ng N/g with wheat. The bars have distinct Tukey groups,
    a and c (P = 0.05 criterion). In the farmyard-manure plot soil the corresponding
    bare and planted means were both about 180 ng N/g dry soil, both in group a. The
    zero-nitrogen plot gave approximately 290 and 550 ng N/g, with overlapping groups
    ab and bc. Neither within-soil comparison met the figure’s significance criterion.
    In N6 soil the mean nitrous oxide share of measured gaseous nitrogen fell from
    about 3.5% without wheat to about 0.9% with wheat. Figure 4e assigns groups b
    and a to these means. The denominator is the sum of nitrous oxide nitrogen and
    dinitrogen nitrogen in the nitrate-treated chambers.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured denitrification products for the three Broadbalk arable
    soil origins and their planted-versus-bare comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Reproduce the direction and approximate size of the comparisons from the publisher’s
    figure.
  - Retain the earlier six graphs and their underlying source decisions.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- The three subareas per long-term field treatment are within-plot replicates. Differences
  among historical fertilizer plots also reflect site differences.
- The isotope measurements quantify nitrogen recovered in sealed pots during the four-day
  assay. They do not establish a field flux, identify a responsible microbial taxon
  or isolate a root-exudate mechanism.
- Plotted values are approximate. Woodland soil is outside the arable record. The
  published means pooled across all four field soils include the woodland samples.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T235941Z-maize-root-cortex-and-compacted-field-soil
  relationship: The preceding review concerns traffic and soil compaction. An earlier
    graph measures Broadbalk topsoil carbon and nitrogen. This experiment measures
    gaseous nitrogen products.
```
