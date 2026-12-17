# Deep ripping and soil salinity in two solonetzic blocks near Glenside

- Review: 20261217T015631Z-glenside-solonetz-deep-ripping
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:47:22.461709Z
- Finished UTC: 2026-12-17T01:56:31.126829Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three years after deep ripping, soil sampled at 30–45 cm in two irrigated solonetzic blocks had lower electrical conductivity, sodium adsorption ratio and soluble sodium fraction in the ripped strips than in the adjacent controls. These are individual paired observations within one heterogeneous field.

## Scope And Provenance

Three-year field response in the 30–45 cm layer of two chemically identified blocks at the Jerry Eliason farm near Glenside.

Selection: The workshop identifies Tuxford clay as Solonetz at the Jerry Eliason site. The final irrigation report separates the middle and north solonetzic blocks from the southern block and labels the corresponding strips and depths in Table 2.3.10.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6edc40e1b64dcf94e6e2430336f25e640733b8fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002255 | The native validation passed. |
| overlay | passed | True | ENVO:00002255 | The native validation passed. |
| strict | passed | True | ENVO:00002255 | The native validation passed. |

## Scientific And Domain Assessments

### Physical soil treatment and within-field salinity and soluble-sodium contrasts after deep ripping

evidence: supported. Targets: ENVO:00002255.

In autumn 1987, six alternating 30 × 400 m strips on the irrigated Jerry Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and unripped pairs. Ripping reached about 60 cm. The final field report classified the middle and north blocks as solonetzic from their B-horizon chemistry. The comparisons below use only those two pairs. At 30–45 cm in autumn 1990, electrical conductivity was 3.33 dS/m in the control and 2.73 dS/m in the ripped strip of the middle block. The north block gave 6.2 and 3.20 dS/m, respectively. The two blocks had one strip per condition. For the same depth and sampling, sodium adsorption ratio was 11.0 in the control and 5.2 in the ripped strip of the middle block, and 12.5 and 5.6 in the corresponding strips of the north block. At 30–45 cm, water-soluble sodium as a percentage of soluble cations was 67% in the middle control and 50% in the ripped strip. The north control and ripped strips gave 62% and 52%, respectively.

## Findings

### F1: The current Solonetz graphs lack a field comparison of deep ripping and soluble soil salts

minor / open / confirmed; issue key: glenside-solonetz-deep-ripping.

In autumn 1987, six alternating 30 × 400 m strips on the irrigated Jerry Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and unripped pairs. Ripping reached about 60 cm. The final field report classified the middle and north blocks as solonetzic from their B-horizon chemistry. The comparisons below use only those two pairs. At 30–45 cm in autumn 1990, electrical conductivity was 3.33 dS/m in the control and 2.73 dS/m in the ripped strip of the middle block. The north block gave 6.2 and 3.20 dS/m, respectively. The two blocks had one strip per condition. For the same depth and sampling, sodium adsorption ratio was 11.0 in the control and 5.2 in the ripped strip of the middle block, and 12.5 and 5.6 in the corresponding strips of the north block. At 30–45 cm, water-soluble sodium as a percentage of soluble cations was 67% in the middle control and 50% in the ripped strip. The north control and ripped strips gave 62% and 52%, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Glenside strip-pair comparison for the two confirmed solonetzic blocks and the 30–45 cm sampled interval.

