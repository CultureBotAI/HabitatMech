# Bacterial diversity in Daring Lake tundra soil after long-term nutrient addition

- Review: 20261216T025449Z-daring-lake-tundra-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:52:31.227943Z
- Finished UTC: 2026-12-16T02:54:49.320475Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bacterial communities in the combined nitrogen and phosphorus plots had lower Faith’s phylogenetic diversity than those in the unfertilized plots (P = 0.025). Bacterial communities in the same fertilized plots had lower Shannon diversity than those in the unfertilized plots (P = 0.046).

## Scope And Provenance

At Daring Lake, Northwest Territories, Canada, the researchers sampled organic soil in mesic birch hummock tundra. They removed green moss and leaf litter and collected bulk soil, including brown moss, to about 5 cm depth at least 25 cm from the shrub bases. In summer 2004, 5 × 7 m plots with similar vegetation, soil and topography were randomly assigned to treatments. The comparison uses five plots receiving combined annual nitrogen and phosphorus additions and five unfertilized control plots.

Selection: The native tundra soil owner has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake is a separate study of soil in that ecosystem. Its author-defined bulk samples are distinguished from the separate birch-root samples. The study did not establish the root-free field identity required by the narrower bulk-soil owner.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9abb7665a3b2181dfd62813a3c34db73da40b4b8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d808a23d62 | data/habitats/terrestrial/tundra_soil.yaml | generated | tundra soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial diversity in tundra bulk soil under a long-term field nutrient treatment

evidence: supported. Targets: habitatmech:GOLD.d808a23d62.

Bulk soil was collected on 30 August 2015 at three locations per plot near different birch shrubs. The three locations were subsamples. Five plots per treatment supplied the independent replication. The two bacterial alpha-diversity indices were derived from the bulk-soil community profiles. Faith’s index measures phylogenetic branch length and the Shannon index incorporates richness and evenness. Figure 3a and the accompanying Results identify the control contrasts.

## Findings

### F1: Tundra soil lacks the Daring Lake field comparison of bacterial diversity after nutrient addition

minor / open / confirmed; issue key: daring-lake-tundra-soil.

The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund grazer-exclosure study cover other comparisons. Daring Lake adds a randomized combined-nutrient treatment with measured soil community diversity. The published contrast comes from collected tundra soil; it does not establish that the soil was unpenetrated by roots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Daring Lake field experiment comparing bacterial phylogenetic and Shannon diversity in tundra bulk soil under combined nutrients and unfertilized conditions.

- Verify the organic bulk-soil layer, separate rhizosphere, dates, field allocation, subsamples and the two control-specific statistical tests.
- Preserve the three prior graphs, every previous event, the soil parent and the frozen source attestation. Keep the separate root-free tundra bulk soil record unchanged. Check complete native projection, the forced owner canary, closed and strict validation and the new history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tundra_soil.yaml; Tundra soil definition, soil parent, GOLD source and three prior study graphs | supports | The native tundra soil owner has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake is a separate study of soil in that ecosystem. Its author-defined bulk samples are distinguished from the separate birch-root samples. The study did not establish the root-free field identity required by the narrower bulk-soil owner. The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund grazer-exclosure study cover other comparisons. Daring Lake adds a randomized combined-nutrient treatment with measured soil community diversity. The published contrast comes from collected tundra soil; it does not establish that the soil was unpenetrated by roots. |
| E2 | reviews/structured/20261215T232816Z-ny-alesund-tundra-soil-grazing/review.yaml; Most recent prior tundra soil study, Ny-Ålesund exclosures | supports | The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund grazer-exclosure study cover other comparisons. Daring Lake adds a randomized combined-nutrient treatment with measured soil community diversity. The published contrast comes from collected tundra soil; it does not establish that the soil was unpenetrated by roots. |
| E3 | https://doi.org/10.1080/15230430.2021.1951949; Methods, pp. 197–198, site, experimental treatments, sample collection and processing | supports | At Daring Lake, Northwest Territories, Canada, the researchers sampled organic soil in mesic birch hummock tundra. They removed green moss and leaf litter and collected bulk soil, including brown moss, to about 5 cm depth at least 25 cm from the shrub bases. In summer 2004, 5 × 7 m plots with similar vegetation, soil and topography were randomly assigned to treatments. The comparison uses five plots receiving combined annual nitrogen and phosphorus additions and five unfertilized control plots. Bulk soil was collected on 30 August 2015 at three locations per plot near different birch shrubs. The three locations were subsamples. Five plots per treatment supplied the independent replication. |
| E4 | https://doi.org/10.1080/15230430.2021.1951949; Results, p. 203, Alpha diversity analysis and Figure 3a, left-hand bulk-soil groups | supports | Bacterial communities in the combined nitrogen and phosphorus plots had lower Faith’s phylogenetic diversity than those in the unfertilized plots (P = 0.025). Bacterial communities in the same fertilized plots had lower Shannon diversity than those in the unfertilized plots (P = 0.046). The two bacterial alpha-diversity indices were derived from the bulk-soil community profiles. Faith’s index measures phylogenetic branch length and the Shannon index incorporates richness and evenness. Figure 3a and the accompanying Results identify the control contrasts. |
| E5 | data/habitats/terrestrial/bulk_soil.yaml; Definition of ENVO:00005802, a parent of GOLD.660a97fe3c | supports | The field study distinguishes its operational bulk-soil samples from root-associated material. Neither its sampling distance nor the removal of overlying litter demonstrates a soil volume unpenetrated by roots. |

