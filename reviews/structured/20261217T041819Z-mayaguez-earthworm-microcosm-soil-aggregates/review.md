# Maize leaves and earthworm abundance changed aggregate size in microcosm soil from Mayagüez

- Review: 20261217T041819Z-mayaguez-earthworm-microcosm-soil-aggregates
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T04:13:15.528488Z
- Finished UTC: 2026-12-17T04:18:19.081209Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Maize leaf addition increased the share of soil present as large macroaggregates. Among jars that received leaves, adding three worms produced a larger share of small macroaggregates than adding two worms or none.

## Scope And Provenance

Reconstituted Consumo soil from Alzamora Farm, Mayagüez, in the 20-day jar experiment reported by Morejón and colleagues.

Selection: The material was the soil inside the laboratory microcosms. A separate forest field comparison in the same paper sampled a different experimental system.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e9e484f04b6fd8cd94421cd858910c37a909b1f1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1d707114a | data/habitats/engineered/soil__5796ed83.yaml | generated | microcosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |

## Scientific And Domain Assessments

### Effects of maize leaves and earthworm abundance on aggregate size in jar soils

evidence: supported. Targets: habitatmech:GOLD.b1d707114a.

Morejón and colleagues used surface soil from a secondary forest at Alzamora Farm. Before incubation they passed it through a 250 µm sieve to remove existing macroaggregates. Four replicate jars received each treatment. The treatments included soil alone, soil plus maize leaves, and the same leaf-amended soil with two or three endogeic earthworms. The authors introduced the worms eight days into the 20-day incubation. The mean large-macroaggregate mass proportion was 0.12 with unamended soil and 0.29 with maize leaves alone. These means belonged to different treatment groups in the within-class comparison at P &lt; 0.05. Among leaf-amended jars, small macroaggregates accounted for mean mass proportions of 0.15 with no worms, 0.20 with two and 0.31 with three. The three-worm treatment differed significantly from both other groups at P &lt; 0.05.

## Findings

### F1: Distinct leaf and worm treatments changed the mass distribution of soil aggregates

minor / open / confirmed; issue key: mayaguez-earthworm-microcosm-soil-aggregates.

Morejón and colleagues used surface soil from a secondary forest at Alzamora Farm. Before incubation they passed it through a 250 µm sieve to remove existing macroaggregates. Four replicate jars received each treatment. The treatments included soil alone, soil plus maize leaves, and the same leaf-amended soil with two or three endogeic earthworms. The authors introduced the worms eight days into the 20-day incubation. The mean large-macroaggregate mass proportion was 0.12 with unamended soil and 0.29 with maize leaves alone. These means belonged to different treatment groups in the within-class comparison at P &lt; 0.05. Among leaf-amended jars, small macroaggregates accounted for mean mass proportions of 0.15 with no worms, 0.20 with two and 0.31 with three. The three-worm treatment differed significantly from both other groups at P &lt; 0.05.

## Recommended Actions And Acceptance Checks

### ACT1

Add the leaf-only contrast for large aggregates and the earthworm contrast for small aggregates.

- Compare earthworm numbers only across treatments that all received maize leaves.
- Preserve the preparation of the reconstituted soil, class-specific mass proportions and four replicates per treatment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__5796ed83.yaml; Native identity and source attestation | supports | The material was the soil inside the laboratory microcosms. A separate forest field comparison in the same paper sampled a different experimental system. |
| E2 | https://doi.org/10.46429/jaupr.v108i2.21597; Methods, microcosm experiment, pp. 165–166. | supports | Morejón and colleagues used surface soil from a secondary forest at Alzamora Farm. Before incubation they passed it through a 250 µm sieve to remove existing macroaggregates. Four replicate jars received each treatment. |
| E3 | https://doi.org/10.46429/jaupr.v108i2.21597; Methods, four microcosm treatments and timing, pp. 165–166. | supports | The treatments included soil alone, soil plus maize leaves, and the same leaf-amended soil with two or three endogeic earthworms. The authors introduced the worms eight days into the 20-day incubation. |
| E4 | https://doi.org/10.46429/jaupr.v108i2.21597; Table 7, p. 175, large macroaggregates, treatments I and II. | supports | The mean large-macroaggregate mass proportion was 0.12 with unamended soil and 0.29 with maize leaves alone. These means belonged to different treatment groups in the within-class comparison at P &lt; 0.05. |
| E5 | https://doi.org/10.46429/jaupr.v108i2.21597; Table 7, p. 175, small macroaggregates, treatments II–IV. | supports | Among leaf-amended jars, small macroaggregates accounted for mean mass proportions of 0.15 with no worms, 0.20 with two and 0.31 with three. The three-worm treatment differed significantly from both other groups at P &lt; 0.05. |

