# Nitrogen and phosphorus removal in Madison laboratory and pilot wastewater systems

- Review: 20261219T150449Z-nutrient-removal-wastewater-and-liquid-source-check
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:01:31.144675Z
- Finished UTC: 2026-12-19T15:04:49.061910Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Filtered water in both systems showed a rise and subsequent decline in phosphate during a treatment cycle. Over their respective monitoring periods, the laboratory and pilot systems removed similar mean fractions of phosphorus and different mean fractions of nitrogen.

## Scope And Provenance

Liquid nutrient concentrations in two separately monitored wastewater systems and their corresponding long-term removal percentages.

Selection: GOLD preserved three node IDs for this nutrient-removal wastewater path and zero linked samples, studies or organisms in the frozen release. A later export records four activated-sludge samples from a single Madison laboratory system. All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218, -478 and -671 samples in that system and the separate day-305 pilot sample. Their §2.3 identifies filtered mixed liquor and effluent as the material assayed for water chemistry.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a18a70ae30 | data/habitats/engineered/nutrient_removal.yaml | generated | biological nutrient removal wastewater |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a18a70ae30 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a18a70ae30 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a18a70ae30 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen and phosphorus removal in Madison laboratory and pilot wastewater systems

evidence: supported. Targets: habitatmech:GOLD.a18a70ae30.

The Madison laboratory system received synthetic wastewater. Section 2.3 describes laboratory analysis of filtered mixed liquor and effluent for dissolved phosphorus and nitrogen compounds. Repeated observations came from this one vessel. In the day-909 laboratory cycle, dissolved orthophosphate rose to approximately 41 mg P/L and then fell to near zero in the water (Fig. 1A). This is one representative cycle. Section 3.1 also reports that the added acetate disappeared from the liquid within an hour. Across two years of monitoring the laboratory system, measured influent and effluent water chemistry gave mean nitrogen removal of 93 ± 9% and phosphorus removal of 95 ± 10% (§3.1). The paper does not specify a sample count or dispersion convention for these two percentages. A separate pilot system received primary effluent from the Nine Springs municipal wastewater treatment plant in Madison, supplemented with acetate. Its water samples were analyzed separately (§§2.2–2.3). The study followed one pilot system. During the day-555 pilot cycle, phosphate reached approximately 21 mg P/L and fell to near zero. Nitrate rose to about 7.5 mg N/L toward the end of the same cycle (Fig. 1B). The plotted concentrations are repeated water observations. The pilot system removed an average of 42 ± 15% of nitrogen and 91 ± 15% of phosphorus during the reported monitoring period (§3.2). Feedstock and system scale differed from the laboratory system. The original gives no independent replicate system at either scale.

## Findings

### F1: The nutrient-removal wastewater record has no graph of measurements on the liquid

minor / open / confirmed; issue key: nutrient-removal-wastewater-and-liquid-source-check.

Liquid nutrient concentrations in two separately monitored wastewater systems and their corresponding long-term removal percentages.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured liquid phosphate profiles and system-specific nutrient removal results.

- Keep the deposited sludge and separately measured water distinct.
- Check both systems’ measured nitrogen and phosphorus values and the representative liquid concentration profiles.
- Retain the two system denominators and feedstock difference.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/nutrient_removal.yaml; GOLD exact path with three node IDs | supports | GOLD preserved three node IDs for this nutrient-removal wastewater path and zero linked samples, studies or organisms in the frozen release. A later export records four activated-sludge samples from a single Madison laboratory system. All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218, -478 and -671 samples in that system and the separate day-305 pilot sample. Their §2.3 identifies filtered mixed liquor and effluent as the material assayed for water chemistry. |
| E2 | PMID:27340814; Camejo et al. §§2.2–2.3 and 3.1–3.2, Fig. 1, reproduced in the author’s thesis ch. 2, Fig. 2-1, printed p. 38 | supports | The Madison laboratory system received synthetic wastewater. Section 2.3 describes laboratory analysis of filtered mixed liquor and effluent for dissolved phosphorus and nitrogen compounds. Repeated observations came from this one vessel. In the day-909 laboratory cycle, dissolved orthophosphate rose to approximately 41 mg P/L and then fell to near zero in the water (Fig. 1A). This is one representative cycle. Section 3.1 also reports that the added acetate disappeared from the liquid within an hour. Across two years of monitoring the laboratory system, measured influent and effluent water chemistry gave mean nitrogen removal of 93 ± 9% and phosphorus removal of 95 ± 10% (§3.1). The paper does not specify a sample count or dispersion convention for these two percentages. A separate pilot system received primary effluent from the Nine Springs municipal wastewater treatment plant in Madison, supplemented with acetate. Its water samples were analyzed separately (§§2.2–2.3). The study followed one pilot system. During the day-555 pilot cycle, phosphate reached approximately 21 mg P/L and fell to near zero. Nitrate rose to about 7.5 mg N/L toward the end of the same cycle (Fig. 1B). The plotted concentrations are repeated water observations. The pilot system removed an average of 42 ± 15% of nitrogen and 91 ± 15% of phosphorus during the reported monitoring period (§3.2). Feedstock and system scale differed from the laboratory system. The original gives no independent replicate system at either scale. |
| E3 | https://www.ebi.ac.uk/ena/browser/view/SRP075714; Sample aliases for days 100, 218, 478 and 671 in the laboratory system, and 305 in the pilot system | supports | GOLD preserved three node IDs for this nutrient-removal wastewater path and zero linked samples, studies or organisms in the frozen release. A later export records four activated-sludge samples from a single Madison laboratory system. All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218, -478 and -671 samples in that system and the separate day-305 pilot sample. Their §2.3 identifies filtered mixed liquor and effluent as the material assayed for water chemistry. |

