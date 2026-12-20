# Population responses to nitrate and sulfate in two breviate communities

- Review: 20261220T023903Z-shoreline-breviate-communities-and-electron-acceptors
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T02:37:09.173111Z
- Finished UTC: 2026-12-20T02:39:03.445661Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Pygsuia reached a higher density with sulfate and declined under nitrate. LRM1b reached a later peak under nitrate, although its initial rise was faster with sulfate.

## Scope And Provenance

Population responses of two breviates in mixed laboratory communities under different electron acceptors.

Selection: The GOLD source path names the class Breviatea. Its associated study describes a Wadden Sea Lenisia community. Pygsuia and LRM1b are independent experimental examples of the class. Neither is the archived Lenisia specimen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8a09449b58 | data/habitats/host_associated/breviatea.yaml | generated | breviate-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8a09449b58 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8a09449b58 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8a09449b58 | The native validation passed. |

## Scientific And Domain Assessments

### How did changing the supplied electron acceptor affect two breviate populations?

evidence: supported. Targets: habitatmech:GOLD.8a09449b58.

Pygsuia reached a higher density with sulfate and declined under nitrate. LRM1b reached a later peak under nitrate, although its initial rise was faster with sulfate.

## Findings

### F1: Breviate-associated environment lacks a graph of measured population responses

minor / open / confirmed; issue key: shoreline-breviate-communities-and-electron-acceptors.

Pygsuia reached a higher density with sulfate and declined under nitrate. LRM1b reached a later peak under nitrate, although its initial rise was faster with sulfate.

## Recommended Actions And Acceptance Checks

### ACT1

Add growth curves for the two breviate communities, preserving the separate timing, density and initial-rate comparisons.

- Check three independent microcosms versus three technical readings.
- Recalculate peak time and density from Datafile S4 for each treatment.
- Verify the direction and adjusted P value in S5 separately from peak height.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/breviatea.yaml; Native identity and source attestation | supports | The GOLD source path names the class Breviatea. Its associated study describes a Wadden Sea Lenisia community. Pygsuia and LRM1b are independent experimental examples of the class. Neither is the archived Lenisia specimen. |
| E2 | https://doi.org/10.1093/ismejo/wraf171; Methods, Growth measurements with different electron acceptors in anoxia; Figure 2B,C | supports | Aguilera-Campos, Boisard and colleagues counted Pygsuia biforma and the breviate LRM1b in separate anoxic communities exposed to sulfate, nitrate or no added electron acceptor. They followed three biological replicates per treatment on days 0, 3, 5, 7 and 10. Three technical readings per sample were averaged. The baseline treatment retained electron acceptors from the inoculum and medium. |
| E3 | https://doi.org/10.1093/ismejo/wraf171; Supplementary Datafile S4, B_Pygsuia; Figure 2B | supports | Added sulfate increased Pygsuia density. On day 3 the mean was about 24,811 cells/mL with sulfate, 17,481 in the baseline treatment and 692 with nitrate. By day 10 the nitrate group averaged 44 cells/mL. These means come from the protist counts in Supplementary Datafile S4. The counts do not identify a bacterial partner responsible for the response. |
| E4 | https://doi.org/10.1093/ismejo/wraf171; Supplementary Datafile S4, A_LRM1b; Figure 2C | supports | LRM1b reached its highest mean density in the nitrate treatment on day 5, about 16,439 cells/mL. With sulfate the mean peaked on day 3 at about 14,701 cells/mL. The baseline also peaked on day 3, at about 14,351 cells/mL. The experiment did not provide a significance test comparing these peak heights. |
| E5 | https://doi.org/10.1093/ismejo/wraf171; Supplementary Datafile S5, growth-rate calculation and Tukey contrasts 11, 13 and 18 | supports | For LRM1b, Supplementary Datafile S5 compares the change in density per day from the starting point to the peak for each replicate. The sulfate group exceeded the nitrate group by about 1,357 cells/mL/day (Tukey-adjusted P = 0.0323). Neither treatment differed significantly from baseline by this measure. The nitrate group reached its peak later. |

## Limits And Additional Notes

- Population counts measure the protist in each mixed community. They do not identify a causal bacterial partner or quantify hydrogen transfer.
- Datafile S5 tests a linear change in cell density per day. Peak height and doubling time are different quantities.
- The older native source notes carry a bibliographic mismatch. Hamann et al., DOI 10.1038/nature18297, describes the separate Lenisia study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T023903Z-shoreline-breviate-communities-and-electron-acceptors
kind: record
repository: CultureBotAI/HabitatMech
title: Population responses to nitrate and sulfate in two breviate communities
started_at: '2026-12-20T02:37:09.173111Z'
finished_at: '2026-12-20T02:39:03.445661Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers verified Figure 2 and the Supplementary Datafile
    S5 contrast. The curator recalculated group means from Datafile S4 by biological
    replicate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Pygsuia reached a higher density with sulfate and declined under nitrate.
  LRM1b reached a later peak under nitrate, although its initial rise was faster with
  sulfate.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/breviatea.yaml
    sha256: c8d045275b0c0b43ee53fe0eab181a5b2a431bb3555d0ff7499678c6ac747e02
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261015T165559Z-breviatea-record/review.yaml
    sha256: 226da95f22d3c75ceee8cf56f541465ba84f0d0a0663d875ff055c22f8a387d4
    role: context
