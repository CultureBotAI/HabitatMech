# Depth, settled-soil fraction and penetration resistance after field puddling

- Review: 20261216T061810Z-puddled-field-muddy-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T06:16:00.263680Z
- Finished UTC: 2026-12-16T06:18:10.827839Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The penetrometer indicated a puddled layer 8.91 cm deep after one peg pass and 10.93 cm after two. The volume of soil settled from the sampled suspension after 48 hours was 19.40% of the starting volume after one pass and 30.13% after two. At 24 hours, mean cone penetration resistance over 0–15 cm was 254.85 kPa after one peg pass and 211.78 kPa after two.

## Scope And Provenance

The Indian rice field had silty clay loam with 42.00% silt and 25.18% clay. Mechanical puddling mixed the saturated soil with water. The researchers sampled the resulting suspension and observed mud flowing across planted rows.

Selection: The prior Thai paddy-clay graph concerns methane measured after biochar addition in reconstituted soil bottles. This separate Indian field study supplies a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen organism assertions. Their provenance supplies no link to the field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005771 | data/habitats/terrestrial/muddy_soil.yaml | generated | muddy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005771 | The native validation passed. |
| overlay | passed | True | ENVO:00005771 | The native validation passed. |
| strict | passed | True | ENVO:00005771 | The native validation passed. |

## Scientific And Domain Assessments

### Mechanical response of a field soil explicitly puddled under water

evidence: supported. Targets: ENVO:00005771.

The main plots received one or two passes of the same peg puddler or one rotary pass. The 24-, 36- and 48-hour settling intervals were subplot treatments. The comparison uses the two peg treatments. Sections 3.1.1, 3.1.2 and 3.1.5 identify each selected contrast as significant. Table 3 gives critical differences at 0.05 of 1.00 cm for depth and 2.00 percentage points for the puddling index. Table 4 gives 29.67 kPa for the equipment-by-settling-time interaction. The resistance measurement spans soil beneath the measured puddled layer. Five randomly selected penetrometer positions per treatment were spatial subsamples. The paper describes a block analysis for puddling depth and index and a split-plot analysis for resistance, without specifying the number of independently assigned plots, the farm name or the field season.

## Findings

### F1: The existing bottle assay leaves the physical response of field-puddled soil unrepresented

minor / open / confirmed; issue key: puddled-field-muddy-soil.

The Indian rice field had silty clay loam with 42.00% silt and 25.18% clay. Mechanical puddling mixed the saturated soil with water. The researchers sampled the resulting suspension and observed mud flowing across planted rows. The prior Thai paddy-clay graph concerns methane measured after biochar addition in reconstituted soil bottles. This separate Indian field study supplies a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen organism assertions. Their provenance supplies no link to the field plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the one- versus two-pass field comparison of puddled depth, settled-soil volume fraction and 24-hour soil cone index.

- Verify Table 3 depth and settled-volume values and the 24-hour Table 4 cone indices against the publisher original. Distinguish the depth of the muddy layer from the 0–15 cm penetrometer interval.
- Retain the CLOSE grounding, six native assertions, previous graph and prior histories. Verify the one-owner projection, exact canary, schema, evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/muddy_soil.yaml; Native identity, CLOSE GOLD source and prepared-soil graph | supports | The prior Thai paddy-clay graph concerns methane measured after biochar addition in reconstituted soil bottles. This separate Indian field study supplies a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen organism assertions. Their provenance supplies no link to the field plots. |
| E2 | reviews/structured/20261211T193513Z-muddy-paddy-biochar-methane/review.yaml; Prior paired Thai clay-soil bottle experiment and preparation boundary | supports | The prior Thai paddy-clay graph concerns methane measured after biochar addition in reconstituted soil bottles. This separate Indian field study supplies a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen organism assertions. Their provenance supplies no link to the field plots. |
| E3 | https://cigrjournal.org/index.php/Ejounral/article/view/1073; Behera, Varshney and Goel (2009), Methods §§2.1, 2.4–2.5, Tables 3 and 4, pp. 9–10, and the field mud observation in §3.3.4 | supports | The Indian rice field had silty clay loam with 42.00% silt and 25.18% clay. Mechanical puddling mixed the saturated soil with water. The researchers sampled the resulting suspension and observed mud flowing across planted rows. The penetrometer indicated a puddled layer 8.91 cm deep after one peg pass and 10.93 cm after two. The volume of soil settled from the sampled suspension after 48 hours was 19.40% of the starting volume after one pass and 30.13% after two. At 24 hours, mean cone penetration resistance over 0–15 cm was 254.85 kPa after one peg pass and 211.78 kPa after two. |

