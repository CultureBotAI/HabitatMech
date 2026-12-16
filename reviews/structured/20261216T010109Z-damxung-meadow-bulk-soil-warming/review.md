# Damxung meadow bulk soil and size-fraction responses to field warming

- Review: 20261216T010109Z-damxung-meadow-bulk-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:59:54.152008Z
- Finished UTC: 2026-12-16T01:01:09.595083Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The treatment altered the nutrient contribution of the fine fraction. The comparison of the whole bulk soil detected no significant change in organic carbon, total nitrogen or total phosphorus.

## Scope And Provenance

Five replicate treatment blocks at Damxung meadow, with composite soil samples from 0–20 cm in June 2015.

Selection: The study explicitly sampled and analyzed bulk soil in a meadow. The fine fraction was obtained from those same samples by wet sieving.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0ecf3c076e | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml | generated | meadow bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0ecf3c076e | The native validation passed. |

## Scientific And Domain Assessments

### Bulk soil nutrient contents and contrasting size-fraction response

evidence: supported. Targets: habitatmech:GOLD.0ecf3c076e.

Figure 2 distinguishes unfractionated soil from three wet-sieved classes. The results give the relative treatment differences for the smallest fraction and the significance of the whole-soil comparison.

## Findings

### F1: A randomized field experiment adds whole-soil and fine-fraction measurements for meadow bulk soil

minor / open / confirmed; issue key: damxung-meadow-bulk-soil-warming.

Damxung provides an independent field comparison alongside the existing ammonium chloride assay.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Damxung field comparison and distinguish whole-soil from fine-fraction nutrient measurements.

- Preserve the five-block design and 0–20 cm depth.
- State the whole-soil result as a nonsignificant comparison.
- Assign the reported positive changes only to the separated fine fraction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml; Native meadow bulk soil identity and ammonium chloride assay | supports | The owner denotes the bulk component of soil sampled from a meadow. |
| E2 | https://doi.org/10.17221/715/2017-PSE; Guan et al. (2018), experimental design and soil sampling, Figure 2 and results on pp. 66–67 | supports | The authors separately measured bulk soil and fraction contributions, with five replicate blocks in the field. |

## Limits And Additional Notes

- The treatment combined warming with chamber effects on moisture. The study did not isolate a temperature-only effect.
- Contributions from separated size fractions and contents in unfractionated soil refer to different measurements. The nonsignificant result for bulk soil does not establish equivalence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T010109Z-damxung-meadow-bulk-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Damxung meadow bulk soil and size-fraction responses to field warming
started_at: '2026-12-16T00:59:54.152008Z'
finished_at: '2026-12-16T01:01:09.595083Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the randomized plot design, sampling depth, bulk-versus-fraction
    denominator and significance statements in the original study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The treatment altered the nutrient contribution of the fine fraction. The
  comparison of the whole bulk soil detected no significant change in organic carbon,
  total nitrogen or total phosphorus.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
    sha256: e366b5ecb0b97c7787a695409889b989c58d25b03a588c1a10b45945f79071c2
    role: target
targets:
- target_id: habitatmech:GOLD.0ecf3c076e
  label: meadow bulk soil
  path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
scope:
  description: Five replicate treatment blocks at Damxung meadow, with composite soil
    samples from 0–20 cm in June 2015.
  selection: The study explicitly sampled and analyzed bulk soil in a meadow. The
    fine fraction was obtained from those same samples by wet sieving.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0ecf3c076e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  locator: Native meadow bulk soil identity and ammonium chloride assay
  summary: The owner denotes the bulk component of soil sampled from a meadow.
  snapshot_sha256: e366b5ecb0b97c7787a695409889b989c58d25b03a588c1a10b45945f79071c2
  accessed_at: '2026-12-16T01:01:09.595083Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.17221/715/2017-PSE
  locator: Guan et al. (2018), experimental design and soil sampling, Figure 2 and
    results on pp. 66–67
  summary: The authors separately measured bulk soil and fraction contributions, with
    five replicate blocks in the field.
  snapshot_sha256: 5a4b691d213a5cdf748b1aecf7f11c00a4ca6011a5447cf2187896b397e304d4
  accessed_at: '2026-12-16T01:01:09.595083Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/damxung-meadow-bulk-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/damxung-meadow-bulk-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/damxung-meadow-bulk-soil-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk soil nutrient contents and contrasting size-fraction response
  outcome: supported
  summary: Figure 2 distinguishes unfractionated soil from three wet-sieved classes.
    The results give the relative treatment differences for the smallest fraction
    and the significance of the whole-soil comparison.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: damxung-meadow-bulk-soil-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A randomized field experiment adds whole-soil and fine-fraction measurements
    for meadow bulk soil
  description: Damxung provides an independent field comparison alongside the existing
    ammonium chloride assay.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Damxung field comparison and distinguish whole-soil from fine-fraction
    nutrient measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five-block design and 0–20 cm depth.
  - State the whole-soil result as a nonsignificant comparison.
  - Assign the reported positive changes only to the separated fine fraction.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Authoritative study graph
limitations:
- The treatment combined warming with chamber effects on moisture. The study did not
  isolate a temperature-only effect.
- Contributions from separated size fractions and contents in unfractionated soil
  refer to different measurements. The nonsignificant result for bulk soil does not
  establish equivalence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The earlier review retains the distinct laboratory ammonium chloride
    experiment for this owner.
```
