# Review the Bispgården E-horizon mineral amendment

- Review: 20261217T170804Z-bispgarden-boreal-e-horizon-mineral-surfaces
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:05:52.200230Z
- Finished UTC: 2026-12-17T17:08:04.992748Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

E-horizon soil recovered from biotite surfaces after four years contained more chitin-derived glucosamine and released more fluorescein in a hydrolysis assay than depth-matched bulk soil.

## Scope And Provenance

Evaluate the response of E-horizon soil found on buried mineral surfaces.

Selection: The GOLD path names the E horizon of a boreal forest or taiga. The inventory carries the leaf with zero direct organism members. Olofsson explicitly compared soil from the E horizon of a conifer-forest Podzol in the Bispgården catchment in Sweden.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 716d2ec9e9adcf70380e1ff9b3f8f938cc4e6ef3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7bbfe1f8d2 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml | generated | boreal forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |

## Scientific And Domain Assessments

### Biotite-associated soil chemistry and enzyme activity in a boreal forest E horizon

evidence: supported. Targets: habitatmech:GOLD.7bbfe1f8d2.

Madelen Olofsson studied the eluvial E horizon beneath an 80–90-year-old stand of Norway spruce and Scots pine at Bispgården in central Sweden. The sites for soil recovery at the base of this horizon averaged 14 cm below the surface. The investigators placed duplicate pieces of each mineral at horizon boundaries, including beneath the E horizon, in June 2009. In October 2013 they recovered soil adhering to the mineral surfaces and collected bulk soil at matching depths. The E-horizon biotite and bulk-soil samples came from a single forest catchment. For E-horizon soil recovered from biotite surfaces, Table 5 gives mean chitin-derived glucosamine of 0.88 mmol/kg dry soil, compared with 0.31 in the corresponding bulk soil and 0.46 around apatite. The author reports higher values near biotite than in both comparators under the stated within-horizon P &lt; 0.05 criterion. Glucosamine is a fungal biomass proxy that can include residues. Table 5 gives 0.88 mmol fluorescein formed/kg dry soil in the E-horizon material on biotite, compared with 0.43 in bulk soil and 0.50 in soil on apatite. The author reports higher hydrolysis beside biotite than in both comparators at P &lt; 0.05. The table reports a product amount per dry-soil mass without a time denominator. Duplicate mineral pieces sampled one forest installation. The text supplies neither a distinct count of independent bulk sampling locations nor errors for the Table 5 means. Laboratory assays characterize the recovered soil after field deployment. Soil organic material, living fungi and residual chitin contribute differently to the two endpoints. The measurements do not establish a mineral dissolution rate, iron transfer or an identified organism responsible for hydrolysis.

## Findings

### F1: The boreal E horizon can carry the Bispgården mineral-associated soil assays

minor / open / confirmed; issue key: bispgarden-boreal-e-horizon-mineral-surfaces.

E-horizon soil recovered from biotite surfaces after four years contained more chitin-derived glucosamine and released more fluorescein in a hydrolysis assay than depth-matched bulk soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field-deployed mineral comparison and its measured laboratory endpoints.

- Preserve the earlier isolate and forest efflux studies and native source membership.
- Use the soil recovered from mineral surfaces, the E-horizon boundary depth, four-year duration and the single catchment.
- Retain the dry-soil denominator, the glucosamine proxy and the absence of a time denominator or specimen-level error.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.7bbfe1f8d2; GOLD boreal forest E-horizon path and source record. | supports | The GOLD path names the E horizon of a boreal forest or taiga. The inventory carries the leaf with zero direct organism members. Olofsson explicitly compared soil from the E horizon of a conifer-forest Podzol in the Bispgården catchment in Sweden. |
| E2 | https://miun.diva-portal.org/smash/get/diva2:857185/FULLTEXT01.pdf; Sections 2.1 and 2.3.1, site and field placement; Fig. 12. | supports | Madelen Olofsson studied the eluvial E horizon beneath an 80–90-year-old stand of Norway spruce and Scots pine at Bispgården in central Sweden. The sites for soil recovery at the base of this horizon averaged 14 cm below the surface. The investigators placed duplicate pieces of each mineral at horizon boundaries, including beneath the E horizon, in June 2009. In October 2013 they recovered soil adhering to the mineral surfaces and collected bulk soil at matching depths. The E-horizon biotite and bulk-soil samples came from a single forest catchment. |
| E3 | https://miun.diva-portal.org/smash/get/diva2:857185/FULLTEXT01.pdf; Thesis Table 5 E-horizon rows, footnotes a/b, and following within-horizon significance statements. | supports | For E-horizon soil recovered from biotite surfaces, Table 5 gives mean chitin-derived glucosamine of 0.88 mmol/kg dry soil, compared with 0.31 in the corresponding bulk soil and 0.46 around apatite. The author reports higher values near biotite than in both comparators under the stated within-horizon P &lt; 0.05 criterion. Glucosamine is a fungal biomass proxy that can include residues. Table 5 gives 0.88 mmol fluorescein formed/kg dry soil in the E-horizon material on biotite, compared with 0.43 in bulk soil and 0.50 in soil on apatite. The author reports higher hydrolysis beside biotite than in both comparators at P &lt; 0.05. The table reports a product amount per dry-soil mass without a time denominator. Duplicate mineral pieces sampled one forest installation. The text supplies neither a distinct count of independent bulk sampling locations nor errors for the Table 5 means. Laboratory assays characterize the recovered soil after field deployment. Soil organic material, living fungi and residual chitin contribute differently to the two endpoints. The measurements do not establish a mineral dissolution rate, iron transfer or an identified organism responsible for hydrolysis. |
| E4 | 20261215T213935Z-hyytiala-boreal-e-horizon-efflux; Hyytiälä field efflux and previous Bispgården isolate evidence. | supports | The Bispgården isolate study already on this record measured siderophore recovery from cultures. Its locality overlaps the mineral amendment trial. The other prior study measured carbon dioxide efflux over exposed E-horizon soil at Hyytiälä. The present comparisons use soil from the mineral surfaces and depth-matched bulk soil. |