## Limits And Additional Notes

- Grinding and sieving removed the original macroaggregates. These results describe their formation in experimental jars.
- The Methods identify the added endogeic worms to genus using morphological characteristics.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T041819Z-mayaguez-earthworm-microcosm-soil-aggregates
kind: record
repository: CultureBotAI/HabitatMech
title: Maize leaves and earthworm abundance changed aggregate size in microcosm soil
  from Mayagüez
started_at: '2026-12-17T04:13:15.528488Z'
finished_at: '2026-12-17T04:18:19.081209Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the journal Methods and the treatment order, fraction
    mass units, replicates and horizontal significance letters of Table 7 in the publisher’s
    paper. The local source record contains selected measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Maize leaf addition increased the share of soil present as large macroaggregates.
  Among jars that received leaves, adding three worms produced a larger share of small
  macroaggregates than adding two worms or none.
source:
  git_revision: e9e484f04b6fd8cd94421cd858910c37a909b1f1
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__5796ed83.yaml
    sha256: 9c8fe0ad9da498b1e2a7b662f8d731d4eafad54971e1b8c159514c6b521aebf0
    role: target
  - path: reviews/structured/20261216T111849Z-fraser-microcosm-measurement-types/review.yaml
    sha256: 4cc855dc8561da4beef3e3a3e16b0eb2d54a18bea3b4add0f94919dd51adcc78
    role: context
targets:
- target_id: habitatmech:GOLD.b1d707114a
  label: microcosm soil
  path: data/habitats/engineered/soil__5796ed83.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
