# Brining changed salt and moisture at different rates across cow-hide layers

- Review: 20261217T083820Z-bovine-hide-brine-uptake
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:37:00.325390Z
- Finished UTC: 2026-12-17T08:38:20.679979Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During brining, cow-hide ash increased faster on the flesh side than on the outer grain side. Tissue moisture declined, with different amounts of water remaining in the three sampled layers at 24 hours.

## Scope And Provenance

Unfinished bovine hide, sampled in three tissue layers during a laboratory brining time series. The measured endpoints are the water lost on drying and ash used to estimate salt in the hide.

Selection: The exact GOLD product path identifies wet-salted hide. Its three frozen organism assertions and two node identifiers establish the source record; the earlier scientific review separately checked three later source descriptions. The published experiment adds a physical comparison in explicitly identified cow-hide tissue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ccd148a035 | data/habitats/engineered/wetsalted_hide.yaml | generated | wet-salted animal hide |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ccd148a035 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ccd148a035 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ccd148a035 | The native validation passed. |

## Scientific And Domain Assessments

### Physical changes in three cow-hide tissue layers during wet salt curing

evidence: supported. Targets: habitatmech:GOLD.ccd148a035.

The investigators studied fleshed cow hide in sodium chloride brine. At successive times they measured moisture and ash separately in the flesh-side layer, middle corium and outer grain layer. The study used two fresh hides from a local abattoir. Figure 1 gives means of three measurements per point. The investigators used ash as an estimate of salt content in each layer. Raw hide contained less than 0.5% salt. At 30 minutes and one hour the flesh layer contained 6.7% and 7.1%, respectively, versus 1.6% and 1.9% in the grain layer. At 24 hours the plotted flesh, middle and grain ash measurements were approximately 18%, 14% and 13%. Moisture in the flesh layer reached about 54% by two hours and remained near that level at 24 hours. At 24 hours the Figure 1A observations give approximately 54%, 48% and 45% moisture in the flesh, middle and grain layers, respectively. Moisture was measured by drying the weighed material.

## Findings

### F1: Time-resolved measurements establish salt gain and moisture loss in wet-salted cow hide

minor / open / confirmed; issue key: bovine-hide-brine-uptake.

The investigators studied fleshed cow hide in sodium chloride brine. At successive times they measured moisture and ash separately in the flesh-side layer, middle corium and outer grain layer. The study used two fresh hides from a local abattoir. Figure 1 gives means of three measurements per point. The investigators used ash as an estimate of salt content in each layer. Raw hide contained less than 0.5% salt. At 30 minutes and one hour the flesh layer contained 6.7% and 7.1%, respectively, versus 1.6% and 1.9% in the grain layer. At 24 hours the plotted flesh, middle and grain ash measurements were approximately 18%, 14% and 13%. Moisture in the flesh layer reached about 54% by two hours and remained near that level at 24 hours. At 24 hours the Figure 1A observations give approximately 54%, 48% and 45% moisture in the flesh, middle and grain layers, respectively. Moisture was measured by drying the weighed material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the salt and moisture responses across the flesh, middle and grain layers during brining of cow hide.

- Retain the frozen GOLD path, three organism assertions and current defined identity.
- Identify the ash assay, the layer-by-time comparisons and the difference between absolute composition and calculated salt saturation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/wetsalted_hide.yaml; Native identity and source attestation | supports | The exact GOLD product path identifies wet-salted hide. Its three frozen organism assertions and two node identifiers establish the source record; the earlier scientific review separately checked three later source descriptions. The published experiment adds a physical comparison in explicitly identified cow-hide tissue. |
| E2 | https://journals.uc.edu/index.php/JALCA/article/view/3190; Materials and stratigraphic study, pp. 170–171 and Figure 1 caption, p. 172 | supports | The investigators studied fleshed cow hide in sodium chloride brine. At successive times they measured moisture and ash separately in the flesh-side layer, middle corium and outer grain layer. The study used two fresh hides from a local abattoir. Figure 1 gives means of three measurements per point. |
| E3 | https://journals.uc.edu/index.php/JALCA/article/view/3190; Stratigraphic study, p. 171, and Figure 1B, p. 172 | supports | The investigators used ash as an estimate of salt content in each layer. Raw hide contained less than 0.5% salt. At 30 minutes and one hour the flesh layer contained 6.7% and 7.1%, respectively, versus 1.6% and 1.9% in the grain layer. At 24 hours the plotted flesh, middle and grain ash measurements were approximately 18%, 14% and 13%. |
| E4 | https://journals.uc.edu/index.php/JALCA/article/view/3190; Moisture and ash determination, p. 171, and Figure 1A, p. 172 | supports | Moisture in the flesh layer reached about 54% by two hours and remained near that level at 24 hours. At 24 hours the Figure 1A observations give approximately 54%, 48% and 45% moisture in the flesh, middle and grain layers, respectively. Moisture was measured by drying the weighed material. |

