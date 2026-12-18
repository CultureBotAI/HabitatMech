# Review physical soil responses across rainfall schedules at Gahai

- Review: 20261218T140352Z-gahai-wet-meadow-soil-water-and-bulk-density
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:03:13.155892Z
- Finished UTC: 2026-12-18T14:03:52.021443Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Weekly watering yielded higher field soil water readings in June and October and lower dry bulk density than ambient rainfall. Four-weekly watering and ambient rainfall had indistinguishable bulk densities.

## Scope And Provenance

Two physical endpoints in the 2019 Gahai wet-meadow field experiment. Four previously reviewed soil nitrogen edges and their evidence are retained.

Selection: Xu et al. studied one sandy-loam wet meadow in the Gahai-Zecha National Nature Reserve in 2019, with three plots per assigned rainfall schedule. All supplemental applications delivered 25 mm. The amount applied and the number of events changed together.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4032e66900233f3cd331c181c4515693233b0a77.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c2022a596f | data/habitats/terrestrial/meadow__e0d5e5ec.yaml | generated | nature reserve meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |

## Scientific And Domain Assessments

### Physical responses of wet meadow soil to supplemental watering

evidence: supported. Targets: habitatmech:GOLD.c2022a596f.

Table 1 gives dry bulk density, in g/cm³ (mean ± SE): ambient 1.41 ± 0.00 (A), every four weeks 1.38 ± 0.01 (A), every three weeks 1.32 ± 0.02 (B), every two weeks 1.19 ± 0.01 (C), and weekly 1.02 ± 0.02 (D). Different letters denote P &lt; 0.05. Ambient and four-weekly plots share a group. The authors oven-dried intact ring samples and reported one value per schedule. They did not give the ring count, collection date or depth for this table. Figure 1a shows the weekly and ambient schedules in one meadow. In June the plotted weekly/ambient means were about 0.47/0.30 and in October about 0.36/0.15 on the published soil-water-content scale. The Methods specify in situ measurements during soil sampling at 0–10 and 10–20 cm. The figure shows one bar per schedule and month, omits the depth breakdown, and prints the unit as m/m³. The Results report an overall increase with rainfall frequency (P &lt; 0.05). They give no June- or October-specific pairwise P values.

## Findings

### F1: The Gahai graph omits two directly measured wet-meadow soil responses

minor / open / confirmed; issue key: gahai-wet-meadow-soil-water-and-bulk-density.

Weekly watering yielded higher field soil water readings in June and October and lower dry bulk density than ambient rainfall. Four-weekly watering and ambient rainfall had indistinguishable bulk densities.

## Recommended Actions And Acceptance Checks

### ACT1

Add field soil water measurements and ring-core dry bulk density to the Gahai rainfall graph.

- Preserve the three existing graphs, all four original Gahai edges and earlier event history.
- Keep the measured density, including the four-weekly null, distinct from the monthly water readings.
- Preserve the published units, two measured depths, three treatment plots and lack of date-specific significance tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.c2022a596f; Current Gahai graph and prior review | supports | Two physical endpoints in the 2019 Gahai wet-meadow field experiment. Four previously reviewed soil nitrogen edges and their evidence are retained. |
| E2 | DOI:10.1038/s41598-023-39267-3; Experimental design and measurement of soil bulk density, pp. 3–4; Table 1 on p. 5 | supports | Xu et al. studied one sandy-loam wet meadow in the Gahai-Zecha National Nature Reserve in 2019, with three plots per assigned rainfall schedule. All supplemental applications delivered 25 mm. The amount applied and the number of events changed together. Table 1 gives dry bulk density, in g/cm³ (mean ± SE): ambient 1.41 ± 0.00 (A), every four weeks 1.38 ± 0.01 (A), every three weeks 1.32 ± 0.02 (B), every two weeks 1.19 ± 0.01 (C), and weekly 1.02 ± 0.02 (D). Different letters denote P &lt; 0.05. Ambient and four-weekly plots share a group. The authors oven-dried intact ring samples and reported one value per schedule. They did not give the ring count, collection date or depth for this table. |
| E3 | DOI:10.1038/s41598-023-39267-3; Soil water content methods p. 3, Results pp. 4–5, Figure 1a p. 5 | supports | Figure 1a shows the weekly and ambient schedules in one meadow. In June the plotted weekly/ambient means were about 0.47/0.30 and in October about 0.36/0.15 on the published soil-water-content scale. The Methods specify in situ measurements during soil sampling at 0–10 and 10–20 cm. The figure shows one bar per schedule and month, omits the depth breakdown, and prints the unit as m/m³. The Results report an overall increase with rainfall frequency (P &lt; 0.05). They give no June- or October-specific pairwise P values. |

## Limits And Additional Notes

- Rainfall frequency and total applied water co-varied in one field season. Assignment randomization and independent ring-core counts were unspecified.
- The soil water panel does not specify how its two measured depths enter the plotted means.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T140352Z-gahai-wet-meadow-soil-water-and-bulk-density
kind: record
repository: CultureBotAI/HabitatMech
title: Review physical soil responses across rainfall schedules at Gahai
started_at: '2026-12-18T14:03:13.155892Z'
finished_at: '2026-12-18T14:03:52.021443Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The retained primary article and original Figure 1a and Table
    1 were re-read against the saved nitrogen review and native graph.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Weekly watering yielded higher field soil water readings in June and October
  and lower dry bulk density than ambient rainfall. Four-weekly watering and ambient
  rainfall had indistinguishable bulk densities.
