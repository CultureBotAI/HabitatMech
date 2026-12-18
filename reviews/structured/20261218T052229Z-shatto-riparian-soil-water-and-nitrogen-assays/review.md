# Review the size of the stream-water response in Shatto Ditch riparian soil

- Review: 20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:20:27.242170Z
- Finished UTC: 2026-12-18T05:22:29.399466Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The current riparian-soil graph gives the direction of the stream-water effect. Figure 4a quantifies two distinct base-flow responses and prints a post-flood baseline too small to appear at the plotted scale.

## Scope And Provenance

Check the measured potential rates in restored riparian surface soil from the April and July 2010 visits. Inspect the separate May inundation assays to establish their scope.

Selection: Five sampling sites were spaced along one restored agricultural stream. The investigators pooled 0–5 cm soil cores within each site before the laboratory comparisons. Soil collected under base flow was assayed at its field moisture or after addition of unfiltered stream water. The April and July source waters contained 7.9 and 4.2 mg nitrate-N/L.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 17365edfc9be0de5078f9f2ef6c28b461e4695e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |

## Scientific And Domain Assessments

### Date-specific magnitude of the stream-water effect on shallow riparian soil

graph: concern. Targets: habitatmech:GOLD.e87336ed95.

In Fig. 4a, field-moisture and stream-water soils averaged approximately 0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture mean and SE are printed in the caption. Other means are read from bars with SE. The within-date comparison was significant on each visit (Results §3.2, Tukey P &lt; 0.02; Fig. 4 caption defines distinct letters at P &lt; 0.01). The addition changed moisture and chemistry together. Figure 4a labels the second visit July, while Methods §2.4 describes it as one month after the May flood. At both base-flow visits, additional nitrate, glucose or both gave rates comparable to stream water alone (all pairwise P &gt; 0.6).

## Findings

### F1: The post-flood control is known precisely and varies markedly from the earlier soil baseline

minor / open / confirmed; issue key: shatto-riparian-soil-water-and-nitrogen-assays.

In Fig. 4a, field-moisture and stream-water soils averaged approximately 0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture mean and SE are printed in the caption. Other means are read from bars with SE. The within-date comparison was significant on each visit (Results §3.2, Tukey P &lt; 0.02; Fig. 4 caption defines distinct letters at P &lt; 0.01). The addition changed moisture and chemistry together. Figure 4a labels the second visit July, while Methods §2.4 describes it as one month after the May flood. At both base-flow visits, additional nitrate, glucose or both gave rates comparable to stream water alone (all pairwise P &gt; 0.6).

## Recommended Actions And Acceptance Checks

### ACT1

Record the two base-flow soil comparisons with their units, uncertainty and within-date test in the existing evidence note.

- Verify the April and July dry and stream-water rates and the exact July baseline against Figure 4a.
- Check the five-site sampling frame, assay mass and time denominator, and scope of statistical comparisons.
- Keep the separate natural inundation observations and the other two riparian soil studies distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1029/2012JG001950; Roley et al. (2012), Experiment 2 §2.4 and Results §3.2 | supports | Five sampling sites were spaced along one restored agricultural stream. The investigators pooled 0–5 cm soil cores within each site before the laboratory comparisons. Soil collected under base flow was assayed at its field moisture or after addition of unfiltered stream water. The April and July source waters contained 7.9 and 4.2 mg nitrate-N/L. |
| E2 | https://doi.org/10.1029/2012JG001950; Published Fig. 4a, April and July 2010 bars and numerical post-flood field-moisture mean | supports | In Fig. 4a, field-moisture and stream-water soils averaged approximately 0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture mean and SE are printed in the caption. Other means are read from bars with SE. The within-date comparison was significant on each visit (Results §3.2, Tukey P &lt; 0.02; Fig. 4 caption defines distinct letters at P &lt; 0.01). The addition changed moisture and chemistry together. Figure 4a labels the second visit July, while Methods §2.4 describes it as one month after the May flood. At both base-flow visits, additional nitrate, glucose or both gave rates comparable to stream water alone (all pairwise P &gt; 0.6). |
| E3 | https://doi.org/10.1029/2012JG001950; Published Fig. 4b and §3.2 paragraph 40 | supports | Under the separate natural May flood, soils assayed with stream water alone averaged approximately 0.30, 0.33 and 0.51 µg N₂O–N g⁻¹ dry soil h⁻¹ on flood days 1, 2 and 4. The dry assay arm was omitted during the flood. Fig. 4b letters compare amendments within a day. Results report a time regression over the event (R²=0.629, P&lt;0.001) without specifying a pairwise test for these three unamended means. |

## Limits And Additional Notes

- One 2010 flood at one stream. The dates, site composites and bottles represent different levels of sampling.
- The endpoint is net nitrous oxide accumulated under the acetylene-block assay and normalized to dry soil and time. The authors separately estimated reach-wide field nitrogen removal.
- Field moisture and stream-water amended samples are a material contrast between laboratory arms. Their difference cannot isolate nitrate supply or inundation alone.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays
kind: record
repository: CultureBotAI/HabitatMech
title: Review the size of the stream-water response in Shatto Ditch riparian soil
started_at: '2026-12-18T05:20:27.242170Z'
finished_at: '2026-12-18T05:22:29.399466Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original graph, numerical
    caption, units, field design and hypothesis tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The current riparian-soil graph gives the direction of the stream-water effect.
  Figure 4a quantifies two distinct base-flow responses and prints a post-flood baseline
  too small to appear at the plotted scale.