## Limits And Additional Notes

- The resistance measurement spans soil beneath the measured puddled layer. Five randomly selected penetrometer positions per treatment were spatial subsamples. The paper describes a block analysis for puddling depth and index and a split-plot analysis for resistance, without specifying the number of independently assigned plots, the farm name or the field season.
- The prior Thai paddy-clay graph concerns methane measured after biochar addition in reconstituted soil bottles. This separate Indian field study supplies a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen organism assertions. Their provenance supplies no link to the field plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T061810Z-puddled-field-muddy-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Depth, settled-soil fraction and penetration resistance after field puddling
started_at: '2026-12-16T06:16:00.263680Z'
finished_at: '2026-12-16T06:18:10.827839Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original publisher PDF and checked both
    printed tables visually. A second reader independently checked the measurements,
    experimental design, sampled depths and field provenance.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The penetrometer indicated a puddled layer 8.91 cm deep after one peg pass
  and 10.93 cm after two. The volume of soil settled from the sampled suspension after
  48 hours was 19.40% of the starting volume after one pass and 30.13% after two.
  At 24 hours, mean cone penetration resistance over 0–15 cm was 254.85 kPa after
  one peg pass and 211.78 kPa after two.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/muddy_soil.yaml
    sha256: d57ba945a715d1f85bbfc6680e08af1bb9e1904b6f930b415f8cdee82973850f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T193513Z-muddy-paddy-biochar-methane/review.yaml
    sha256: 08017be6bd728717df245947fe5115cec4a344652af4a32f14c3de729685a512
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:00005771
  label: muddy soil
  path: data/habitats/terrestrial/muddy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
