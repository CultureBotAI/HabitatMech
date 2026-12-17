# Microbial community profiles of underground soil and pond brine at Khewra Salt Mine

- Review: 20261217T213723Z-khewra-underground-soil-and-brine-community-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:35:51.234301Z
- Finished UTC: 2026-12-17T21:37:23.888563Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the grouped phylum profiles in Figure 3a, the share of reads assigned to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria was lower in soil. These are relative contributions to the profiles, without a test of differences between phyla. Soil samples had higher median observed richness, Chao1 and ACE in Figure 4. Each soil and brine pair has the same significance letter. With three samples per group the authors reported no statistically significant difference in these diversity indices. Median Shannon diversity was higher for soil than for brine in Figure 4. Both groups carry the same significance letter. The comparison is descriptive and does not demonstrate that the source material determined diversity.

## Scope And Provenance

Field-collected soil and pond-brine communities inside one salt mine.

Selection: A soil within a subsurface salt mine.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8398d60b6b26d79cb6bac36d14017ccab5bac29e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a73e965336 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial community measurements in underground salt mine soil

evidence: supported. Targets: habitatmech:GOLD.a73e965336.

The investigators compared three underground soil samples with three brine samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA gene sequence profiles to describe each group. The same study reported the soil-position moisture measurements in the preceding graph. In the grouped phylum profiles in Figure 3a, the share of reads assigned to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria was lower in soil. These are relative contributions to the profiles, without a test of differences between phyla. Soil samples had higher median observed richness, Chao1 and ACE in Figure 4. Each soil and brine pair has the same significance letter. With three samples per group the authors reported no statistically significant difference in these diversity indices. Median Shannon diversity was higher for soil than for brine in Figure 4. Both groups carry the same significance letter. The comparison is descriptive and does not demonstrate that the source material determined diversity. Figure 5 plots three soil and three brine samples. The first two axes accounted for 30.2% and 24.56% of the reported variation. The soil points span a wider range on the second axis, and a soil and brine point lie close together. The plot alone does not test group separation.

## Findings

### F1: The sampled soil and brine have comparable published community measurements

minor / open / confirmed; issue key: khewra-underground-soil-and-brine-community-diversity.

The investigators compared three underground soil samples with three brine samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA gene sequence profiles to describe each group. The same study reported the soil-position moisture measurements in the preceding graph. In the grouped phylum profiles in Figure 3a, the share of reads assigned to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria was lower in soil. These are relative contributions to the profiles, without a test of differences between phyla. Soil samples had higher median observed richness, Chao1 and ACE in Figure 4. Each soil and brine pair has the same significance letter. With three samples per group the authors reported no statistically significant difference in these diversity indices. Median Shannon diversity was higher for soil than for brine in Figure 4. Both groups carry the same significance letter. The comparison is descriptive and does not demonstrate that the source material determined diversity. Figure 5 plots three soil and three brine samples. The first two axes accounted for 30.2% and 24.56% of the reported variation. The soil points span a wider range on the second axis, and a soil and brine point lie close together. The plot alone does not test group separation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the sample-level diversity and grouped phylum comparisons, with the reported nonsignificant tests.

- Verify six samples, the same-letter results in Figure 4 and relative rather than absolute abundance.
- Keep the contradicted Bacteroidetes direction outside the graph and avoid causal attribution to salinity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__1b8be4ed.yaml; Native identity and source attestation | supports | A soil within a subsurface salt mine. |
| E2 | https://doi.org/10.3390/biology14030316; Sections 2.2–2.6, Tables 1–2 and Figure 5, soil and pond samples | supports | The investigators compared three underground soil samples with three brine samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA gene sequence profiles to describe each group. The same study reported the soil-position moisture measurements in the preceding graph. |
| E3 | https://doi.org/10.3390/biology14030316; Figure 3a, first and third legend entries, and section 3.2 | supports | In the grouped phylum profiles in Figure 3a, the share of reads assigned to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria was lower in soil. These are relative contributions to the profiles, without a test of differences between phyla. |
| E4 | https://doi.org/10.3390/biology14030316; Figure 4, ACE, Chao1 and Richness panels and section 3.3 | supports | Soil samples had higher median observed richness, Chao1 and ACE in Figure 4. Each soil and brine pair has the same significance letter. With three samples per group the authors reported no statistically significant difference in these diversity indices. |
| E5 | https://doi.org/10.3390/biology14030316; Figure 4, Shannon panel and section 3.3 | supports | Median Shannon diversity was higher for soil than for brine in Figure 4. Both groups carry the same significance letter. The comparison is descriptive and does not demonstrate that the source material determined diversity. |
| E6 | https://doi.org/10.3390/biology14030316; Figure 5, two axes, six observations and legend | supports | Figure 5 plots three soil and three brine samples. The first two axes accounted for 30.2% and 24.56% of the reported variation. The soil points span a wider range on the second axis, and a soil and brine point lie close together. The plot alone does not test group separation. |

