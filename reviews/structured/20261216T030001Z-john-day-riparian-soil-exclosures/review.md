# Riparian meadow soil density and infiltration under contrasting grazing histories in Oregon

- Review: 20261216T030001Z-john-day-riparian-soil-exclosures
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:57:29.505283Z
- Finished UTC: 2026-12-16T03:00:01.947818Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Dry and wet riparian meadows at the three cattle-exclusion sites had lower surface soil bulk density and faster infiltration than their grazed counterparts. Soil samples and field infiltration measurements came from six meadow complexes along the river.

## Scope And Provenance

Wet and dry meadow soils along the upper Middle Fork John Day River. Three meadow complexes had continued cattle grazing and three had excluded cattle for 9–18 years.

Selection: The sampled soils lay in river floodplain meadows along the Middle Fork John Day River. The native GOLD path identifies terrestrial soil in a riparian zone.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Physical properties of riparian soils under historical livestock exclusion

evidence: supported. Targets: habitatmech:GOLD.e87336ed95.

The study directly sampled river-adjacent meadow soils and compared management histories in the field. The six sites had been selected after management began, with no pre-exclusion soil measurements.

## Findings

### F1: Original field measurements distinguish soil density and infiltration across six riparian meadow complexes

minor / open / confirmed; issue key: john-day-riparian-soil-exclosures.

The study directly sampled river-adjacent meadow soils and compared management histories in the field. The six sites had been selected after management began, with no pre-exclusion soil measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add the John Day River site comparisons for surface bulk density and infiltration.

- Keep the three sites in each management group distinct from the wet and dry meadow subsamples.
- Use the within-meadow comparisons from Table 2 and Results and preserve the difference between a field infiltration measurement and a river discharge endpoint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_zone.yaml; Native identity and source attestation | supports | The sampled soils lay in river floodplain meadows along the Middle Fork John Day River. The native GOLD path identifies terrestrial soil in a riparian zone. |
| E2 | https://doi.org/10.1890/03-5083; Kauffman et al. (2004), Methods, Table 2 and Figure 2 with Results on pp. 1675–1676. Local snapshot consists of curator-read values from the published PDF in the FWS docket. | supports | The six riparian meadow complexes each included a wet and a dry community. Soil core measurements and field infiltration measurements were reported separately by grazing history and meadow type. |

## Limits And Additional Notes

- The study assumed similar pre-exclusion conditions when selecting sites. Wild herbivores retained access, and one exclosure had occasional cattle entry.
- Results report 81 cm/h for exclosed wet meadows; the abstract reports 80. The values in the graph follow the Results section.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T030001Z-john-day-riparian-soil-exclosures
kind: record
repository: CultureBotAI/HabitatMech
title: Riparian meadow soil density and infiltration under contrasting grazing histories
  in Oregon
started_at: '2026-12-16T02:57:29.505283Z'
finished_at: '2026-12-16T03:00:01.947818Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Dry and wet riparian meadows at the three cattle-exclusion sites had lower
  surface soil bulk density and faster infiltration than their grazed counterparts.
  Soil samples and field infiltration measurements came from six meadow complexes
  along the river.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 8326c72963f1d731cfb6db3e77ef693a760859c4e2300f8d094d8a44c64a3178
    role: target
  - path: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
    sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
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
  description: Wet and dry meadow soils along the upper Middle Fork John Day River.
    Three meadow complexes had continued cattle grazing and three had excluded cattle
    for 9–18 years.
  selection: The sampled soils lay in river floodplain meadows along the Middle Fork
    John Day River. The native GOLD path identifies terrestrial soil in a riparian
    zone.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e87336ed95
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_zone.yaml
  locator: Native identity and source attestation
  summary: The sampled soils lay in river floodplain meadows along the Middle Fork
    John Day River. The native GOLD path identifies terrestrial soil in a riparian
    zone.
  snapshot_sha256: 8326c72963f1d731cfb6db3e77ef693a760859c4e2300f8d094d8a44c64a3178
  accessed_at: '2026-12-16T03:00:01.947818Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1890/03-5083
  locator: Kauffman et al. (2004), Methods, Table 2 and Figure 2 with Results on pp.
    1675–1676. Local snapshot consists of curator-read values from the published PDF
    in the FWS docket.
  summary: The six riparian meadow complexes each included a wet and a dry community.
    Soil core measurements and field infiltration measurements were reported separately
    by grazing history and meadow type.
  snapshot_sha256: be37533775178d4efb86069e273fb25dfaae9ee4f778a19d81eef6d7210514b4
  accessed_at: '2026-12-16T03:00:01.947818Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/john-day-riparian-soil-exclosures/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/john-day-riparian-soil-exclosures/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/john-day-riparian-soil-exclosures/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical properties of riparian soils under historical livestock exclusion
  outcome: supported
  summary: The study directly sampled river-adjacent meadow soils and compared management
    histories in the field. The six sites had been selected after management began,
    with no pre-exclusion soil measurements.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: john-day-riparian-soil-exclosures
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Original field measurements distinguish soil density and infiltration across
    six riparian meadow complexes
  description: The study directly sampled river-adjacent meadow soils and compared
    management histories in the field. The six sites had been selected after management
    began, with no pre-exclusion soil measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the John Day River site comparisons for surface bulk density and
    infiltration.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the three sites in each management group distinct from the wet and dry meadow
    subsamples.
  - Use the within-meadow comparisons from Table 2 and Results and preserve the difference
    between a field infiltration measurement and a river discharge endpoint.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
limitations:
- The study assumed similar pre-exclusion conditions when selecting sites. Wild herbivores
  retained access, and one exclosure had occasional cattle entry.
- Results report 81 cm/h for exclosed wet meadows; the abstract reports 80. The values
  in the graph follow the Results section.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T044041Z-roley-six-soil-core-precision-followup
  relationship: The prior review documents the source identity and its existing qualifications.
```
