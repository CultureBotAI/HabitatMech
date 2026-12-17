# Chemical changes after household kettle boiling of chlorinated Barcelona tap water

- Review: 20261217T150100Z-finished-water-halogenated-organic-compounds
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:58:23.783014Z
- Finished UTC: 2026-12-17T15:01:00.052208Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The kettle experiment reduced the summed concentration of four trihalomethanes by 48%. MX fell below the reporting threshold, and the paired bromate measurements were lower after boiling.

## Scope And Provenance

Compare measured chemical concentrations in baseline and kettle-boiled portions of chlorinated tap water.

Selection: The native class describes chlorinated drinking water and the later GOLD workbook identifies that material in Camberley. The sole historical organism has no linked material description in the later workbook. The Barcelona experiment is an independent example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f278a2544f | data/habitats/aquatic/chlorinated.yaml | generated | chlorinated drinking water |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f278a2544f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f278a2544f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f278a2544f | The native validation passed. |

## Scientific And Domain Assessments

### Chemical composition of chlorinated tap water after kettle boiling

evidence: supported. Targets: habitatmech:GOLD.f278a2544f.

Carrasco-Turigas et al. collected Barcelona tap water in May and June 2009. It was a blend from the Llobregat and Ter rivers that had received chlorination. The investigators compared baseline water with water boiled in a household electric kettle. They report four analytical samples for trihalomethanes and two each for MX and bromate. Table 2 gives a summed concentration of four trihalomethanes of 125.85 µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in this experiment. Mean MX was 0.9 ng/L in the baseline water. Both measurements after kettle boiling were below the 0.5 ng/L reporting threshold, so the exact change is unknown. Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L after kettle boiling. Two analytical samples were reported at each stage.

## Findings

### F1: Paired measurements quantify the response of three chemical endpoints to kettle boiling

minor / open / confirmed; issue key: finished-water-halogenated-organic-compounds.

Carrasco-Turigas et al. collected Barcelona tap water in May and June 2009. It was a blend from the Llobregat and Ter rivers that had received chlorination. The investigators compared baseline water with water boiled in a household electric kettle. They report four analytical samples for trihalomethanes and two each for MX and bromate. Table 2 gives a summed concentration of four trihalomethanes of 125.85 µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in this experiment. Mean MX was 0.9 ng/L in the baseline water. Both measurements after kettle boiling were below the 0.5 ng/L reporting threshold, so the exact change is unknown. Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L after kettle boiling. Two analytical samples were reported at each stage.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific chemical responses of chlorinated tap water to household kettle boiling.

- Verify that analytical sample counts apply to aliquots and that the three endpoints retain their original units.
- Keep the MX reporting threshold explicit and distinguish Barcelona samples from the GOLD accessions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/chlorinated.yaml; Native identity and source attestation | supports | The native class describes chlorinated drinking water and the later GOLD workbook identifies that material in Camberley. The sole historical organism has no linked material description in the later workbook. The Barcelona experiment is an independent example. |
| E2 | https://doi.org/10.1155/2013/959480; Methods §§2.1, 2.3–2.4, tap-water source and household boiling comparison | supports | Carrasco-Turigas et al. collected Barcelona tap water in May and June 2009. It was a blend from the Llobregat and Ter rivers that had received chlorination. The investigators compared baseline water with water boiled in a household electric kettle. They report four analytical samples for trihalomethanes and two each for MX and bromate. |
| E3 | https://doi.org/10.1155/2013/959480; Table 2, kettle columns for total THMs in µg/L | supports | Table 2 gives a summed concentration of four trihalomethanes of 125.85 µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in this experiment. |
| E4 | https://doi.org/10.1155/2013/959480; Table 2, kettle columns for MX in ng/L | supports | Mean MX was 0.9 ng/L in the baseline water. Both measurements after kettle boiling were below the 0.5 ng/L reporting threshold, so the exact change is unknown. |
| E5 | https://doi.org/10.1155/2013/959480; Table 2, kettle columns for bromate in µg/L | supports | Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L after kettle boiling. Two analytical samples were reported at each stage. |
| E6 | https://gold.jgi.doe.gov/download; GOLD 4059, original occurrence and separate BioSample inventory | supports | Camberley BioSample Gb0299838 records chlorinated drinking water. Other BioSamples include groundwater, and the one historical organism lacks a later sample description. The Barcelona study supplies independent measurements. |

## Limits And Additional Notes

- One household-water experiment with analytical aliquots supplies these values. No independent between-city treatment effect was estimated.
- The water was a blend of treated river sources. The study gives no source-specific contribution to the observed chemical changes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T150100Z-finished-water-halogenated-organic-compounds
kind: record
repository: CultureBotAI/HabitatMech
title: Chemical changes after household kettle boiling of chlorinated Barcelona tap
  water
started_at: '2026-12-17T14:58:23.783014Z'
finished_at: '2026-12-17T15:01:00.052208Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the water treatment and sample design in the original
    methods and read concentrations, units and reporting bounds from Table 2. Checked
    historical and later GOLD material separately.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The kettle experiment reduced the summed concentration of four trihalomethanes
  by 48%. MX fell below the reporting threshold, and the paired bromate measurements
  were lower after boiling.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/chlorinated.yaml
    sha256: 8250045bc63bb4001cea19afc51f254a450eed392ec36097f0ea8ebf9b528961
    role: target
  - path: reviews/structured/20261011T225735Z-chlorinated/review.yaml
    sha256: d4b4ff9014d005ec3aa3e15c75404d1400147fc72d1b9d97bce4e663b853090a
    role: context
