# Source of day-120 soil redox potentials in the Stuttgart paddy field

- Review: 20261218T221659Z-stuttgart-paddy-redox-supplement-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T22:14:36.019455Z
- Finished UTC: 2026-12-18T22:16:59.453833Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The DOI printed in the deposit metadata returns HTTP 404 and the DOI Registration Agency reports that the DOI does not exist. The ACS version 1 record links to file 4259050. Its 156,011 bytes match the original supplementary PDF, including Table S4, by MD5 and SHA-256.

## Scope And Provenance

The bulk-soil and rhizosphere-soil redox evidence in the Stuttgart flooding graph.

Selection: Both selected field observations cite Table S4 with an unregistered DOI.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 283959390be0d32bb4dadf979fa284de29fb9df5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8dbd5ff857 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml | generated | contaminated paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |

## Scientific And Domain Assessments

### Original supplement for two field redox comparisons

evidence: supported. Targets: habitatmech:GOLD.8dbd5ff857.

Day 120, continuous to intermittent flooding in the previously amended and unamended plots, respectively. Bulk-soil potential rose from −56 to +31 mV and from −77 to +23 mV. Rhizosphere-soil potential rose from +8 to +54 mV and from −13 to +39 mV. Table S4 gives distinct lowercase LSD groups within each soil history and the same uppercase group across histories within a flooding treatment (P &lt; 0.05). It supplies no uncertainty intervals or cross-compartment test.

## Findings

### F1: Two Stuttgart field redox citations lead to an unregistered DOI

minor / open / confirmed; issue key: stuttgart-paddy-redox-supplement-citations.

The DOI printed in the deposit metadata returns HTTP 404 and the DOI Registration Agency reports that the DOI does not exist. The ACS version 1 record links to file 4259050. Its 156,011 bytes match the original supplementary PDF, including Table S4, by MD5 and SHA-256.

## Recommended Actions And Acceptance Checks

### ACT1

Update the two Stuttgart day-120 redox evidence references to the versioned ACS Figshare supplement.

- The live publisher file matches the retained Table S4 PDF.
- Only the two identified evidence reference fields change across the five graphs.
- A scoped regeneration, closed-schema validation, and the graph and writer tests pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.8dbd5ff857; Stuttgart graph, stuttgart_rice_flood_edge_bulk, stuttgart_rice_flood_edge_root | supports | These two FIELD_STUDY evidence items identify the supplementary table used for day-120 redox measurements. |
| E2 | reviews/structured/20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic/review.yaml; Original Stuttgart study assessment | supports | The original curation distinguished the rhizosphere and bulk-soil measurements and reported their flooding contrasts. |
| E3 | https://acs.figshare.com/articles/journal_contribution/Water_Management_Impacts_on_Arsenic_Speciation_and_Iron_Reducing_Bacteria_in_Contrasting_Rice_Rhizosphere_Compartments/2609380/1; Supporting Information pp. S2 and S9, Table S4 with its lowercase and uppercase LSD grouping footnote | supports | Day 120, continuous to intermittent flooding in the previously amended and unamended plots, respectively. Bulk-soil potential rose from −56 to +31 mV and from −77 to +23 mV. Rhizosphere-soil potential rose from +8 to +54 mV and from −13 to +39 mV. Table S4 gives distinct lowercase LSD groups within each soil history and the same uppercase group across histories within a flooding treatment (P &lt; 0.05). It supplies no uncertainty intervals or cross-compartment test. |
| E4 | https://api.figshare.com/v2/articles/2609380/versions/1; Version 1, url_public_html, files[0], id 4259050 | supports | The DOI printed in the deposit metadata returns HTTP 404 and the DOI Registration Agency reports that the DOI does not exist. The ACS version 1 record links to file 4259050. Its 156,011 bytes match the original supplementary PDF, including Table S4, by MD5 and SHA-256. |
| E5 | https://doi.org/ra/10.1021/es2012403.s001; Registration agency result and DOI resolver HTTP status checked with the publisher deposit | supports | The DOI is absent from the registration service. The versioned ACS repository independently identifies the correct file. |

## Limits And Additional Notes

- Table S4 reports day-120 field means and LSD letters. It supplies no standard errors or compartment-to-compartment tests.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T221659Z-stuttgart-paddy-redox-supplement-citations
kind: record
repository: CultureBotAI/HabitatMech
title: Source of day-120 soil redox potentials in the Stuttgart paddy field
started_at: '2026-12-18T22:14:36.019455Z'
finished_at: '2026-12-18T22:16:59.453833Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared version-specific publisher metadata, a live file digest
    and the original Table S4 against both saved evidence items and the previous scientific
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The DOI printed in the deposit metadata returns HTTP 404 and the DOI Registration
  Agency reports that the DOI does not exist. The ACS version 1 record links to file
  4259050. Its 156,011 bytes match the original supplementary PDF, including Table
  S4, by MD5 and SHA-256.
source:
  git_revision: 283959390be0d32bb4dadf979fa284de29fb9df5
  state: git_commit
  inputs:
  - path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    sha256: b332db8fc60a89d0e468a6fd533310b758e1002f72b532033b706895056a94a9
    role: context
  - path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
    sha256: 57a3716c5714be651d9e7124ed624f97bb11f30ea44b1e9fdd334c77776de306
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic/review.yaml
    sha256: c3cc67b50b3aa29791c30513acb831b7d3c0ce7bad130132126b0508e6f44a44
    role: context
