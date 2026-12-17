# Fate of xylene carbon in experimentally contaminated Nixon sandy loam

- Review: 20261217T132011Z-nixon-soil-xylene-isomer-carbon-fate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:18:26.626312Z
- Finished UTC: 2026-12-17T13:20:11.798270Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nixon sandy loam mineralized added xylene under laboratory conditions. When para-xylene was one component of a solvent mixture, a smaller fraction of its carbon reached carbon dioxide and a larger fraction was recovered in soil humus.

## Scope And Provenance

A laboratory comparison in soil collected from a New Jersey lawn and subsequently dosed with xylene.

Selection: The ENVO record includes a GOLD source path for contaminated soil in a soil microcosm. The Nixon soil met this description after dosing in the laboratory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8b34f5e0ffd3947f7e75efbbc9c32ac02c917c8a.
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

### Partition of xylene carbon between carbon dioxide and soil humus

evidence: supported. Targets: ENVO:00002116.

Tsao and colleagues collected Nixon sandy loam from a lawn at the New Jersey Agricultural Experiment Station. They added labeled solvent in the laboratory. The source lawn had no known history of hydrocarbon exposure. In soil dosed with either xylene isomer alone, vapor depletion approached completion by day 13 and solvent-derived carbon dioxide was detected. Abiotic controls yielded no measurable labeled carbon dioxide. Figure 2 reports means and standard deviations for three active samples. The abiotic controls were unreplicated. At the same total solvent loading, each component of the three-solvent mixture had one-third the single-solvent dose. With benzene and toluene present, 38% of applied para-xylene radiocarbon was recovered as carbon dioxide, a lower fraction than for para-xylene alone. After four weeks a larger share of para-xylene carbon was recovered in the soil humus fraction from the mixture than from the single-solvent treatment. The authors measured the distribution of radiocarbon and proposed a mechanism for its incorporation.

## Findings

### F1: A controlled experiment followed xylene-derived carbon into carbon dioxide and soil humus

minor / open / confirmed; issue key: nixon-soil-xylene-isomer-carbon-fate.

Tsao and colleagues collected Nixon sandy loam from a lawn at the New Jersey Agricultural Experiment Station. They added labeled solvent in the laboratory. The source lawn had no known history of hydrocarbon exposure. In soil dosed with either xylene isomer alone, vapor depletion approached completion by day 13 and solvent-derived carbon dioxide was detected. Abiotic controls yielded no measurable labeled carbon dioxide. Figure 2 reports means and standard deviations for three active samples. The abiotic controls were unreplicated. At the same total solvent loading, each component of the three-solvent mixture had one-third the single-solvent dose. With benzene and toluene present, 38% of applied para-xylene radiocarbon was recovered as carbon dioxide, a lower fraction than for para-xylene alone. After four weeks a larger share of para-xylene carbon was recovered in the soil humus fraction from the mixture than from the single-solvent treatment. The authors measured the distribution of radiocarbon and proposed a mechanism for its incorporation.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured xylene carbon partitioning from the Nixon soil experiment.

- Match the sampled soil, dosing and abiotic controls to the original methods.
- Check the component dose, radiocarbon denominator and soil humus fraction against Figures 2–5.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_soil.yaml; Native identity and source attestation | supports | The ENVO record includes a GOLD source path for contaminated soil in a soil microcosm. The Nixon soil met this description after dosing in the laboratory. |
| E2 | https://doi.org/10.1128/AEM.64.12.4924-4929.1998; Methods, Soil, Incubation and Replication | supports | Tsao and colleagues collected Nixon sandy loam from a lawn at the New Jersey Agricultural Experiment Station. They added labeled solvent in the laboratory. The source lawn had no known history of hydrocarbon exposure. |
| E3 | https://doi.org/10.1128/AEM.64.12.4924-4929.1998; Results, Figure 2 and the preceding paragraph | supports | In soil dosed with either xylene isomer alone, vapor depletion approached completion by day 13 and solvent-derived carbon dioxide was detected. Abiotic controls yielded no measurable labeled carbon dioxide. Figure 2 reports means and standard deviations for three active samples. The abiotic controls were unreplicated. |
| E4 | https://doi.org/10.1128/AEM.64.12.4924-4929.1998; Results, Figure 3, and Table 1 footnote a | supports | At the same total solvent loading, each component of the three-solvent mixture had one-third the single-solvent dose. With benzene and toluene present, 38% of applied para-xylene radiocarbon was recovered as carbon dioxide, a lower fraction than for para-xylene alone. |
| E5 | https://doi.org/10.1128/AEM.64.12.4924-4929.1998; Results, Radiocarbon distribution, Figures 4 and 5 | supports | After four weeks a larger share of para-xylene carbon was recovered in the soil humus fraction from the mixture than from the single-solvent treatment. The authors measured the distribution of radiocarbon and proposed a mechanism for its incorporation. |