## Limits And Additional Notes

- Figure 1 points summarize three measurements. Two cow hides supplied the broader experiment. The article does not assign an independent host or sample count to each layer-by-time point.
- At 24 hours the measured middle-layer moisture symbol is approximately 48%. The text instead describes both middle and grain layers as under 45%. The graph uses the plotted observations, distinguishable from fitted curves.
- The ash assay estimates salt in the sample. The salt saturation in Figure 1C is derived from ash and moisture. Neither an ion-specific flux nor the exclusive route of ion entry was measured.
- The separate degreaser comparisons have their own treatment statistics. The paper supplies no point-specific uncertainty or comparison test for Figure 1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T083820Z-bovine-hide-brine-uptake
kind: record
repository: CultureBotAI/HabitatMech
title: Brining changed salt and moisture at different rates across cow-hide layers
started_at: '2026-12-17T08:37:00.325390Z'
finished_at: '2026-12-17T08:38:20.679979Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The complete journal original was read. A second reader independently
    checked the reported values, the 24-hour plotted symbols and the number of contributing
    hides and analytical measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During brining, cow-hide ash increased faster on the flesh side than on the
  outer grain side. Tissue moisture declined, with different amounts of water remaining
  in the three sampled layers at 24 hours.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/wetsalted_hide.yaml
    sha256: 59a32d3fcd292672af18b8731927e82a7a58dc41d4eafc744de7f41a488434a0
    role: target
  - path: reviews/structured/20261011T200023Z-wetsalted_hide/review.yaml
    sha256: 1c9c7c3d990189a1412c57829339622350de6bfe9e894fd2866694bf5f9f5a0a
    role: context
targets:
- target_id: habitatmech:GOLD.ccd148a035
  label: wet-salted animal hide
  path: data/habitats/engineered/wetsalted_hide.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetsalted_hide.yaml
    role: Authoritative study graph
