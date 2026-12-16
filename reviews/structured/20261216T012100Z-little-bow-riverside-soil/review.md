# Bank-face soil erosion under three grazing histories on the Lower Little Bow River

- Review: 20261216T012100Z-little-bow-riverside-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:19:21.779321Z
- Finished UTC: 2026-12-16T01:21:00.025109Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The high-impact reach had greater median bank retreat than either the low-impact or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent to 11.3 mm/yr of retreat. Seven locations on the fenced reach, six on the low-impact reach and five on the high-impact reach each had ten erosion pins. Locations and pins were nested within reaches. Placement included bends and straighter banks.

## Scope And Provenance

On the Lower Little Bow River in southern Alberta, Miller et al. monitored bank soil from 2009 to 2014 on one reach per grazing history. Two unfenced reaches had, respectively, high and low cattle impact. A third reach had been fenced since 2001, with periodic grazing reintroduced in the final years.

Selection: The reviewed, ungrounded GOLD riverside soil owner retains soil as its broader parent. The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM assertions. No original GOLD organism or sampling location is identified with the Alberta study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |

## Scientific And Domain Assessments

### Riverbank soil displacement across three reaches with different grazing histories

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

The high-impact reach had greater median bank retreat than either the low-impact or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent to 11.3 mm/yr of retreat. Pins were set horizontally in bank faces at least 10 cm above the river surface at installation. Repeated measurements of the exposed pin lengths gave local bank-face displacement, converted to annual rates. Erosion had a negative sign and deposition a positive sign. The authors compared the reach medians with pairwise Wilcoxon rank-sum tests at α = 0.10. The comparisons apply to the monitored river reaches. Grazing history covaried with reach, bank geometry, soil and vegetation.

## Findings

### F1: The riverside soil record lacks the measured Lower Little Bow bank erosion contrast

minor / open / confirmed; issue key: little-bow-riverside-soil.

The prior Shatto Ditch graph reports a stream-water addition assay on collected floodplain soil. Its citation correction was reviewed as resolved, and a later shared review checked the original core allocation. The Alberta field sites and measurements add a separate study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Lower Little Bow field comparison of erosion-pin measurements on riverside soil under three grazing histories.

- Check the bank-face sampling datum, hierarchy of sites and pins, signed median, and the discrepancy for the remaining two reaches.
- Preserve the Roley graph, historical events, GOLD provenance and soil parent. Verify the projected corpus, forced canary, history and strict target.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riverside.yaml; Habitat definition, GOLD path, soil parent and Roley graph | supports | The reviewed, ungrounded GOLD riverside soil owner retains soil as its broader parent. The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM assertions. No original GOLD organism or sampling location is identified with the Alberta study. |
| E2 | reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml; Applied finding F1 | supports | The prior Shatto Ditch graph reports a stream-water addition assay on collected floodplain soil. Its citation correction was reviewed as resolved, and a later shared review checked the original core allocation. The Alberta field sites and measurements add a separate study. |
| E3 | https://doi.org/10.1080/07011784.2017.1400925; Materials and methods, Study site description and Channel morphology measurements | supports | On the Lower Little Bow River in southern Alberta, Miller et al. monitored bank soil from 2009 to 2014 on one reach per grazing history. Two unfenced reaches had, respectively, high and low cattle impact. A third reach had been fenced since 2001, with periodic grazing reintroduced in the final years. Seven locations on the fenced reach, six on the low-impact reach and five on the high-impact reach each had ten erosion pins. Locations and pins were nested within reaches. Placement included bends and straighter banks. Pins were set horizontally in bank faces at least 10 cm above the river surface at installation. Repeated measurements of the exposed pin lengths gave local bank-face displacement, converted to annual rates. Erosion had a negative sign and deposition a positive sign. |
| E4 | https://doi.org/10.1080/07011784.2017.1400925; Results and Discussion, Bank erosion; Table 3 reference | supports | The high-impact reach had greater median bank retreat than either the low-impact or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent to 11.3 mm/yr of retreat. Results and Discussion agree on the high-impact median and the direction of both comparisons. The Results give −2.6 to −3.4 mm/yr for the other two medians collectively, while the Discussion gives −8.2 to −8.5 mm/yr. Their individual values are omitted. |

