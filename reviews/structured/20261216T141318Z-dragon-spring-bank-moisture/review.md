# Gravimetric soil moisture along the Dragon Spring outflow bank in Yellowstone

- Review: 20261216T141318Z-dragon-spring-bank-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:11:55.681523Z
- Finished UTC: 2026-12-16T14:13:18.543366Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil nearest the Dragon Spring outflow contained more gravimetric water than the two sampled soils farther uphill in 2009.

## Scope And Provenance

During the 2009 field season, Skorupa sampled four soil locations on one natural uphill transect from the outflow of Dragon Spring in the Norris Geyser Basin. Figure 4.4 identifies these four positions as soil and distinguishes two other locations in rock. A and B were separate sites 0.8 m from the edge. Sites E and F were 4.9 and 6.4 m from the edge, respectively.

Selection: The Yellowstone outflow bank provides an independent example of the GOLD category. The frozen GOLD path ends in Runoff channel &gt; Adjacent soil (node 6352). A and B were the two coarse sandy soil sites closest to the water. The study also sampled soils E and F farther uphill for comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05ba4506ecc7375e0c19a0248781ea4fab390a66.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.245555f695 | data/habitats/aquatic/adjacent_soil.yaml | generated | thermal spring runoff channel adjacent soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.245555f695 | The native validation passed. |

## Scientific And Domain Assessments

### Field-measured gravimetric water along a hot-spring outflow bank

evidence: supported. Targets: habitatmech:GOLD.245555f695.

Soils A and B at 0.8 m contained 30% and 31% water by dry soil mass. Soil E at 4.9 m contained 18%, and soil F at 6.4 m contained 8%. Table 4.2 reports one value per soil site. The gravimetric determination used oven drying and weighing, and Figure 4.5 identifies the denominator as dry weight. This one-transect spatial comparison supplies neither an imposed moisture treatment nor a measure of seepage or evaporation. Table 4.2 gives no within-site field replicate count or uncertainty for soil moisture. The reported triplicates in Figure 4.5 refer to the separate cell counts. C and D are endolithic samples. The four soil positions do not establish either a change over time or the cause of the spatial pattern.

## Findings

### F1: A field soil-moisture comparison is missing from the thermal runoff margin record

minor / open / confirmed; issue key: dragon-spring-bank-moisture.

Soil nearest the Dragon Spring outflow contained more gravimetric water than the two sampled soils farther uphill in 2009. The previous Lynn and Brock graph describes a light assay on algal tufts from a mat whose footprint extends to the thermal runoff margin. Its individual tuft positions are unspecified. The present comparison measures water content of soil from known distances at a different spring. Retain the original graph, the open F3 proposal lineage and the resolved F1 channel-parent exclusion. The earlier Skorupa screen correctly withheld a moisture-to-viability causal claim.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed gradient in soil water content at the four Dragon Spring bank and uphill sites.