scope:
  description: Unfinished bovine hide, sampled in three tissue layers during a laboratory
    brining time series. The measured endpoints are the water lost on drying and ash
    used to estimate salt in the hide.
  selection: The exact GOLD product path identifies wet-salted hide. Its three frozen
    organism assertions and two node identifiers establish the source record; the
    earlier scientific review separately checked three later source descriptions.
    The published experiment adds a physical comparison in explicitly identified cow-hide
    tissue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ccd148a035
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/wetsalted_hide.yaml
  locator: Native identity and source attestation
  summary: The exact GOLD product path identifies wet-salted hide. Its three frozen
    organism assertions and two node identifiers establish the source record; the
    earlier scientific review separately checked three later source descriptions.
    The published experiment adds a physical comparison in explicitly identified cow-hide
    tissue.
  snapshot_sha256: 59a32d3fcd292672af18b8731927e82a7a58dc41d4eafc744de7f41a488434a0
  accessed_at: '2026-12-17T08:38:20.679979Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://journals.uc.edu/index.php/JALCA/article/view/3190
  locator: Materials and stratigraphic study, pp. 170–171 and Figure 1 caption, p.
    172
  summary: The investigators studied fleshed cow hide in sodium chloride brine. At
    successive times they measured moisture and ash separately in the flesh-side layer,
    middle corium and outer grain layer. The study used two fresh hides from a local
    abattoir. Figure 1 gives means of three measurements per point.
  snapshot_sha256: a2c58fc91d33cfc7e7be34ddbc9ed109ba7ff8dccd13be2b1481b28525aa8758
  accessed_at: '2026-12-17T08:38:20.679979Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://journals.uc.edu/index.php/JALCA/article/view/3190
  locator: Stratigraphic study, p. 171, and Figure 1B, p. 172
  summary: The investigators used ash as an estimate of salt content in each layer.
    Raw hide contained less than 0.5% salt. At 30 minutes and one hour the flesh layer
    contained 6.7% and 7.1%, respectively, versus 1.6% and 1.9% in the grain layer.
    At 24 hours the plotted flesh, middle and grain ash measurements were approximately
    18%, 14% and 13%.
  snapshot_sha256: a2c58fc91d33cfc7e7be34ddbc9ed109ba7ff8dccd13be2b1481b28525aa8758
  accessed_at: '2026-12-17T08:38:20.679979Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://journals.uc.edu/index.php/JALCA/article/view/3190
  locator: Moisture and ash determination, p. 171, and Figure 1A, p. 172
  summary: Moisture in the flesh layer reached about 54% by two hours and remained
    near that level at 24 hours. At 24 hours the Figure 1A observations give approximately
    54%, 48% and 45% moisture in the flesh, middle and grain layers, respectively.
    Moisture was measured by drying the weighed material.
  snapshot_sha256: a2c58fc91d33cfc7e7be34ddbc9ed109ba7ff8dccd13be2b1481b28525aa8758
  accessed_at: '2026-12-17T08:38:20.679979Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/wetsalted_hide.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ccd148a035
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bovine-hide-brine-uptake/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ccd148a035
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bovine-hide-brine-uptake/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bovine-hide-brine-uptake/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ccd148a035
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical changes in three cow-hide tissue layers during wet salt curing
  outcome: supported
  summary: The investigators studied fleshed cow hide in sodium chloride brine. At
    successive times they measured moisture and ash separately in the flesh-side layer,
    middle corium and outer grain layer. The study used two fresh hides from a local
    abattoir. Figure 1 gives means of three measurements per point. The investigators
    used ash as an estimate of salt content in each layer. Raw hide contained less
    than 0.5% salt. At 30 minutes and one hour the flesh layer contained 6.7% and
    7.1%, respectively, versus 1.6% and 1.9% in the grain layer. At 24 hours the plotted
    flesh, middle and grain ash measurements were approximately 18%, 14% and 13%.
    Moisture in the flesh layer reached about 54% by two hours and remained near that
    level at 24 hours. At 24 hours the Figure 1A observations give approximately 54%,
    48% and 45% moisture in the flesh, middle and grain layers, respectively. Moisture
    was measured by drying the weighed material.
  target_ids:
  - habitatmech:GOLD.ccd148a035
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bovine-hide-brine-uptake
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Time-resolved measurements establish salt gain and moisture loss in wet-salted
    cow hide
  description: The investigators studied fleshed cow hide in sodium chloride brine.
    At successive times they measured moisture and ash separately in the flesh-side
    layer, middle corium and outer grain layer. The study used two fresh hides from
    a local abattoir. Figure 1 gives means of three measurements per point. The investigators
    used ash as an estimate of salt content in each layer. Raw hide contained less
    than 0.5% salt. At 30 minutes and one hour the flesh layer contained 6.7% and
    7.1%, respectively, versus 1.6% and 1.9% in the grain layer. At 24 hours the plotted
    flesh, middle and grain ash measurements were approximately 18%, 14% and 13%.
    Moisture in the flesh layer reached about 54% by two hours and remained near that
    level at 24 hours. At 24 hours the Figure 1A observations give approximately 54%,
    48% and 45% moisture in the flesh, middle and grain layers, respectively. Moisture
    was measured by drying the weighed material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.ccd148a035
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetsalted_hide.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the salt and moisture responses across the flesh, middle and grain
    layers during brining of cow hide.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the frozen GOLD path, three organism assertions and current defined identity.
  - Identify the ash assay, the layer-by-time comparisons and the difference between
    absolute composition and calculated salt saturation.
  target_ids:
  - habitatmech:GOLD.ccd148a035
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetsalted_hide.yaml
    role: Authoritative study graph
limitations:
- Figure 1 points summarize three measurements. Two cow hides supplied the broader
  experiment. The article does not assign an independent host or sample count to each
  layer-by-time point.
- At 24 hours the measured middle-layer moisture symbol is approximately 48%. The
  text instead describes both middle and grain layers as under 45%. The graph uses
  the plotted observations, distinguishable from fitted curves.
- The ash assay estimates salt in the sample. The salt saturation in Figure 1C is
  derived from ash and moisture. Neither an ion-specific flux nor the exclusive route
  of ion entry was measured.
- The separate degreaser comparisons have their own treatment statistics. The paper
  supplies no point-specific uncertainty or comparison test for Figure 1.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T200023Z-wetsalted_hide
  relationship: follows_up
```
