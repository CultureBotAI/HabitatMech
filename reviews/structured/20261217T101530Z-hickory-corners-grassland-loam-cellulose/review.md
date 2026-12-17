# Cellulose carbon enters microbial DNA and carbon dioxide in Michigan grassland loam

- Review: 20261217T101530Z-hickory-corners-grassland-loam-cellulose
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:13:09.682446Z
- Finished UTC: 2026-12-17T10:15:30.692033Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding labelled cellulose increased carbon dioxide production in Michigan grassland loam. Cellulose-derived carbon also appeared in bacterial and fungal DNA, including a dominant Chaetomium-like fungal cluster in both heavy-DNA libraries.

## Scope And Provenance

The managed Michigan grassland treatment of a five-soil isotope study.

Selection: The investigators sampled a no-till successional grassland at the Kellogg Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as Kalamazoo/Oshtemo loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1a20c949eef8727b483fafdb712dafffe860e945.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7e1f0d46a2 | data/habitats/terrestrial/loam_grassland_soil.yaml | generated | loam grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7e1f0d46a2 | The native validation passed. |

## Scientific And Domain Assessments

### Cellulose carbon mineralization and incorporation into microbial DNA

evidence: supported. Targets: habitatmech:GOLD.7e1f0d46a2.

The investigators sampled a no-till successional grassland at the Kellogg Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as Kalamazoo/Oshtemo loam. Adding carbon-13-labelled cellulose doubled mean cumulative carbon dioxide at day 30 relative to unamended grassland loam. The day-five difference in total carbon dioxide was already significant (P &lt; 0.01). At day 13, labelled carbon dioxide accounted for 50.0 ± 1.4% of headspace carbon dioxide in the grassland cellulose treatment (mean ± SD, three microcosms). The fungal LSU marker cluster OTU 209 accounted for 70.13% and 77.05% of sequences in the two day-30 heavy-DNA libraries from the grassland treatment. Its nearest named sequence matched at 95% identity. The cluster is described as Chaetomium-like. The bacterial cluster classified as Mucilaginibacter comprised 8.3% and 19.9% of sequences in the two grassland heavy-DNA libraries. Stable-isotope labelling establishes access to cellulose-derived carbon, which can include secondary products.

## Findings

### F1: The Michigan grassland loam treatment follows cellulose-derived carbon into fungal and bacterial DNA

minor / open / confirmed; issue key: hickory-corners-grassland-loam-cellulose.

The investigators sampled a no-till successional grassland at the Kellogg Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as Kalamazoo/Oshtemo loam. Adding carbon-13-labelled cellulose doubled mean cumulative carbon dioxide at day 30 relative to unamended grassland loam. The day-five difference in total carbon dioxide was already significant (P &lt; 0.01). At day 13, labelled carbon dioxide accounted for 50.0 ± 1.4% of headspace carbon dioxide in the grassland cellulose treatment (mean ± SD, three microcosms). The fungal LSU marker cluster OTU 209 accounted for 70.13% and 77.05% of sequences in the two day-30 heavy-DNA libraries from the grassland treatment. Its nearest named sequence matched at 95% identity. The cluster is described as Chaetomium-like. The bacterial cluster classified as Mucilaginibacter comprised 8.3% and 19.9% of sequences in the two grassland heavy-DNA libraries. Stable-isotope labelling establishes access to cellulose-derived carbon, which can include secondary products.

## Recommended Actions And Acceptance Checks

### ACT1

Add the grassland-specific isotope evidence and retain the separate measurements from earlier studies.

