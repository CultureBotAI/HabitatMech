# Carbon isotope observations in soil under the labelled Rollainville hazel

- Review: 20261220T005433Z-rollainville-truffle-orchard-soil-and-extract-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T00:51:55.049795Z
- Finished UTC: 2026-12-20T00:54:33.913229Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The three soil compartments shared similar isotope ratios under the labelled tree, and the solid-soil series showed a date effect. The authors found no attributable tracer enrichment in the water-soluble extract.

## Scope And Provenance

Soil and extracted-water isotope measurements from the same two canopy tracer pulses used to trace host carbon into truffle tissues beneath one hazel in Rollainville.

Selection: Soil and extracted-water isotope measurements from the same two canopy tracer pulses used to trace host carbon into truffle tissues beneath one hazel in Rollainville.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fc378028dcb1cd486e10d90b090b52027eb41c06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |

## Scientific And Domain Assessments

### Field soil carbon isotope measurements alongside the host-to-truffle tracer study

graph: concern. Targets: habitatmech:GOLD.308838e7f5.

The three soil compartments shared similar isotope ratios under the labelled tree, and the solid-soil series showed a date effect. The authors found no attributable tracer enrichment in the water-soluble extract. The remaining five native study graphs have separate outcomes.

## Findings

### F1: The existing tracer graph omits the soil compartment and soil extract comparisons

minor / open / confirmed; issue key: rollainville-truffle-orchard-soil-and-extract-carbon.

The same field experiment quantified isotope ratios in bulk, mycorrhizospheric and ascocarp-adhering soils and in their water extracts. The earlier graph covers host-derived carbon in mycorrhizas and ascocarps.

## Recommended Actions And Acceptance Checks

### ACT1

Add the additional soil sampling context, solid-soil carbon isotope comparison and the isotope comparison for water extracts to the Rollainville study.

- Preserve the four field subsamples under one tree and distinguish the laboratory water extract from field porewater.
- Retain the final March date contrast, the compartment null and the limited extract isotope result.
- Verify preservation of the three earlier edges, the five neighboring graphs and all prior events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.308838e7f5; Existing Rollainville field isotope graph in the truffle orchard soil record | supports | Three earlier edges document the two host canopy pulses and recovery of label in mycorrhizas and truffle fruit bodies. |
| E2 | 20261211T000523Z-truffle-orchard-soil-applied-field-graphs; Applied field graphs assessment | supports | The existing record-level assessment identifies the native soil owner and study. |
| E3 | DOI:10.1371/journal.pone.0064626; Methods, Sampling p. 2 and Soil / Soil water extracts p. 3 | supports | Le Tacon and colleagues sampled 0–10 cm soil in four 1 m² quadrats under the labelled Rollainville hazel on eight dates spanning July 2010 to March 2011. Bulk soil was at least 10 cm from mycorrhizas or ascocarps. The two adhering soils came from mycorrhizal roots and ascocarps. Availability varied by date. The quadrats subsample one tree. |
| E4 | DOI:10.1371/journal.pone.0064626; Results, Soil and Soil Water Extracts p. 6 and Table 6 with footnote p. 7 | supports | Table 6 and the Results report mean soil δ¹³C of −25.22‰ from July through January. The three compartments had no significant overall difference or compartment-by-date interaction. The analysis across dates detected a date effect (P = .0011), with the final March sample higher than at days 1, 98 and 130 after the first pulse. The date contrast alone does not establish tracer enrichment. |
| E5 | DOI:10.1371/journal.pone.0064626; Results, Soil and Soil Water Extracts p. 6 and Table 7 with footnote p. 7 | supports | Table 7 and the Results give an average δ¹³C of −24.45‰ for water extracts of the three soils. The authors report no detectable isotope enrichment, no significant difference among compartments and stable isotope values through the sampled period. They extracted collected soil with distilled water. The result is specific to this extracted pool and the sampling dates and has no published quantitative upper bound on transfer. |

## Limits And Additional Notes

- The four cardinal-direction plots and repeated dates represent subsamples of one labelled tree. Availability differed by material and harvest date.
- The soil results are for bulk, mycorrhizospheric and ascocarp-adhering material at 0–10 cm. The liquid was extracted from collected soil using distilled water.
- The paper gives no quantitative detection bound for tracer in these soil or extract pools. Sampling cannot rule out transient or dilute transfer.
- Table 7 also reports a slight date effect without identifying its response variable. The soluble-mass row and wording in the Results differ, so neither the mass estimates nor this date P value is assigned to the extract isotope response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T005433Z-rollainville-truffle-orchard-soil-and-extract-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon isotope observations in soil under the labelled Rollainville hazel
started_at: '2026-12-20T00:51:55.049795Z'
finished_at: '2026-12-20T00:54:33.913229Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Methods, Results and printed Tables 6–7, verified
    the field units and both isotope means, and checked the limits of the reported
    null.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The three soil compartments shared similar isotope ratios under the labelled
  tree, and the solid-soil series showed a date effect. The authors found no attributable
  tracer enrichment in the water-soluble extract.
source:
  git_revision: fc378028dcb1cd486e10d90b090b52027eb41c06
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: 93c310e37e1256cdeaa24b799fb999c403f2f423232530dfa70c181600c06c9c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T000523Z-truffle-orchard-soil-applied-field-graphs/review.yaml
    sha256: aae4b1c06423569b6e15f0b10af450644350508e9c4897424ae0350611857fdb
    role: context
  - path: reviews/structured/20261219T171927Z-maials-truffle-orchard-soil-water-mulch-and-mycelium/review.yaml
    sha256: 393ffc43d8d76f1323f575095e5bd3323d69da14d9a2652b4359dcf22fd58744
    role: context
