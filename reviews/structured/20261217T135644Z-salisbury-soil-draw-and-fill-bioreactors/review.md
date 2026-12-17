# Slurry pH and hydrocarbon removal in draw-and-fill reactors treating Salisbury soil

- Review: 20261217T135644Z-salisbury-soil-draw-and-fill-bioreactors
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:55:10.387012Z
- Finished UTC: 2026-12-17T13:56:44.357429Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two reactors treating the same contaminated soil differed in slurry pH and removal of measured hydrocarbons. Separate tests of reactor slurry linked a larger ammonium nitrate amendment to a lower pH.

## Scope And Provenance

Former manufactured-gas-plant soil from Salisbury, North Carolina, in two laboratory reactors and secondary slurry assays.

Selection: Periodic withdrawal and replacement of soil slurry identify the study vessels as semi-continuous reactors. Their aeration characterizes this experiment. GOLD’s independent generic path records three nodes without direct organism counts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.32c2a98ae8 | data/habitats/engineered/semi_continuous.yaml | generated | semi-continuous bioreactor |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.32c2a98ae8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.32c2a98ae8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.32c2a98ae8 | The native validation passed. |

## Scientific And Domain Assessments

### Slurry pH and quantified hydrocarbons in paired draw-and-fill reactors

evidence: supported. Targets: habitatmech:GOLD.32c2a98ae8.

Salisbury gasworks soil was studied in two draw-and-fill reactors with the same 35-day effective residence time. One exchanged one fifth of its slurry weekly and the other exchanged four fifths every four weeks. The weekly-exchange reactor averaged pH 7.0 and the four-week-exchange reactor averaged pH 6.4 during semi-continuous operation. The corresponding startup values had been 7.4 and 7.2. Compared with feed soil, the weekly and four-week reactors removed an average 76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively. The chemical comparison pooled aliquots across three effluent sampling dates and two feed sampling dates. In separate batch assays of the reactor slurries, increasing the ammonium nitrate amendment lowered pH relative to the lower amendment. The batch comparison helped test one possible explanation for the pH difference between the original reactors.

## Findings

### F1: Salisbury soil reactors provide chemical measurements under two exchange schedules

minor / open / confirmed; issue key: salisbury-soil-draw-and-fill-bioreactors.

Salisbury gasworks soil was studied in two draw-and-fill reactors with the same 35-day effective residence time. One exchanged one fifth of its slurry weekly and the other exchanged four fifths every four weeks. The weekly-exchange reactor averaged pH 7.0 and the four-week-exchange reactor averaged pH 6.4 during semi-continuous operation. The corresponding startup values had been 7.4 and 7.2. Compared with feed soil, the weekly and four-week reactors removed an average 76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively. The chemical comparison pooled aliquots across three effluent sampling dates and two feed sampling dates. In separate batch assays of the reactor slurries, increasing the ammonium nitrate amendment lowered pH relative to the lower amendment. The batch comparison helped test one possible explanation for the pH difference between the original reactors.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Salisbury draw-and-fill comparison with the sampling units and separate nitrogen-amendment assay.

- Confirm the exchange fraction, interval and shared effective residence time in the original design.
- Check the measured pH and hydrocarbon results in Figures 1–3 and their sampling units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/semi_continuous.yaml; Native identity and source attestation | supports | Periodic withdrawal and replacement of soil slurry identify the study vessels as semi-continuous reactors. Their aeration characterizes this experiment. GOLD’s independent generic path records three nodes without direct organism counts. |
| E2 | https://doi.org/10.1007/s10532-011-9463-3; Materials and methods, Soil and Bioreactors | supports | Salisbury gasworks soil was studied in two draw-and-fill reactors with the same 35-day effective residence time. One exchanged one fifth of its slurry weekly and the other exchanged four fifths every four weeks. |
| E3 | https://doi.org/10.1007/s10532-011-9463-3; Results, Figure 1 | supports | The weekly-exchange reactor averaged pH 7.0 and the four-week-exchange reactor averaged pH 6.4 during semi-continuous operation. The corresponding startup values had been 7.4 and 7.2. |
| E4 | https://doi.org/10.1007/s10532-011-9463-3; Results, PAH concentrations and Figure 3 caption | supports | Compared with feed soil, the weekly and four-week reactors removed an average 76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively. The chemical comparison pooled aliquots across three effluent sampling dates and two feed sampling dates. |
| E5 | https://doi.org/10.1007/s10532-011-9463-3; Results, Figure 2 and discussion of slurry pH | supports | In separate batch assays of the reactor slurries, increasing the ammonium nitrate amendment lowered pH relative to the lower amendment. The batch comparison helped test one possible explanation for the pH difference between the original reactors. |