- Keep sites A and B as the close bank soil observations and E and F as farther uphill comparators.
- Verify four distance and moisture pairs, dry-weight denominator and absence of a moisture manipulation.
- Preserve the prior light-assay graph and event, raw path and source qualifiers; reproduce the native canary and validate both graph edges.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/adjacent_soil.yaml; Native soil definition, GOLD outflow path and existing Lynn light assay | supports | The Yellowstone outflow bank provides an independent example of the GOLD category. The frozen GOLD path ends in Runoff channel &gt; Adjacent soil (node 6352). A and B were the two coarse sandy soil sites closest to the water. The study also sampled soils E and F farther uphill for comparison. |
| E2 | reviews/structured/20261215T103556Z-adjacent-soil-post-seven-proposal/review.yaml; F3 light-assay proposal and previously resolved F1 context-parent lineage | supports | The previous Lynn and Brock graph describes a light assay on algal tufts from a mat whose footprint extends to the thermal runoff margin. Its individual tuft positions are unspecified. The present comparison measures water content of soil from known distances at a different spring. Retain the original graph, the open F3 proposal lineage and the resolved F1 channel-parent exclusion. The earlier Skorupa screen correctly withheld a moisture-to-viability causal claim. |
| E3 | GOLD:6352; Frozen GOLD path, current scope and exclusions | supports | The Yellowstone outflow bank provides an independent example of the GOLD category. The frozen GOLD path ends in Runoff channel &gt; Adjacent soil (node 6352). A and B were the two coarse sandy soil sites closest to the water. The study also sampled soils E and F farther uphill for comparison. |
| E4 | https://scholarworks.montana.edu/handle/1/3485; Skorupa Chapter 4, pp. 93–94 and 101–105, Fig. 4.4, Table 4.2 and Fig. 4.5 | supports | During the 2009 field season, Skorupa sampled four soil locations on one natural uphill transect from the outflow of Dragon Spring in the Norris Geyser Basin. Figure 4.4 identifies these four positions as soil and distinguishes two other locations in rock. A and B were separate sites 0.8 m from the edge. Sites E and F were 4.9 and 6.4 m from the edge, respectively. Soils A and B at 0.8 m contained 30% and 31% water by dry soil mass. Soil E at 4.9 m contained 18%, and soil F at 6.4 m contained 8%. Table 4.2 reports one value per soil site. The gravimetric determination used oven drying and weighing, and Figure 4.5 identifies the denominator as dry weight. This one-transect spatial comparison supplies neither an imposed moisture treatment nor a measure of seepage or evaporation. Table 4.2 gives no within-site field replicate count or uncertainty for soil moisture. The reported triplicates in Figure 4.5 refer to the separate cell counts. C and D are endolithic samples. The four soil positions do not establish either a change over time or the cause of the spatial pattern. |

## Limits And Additional Notes

- This one-transect spatial comparison supplies neither an imposed moisture treatment nor a measure of seepage or evaporation. Table 4.2 gives no within-site field replicate count or uncertainty for soil moisture. The reported triplicates in Figure 4.5 refer to the separate cell counts. C and D are endolithic samples. The four soil positions do not establish either a change over time or the cause of the spatial pattern.
- The previous Lynn and Brock graph describes a light assay on algal tufts from a mat whose footprint extends to the thermal runoff margin. Its individual tuft positions are unspecified. The present comparison measures water content of soil from known distances at a different spring. Retain the original graph, the open F3 proposal lineage and the resolved F1 channel-parent exclusion. The earlier Skorupa screen correctly withheld a moisture-to-viability causal claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T141318Z-dragon-spring-bank-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Gravimetric soil moisture along the Dragon Spring outflow bank in Yellowstone
started_at: '2026-12-16T14:11:55.681523Z'
finished_at: '2026-12-16T14:13:18.543366Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original dissertation Methods, site description,
    distance and soil-moisture rows, and dry-weight basis. A second independent reader
    checked the four values and their units. I compared the existing mat study and
    earlier refusal to infer microbial causation from a natural gradient.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil nearest the Dragon Spring outflow contained more gravimetric water than
  the two sampled soils farther uphill in 2009.
source:
  git_revision: 05ba4506ecc7375e0c19a0248781ea4fab390a66
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: be919befb2045d83e8397d5cfdcd9e46a881f30ef5a7801650ef700ec2ad4913
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/adjacent_soil.yaml
    sha256: 02d665cc73ce85e7d686d1ab5cbabe3ebbf1d3b339ed35266527256a63429be0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T125646Z-adjacent-soil-evidence-rebased/review.yaml
    sha256: e9a8c02903330c850c4af2a3aedf7ebc2b0bbb2e02496ed42f4a70b54e3ce68a
    role: context
  - path: reviews/structured/20261215T103556Z-adjacent-soil-post-seven-proposal/review.yaml
    sha256: b0bf11262ae09b28bb8dc93a1ac64fce6162d7607a6060a5b9a081b61dc4f751
    role: context