## Limits And Additional Notes

- The single-solvent treatments and mixtures had the same total loading and different doses per compound. The experiment cannot isolate a co-solvent effect at a matched para-xylene dose.
- Soil humus was operationally isolated. The mechanism of incorporation was proposed by the authors.
- The source lawn had no known hydrocarbon exposure. This experiment supplies an independent example of the laboratory microcosm category.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T132011Z-nixon-soil-xylene-isomer-carbon-fate
kind: record
repository: CultureBotAI/HabitatMech
title: Fate of xylene carbon in experimentally contaminated Nixon sandy loam
started_at: '2026-12-17T13:18:26.626312Z'
finished_at: '2026-12-17T13:20:11.798270Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the microcosm attestation and compared the radiolabel,
    treatments, mass accounting and controls with the published results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nixon sandy loam mineralized added xylene under laboratory conditions. When
  para-xylene was one component of a solvent mixture, a smaller fraction of its carbon
  reached carbon dioxide and a larger fraction was recovered in soil humus.
source:
  git_revision: 8b34f5e0ffd3947f7e75efbbc9c32ac02c917c8a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_soil.yaml
    sha256: ec02630ec6eda7e423c059e8d31bbb3c96c256adbe150891a42dc50ed3c0899e
    role: target
  - path: reviews/structured/20261216T133112Z-joplin-field-soil-phosphate/review.yaml
    sha256: e20960ce5015657c95858ebc0ec6714fb085d4a2024e516feed59eb196cd30c5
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
  description: A laboratory comparison in soil collected from a New Jersey lawn and
    subsequently dosed with xylene.
  selection: The ENVO record includes a GOLD source path for contaminated soil in
    a soil microcosm. The Nixon soil met this description after dosing in the laboratory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002116
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: The ENVO record includes a GOLD source path for contaminated soil in a
    soil microcosm. The Nixon soil met this description after dosing in the laboratory.
  snapshot_sha256: ec02630ec6eda7e423c059e8d31bbb3c96c256adbe150891a42dc50ed3c0899e
  accessed_at: '2026-12-17T13:20:11.798270Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.12.4924-4929.1998
  locator: Methods, Soil, Incubation and Replication
  summary: Tsao and colleagues collected Nixon sandy loam from a lawn at the New Jersey
    Agricultural Experiment Station. They added labeled solvent in the laboratory.
    The source lawn had no known history of hydrocarbon exposure.
  snapshot_sha256: 1c49b5c27f0cabd445ff08439587f83ed36e927f475de2fbd41049fa74476abf
  accessed_at: '2026-12-17T13:20:11.798270Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.12.4924-4929.1998
  locator: Results, Figure 2 and the preceding paragraph
  summary: In soil dosed with either xylene isomer alone, vapor depletion approached
    completion by day 13 and solvent-derived carbon dioxide was detected. Abiotic
    controls yielded no measurable labeled carbon dioxide. Figure 2 reports means
    and standard deviations for three active samples. The abiotic controls were unreplicated.
  snapshot_sha256: 1c49b5c27f0cabd445ff08439587f83ed36e927f475de2fbd41049fa74476abf
  accessed_at: '2026-12-17T13:20:11.798270Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.12.4924-4929.1998
  locator: Results, Figure 3, and Table 1 footnote a
  summary: At the same total solvent loading, each component of the three-solvent
    mixture had one-third the single-solvent dose. With benzene and toluene present,
    38% of applied para-xylene radiocarbon was recovered as carbon dioxide, a lower
    fraction than for para-xylene alone.
  snapshot_sha256: 1c49b5c27f0cabd445ff08439587f83ed36e927f475de2fbd41049fa74476abf
  accessed_at: '2026-12-17T13:20:11.798270Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.12.4924-4929.1998
  locator: Results, Radiocarbon distribution, Figures 4 and 5
  summary: After four weeks a larger share of para-xylene carbon was recovered in
    the soil humus fraction from the mixture than from the single-solvent treatment.
    The authors measured the distribution of radiocarbon and proposed a mechanism
    for its incorporation.
  snapshot_sha256: 1c49b5c27f0cabd445ff08439587f83ed36e927f475de2fbd41049fa74476abf
  accessed_at: '2026-12-17T13:20:11.798270Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nixon-soil-xylene-isomer-carbon-fate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002116
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nixon-soil-xylene-isomer-carbon-fate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nixon-soil-xylene-isomer-carbon-fate/projected.tsv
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
  topic: Partition of xylene carbon between carbon dioxide and soil humus
  outcome: supported
  summary: Tsao and colleagues collected Nixon sandy loam from a lawn at the New Jersey
    Agricultural Experiment Station. They added labeled solvent in the laboratory.
    The source lawn had no known history of hydrocarbon exposure. In soil dosed with
    either xylene isomer alone, vapor depletion approached completion by day 13 and
    solvent-derived carbon dioxide was detected. Abiotic controls yielded no measurable
    labeled carbon dioxide. Figure 2 reports means and standard deviations for three
    active samples. The abiotic controls were unreplicated. At the same total solvent
    loading, each component of the three-solvent mixture had one-third the single-solvent
    dose. With benzene and toluene present, 38% of applied para-xylene radiocarbon
    was recovered as carbon dioxide, a lower fraction than for para-xylene alone.
    After four weeks a larger share of para-xylene carbon was recovered in the soil
    humus fraction from the mixture than from the single-solvent treatment. The authors
    measured the distribution of radiocarbon and proposed a mechanism for its incorporation.
  target_ids:
  - ENVO:00002116
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: nixon-soil-xylene-isomer-carbon-fate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled experiment followed xylene-derived carbon into carbon dioxide
    and soil humus
  description: Tsao and colleagues collected Nixon sandy loam from a lawn at the New
    Jersey Agricultural Experiment Station. They added labeled solvent in the laboratory.
    The source lawn had no known history of hydrocarbon exposure. In soil dosed with
    either xylene isomer alone, vapor depletion approached completion by day 13 and
    solvent-derived carbon dioxide was detected. Abiotic controls yielded no measurable
    labeled carbon dioxide. Figure 2 reports means and standard deviations for three
    active samples. The abiotic controls were unreplicated. At the same total solvent
    loading, each component of the three-solvent mixture had one-third the single-solvent
    dose. With benzene and toluene present, 38% of applied para-xylene radiocarbon
    was recovered as carbon dioxide, a lower fraction than for para-xylene alone.
    After four weeks a larger share of para-xylene carbon was recovered in the soil
    humus fraction from the mixture than from the single-solvent treatment. The authors
    measured the distribution of radiocarbon and proposed a mechanism for its incorporation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002116
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured xylene carbon partitioning from the Nixon soil experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the sampled soil, dosing and abiotic controls to the original methods.
  - Check the component dose, radiocarbon denominator and soil humus fraction against
    Figures 2–5.
  target_ids:
  - ENVO:00002116
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- The single-solvent treatments and mixtures had the same total loading and different
  doses per compound. The experiment cannot isolate a co-solvent effect at a matched
  para-xylene dose.
- Soil humus was operationally isolated. The mechanism of incorporation was proposed
  by the authors.
- The source lawn had no known hydrocarbon exposure. This experiment supplies an independent
  example of the laboratory microcosm category.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T133112Z-joplin-field-soil-phosphate
  relationship: follows_up
```
