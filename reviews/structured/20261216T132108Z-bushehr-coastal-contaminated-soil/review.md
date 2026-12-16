# Effects of added crude oil on consistency and strength of a fine-grained Bushehr soil

- Review: 20261216T132108Z-bushehr-coastal-contaminated-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:19:08.668604Z
- Finished UTC: 2026-12-16T13:21:08.625318Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a soil from the Bushehr coast, crude-oil additions lowered the liquid and plastic limits. Unconfined compressive strength was lower at 16% oil than in the untreated control, although the 4% specimen was slightly stronger than the control.

## Scope And Provenance

Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory comparison included a fine-grained soil classified as lean clay (CL) in the Unified Soil Classification System. After drying, portions received crude oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one month.

Selection: The experimental specimens had known additions of petroleum to a natural soil. Elevated oil content satisfies the native contaminated-soil definition. The article’s particle-size result supports keeping the observed material in this broader habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Consistency limits and unconfined compressive strength in a soil with added petroleum

evidence: supported. Targets: ENVO:00002116.

Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory comparison included a fine-grained soil classified as lean clay (CL) in the Unified Soil Classification System. After drying, portions received crude oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one month. Increasing oil content lowered the measured liquid and plastic limits of the selected CL soil. These limits describe the water contents at which the prepared soil changes consistency. The control specimen’s unconfined compressive strength was about 400 kPa. The authors classified the 16% specimen as soft, compared with hard consistency in the control. The 4% treatment showed a small increase in strength, so the response was not monotonic. The Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering label CL is recorded for the studied sample. The particle-size data do not establish the separate HabitatMech habitat that requires a soil primarily composed of clay.

## Findings

### F1: The Bushehr experiment provides independent evidence on the physical response of contaminated soil

minor / open / confirmed; issue key: bushehr-coastal-contaminated-soil.

Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory comparison included a fine-grained soil classified as lean clay (CL) in the Unified Soil Classification System. After drying, portions received crude oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one month. Increasing oil content lowered the measured liquid and plastic limits of the selected CL soil. These limits describe the water contents at which the prepared soil changes consistency. The control specimen’s unconfined compressive strength was about 400 kPa. The authors classified the 16% specimen as soft, compared with hard consistency in the control. The 4% treatment showed a small increase in strength, so the response was not monotonic. The Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering label CL is recorded for the studied sample. The particle-size data do not establish the separate HabitatMech habitat that requires a soil primarily composed of clay.

## Recommended Actions And Acceptance Checks

### ACT1

Add the laboratory measurements on oil-amended coastal soil, retaining the low-dose strength exception and the engineering texture classification.

- Verify that the selected test soil was the natural CL specimen and that Table 1 reports 20.70% below 2 µm.
- Check the oil additions by dry mass, one-month aging, both Atterberg limits and the 4% strength exception against the original article.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_soil.yaml; Native identity and source attestation | supports | The experimental specimens had known additions of petroleum to a natural soil. Elevated oil content satisfies the native contaminated-soil definition. The article’s particle-size result supports keeping the observed material in this broader habitat. |
| E2 | https://doi.org/10.1016/j.enggeo.2006.10.009; Published article sections 5.1 and 5.4, Figures 3 and 12 and conclusions. This local source is an extract of the published journal text. | supports | Increasing oil content lowered the measured liquid and plastic limits of the selected CL soil. These limits describe the water contents at which the prepared soil changes consistency. The control specimen’s unconfined compressive strength was about 400 kPa. The authors classified the 16% specimen as soft, compared with hard consistency in the control. The 4% treatment showed a small increase in strength, so the response was not monotonic. |
| E3 | https://doi.org/10.1016/j.enggeo.2006.10.009; Published article, basic soil properties in Table 1 and sample preparation in section 4 and Table 5. | supports | Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory comparison included a fine-grained soil classified as lean clay (CL) in the Unified Soil Classification System. After drying, portions received crude oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one month. The Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering label CL is recorded for the studied sample. The particle-size data do not establish the separate HabitatMech habitat that requires a soil primarily composed of clay. |
| E4 | https://media.geolsoc.org.uk/iaeg2006/PAPERS/IAEG_214.PDF; The same authors’ 2006 IAEG paper 214, Tables 1–2, compression measurements and Figure 6. This is an earlier report of the same experiment. | supports | Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory comparison included a fine-grained soil classified as lean clay (CL) in the Unified Soil Classification System. After drying, portions received crude oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one month. The control specimen’s unconfined compressive strength was about 400 kPa. The authors classified the 16% specimen as soft, compared with hard consistency in the control. The 4% treatment showed a small increase in strength, so the response was not monotonic. |