scope:
  description: Reconstituted Consumo soil from Alzamora Farm, Mayagüez, in the 20-day
    jar experiment reported by Morejón and colleagues.
  selection: The material was the soil inside the laboratory microcosms. A separate
    forest field comparison in the same paper sampled a different experimental system.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1d707114a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__5796ed83.yaml
  locator: Native identity and source attestation
  summary: The material was the soil inside the laboratory microcosms. A separate
    forest field comparison in the same paper sampled a different experimental system.
  snapshot_sha256: 9c8fe0ad9da498b1e2a7b662f8d731d4eafad54971e1b8c159514c6b521aebf0
  accessed_at: '2026-12-17T04:18:19.081209Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.46429/jaupr.v108i2.21597
  locator: Methods, microcosm experiment, pp. 165–166.
  summary: Morejón and colleagues used surface soil from a secondary forest at Alzamora
    Farm. Before incubation they passed it through a 250 µm sieve to remove existing
    macroaggregates. Four replicate jars received each treatment.
  snapshot_sha256: d517ad0aa1c84202ca1c1aa47e30a436b73c5515f27cd035cb5ea9cd1e218406
  accessed_at: '2026-12-17T04:18:19.081209Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.46429/jaupr.v108i2.21597
  locator: Methods, four microcosm treatments and timing, pp. 165–166.
  summary: The treatments included soil alone, soil plus maize leaves, and the same
    leaf-amended soil with two or three endogeic earthworms. The authors introduced
    the worms eight days into the 20-day incubation.
  snapshot_sha256: d517ad0aa1c84202ca1c1aa47e30a436b73c5515f27cd035cb5ea9cd1e218406
  accessed_at: '2026-12-17T04:18:19.081209Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.46429/jaupr.v108i2.21597
  locator: Table 7, p. 175, large macroaggregates, treatments I and II.
  summary: The mean large-macroaggregate mass proportion was 0.12 with unamended soil
    and 0.29 with maize leaves alone. These means belonged to different treatment
    groups in the within-class comparison at P < 0.05.
  snapshot_sha256: d517ad0aa1c84202ca1c1aa47e30a436b73c5515f27cd035cb5ea9cd1e218406
  accessed_at: '2026-12-17T04:18:19.081209Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.46429/jaupr.v108i2.21597
  locator: Table 7, p. 175, small macroaggregates, treatments II–IV.
  summary: Among leaf-amended jars, small macroaggregates accounted for mean mass
    proportions of 0.15 with no worms, 0.20 with two and 0.31 with three. The three-worm
    treatment differed significantly from both other groups at P < 0.05.
  snapshot_sha256: d517ad0aa1c84202ca1c1aa47e30a436b73c5515f27cd035cb5ea9cd1e218406
  accessed_at: '2026-12-17T04:18:19.081209Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5796ed83.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mayaguez-earthworm-microcosm-soil-aggregates/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mayaguez-earthworm-microcosm-soil-aggregates/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mayaguez-earthworm-microcosm-soil-aggregates/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of maize leaves and earthworm abundance on aggregate size in jar
    soils
  outcome: supported
  summary: Morejón and colleagues used surface soil from a secondary forest at Alzamora
    Farm. Before incubation they passed it through a 250 µm sieve to remove existing
    macroaggregates. Four replicate jars received each treatment. The treatments included
    soil alone, soil plus maize leaves, and the same leaf-amended soil with two or
    three endogeic earthworms. The authors introduced the worms eight days into the
    20-day incubation. The mean large-macroaggregate mass proportion was 0.12 with
    unamended soil and 0.29 with maize leaves alone. These means belonged to different
    treatment groups in the within-class comparison at P < 0.05. Among leaf-amended
    jars, small macroaggregates accounted for mean mass proportions of 0.15 with no
    worms, 0.20 with two and 0.31 with three. The three-worm treatment differed significantly
    from both other groups at P < 0.05.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mayaguez-earthworm-microcosm-soil-aggregates
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Distinct leaf and worm treatments changed the mass distribution of soil aggregates
  description: Morejón and colleagues used surface soil from a secondary forest at
    Alzamora Farm. Before incubation they passed it through a 250 µm sieve to remove
    existing macroaggregates. Four replicate jars received each treatment. The treatments
    included soil alone, soil plus maize leaves, and the same leaf-amended soil with
    two or three endogeic earthworms. The authors introduced the worms eight days
    into the 20-day incubation. The mean large-macroaggregate mass proportion was
    0.12 with unamended soil and 0.29 with maize leaves alone. These means belonged
    to different treatment groups in the within-class comparison at P < 0.05. Among
    leaf-amended jars, small macroaggregates accounted for mean mass proportions of
    0.15 with no worms, 0.20 with two and 0.31 with three. The three-worm treatment
    differed significantly from both other groups at P < 0.05.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the leaf-only contrast for large aggregates and the earthworm contrast
    for small aggregates.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare earthworm numbers only across treatments that all received maize leaves.
  - Preserve the preparation of the reconstituted soil, class-specific mass proportions
    and four replicates per treatment.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
limitations:
- Grinding and sieving removed the original macroaggregates. These results describe
  their formation in experimental jars.
- The Methods identify the added endogeic worms to genus using morphological characteristics.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T111849Z-fraser-microcosm-measurement-types
  relationship: The prior microcosm study measured a carbon dioxide pulse after rewetting
    soil. These jar comparisons measure aggregate formation after leaf amendment and
    addition of endogeic earthworms.
```