- Confirm that the Michigan treatment is a grassland loam.
- Check day-13 isotope, day-30 gas and duplicate heavy-DNA library values separately.
- Verify source identity, regenerate the habitat and preserve all prior graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/loam_grassland_soil.yaml; Native identity and source attestation | supports | The investigators sampled a no-till successional grassland at the Kellogg Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as Kalamazoo/Oshtemo loam. |
| E2 | https://doi.org/10.1128/AEM.07313-11; Soil collection and Table 1, managed grassland column | supports | The investigators sampled a no-till successional grassland at the Kellogg Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as Kalamazoo/Oshtemo loam. |
| E3 | https://doi.org/10.1128/AEM.07313-11; Figure 1 and results, unamended and amended Michigan loam | supports | Adding carbon-13-labelled cellulose doubled mean cumulative carbon dioxide at day 30 relative to unamended grassland loam. The day-five difference in total carbon dioxide was already significant (P &lt; 0.01). |
| E4 | https://doi.org/10.1128/AEM.07313-11; Headspace carbon isotope comparison at day 13 | supports | At day 13, labelled carbon dioxide accounted for 50.0 ± 1.4% of headspace carbon dioxide in the grassland cellulose treatment (mean ± SD, three microcosms). |
| E5 | https://doi.org/10.1128/AEM.07313-11; Table 3, fungal LSU cluster 209, managed grassland libraries 1 and 2 | supports | The fungal LSU marker cluster OTU 209 accounted for 70.13% and 77.05% of sequences in the two day-30 heavy-DNA libraries from the grassland treatment. Its nearest named sequence matched at 95% identity. The cluster is described as Chaetomium-like. |
| E6 | https://doi.org/10.1128/AEM.07313-11; Table 2, bacterial SSU cluster 3, managed grassland libraries 1 and 2 | supports | The bacterial cluster classified as Mucilaginibacter comprised 8.3% and 19.9% of sequences in the two grassland heavy-DNA libraries. Stable-isotope labelling establishes access to cellulose-derived carbon, which can include secondary products. |

## Limits And Additional Notes

- DNA labelling after 30 days can arise through cross-feeding. The study does not establish that the identified organisms hydrolysed cellulose directly.
- Relative clone-library proportions refer to the labelled DNA fraction. They do not measure the total biomass of a taxon.
- The 95% nearest-sequence match supports a Chaetomium-like cluster and leaves its species unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T101530Z-hickory-corners-grassland-loam-cellulose
kind: record
repository: CultureBotAI/HabitatMech
title: Cellulose carbon enters microbial DNA and carbon dioxide in Michigan grassland
  loam
started_at: '2026-12-17T10:13:09.682446Z'
finished_at: '2026-12-17T10:15:30.692033Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the Michigan grassland column in Tables 1–3, the two
    heavy-DNA libraries, and the day and denominator of the headspace isotope measurement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding labelled cellulose increased carbon dioxide production in Michigan
  grassland loam. Cellulose-derived carbon also appeared in bacterial and fungal DNA,
  including a dominant Chaetomium-like fungal cluster in both heavy-DNA libraries.
source:
  git_revision: 1a20c949eef8727b483fafdb712dafffe860e945
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/loam_grassland_soil.yaml
    sha256: 60473ec4be129f96e98248e46b72237b362e44ad305370196fd028be676df522
    role: target
  - path: reviews/structured/20261217T080745Z-kaserstatt-grassland-loam-rewetting/review.yaml
    sha256: 5c1dacc03697a0fc3ef33cb7b84fa3ffbd03d9be81d1f9ce7453a6d0185bee6e
    role: context