## Limits And Additional Notes

- The endpoint is the sampled bacterial assemblage on one date. Separate tests address fungal diversity and the birch rhizosphere. The combined treatment comparison estimates neither the contribution of each nutrient nor a change in carbon mineralization. Figure 3a reports plot-level distributions without a tabulated numerical effect size.
- The native tundra soil owner has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake is a separate study of soil in that ecosystem. Its author-defined bulk samples are distinguished from the separate birch-root samples. The study did not establish the root-free field identity required by the narrower bulk-soil owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T025449Z-daring-lake-tundra-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial diversity in Daring Lake tundra soil after long-term nutrient addition
started_at: '2026-12-16T02:52:31.227943Z'
finished_at: '2026-12-16T02:54:49.320475Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original journal article, checked the stated
    organic-soil collection and treatment assignments, and read the bulk-soil panels
    in Figure 3a against the pairwise tests in Results. A second reader independently
    verified the matrix, five-plot replication, directions and statistics.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bacterial communities in the combined nitrogen and phosphorus plots had lower
  Faith’s phylogenetic diversity than those in the unfertilized plots (P = 0.025).
  Bacterial communities in the same fertilized plots had lower Shannon diversity than
  those in the unfertilized plots (P = 0.046).
source:
  git_revision: 9abb7665a3b2181dfd62813a3c34db73da40b4b8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tundra_soil.yaml
    sha256: 69ad4c84ee2db5102b946f28f505824e767fe0f2fdaa9b62dd0a5074159503e8
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T093042Z-tundra-soil-applied-assessment/review.yaml
    sha256: a94491d21776860c189aa41e94ca5861299e3c92ed7b693a5c2bf2d5765ebd8f
    role: context
  - path: reviews/structured/20261212T121624Z-tundra-pair-current-applied-followup/review.yaml
    sha256: eef4977a10af8b4d709dd12c1cc60d41a2fde86ee9b0ce654ae7c3f9fe9044e0
    role: context
  - path: reviews/structured/20261215T232816Z-ny-alesund-tundra-soil-grazing/review.yaml
    sha256: 1bea4782d62a5cd09de627d22558ca742d78a9acbf882f8f92039ba45336b585
    role: context
targets:
- target_id: habitatmech:GOLD.d808a23d62
  label: tundra soil
  path: data/habitats/terrestrial/tundra_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
