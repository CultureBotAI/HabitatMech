# Wetting of freshly oil-contaminated Purdue loam

- Review: 20261216T140930Z-purdue-oil-loam-wettability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:08:30.467146Z
- Finished UTC: 2026-12-16T14:09:30.685837Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors tested air-dried, sieved loam obtained from Purdue Agronomy within 24 hours of adding 1% motor oil in dichloromethane. The matched comparison used the same soil with dichloromethane alone. The study also included untreated loam. The oil and solvent-only treatments gave mean water-drop penetration times of 3,179 and 22 seconds, respectively. They required 36% and 24% ethanol by volume for rapid penetration. Table 3 assigns distinct groups to the oil and solvent-only treatments for each measure at α = 0.05.

## Scope And Provenance

Assess the fresh-loam experiment and the matched solvent comparator against the native contaminated-loam record.

Selection: The native GOLD path places contaminated soil under loam and records two organism assertions. In the independent Purdue experiment, the source soil contained 50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this material as loam. The frozen inventory gives no specimen-level link to the Purdue material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6df8395f3e | data/habitats/terrestrial/contaminated_loam_soil.yaml | generated | contaminated loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |

## Scientific And Domain Assessments

### Laboratory response of two soil wetting measurements to oil contamination

evidence: supported. Targets: habitatmech:GOLD.6df8395f3e.

The oil and solvent-only treatments gave mean water-drop penetration times of 3,179 and 22 seconds, respectively. They required 36% and 24% ethanol by volume for rapid penetration. Table 3 assigns distinct groups to the oil and solvent-only treatments for each measure at α = 0.05. Each sample contributed the median time of five water drops. The second assay determined the ethanol volume percentage at which a drop penetrated within three seconds. Those two measurements describe resistance to wetting of prepared soil.

## Findings

### F1: The contaminated loam graph lacks a directly measured physical wetting response

minor / open / confirmed; issue key: purdue-oil-loam-wettability.

The existing Zhang graph concerns phenanthrene disappearance and an enzyme assay during nano-biochar treatment. The Purdue study tests how motor oil changes the physical wettability of a distinct loam.

## Recommended Actions And Acceptance Checks

### ACT1

Add the solvent-controlled measurements of water-drop penetration time and ethanol wetting threshold in freshly oil-contaminated Purdue loam.

- Match the soil texture and solvent comparator, both measured values and significance groups, the threshold definition and replication limits.
- Preserve the original graph, events and definition. Verify the native validated canary, evidence, and exact source rows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_loam_soil.yaml; GOLD node 4243 and the existing Zhang nano-biochar study | supports | The native GOLD path places contaminated soil under loam and records two organism assertions. In the independent Purdue experiment, the source soil contained 50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this material as loam. The frozen inventory gives no specimen-level link to the Purdue material. The existing Zhang graph concerns phenanthrene disappearance and an enzyme assay during nano-biochar treatment. The Purdue study tests how motor oil changes the physical wettability of a distinct loam. |
| E2 | PMID:16806619; Cofield et al. §§2.1–2.2 and Table 1, pp. 61–62, freshly contaminated column | supports | The native GOLD path places contaminated soil under loam and records two organism assertions. In the independent Purdue experiment, the source soil contained 50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this material as loam. The frozen inventory gives no specimen-level link to the Purdue material. The authors tested air-dried, sieved loam obtained from Purdue Agronomy within 24 hours of adding 1% motor oil in dichloromethane. The matched comparison used the same soil with dichloromethane alone. The study also included untreated loam. |
| E3 | https://doi.org/10.1016/j.envpol.2006.03.040; Cofield et al. §§2.4, 2.7 and 3.1, Table 3, pp. 62–63, motor oil and solvent-only rows and footnote | supports | The oil and solvent-only treatments gave mean water-drop penetration times of 3,179 and 22 seconds, respectively. They required 36% and 24% ethanol by volume for rapid penetration. Table 3 assigns distinct groups to the oil and solvent-only treatments for each measure at α = 0.05. Each sample contributed the median time of five water drops. The second assay determined the ethanol volume percentage at which a drop penetrated within three seconds. Those two measurements describe resistance to wetting of prepared soil. Table 3 gives n = 2, while Methods §2.1 reports triplicate analyses. The article provides no independent field-site count for this experiment. The untreated comparator gave 4.5 seconds and 3% ethanol. Its reported ethanol value is difficult to reconcile with the stated eligibility threshold of more than ten seconds. Both arms used for the graph exceeded that threshold. The separate Bedford gasworks-soil and plant trial has a different substrate and treatment history. |