## Limits And Additional Notes

- Duplicate mineral pieces sampled one forest installation. The text supplies neither a distinct count of independent bulk sampling locations nor errors for the Table 5 means. Laboratory assays characterize the recovered soil after field deployment. Soil organic material, living fungi and residual chitin contribute differently to the two endpoints. The measurements do not establish a mineral dissolution rate, iron transfer or an identified organism responsible for hydrolysis.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T170804Z-bispgarden-boreal-e-horizon-mineral-surfaces
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Bispgården E-horizon mineral amendment
started_at: '2026-12-17T17:05:52.200230Z'
finished_at: '2026-12-17T17:08:04.992748Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original 2015 thesis site description, mineral placement,
    Table 5 footnotes, E-horizon means and within-horizon significance statement.
    I compared the field site and endpoints with both previous graphs. A second reader
    independently read the original values, time interval, soil fractions, units and
    replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: E-horizon soil recovered from biotite surfaces after four years contained
  more chitin-derived glucosamine and released more fluorescein in a hydrolysis assay
  than depth-matched bulk soil.
source:
  git_revision: 716d2ec9e9adcf70380e1ff9b3f8f938cc4e6ef3
  state: git_commit
  inputs:
  - path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    sha256: a11d64e2241d7f66cdabbb0ef10f08048b0e4143ae6ff00a427cb03eacd8e0cf
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
    sha256: e1548e7180ddb40aef16145427b25757fac93ecf6481eb8ebe86e02652d26ba8
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T213935Z-hyytiala-boreal-e-horizon-efflux/review.yaml
    sha256: 33f633a10a0eb9380b24658d3df008709444a4860a7b77b7de9bda9c2aa50b56
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.7bbfe1f8d2
  label: boreal forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the response of E-horizon soil found on buried mineral surfaces.
  selection: The GOLD path names the E horizon of a boreal forest or taiga. The inventory
    carries the leaf with zero direct organism members. Olofsson explicitly compared
    soil from the E horizon of a conifer-forest Podzol in the Bispgården catchment
    in Sweden.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.7bbfe1f8d2
  locator: GOLD boreal forest E-horizon path and source record.
  summary: The GOLD path names the E horizon of a boreal forest or taiga. The inventory
    carries the leaf with zero direct organism members. Olofsson explicitly compared
    soil from the E horizon of a conifer-forest Podzol in the Bispgården catchment
    in Sweden.
  snapshot_sha256: e1548e7180ddb40aef16145427b25757fac93ecf6481eb8ebe86e02652d26ba8
  accessed_at: '2026-12-17T17:08:04.992748Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://miun.diva-portal.org/smash/get/diva2:857185/FULLTEXT01.pdf
  locator: Sections 2.1 and 2.3.1, site and field placement; Fig. 12.
  summary: Madelen Olofsson studied the eluvial E horizon beneath an 80–90-year-old
    stand of Norway spruce and Scots pine at Bispgården in central Sweden. The sites
    for soil recovery at the base of this horizon averaged 14 cm below the surface.
    The investigators placed duplicate pieces of each mineral at horizon boundaries,
    including beneath the E horizon, in June 2009. In October 2013 they recovered
    soil adhering to the mineral surfaces and collected bulk soil at matching depths.
    The E-horizon biotite and bulk-soil samples came from a single forest catchment.
  snapshot_sha256: 6a0ff1443e21b2804fbb3b8766cbefa8289d85e7801b248ffcfba7af3d881741
  accessed_at: '2026-12-17T17:08:04.992748Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://miun.diva-portal.org/smash/get/diva2:857185/FULLTEXT01.pdf
  locator: Thesis Table 5 E-horizon rows, footnotes a/b, and following within-horizon
    significance statements.
  summary: For E-horizon soil recovered from biotite surfaces, Table 5 gives mean
    chitin-derived glucosamine of 0.88 mmol/kg dry soil, compared with 0.31 in the
    corresponding bulk soil and 0.46 around apatite. The author reports higher values
    near biotite than in both comparators under the stated within-horizon P < 0.05
    criterion. Glucosamine is a fungal biomass proxy that can include residues. Table
    5 gives 0.88 mmol fluorescein formed/kg dry soil in the E-horizon material on
    biotite, compared with 0.43 in bulk soil and 0.50 in soil on apatite. The author
    reports higher hydrolysis beside biotite than in both comparators at P < 0.05.
    The table reports a product amount per dry-soil mass without a time denominator.
    Duplicate mineral pieces sampled one forest installation. The text supplies neither
    a distinct count of independent bulk sampling locations nor errors for the Table
    5 means. Laboratory assays characterize the recovered soil after field deployment.
    Soil organic material, living fungi and residual chitin contribute differently
    to the two endpoints. The measurements do not establish a mineral dissolution
    rate, iron transfer or an identified organism responsible for hydrolysis.
  snapshot_sha256: 2c744c6a4b7c6c1b59bb22069bba5d3fc2aa63a34ad56ae7935d021e76777558
  accessed_at: '2026-12-17T17:08:04.992748Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T213935Z-hyytiala-boreal-e-horizon-efflux
  locator: Hyytiälä field efflux and previous Bispgården isolate evidence.
  summary: The Bispgården isolate study already on this record measured siderophore
    recovery from cultures. Its locality overlaps the mineral amendment trial. The
    other prior study measured carbon dioxide efflux over exposed E-horizon soil at
    Hyytiälä. The present comparisons use soil from the mineral surfaces and depth-matched
    bulk soil.
  snapshot_sha256: 33f633a10a0eb9380b24658d3df008709444a4860a7b77b7de9bda9c2aa50b56
  accessed_at: '2026-12-17T17:08:04.992748Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bispgarden-boreal-e-horizon-mineral-surfaces/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bispgarden-boreal-e-horizon-mineral-surfaces/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bispgarden-boreal-e-horizon-mineral-surfaces/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Biotite-associated soil chemistry and enzyme activity in a boreal forest
    E horizon
  outcome: supported
  summary: Madelen Olofsson studied the eluvial E horizon beneath an 80–90-year-old
    stand of Norway spruce and Scots pine at Bispgården in central Sweden. The sites
    for soil recovery at the base of this horizon averaged 14 cm below the surface.
    The investigators placed duplicate pieces of each mineral at horizon boundaries,
    including beneath the E horizon, in June 2009. In October 2013 they recovered
    soil adhering to the mineral surfaces and collected bulk soil at matching depths.
    The E-horizon biotite and bulk-soil samples came from a single forest catchment.
    For E-horizon soil recovered from biotite surfaces, Table 5 gives mean chitin-derived
    glucosamine of 0.88 mmol/kg dry soil, compared with 0.31 in the corresponding
    bulk soil and 0.46 around apatite. The author reports higher values near biotite
    than in both comparators under the stated within-horizon P < 0.05 criterion. Glucosamine
    is a fungal biomass proxy that can include residues. Table 5 gives 0.88 mmol fluorescein
    formed/kg dry soil in the E-horizon material on biotite, compared with 0.43 in
    bulk soil and 0.50 in soil on apatite. The author reports higher hydrolysis beside
    biotite than in both comparators at P < 0.05. The table reports a product amount
    per dry-soil mass without a time denominator. Duplicate mineral pieces sampled
    one forest installation. The text supplies neither a distinct count of independent
    bulk sampling locations nor errors for the Table 5 means. Laboratory assays characterize
    the recovered soil after field deployment. Soil organic material, living fungi
    and residual chitin contribute differently to the two endpoints. The measurements
    do not establish a mineral dissolution rate, iron transfer or an identified organism
    responsible for hydrolysis.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bispgarden-boreal-e-horizon-mineral-surfaces
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal E horizon can carry the Bispgården mineral-associated soil assays
  description: E-horizon soil recovered from biotite surfaces after four years contained
    more chitin-derived glucosamine and released more fluorescein in a hydrolysis
    assay than depth-matched bulk soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field-deployed mineral comparison and its measured laboratory
    endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier isolate and forest efflux studies and native source membership.
  - Use the soil recovered from mineral surfaces, the E-horizon boundary depth, four-year
    duration and the single catchment.
  - Retain the dry-soil denominator, the glucosamine proxy and the absence of a time
    denominator or specimen-level error.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
limitations:
- Duplicate mineral pieces sampled one forest installation. The text supplies neither
  a distinct count of independent bulk sampling locations nor errors for the Table
  5 means. Laboratory assays characterize the recovered soil after field deployment.
  Soil organic material, living fungi and residual chitin contribute differently to
  the two endpoints. The measurements do not establish a mineral dissolution rate,
  iron transfer or an identified organism responsible for hydrolysis.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T213935Z-hyytiala-boreal-e-horizon-efflux
  relationship: The Bispgården isolate study already on this record measured siderophore
    recovery from cultures. Its locality overlaps the mineral amendment trial. The
    other prior study measured carbon dioxide efflux over exposed E-horizon soil at
    Hyytiälä. The present comparisons use soil from the mineral surfaces and depth-matched
    bulk soil.
```