- Preserve the two native prior graphs, their event bytes, the four source occurrences and the original native identity.
- Verify the field classification, two named blocks, matched control/ripped chemistry, sampling interval, units, systematic allocation and absence of block-specific tests against the original.
- Regenerate one owner and check graph schema, evidence, history and exact source hashes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/solonetz.yaml; Native identity and source attestation | supports | The workshop identifies Tuxford clay as Solonetz at the Jerry Eliason site. The final irrigation report separates the middle and north solonetzic blocks from the southern block and labels the corresponding strips and depths in Table 2.3.10. |
| E2 | https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content; §2.3, site-specific Materials and Methods pp. 95–97 and soil classification | supports | In autumn 1987, six alternating 30 × 400 m strips on the irrigated Jerry Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and unripped pairs. Ripping reached about 60 cm. The final field report classified the middle and north blocks as solonetzic from their B-horizon chemistry. The comparisons below use only those two pairs. |
| E3 | https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content; Table 2.3.10, JE Mid and North, 30–45 cm, EC column | supports | At 30–45 cm in autumn 1990, electrical conductivity was 3.33 dS/m in the control and 2.73 dS/m in the ripped strip of the middle block. The north block gave 6.2 and 3.20 dS/m, respectively. The two blocks had one strip per condition. |
| E4 | https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content; Table 2.3.10, JE Mid and North, 30–45 cm, SAR column | supports | For the same depth and sampling, sodium adsorption ratio was 11.0 in the control and 5.2 in the ripped strip of the middle block, and 12.5 and 5.6 in the corresponding strips of the north block. |
| E5 | https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content; Table 2.3.10, JE Mid and North, 30–45 cm, WSS column | supports | At 30–45 cm, water-soluble sodium as a percentage of soluble cations was 67% in the middle control and 50% in the ripped strip. The north control and ripped strips gave 62% and 52%, respectively. |
| E6 | https://hdl.handle.net/10388/10637; Workshop Methods and Table 1, J. Eliason field classification and tillage | supports | The workshop classifies the Jerry Eliason Tuxford clay field as Solonetz. |
| E7 | https://hdl.handle.net/10388/10637; Workshop Table 6, field-scale chemical results and statistical legend | supports | The summary statistics cover the field including the southern block; those tests cannot be assigned to an individual strip pair. |

## Limits And Additional Notes

- The 1990 physicochemical classification varied within the mapped Tuxford clay field. The middle and north blocks met the reported solonetzic criterion; the south block did not. Dale Eliason and Riopka were separate fields. The historical four GOLD organism assertions have no documented link to these plots.
- Three pairs of alternating strips were set up at Jerry Eliason. Allocation by strip number was systematic. One strip per treatment supplied the 30–45 cm comparison within each of the two selected blocks. The final report lists multiple subsamples and depth intervals. It gives no block-specific error interval or pairwise test for Table 2.3.10. The significance tests in site-level Table 2.3.6 and workshop Table 6 include the third block.
- All strips were irrigated. Soluble-ion measurements came from collected, air-dried soil samples; the authors did not measure the quantity of salt leached out of each interval. The sodium percentage is calculated for water-soluble cations, distinct from exchangeable sodium percentage. The published chemical sampling at the start used control strips only, so Table 2.3.10 provides concurrent post-treatment comparisons.
- The workshop Table 1 gives 60 cm for ripping depth and the detailed site report gives 61 cm. The earlier progress report characterized field blocks from earlier chemistry; the final 1990 block classification is used with the 1990 profile data. The two papers report the same trial.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T015631Z-glenside-solonetz-deep-ripping
kind: record
repository: CultureBotAI/HabitatMech
title: Deep ripping and soil salinity in two solonetzic blocks near Glenside
started_at: '2026-12-17T01:47:22.461709Z'
finished_at: '2026-12-17T01:56:31.126829Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the university-hosted original’s field design, field-specific
    soil classification and six individual paired numerical comparisons. Cross-checked
    Table 6 in the companion workshop paper and earlier progress measurements. A second
    curator independently confirmed the displayed block values and the broader scope
    of the site-level tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Three years after deep ripping, soil sampled at 30–45 cm in two irrigated
  solonetzic blocks had lower electrical conductivity, sodium adsorption ratio and
  soluble sodium fraction in the ripped strips than in the adjacent controls. These
  are individual paired observations within one heterogeneous field.
source:
  git_revision: 6edc40e1b64dcf94e6e2430336f25e640733b8fe
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: deef4614158f159cc9b47d8d9eda93bf915b823404e86991062b15fa149cdd85
    role: target
  - path: reviews/structured/20261215T190503Z-kumane-solonetz-field-reclamation/review.yaml
    sha256: 9b67ffcc85c73ffde4e757e77b5ac4a8b2db265e81e5b59c98faf58b3a353322
    role: context
