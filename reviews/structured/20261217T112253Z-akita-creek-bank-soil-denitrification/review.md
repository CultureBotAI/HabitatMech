# Thiosulfate, nitrogen transformations and bacterial community composition in Akita creek bank soil

- Review: 20261217T112253Z-akita-creek-bank-soil-denitrification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:20:11.333293Z
- Finished UTC: 2026-12-17T11:22:53.663186Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In subsoil from an Akita headwater bank, added thiosulfate increased estimated nitrate consumption and peak nitrous oxide accumulation. The sequence share assigned to sulfur-oxidizing bacteria rose early and declined later in the added-thiosulfate treatment.

## Scope And Provenance

Long-term comparison in subsoil from the right creek bank, with matched dissolved nitrate supply and contrasting thiosulfate addition.

Selection: The native GOLD Creek soil record counts one organism and is defined as soil on a creek bank. Hayakawa and colleagues sampled the exposed walls of a headwater channel draining into Lake Hachiro in Akita, Japan.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base deea61bf7a2f81294affcafe8962ca147676e1bc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.59cb2c0cce | data/habitats/terrestrial/creek.yaml | generated | creek bank soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |

## Scientific And Domain Assessments

### Sulfur addition and nitrogen transformations in Akita creek bank soil

evidence: supported. Targets: habitatmech:GOLD.59cb2c0cce.

In April 2016, the researchers sampled fine sandy and silty subsoil 1.7–2.0 m below ground in the exposed right bank of a headwater stream. The sampled I2 layer lay about 15 cm inside the bank face. Three vessels per treatment held subsoil from the same I2 layer. Nitrate-amended soil received either added thiosulfate or nitrate alone. The investigators measured solution and headspace chemistry repeatedly over 40 days. In the nitrate-only and added-thiosulfate treatments, respectively, dissolved nitrate was 6.59 ± 1.7 and 1.94 ± 3.0 mg nitrate-N/L on day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day 40 (means ± SD). Nitrite and nitric oxide accumulated before nitrous oxide peaked on day 26 at 337 and 743 ppmv. Table 2 gives estimated nitrate consumption of 0.049 and 0.15 mmol per bottle in days 1–14, with distinct Bonferroni groups (P &lt; 0.05). Taken together with sulfate production, these changes support a contribution from sulfur-coupled denitrification. In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted for about 0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added thiosulfate on day 10. At day 30 the corresponding shares were about 0.6% and 0.1%. For two constituent groups the overall tests were significant, but adjustment for multiple comparisons identified no significant individual pairs.

## Findings

### F1: An Akita creek bank experiment linked sulfur availability with nitrogen transformations and community composition

minor / open / confirmed; issue key: akita-creek-bank-soil-denitrification.

In April 2016, the researchers sampled fine sandy and silty subsoil 1.7–2.0 m below ground in the exposed right bank of a headwater stream. The sampled I2 layer lay about 15 cm inside the bank face. Three vessels per treatment held subsoil from the same I2 layer. Nitrate-amended soil received either added thiosulfate or nitrate alone. The investigators measured solution and headspace chemistry repeatedly over 40 days. In the nitrate-only and added-thiosulfate treatments, respectively, dissolved nitrate was 6.59 ± 1.7 and 1.94 ± 3.0 mg nitrate-N/L on day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day 40 (means ± SD). Nitrite and nitric oxide accumulated before nitrous oxide peaked on day 26 at 337 and 743 ppmv. Table 2 gives estimated nitrate consumption of 0.049 and 0.15 mmol per bottle in days 1–14, with distinct Bonferroni groups (P &lt; 0.05). Taken together with sulfate production, these changes support a contribution from sulfur-coupled denitrification. In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted for about 0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added thiosulfate on day 10. At day 30 the corresponding shares were about 0.6% and 0.1%. For two constituent groups the overall tests were significant, but adjustment for multiple comparisons identified no significant individual pairs.

## Recommended Actions And Acceptance Checks

### ACT1

Add the I2 creek bank subsoil experiment with its measured nitrogen chemistry and bacterial community response.

- Verify the selected field layer, vessel replication, nitrogen units and time-specific results against the original study.
- Compare the upper-panel sequence abundances at the matched dates and distinguish the observational evidence for denitrification from measured product concentrations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creek.yaml; Native identity and source attestation | supports | The native GOLD Creek soil record counts one organism and is defined as soil on a creek bank. Hayakawa and colleagues sampled the exposed walls of a headwater channel draining into Lake Hachiro in Akita, Japan. |
| E2 | https://doi.org/10.3389/fenvs.2021.664488; Study site, soil collection and Figure 2 | supports | In April 2016, the researchers sampled fine sandy and silty subsoil 1.7–2.0 m below ground in the exposed right bank of a headwater stream. The sampled I2 layer lay about 15 cm inside the bank face. |
| E3 | https://doi.org/10.3389/fenvs.2021.664488; Long-term incubation experiment, Figure 3 and Table 2 | supports | Three vessels per treatment held subsoil from the same I2 layer. Nitrate-amended soil received either added thiosulfate or nitrate alone. The investigators measured solution and headspace chemistry repeatedly over 40 days. In the nitrate-only and added-thiosulfate treatments, respectively, dissolved nitrate was 6.59 ± 1.7 and 1.94 ± 3.0 mg nitrate-N/L on day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day 40 (means ± SD). Nitrite and nitric oxide accumulated before nitrous oxide peaked on day 26 at 337 and 743 ppmv. Table 2 gives estimated nitrate consumption of 0.049 and 0.15 mmol per bottle in days 1–14, with distinct Bonferroni groups (P &lt; 0.05). Taken together with sulfate production, these changes support a contribution from sulfur-coupled denitrification. |
| E4 | https://doi.org/10.3389/fenvs.2021.664488; Figure 8 upper panel, day-10 and day-30 I2 samples | supports | In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted for about 0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added thiosulfate on day 10. At day 30 the corresponding shares were about 0.6% and 0.1%. For two constituent groups the overall tests were significant, but adjustment for multiple comparisons identified no significant individual pairs. |