## Limits And Additional Notes

- The comparison is cross-sectional and spans six sampling positions in one mine. It cannot isolate the effects of pH, salinity, moisture or sampling material.
- Read fractions do not give absolute cell numbers. The phylum comparison follows only directions consistent between Figure 3a and the results text. The orange Bacteroidetes segment appears larger in brine despite the text reporting the opposite direction.
- The earlier soil-position graph used the same publication. These observations supply microbial measurements from that study, with no claim of independent replication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T213723Z-khewra-underground-soil-and-brine-community-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial community profiles of underground soil and pond brine at Khewra Salt
  Mine
started_at: '2026-12-17T21:35:51.234301Z'
finished_at: '2026-12-17T21:37:23.888563Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published PDF and visually verified Figures 3a, 4 and
    5 against the source text, axis labels, legend and significance letters. Used
    only concordant relative phylum directions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the grouped phylum profiles in Figure 3a, the share of reads assigned
  to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria
  was lower in soil. These are relative contributions to the profiles, without a test
  of differences between phyla. Soil samples had higher median observed richness,
  Chao1 and ACE in Figure 4. Each soil and brine pair has the same significance letter.
  With three samples per group the authors reported no statistically significant difference
  in these diversity indices. Median Shannon diversity was higher for soil than for
  brine in Figure 4. Both groups carry the same significance letter. The comparison
  is descriptive and does not demonstrate that the source material determined diversity.
source:
  git_revision: 8398d60b6b26d79cb6bac36d14017ccab5bac29e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: b34ac50e24bbdca78acec5e4c5ce7da8fc3c6ece4e878cdb727c2ed8d84f7d85
    role: target
  - path: reviews/structured/20261215T220904Z-khewra-underground-soil-moisture/review.yaml
    sha256: de11e58931aa96ec826e53c92cf8f6308011cdc7e0b6a703f7c3cbb0859247e1
    role: context