targets:
- target_id: habitatmech:GOLD.245555f695
  label: thermal spring runoff channel adjacent soil
  path: data/habitats/aquatic/adjacent_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
scope:
  description: During the 2009 field season, Skorupa sampled four soil locations on
    one natural uphill transect from the outflow of Dragon Spring in the Norris Geyser
    Basin. Figure 4.4 identifies these four positions as soil and distinguishes two
    other locations in rock. A and B were separate sites 0.8 m from the edge. Sites
    E and F were 4.9 and 6.4 m from the edge, respectively.
  selection: The Yellowstone outflow bank provides an independent example of the GOLD
    category. The frozen GOLD path ends in Runoff channel > Adjacent soil (node 6352).
    A and B were the two coarse sandy soil sites closest to the water. The study also
    sampled soils E and F farther uphill for comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.245555f695
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/adjacent_soil.yaml
  locator: Native soil definition, GOLD outflow path and existing Lynn light assay
  summary: The Yellowstone outflow bank provides an independent example of the GOLD
    category. The frozen GOLD path ends in Runoff channel > Adjacent soil (node 6352).
    A and B were the two coarse sandy soil sites closest to the water. The study also
    sampled soils E and F farther uphill for comparison.
  snapshot_sha256: 02d665cc73ce85e7d686d1ab5cbabe3ebbf1d3b339ed35266527256a63429be0
  accessed_at: '2026-12-16T14:13:18.543366Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T103556Z-adjacent-soil-post-seven-proposal/review.yaml
  locator: F3 light-assay proposal and previously resolved F1 context-parent lineage
  summary: The previous Lynn and Brock graph describes a light assay on algal tufts
    from a mat whose footprint extends to the thermal runoff margin. Its individual
    tuft positions are unspecified. The present comparison measures water content
    of soil from known distances at a different spring. Retain the original graph,
    the open F3 proposal lineage and the resolved F1 channel-parent exclusion. The
    earlier Skorupa screen correctly withheld a moisture-to-viability causal claim.
  snapshot_sha256: b0bf11262ae09b28bb8dc93a1ac64fce6162d7607a6060a5b9a081b61dc4f751
  accessed_at: '2026-12-16T14:13:18.543366Z'
  support: supports