targets:
- target_id: habitatmech:GOLD.7e1f0d46a2
  label: loam grassland soil
  path: data/habitats/terrestrial/loam_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: The managed Michigan grassland treatment of a five-soil isotope study.
  selection: The investigators sampled a no-till successional grassland at the Kellogg
    Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as
    Kalamazoo/Oshtemo loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7e1f0d46a2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/loam_grassland_soil.yaml
  locator: Native identity and source attestation
  summary: The investigators sampled a no-till successional grassland at the Kellogg
    Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as
    Kalamazoo/Oshtemo loam.
  snapshot_sha256: 60473ec4be129f96e98248e46b72237b362e44ad305370196fd028be676df522
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Soil collection and Table 1, managed grassland column
  summary: The investigators sampled a no-till successional grassland at the Kellogg
    Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as
    Kalamazoo/Oshtemo loam.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Figure 1 and results, unamended and amended Michigan loam
  summary: Adding carbon-13-labelled cellulose doubled mean cumulative carbon dioxide
    at day 30 relative to unamended grassland loam. The day-five difference in total
    carbon dioxide was already significant (P < 0.01).
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Headspace carbon isotope comparison at day 13
  summary: At day 13, labelled carbon dioxide accounted for 50.0 ± 1.4% of headspace
    carbon dioxide in the grassland cellulose treatment (mean ± SD, three microcosms).
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Table 3, fungal LSU cluster 209, managed grassland libraries 1 and 2
  summary: The fungal LSU marker cluster OTU 209 accounted for 70.13% and 77.05% of
    sequences in the two day-30 heavy-DNA libraries from the grassland treatment.
    Its nearest named sequence matched at 95% identity. The cluster is described as
    Chaetomium-like.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Table 2, bacterial SSU cluster 3, managed grassland libraries 1 and 2
  summary: The bacterial cluster classified as Mucilaginibacter comprised 8.3% and
    19.9% of sequences in the two grassland heavy-DNA libraries. Stable-isotope labelling
    establishes access to cellulose-derived carbon, which can include secondary products.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-17T10:15:30.692033Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/loam_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hickory-corners-grassland-loam-cellulose/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hickory-corners-grassland-loam-cellulose/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hickory-corners-grassland-loam-cellulose/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cellulose carbon mineralization and incorporation into microbial DNA
  outcome: supported
  summary: The investigators sampled a no-till successional grassland at the Kellogg
    Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as
    Kalamazoo/Oshtemo loam. Adding carbon-13-labelled cellulose doubled mean cumulative
    carbon dioxide at day 30 relative to unamended grassland loam. The day-five difference
    in total carbon dioxide was already significant (P < 0.01). At day 13, labelled
    carbon dioxide accounted for 50.0 ± 1.4% of headspace carbon dioxide in the grassland
    cellulose treatment (mean ± SD, three microcosms). The fungal LSU marker cluster
    OTU 209 accounted for 70.13% and 77.05% of sequences in the two day-30 heavy-DNA
    libraries from the grassland treatment. Its nearest named sequence matched at
    95% identity. The cluster is described as Chaetomium-like. The bacterial cluster
    classified as Mucilaginibacter comprised 8.3% and 19.9% of sequences in the two
    grassland heavy-DNA libraries. Stable-isotope labelling establishes access to
    cellulose-derived carbon, which can include secondary products.
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: hickory-corners-grassland-loam-cellulose
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Michigan grassland loam treatment follows cellulose-derived carbon into
    fungal and bacterial DNA
  description: The investigators sampled a no-till successional grassland at the Kellogg
    Biological Station in Hickory Corners, Michigan. Table 1 describes the soil as
    Kalamazoo/Oshtemo loam. Adding carbon-13-labelled cellulose doubled mean cumulative
    carbon dioxide at day 30 relative to unamended grassland loam. The day-five difference
    in total carbon dioxide was already significant (P < 0.01). At day 13, labelled
    carbon dioxide accounted for 50.0 ± 1.4% of headspace carbon dioxide in the grassland
    cellulose treatment (mean ± SD, three microcosms). The fungal LSU marker cluster
    OTU 209 accounted for 70.13% and 77.05% of sequences in the two day-30 heavy-DNA
    libraries from the grassland treatment. Its nearest named sequence matched at
    95% identity. The cluster is described as Chaetomium-like. The bacterial cluster
    classified as Mucilaginibacter comprised 8.3% and 19.9% of sequences in the two
    grassland heavy-DNA libraries. Stable-isotope labelling establishes access to
    cellulose-derived carbon, which can include secondary products.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the grassland-specific isotope evidence and retain the separate
    measurements from earlier studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm that the Michigan treatment is a grassland loam.
  - Check day-13 isotope, day-30 gas and duplicate heavy-DNA library values separately.
  - Verify source identity, regenerate the habitat and preserve all prior graphs.
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- DNA labelling after 30 days can arise through cross-feeding. The study does not
  establish that the identified organisms hydrolysed cellulose directly.
- Relative clone-library proportions refer to the labelled DNA fraction. They do not
  measure the total biomass of a taxon.
- The 95% nearest-sequence match supports a Chaetomium-like cluster and leaves its
  species unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T080745Z-kaserstatt-grassland-loam-rewetting
  relationship: The Kaserstatt review addressed rewetting. This study traces decomposer
    carbon in a separate grassland loam.
```
