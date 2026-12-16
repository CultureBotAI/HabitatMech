# Carbon and nitrogen loss from pill millipede pellets during litter decomposition

- Review: 20261216T162716Z-millipede-pellet-litter-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:25:44.642598Z
- Finished UTC: 2026-12-16T16:27:16.792392Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a controlled decomposition experiment, pill millipede pellets lost more carbon on average than the corresponding leaf litter. Pellets also released nitrogen on average while the litter gained nitrogen.

## Scope And Provenance

Pill millipede pellets from seven tree litters during a 100-day laboratory experiment.

Selection: The record covers feces from myriapods. The authors obtained the experimental pellets from one pill millipede species and compared them with litter of the same plant origin. The two GOLD organism assertions do not identify the experimental animals.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d43c16754a | data/habitats/host_associated/fecal__d12909cd.yaml | generated | myriapod feces |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d43c16754a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d43c16754a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d43c16754a | The native validation passed. |

## Scientific And Domain Assessments

### Carbon loss and net nitrogen balance in decomposing pill millipede pellets

evidence: supported. Targets: habitatmech:GOLD.d43c16754a.

Joly and colleagues compared pellets produced by Glomeris marginata feeding on each of seven tree litters with matching uningested litter. Five replicates per material and litter type yielded 70 soil microcosms. After 100 days, pellets had lost an average of 40.0% of their initial carbon, compared with 26.6% in the litter controls. The difference was significant for six of the seven litter types. Carbon loss here measures carbon missing from the recovered substrate. Over the same period, pellets lost an average of 14.6% of their starting nitrogen. Uningested litter gained 7.7% on average. The pellet–litter difference in nitrogen loss was significant for five of the seven litter types.

## Findings

### F1: A controlled pellet–litter comparison supports separate carbon and nitrogen responses

minor / open / confirmed; issue key: millipede-pellet-litter-carbon.

Joly and colleagues compared pellets produced by Glomeris marginata feeding on each of seven tree litters with matching uningested litter. Five replicates per material and litter type yielded 70 soil microcosms. After 100 days, pellets had lost an average of 40.0% of their initial carbon, compared with 26.6% in the litter controls. The difference was significant for six of the seven litter types. Carbon loss here measures carbon missing from the recovered substrate. Over the same period, pellets lost an average of 14.6% of their starting nitrogen. Uningested litter gained 7.7% on average. The pellet–litter difference in nitrogen loss was significant for five of the seven litter types.

## Recommended Actions And Acceptance Checks

### ACT1

Record the matched comparison and the two measured changes in substrate carbon and nitrogen.

- Restrict the response to the experimental pill millipede and tested litters.
- Preserve the sign of net nitrogen change and the number of significant within-litter comparisons.
- Express carbon and nitrogen loss as changes in substrate stocks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/fecal__d12909cd.yaml; Native identity and source attestation | supports | The record covers feces from myriapods. The authors obtained the experimental pellets from one pill millipede species and compared them with litter of the same plant origin. The two GOLD organism assertions do not identify the experimental animals. |
| E2 | https://doi.org/10.1111/1365-2435.13178; Methods, decomposition experiment. Results section 3.2, Table 1 and Figure 3. | supports | In a controlled decomposition experiment, pill millipede pellets lost more carbon on average than the corresponding leaf litter. Pellets also released nitrogen on average while the litter gained nitrogen. |
| E3 | https://doi.org/10.1111/1365-2435.13178; Methods sections 2.1 and 2.3, matched substrates and experimental layout. | supports | Joly and colleagues compared pellets produced by Glomeris marginata feeding on each of seven tree litters with matching uningested litter. Five replicates per material and litter type yielded 70 soil microcosms. |
| E4 | https://doi.org/10.1111/1365-2435.13178; Results section 3.2, Table 1 and Figure 3a. | supports | After 100 days, pellets had lost an average of 40.0% of their initial carbon, compared with 26.6% in the litter controls. The difference was significant for six of the seven litter types. Carbon loss here measures carbon missing from the recovered substrate. |
| E5 | https://doi.org/10.1111/1365-2435.13178; Results section 3.2, Table 1 and Figure 3b. | supports | Over the same period, pellets lost an average of 14.6% of their starting nitrogen. Uningested litter gained 7.7% on average. The pellet–litter difference in nitrogen loss was significant for five of the seven litter types. |
| E6 | https://doi.org/10.5061/dryad.m528023; Authors’ data description for the carbon and nitrogen workbook. | supports | The archive identifies the pellet and untreated litter substrates, animal species and 100-day comparison. |

## Limits And Additional Notes

- The experiment used one millipede species. The broader myriapod habitat also includes other animals.
- The investigators measured changes in the recovered material. These measurements leave the relative contributions of leaching and microbial metabolism unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T162716Z-millipede-pellet-litter-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon and nitrogen loss from pill millipede pellets during litter decomposition
started_at: '2026-12-16T16:25:44.642598Z'
finished_at: '2026-12-16T16:27:16.792392Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Methods and Results, Figure 3 and Table 1
    alongside the native record, the earlier pellet study and the authors’ Dryad entry.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a controlled decomposition experiment, pill millipede pellets lost more
  carbon on average than the corresponding leaf litter. Pellets also released nitrogen
  on average while the litter gained nitrogen.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/fecal__d12909cd.yaml
    sha256: 52acb66d1147a0725ae8fda66ab4a0b5483939b9934b5adecdec59fb3e5fd257
    role: target
  - path: reviews/structured/20261211T230917Z-myriapod-feces-scope-pellet-methane/review.yaml
    sha256: 92f550eb158d60ac99d0b57c69e277f3b367054756ddb6211033965f3d73f7ec
    role: context