## Limits And Additional Notes

- The two water streams differed in source and were studied in one vessel apiece. The percentages are repeated observations of each system and do not establish a scale effect. The manuscript does not label their uncertainty convention or give the exact count of influent and effluent water samples.
- The day-909 and day-555 series are the respective representative laboratory and pilot cycles. They differ from the archiving dates of activated sludge. A liquid concentration is assigned only to an actual water assay.
- Original Figure 1 is reproduced as Figure 2-1 of the first author’s dissertation. Laboratory orthophosphate, pilot orthophosphate and pilot nitrate values are visual approximations. The published corrigendum DOI 10.1016/j.watres.2017.10.056 corrects a funding number.
- The existing decision and definition notes cite PMID 25852659, a review of biofouling materials, and DOI 10.3389/fmicb.2015.00232, a study of viral membrane binding. Neither paper documents nutrient-removal wastewater. The Madison comparison establishes simultaneous water nitrogen and phosphorus removal. The individual pathways named in the broad habitat definition are outside the measured liquid outcomes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T150449Z-nutrient-removal-wastewater-and-liquid-source-check
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen and phosphorus removal in Madison laboratory and pilot wastewater
  systems
started_at: '2026-12-19T15:01:31.144675Z'
finished_at: '2026-12-19T15:04:49.061910Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A separate reader checked both original system-level comparisons
    and the representative liquid phosphate profiles.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Filtered water in both systems showed a rise and subsequent decline in phosphate
  during a treatment cycle. Over their respective monitoring periods, the laboratory
  and pilot systems removed similar mean fractions of phosphorus and different mean
  fractions of nitrogen.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/nutrient_removal.yaml
    sha256: 7b01c5f196680e8ba32f09b579016f34152cca7af23ba55059f38e7a7d7c0483
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.a18a70ae30
  label: biological nutrient removal wastewater
  path: data/habitats/engineered/nutrient_removal.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nutrient_removal.yaml
    role: Authoritative study graph
