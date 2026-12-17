# Field warming, rainfall exclusion and soil respiration in an Aranjuez Gypsiric Leptosol

- Review: 20261217T001852Z-aranjuez-gypsiric-leptosol-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:17:16.384191Z
- Finished UTC: 2026-12-17T00:18:52.262384Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During the 214-mm dry year (November 2008–November 2009), warming increased CO₂ efflux in high-cover plots receiving ambient rainfall (F₁,₁₈ = 13.24, P = 0.002). Under partial rainfall exclusion, the corresponding warming test gave F₁,₁₈ = 0.14, P = 0.715. The warming-by-exclusion interaction within high-cover plots was significant (F₁,₃₆ = 5.75, P = 0.022).

## Scope And Provenance

Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial plant patches on a gypsum-derived Leptosol at Aranjuez, Spain.

Selection: The source path Environmental &gt; Terrestrial &gt; Soil &gt; Leptosol maps to ENVO:00002241. Escolar and colleagues identify the gypsum-derived field soil at Aranjuez, Spain, as a Gypsiric Leptosol. The frozen GOLD category identifies no study site or specimen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2c055e4421b1b3987fbb46607835d3e1f7e5ed42.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002241 | data/habitats/terrestrial/leptosol.yaml | generated | leptosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002241 | The native validation passed. |
| overlay | passed | True | ENVO:00002241 | The native validation passed. |
| strict | passed | True | ENVO:00002241 | The native validation passed. |

## Scientific And Domain Assessments

### Cover- and rainfall-dependent soil respiration under warming

evidence: supported. Targets: ENVO:00002241.

One collar per plot was surveyed 21 times from November 2008 through January 2011 between 10:00 and 14:00. Reported CO₂ efflux combines the sources within the collar. Repeated surveys follow the same plots. At the spring 2009 survey with the highest value in the warming-only series, the high-cover plot means in Figure 1b were approximately 2.1 with warming and 0.95 under ambient conditions (µmol CO₂ m⁻² s⁻¹). The reported F tests compare repeated observations across the dry year. Dry-year tests for warming, rainfall exclusion and their interaction in low-cover plots all had P &gt; 0.70. In the 553-mm wet year (January 2010–January 2011), warming gave P = 0.056 at high cover and P = 0.190 at low cover. The wet-year warming-by-exclusion tests gave P = 0.125 and 0.947, respectively. The rainfall-exclusion tests gave P = 0.278 and 0.875 in those groups.

## Findings

### F1: The Leptosol graph collection lacks the Aranjuez field respiration experiment

minor / open / confirmed; issue key: aranjuez-gypsiric-leptosol-respiration.

Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial plant patches on a gypsum-derived Leptosol at Aranjuez, Spain. The two prior examples report glucose amendment and erosion.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Aranjuez field warming and rainfall-exclusion comparison, with its measured shallow-soil temperature and cover- and year-specific surface CO₂ efflux.

- Preserve both existing Leptosol graphs, source attestations and history.
- Distinguish the field warming contrast by cover, rainfall treatment and year, and report the published wet-year P value.
- Keep collar-scale flux, depth-specific temperature and plot counts explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD Leptosol leaf 6001 | supports | The source path Environmental &gt; Terrestrial &gt; Soil &gt; Leptosol maps to ENVO:00002241. Escolar and colleagues identify the gypsum-derived field soil at Aranjuez, Spain, as a Gypsiric Leptosol. The frozen GOLD category identifies no study site or specimen. |
| E2 | reviews/structured/20261215T222353Z-croatian-olive-terrace-leptosol/review.yaml; Polača field review and native owner | supports | The existing graphs concern glucose addition in German forest subsoil and sediment loss in a Croatian olive orchard. |
| E3 | PMID:25914428; Field site and experimental design and Figure 1 | supports | Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial plant patches on a gypsum-derived Leptosol at Aranjuez, Spain. Eighty plots spanned two initial biocrust-cover classes (&lt;25% and &gt;75%), with ten plots in each combination of cover, warming and partial rainfall exclusion. The researchers installed open-top warming chambers in July 2008 and rain shelters in November 2008. One collar per plot was surveyed 21 times from November 2008 through January 2011 between 10:00 and 14:00. Reported CO₂ efflux combines the sources within the collar. Repeated surveys follow the same plots. Across the observation period, warming chambers raised mean soil temperature at 0–2 cm by 2.4 °C. The shelters intercepted an average of 33% of incoming precipitation. |
| E4 | PMID:25914428; Soil respiration Results and repeated-measures statistical analysis | supports | During the 214-mm dry year (November 2008–November 2009), warming increased CO₂ efflux in high-cover plots receiving ambient rainfall (F₁,₁₈ = 13.24, P = 0.002). Under partial rainfall exclusion, the corresponding warming test gave F₁,₁₈ = 0.14, P = 0.715. The warming-by-exclusion interaction within high-cover plots was significant (F₁,₃₆ = 5.75, P = 0.022). Dry-year tests for warming, rainfall exclusion and their interaction in low-cover plots all had P &gt; 0.70. In the 553-mm wet year (January 2010–January 2011), warming gave P = 0.056 at high cover and P = 0.190 at low cover. The wet-year warming-by-exclusion tests gave P = 0.125 and 0.947, respectively. The rainfall-exclusion tests gave P = 0.278 and 0.875 in those groups. |
| E5 | PMID:25914428; Original Figure 1b, high initial biocrust cover | supports | At the spring 2009 survey with the highest value in the warming-only series, the high-cover plot means in Figure 1b were approximately 2.1 with warming and 0.95 under ambient conditions (µmol CO₂ m⁻² s⁻¹). The reported F tests compare repeated observations across the dry year. |