## Limits And Additional Notes

- The three vessels in each condition subsampled one bank layer. The other bank and its five-day experiment contributed no replicates to this comparison. No in situ creek nitrogen removal or catchment export was measured.
- Nitrate consumption was estimated from the solution chemistry while accounting for earlier sample withdrawals. The reported unit in Table 2 is mmol per bottle. Headspace nitrous oxide is a concentration. The study did not measure dinitrogen production, identify the contribution of each electron donor or isolate a rate for an individual population.
- Figure 8 reports relative sequence abundances. Its two panels use different denominators. The community comparisons here use the upper panel, whose denominator is the prokaryotic sequence pool. The 3.3% in the Results is the combined share of two groups on day 10.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T112253Z-akita-creek-bank-soil-denitrification
kind: record
repository: CultureBotAI/HabitatMech
title: Thiosulfate, nitrogen transformations and bacterial community composition in
  Akita creek bank soil
started_at: '2026-12-17T11:20:11.333293Z'
finished_at: '2026-12-17T11:22:53.663186Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the sampled layer, matched treatments, vessel
    replication, day-specific chemistry and estimated nitrate consumption. The community
    comparison was separately checked against both panels of the original figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In subsoil from an Akita headwater bank, added thiosulfate increased estimated
  nitrate consumption and peak nitrous oxide accumulation. The sequence share assigned
  to sulfur-oxidizing bacteria rose early and declined later in the added-thiosulfate
  treatment.
source:
  git_revision: deea61bf7a2f81294affcafe8962ca147676e1bc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creek.yaml
    sha256: a68af3a4a7bd1c1f6339becc9a39e0321ecbae9b2e1dc89c00ab195b701b9dad
    role: target
  - path: reviews/structured/20261216T102027Z-plum-island-creek-bank-soil-strength/review.yaml
    sha256: 09c9ce1cf595116df863011402107877bd66e633aee23f3b7b298ffa59cb9f6c
    role: context
targets:
- target_id: habitatmech:GOLD.59cb2c0cce
  label: creek bank soil
  path: data/habitats/terrestrial/creek.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
