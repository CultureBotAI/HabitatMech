# Water-column suspended solids and turbidity in an Ocean Springs shrimp-raceway trial

- Review: 20261217T003913Z-mississippi-shrimp-raceway-suspended-solids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:38:05.245630Z
- Finished UTC: 2026-12-17T00:39:13.126339Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Raceway water averaged 196.8 ± 15.3 mg/L total suspended solids with the larger, higher-flow chamber and 313.0 ± 17.0 mg/L with the smaller, lower-flow chamber. The repeated-measures test gave P = 0.003. Mean turbidity within the raceways was 43.8 ± 2.8 NTU with the larger, higher-flow chamber and 105.6 ± 9.9 NTU with the smaller, lower-flow chamber. The repeated-measures test gave P = 0.001.

## Scope And Provenance

Ray, Dillon and Lotz compared water samples from greenhouse-covered shrimp raceways at the Thad Cochran Marine Aquaculture Center in Ocean Springs, Mississippi.

Selection: The two GOLD node IDs for the crustacean aquaculture raceway path carry no organism or study assignments. The experiment used individual lined shrimp raceways at one Mississippi facility. Water was sampled inside each raceway. The separately classified raceway-floor sediment was not sampled.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a904b6974e | data/habitats/engineered/crustaceans_raceway.yaml | generated | crustacean aquaculture raceway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a904b6974e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a904b6974e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a904b6974e | The native validation passed. |

## Scientific And Domain Assessments

### Settling-chamber configurations and raceway water quality

evidence: supported. Targets: habitatmech:GOLD.a904b6974e.

The researchers randomly assigned eight 50-m³ raceways to two external settling-chamber configurations for a 13-week trial. Four raceways received each treatment. A leak required greater water exchange in one raceway assigned to the larger chamber. Its removal from the analysis left three raceways with larger chambers and four with smaller chambers. The investigators collected water weekly about 4 cm below the surface near the pump intake in each raceway. Repeated samples describe variation within the same raceways. The reported uncertainties are standard errors of the mean. Chamber size and flow changed together. Both arms contained shrimp. The treatment means summarize the trial, and the week-two measurements showed the reverse ordering. Samples of water returning from each external chamber formed a separate comparison. The study did not measure deposition on the raceway floor.

## Findings

### F1: The crustacean aquaculture raceway lacks a graph of measured suspended material within the facility

minor / open / confirmed; issue key: mississippi-shrimp-raceway-suspended-solids.

Ray, Dillon and Lotz compared water samples from greenhouse-covered shrimp raceways at the Thad Cochran Marine Aquaculture Center in Ocean Springs, Mississippi. The raceway and its bed sediment have separate GOLD source records.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured suspended solids and turbidity responses of the raceway water to the two settling-chamber configurations.

- Preserve the GOLD records, source notes, earlier review and history.
- Report three and four analyzed raceways following one exclusion and distinguish them from the repeated samples.
- Record overall raceway water means, SEMs and repeated-measures tests, keeping chamber effluent and bed sediment distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD crustacean raceway path, nodes 8015 and 8018 | supports | The two GOLD node IDs for the crustacean aquaculture raceway path carry no organism or study assignments. The experiment used individual lined shrimp raceways at one Mississippi facility. Water was sampled inside each raceway. The separately classified raceway-floor sediment was not sampled. |
| E2 | reviews/structured/20261011T082523Z-crustaceans_raceway/review.yaml; October review of the built habitat and related contexts | supports | The two GOLD node IDs for the crustacean aquaculture raceway path carry no organism or study assignments. The experiment used individual lined shrimp raceways at one Mississippi facility. Water was sampled inside each raceway. The separately classified raceway-floor sediment was not sampled. |
| E3 | https://doi.org/10.1016/j.aquaeng.2011.09.001; Ray, Dillon and Lotz, Aquacultural Engineering 45, 127–136 | supports | Publisher identity for the experiment comparing two groups of shrimp raceways. |
| E4 | https://www.globalseafood.org/advocate/study-lower-biofloc-concentration-may-improve-shrimp-production/; Ray and Lotz, 2012, Study setup and Table 1 | supports | The low-solids treatment used a 1,700-L settling chamber with a higher flow from the raceway. The high-solids treatment used a 760-L chamber with a lower flow. The authors temporarily reduced flow in both arms when the lines clogged. Raceway water averaged 196.8 ± 15.3 mg/L total suspended solids with the larger, higher-flow chamber and 313.0 ± 17.0 mg/L with the smaller, lower-flow chamber. The repeated-measures test gave P = 0.003. Mean turbidity within the raceways was 43.8 ± 2.8 NTU with the larger, higher-flow chamber and 105.6 ± 9.9 NTU with the smaller, lower-flow chamber. The repeated-measures test gave P = 0.001. |
| E5 | https://aquila.usm.edu/dissertations/472/; Ray 2012 dissertation, chapter II pp. 13–31, Figure 3 and Table 3 | supports | The researchers randomly assigned eight 50-m³ raceways to two external settling-chamber configurations for a 13-week trial. Four raceways received each treatment. A leak required greater water exchange in one raceway assigned to the larger chamber. Its removal from the analysis left three raceways with larger chambers and four with smaller chambers. The investigators collected water weekly about 4 cm below the surface near the pump intake in each raceway. Repeated samples describe variation within the same raceways. The reported uncertainties are standard errors of the mean. Chamber size and flow changed together. Both arms contained shrimp. The treatment means summarize the trial, and the week-two measurements showed the reverse ordering. Samples of water returning from each external chamber formed a separate comparison. The study did not measure deposition on the raceway floor. |

