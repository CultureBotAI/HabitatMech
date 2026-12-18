# Release of stored methane after soil disturbance in two Swiss glacier forefields

- Review: 20261218T212704Z-griessfirn-damma-forefield-soil-disturbance-and-methane-release
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:25:13.383097Z
- Finished UTC: 2026-12-18T21:27:04.292588Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Disturbing the same cores released methane from both glacier forefields. Subsequent acidification produced a much larger increase in the Griessfirn samples, while air blanks showed little change.

## Scope And Provenance

Soil-air methane and cumulative methane released in laboratory treatments of calcareous and siliceous forefield cores.

Selection: Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent three locations in each of two forefields. The design therefore has one forefield per bedrock type.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f8a79c9a8f83f532ce7696a12693c4601d5a271d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa0932d6fe | data/habitats/terrestrial/glacier_forefield.yaml | generated | glacier forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |

## Scientific And Domain Assessments

### Soil disturbance and directly measured methane release

evidence: supported. Targets: habitatmech:GOLD.fa0932d6fe.

Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace methane at both sites. At Griessfirn A, B and C the approximate cumulative means after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step had little further effect at Damma, with final means near 0.14, 0.08 and 0.15 µg per vial. Air blanks showed little change. The figure includes the initial air mass in the stacked total and gives uncertainty for the total. This sequence supports disturbance-induced release of stored methane without identifying a particular host mineral. Fig. 3 and Results 3.3. Location means for cumulative methane released per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to 0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g, respectively. The largest releases at Griessfirn B and C occurred at about 30–40 cm. The authors found no consistent depth pattern across all locations or correspondence with bulk-density class. These gas amounts use dry soil mass as the denominator.

## Findings

### F1: The soil record lacks a controlled measurement of methane released from forefield cores

minor / open / confirmed; issue key: griessfirn-damma-forefield-soil-disturbance-and-methane-release.

Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace methane at both sites. At Griessfirn A, B and C the approximate cumulative means after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step had little further effect at Damma, with final means near 0.14, 0.08 and 0.15 µg per vial. Air blanks showed little change. The figure includes the initial air mass in the stacked total and gives uncertainty for the total. This sequence supports disturbance-induced release of stored methane without identifying a particular host mineral. Fig. 3 and Results 3.3. Location means for cumulative methane released per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to 0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g, respectively. The largest releases at Griessfirn B and C occurred at about 30–40 cm. The authors found no consistent depth pattern across all locations or correspondence with bulk-density class. These gas amounts use dry soil mass as the denominator.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field gas transient and separately measured methane release in paired soil core treatments.

- Verify the two field materials, the number of profiles and the number of cores.
- Read the cumulative successive-treatment bars together with the air blanks.
- Check the per-vial and dry-mass-normalized endpoints and the measurement of soil-air concentration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier_forefield.yaml; Native identity and source attestation | supports | Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent three locations in each of two forefields. The design therefore has one forefield per bedrock type. |
| E2 | https://doi.org/10.5194/bg-11-613-2014; pp. 614–615, site materials and spatial sampling | supports | Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent three locations in each of two forefields. The design therefore has one forefield per bedrock type. |
| E3 | https://doi.org/10.5194/bg-11-613-2014; Fig. 1, 60-cm inset and paired gas-sampling methods | supports | Fig. 1 and Results 3.1–3.2. With preinstalled gas samplers, July and September profiles had below-atmospheric methane at both forefields. At Griessfirn A, successive samples after rod insertion at 60 cm depth fell from approximately 130 µL CH₄/L at minute 1 to 35 µL/L at minute 7. The preinstalled sampler at approximately that depth gave about 1–1.5 µL/L. Damma showed no comparable large transient. The instrument comparison measured gas concentration in sampled soil air. It did not measure a field production or emission rate. |
| E4 | https://doi.org/10.5194/bg-11-613-2014; p. 615 and Fig. 2, repeated core and blank measurements | supports | Methods 2.3 and Fig. 2. The authors followed the same individual soil cores from initial measurement in the laboratory through water addition with sonication and then acidification. Griessfirn supplied 30 cores at each of three locations; Damma supplied 26, 24 and 26. Five air-only and five air-plus-acetylene vials underwent the same sequence without soil. The original field zero was estimated from enclosed air; the initial laboratory determination includes release during transport and storage. |
| E5 | https://doi.org/10.5194/bg-11-613-2014; Fig. 2, cumulative gas in each vial after physical and chemical disturbance | supports | Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace methane at both sites. At Griessfirn A, B and C the approximate cumulative means after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step had little further effect at Damma, with final means near 0.14, 0.08 and 0.15 µg per vial. Air blanks showed little change. The figure includes the initial air mass in the stacked total and gives uncertainty for the total. This sequence supports disturbance-induced release of stored methane without identifying a particular host mineral. |
| E6 | https://doi.org/10.5194/bg-11-613-2014; Fig. 3 and pp. 617–618, individual cores and dry-mass-normalized amounts | supports | Fig. 3 and Results 3.3. Location means for cumulative methane released per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to 0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g, respectively. The largest releases at Griessfirn B and C occurred at about 30–40 cm. The authors found no consistent depth pattern across all locations or correspondence with bulk-density class. These gas amounts use dry soil mass as the denominator. |