## Limits And Additional Notes

- Each schedule was applied to one vessel. The triplicate soil aliquots and repeated sampling dates characterize within-vessel chemistry.
- The exchange schedule changed both the interval and the fraction replaced. The authors could not identify an effect of pH on hydrocarbon removal from these data.
- Removal is relative to quantified hydrocarbons in feed soil. The study did not establish a carbon mineralization balance from these concentration measurements.
- The study provides an example of the operating mode. GOLD’s anaerobic and digestate descendants have their own attestations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T135644Z-salisbury-soil-draw-and-fill-bioreactors
kind: record
repository: CultureBotAI/HabitatMech
title: Slurry pH and hydrocarbon removal in draw-and-fill reactors treating Salisbury
  soil
started_at: '2026-12-17T13:55:10.387012Z'
finished_at: '2026-12-17T13:56:44.357429Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the GOLD operating-mode path, effluent and feed samples
    and the separate batch experiment in the primary study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two reactors treating the same contaminated soil differed in slurry pH and
  removal of measured hydrocarbons. Separate tests of reactor slurry linked a larger
  ammonium nitrate amendment to a lower pH.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/semi_continuous.yaml
    sha256: da3e38b35e9c695475a6a53feeb0cdcac98058b30859bf0f3857006e1ddf12af
    role: target
  - path: reviews/structured/20261011T155118Z-semi_continuous/review.yaml
    sha256: 68579c7b9ce35d6b6317af7f31782a1f367b82d18ba72f9550660c5a4c283a32
    role: context
targets:
- target_id: habitatmech:GOLD.32c2a98ae8
  label: semi-continuous bioreactor
  path: data/habitats/engineered/semi_continuous.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/semi_continuous.yaml
    role: Authoritative study graph