scope:
  description: The Indian rice field had silty clay loam with 42.00% silt and 25.18%
    clay. Mechanical puddling mixed the saturated soil with water. The researchers
    sampled the resulting suspension and observed mud flowing across planted rows.
  selection: The prior Thai paddy-clay graph concerns methane measured after biochar
    addition in reconstituted soil bottles. This separate Indian field study supplies
    a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes
    and six frozen organism assertions. Their provenance supplies no link to the field
    plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005771
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/muddy_soil.yaml
  locator: Native identity, CLOSE GOLD source and prepared-soil graph
  summary: The prior Thai paddy-clay graph concerns methane measured after biochar
    addition in reconstituted soil bottles. This separate Indian field study supplies
    a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes
    and six frozen organism assertions. Their provenance supplies no link to the field
    plots.
  snapshot_sha256: d57ba945a715d1f85bbfc6680e08af1bb9e1904b6f930b415f8cdee82973850f
  accessed_at: '2026-12-16T06:18:10.827839Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T193513Z-muddy-paddy-biochar-methane/review.yaml
  locator: Prior paired Thai clay-soil bottle experiment and preparation boundary
  summary: The prior Thai paddy-clay graph concerns methane measured after biochar
    addition in reconstituted soil bottles. This separate Indian field study supplies
    a physical response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes
    and six frozen organism assertions. Their provenance supplies no link to the field
    plots.
  snapshot_sha256: 08017be6bd728717df245947fe5115cec4a344652af4a32f14c3de729685a512
  accessed_at: '2026-12-16T06:18:10.827839Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://cigrjournal.org/index.php/Ejounral/article/view/1073
  locator: Behera, Varshney and Goel (2009), Methods §§2.1, 2.4–2.5, Tables 3 and
    4, pp. 9–10, and the field mud observation in §3.3.4
  summary: The Indian rice field had silty clay loam with 42.00% silt and 25.18% clay.
    Mechanical puddling mixed the saturated soil with water. The researchers sampled
    the resulting suspension and observed mud flowing across planted rows. The penetrometer
    indicated a puddled layer 8.91 cm deep after one peg pass and 10.93 cm after two.
    The volume of soil settled from the sampled suspension after 48 hours was 19.40%
    of the starting volume after one pass and 30.13% after two. At 24 hours, mean
    cone penetration resistance over 0–15 cm was 254.85 kPa after one peg pass and
    211.78 kPa after two.
  snapshot_sha256: 2e9ba3e132303df299ce480e30d3ede924f93575307a472dd00c80ac9ceeedac
  accessed_at: '2026-12-16T06:18:10.827839Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/muddy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/puddled-field-muddy-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/puddled-field-muddy-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/puddled-field-muddy-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mechanical response of a field soil explicitly puddled under water
  outcome: supported
  summary: The main plots received one or two passes of the same peg puddler or one
    rotary pass. The 24-, 36- and 48-hour settling intervals were subplot treatments.
    The comparison uses the two peg treatments. Sections 3.1.1, 3.1.2 and 3.1.5 identify
    each selected contrast as significant. Table 3 gives critical differences at 0.05
    of 1.00 cm for depth and 2.00 percentage points for the puddling index. Table
    4 gives 29.67 kPa for the equipment-by-settling-time interaction. The resistance
    measurement spans soil beneath the measured puddled layer. Five randomly selected
    penetrometer positions per treatment were spatial subsamples. The paper describes
    a block analysis for puddling depth and index and a split-plot analysis for resistance,
    without specifying the number of independently assigned plots, the farm name or
    the field season.
  target_ids:
  - ENVO:00005771
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: puddled-field-muddy-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing bottle assay leaves the physical response of field-puddled soil
    unrepresented
  description: The Indian rice field had silty clay loam with 42.00% silt and 25.18%
    clay. Mechanical puddling mixed the saturated soil with water. The researchers
    sampled the resulting suspension and observed mud flowing across planted rows.
    The prior Thai paddy-clay graph concerns methane measured after biochar addition
    in reconstituted soil bottles. This separate Indian field study supplies a physical
    response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen
    organism assertions. Their provenance supplies no link to the field plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the one- versus two-pass field comparison of puddled depth, settled-soil
    volume fraction and 24-hour soil cone index.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify Table 3 depth and settled-volume values and the 24-hour Table 4 cone indices
    against the publisher original. Distinguish the depth of the muddy layer from
    the 0–15 cm penetrometer interval.
  - Retain the CLOSE grounding, six native assertions, previous graph and prior histories.
    Verify the one-owner projection, exact canary, schema, evidence and history.
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
limitations:
- The resistance measurement spans soil beneath the measured puddled layer. Five randomly
  selected penetrometer positions per treatment were spatial subsamples. The paper
  describes a block analysis for puddling depth and index and a split-plot analysis
  for resistance, without specifying the number of independently assigned plots, the
  farm name or the field season.
- The prior Thai paddy-clay graph concerns methane measured after biochar addition
  in reconstituted soil bottles. This separate Indian field study supplies a physical
  response. The GOLD Mud source, mapped CLOSE, has two ecosystem nodes and six frozen
  organism assertions. Their provenance supplies no link to the field plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T193513Z-muddy-paddy-biochar-methane
  relationship: Adds physically measured field evidence to the previous prepared-model
    review, retaining its scope and conclusions.
```