## Limits And Additional Notes

- The authors compared the reach medians with pairwise Wilcoxon rank-sum tests at α = 0.10. The comparisons apply to the monitored river reaches. Grazing history covaried with reach, bank geometry, soil and vegetation.
- Results and Discussion agree on the high-impact median and the direction of both comparisons. The Results give −2.6 to −3.4 mm/yr for the other two medians collectively, while the Discussion gives −8.2 to −8.5 mm/yr. Their individual values are omitted.
- The reviewed, ungrounded GOLD riverside soil owner retains soil as its broader parent. The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM assertions. No original GOLD organism or sampling location is identified with the Alberta study.
- A local displacement rate does not give a mass flux. Pin loss imposed a maximum per reading.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T012100Z-little-bow-riverside-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Bank-face soil erosion under three grazing histories on the Lower Little Bow
  River
started_at: '2026-12-16T01:19:21.779321Z'
finished_at: '2026-12-16T01:21:00.025109Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original publisher Methods and both independent
    textual reports of the erosion results, identified their numerical disagreement,
    and retained the common high-impact median and comparison direction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The high-impact reach had greater median bank retreat than either the low-impact
  or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent
  to 11.3 mm/yr of retreat. Seven locations on the fenced reach, six on the low-impact
  reach and five on the high-impact reach each had ten erosion pins. Locations and
  pins were nested within reaches. Placement included bends and straighter banks.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 5946266133abc322388942a67d078e53d6f4ffd740a0a0ed2ce29c6cb58355ae
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml
    sha256: 36b7d60a822697b946175cd77e76759b822604446f48fe87c125055484e89db0
    role: context
  - path: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
    sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
    role: context
targets:
- target_id: habitatmech:GOLD.c520027f8e
  label: riverside soil
  path: data/habitats/terrestrial/riverside.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