scope:
  description: At Daring Lake, Northwest Territories, Canada, the researchers sampled
    organic soil in mesic birch hummock tundra. They removed green moss and leaf litter
    and collected bulk soil, including brown moss, to about 5 cm depth at least 25
    cm from the shrub bases. In summer 2004, 5 × 7 m plots with similar vegetation,
    soil and topography were randomly assigned to treatments. The comparison uses
    five plots receiving combined annual nitrogen and phosphorus additions and five
    unfertilized control plots.
  selection: The native tundra soil owner has GOLD path Environmental > Terrestrial
    > Soil > Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake
    is a separate study of soil in that ecosystem. Its author-defined bulk samples
    are distinguished from the separate birch-root samples. The study did not establish
    the root-free field identity required by the narrower bulk-soil owner.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d808a23d62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tundra_soil.yaml
  locator: Tundra soil definition, soil parent, GOLD source and three prior study
    graphs
  summary: The native tundra soil owner has GOLD path Environmental > Terrestrial
    > Soil > Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake
    is a separate study of soil in that ecosystem. Its author-defined bulk samples
    are distinguished from the separate birch-root samples. The study did not establish
    the root-free field identity required by the narrower bulk-soil owner. The Abisko
    tracer experiment, CiPEHR field-warming study and Ny-Ålesund grazer-exclosure
    study cover other comparisons. Daring Lake adds a randomized combined-nutrient
    treatment with measured soil community diversity. The published contrast comes
    from collected tundra soil; it does not establish that the soil was unpenetrated
    by roots.
  snapshot_sha256: 69ad4c84ee2db5102b946f28f505824e767fe0f2fdaa9b62dd0a5074159503e8
  accessed_at: '2026-12-16T02:54:49.320475Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T232816Z-ny-alesund-tundra-soil-grazing/review.yaml
  locator: Most recent prior tundra soil study, Ny-Ålesund exclosures
  summary: The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund
    grazer-exclosure study cover other comparisons. Daring Lake adds a randomized
    combined-nutrient treatment with measured soil community diversity. The published
    contrast comes from collected tundra soil; it does not establish that the soil
    was unpenetrated by roots.
  snapshot_sha256: 1bea4782d62a5cd09de627d22558ca742d78a9acbf882f8f92039ba45336b585
  accessed_at: '2026-12-16T02:54:49.320475Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/15230430.2021.1951949
  locator: Methods, pp. 197–198, site, experimental treatments, sample collection
    and processing
  summary: At Daring Lake, Northwest Territories, Canada, the researchers sampled
    organic soil in mesic birch hummock tundra. They removed green moss and leaf litter
    and collected bulk soil, including brown moss, to about 5 cm depth at least 25
    cm from the shrub bases. In summer 2004, 5 × 7 m plots with similar vegetation,
    soil and topography were randomly assigned to treatments. The comparison uses
    five plots receiving combined annual nitrogen and phosphorus additions and five
    unfertilized control plots. Bulk soil was collected on 30 August 2015 at three
    locations per plot near different birch shrubs. The three locations were subsamples.
    Five plots per treatment supplied the independent replication.
  snapshot_sha256: adfd7b6f4ba8595f99067d973f4df8952d9d2ccb525a1d7d480cd27a9297153c
  accessed_at: '2026-12-16T02:54:49.320475Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/15230430.2021.1951949
  locator: Results, p. 203, Alpha diversity analysis and Figure 3a, left-hand bulk-soil
    groups
  summary: Bacterial communities in the combined nitrogen and phosphorus plots had
    lower Faith’s phylogenetic diversity than those in the unfertilized plots (P =
    0.025). Bacterial communities in the same fertilized plots had lower Shannon diversity
    than those in the unfertilized plots (P = 0.046). The two bacterial alpha-diversity
    indices were derived from the bulk-soil community profiles. Faith’s index measures
    phylogenetic branch length and the Shannon index incorporates richness and evenness.
    Figure 3a and the accompanying Results identify the control contrasts.
  snapshot_sha256: adfd7b6f4ba8595f99067d973f4df8952d9d2ccb525a1d7d480cd27a9297153c
  accessed_at: '2026-12-16T02:54:49.320475Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil.yaml
  locator: Definition of ENVO:00005802, a parent of GOLD.660a97fe3c
  summary: The field study distinguishes its operational bulk-soil samples from root-associated
    material. Neither its sampling distance nor the removal of overlying litter demonstrates
    a soil volume unpenetrated by roots.
  snapshot_sha256: f54cd1f402ffd56889cf06b2c5088ab6942818a39e54d711fa3b5d07090aae62
  accessed_at: '2026-12-16T02:54:49.320475Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tundra_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daring-lake-tundra-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daring-lake-tundra-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daring-lake-tundra-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial diversity in tundra bulk soil under a long-term field nutrient
    treatment
  outcome: supported
  summary: Bulk soil was collected on 30 August 2015 at three locations per plot near
    different birch shrubs. The three locations were subsamples. Five plots per treatment
    supplied the independent replication. The two bacterial alpha-diversity indices
    were derived from the bulk-soil community profiles. Faith’s index measures phylogenetic
    branch length and the Shannon index incorporates richness and evenness. Figure
    3a and the accompanying Results identify the control contrasts.
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: daring-lake-tundra-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tundra soil lacks the Daring Lake field comparison of bacterial diversity
    after nutrient addition
  description: The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund
    grazer-exclosure study cover other comparisons. Daring Lake adds a randomized
    combined-nutrient treatment with measured soil community diversity. The published
    contrast comes from collected tundra soil; it does not establish that the soil
    was unpenetrated by roots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d808a23d62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Daring Lake field experiment comparing bacterial phylogenetic
    and Shannon diversity in tundra bulk soil under combined nutrients and unfertilized
    conditions.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the organic bulk-soil layer, separate rhizosphere, dates, field allocation,
    subsamples and the two control-specific statistical tests.
  - Preserve the three prior graphs, every previous event, the soil parent and the
    frozen source attestation. Keep the separate root-free tundra bulk soil record
    unchanged. Check complete native projection, the forced owner canary, closed and
    strict validation and the new history.
  target_ids:
  - habitatmech:GOLD.d808a23d62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
limitations:
- The endpoint is the sampled bacterial assemblage on one date. Separate tests address
  fungal diversity and the birch rhizosphere. The combined treatment comparison estimates
  neither the contribution of each nutrient nor a change in carbon mineralization.
  Figure 3a reports plot-level distributions without a tabulated numerical effect
  size.
- The native tundra soil owner has GOLD path Environmental > Terrestrial > Soil >
  Tundra with two source nodes and 98 ORGANISM assertions. Daring Lake is a separate
  study of soil in that ecosystem. Its author-defined bulk samples are distinguished
  from the separate birch-root samples. The study did not establish the root-free
  field identity required by the narrower bulk-soil owner.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T232816Z-ny-alesund-tundra-soil-grazing
  relationship: The Abisko tracer experiment, CiPEHR field-warming study and Ny-Ålesund
    grazer-exclosure study cover other comparisons. Daring Lake adds a randomized
    combined-nutrient treatment with measured soil community diversity. The published
    contrast comes from collected tundra soil; it does not establish that the soil
    was unpenetrated by roots.
```