scope:
  description: Liquid nutrient concentrations in two separately monitored wastewater
    systems and their corresponding long-term removal percentages.
  selection: GOLD preserved three node IDs for this nutrient-removal wastewater path
    and zero linked samples, studies or organisms in the frozen release. A later export
    records four activated-sludge samples from a single Madison laboratory system.
    All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218,
    -478 and -671 samples in that system and the separate day-305 pilot sample. Their
    §2.3 identifies filtered mixed liquor and effluent as the material assayed for
    water chemistry.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a18a70ae30
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/nutrient_removal.yaml
  locator: GOLD exact path with three node IDs
  summary: GOLD preserved three node IDs for this nutrient-removal wastewater path
    and zero linked samples, studies or organisms in the frozen release. A later export
    records four activated-sludge samples from a single Madison laboratory system.
    All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218,
    -478 and -671 samples in that system and the separate day-305 pilot sample. Their
    §2.3 identifies filtered mixed liquor and effluent as the material assayed for
    water chemistry.
  snapshot_sha256: 7b01c5f196680e8ba32f09b579016f34152cca7af23ba55059f38e7a7d7c0483
  accessed_at: '2026-12-19T15:04:49.061910Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:27340814
  locator: Camejo et al. §§2.2–2.3 and 3.1–3.2, Fig. 1, reproduced in the author’s
    thesis ch. 2, Fig. 2-1, printed p. 38
  summary: The Madison laboratory system received synthetic wastewater. Section 2.3
    describes laboratory analysis of filtered mixed liquor and effluent for dissolved
    phosphorus and nitrogen compounds. Repeated observations came from this one vessel.
    In the day-909 laboratory cycle, dissolved orthophosphate rose to approximately
    41 mg P/L and then fell to near zero in the water (Fig. 1A). This is one representative
    cycle. Section 3.1 also reports that the added acetate disappeared from the liquid
    within an hour. Across two years of monitoring the laboratory system, measured
    influent and effluent water chemistry gave mean nitrogen removal of 93 ± 9% and
    phosphorus removal of 95 ± 10% (§3.1). The paper does not specify a sample count
    or dispersion convention for these two percentages. A separate pilot system received
    primary effluent from the Nine Springs municipal wastewater treatment plant in
    Madison, supplemented with acetate. Its water samples were analyzed separately
    (§§2.2–2.3). The study followed one pilot system. During the day-555 pilot cycle,
    phosphate reached approximately 21 mg P/L and fell to near zero. Nitrate rose
    to about 7.5 mg N/L toward the end of the same cycle (Fig. 1B). The plotted concentrations
    are repeated water observations. The pilot system removed an average of 42 ± 15%
    of nitrogen and 91 ± 15% of phosphorus during the reported monitoring period (§3.2).
    Feedstock and system scale differed from the laboratory system. The original gives
    no independent replicate system at either scale.
  snapshot_sha256: 47723b5665821a544bd59e956b55314501f13f617206c88bfa6c39b0d613ad3d
  accessed_at: '2026-12-19T15:04:49.061910Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/ena/browser/view/SRP075714
  locator: Sample aliases for days 100, 218, 478 and 671 in the laboratory system,
    and 305 in the pilot system
  summary: GOLD preserved three node IDs for this nutrient-removal wastewater path
    and zero linked samples, studies or organisms in the frozen release. A later export
    records four activated-sludge samples from a single Madison laboratory system.
    All four aliases match the authors’ archive. Camejo et al. (§2.10) name the day-218,
    -478 and -671 samples in that system and the separate day-305 pilot sample. Their
    §2.3 identifies filtered mixed liquor and effluent as the material assayed for
    water chemistry.
  snapshot_sha256: a1a0388791b5b4a5f1c392216ab8bcc1322bfa2d5e1e0f2a4dd6f0079e01f8b9
  accessed_at: '2026-12-19T15:04:49.061910Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/nutrient_removal.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/nutrient-removal-wastewater-and-liquid-source-check/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/nutrient-removal-wastewater-and-liquid-source-check/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/nutrient-removal-wastewater-and-liquid-source-check/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen and phosphorus removal in Madison laboratory and pilot wastewater
    systems
  outcome: supported
  summary: The Madison laboratory system received synthetic wastewater. Section 2.3
    describes laboratory analysis of filtered mixed liquor and effluent for dissolved
    phosphorus and nitrogen compounds. Repeated observations came from this one vessel.
    In the day-909 laboratory cycle, dissolved orthophosphate rose to approximately
    41 mg P/L and then fell to near zero in the water (Fig. 1A). This is one representative
    cycle. Section 3.1 also reports that the added acetate disappeared from the liquid
    within an hour. Across two years of monitoring the laboratory system, measured
    influent and effluent water chemistry gave mean nitrogen removal of 93 ± 9% and
    phosphorus removal of 95 ± 10% (§3.1). The paper does not specify a sample count
    or dispersion convention for these two percentages. A separate pilot system received
    primary effluent from the Nine Springs municipal wastewater treatment plant in
    Madison, supplemented with acetate. Its water samples were analyzed separately
    (§§2.2–2.3). The study followed one pilot system. During the day-555 pilot cycle,
    phosphate reached approximately 21 mg P/L and fell to near zero. Nitrate rose
    to about 7.5 mg N/L toward the end of the same cycle (Fig. 1B). The plotted concentrations
    are repeated water observations. The pilot system removed an average of 42 ± 15%
    of nitrogen and 91 ± 15% of phosphorus during the reported monitoring period (§3.2).
    Feedstock and system scale differed from the laboratory system. The original gives
    no independent replicate system at either scale.
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: nutrient-removal-wastewater-and-liquid-source-check
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The nutrient-removal wastewater record has no graph of measurements on the
    liquid
  description: Liquid nutrient concentrations in two separately monitored wastewater
    systems and their corresponding long-term removal percentages.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nutrient_removal.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured liquid phosphate profiles and system-specific nutrient
    removal results.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the deposited sludge and separately measured water distinct.
  - Check both systems’ measured nitrogen and phosphorus values and the representative
    liquid concentration profiles.
  - Retain the two system denominators and feedstock difference.
  target_ids:
  - habitatmech:GOLD.a18a70ae30
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nutrient_removal.yaml
    role: Authoritative study graph
limitations:
- The two water streams differed in source and were studied in one vessel apiece.
  The percentages are repeated observations of each system and do not establish a
  scale effect. The manuscript does not label their uncertainty convention or give
  the exact count of influent and effluent water samples.
- The day-909 and day-555 series are the respective representative laboratory and
  pilot cycles. They differ from the archiving dates of activated sludge. A liquid
  concentration is assigned only to an actual water assay.
- Original Figure 1 is reproduced as Figure 2-1 of the first author’s dissertation.
  Laboratory orthophosphate, pilot orthophosphate and pilot nitrate values are visual
  approximations. The published corrigendum DOI 10.1016/j.watres.2017.10.056 corrects
  a funding number.
- The existing decision and definition notes cite PMID 25852659, a review of biofouling
  materials, and DOI 10.3389/fmicb.2015.00232, a study of viral membrane binding.
  Neither paper documents nutrient-removal wastewater. The Madison comparison establishes
  simultaneous water nitrogen and phosphorus removal. The individual pathways named
  in the broad habitat definition are outside the measured liquid outcomes.
related_reviews: []
```