targets:
- target_id: ENVO:00002255
  label: solonetz
  path: data/habitats/terrestrial/solonetz.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
scope:
  description: Three-year field response in the 30–45 cm layer of two chemically identified
    blocks at the Jerry Eliason farm near Glenside.
  selection: The workshop identifies Tuxford clay as Solonetz at the Jerry Eliason
    site. The final irrigation report separates the middle and north solonetzic blocks
    from the southern block and labels the corresponding strips and depths in Table
    2.3.10.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002255
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/solonetz.yaml
  locator: Native identity and source attestation
  summary: The workshop identifies Tuxford clay as Solonetz at the Jerry Eliason site.
    The final irrigation report separates the middle and north solonetzic blocks from
    the southern block and labels the corresponding strips and depths in Table 2.3.10.
  snapshot_sha256: deef4614158f159cc9b47d8d9eda93bf915b823404e86991062b15fa149cdd85
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content
  locator: §2.3, site-specific Materials and Methods pp. 95–97 and soil classification
  summary: In autumn 1987, six alternating 30 × 400 m strips on the irrigated Jerry
    Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and unripped
    pairs. Ripping reached about 60 cm. The final field report classified the middle
    and north blocks as solonetzic from their B-horizon chemistry. The comparisons
    below use only those two pairs.
  snapshot_sha256: da3b8c0a88edfcef484b2a4a27e40d3dbaa48e4aa08c6e08018287203dfe0eed
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content
  locator: Table 2.3.10, JE Mid and North, 30–45 cm, EC column
  summary: At 30–45 cm in autumn 1990, electrical conductivity was 3.33 dS/m in the
    control and 2.73 dS/m in the ripped strip of the middle block. The north block
    gave 6.2 and 3.20 dS/m, respectively. The two blocks had one strip per condition.
  snapshot_sha256: 1f3a9d279bd48d56b2e63a69c99b34e1e1246f0a38f9ee9d2028bf5a6515c63f
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content
  locator: Table 2.3.10, JE Mid and North, 30–45 cm, SAR column
  summary: For the same depth and sampling, sodium adsorption ratio was 11.0 in the
    control and 5.2 in the ripped strip of the middle block, and 12.5 and 5.6 in the
    corresponding strips of the north block.
  snapshot_sha256: 1f3a9d279bd48d56b2e63a69c99b34e1e1246f0a38f9ee9d2028bf5a6515c63f
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://harvest.usask.ca/server/api/core/bitstreams/7b46dca4-8466-4768-bc82-d682628471c2/content
  locator: Table 2.3.10, JE Mid and North, 30–45 cm, WSS column
  summary: At 30–45 cm, water-soluble sodium as a percentage of soluble cations was
    67% in the middle control and 50% in the ripped strip. The north control and ripped
    strips gave 62% and 52%, respectively.
  snapshot_sha256: 1f3a9d279bd48d56b2e63a69c99b34e1e1246f0a38f9ee9d2028bf5a6515c63f
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://hdl.handle.net/10388/10637
  locator: Workshop Methods and Table 1, J. Eliason field classification and tillage
  summary: The workshop classifies the Jerry Eliason Tuxford clay field as Solonetz.
  snapshot_sha256: 93be0e7287c452fde49efc85dacffb786f438cbd4936a1be619f5dd94c45c005
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://hdl.handle.net/10388/10637
  locator: Workshop Table 6, field-scale chemical results and statistical legend
  summary: The summary statistics cover the field including the southern block; those
    tests cannot be assigned to an individual strip pair.
  snapshot_sha256: 06132e665ffccd803b04706490b330e42f87b5408545c0708983bb71362cd28d
  accessed_at: '2026-12-17T01:56:31.126829Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/glenside-solonetz-deep-ripping/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/glenside-solonetz-deep-ripping/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/glenside-solonetz-deep-ripping/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical soil treatment and within-field salinity and soluble-sodium contrasts
    after deep ripping
  outcome: supported
  summary: In autumn 1987, six alternating 30 × 400 m strips on the irrigated Jerry
    Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and unripped
    pairs. Ripping reached about 60 cm. The final field report classified the middle
    and north blocks as solonetzic from their B-horizon chemistry. The comparisons
    below use only those two pairs. At 30–45 cm in autumn 1990, electrical conductivity
    was 3.33 dS/m in the control and 2.73 dS/m in the ripped strip of the middle block.
    The north block gave 6.2 and 3.20 dS/m, respectively. The two blocks had one strip
    per condition. For the same depth and sampling, sodium adsorption ratio was 11.0
    in the control and 5.2 in the ripped strip of the middle block, and 12.5 and 5.6
    in the corresponding strips of the north block. At 30–45 cm, water-soluble sodium
    as a percentage of soluble cations was 67% in the middle control and 50% in the
    ripped strip. The north control and ripped strips gave 62% and 52%, respectively.
  target_ids:
  - ENVO:00002255
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: glenside-solonetz-deep-ripping
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The current Solonetz graphs lack a field comparison of deep ripping and soluble
    soil salts
  description: In autumn 1987, six alternating 30 × 400 m strips on the irrigated
    Jerry Eliason farm near Glenside, Saskatchewan, formed three adjacent ripped and
    unripped pairs. Ripping reached about 60 cm. The final field report classified
    the middle and north blocks as solonetzic from their B-horizon chemistry. The
    comparisons below use only those two pairs. At 30–45 cm in autumn 1990, electrical
    conductivity was 3.33 dS/m in the control and 2.73 dS/m in the ripped strip of
    the middle block. The north block gave 6.2 and 3.20 dS/m, respectively. The two
    blocks had one strip per condition. For the same depth and sampling, sodium adsorption
    ratio was 11.0 in the control and 5.2 in the ripped strip of the middle block,
    and 12.5 and 5.6 in the corresponding strips of the north block. At 30–45 cm,
    water-soluble sodium as a percentage of soluble cations was 67% in the middle
    control and 50% in the ripped strip. The north control and ripped strips gave
    62% and 52%, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Glenside strip-pair comparison for the two confirmed solonetzic
    blocks and the 30–45 cm sampled interval.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two native prior graphs, their event bytes, the four source occurrences
    and the original native identity.
  - Verify the field classification, two named blocks, matched control/ripped chemistry,
    sampling interval, units, systematic allocation and absence of block-specific
    tests against the original.
  - Regenerate one owner and check graph schema, evidence, history and exact source
    hashes.
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
limitations:
- The 1990 physicochemical classification varied within the mapped Tuxford clay field.
  The middle and north blocks met the reported solonetzic criterion; the south block
  did not. Dale Eliason and Riopka were separate fields. The historical four GOLD
  organism assertions have no documented link to these plots.