targets:
- target_id: habitatmech:GOLD.f278a2544f
  label: chlorinated drinking water
  path: data/habitats/aquatic/chlorinated.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chlorinated.yaml
    role: Authoritative study graph
scope:
  description: Compare measured chemical concentrations in baseline and kettle-boiled
    portions of chlorinated tap water.
  selection: The native class describes chlorinated drinking water and the later GOLD
    workbook identifies that material in Camberley. The sole historical organism has
    no linked material description in the later workbook. The Barcelona experiment
    is an independent example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f278a2544f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/chlorinated.yaml
  locator: Native identity and source attestation
  summary: The native class describes chlorinated drinking water and the later GOLD
    workbook identifies that material in Camberley. The sole historical organism has
    no linked material description in the later workbook. The Barcelona experiment
    is an independent example.
  snapshot_sha256: 8250045bc63bb4001cea19afc51f254a450eed392ec36097f0ea8ebf9b528961
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1155/2013/959480
  locator: Methods §§2.1, 2.3–2.4, tap-water source and household boiling comparison
  summary: Carrasco-Turigas et al. collected Barcelona tap water in May and June 2009.
    It was a blend from the Llobregat and Ter rivers that had received chlorination.
    The investigators compared baseline water with water boiled in a household electric
    kettle. They report four analytical samples for trihalomethanes and two each for
    MX and bromate.
  snapshot_sha256: 8e1624fda03b182ef5cb0a7d65720f279e34552102be234fb205a53977082125
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1155/2013/959480
  locator: Table 2, kettle columns for total THMs in µg/L
  summary: Table 2 gives a summed concentration of four trihalomethanes of 125.85
    µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in this experiment.
  snapshot_sha256: 8e1624fda03b182ef5cb0a7d65720f279e34552102be234fb205a53977082125
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1155/2013/959480
  locator: Table 2, kettle columns for MX in ng/L
  summary: Mean MX was 0.9 ng/L in the baseline water. Both measurements after kettle
    boiling were below the 0.5 ng/L reporting threshold, so the exact change is unknown.
  snapshot_sha256: 8e1624fda03b182ef5cb0a7d65720f279e34552102be234fb205a53977082125
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1155/2013/959480
  locator: Table 2, kettle columns for bromate in µg/L
  summary: Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L after kettle
    boiling. Two analytical samples were reported at each stage.
  snapshot_sha256: 8e1624fda03b182ef5cb0a7d65720f279e34552102be234fb205a53977082125
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: https://gold.jgi.doe.gov/download
  locator: GOLD 4059, original occurrence and separate BioSample inventory
  summary: Camberley BioSample Gb0299838 records chlorinated drinking water. Other
    BioSamples include groundwater, and the one historical organism lacks a later
    sample description. The Barcelona study supplies independent measurements.
  snapshot_sha256: f09c542617bf75a039f0e8dd7e752355fb82ed818add9288724def8233dad594
  accessed_at: '2026-12-17T15:01:00.052208Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/chlorinated.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f278a2544f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finished-water-halogenated-organic-compounds/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f278a2544f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finished-water-halogenated-organic-compounds/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finished-water-halogenated-organic-compounds/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f278a2544f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Chemical composition of chlorinated tap water after kettle boiling
  outcome: supported
  summary: Carrasco-Turigas et al. collected Barcelona tap water in May and June 2009.
    It was a blend from the Llobregat and Ter rivers that had received chlorination.
    The investigators compared baseline water with water boiled in a household electric
    kettle. They report four analytical samples for trihalomethanes and two each for
    MX and bromate. Table 2 gives a summed concentration of four trihalomethanes of
    125.85 µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in
    this experiment. Mean MX was 0.9 ng/L in the baseline water. Both measurements
    after kettle boiling were below the 0.5 ng/L reporting threshold, so the exact
    change is unknown. Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L
    after kettle boiling. Two analytical samples were reported at each stage.
  target_ids:
  - habitatmech:GOLD.f278a2544f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: finished-water-halogenated-organic-compounds
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired measurements quantify the response of three chemical endpoints to
    kettle boiling
  description: Carrasco-Turigas et al. collected Barcelona tap water in May and June
    2009. It was a blend from the Llobregat and Ter rivers that had received chlorination.
    The investigators compared baseline water with water boiled in a household electric
    kettle. They report four analytical samples for trihalomethanes and two each for
    MX and bromate. Table 2 gives a summed concentration of four trihalomethanes of
    125.85 µg/L before kettle boiling and 65.05 µg/L afterward, a 48% decrease in
    this experiment. Mean MX was 0.9 ng/L in the baseline water. Both measurements
    after kettle boiling were below the 0.5 ng/L reporting threshold, so the exact
    change is unknown. Mean bromate was 3.9 µg/L in baseline samples and 2.3 µg/L
    after kettle boiling. Two analytical samples were reported at each stage.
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
  - habitatmech:GOLD.f278a2544f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chlorinated.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific chemical responses of chlorinated tap water
    to household kettle boiling.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that analytical sample counts apply to aliquots and that the three endpoints
    retain their original units.
  - Keep the MX reporting threshold explicit and distinguish Barcelona samples from
    the GOLD accessions.
  target_ids:
  - habitatmech:GOLD.f278a2544f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chlorinated.yaml
    role: Authoritative study graph
limitations:
- One household-water experiment with analytical aliquots supplies these values. No
  independent between-city treatment effect was estimated.
- The water was a blend of treated river sources. The study gives no source-specific
  contribution to the observed chemical changes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T225735Z-chlorinated
  relationship: The previous review addresses the qualified drinking-water material.
    These results describe the independent Barcelona samples.
```