## Limits And Additional Notes

- Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent three locations in each of two forefields. The design therefore has one forefield per bedrock type.
- Fig. 1 and Results 3.1–3.2. With preinstalled gas samplers, July and September profiles had below-atmospheric methane at both forefields. At Griessfirn A, successive samples after rod insertion at 60 cm depth fell from approximately 130 µL CH₄/L at minute 1 to 35 µL/L at minute 7. The preinstalled sampler at approximately that depth gave about 1–1.5 µL/L. Damma showed no comparable large transient. The instrument comparison measured gas concentration in sampled soil air. It did not measure a field production or emission rate.
- The gas source, original formation pathway and host particle composition remain unresolved. The field profiles do not establish a steady emission flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T212704Z-griessfirn-damma-forefield-soil-disturbance-and-methane-release
kind: record
repository: CultureBotAI/HabitatMech
title: Release of stored methane after soil disturbance in two Swiss glacier forefields
started_at: '2026-12-18T21:25:13.383097Z'
finished_at: '2026-12-18T21:27:04.292588Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published field comparisons and the paired core and
    blank measurements. Checked graphical endpoints on the per-vial and per-dry-mass
    scales and compared them with the published ranges.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Disturbing the same cores released methane from both glacier forefields.
  Subsequent acidification produced a much larger increase in the Griessfirn samples,
  while air blanks showed little change.
source:
  git_revision: f8a79c9a8f83f532ce7696a12693c4601d5a271d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier_forefield.yaml
    sha256: 144e98fef2b9df0e5ecc02dae92e480973de927b73c18c835fcde2e8cf124d1d
    role: target
  - path: reviews/structured/20261217T220106Z-alpine-glacier-forefield-soil-nitrogen-retention/review.yaml
    sha256: fbaf525af14d9d83d163a905cb5b308beb8080a6d9c4f4706494729f9d43fe4a
    role: context
targets:
- target_id: habitatmech:GOLD.fa0932d6fe
  label: glacier forefield soil
  path: data/habitats/terrestrial/glacier_forefield.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