targets:
- target_id: habitatmech:GOLD.8a09449b58
  label: breviate-associated environment
  path: data/habitats/host_associated/breviatea.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/breviatea.yaml
    role: Authoritative study graph
scope:
  description: Population responses of two breviates in mixed laboratory communities
    under different electron acceptors.
  selection: The GOLD source path names the class Breviatea. Its associated study
    describes a Wadden Sea Lenisia community. Pygsuia and LRM1b are independent experimental
    examples of the class. Neither is the archived Lenisia specimen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8a09449b58
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/breviatea.yaml
  locator: Native identity and source attestation
  summary: The GOLD source path names the class Breviatea. Its associated study describes
    a Wadden Sea Lenisia community. Pygsuia and LRM1b are independent experimental
    examples of the class. Neither is the archived Lenisia specimen.
  snapshot_sha256: c8d045275b0c0b43ee53fe0eab181a5b2a431bb3555d0ff7499678c6ac747e02
  accessed_at: '2026-12-20T02:39:03.445661Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wraf171
  locator: Methods, Growth measurements with different electron acceptors in anoxia;
    Figure 2B,C
  summary: Aguilera-Campos, Boisard and colleagues counted Pygsuia biforma and the
    breviate LRM1b in separate anoxic communities exposed to sulfate, nitrate or no
    added electron acceptor. They followed three biological replicates per treatment
    on days 0, 3, 5, 7 and 10. Three technical readings per sample were averaged.
    The baseline treatment retained electron acceptors from the inoculum and medium.
  snapshot_sha256: d7df4775d903d352d9d4719cdefbe5c20e63d9f0bde6467fc659d490cb1a3e6d
  accessed_at: '2026-12-20T02:39:03.445661Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wraf171
  locator: Supplementary Datafile S4, B_Pygsuia; Figure 2B
  summary: Added sulfate increased Pygsuia density. On day 3 the mean was about 24,811
    cells/mL with sulfate, 17,481 in the baseline treatment and 692 with nitrate.
    By day 10 the nitrate group averaged 44 cells/mL. These means come from the protist
    counts in Supplementary Datafile S4. The counts do not identify a bacterial partner
    responsible for the response.
  snapshot_sha256: 6d49fcc9a75f2b9d08f4db8568bd9fc6f0c6b8d48047222730bf866d178753ef
  accessed_at: '2026-12-20T02:39:03.445661Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wraf171
  locator: Supplementary Datafile S4, A_LRM1b; Figure 2C
  summary: LRM1b reached its highest mean density in the nitrate treatment on day
    5, about 16,439 cells/mL. With sulfate the mean peaked on day 3 at about 14,701
    cells/mL. The baseline also peaked on day 3, at about 14,351 cells/mL. The experiment
    did not provide a significance test comparing these peak heights.
  snapshot_sha256: 6d49fcc9a75f2b9d08f4db8568bd9fc6f0c6b8d48047222730bf866d178753ef
  accessed_at: '2026-12-20T02:39:03.445661Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wraf171
  locator: Supplementary Datafile S5, growth-rate calculation and Tukey contrasts
    11, 13 and 18
  summary: For LRM1b, Supplementary Datafile S5 compares the change in density per
    day from the starting point to the peak for each replicate. The sulfate group
    exceeded the nitrate group by about 1,357 cells/mL/day (Tukey-adjusted P = 0.0323).
    Neither treatment differed significantly from baseline by this measure. The nitrate
    group reached its peak later.
  snapshot_sha256: 384339ae5a764e87ea850a3c63087f5bff2a8862e6974a514dd39266ee15b7f8
  accessed_at: '2026-12-20T02:39:03.445661Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/breviatea.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8a09449b58
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/shoreline-breviate-communities-and-electron-acceptors/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8a09449b58
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/shoreline-breviate-communities-and-electron-acceptors/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barbeau-forest-loam/.temp/shoreline-breviate-communities-and-electron-acceptors/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8a09449b58
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did changing the supplied electron acceptor affect two breviate populations?
  outcome: supported
  summary: Pygsuia reached a higher density with sulfate and declined under nitrate.
    LRM1b reached a later peak under nitrate, although its initial rise was faster
    with sulfate.
  target_ids:
  - habitatmech:GOLD.8a09449b58
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: shoreline-breviate-communities-and-electron-acceptors
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Breviate-associated environment lacks a graph of measured population responses
  description: Pygsuia reached a higher density with sulfate and declined under nitrate.
    LRM1b reached a later peak under nitrate, although its initial rise was faster
    with sulfate.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8a09449b58
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/breviatea.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add growth curves for the two breviate communities, preserving the
    separate timing, density and initial-rate comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Check three independent microcosms versus three technical readings.
  - Recalculate peak time and density from Datafile S4 for each treatment.
  - Verify the direction and adjusted P value in S5 separately from peak height.
  target_ids:
  - habitatmech:GOLD.8a09449b58
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/breviatea.yaml
    role: Authoritative study graph
limitations:
- Population counts measure the protist in each mixed community. They do not identify
  a causal bacterial partner or quantify hydrogen transfer.
- Datafile S5 tests a linear change in cell density per day. Peak height and doubling
  time are different quantities.
- The older native source notes carry a bibliographic mismatch. Hamann et al., DOI
  10.1038/nature18297, describes the separate Lenisia study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261015T165559Z-breviatea-record
  relationship: follows_up
```