## Limits And Additional Notes

- Table 3 gives n = 2, while Methods §2.1 reports triplicate analyses. The article provides no independent field-site count for this experiment. The untreated comparator gave 4.5 seconds and 3% ethanol. Its reported ethanol value is difficult to reconcile with the stated eligibility threshold of more than ten seconds. Both arms used for the graph exceeded that threshold. The separate Bedford gasworks-soil and plant trial has a different substrate and treatment history.
- The native GOLD path places contaminated soil under loam and records two organism assertions. In the independent Purdue experiment, the source soil contained 50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this material as loam. The frozen inventory gives no specimen-level link to the Purdue material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T140930Z-purdue-oil-loam-wettability
kind: record
repository: CultureBotAI/HabitatMech
title: Wetting of freshly oil-contaminated Purdue loam
started_at: '2026-12-16T14:08:30.467146Z'
finished_at: '2026-12-16T14:09:30.685837Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The primary curator checked the author-posted journal original,
    original tables, PMID and DOI. A second reader independently inspected the tables
    and methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors tested air-dried, sieved loam obtained from Purdue Agronomy within
  24 hours of adding 1% motor oil in dichloromethane. The matched comparison used
  the same soil with dichloromethane alone. The study also included untreated loam.
  The oil and solvent-only treatments gave mean water-drop penetration times of 3,179
  and 22 seconds, respectively. They required 36% and 24% ethanol by volume for rapid
  penetration. Table 3 assigns distinct groups to the oil and solvent-only treatments
  for each measure at α = 0.05.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_loam_soil.yaml
    sha256: 04d104ee8514308d8442d064b7eb28554ba96bb70eba1f7f430c03c9cb99787a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T180152Z-contaminated-loam-nano-biochar-responses/review.yaml
    sha256: fe1412dfd672dc63d83764c1245797ff76c1903ec5710f8f7d2fcefa3d440a6d
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.6df8395f3e
  label: contaminated loam soil
  path: data/habitats/terrestrial/contaminated_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess the fresh-loam experiment and the matched solvent comparator
    against the native contaminated-loam record.
  selection: The native GOLD path places contaminated soil under loam and records
    two organism assertions. In the independent Purdue experiment, the source soil
    contained 50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify
    this material as loam. The frozen inventory gives no specimen-level link to the
    Purdue material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6df8395f3e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_loam_soil.yaml
  locator: GOLD node 4243 and the existing Zhang nano-biochar study
  summary: The native GOLD path places contaminated soil under loam and records two
    organism assertions. In the independent Purdue experiment, the source soil contained
    50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this
    material as loam. The frozen inventory gives no specimen-level link to the Purdue
    material. The existing Zhang graph concerns phenanthrene disappearance and an
    enzyme assay during nano-biochar treatment. The Purdue study tests how motor oil
    changes the physical wettability of a distinct loam.
  snapshot_sha256: 04d104ee8514308d8442d064b7eb28554ba96bb70eba1f7f430c03c9cb99787a
  accessed_at: '2026-12-16T14:09:30.685837Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:16806619
  locator: Cofield et al. §§2.1–2.2 and Table 1, pp. 61–62, freshly contaminated column
  summary: The native GOLD path places contaminated soil under loam and records two
    organism assertions. In the independent Purdue experiment, the source soil contained
    50% sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this
    material as loam. The frozen inventory gives no specimen-level link to the Purdue
    material. The authors tested air-dried, sieved loam obtained from Purdue Agronomy
    within 24 hours of adding 1% motor oil in dichloromethane. The matched comparison
    used the same soil with dichloromethane alone. The study also included untreated
    loam.
  snapshot_sha256: 02094722ef9dbeb476e00491c708db17a9fb43fc1815861d490ce5a2e828a3f3
  accessed_at: '2026-12-16T14:09:30.685837Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.envpol.2006.03.040
  locator: Cofield et al. §§2.4, 2.7 and 3.1, Table 3, pp. 62–63, motor oil and solvent-only
    rows and footnote
  summary: The oil and solvent-only treatments gave mean water-drop penetration times
    of 3,179 and 22 seconds, respectively. They required 36% and 24% ethanol by volume
    for rapid penetration. Table 3 assigns distinct groups to the oil and solvent-only
    treatments for each measure at α = 0.05. Each sample contributed the median time
    of five water drops. The second assay determined the ethanol volume percentage
    at which a drop penetrated within three seconds. Those two measurements describe
    resistance to wetting of prepared soil. Table 3 gives n = 2, while Methods §2.1
    reports triplicate analyses. The article provides no independent field-site count
    for this experiment. The untreated comparator gave 4.5 seconds and 3% ethanol.
    Its reported ethanol value is difficult to reconcile with the stated eligibility
    threshold of more than ten seconds. Both arms used for the graph exceeded that
    threshold. The separate Bedford gasworks-soil and plant trial has a different
    substrate and treatment history.
  snapshot_sha256: a6c6b6f10b01688e59beee03e39159bbf3b989cf3f8b555693276982a489baae
  accessed_at: '2026-12-16T14:09:30.685837Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/purdue-oil-loam-wettability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/purdue-oil-loam-wettability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/purdue-oil-loam-wettability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Laboratory response of two soil wetting measurements to oil contamination
  outcome: supported
  summary: The oil and solvent-only treatments gave mean water-drop penetration times
    of 3,179 and 22 seconds, respectively. They required 36% and 24% ethanol by volume
    for rapid penetration. Table 3 assigns distinct groups to the oil and solvent-only
    treatments for each measure at α = 0.05. Each sample contributed the median time
    of five water drops. The second assay determined the ethanol volume percentage
    at which a drop penetrated within three seconds. Those two measurements describe
    resistance to wetting of prepared soil.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: purdue-oil-loam-wettability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The contaminated loam graph lacks a directly measured physical wetting response
  description: The existing Zhang graph concerns phenanthrene disappearance and an
    enzyme assay during nano-biochar treatment. The Purdue study tests how motor oil
    changes the physical wettability of a distinct loam.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the solvent-controlled measurements of water-drop penetration time
    and ethanol wetting threshold in freshly oil-contaminated Purdue loam.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the soil texture and solvent comparator, both measured values and significance
    groups, the threshold definition and replication limits.
  - Preserve the original graph, events and definition. Verify the native validated
    canary, evidence, and exact source rows.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
limitations:
- Table 3 gives n = 2, while Methods §2.1 reports triplicate analyses. The article
  provides no independent field-site count for this experiment. The untreated comparator
  gave 4.5 seconds and 3% ethanol. Its reported ethanol value is difficult to reconcile
  with the stated eligibility threshold of more than ten seconds. Both arms used for
  the graph exceeded that threshold. The separate Bedford gasworks-soil and plant
  trial has a different substrate and treatment history.
- The native GOLD path places contaminated soil under loam and records two organism
  assertions. In the independent Purdue experiment, the source soil contained 50%
  sand, 36% silt and 14% clay. Cofield and colleagues explicitly identify this material
  as loam. The frozen inventory gives no specimen-level link to the Purdue material.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T180152Z-contaminated-loam-nano-biochar-responses
  relationship: Adds physical measurements to the evidence reviewed previously for
    contaminated loam soil.
```
