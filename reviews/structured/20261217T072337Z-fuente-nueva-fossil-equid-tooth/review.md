# Geochemical evidence for redistribution of uranium in a fossil equid premolar

- Review: 20261217T072337Z-fuente-nueva-fossil-equid-tooth
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:20:14.071967Z
- Finished UTC: 2026-12-17T07:23:37.671380Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ± 8 µg/g in upper, middle and basal sections, respectively. The corresponding cement values were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize spatial variation within mapped tissue from a single tooth. In area C of the upper section, the mapped dentine near the pulp cavity showed about 20 µg U/g and a thorium-230/uranium-234 activity ratio of about 1.77, compared with about 45 µg U/g and 1.20 in nearby dentine. The authors interpreted this paired spatial change as evidence of localized uranium loss during burial.

## Scope And Provenance

The authors mapped three sections of one Early Pleistocene fossil premolar. The first was about 1 cm below the chewing surface. The other two were spaced at about 1 cm intervals farther down the tooth. Each map covered a lingual enamel lobe and adjacent dentine and cement.

Selection: GOLD placed a single zero-count tooth category beneath fossilized mammalian remains. Duval et al. identified FN0306 as an Equus altidens premolar recovered from Assemblage IV at Fuente Nueva-3, below the upper archaeological level in the Guadix-Baza Basin in Spain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdab849ba0 | data/habitats/host_associated/tooth__6bf2724a.yaml | generated | Tooth |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdab849ba0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdab849ba0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdab849ba0 | The native validation passed. |

## Scientific And Domain Assessments

### Within-tooth uranium gradients and localized evidence for loss near the pulp cavity

evidence: supported. Targets: habitatmech:GOLD.cdab849ba0.

The spatial measurements document variation within one tooth. Inferred uranium removal, its timing and transport through the pulp cavity were not observed over time. The authors could not reconstruct an unambiguous uptake history or derive a uranium-series age for this specimen.

## Findings

### F1: The mammalian fossil tooth record lacks the measured gradients and evidence for local uranium loss in FN0306

minor / open / confirmed; issue key: fuente-nueva-fossil-equid-tooth.

Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ± 8 µg/g in upper, middle and basal sections, respectively. The corresponding cement values were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize spatial variation within mapped tissue from a single tooth. In area C of the upper section, the mapped dentine near the pulp cavity showed about 20 µg U/g and a thorium-230/uranium-234 activity ratio of about 1.77, compared with about 45 µg U/g and 1.20 in nearby dentine. The authors interpreted this paired spatial change as evidence of localized uranium loss during burial.

## Recommended Actions And Acceptance Checks

### ACT1

Add the tissue-specific uranium profiles and the qualified inference of local uranium loss in FN0306.

- Identify the numbered fossil tooth and its stratigraphic provenance.
- Report tissue concentrations, section order, units and the spatial meaning of the standard deviations.
- Distinguish the observed local concentration and activity ratios from the authors’ leaching interpretation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD 6428 | supports | The generic record label is Tooth. Its GOLD source path selects a mammalian fossil tooth. The frozen node has no direct organism counts or specimen accession; FN0306 is an independent field example. |
| E2 | https://doi.org/10.1016/j.quageo.2011.04.002; Sections 2–3 and Figure 2 | supports | The authors mapped three sections of one Early Pleistocene fossil premolar. The first was about 1 cm below the chewing surface. The other two were spaced at about 1 cm intervals farther down the tooth. Each map covered a lingual enamel lobe and adjacent dentine and cement. |
| E3 | https://doi.org/10.1016/j.quageo.2011.04.002; Table 1 and Figure 3 | supports | Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ± 8 µg/g in upper, middle and basal sections, respectively. The corresponding cement values were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize spatial variation within mapped tissue from a single tooth. |
| E4 | https://doi.org/10.1016/j.quageo.2011.04.002; Section 4.1 and Figure 4C | supports | In area C of the upper section, the mapped dentine near the pulp cavity showed about 20 µg U/g and a thorium-230/uranium-234 activity ratio of about 1.77, compared with about 45 µg U/g and 1.20 in nearby dentine. The authors interpreted this paired spatial change as evidence of localized uranium loss during burial. The spatial measurements document variation within one tooth. Inferred uranium removal, its timing and transport through the pulp cavity were not observed over time. The authors could not reconstruct an unambiguous uptake history or derive a uranium-series age for this specimen. |

## Limits And Additional Notes

- The generic record label is Tooth. Its GOLD source path selects a mammalian fossil tooth. The frozen node has no direct organism counts or specimen accession; FN0306 is an independent field example.
- The spatial measurements document variation within one tooth. Inferred uranium removal, its timing and transport through the pulp cavity were not observed over time. The authors could not reconstruct an unambiguous uptake history or derive a uranium-series age for this specimen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T072337Z-fuente-nueva-fossil-equid-tooth
kind: record
repository: CultureBotAI/HabitatMech
title: Geochemical evidence for redistribution of uranium in a fossil equid premolar
started_at: '2026-12-17T07:20:14.071967Z'
finished_at: '2026-12-17T07:23:37.671380Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second reader independently checked the Table 1 concentration
    and activity means, their tissue-specific spatial standard deviations, and the
    distinction from values for the central part of the dentine in Figure 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ± 8 µg/g
  in upper, middle and basal sections, respectively. The corresponding cement values
  were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize spatial variation
  within mapped tissue from a single tooth. In area C of the upper section, the mapped
  dentine near the pulp cavity showed about 20 µg U/g and a thorium-230/uranium-234
  activity ratio of about 1.77, compared with about 45 µg U/g and 1.20 in nearby dentine.
  The authors interpreted this paired spatial change as evidence of localized uranium
  loss during burial.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/tooth__6bf2724a.yaml
    sha256: 5bf3768c2da64a3e4851ab9a53e11e942f1cbd7127be402334ab68d2cf3a0e9f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