- evidence_id: E3
  kind: database
  reference: GOLD:6352
  locator: Frozen GOLD path, current scope and exclusions
  summary: The Yellowstone outflow bank provides an independent example of the GOLD
    category. The frozen GOLD path ends in Runoff channel > Adjacent soil (node 6352).
    A and B were the two coarse sandy soil sites closest to the water. The study also
    sampled soils E and F farther uphill for comparison.
  snapshot_sha256: 03a0b1c82a3559453d66e33ef14251f7eca4fe176e86aeb8f2b1a1be7bc9ac05
  accessed_at: '2026-12-16T14:13:18.543366Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://scholarworks.montana.edu/handle/1/3485
  locator: Skorupa Chapter 4, pp. 93–94 and 101–105, Fig. 4.4, Table 4.2 and Fig.
    4.5
  summary: During the 2009 field season, Skorupa sampled four soil locations on one
    natural uphill transect from the outflow of Dragon Spring in the Norris Geyser
    Basin. Figure 4.4 identifies these four positions as soil and distinguishes two
    other locations in rock. A and B were separate sites 0.8 m from the edge. Sites
    E and F were 4.9 and 6.4 m from the edge, respectively. Soils A and B at 0.8 m
    contained 30% and 31% water by dry soil mass. Soil E at 4.9 m contained 18%, and
    soil F at 6.4 m contained 8%. Table 4.2 reports one value per soil site. The gravimetric
    determination used oven drying and weighing, and Figure 4.5 identifies the denominator
    as dry weight. This one-transect spatial comparison supplies neither an imposed
    moisture treatment nor a measure of seepage or evaporation. Table 4.2 gives no
    within-site field replicate count or uncertainty for soil moisture. The reported
    triplicates in Figure 4.5 refer to the separate cell counts. C and D are endolithic
    samples. The four soil positions do not establish either a change over time or
    the cause of the spatial pattern.
  snapshot_sha256: 509cc4a329ace8f3e1d5b39f713db04bd37b8d3a616bed55a7040664839f5417
  accessed_at: '2026-12-16T14:13:18.543366Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/adjacent_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dragon-spring-bank-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dragon-spring-bank-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dragon-spring-bank-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.245555f695
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field-measured gravimetric water along a hot-spring outflow bank
  outcome: supported
  summary: Soils A and B at 0.8 m contained 30% and 31% water by dry soil mass. Soil
    E at 4.9 m contained 18%, and soil F at 6.4 m contained 8%. Table 4.2 reports
    one value per soil site. The gravimetric determination used oven drying and weighing,
    and Figure 4.5 identifies the denominator as dry weight. This one-transect spatial
    comparison supplies neither an imposed moisture treatment nor a measure of seepage
    or evaporation. Table 4.2 gives no within-site field replicate count or uncertainty
    for soil moisture. The reported triplicates in Figure 4.5 refer to the separate
    cell counts. C and D are endolithic samples. The four soil positions do not establish
    either a change over time or the cause of the spatial pattern.
  target_ids:
  - habitatmech:GOLD.245555f695
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: dragon-spring-bank-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field soil-moisture comparison is missing from the thermal runoff margin
    record
  description: Soil nearest the Dragon Spring outflow contained more gravimetric water
    than the two sampled soils farther uphill in 2009. The previous Lynn and Brock
    graph describes a light assay on algal tufts from a mat whose footprint extends
    to the thermal runoff margin. Its individual tuft positions are unspecified. The
    present comparison measures water content of soil from known distances at a different
    spring. Retain the original graph, the open F3 proposal lineage and the resolved
    F1 channel-parent exclusion. The earlier Skorupa screen correctly withheld a moisture-to-viability
    causal claim.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed gradient in soil water content at the four Dragon
    Spring bank and uphill sites.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep sites A and B as the close bank soil observations and E and F as farther
    uphill comparators.
  - Verify four distance and moisture pairs, dry-weight denominator and absence of
    a moisture manipulation.
  - Preserve the prior light-assay graph and event, raw path and source qualifiers;
    reproduce the native canary and validate both graph edges.
  target_ids:
  - habitatmech:GOLD.245555f695
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/adjacent_soil.yaml
    role: Authoritative study graph
limitations:
- This one-transect spatial comparison supplies neither an imposed moisture treatment
  nor a measure of seepage or evaporation. Table 4.2 gives no within-site field replicate
  count or uncertainty for soil moisture. The reported triplicates in Figure 4.5 refer
  to the separate cell counts. C and D are endolithic samples. The four soil positions
  do not establish either a change over time or the cause of the spatial pattern.
- The previous Lynn and Brock graph describes a light assay on algal tufts from a
  mat whose footprint extends to the thermal runoff margin. Its individual tuft positions
  are unspecified. The present comparison measures water content of soil from known
  distances at a different spring. Retain the original graph, the open F3 proposal
  lineage and the resolved F1 channel-parent exclusion. The earlier Skorupa screen
  correctly withheld a moisture-to-viability causal claim.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T103556Z-adjacent-soil-post-seven-proposal
  relationship: The previous Lynn and Brock graph describes a light assay on algal
    tufts from a mat whose footprint extends to the thermal runoff margin. Its individual
    tuft positions are unspecified. The present comparison measures water content
    of soil from known distances at a different spring. Retain the original graph,
    the open F3 proposal lineage and the resolved F1 channel-parent exclusion. The
    earlier Skorupa screen correctly withheld a moisture-to-viability causal claim.
```