## Limits And Additional Notes

- The Methods define high cover as &gt;75%, while the abstract uses &gt;50%. The wet-year Results call the high-cover warming test significant despite the printed P = 0.056. Preliminary cover-by-warming and cover-by-rainfall interactions motivated separate analyses by cover. The authors give neither a three-factor cover interaction statistic nor the detailed time interactions. Cover classes describe the initial field communities. The study did not partition component respiration or measure annual cumulative carbon emissions.
- The source path Environmental &gt; Terrestrial &gt; Soil &gt; Leptosol maps to ENVO:00002241. Escolar and colleagues identify the gypsum-derived field soil at Aranjuez, Spain, as a Gypsiric Leptosol. The frozen GOLD category identifies no study site or specimen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T001852Z-aranjuez-gypsiric-leptosol-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Field warming, rainfall exclusion and soil respiration in an Aranjuez Gypsiric
  Leptosol
started_at: '2026-12-17T00:17:16.384191Z'
finished_at: '2026-12-17T00:18:52.262384Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the archived primary manuscript and original Figure
    1. A second reader verified the cover classes, plot counts, spring flux means,
    year-specific test statistics and source limitations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During the 214-mm dry year (November 2008–November 2009), warming increased
  CO₂ efflux in high-cover plots receiving ambient rainfall (F₁,₁₈ = 13.24, P = 0.002).
  Under partial rainfall exclusion, the corresponding warming test gave F₁,₁₈ = 0.14,
  P = 0.715. The warming-by-exclusion interaction within high-cover plots was significant
  (F₁,₃₆ = 5.75, P = 0.022).
source:
  git_revision: 2c055e4421b1b3987fbb46607835d3e1f7e5ed42
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/leptosol.yaml
    sha256: b37ad65e54c936b5d55e6cfca68c625a8d0f27a694250b26574a1828b562ff9f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T222353Z-croatian-olive-terrace-leptosol/review.yaml
    sha256: 354fe10c75eb2c672150d96da957895197e4d134cd5a9d51562cc43ded27fac9
    role: context
targets:
- target_id: ENVO:00002241
  label: leptosol
  path: data/habitats/terrestrial/leptosol.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