targets:
- target_id: habitatmech:GOLD.cdab849ba0
  label: Tooth
  path: data/habitats/host_associated/tooth__6bf2724a.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tooth__6bf2724a.yaml
    role: Authoritative study graph
scope:
  description: The authors mapped three sections of one Early Pleistocene fossil premolar.
    The first was about 1 cm below the chewing surface. The other two were spaced
    at about 1 cm intervals farther down the tooth. Each map covered a lingual enamel
    lobe and adjacent dentine and cement.
  selection: GOLD placed a single zero-count tooth category beneath fossilized mammalian
    remains. Duval et al. identified FN0306 as an Equus altidens premolar recovered
    from Assemblage IV at Fuente Nueva-3, below the upper archaeological level in
    the Guadix-Baza Basin in Spain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdab849ba0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD 6428
  summary: The generic record label is Tooth. Its GOLD source path selects a mammalian
    fossil tooth. The frozen node has no direct organism counts or specimen accession;
    FN0306 is an independent field example.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T07:23:37.671380Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.quageo.2011.04.002
  locator: Sections 2–3 and Figure 2
  summary: The authors mapped three sections of one Early Pleistocene fossil premolar.
    The first was about 1 cm below the chewing surface. The other two were spaced
    at about 1 cm intervals farther down the tooth. Each map covered a lingual enamel
    lobe and adjacent dentine and cement.
  snapshot_sha256: de60c9a6eb47623a7571fd152e5a0e67fcb681f7f019fd06259af0541881b388
  accessed_at: '2026-12-17T07:23:37.671380Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.quageo.2011.04.002
  locator: Table 1 and Figure 3
  summary: Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ± 8 µg/g
    in upper, middle and basal sections, respectively. The corresponding cement values
    were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize spatial
    variation within mapped tissue from a single tooth.
  snapshot_sha256: de60c9a6eb47623a7571fd152e5a0e67fcb681f7f019fd06259af0541881b388
  accessed_at: '2026-12-17T07:23:37.671380Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.quageo.2011.04.002
  locator: Section 4.1 and Figure 4C
  summary: In area C of the upper section, the mapped dentine near the pulp cavity
    showed about 20 µg U/g and a thorium-230/uranium-234 activity ratio of about 1.77,
    compared with about 45 µg U/g and 1.20 in nearby dentine. The authors interpreted
    this paired spatial change as evidence of localized uranium loss during burial.
    The spatial measurements document variation within one tooth. Inferred uranium
    removal, its timing and transport through the pulp cavity were not observed over
    time. The authors could not reconstruct an unambiguous uptake history or derive
    a uranium-series age for this specimen.
  snapshot_sha256: de60c9a6eb47623a7571fd152e5a0e67fcb681f7f019fd06259af0541881b388
  accessed_at: '2026-12-17T07:23:37.671380Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/tooth__6bf2724a.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fuente-nueva-fossil-equid-tooth/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fuente-nueva-fossil-equid-tooth/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fuente-nueva-fossil-equid-tooth/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-tooth uranium gradients and localized evidence for loss near the pulp
    cavity
  outcome: supported
  summary: The spatial measurements document variation within one tooth. Inferred
    uranium removal, its timing and transport through the pulp cavity were not observed
    over time. The authors could not reconstruct an unambiguous uptake history or
    derive a uranium-series age for this specimen.
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: fuente-nueva-fossil-equid-tooth
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mammalian fossil tooth record lacks the measured gradients and evidence
    for local uranium loss in FN0306
  description: Uranium concentration in dentine averaged 46 ± 13, 34 ± 8 and 31 ±
    8 µg/g in upper, middle and basal sections, respectively. The corresponding cement
    values were 33 ± 9, 27 ± 9 and 21 ± 9 µg/g. The standard deviations summarize
    spatial variation within mapped tissue from a single tooth. In area C of the upper
    section, the mapped dentine near the pulp cavity showed about 20 µg U/g and a
    thorium-230/uranium-234 activity ratio of about 1.77, compared with about 45 µg
    U/g and 1.20 in nearby dentine. The authors interpreted this paired spatial change
    as evidence of localized uranium loss during burial.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tooth__6bf2724a.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the tissue-specific uranium profiles and the qualified inference
    of local uranium loss in FN0306.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the numbered fossil tooth and its stratigraphic provenance.
  - Report tissue concentrations, section order, units and the spatial meaning of
    the standard deviations.
  - Distinguish the observed local concentration and activity ratios from the authors’
    leaching interpretation.
  target_ids:
  - habitatmech:GOLD.cdab849ba0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tooth__6bf2724a.yaml
    role: Authoritative study graph
limitations:
- The generic record label is Tooth. Its GOLD source path selects a mammalian fossil
  tooth. The frozen node has no direct organism counts or specimen accession; FN0306
  is an independent field example.
- The spatial measurements document variation within one tooth. Inferred uranium removal,
  its timing and transport through the pulp cavity were not observed over time. The
  authors could not reconstruct an unambiguous uptake history or derive a uranium-series
  age for this specimen.
related_reviews: []
```