scope:
  description: On the Lower Little Bow River in southern Alberta, Miller et al. monitored
    bank soil from 2009 to 2014 on one reach per grazing history. Two unfenced reaches
    had, respectively, high and low cattle impact. A third reach had been fenced since
    2001, with periodic grazing reintroduced in the final years.
  selection: The reviewed, ungrounded GOLD riverside soil owner retains soil as its
    broader parent. The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM
    assertions. No original GOLD organism or sampling location is identified with
    the Alberta study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riverside.yaml
  locator: Habitat definition, GOLD path, soil parent and Roley graph
  summary: The reviewed, ungrounded GOLD riverside soil owner retains soil as its
    broader parent. The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM
    assertions. No original GOLD organism or sampling location is identified with
    the Alberta study.
  snapshot_sha256: 5946266133abc322388942a67d078e53d6f4ffd740a0a0ed2ce29c6cb58355ae
  accessed_at: '2026-12-16T01:21:00.025109Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml
  locator: Applied finding F1
  summary: The prior Shatto Ditch graph reports a stream-water addition assay on collected
    floodplain soil. Its citation correction was reviewed as resolved, and a later
    shared review checked the original core allocation. The Alberta field sites and
    measurements add a separate study.
  snapshot_sha256: 36b7d60a822697b946175cd77e76759b822604446f48fe87c125055484e89db0
  accessed_at: '2026-12-16T01:21:00.025109Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/07011784.2017.1400925
  locator: Materials and methods, Study site description and Channel morphology measurements
  summary: On the Lower Little Bow River in southern Alberta, Miller et al. monitored
    bank soil from 2009 to 2014 on one reach per grazing history. Two unfenced reaches
    had, respectively, high and low cattle impact. A third reach had been fenced since
    2001, with periodic grazing reintroduced in the final years. Seven locations on
    the fenced reach, six on the low-impact reach and five on the high-impact reach
    each had ten erosion pins. Locations and pins were nested within reaches. Placement
    included bends and straighter banks. Pins were set horizontally in bank faces
    at least 10 cm above the river surface at installation. Repeated measurements
    of the exposed pin lengths gave local bank-face displacement, converted to annual
    rates. Erosion had a negative sign and deposition a positive sign.
  snapshot_sha256: eb1ea0be1665febd0b1b516880e315a1bbbb392524f0fc1013d16d4f07412e96
  accessed_at: '2026-12-16T01:21:00.025109Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/07011784.2017.1400925
  locator: Results and Discussion, Bank erosion; Table 3 reference
  summary: The high-impact reach had greater median bank retreat than either the low-impact
    or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent
    to 11.3 mm/yr of retreat. Results and Discussion agree on the high-impact median
    and the direction of both comparisons. The Results give −2.6 to −3.4 mm/yr for
    the other two medians collectively, while the Discussion gives −8.2 to −8.5 mm/yr.
    Their individual values are omitted.
  snapshot_sha256: eb1ea0be1665febd0b1b516880e315a1bbbb392524f0fc1013d16d4f07412e96
  accessed_at: '2026-12-16T01:21:00.025109Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riverside.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/little-bow-riverside-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/little-bow-riverside-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/little-bow-riverside-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Riverbank soil displacement across three reaches with different grazing histories
  outcome: supported
  summary: The high-impact reach had greater median bank retreat than either the low-impact
    or fenced reach. Its median signed displacement rate was −11.3 mm/yr, equivalent
    to 11.3 mm/yr of retreat. Pins were set horizontally in bank faces at least 10
    cm above the river surface at installation. Repeated measurements of the exposed
    pin lengths gave local bank-face displacement, converted to annual rates. Erosion
    had a negative sign and deposition a positive sign. The authors compared the reach
    medians with pairwise Wilcoxon rank-sum tests at α = 0.10. The comparisons apply
    to the monitored river reaches. Grazing history covaried with reach, bank geometry,
    soil and vegetation.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: little-bow-riverside-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The riverside soil record lacks the measured Lower Little Bow bank erosion
    contrast
  description: The prior Shatto Ditch graph reports a stream-water addition assay
    on collected floodplain soil. Its citation correction was reviewed as resolved,
    and a later shared review checked the original core allocation. The Alberta field
    sites and measurements add a separate study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Lower Little Bow field comparison of erosion-pin measurements
    on riverside soil under three grazing histories.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the bank-face sampling datum, hierarchy of sites and pins, signed median,
    and the discrepancy for the remaining two reaches.
  - Preserve the Roley graph, historical events, GOLD provenance and soil parent.
    Verify the projected corpus, forced canary, history and strict target.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
limitations:
- The authors compared the reach medians with pairwise Wilcoxon rank-sum tests at
  α = 0.10. The comparisons apply to the monitored river reaches. Grazing history
  covaried with reach, bank geometry, soil and vegetation.
- Results and Discussion agree on the high-impact median and the direction of both
  comparisons. The Results give −2.6 to −3.4 mm/yr for the other two medians collectively,
  while the Discussion gives −8.2 to −8.5 mm/yr. Their individual values are omitted.
- The reviewed, ungrounded GOLD riverside soil owner retains soil as its broader parent.
  The frozen path joins GOLD nodes 7980 and 7981 with nine ORGANISM assertions. No
  original GOLD organism or sampling location is identified with the Alberta study.
- A local displacement rate does not give a mass flux. Pin loss imposed a maximum
  per reading.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T202154Z-riverside-soil-applied-assay-and-citations
  relationship: The prior Shatto Ditch graph reports a stream-water addition assay
    on collected floodplain soil. Its citation correction was reviewed as resolved,
    and a later shared review checked the original core allocation. The Alberta field
    sites and measurements add a separate study.
```