scope:
  description: Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial
    plant patches on a gypsum-derived Leptosol at Aranjuez, Spain.
  selection: The source path Environmental > Terrestrial > Soil > Leptosol maps to
    ENVO:00002241. Escolar and colleagues identify the gypsum-derived field soil at
    Aranjuez, Spain, as a Gypsiric Leptosol. The frozen GOLD category identifies no
    study site or specimen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002241
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD Leptosol leaf 6001
  summary: The source path Environmental > Terrestrial > Soil > Leptosol maps to ENVO:00002241.
    Escolar and colleagues identify the gypsum-derived field soil at Aranjuez, Spain,
    as a Gypsiric Leptosol. The frozen GOLD category identifies no study site or specimen.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T00:18:52.262384Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261215T222353Z-croatian-olive-terrace-leptosol/review.yaml
  locator: Polača field review and native owner
  summary: The existing graphs concern glucose addition in German forest subsoil and
    sediment loss in a Croatian olive orchard.
  snapshot_sha256: 354fe10c75eb2c672150d96da957895197e4d134cd5a9d51562cc43ded27fac9
  accessed_at: '2026-12-17T00:18:52.262384Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:25914428
  locator: Field site and experimental design and Figure 1
  summary: Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial
    plant patches on a gypsum-derived Leptosol at Aranjuez, Spain. Eighty plots spanned
    two initial biocrust-cover classes (<25% and >75%), with ten plots in each combination
    of cover, warming and partial rainfall exclusion. The researchers installed open-top
    warming chambers in July 2008 and rain shelters in November 2008. One collar per
    plot was surveyed 21 times from November 2008 through January 2011 between 10:00
    and 14:00. Reported CO₂ efflux combines the sources within the collar. Repeated
    surveys follow the same plots. Across the observation period, warming chambers
    raised mean soil temperature at 0–2 cm by 2.4 °C. The shelters intercepted an
    average of 33% of incoming precipitation.
  snapshot_sha256: b1b4787c17fb6584714344ef4feb8fbb75089a604310655d01dd94c4b59f6ebd
  accessed_at: '2026-12-17T00:18:52.262384Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:25914428
  locator: Soil respiration Results and repeated-measures statistical analysis
  summary: During the 214-mm dry year (November 2008–November 2009), warming increased
    CO₂ efflux in high-cover plots receiving ambient rainfall (F₁,₁₈ = 13.24, P =
    0.002). Under partial rainfall exclusion, the corresponding warming test gave
    F₁,₁₈ = 0.14, P = 0.715. The warming-by-exclusion interaction within high-cover
    plots was significant (F₁,₃₆ = 5.75, P = 0.022). Dry-year tests for warming, rainfall
    exclusion and their interaction in low-cover plots all had P > 0.70. In the 553-mm
    wet year (January 2010–January 2011), warming gave P = 0.056 at high cover and
    P = 0.190 at low cover. The wet-year warming-by-exclusion tests gave P = 0.125
    and 0.947, respectively. The rainfall-exclusion tests gave P = 0.278 and 0.875
    in those groups.
  snapshot_sha256: b1b4787c17fb6584714344ef4feb8fbb75089a604310655d01dd94c4b59f6ebd
  accessed_at: '2026-12-17T00:18:52.262384Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:25914428
  locator: Original Figure 1b, high initial biocrust cover
  summary: At the spring 2009 survey with the highest value in the warming-only series,
    the high-cover plot means in Figure 1b were approximately 2.1 with warming and
    0.95 under ambient conditions (µmol CO₂ m⁻² s⁻¹). The reported F tests compare
    repeated observations across the dry year.
  snapshot_sha256: 0cc76b3470100dca78eb76d0c4a2d83663cba4a34d79cb014849a96b317bfcf5
  accessed_at: '2026-12-17T00:18:52.262384Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/leptosol.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aranjuez-gypsiric-leptosol-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aranjuez-gypsiric-leptosol-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aranjuez-gypsiric-leptosol-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002241
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cover- and rainfall-dependent soil respiration under warming
  outcome: supported
  summary: One collar per plot was surveyed 21 times from November 2008 through January
    2011 between 10:00 and 14:00. Reported CO₂ efflux combines the sources within
    the collar. Repeated surveys follow the same plots. At the spring 2009 survey
    with the highest value in the warming-only series, the high-cover plot means in
    Figure 1b were approximately 2.1 with warming and 0.95 under ambient conditions
    (µmol CO₂ m⁻² s⁻¹). The reported F tests compare repeated observations across
    the dry year. Dry-year tests for warming, rainfall exclusion and their interaction
    in low-cover plots all had P > 0.70. In the 553-mm wet year (January 2010–January
    2011), warming gave P = 0.056 at high cover and P = 0.190 at low cover. The wet-year
    warming-by-exclusion tests gave P = 0.125 and 0.947, respectively. The rainfall-exclusion
    tests gave P = 0.278 and 0.875 in those groups.
  target_ids:
  - ENVO:00002241
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: aranjuez-gypsiric-leptosol-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Leptosol graph collection lacks the Aranjuez field respiration experiment
  description: Escolar, Maestre and Rey measured soil-surface CO₂ efflux between perennial
    plant patches on a gypsum-derived Leptosol at Aranjuez, Spain. The two prior examples
    report glucose amendment and erosion.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Aranjuez field warming and rainfall-exclusion comparison, with
    its measured shallow-soil temperature and cover- and year-specific surface CO₂
    efflux.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both existing Leptosol graphs, source attestations and history.
  - Distinguish the field warming contrast by cover, rainfall treatment and year,
    and report the published wet-year P value.
  - Keep collar-scale flux, depth-specific temperature and plot counts explicit.
  target_ids:
  - ENVO:00002241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leptosol.yaml
    role: Authoritative study graph
limitations:
- The Methods define high cover as >75%, while the abstract uses >50%. The wet-year
  Results call the high-cover warming test significant despite the printed P = 0.056.
  Preliminary cover-by-warming and cover-by-rainfall interactions motivated separate
  analyses by cover. The authors give neither a three-factor cover interaction statistic
  nor the detailed time interactions. Cover classes describe the initial field communities.
  The study did not partition component respiration or measure annual cumulative carbon
  emissions.
- The source path Environmental > Terrestrial > Soil > Leptosol maps to ENVO:00002241.
  Escolar and colleagues identify the gypsum-derived field soil at Aranjuez, Spain,
  as a Gypsiric Leptosol. The frozen GOLD category identifies no study site or specimen.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T222353Z-croatian-olive-terrace-leptosol
  relationship: follows_up
```