scope:
  description: Long-term comparison in subsoil from the right creek bank, with matched
    dissolved nitrate supply and contrasting thiosulfate addition.
  selection: The native GOLD Creek soil record counts one organism and is defined
    as soil on a creek bank. Hayakawa and colleagues sampled the exposed walls of
    a headwater channel draining into Lake Hachiro in Akita, Japan.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.59cb2c0cce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creek.yaml
  locator: Native identity and source attestation
  summary: The native GOLD Creek soil record counts one organism and is defined as
    soil on a creek bank. Hayakawa and colleagues sampled the exposed walls of a headwater
    channel draining into Lake Hachiro in Akita, Japan.
  snapshot_sha256: a68af3a4a7bd1c1f6339becc9a39e0321ecbae9b2e1dc89c00ab195b701b9dad
  accessed_at: '2026-12-17T11:22:53.663186Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.664488
  locator: Study site, soil collection and Figure 2
  summary: In April 2016, the researchers sampled fine sandy and silty subsoil 1.7–2.0
    m below ground in the exposed right bank of a headwater stream. The sampled I2
    layer lay about 15 cm inside the bank face.
  snapshot_sha256: 286e29c5c22b7265cf59f57d3b97f1d340487c87f2ea4c46380c35fe46884510
  accessed_at: '2026-12-17T11:22:53.663186Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.664488
  locator: Long-term incubation experiment, Figure 3 and Table 2
  summary: Three vessels per treatment held subsoil from the same I2 layer. Nitrate-amended
    soil received either added thiosulfate or nitrate alone. The investigators measured
    solution and headspace chemistry repeatedly over 40 days. In the nitrate-only
    and added-thiosulfate treatments, respectively, dissolved nitrate was 6.59 ± 1.7
    and 1.94 ± 3.0 mg nitrate-N/L on day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day
    40 (means ± SD). Nitrite and nitric oxide accumulated before nitrous oxide peaked
    on day 26 at 337 and 743 ppmv. Table 2 gives estimated nitrate consumption of
    0.049 and 0.15 mmol per bottle in days 1–14, with distinct Bonferroni groups (P
    < 0.05). Taken together with sulfate production, these changes support a contribution
    from sulfur-coupled denitrification.
  snapshot_sha256: 286e29c5c22b7265cf59f57d3b97f1d340487c87f2ea4c46380c35fe46884510
  accessed_at: '2026-12-17T11:22:53.663186Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.664488
  locator: Figure 8 upper panel, day-10 and day-30 I2 samples
  summary: In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted
    for about 0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added
    thiosulfate on day 10. At day 30 the corresponding shares were about 0.6% and
    0.1%. For two constituent groups the overall tests were significant, but adjustment
    for multiple comparisons identified no significant individual pairs.
  snapshot_sha256: 01e240c598c20aba8ea6ce8118dced49a913c20ed6fde7d5c05dd69733797487
  accessed_at: '2026-12-17T11:22:53.663186Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creek.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/akita-creek-bank-soil-denitrification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/akita-creek-bank-soil-denitrification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/akita-creek-bank-soil-denitrification/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Sulfur addition and nitrogen transformations in Akita creek bank soil
  outcome: supported
  summary: In April 2016, the researchers sampled fine sandy and silty subsoil 1.7–2.0
    m below ground in the exposed right bank of a headwater stream. The sampled I2
    layer lay about 15 cm inside the bank face. Three vessels per treatment held subsoil
    from the same I2 layer. Nitrate-amended soil received either added thiosulfate
    or nitrate alone. The investigators measured solution and headspace chemistry
    repeatedly over 40 days. In the nitrate-only and added-thiosulfate treatments,
    respectively, dissolved nitrate was 6.59 ± 1.7 and 1.94 ± 3.0 mg nitrate-N/L on
    day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day 40 (means ± SD). Nitrite and nitric
    oxide accumulated before nitrous oxide peaked on day 26 at 337 and 743 ppmv. Table
    2 gives estimated nitrate consumption of 0.049 and 0.15 mmol per bottle in days
    1–14, with distinct Bonferroni groups (P < 0.05). Taken together with sulfate
    production, these changes support a contribution from sulfur-coupled denitrification.
    In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted for about
    0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added thiosulfate
    on day 10. At day 30 the corresponding shares were about 0.6% and 0.1%. For two
    constituent groups the overall tests were significant, but adjustment for multiple
    comparisons identified no significant individual pairs.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: akita-creek-bank-soil-denitrification
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An Akita creek bank experiment linked sulfur availability with nitrogen transformations
    and community composition
  description: In April 2016, the researchers sampled fine sandy and silty subsoil
    1.7–2.0 m below ground in the exposed right bank of a headwater stream. The sampled
    I2 layer lay about 15 cm inside the bank face. Three vessels per treatment held
    subsoil from the same I2 layer. Nitrate-amended soil received either added thiosulfate
    or nitrate alone. The investigators measured solution and headspace chemistry
    repeatedly over 40 days. In the nitrate-only and added-thiosulfate treatments,
    respectively, dissolved nitrate was 6.59 ± 1.7 and 1.94 ± 3.0 mg nitrate-N/L on
    day 14, and 1.13 ± 0.73 and 0.22 ± 0.20 on day 40 (means ± SD). Nitrite and nitric
    oxide accumulated before nitrous oxide peaked on day 26 at 337 and 743 ppmv. Table
    2 gives estimated nitrate consumption of 0.049 and 0.15 mmol per bottle in days
    1–14, with distinct Bonferroni groups (P < 0.05). Taken together with sulfate
    production, these changes support a contribution from sulfur-coupled denitrification.
    In Figure 8, sequences assigned to sulfur-oxidizing bacteria accounted for about
    0.1% of prokaryotic sequences with nitrate alone versus 3.4% with added thiosulfate
    on day 10. At day 30 the corresponding shares were about 0.6% and 0.1%. For two
    constituent groups the overall tests were significant, but adjustment for multiple
    comparisons identified no significant individual pairs.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the I2 creek bank subsoil experiment with its measured nitrogen
    chemistry and bacterial community response.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the selected field layer, vessel replication, nitrogen units and time-specific
    results against the original study.
  - Compare the upper-panel sequence abundances at the matched dates and distinguish
    the observational evidence for denitrification from measured product concentrations.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
limitations:
- The three vessels in each condition subsampled one bank layer. The other bank and
  its five-day experiment contributed no replicates to this comparison. No in situ
  creek nitrogen removal or catchment export was measured.
- Nitrate consumption was estimated from the solution chemistry while accounting for
  earlier sample withdrawals. The reported unit in Table 2 is mmol per bottle. Headspace
  nitrous oxide is a concentration. The study did not measure dinitrogen production,
  identify the contribution of each electron donor or isolate a rate for an individual
  population.
- Figure 8 reports relative sequence abundances. Its two panels use different denominators.
  The community comparisons here use the upper panel, whose denominator is the prokaryotic
  sequence pool. The 3.3% in the Results is the combined share of two groups on day
  10.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T102027Z-plum-island-creek-bank-soil-strength
  relationship: follows_up
```