## Limits And Additional Notes

- Chamber size and flow changed together. Both arms contained shrimp. The treatment means summarize the trial, and the week-two measurements showed the reverse ordering. Samples of water returning from each external chamber formed a separate comparison. The study did not measure deposition on the raceway floor.
- The two GOLD node IDs for the crustacean aquaculture raceway path carry no organism or study assignments. The experiment used individual lined shrimp raceways at one Mississippi facility. Water was sampled inside each raceway. The separately classified raceway-floor sediment was not sampled.
- The historical decision and definition notes pair PMID 32457724 with DOI 10.3389/fmicb.2020.00892. The PMID identifies a laboratory study of cannabigerol (DOI 10.3389/fmicb.2020.00858). The DOI identifies an in-vitro study of a dietary emulsifier (PMID 32499766). The GOLD path and the independent field experiment support the facility type.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T003913Z-mississippi-shrimp-raceway-suspended-solids
kind: record
repository: CultureBotAI/HabitatMech
title: Water-column suspended solids and turbidity in an Ocean Springs shrimp-raceway
  trial
started_at: '2026-12-17T00:38:05.245630Z'
finished_at: '2026-12-17T00:39:13.126339Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field experiment against the authors’ published
    Table 1 and the original dissertation chapter. A second reader verified the raceway
    and outlet columns, the leaking raceway exclusion, both repeated-measures tests
    and the weekly sampling schedule.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Raceway water averaged 196.8 ± 15.3 mg/L total suspended solids with the
  larger, higher-flow chamber and 313.0 ± 17.0 mg/L with the smaller, lower-flow chamber.
  The repeated-measures test gave P = 0.003. Mean turbidity within the raceways was
  43.8 ± 2.8 NTU with the larger, higher-flow chamber and 105.6 ± 9.9 NTU with the
  smaller, lower-flow chamber. The repeated-measures test gave P = 0.001.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/crustaceans_raceway.yaml
    sha256: f327a0c8fdd1ef8474b14d660358aeb7b427212c78c5b4ae445bc754b2e6403f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261011T082523Z-crustaceans_raceway/review.yaml
    sha256: b0aaa81985ea1c157508e30478c8c2f945349dd5b67bc374b5f5602b4dac7c47
    role: context
targets:
- target_id: habitatmech:GOLD.a904b6974e
  label: crustacean aquaculture raceway
  path: data/habitats/engineered/crustaceans_raceway.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crustaceans_raceway.yaml
    role: Authoritative study graph