targets:
- target_id: habitatmech:GOLD.a73e965336
  label: salt mine soil
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
scope:
  description: Field-collected soil and pond-brine communities inside one salt mine.
  selection: A soil within a subsurface salt mine.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a73e965336
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__1b8be4ed.yaml
  locator: Native identity and source attestation
  summary: A soil within a subsurface salt mine.
  snapshot_sha256: b34ac50e24bbdca78acec5e4c5ce7da8fc3c6ece4e878cdb727c2ed8d84f7d85
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Sections 2.2–2.6, Tables 1–2 and Figure 5, soil and pond samples
  summary: The investigators compared three underground soil samples with three brine
    samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA gene sequence
    profiles to describe each group. The same study reported the soil-position moisture
    measurements in the preceding graph.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Figure 3a, first and third legend entries, and section 3.2
  summary: In the grouped phylum profiles in Figure 3a, the share of reads assigned
    to Firmicutes was higher in soil than in brine. The share assigned to Proteobacteria
    was lower in soil. These are relative contributions to the profiles, without a
    test of differences between phyla.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Figure 4, ACE, Chao1 and Richness panels and section 3.3
  summary: Soil samples had higher median observed richness, Chao1 and ACE in Figure
    4. Each soil and brine pair has the same significance letter. With three samples
    per group the authors reported no statistically significant difference in these
    diversity indices.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Figure 4, Shannon panel and section 3.3
  summary: Median Shannon diversity was higher for soil than for brine in Figure 4.
    Both groups carry the same significance letter. The comparison is descriptive
    and does not demonstrate that the source material determined diversity.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/biology14030316
  locator: Figure 5, two axes, six observations and legend
  summary: Figure 5 plots three soil and three brine samples. The first two axes accounted
    for 30.2% and 24.56% of the reported variation. The soil points span a wider range
    on the second axis, and a soil and brine point lie close together. The plot alone
    does not test group separation.
  snapshot_sha256: 9db6949bcb7300e3602385de085d84e76c382ffb4076090063b658da3824e08c
  accessed_at: '2026-12-17T21:37:23.888563Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil__1b8be4ed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-and-brine-community-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-and-brine-community-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/khewra-underground-soil-and-brine-community-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial community measurements in underground salt mine soil
  outcome: supported
  summary: The investigators compared three underground soil samples with three brine
    samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA gene sequence
    profiles to describe each group. The same study reported the soil-position moisture
    measurements in the preceding graph. In the grouped phylum profiles in Figure
    3a, the share of reads assigned to Firmicutes was higher in soil than in brine.
    The share assigned to Proteobacteria was lower in soil. These are relative contributions
    to the profiles, without a test of differences between phyla. Soil samples had
    higher median observed richness, Chao1 and ACE in Figure 4. Each soil and brine
    pair has the same significance letter. With three samples per group the authors
    reported no statistically significant difference in these diversity indices. Median
    Shannon diversity was higher for soil than for brine in Figure 4. Both groups
    carry the same significance letter. The comparison is descriptive and does not
    demonstrate that the source material determined diversity. Figure 5 plots three
    soil and three brine samples. The first two axes accounted for 30.2% and 24.56%
    of the reported variation. The soil points span a wider range on the second axis,
    and a soil and brine point lie close together. The plot alone does not test group
    separation.
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: khewra-underground-soil-and-brine-community-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sampled soil and brine have comparable published community measurements
  description: The investigators compared three underground soil samples with three
    brine samples from ponds in the Khewra Salt Mine. They used 16S ribosomal RNA
    gene sequence profiles to describe each group. The same study reported the soil-position
    moisture measurements in the preceding graph. In the grouped phylum profiles in
    Figure 3a, the share of reads assigned to Firmicutes was higher in soil than in
    brine. The share assigned to Proteobacteria was lower in soil. These are relative
    contributions to the profiles, without a test of differences between phyla. Soil
    samples had higher median observed richness, Chao1 and ACE in Figure 4. Each soil
    and brine pair has the same significance letter. With three samples per group
    the authors reported no statistically significant difference in these diversity
    indices. Median Shannon diversity was higher for soil than for brine in Figure
    4. Both groups carry the same significance letter. The comparison is descriptive
    and does not demonstrate that the source material determined diversity. Figure
    5 plots three soil and three brine samples. The first two axes accounted for 30.2%
    and 24.56% of the reported variation. The soil points span a wider range on the
    second axis, and a soil and brine point lie close together. The plot alone does
    not test group separation.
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
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the sample-level diversity and grouped phylum comparisons, with
    the reported nonsignificant tests.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify six samples, the same-letter results in Figure 4 and relative rather than
    absolute abundance.
  - Keep the contradicted Bacteroidetes direction outside the graph and avoid causal
    attribution to salinity.
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Authoritative study graph
limitations:
- The comparison is cross-sectional and spans six sampling positions in one mine.
  It cannot isolate the effects of pH, salinity, moisture or sampling material.
- Read fractions do not give absolute cell numbers. The phylum comparison follows
  only directions consistent between Figure 3a and the results text. The orange Bacteroidetes
  segment appears larger in brine despite the text reporting the opposite direction.
- The earlier soil-position graph used the same publication. These observations supply
  microbial measurements from that study, with no claim of independent replication.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T220904Z-khewra-underground-soil-moisture
  relationship: The preceding review verified site-specific soil moisture and pH in
    the same paper. The community comparison uses a different endpoint and includes
    the independently sampled brine group.
```