scope:
  description: Soil-air methane and cumulative methane released in laboratory treatments
    of calcareous and siliceous forefield cores.
  selection: Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich
    soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent
    rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied
    three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent
    three locations in each of two forefields. The design therefore has one forefield
    per bedrock type.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa0932d6fe
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier_forefield.yaml
  locator: Native identity and source attestation
  summary: Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich
    soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent
    rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied
    three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent
    three locations in each of two forefields. The design therefore has one forefield
    per bedrock type.
  snapshot_sha256: 144e98fef2b9df0e5ecc02dae92e480973de927b73c18c835fcde2e8cf124d1d
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-11-613-2014
  locator: pp. 614–615, site materials and spatial sampling
  summary: Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich
    soil from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent
    rock was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied
    three profiles (A, B and C) in ground exposed by ice retreat. The profiles represent
    three locations in each of two forefields. The design therefore has one forefield
    per bedrock type.
  snapshot_sha256: e4ad136644ffbac792bb2503e6d7ab50e4db4153a6144b79683e006f23099044
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-11-613-2014
  locator: Fig. 1, 60-cm inset and paired gas-sampling methods
  summary: Fig. 1 and Results 3.1–3.2. With preinstalled gas samplers, July and September
    profiles had below-atmospheric methane at both forefields. At Griessfirn A, successive
    samples after rod insertion at 60 cm depth fell from approximately 130 µL CH₄/L
    at minute 1 to 35 µL/L at minute 7. The preinstalled sampler at approximately
    that depth gave about 1–1.5 µL/L. Damma showed no comparable large transient.
    The instrument comparison measured gas concentration in sampled soil air. It did
    not measure a field production or emission rate.
  snapshot_sha256: e4ad136644ffbac792bb2503e6d7ab50e4db4153a6144b79683e006f23099044
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-11-613-2014
  locator: p. 615 and Fig. 2, repeated core and blank measurements
  summary: Methods 2.3 and Fig. 2. The authors followed the same individual soil cores
    from initial measurement in the laboratory through water addition with sonication
    and then acidification. Griessfirn supplied 30 cores at each of three locations;
    Damma supplied 26, 24 and 26. Five air-only and five air-plus-acetylene vials
    underwent the same sequence without soil. The original field zero was estimated
    from enclosed air; the initial laboratory determination includes release during
    transport and storage.
  snapshot_sha256: e4ad136644ffbac792bb2503e6d7ab50e4db4153a6144b79683e006f23099044
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/bg-11-613-2014
  locator: Fig. 2, cumulative gas in each vial after physical and chemical disturbance
  summary: Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace
    methane at both sites. At Griessfirn A, B and C the approximate cumulative means
    after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores
    were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step
    had little further effect at Damma, with final means near 0.14, 0.08 and 0.15
    µg per vial. Air blanks showed little change. The figure includes the initial
    air mass in the stacked total and gives uncertainty for the total. This sequence
    supports disturbance-induced release of stored methane without identifying a particular
    host mineral.
  snapshot_sha256: e4ad136644ffbac792bb2503e6d7ab50e4db4153a6144b79683e006f23099044
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5194/bg-11-613-2014
  locator: Fig. 3 and pp. 617–618, individual cores and dry-mass-normalized amounts
  summary: Fig. 3 and Results 3.3. Location means for cumulative methane released
    per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to
    0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g,
    respectively. The largest releases at Griessfirn B and C occurred at about 30–40
    cm. The authors found no consistent depth pattern across all locations or correspondence
    with bulk-density class. These gas amounts use dry soil mass as the denominator.
  snapshot_sha256: e4ad136644ffbac792bb2503e6d7ab50e4db4153a6144b79683e006f23099044
  accessed_at: '2026-12-18T21:27:04.292588Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier_forefield.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/griessfirn-damma-forefield-soil-disturbance-and-methane-release/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/griessfirn-damma-forefield-soil-disturbance-and-methane-release/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/griessfirn-damma-forefield-soil-disturbance-and-methane-release/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil disturbance and directly measured methane release
  outcome: supported
  summary: Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace
    methane at both sites. At Griessfirn A, B and C the approximate cumulative means
    after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores
    were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step
    had little further effect at Damma, with final means near 0.14, 0.08 and 0.15
    µg per vial. Air blanks showed little change. The figure includes the initial
    air mass in the stacked total and gives uncertainty for the total. This sequence
    supports disturbance-induced release of stored methane without identifying a particular
    host mineral. Fig. 3 and Results 3.3. Location means for cumulative methane released
    per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to
    0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g,
    respectively. The largest releases at Griessfirn B and C occurred at about 30–40
    cm. The authors found no consistent depth pattern across all locations or correspondence
    with bulk-density class. These gas amounts use dry soil mass as the denominator.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: griessfirn-damma-forefield-soil-disturbance-and-methane-release
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil record lacks a controlled measurement of methane released from forefield
    cores
  description: Fig. 2 and Results 3.3. Suspending and sonicating cores raised headspace
    methane at both sites. At Griessfirn A, B and C the approximate cumulative means
    after this step were 0.25, 0.25 and 0.32 µg CH₄ per vial. After the same cores
    were acidified the means were about 1.0, 1.6 and 6.2 µg per vial. The acid step
    had little further effect at Damma, with final means near 0.14, 0.08 and 0.15
    µg per vial. Air blanks showed little change. The figure includes the initial
    air mass in the stacked total and gives uncertainty for the total. This sequence
    supports disturbance-induced release of stored methane without identifying a particular
    host mineral. Fig. 3 and Results 3.3. Location means for cumulative methane released
    per gram of dry core ranged from 0.3 to 1.8 µg CH₄/g at Griessfirn and 0.02 to
    0.03 µg/g at Damma. Individual core ranges were 0.12–7.5 and 0.002–0.16 µg/g,
    respectively. The largest releases at Griessfirn B and C occurred at about 30–40
    cm. The authors found no consistent depth pattern across all locations or correspondence
    with bulk-density class. These gas amounts use dry soil mass as the denominator.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field gas transient and separately measured methane release
    in paired soil core treatments.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two field materials, the number of profiles and the number of cores.
  - Read the cumulative successive-treatment bars together with the air blanks.
  - Check the per-vial and dry-mass-normalized endpoints and the measurement of soil-air
    concentration.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
limitations:
- Field sites and Fig. 3. Nauer and colleagues sampled sand- and gravel-rich soil
  from the Damma and Griessfirn glacier forefields in the Swiss Alps. Parent rock
  was siliceous at Damma and calcareous at Griessfirn. Each forefield supplied three
  profiles (A, B and C) in ground exposed by ice retreat. The profiles represent three
  locations in each of two forefields. The design therefore has one forefield per
  bedrock type.
- Fig. 1 and Results 3.1–3.2. With preinstalled gas samplers, July and September profiles
  had below-atmospheric methane at both forefields. At Griessfirn A, successive samples
  after rod insertion at 60 cm depth fell from approximately 130 µL CH₄/L at minute
  1 to 35 µL/L at minute 7. The preinstalled sampler at approximately that depth gave
  about 1–1.5 µL/L. Damma showed no comparable large transient. The instrument comparison
  measured gas concentration in sampled soil air. It did not measure a field production
  or emission rate.
- The gas source, original formation pathway and host particle composition remain
  unresolved. The field profiles do not establish a steady emission flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T220106Z-alpine-glacier-forefield-soil-nitrogen-retention
  relationship: The preceding review concerns a different European alpine forefield
    study of nitrogen retention.
```