scope:
  description: Former manufactured-gas-plant soil from Salisbury, North Carolina,
    in two laboratory reactors and secondary slurry assays.
  selection: Periodic withdrawal and replacement of soil slurry identify the study
    vessels as semi-continuous reactors. Their aeration characterizes this experiment.
    GOLD’s independent generic path records three nodes without direct organism counts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.32c2a98ae8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/semi_continuous.yaml
  locator: Native identity and source attestation
  summary: Periodic withdrawal and replacement of soil slurry identify the study vessels
    as semi-continuous reactors. Their aeration characterizes this experiment. GOLD’s
    independent generic path records three nodes without direct organism counts.
  snapshot_sha256: da3e38b35e9c695475a6a53feeb0cdcac98058b30859bf0f3857006e1ddf12af
  accessed_at: '2026-12-17T13:56:44.357429Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10532-011-9463-3
  locator: Materials and methods, Soil and Bioreactors
  summary: Salisbury gasworks soil was studied in two draw-and-fill reactors with
    the same 35-day effective residence time. One exchanged one fifth of its slurry
    weekly and the other exchanged four fifths every four weeks.
  snapshot_sha256: 00d401e095678c9903bcb20334e42fd4e3992b1fe52c9fceb39296abb2eaa5f5
  accessed_at: '2026-12-17T13:56:44.357429Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10532-011-9463-3
  locator: Results, Figure 1
  summary: The weekly-exchange reactor averaged pH 7.0 and the four-week-exchange
    reactor averaged pH 6.4 during semi-continuous operation. The corresponding startup
    values had been 7.4 and 7.2.
  snapshot_sha256: 00d401e095678c9903bcb20334e42fd4e3992b1fe52c9fceb39296abb2eaa5f5
  accessed_at: '2026-12-17T13:56:44.357429Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10532-011-9463-3
  locator: Results, PAH concentrations and Figure 3 caption
  summary: Compared with feed soil, the weekly and four-week reactors removed an average
    76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively.
    The chemical comparison pooled aliquots across three effluent sampling dates and
    two feed sampling dates.
  snapshot_sha256: 00d401e095678c9903bcb20334e42fd4e3992b1fe52c9fceb39296abb2eaa5f5
  accessed_at: '2026-12-17T13:56:44.357429Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10532-011-9463-3
  locator: Results, Figure 2 and discussion of slurry pH
  summary: In separate batch assays of the reactor slurries, increasing the ammonium
    nitrate amendment lowered pH relative to the lower amendment. The batch comparison
    helped test one possible explanation for the pH difference between the original
    reactors.
  snapshot_sha256: 00d401e095678c9903bcb20334e42fd4e3992b1fe52c9fceb39296abb2eaa5f5
  accessed_at: '2026-12-17T13:56:44.357429Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/semi_continuous.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/salisbury-soil-draw-and-fill-bioreactors/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/salisbury-soil-draw-and-fill-bioreactors/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/salisbury-soil-draw-and-fill-bioreactors/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Slurry pH and quantified hydrocarbons in paired draw-and-fill reactors
  outcome: supported
  summary: Salisbury gasworks soil was studied in two draw-and-fill reactors with
    the same 35-day effective residence time. One exchanged one fifth of its slurry
    weekly and the other exchanged four fifths every four weeks. The weekly-exchange
    reactor averaged pH 7.0 and the four-week-exchange reactor averaged pH 6.4 during
    semi-continuous operation. The corresponding startup values had been 7.4 and 7.2.
    Compared with feed soil, the weekly and four-week reactors removed an average
    76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively.
    The chemical comparison pooled aliquots across three effluent sampling dates and
    two feed sampling dates. In separate batch assays of the reactor slurries, increasing
    the ammonium nitrate amendment lowered pH relative to the lower amendment. The
    batch comparison helped test one possible explanation for the pH difference between
    the original reactors.
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: salisbury-soil-draw-and-fill-bioreactors
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Salisbury soil reactors provide chemical measurements under two exchange
    schedules
  description: Salisbury gasworks soil was studied in two draw-and-fill reactors with
    the same 35-day effective residence time. One exchanged one fifth of its slurry
    weekly and the other exchanged four fifths every four weeks. The weekly-exchange
    reactor averaged pH 7.0 and the four-week-exchange reactor averaged pH 6.4 during
    semi-continuous operation. The corresponding startup values had been 7.4 and 7.2.
    Compared with feed soil, the weekly and four-week reactors removed an average
    76% and 67% of the total quantified polycyclic aromatic hydrocarbons, respectively.
    The chemical comparison pooled aliquots across three effluent sampling dates and
    two feed sampling dates. In separate batch assays of the reactor slurries, increasing
    the ammonium nitrate amendment lowered pH relative to the lower amendment. The
    batch comparison helped test one possible explanation for the pH difference between
    the original reactors.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/semi_continuous.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Salisbury draw-and-fill comparison with the sampling units
    and separate nitrogen-amendment assay.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the exchange fraction, interval and shared effective residence time in
    the original design.
  - Check the measured pH and hydrocarbon results in Figures 1–3 and their sampling
    units.
  target_ids:
  - habitatmech:GOLD.32c2a98ae8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/semi_continuous.yaml
    role: Authoritative study graph
limitations:
- Each schedule was applied to one vessel. The triplicate soil aliquots and repeated
  sampling dates characterize within-vessel chemistry.
- The exchange schedule changed both the interval and the fraction replaced. The authors
  could not identify an effect of pH on hydrocarbon removal from these data.
- Removal is relative to quantified hydrocarbons in feed soil. The study did not establish
  a carbon mineralization balance from these concentration measurements.
- The study provides an example of the operating mode. GOLD’s anaerobic and digestate
  descendants have their own attestations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T155118Z-semi_continuous
  relationship: follows_up
```
