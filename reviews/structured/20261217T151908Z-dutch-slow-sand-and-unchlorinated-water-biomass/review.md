# Filtration and source-water differences in Dutch unchlorinated drinking water

- Review: 20261217T151908Z-dutch-slow-sand-and-unchlorinated-water-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:17:19.590799Z
- Finished UTC: 2026-12-17T15:19:08.636872Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

All sampled filters had lower bacterial marker abundance in water leaving the filter. Finished-water chemistry also differed between the dune-infiltration and reservoir-storage groups.

## Scope And Provenance

Water collected before and after slow sand filtration at four Dutch drinking-water plants supplying unchlorinated water.

Selection: Ten of the 12 frozen GOLD organism accessions have later material descriptions that explicitly identify unchlorinated drinking water. The separate GOLD BioSample tally is eight. The Dutch field study independently sampled this water type.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d29a0aa94b | data/habitats/aquatic/unchlorinated.yaml | generated | unchlorinated drinking water |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d29a0aa94b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d29a0aa94b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d29a0aa94b | The native validation passed. |

## Scientific And Domain Assessments

### Filtration, source water and finished-water properties

evidence: supported. Targets: habitatmech:GOLD.d29a0aa94b.

Across the sampled filters, water leaving the filters had fewer bacterial 16S rRNA gene copies per millilitre than the incoming water. The qPCR measure counts gene copies and cannot determine numbers of living cells. The finished water in the dune-infiltration group had lower dissolved organic carbon than that in the reservoir-storage group. The two groups also differed in source and other treatment steps. The comparison does not isolate an effect of dune passage. Finished water in the dune-infiltration group had higher pH than that in the reservoir-storage group. Water chemistry data included measurements from the same month or year as sampling and earlier observations when contemporary data were unavailable.

## Findings

### F1: A four-plant field study measured gene copies and chemistry in unchlorinated finished water

minor / open / confirmed; issue key: dutch-slow-sand-and-unchlorinated-water-biomass.

Across the sampled filters, water leaving the filters had fewer bacterial 16S rRNA gene copies per millilitre than the incoming water. The qPCR measure counts gene copies and cannot determine numbers of living cells. The finished water in the dune-infiltration group had lower dissolved organic carbon than that in the reservoir-storage group. The two groups also differed in source and other treatment steps. The comparison does not isolate an effect of dune passage. Finished water in the dune-infiltration group had higher pH than that in the reservoir-storage group. Water chemistry data included measurements from the same month or year as sampling and earlier observations when contemporary data were unavailable.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired water measurements and source-group chemistry comparison to the unchlorinated drinking water record.

- Check marker direction, sample material, source group comparisons and confounding against the article.
- Verify the original GOLD organism and separate BioSample counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/unchlorinated.yaml; Native identity and source attestation | supports | Ten of the 12 frozen GOLD organism accessions have later material descriptions that explicitly identify unchlorinated drinking water. The separate GOLD BioSample tally is eight. The Dutch field study independently sampled this water type. |
| E2 | https://doi.org/10.1016/j.watres.2025.123328; Methods §§2.1 and 2.3, final water and sampling | supports | Attiani et al. examined 11 full-scale filters at four plants. Treated water was distributed without chlorination. Their observations distinguish water from the biologically active surface layer of the filters. |
| E3 | https://doi.org/10.1016/j.watres.2025.123328; Results §3.1, Figure 1B and Table S3B, bacterial 16S rRNA gene copies | supports | Across the sampled filters, water leaving the filters had fewer bacterial 16S rRNA gene copies per millilitre than the incoming water. The qPCR measure counts gene copies and cannot determine numbers of living cells. |
| E4 | https://doi.org/10.1016/j.watres.2025.123328; Methods §2.3, Table S2 and Discussion §4.3.2, comparison of water chemistry | supports | The finished water in the dune-infiltration group had lower dissolved organic carbon than that in the reservoir-storage group. The two groups also differed in source and other treatment steps. The comparison does not isolate an effect of dune passage. Finished water in the dune-infiltration group had higher pH than that in the reservoir-storage group. Water chemistry data included measurements from the same month or year as sampling and earlier observations when contemporary data were unavailable. The authors reported a higher phosphate concentration in the finished water associated with dune infiltration. This was a comparison between groups of plants with different source waters and treatment histories. |
| E5 | https://gold.jgi.doe.gov/download; Ecosystem 4547, 12 frozen organism accessions and separate BioSample inventory | supports | The later descriptions for ten frozen accessions specify unchlorinated drinking water. Two could not be traced to later descriptions. The BioSample inventory counts eight rows in a different unit. |