source:
  git_revision: 17365edfc9be0de5078f9f2ef6c28b461e4695e8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/riparian_zone.yaml
    sha256: 46892eb73d8bbf78c46103d7883abb65c0876d2d7b123555a5b5700e770c74ed
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: c7a82bb6a93cf0a93fd2d4ae015ed8cb80df4829e89c4b766b9f44e3dea21512
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T060747Z-bear-creek-riparian-soil-infiltration/review.yaml
    sha256: 22be1491a5d229c339fadbfc88e266939b3696b74cdbe5c05705eb0dd5c0e56a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e87336ed95
  label: riparian zone soil
  path: data/habitats/terrestrial/riparian_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
scope:
  description: Check the measured potential rates in restored riparian surface soil
    from the April and July 2010 visits. Inspect the separate May inundation assays
    to establish their scope.
  selection: Five sampling sites were spaced along one restored agricultural stream.
    The investigators pooled 0–5 cm soil cores within each site before the laboratory
    comparisons. Soil collected under base flow was assayed at its field moisture
    or after addition of unfiltered stream water. The April and July source waters
    contained 7.9 and 4.2 mg nitrate-N/L.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e87336ed95
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Roley et al. (2012), Experiment 2 §2.4 and Results §3.2
  summary: Five sampling sites were spaced along one restored agricultural stream.
    The investigators pooled 0–5 cm soil cores within each site before the laboratory
    comparisons. Soil collected under base flow was assayed at its field moisture
    or after addition of unfiltered stream water. The April and July source waters
    contained 7.9 and 4.2 mg nitrate-N/L.
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
  accessed_at: '2026-12-18T05:22:29.399466Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Published Fig. 4a, April and July 2010 bars and numerical post-flood field-moisture
    mean
  summary: In Fig. 4a, field-moisture and stream-water soils averaged approximately
    0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding
    means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture
    mean and SE are printed in the caption. Other means are read from bars with SE.
    The within-date comparison was significant on each visit (Results §3.2, Tukey
    P < 0.02; Fig. 4 caption defines distinct letters at P < 0.01). The addition changed
    moisture and chemistry together. Figure 4a labels the second visit July, while
    Methods §2.4 describes it as one month after the May flood. At both base-flow
    visits, additional nitrate, glucose or both gave rates comparable to stream water
    alone (all pairwise P > 0.6).
  snapshot_sha256: 10f2b6e8dbea02a5dd20f22da130fa2446bfa6ac4cd2e1558463307b37f809dd
  accessed_at: '2026-12-18T05:22:29.399466Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Published Fig. 4b and §3.2 paragraph 40
  summary: Under the separate natural May flood, soils assayed with stream water alone
    averaged approximately 0.30, 0.33 and 0.51 µg N₂O–N g⁻¹ dry soil h⁻¹ on flood
    days 1, 2 and 4. The dry assay arm was omitted during the flood. Fig. 4b letters
    compare amendments within a day. Results report a time regression over the event
    (R²=0.629, P<0.001) without specifying a pairwise test for these three unamended
    means.
  snapshot_sha256: 10f2b6e8dbea02a5dd20f22da130fa2446bfa6ac4cd2e1558463307b37f809dd
  accessed_at: '2026-12-18T05:22:29.399466Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riparian_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shatto-riparian-soil-water-and-nitrogen-assays/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shatto-riparian-soil-water-and-nitrogen-assays/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shatto-riparian-soil-water-and-nitrogen-assays/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Date-specific magnitude of the stream-water effect on shallow riparian soil
  outcome: concern
  summary: In Fig. 4a, field-moisture and stream-water soils averaged approximately
    0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding
    means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture
    mean and SE are printed in the caption. Other means are read from bars with SE.
    The within-date comparison was significant on each visit (Results §3.2, Tukey
    P < 0.02; Fig. 4 caption defines distinct letters at P < 0.01). The addition changed
    moisture and chemistry together. Figure 4a labels the second visit July, while
    Methods §2.4 describes it as one month after the May flood. At both base-flow
    visits, additional nitrate, glucose or both gave rates comparable to stream water
    alone (all pairwise P > 0.6).
  target_ids:
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: shatto-riparian-soil-water-and-nitrogen-assays
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The post-flood control is known precisely and varies markedly from the earlier
    soil baseline
  description: In Fig. 4a, field-moisture and stream-water soils averaged approximately
    0.15 and 1.01 µg N₂O–N g⁻¹ dry soil h⁻¹ in April 2010. In July, the corresponding
    means were 0.0017 ± 0.0007 and about 0.33 in the same units. The July field-moisture
    mean and SE are printed in the caption. Other means are read from bars with SE.
    The within-date comparison was significant on each visit (Results §3.2, Tukey
    P < 0.02; Fig. 4 caption defines distinct letters at P < 0.01). The addition changed
    moisture and chemistry together. Figure 4a labels the second visit July, while
    Methods §2.4 describes it as one month after the May flood. At both base-flow
    visits, additional nitrate, glucose or both gave rates comparable to stream water
    alone (all pairwise P > 0.6).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the two base-flow soil comparisons with their units, uncertainty
    and within-date test in the existing evidence note.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the April and July dry and stream-water rates and the exact July baseline
    against Figure 4a.
  - Check the five-site sampling frame, assay mass and time denominator, and scope
    of statistical comparisons.
  - Keep the separate natural inundation observations and the other two riparian soil
    studies distinct.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
limitations:
- One 2010 flood at one stream. The dates, site composites and bottles represent different
  levels of sampling.
- The endpoint is net nitrous oxide accumulated under the acetylene-block assay and
  normalized to dry soil and time. The authors separately estimated reach-wide field
  nitrogen removal.
- Field moisture and stream-water amended samples are a material contrast between
  laboratory arms. Their difference cannot isolate nitrate supply or inundation alone.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T060747Z-bear-creek-riparian-soil-infiltration
  relationship: Builds on the latest riparian-soil record and retains the separate
    Bear Creek infiltration experiment.
```