targets:
- target_id: habitatmech:GOLD.308838e7f5
  label: truffle orchard soil
  path: data/habitats/terrestrial/truffle_orchard.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
scope:
  description: Soil and extracted-water isotope measurements from the same two canopy
    tracer pulses used to trace host carbon into truffle tissues beneath one hazel
    in Rollainville.
  selection: Soil and extracted-water isotope measurements from the same two canopy
    tracer pulses used to trace host carbon into truffle tissues beneath one hazel
    in Rollainville.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.308838e7f5
  locator: Existing Rollainville field isotope graph in the truffle orchard soil record
  summary: Three earlier edges document the two host canopy pulses and recovery of
    label in mycorrhizas and truffle fruit bodies.
  snapshot_sha256: 93c310e37e1256cdeaa24b799fb999c403f2f423232530dfa70c181600c06c9c
  accessed_at: '2026-12-20T00:54:33.913229Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: 20261211T000523Z-truffle-orchard-soil-applied-field-graphs
  locator: Applied field graphs assessment
  summary: The existing record-level assessment identifies the native soil owner and
    study.
  snapshot_sha256: aae4b1c06423569b6e15f0b10af450644350508e9c4897424ae0350611857fdb
  accessed_at: '2026-12-20T00:54:33.913229Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0064626
  locator: Methods, Sampling p. 2 and Soil / Soil water extracts p. 3
  summary: Le Tacon and colleagues sampled 0–10 cm soil in four 1 m² quadrats under
    the labelled Rollainville hazel on eight dates spanning July 2010 to March 2011.
    Bulk soil was at least 10 cm from mycorrhizas or ascocarps. The two adhering soils
    came from mycorrhizal roots and ascocarps. Availability varied by date. The quadrats
    subsample one tree.
  snapshot_sha256: cec04a1e50ab048738e261151e312400dbc0f731696933b23143fbfa649d2466
  accessed_at: '2026-12-20T00:54:33.913229Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0064626
  locator: Results, Soil and Soil Water Extracts p. 6 and Table 6 with footnote p.
    7
  summary: Table 6 and the Results report mean soil δ¹³C of −25.22‰ from July through
    January. The three compartments had no significant overall difference or compartment-by-date
    interaction. The analysis across dates detected a date effect (P = .0011), with
    the final March sample higher than at days 1, 98 and 130 after the first pulse.
    The date contrast alone does not establish tracer enrichment.
  snapshot_sha256: cec04a1e50ab048738e261151e312400dbc0f731696933b23143fbfa649d2466
  accessed_at: '2026-12-20T00:54:33.913229Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0064626
  locator: Results, Soil and Soil Water Extracts p. 6 and Table 7 with footnote p.
    7
  summary: Table 7 and the Results give an average δ¹³C of −24.45‰ for water extracts
    of the three soils. The authors report no detectable isotope enrichment, no significant
    difference among compartments and stable isotope values through the sampled period.
    They extracted collected soil with distilled water. The result is specific to
    this extracted pool and the sampling dates and has no published quantitative upper
    bound on transfer.
  snapshot_sha256: cec04a1e50ab048738e261151e312400dbc0f731696933b23143fbfa649d2466
  accessed_at: '2026-12-20T00:54:33.913229Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/truffle_orchard.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/rollainville-truffle-orchard-soil-and-extract-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/rollainville-truffle-orchard-soil-and-extract-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/rollainville-truffle-orchard-soil-and-extract-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Field soil carbon isotope measurements alongside the host-to-truffle tracer
    study
  outcome: concern
  summary: The three soil compartments shared similar isotope ratios under the labelled
    tree, and the solid-soil series showed a date effect. The authors found no attributable
    tracer enrichment in the water-soluble extract. The remaining five native study
    graphs have separate outcomes.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: rollainville-truffle-orchard-soil-and-extract-carbon
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The existing tracer graph omits the soil compartment and soil extract comparisons
  description: The same field experiment quantified isotope ratios in bulk, mycorrhizospheric
    and ascocarp-adhering soils and in their water extracts. The earlier graph covers
    host-derived carbon in mycorrhizas and ascocarps.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the additional soil sampling context, solid-soil carbon isotope
    comparison and the isotope comparison for water extracts to the Rollainville study.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four field subsamples under one tree and distinguish the laboratory
    water extract from field porewater.
  - Retain the final March date contrast, the compartment null and the limited extract
    isotope result.
  - Verify preservation of the three earlier edges, the five neighboring graphs and
    all prior events.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
limitations:
- The four cardinal-direction plots and repeated dates represent subsamples of one
  labelled tree. Availability differed by material and harvest date.
- The soil results are for bulk, mycorrhizospheric and ascocarp-adhering material
  at 0–10 cm. The liquid was extracted from collected soil using distilled water.
- The paper gives no quantitative detection bound for tracer in these soil or extract
  pools. Sampling cannot rule out transient or dilute transfer.
- Table 7 also reports a slight date effect without identifying its response variable.
  The soluble-mass row and wording in the Results differ, so neither the mass estimates
  nor this date P value is assigned to the extract isotope response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T000523Z-truffle-orchard-soil-applied-field-graphs
  relationship: follows_up
```