## Limits And Additional Notes

- The water measurements are independent of the frozen GOLD accessions. Ten of the 12 accessions have later collection-material descriptions.
- Water source, site and treatment steps varied together. Chemistry summaries sometimes used historical measurements. The observed group differences cannot isolate the contribution of soil passage.
- The DNA marker measures copies per unit water volume. Community viability and species-specific responses were outside this assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T151908Z-dutch-slow-sand-and-unchlorinated-water-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Filtration and source-water differences in Dutch unchlorinated drinking water
started_at: '2026-12-17T15:17:19.590799Z'
finished_at: '2026-12-17T15:19:08.636872Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full paper, checked the comparison and source-group
    limitations, and audited the GOLD material witnesses.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: All sampled filters had lower bacterial marker abundance in water leaving
  the filter. Finished-water chemistry also differed between the dune-infiltration
  and reservoir-storage groups.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/unchlorinated.yaml
    sha256: 46952d0da37df6bda79927514e640a95b61c2fc23d8eb4f4d7591d0541bffbe5
    role: target
  - path: reviews/structured/20261014T053358Z-unchlorinated/review.yaml
    sha256: 39b6b63a990e34aa74d52414ea9e168bb1437a50c0e909ffc26aac3405543890
    role: context
targets:
- target_id: habitatmech:GOLD.d29a0aa94b
  label: unchlorinated drinking water
  path: data/habitats/aquatic/unchlorinated.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/unchlorinated.yaml
    role: Authoritative study graph
scope:
  description: Water collected before and after slow sand filtration at four Dutch
    drinking-water plants supplying unchlorinated water.
  selection: Ten of the 12 frozen GOLD organism accessions have later material descriptions
    that explicitly identify unchlorinated drinking water. The separate GOLD BioSample
    tally is eight. The Dutch field study independently sampled this water type.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d29a0aa94b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/unchlorinated.yaml
  locator: Native identity and source attestation
  summary: Ten of the 12 frozen GOLD organism accessions have later material descriptions
    that explicitly identify unchlorinated drinking water. The separate GOLD BioSample
    tally is eight. The Dutch field study independently sampled this water type.
  snapshot_sha256: 46952d0da37df6bda79927514e640a95b61c2fc23d8eb4f4d7591d0541bffbe5
  accessed_at: '2026-12-17T15:19:08.636872Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2025.123328
  locator: Methods §§2.1 and 2.3, final water and sampling
  summary: Attiani et al. examined 11 full-scale filters at four plants. Treated water
    was distributed without chlorination. Their observations distinguish water from
    the biologically active surface layer of the filters.
  snapshot_sha256: 3d43ba7e5b60fe08f651ce407080731c7de357a7d083b9cbbfee04623db4ab59
  accessed_at: '2026-12-17T15:19:08.636872Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2025.123328
  locator: Results §3.1, Figure 1B and Table S3B, bacterial 16S rRNA gene copies
  summary: Across the sampled filters, water leaving the filters had fewer bacterial
    16S rRNA gene copies per millilitre than the incoming water. The qPCR measure
    counts gene copies and cannot determine numbers of living cells.
  snapshot_sha256: 3d43ba7e5b60fe08f651ce407080731c7de357a7d083b9cbbfee04623db4ab59
  accessed_at: '2026-12-17T15:19:08.636872Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2025.123328
  locator: Methods §2.3, Table S2 and Discussion §4.3.2, comparison of water chemistry
  summary: The finished water in the dune-infiltration group had lower dissolved organic
    carbon than that in the reservoir-storage group. The two groups also differed
    in source and other treatment steps. The comparison does not isolate an effect
    of dune passage. Finished water in the dune-infiltration group had higher pH than
    that in the reservoir-storage group. Water chemistry data included measurements
    from the same month or year as sampling and earlier observations when contemporary
    data were unavailable. The authors reported a higher phosphate concentration in
    the finished water associated with dune infiltration. This was a comparison between
    groups of plants with different source waters and treatment histories.
  snapshot_sha256: 3d43ba7e5b60fe08f651ce407080731c7de357a7d083b9cbbfee04623db4ab59
  accessed_at: '2026-12-17T15:19:08.636872Z'
  support: supports