targets:
- target_id: habitatmech:GOLD.8dbd5ff857
  label: contaminated paddy field soil
  path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: The bulk-soil and rhizosphere-soil redox evidence in the Stuttgart
    flooding graph.
  selection: Both selected field observations cite Table S4 with an unregistered DOI.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8dbd5ff857
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.8dbd5ff857
  locator: Stuttgart graph, stuttgart_rice_flood_edge_bulk, stuttgart_rice_flood_edge_root
  summary: These two FIELD_STUDY evidence items identify the supplementary table used
    for day-120 redox measurements.
  snapshot_sha256: b332db8fc60a89d0e468a6fd533310b758e1002f72b532033b706895056a94a9
  accessed_at: '2026-12-18T22:16:59.453833Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic/review.yaml
  locator: Original Stuttgart study assessment
  summary: The original curation distinguished the rhizosphere and bulk-soil measurements
    and reported their flooding contrasts.
  snapshot_sha256: c3cc67b50b3aa29791c30513acb831b7d3c0ce7bad130132126b0508e6f44a44
  accessed_at: '2026-12-18T22:16:59.453833Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://acs.figshare.com/articles/journal_contribution/Water_Management_Impacts_on_Arsenic_Speciation_and_Iron_Reducing_Bacteria_in_Contrasting_Rice_Rhizosphere_Compartments/2609380/1
  locator: Supporting Information pp. S2 and S9, Table S4 with its lowercase and uppercase
    LSD grouping footnote
  summary: Day 120, continuous to intermittent flooding in the previously amended
    and unamended plots, respectively. Bulk-soil potential rose from −56 to +31 mV
    and from −77 to +23 mV. Rhizosphere-soil potential rose from +8 to +54 mV and
    from −13 to +39 mV. Table S4 gives distinct lowercase LSD groups within each soil
    history and the same uppercase group across histories within a flooding treatment
    (P < 0.05). It supplies no uncertainty intervals or cross-compartment test.
  snapshot_sha256: 96f633786ad344ff1235d844ff5c1c12d65914b63a469b4f2e90d0b7807b1ed8
  accessed_at: '2026-12-18T22:16:59.453833Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://api.figshare.com/v2/articles/2609380/versions/1
  locator: Version 1, url_public_html, files[0], id 4259050
  summary: The DOI printed in the deposit metadata returns HTTP 404 and the DOI Registration
    Agency reports that the DOI does not exist. The ACS version 1 record links to
    file 4259050. Its 156,011 bytes match the original supplementary PDF, including
    Table S4, by MD5 and SHA-256.
  snapshot_sha256: 747a92674d15b589c5879f1b29fc1783b531da1ba39f4462ec49c835717e293e
  accessed_at: '2026-12-18T22:16:59.453833Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/ra/10.1021/es2012403.s001
  locator: Registration agency result and DOI resolver HTTP status checked with the
    publisher deposit
  summary: The DOI is absent from the registration service. The versioned ACS repository
    independently identifies the correct file.
  snapshot_sha256: ffbe60aea2a6a4da0543b51f454d954eb3d5a53fe51d0a93365fc043f3b29ec9
  accessed_at: '2026-12-18T22:16:59.453833Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stuttgart-paddy-redox-supplement-citations/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stuttgart-paddy-redox-supplement-citations/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stuttgart-paddy-redox-supplement-citations/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Original supplement for two field redox comparisons
  outcome: supported
  summary: Day 120, continuous to intermittent flooding in the previously amended
    and unamended plots, respectively. Bulk-soil potential rose from −56 to +31 mV
    and from −77 to +23 mV. Rhizosphere-soil potential rose from +8 to +54 mV and
    from −13 to +39 mV. Table S4 gives distinct lowercase LSD groups within each soil
    history and the same uppercase group across histories within a flooding treatment
    (P < 0.05). It supplies no uncertainty intervals or cross-compartment test.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: stuttgart-paddy-redox-supplement-citations
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two Stuttgart field redox citations lead to an unregistered DOI
  description: The DOI printed in the deposit metadata returns HTTP 404 and the DOI
    Registration Agency reports that the DOI does not exist. The ACS version 1 record
    links to file 4259050. Its 156,011 bytes match the original supplementary PDF,
    including Table S4, by MD5 and SHA-256.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Update the two Stuttgart day-120 redox evidence references to the versioned
    ACS Figshare supplement.
  finding_ids:
  - F1
  acceptance_checks:
  - The live publisher file matches the retained Table S4 PDF.
  - Only the two identified evidence reference fields change across the five graphs.
  - A scoped regeneration, closed-schema validation, and the graph and writer tests
    pass.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- Table S4 reports day-120 field means and LSD letters. It supplies no standard errors
  or compartment-to-compartment tests.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T175847Z-stuttgart-paddy-soil-flooding-and-porewater-arsenic
  relationship: Rechecks the two Table S4 source locators used in the preceding Stuttgart
    field study review.
```