- Three pairs of alternating strips were set up at Jerry Eliason. Allocation by strip
  number was systematic. One strip per treatment supplied the 30–45 cm comparison
  within each of the two selected blocks. The final report lists multiple subsamples
  and depth intervals. It gives no block-specific error interval or pairwise test
  for Table 2.3.10. The significance tests in site-level Table 2.3.6 and workshop
  Table 6 include the third block.
- All strips were irrigated. Soluble-ion measurements came from collected, air-dried
  soil samples; the authors did not measure the quantity of salt leached out of each
  interval. The sodium percentage is calculated for water-soluble cations, distinct
  from exchangeable sodium percentage. The published chemical sampling at the start
  used control strips only, so Table 2.3.10 provides concurrent post-treatment comparisons.
- The workshop Table 1 gives 60 cm for ripping depth and the detailed site report
  gives 61 cm. The earlier progress report characterized field blocks from earlier
  chemistry; the final 1990 block classification is used with the 1990 profile data.
  The two papers report the same trial.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T190503Z-kumane-solonetz-field-reclamation
  relationship: Sun et al. studied a nitrogen response in an incubation; the Kumane
    field comparison concerned exchangeable sodium following a different management
    package. The Glenside trial tests mechanical deep ripping in irrigated Solonetz
    and measures soil conductivity and soluble-cation chemistry.
```