- evidence_id: E5
  kind: database
  reference: https://gold.jgi.doe.gov/download
  locator: Ecosystem 4547, 12 frozen organism accessions and separate BioSample inventory
  summary: The later descriptions for ten frozen accessions specify unchlorinated
    drinking water. Two could not be traced to later descriptions. The BioSample inventory
    counts eight rows in a different unit.
  snapshot_sha256: ae0c59927057e2093bdb1c207673d95410892ec613f10577325237b48d44b710
  accessed_at: '2026-12-17T15:19:08.636872Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/unchlorinated.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/dutch-slow-sand-and-unchlorinated-water-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/dutch-slow-sand-and-unchlorinated-water-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/dutch-slow-sand-and-unchlorinated-water-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Filtration, source water and finished-water properties
  outcome: supported
  summary: Across the sampled filters, water leaving the filters had fewer bacterial
    16S rRNA gene copies per millilitre than the incoming water. The qPCR measure
    counts gene copies and cannot determine numbers of living cells. The finished
    water in the dune-infiltration group had lower dissolved organic carbon than that
    in the reservoir-storage group. The two groups also differed in source and other
    treatment steps. The comparison does not isolate an effect of dune passage. Finished
    water in the dune-infiltration group had higher pH than that in the reservoir-storage
    group. Water chemistry data included measurements from the same month or year
    as sampling and earlier observations when contemporary data were unavailable.
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: dutch-slow-sand-and-unchlorinated-water-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A four-plant field study measured gene copies and chemistry in unchlorinated
    finished water
  description: Across the sampled filters, water leaving the filters had fewer bacterial
    16S rRNA gene copies per millilitre than the incoming water. The qPCR measure
    counts gene copies and cannot determine numbers of living cells. The finished
    water in the dune-infiltration group had lower dissolved organic carbon than that
    in the reservoir-storage group. The two groups also differed in source and other
    treatment steps. The comparison does not isolate an effect of dune passage. Finished
    water in the dune-infiltration group had higher pH than that in the reservoir-storage
    group. Water chemistry data included measurements from the same month or year
    as sampling and earlier observations when contemporary data were unavailable.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/unchlorinated.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired water measurements and source-group chemistry comparison
    to the unchlorinated drinking water record.
  finding_ids:
  - F1
  acceptance_checks:
  - Check marker direction, sample material, source group comparisons and confounding
    against the article.
  - Verify the original GOLD organism and separate BioSample counts.
  target_ids:
  - habitatmech:GOLD.d29a0aa94b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/unchlorinated.yaml
    role: Authoritative study graph
limitations:
- The water measurements are independent of the frozen GOLD accessions. Ten of the
  12 accessions have later collection-material descriptions.
- Water source, site and treatment steps varied together. Chemistry summaries sometimes
  used historical measurements. The observed group differences cannot isolate the
  contribution of soil passage.
- The DNA marker measures copies per unit water volume. Community viability and species-specific
  responses were outside this assessment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261014T053358Z-unchlorinated
  relationship: The earlier source review documents the path and independent counts.
```