scope:
  description: Ray, Dillon and Lotz compared water samples from greenhouse-covered
    shrimp raceways at the Thad Cochran Marine Aquaculture Center in Ocean Springs,
    Mississippi.
  selection: The two GOLD node IDs for the crustacean aquaculture raceway path carry
    no organism or study assignments. The experiment used individual lined shrimp
    raceways at one Mississippi facility. Water was sampled inside each raceway. The
    separately classified raceway-floor sediment was not sampled.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a904b6974e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD crustacean raceway path, nodes 8015 and 8018
  summary: The two GOLD node IDs for the crustacean aquaculture raceway path carry
    no organism or study assignments. The experiment used individual lined shrimp
    raceways at one Mississippi facility. Water was sampled inside each raceway. The
    separately classified raceway-floor sediment was not sampled.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T00:39:13.126339Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261011T082523Z-crustaceans_raceway/review.yaml
  locator: October review of the built habitat and related contexts
  summary: The two GOLD node IDs for the crustacean aquaculture raceway path carry
    no organism or study assignments. The experiment used individual lined shrimp
    raceways at one Mississippi facility. Water was sampled inside each raceway. The
    separately classified raceway-floor sediment was not sampled.
  snapshot_sha256: b0aaa81985ea1c157508e30478c8c2f945349dd5b67bc374b5f5602b4dac7c47
  accessed_at: '2026-12-17T00:39:13.126339Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.aquaeng.2011.09.001
  locator: Ray, Dillon and Lotz, Aquacultural Engineering 45, 127–136
  summary: Publisher identity for the experiment comparing two groups of shrimp raceways.
  snapshot_sha256: 422e2c98975a14e44bef609188d6865f66190b34cd628b525460f3fa9e9e078c
  accessed_at: '2026-12-17T00:39:13.126339Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.globalseafood.org/advocate/study-lower-biofloc-concentration-may-improve-shrimp-production/
  locator: Ray and Lotz, 2012, Study setup and Table 1
  summary: The low-solids treatment used a 1,700-L settling chamber with a higher
    flow from the raceway. The high-solids treatment used a 760-L chamber with a lower
    flow. The authors temporarily reduced flow in both arms when the lines clogged.
    Raceway water averaged 196.8 ± 15.3 mg/L total suspended solids with the larger,
    higher-flow chamber and 313.0 ± 17.0 mg/L with the smaller, lower-flow chamber.
    The repeated-measures test gave P = 0.003. Mean turbidity within the raceways
    was 43.8 ± 2.8 NTU with the larger, higher-flow chamber and 105.6 ± 9.9 NTU with
    the smaller, lower-flow chamber. The repeated-measures test gave P = 0.001.
  snapshot_sha256: 2155ea62abfa84dcfb4a52972b8ec2b1ce4b66c967e143c5d602f435cee2f4a9
  accessed_at: '2026-12-17T00:39:13.126339Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://aquila.usm.edu/dissertations/472/
  locator: Ray 2012 dissertation, chapter II pp. 13–31, Figure 3 and Table 3
  summary: The researchers randomly assigned eight 50-m³ raceways to two external
    settling-chamber configurations for a 13-week trial. Four raceways received each
    treatment. A leak required greater water exchange in one raceway assigned to the
    larger chamber. Its removal from the analysis left three raceways with larger
    chambers and four with smaller chambers. The investigators collected water weekly
    about 4 cm below the surface near the pump intake in each raceway. Repeated samples
    describe variation within the same raceways. The reported uncertainties are standard
    errors of the mean. Chamber size and flow changed together. Both arms contained
    shrimp. The treatment means summarize the trial, and the week-two measurements
    showed the reverse ordering. Samples of water returning from each external chamber
    formed a separate comparison. The study did not measure deposition on the raceway
    floor.
  snapshot_sha256: 414b93102d3b958aecdf60e15c27a0b43a388899f9cce01735d4bb22e2379296
  accessed_at: '2026-12-17T00:39:13.126339Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/crustaceans_raceway.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a904b6974e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mississippi-shrimp-raceway-suspended-solids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a904b6974e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mississippi-shrimp-raceway-suspended-solids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/mississippi-shrimp-raceway-suspended-solids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a904b6974e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Settling-chamber configurations and raceway water quality
  outcome: supported
  summary: The researchers randomly assigned eight 50-m³ raceways to two external
    settling-chamber configurations for a 13-week trial. Four raceways received each
    treatment. A leak required greater water exchange in one raceway assigned to the
    larger chamber. Its removal from the analysis left three raceways with larger
    chambers and four with smaller chambers. The investigators collected water weekly
    about 4 cm below the surface near the pump intake in each raceway. Repeated samples
    describe variation within the same raceways. The reported uncertainties are standard
    errors of the mean. Chamber size and flow changed together. Both arms contained
    shrimp. The treatment means summarize the trial, and the week-two measurements
    showed the reverse ordering. Samples of water returning from each external chamber
    formed a separate comparison. The study did not measure deposition on the raceway
    floor.
  target_ids:
  - habitatmech:GOLD.a904b6974e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mississippi-shrimp-raceway-suspended-solids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The crustacean aquaculture raceway lacks a graph of measured suspended material
    within the facility
  description: Ray, Dillon and Lotz compared water samples from greenhouse-covered
    shrimp raceways at the Thad Cochran Marine Aquaculture Center in Ocean Springs,
    Mississippi. The raceway and its bed sediment have separate GOLD source records.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.a904b6974e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crustaceans_raceway.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured suspended solids and turbidity responses of the raceway
    water to the two settling-chamber configurations.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the GOLD records, source notes, earlier review and history.
  - Report three and four analyzed raceways following one exclusion and distinguish
    them from the repeated samples.
  - Record overall raceway water means, SEMs and repeated-measures tests, keeping
    chamber effluent and bed sediment distinct.
  target_ids:
  - habitatmech:GOLD.a904b6974e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crustaceans_raceway.yaml
    role: Authoritative study graph
limitations:
- Chamber size and flow changed together. Both arms contained shrimp. The treatment
  means summarize the trial, and the week-two measurements showed the reverse ordering.
  Samples of water returning from each external chamber formed a separate comparison.
  The study did not measure deposition on the raceway floor.
- The two GOLD node IDs for the crustacean aquaculture raceway path carry no organism
  or study assignments. The experiment used individual lined shrimp raceways at one
  Mississippi facility. Water was sampled inside each raceway. The separately classified
  raceway-floor sediment was not sampled.
- The historical decision and definition notes pair PMID 32457724 with DOI 10.3389/fmicb.2020.00892.
  The PMID identifies a laboratory study of cannabigerol (DOI 10.3389/fmicb.2020.00858).
  The DOI identifies an in-vitro study of a dietary emulsifier (PMID 32499766). The
  GOLD path and the independent field experiment support the facility type.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T082523Z-crustaceans_raceway
  relationship: follows_up
```