source:
  git_revision: 4032e66900233f3cd331c181c4515693233b0a77
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: 1c0918c8da3b24dcbdec51c72d0d7439d663f1ae482d48516672478289751634
    role: target
  - path: reviews/structured/20261217T132752Z-gahai-reserve-meadow-soil-rainfall/review.yaml
    sha256: 3dc56dc85a0488f399e8df300929fa5cdf46e785f21a0d90ea91a82051b29046
    role: context
targets:
- target_id: habitatmech:GOLD.c2022a596f
  label: nature reserve meadow soil
  path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
scope:
  description: Two physical endpoints in the 2019 Gahai wet-meadow field experiment.
    Four previously reviewed soil nitrogen edges and their evidence are retained.
  selection: Xu et al. studied one sandy-loam wet meadow in the Gahai-Zecha National
    Nature Reserve in 2019, with three plots per assigned rainfall schedule. All supplemental
    applications delivered 25 mm. The amount applied and the number of events changed
    together.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c2022a596f
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.c2022a596f
  locator: Current Gahai graph and prior review
  summary: Two physical endpoints in the 2019 Gahai wet-meadow field experiment. Four
    previously reviewed soil nitrogen edges and their evidence are retained.
  snapshot_sha256: 1c0918c8da3b24dcbdec51c72d0d7439d663f1ae482d48516672478289751634
  accessed_at: '2026-12-18T14:03:52.021443Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s41598-023-39267-3
  locator: Experimental design and measurement of soil bulk density, pp. 3–4; Table
    1 on p. 5
  summary: 'Xu et al. studied one sandy-loam wet meadow in the Gahai-Zecha National
    Nature Reserve in 2019, with three plots per assigned rainfall schedule. All supplemental
    applications delivered 25 mm. The amount applied and the number of events changed
    together. Table 1 gives dry bulk density, in g/cm³ (mean ± SE): ambient 1.41 ±
    0.00 (A), every four weeks 1.38 ± 0.01 (A), every three weeks 1.32 ± 0.02 (B),
    every two weeks 1.19 ± 0.01 (C), and weekly 1.02 ± 0.02 (D). Different letters
    denote P < 0.05. Ambient and four-weekly plots share a group. The authors oven-dried
    intact ring samples and reported one value per schedule. They did not give the
    ring count, collection date or depth for this table.'
  snapshot_sha256: 95e02160acd8051bc2496a2eb495db558b8bbad6757416bf88f39a0506de555b
  accessed_at: '2026-12-18T14:03:52.021443Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/s41598-023-39267-3
  locator: Soil water content methods p. 3, Results pp. 4–5, Figure 1a p. 5
  summary: Figure 1a shows the weekly and ambient schedules in one meadow. In June
    the plotted weekly/ambient means were about 0.47/0.30 and in October about 0.36/0.15
    on the published soil-water-content scale. The Methods specify in situ measurements
    during soil sampling at 0–10 and 10–20 cm. The figure shows one bar per schedule
    and month, omits the depth breakdown, and prints the unit as m/m³. The Results
    report an overall increase with rainfall frequency (P < 0.05). They give no June-
    or October-specific pairwise P values.
  snapshot_sha256: 95e02160acd8051bc2496a2eb495db558b8bbad6757416bf88f39a0506de555b
  accessed_at: '2026-12-18T14:03:52.021443Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gahai-wet-meadow-soil-water-and-bulk-density/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gahai-wet-meadow-soil-water-and-bulk-density/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gahai-wet-meadow-soil-water-and-bulk-density/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical responses of wet meadow soil to supplemental watering
  outcome: supported
  summary: 'Table 1 gives dry bulk density, in g/cm³ (mean ± SE): ambient 1.41 ± 0.00
    (A), every four weeks 1.38 ± 0.01 (A), every three weeks 1.32 ± 0.02 (B), every
    two weeks 1.19 ± 0.01 (C), and weekly 1.02 ± 0.02 (D). Different letters denote
    P < 0.05. Ambient and four-weekly plots share a group. The authors oven-dried
    intact ring samples and reported one value per schedule. They did not give the
    ring count, collection date or depth for this table. Figure 1a shows the weekly
    and ambient schedules in one meadow. In June the plotted weekly/ambient means
    were about 0.47/0.30 and in October about 0.36/0.15 on the published soil-water-content
    scale. The Methods specify in situ measurements during soil sampling at 0–10 and
    10–20 cm. The figure shows one bar per schedule and month, omits the depth breakdown,
    and prints the unit as m/m³. The Results report an overall increase with rainfall
    frequency (P < 0.05). They give no June- or October-specific pairwise P values.'
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: gahai-wet-meadow-soil-water-and-bulk-density
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The Gahai graph omits two directly measured wet-meadow soil responses
  description: Weekly watering yielded higher field soil water readings in June and
    October and lower dry bulk density than ambient rainfall. Four-weekly watering
    and ambient rainfall had indistinguishable bulk densities.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field soil water measurements and ring-core dry bulk density to
    the Gahai rainfall graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three existing graphs, all four original Gahai edges and earlier
    event history.
  - Keep the measured density, including the four-weekly null, distinct from the monthly
    water readings.
  - Preserve the published units, two measured depths, three treatment plots and lack
    of date-specific significance tests.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
limitations:
- Rainfall frequency and total applied water co-varied in one field season. Assignment
  randomization and independent ring-core counts were unspecified.
- The soil water panel does not specify how its two measured depths enter the plotted
  means.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T132752Z-gahai-reserve-meadow-soil-rainfall
  relationship: Adds the primary paper’s physical soil measurements to the previously
    assessed nitrogen comparisons.
```