targets:
- target_id: habitatmech:GOLD.d43c16754a
  label: myriapod feces
  path: data/habitats/host_associated/fecal__d12909cd.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__d12909cd.yaml
    role: Authoritative study graph
scope:
  description: Pill millipede pellets from seven tree litters during a 100-day laboratory
    experiment.
  selection: The record covers feces from myriapods. The authors obtained the experimental
    pellets from one pill millipede species and compared them with litter of the same
    plant origin. The two GOLD organism assertions do not identify the experimental
    animals.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d43c16754a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/fecal__d12909cd.yaml
  locator: Native identity and source attestation
  summary: The record covers feces from myriapods. The authors obtained the experimental
    pellets from one pill millipede species and compared them with litter of the same
    plant origin. The two GOLD organism assertions do not identify the experimental
    animals.
  snapshot_sha256: 52acb66d1147a0725ae8fda66ab4a0b5483939b9934b5adecdec59fb3e5fd257
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.13178
  locator: Methods, decomposition experiment. Results section 3.2, Table 1 and Figure
    3.
  summary: In a controlled decomposition experiment, pill millipede pellets lost more
    carbon on average than the corresponding leaf litter. Pellets also released nitrogen
    on average while the litter gained nitrogen.
  snapshot_sha256: f3375c0f3f4273594233b5724ffc80461af3401d5fcf9f7aaa41268cf366ac39
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.13178
  locator: Methods sections 2.1 and 2.3, matched substrates and experimental layout.
  summary: Joly and colleagues compared pellets produced by Glomeris marginata feeding
    on each of seven tree litters with matching uningested litter. Five replicates
    per material and litter type yielded 70 soil microcosms.
  snapshot_sha256: f3375c0f3f4273594233b5724ffc80461af3401d5fcf9f7aaa41268cf366ac39
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.13178
  locator: Results section 3.2, Table 1 and Figure 3a.
  summary: After 100 days, pellets had lost an average of 40.0% of their initial carbon,
    compared with 26.6% in the litter controls. The difference was significant for
    six of the seven litter types. Carbon loss here measures carbon missing from the
    recovered substrate.
  snapshot_sha256: f3375c0f3f4273594233b5724ffc80461af3401d5fcf9f7aaa41268cf366ac39
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.13178
  locator: Results section 3.2, Table 1 and Figure 3b.
  summary: Over the same period, pellets lost an average of 14.6% of their starting
    nitrogen. Uningested litter gained 7.7% on average. The pellet–litter difference
    in nitrogen loss was significant for five of the seven litter types.
  snapshot_sha256: f3375c0f3f4273594233b5724ffc80461af3401d5fcf9f7aaa41268cf366ac39
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.m528023
  locator: Authors’ data description for the carbon and nitrogen workbook.
  summary: The archive identifies the pellet and untreated litter substrates, animal
    species and 100-day comparison.
  snapshot_sha256: 319edf5b5dc8423efba36ad8e6d8e7653c46ecf62450ef1eed38fc610c3ac814
  accessed_at: '2026-12-16T16:27:16.792392Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/fecal__d12909cd.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/millipede-pellet-litter-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/millipede-pellet-litter-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/millipede-pellet-litter-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon loss and net nitrogen balance in decomposing pill millipede pellets
  outcome: supported
  summary: Joly and colleagues compared pellets produced by Glomeris marginata feeding
    on each of seven tree litters with matching uningested litter. Five replicates
    per material and litter type yielded 70 soil microcosms. After 100 days, pellets
    had lost an average of 40.0% of their initial carbon, compared with 26.6% in the
    litter controls. The difference was significant for six of the seven litter types.
    Carbon loss here measures carbon missing from the recovered substrate. Over the
    same period, pellets lost an average of 14.6% of their starting nitrogen. Uningested
    litter gained 7.7% on average. The pellet–litter difference in nitrogen loss was
    significant for five of the seven litter types.
  target_ids:
  - habitatmech:GOLD.d43c16754a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: millipede-pellet-litter-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled pellet–litter comparison supports separate carbon and nitrogen
    responses
  description: Joly and colleagues compared pellets produced by Glomeris marginata
    feeding on each of seven tree litters with matching uningested litter. Five replicates
    per material and litter type yielded 70 soil microcosms. After 100 days, pellets
    had lost an average of 40.0% of their initial carbon, compared with 26.6% in the
    litter controls. The difference was significant for six of the seven litter types.
    Carbon loss here measures carbon missing from the recovered substrate. Over the
    same period, pellets lost an average of 14.6% of their starting nitrogen. Uningested
    litter gained 7.7% on average. The pellet–litter difference in nitrogen loss was
    significant for five of the seven litter types.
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
  - habitatmech:GOLD.d43c16754a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__d12909cd.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the matched comparison and the two measured changes in substrate
    carbon and nitrogen.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict the response to the experimental pill millipede and tested litters.
  - Preserve the sign of net nitrogen change and the number of significant within-litter
    comparisons.
  - Express carbon and nitrogen loss as changes in substrate stocks.
  target_ids:
  - habitatmech:GOLD.d43c16754a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__d12909cd.yaml
    role: Authoritative study graph
limitations:
- The experiment used one millipede species. The broader myriapod habitat also includes
  other animals.
- The investigators measured changes in the recovered material. These measurements
  leave the relative contributions of leaching and microbial metabolism unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T230917Z-myriapod-feces-scope-pellet-methane
  relationship: The earlier review corrected the scope of the host material and assessed
    a separate methane study. The present study compares carbon and nitrogen changes
    during decomposition.
```