## Limits And Additional Notes

- The Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering label CL is recorded for the studied sample. The particle-size data do not establish the separate HabitatMech habitat that requires a soil primarily composed of clay.
- Each comparison is laboratory evidence for the sampled material and imposed oil fraction. The tested specimens cannot establish field bearing capacity or a microbial mechanism. The conference and journal reports describe the same experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T132108Z-bushehr-coastal-contaminated-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Effects of added crude oil on consistency and strength of a fine-grained Bushehr
  soil
started_at: '2026-12-16T13:19:08.668604Z'
finished_at: '2026-12-16T13:21:08.625318Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the journal article’s sample table, preparation, figures
    and reported strength exception with the authors’ original conference paper. Kept
    the engineering classification distinct from the soil habitat texture.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a soil from the Bushehr coast, crude-oil additions lowered the liquid
  and plastic limits. Unconfined compressive strength was lower at 16% oil than in
  the untreated control, although the 4% specimen was slightly stronger than the control.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_soil.yaml
    sha256: 59ecb895daa5808b7f32362837340c34efb7dc6644e3e589f658a25f4f4cfc99
    role: target
  - path: reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml
    sha256: 8d82c2e8340533e93fc715daf76c081b54129dff95a16e01247c7709d1315682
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
  description: Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their
    laboratory comparison included a fine-grained soil classified as lean clay (CL)
    in the Unified Soil Classification System. After drying, portions received crude
    oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one
    month.
  selection: The experimental specimens had known additions of petroleum to a natural
    soil. Elevated oil content satisfies the native contaminated-soil definition.
    The article’s particle-size result supports keeping the observed material in this
    broader habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002116
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: The experimental specimens had known additions of petroleum to a natural
    soil. Elevated oil content satisfies the native contaminated-soil definition.
    The article’s particle-size result supports keeping the observed material in this
    broader habitat.
  snapshot_sha256: 59ecb895daa5808b7f32362837340c34efb7dc6644e3e589f658a25f4f4cfc99
  accessed_at: '2026-12-16T13:21:08.625318Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.enggeo.2006.10.009
  locator: Published article sections 5.1 and 5.4, Figures 3 and 12 and conclusions.
    This local source is an extract of the published journal text.
  summary: Increasing oil content lowered the measured liquid and plastic limits of
    the selected CL soil. These limits describe the water contents at which the prepared
    soil changes consistency. The control specimen’s unconfined compressive strength
    was about 400 kPa. The authors classified the 16% specimen as soft, compared with
    hard consistency in the control. The 4% treatment showed a small increase in strength,
    so the response was not monotonic.
  snapshot_sha256: 86239357b8cc807eb6aab05da1fbf8cf2075ba2bfc21c40248b51d72c0a55633
  accessed_at: '2026-12-16T13:21:08.625318Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.enggeo.2006.10.009
  locator: Published article, basic soil properties in Table 1 and sample preparation
    in section 4 and Table 5.
  summary: Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory
    comparison included a fine-grained soil classified as lean clay (CL) in the Unified
    Soil Classification System. After drying, portions received crude oil at 0, 4,
    8, 12 or 16% of dry soil mass and aged in closed containers for one month. The
    Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering
    label CL is recorded for the studied sample. The particle-size data do not establish
    the separate HabitatMech habitat that requires a soil primarily composed of clay.
  snapshot_sha256: 5246dc877697e36d03099eba429b11ca2c4bc9f154700c0cd63ba94424ae2f52
  accessed_at: '2026-12-16T13:21:08.625318Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://media.geolsoc.org.uk/iaeg2006/PAPERS/IAEG_214.PDF
  locator: The same authors’ 2006 IAEG paper 214, Tables 1–2, compression measurements
    and Figure 6. This is an earlier report of the same experiment.
  summary: Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory
    comparison included a fine-grained soil classified as lean clay (CL) in the Unified
    Soil Classification System. After drying, portions received crude oil at 0, 4,
    8, 12 or 16% of dry soil mass and aged in closed containers for one month. The
    control specimen’s unconfined compressive strength was about 400 kPa. The authors
    classified the 16% specimen as soft, compared with hard consistency in the control.
    The 4% treatment showed a small increase in strength, so the response was not
    monotonic.
  snapshot_sha256: 4c37699b0370e9fdeb0c81e4e9bc55dd18356adbef5def41a94923ea78c6d2fd
  accessed_at: '2026-12-16T13:21:08.625318Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bushehr-coastal-contaminated-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bushehr-coastal-contaminated-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bushehr-coastal-contaminated-soil/projected.tsv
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
  topic: Consistency limits and unconfined compressive strength in a soil with added
    petroleum
  outcome: supported
  summary: Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their laboratory
    comparison included a fine-grained soil classified as lean clay (CL) in the Unified
    Soil Classification System. After drying, portions received crude oil at 0, 4,
    8, 12 or 16% of dry soil mass and aged in closed containers for one month. Increasing
    oil content lowered the measured liquid and plastic limits of the selected CL
    soil. These limits describe the water contents at which the prepared soil changes
    consistency. The control specimen’s unconfined compressive strength was about
    400 kPa. The authors classified the 16% specimen as soft, compared with hard consistency
    in the control. The 4% treatment showed a small increase in strength, so the response
    was not monotonic. The Bushehr material contained 20.70% particles smaller than
    2 µm. Its engineering label CL is recorded for the studied sample. The particle-size
    data do not establish the separate HabitatMech habitat that requires a soil primarily
    composed of clay.
  target_ids:
  - ENVO:00002116
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bushehr-coastal-contaminated-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Bushehr experiment provides independent evidence on the physical response
    of contaminated soil
  description: Khamehchiyan et al. collected coastal soil from Bushehr, Iran. Their
    laboratory comparison included a fine-grained soil classified as lean clay (CL)
    in the Unified Soil Classification System. After drying, portions received crude
    oil at 0, 4, 8, 12 or 16% of dry soil mass and aged in closed containers for one
    month. Increasing oil content lowered the measured liquid and plastic limits of
    the selected CL soil. These limits describe the water contents at which the prepared
    soil changes consistency. The control specimen’s unconfined compressive strength
    was about 400 kPa. The authors classified the 16% specimen as soft, compared with
    hard consistency in the control. The 4% treatment showed a small increase in strength,
    so the response was not monotonic. The Bushehr material contained 20.70% particles
    smaller than 2 µm. Its engineering label CL is recorded for the studied sample.
    The particle-size data do not establish the separate HabitatMech habitat that
    requires a soil primarily composed of clay.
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
  description: Add the laboratory measurements on oil-amended coastal soil, retaining
    the low-dose strength exception and the engineering texture classification.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that the selected test soil was the natural CL specimen and that Table
    1 reports 20.70% below 2 µm.
  - Check the oil additions by dry mass, one-month aging, both Atterberg limits and
    the 4% strength exception against the original article.
  target_ids:
  - ENVO:00002116
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- The Bushehr material contained 20.70% particles smaller than 2 µm. Its engineering
  label CL is recorded for the studied sample. The particle-size data do not establish
  the separate HabitatMech habitat that requires a soil primarily composed of clay.
- Each comparison is laboratory evidence for the sampled material and imposed oil
  fraction. The tested specimens cannot establish field bearing capacity or a microbial
  mechanism. The conference and journal reports describe the same experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T055710Z-historical-contamination-soil-followup
  relationship: The earlier review covers extractable hydrocarbons during a creosote-soil
    incubation. The Bushehr experiment measured the physical response of a different
    soil to added crude oil.
```
