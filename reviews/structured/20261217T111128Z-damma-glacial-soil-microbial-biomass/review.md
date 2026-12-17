# Microbial biomass carbon and DNA markers across four Damma Glacier forefield soil stages

- Review: 20261217T111128Z-damma-glacial-soil-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:09:26.829960Z
- Finished UTC: 2026-12-17T11:11:28.481397Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Older, more vegetated soils in the Damma Glacier forefield had higher microbial biomass carbon. The stage with the most 16S copies per gram stood apart from the other three. For fungal ITS copies, only the youngest stage differed from the other three. The comparison covers one forefield at one sampling time.

## Scope And Provenance

Twelve composite surface-soil samples from four deglaciation stages in the Damma Glacier forefield.

Selection: The native definition covers glacier-associated soil, including forefield soil. Its GOLD path has two ecosystem node identifiers and ten organism assertions. The Swiss samples are an independently studied example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6cad5fec089cfcb2aae78bf15adffcb70fa9e738.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.72c624d166 | data/habitats/terrestrial/glacier__8fd0a16a.yaml | generated | glacial soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial carbon and marker DNA across forefield soil stages

evidence: supported. Targets: habitatmech:GOLD.72c624d166.

In 2016 the study team sampled the top 10 cm of soil at four sites in the Damma Glacier forefield in Switzerland. They pooled subsamples within one square metre at each site on each of three parallel transects, giving three composites per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120 years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared the sites across space. Mean microbial biomass carbon was 8.9, 19.5, 60.5 and 151.9 µg per g soil across the four stages in age order. The team measured this carbon pool by fumigation–extraction. The first two means shared a statistical group. The two older stages each differed from that group and from each other. The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the 4-year stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest stage to a different statistical group from all three younger stages. The mean fungal ITS count across the four stages was 5.0 million, 31 million, 31 million and 46 million copies per g dry soil, respectively. The three older stages shared a statistical group and differed from the youngest.

## Findings

### F1: A Swiss forefield survey measured microbial carbon and DNA across four stages

minor / open / confirmed; issue key: damma-glacial-soil-microbial-biomass.

In 2016 the study team sampled the top 10 cm of soil at four sites in the Damma Glacier forefield in Switzerland. They pooled subsamples within one square metre at each site on each of three parallel transects, giving three composites per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120 years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared the sites across space. Mean microbial biomass carbon was 8.9, 19.5, 60.5 and 151.9 µg per g soil across the four stages in age order. The team measured this carbon pool by fumigation–extraction. The first two means shared a statistical group. The two older stages each differed from that group and from each other. The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the 4-year stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest stage to a different statistical group from all three younger stages. The mean fungal ITS count across the four stages was 5.0 million, 31 million, 31 million and 46 million copies per g dry soil, respectively. The three older stages shared a statistical group and differed from the youngest.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Damma Glacier field measurements of microbial biomass carbon and two DNA markers.

- Match the four stages, denominators and statistical groups against Table 1.
- Verify that the two existing experimental graphs and source assertions are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier__8fd0a16a.yaml; Native identity and source attestation | supports | The native definition covers glacier-associated soil, including forefield soil. Its GOLD path has two ecosystem node identifiers and ten organism assertions. The Swiss samples are an independently studied example. |
| E2 | https://doi.org/10.1111/1462-2920.16497; Sampling and Table 1, field design and stage definitions | supports | In 2016 the study team sampled the top 10 cm of soil at four sites in the Damma Glacier forefield in Switzerland. They pooled subsamples within one square metre at each site on each of three parallel transects, giving three composites per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120 years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared the sites across space. |
| E3 | https://doi.org/10.1111/1462-2920.16497; Soil biotic characteristics and Table 1, microbial biomass carbon | supports | Mean microbial biomass carbon was 8.9, 19.5, 60.5 and 151.9 µg per g soil across the four stages in age order. The team measured this carbon pool by fumigation–extraction. The first two means shared a statistical group. The two older stages each differed from that group and from each other. |
| E4 | https://doi.org/10.1111/1462-2920.16497; Quantitative PCR and Table 1, soil 16S rRNA gene copies | supports | The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the 4-year stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest stage to a different statistical group from all three younger stages. |
| E5 | https://doi.org/10.1111/1462-2920.16497; Quantitative PCR and Table 1, fungal ITS copy numbers | supports | The mean fungal ITS count across the four stages was 5.0 million, 31 million, 31 million and 46 million copies per g dry soil, respectively. The three older stages shared a statistical group and differed from the youngest. |

## Limits And Additional Notes

- All three transects sampled the same forefield. Time since deglaciation, vegetation cover and soil chemistry varied together. The study design cannot isolate their individual effects.
- The carbon pool and DNA copy numbers do not measure cell counts, growth rates or carbon turnover.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111128Z-damma-glacial-soil-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial biomass carbon and DNA markers across four Damma Glacier forefield
  soil stages
started_at: '2026-12-17T11:09:26.829960Z'
finished_at: '2026-12-17T11:11:28.481397Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the ETH-hosted original article and checked its field design,
    assay denominators and statistical groups against Table 1 and the publisher version.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Older, more vegetated soils in the Damma Glacier forefield had higher microbial
  biomass carbon. The stage with the most 16S copies per gram stood apart from the
  other three. For fungal ITS copies, only the youngest stage differed from the other
  three. The comparison covers one forefield at one sampling time.
source:
  git_revision: 6cad5fec089cfcb2aae78bf15adffcb70fa9e738
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
    sha256: be5523641a8c31093e2cddf16c3743587f034c8ae842200cce123110f0050437
    role: target
  - path: reviews/structured/20261216T080207Z-damma-glacial-soil-litter-carbon/review.yaml
    sha256: 82c511dcd31862bfe3bacd60a0cbe33834b168b6032d65bfbf413eea850e0421
    role: context
targets:
- target_id: habitatmech:GOLD.72c624d166
  label: glacial soil
  path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
scope:
  description: Twelve composite surface-soil samples from four deglaciation stages
    in the Damma Glacier forefield.
  selection: The native definition covers glacier-associated soil, including forefield
    soil. Its GOLD path has two ecosystem node identifiers and ten organism assertions.
    The Swiss samples are an independently studied example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.72c624d166
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  locator: Native identity and source attestation
  summary: The native definition covers glacier-associated soil, including forefield
    soil. Its GOLD path has two ecosystem node identifiers and ten organism assertions.
    The Swiss samples are an independently studied example.
  snapshot_sha256: be5523641a8c31093e2cddf16c3743587f034c8ae842200cce123110f0050437
  accessed_at: '2026-12-17T11:11:28.481397Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.16497
  locator: Sampling and Table 1, field design and stage definitions
  summary: In 2016 the study team sampled the top 10 cm of soil at four sites in the
    Damma Glacier forefield in Switzerland. They pooled subsamples within one square
    metre at each site on each of three parallel transects, giving three composites
    per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120
    years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared
    the sites across space.
  snapshot_sha256: 00f959638049bd67efd243ec4f567079cc7226a5b4ea54c1192659ca08dfe6a6
  accessed_at: '2026-12-17T11:11:28.481397Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.16497
  locator: Soil biotic characteristics and Table 1, microbial biomass carbon
  summary: Mean microbial biomass carbon was 8.9, 19.5, 60.5 and 151.9 µg per g soil
    across the four stages in age order. The team measured this carbon pool by fumigation–extraction.
    The first two means shared a statistical group. The two older stages each differed
    from that group and from each other.
  snapshot_sha256: 00f959638049bd67efd243ec4f567079cc7226a5b4ea54c1192659ca08dfe6a6
  accessed_at: '2026-12-17T11:11:28.481397Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.16497
  locator: Quantitative PCR and Table 1, soil 16S rRNA gene copies
  summary: The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the
    4-year stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest
    stage to a different statistical group from all three younger stages.
  snapshot_sha256: 00f959638049bd67efd243ec4f567079cc7226a5b4ea54c1192659ca08dfe6a6
  accessed_at: '2026-12-17T11:11:28.481397Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.16497
  locator: Quantitative PCR and Table 1, fungal ITS copy numbers
  summary: The mean fungal ITS count across the four stages was 5.0 million, 31 million,
    31 million and 46 million copies per g dry soil, respectively. The three older
    stages shared a statistical group and differed from the youngest.
  snapshot_sha256: 00f959638049bd67efd243ec4f567079cc7226a5b4ea54c1192659ca08dfe6a6
  accessed_at: '2026-12-17T11:11:28.481397Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier__8fd0a16a.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/damma-glacial-soil-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/damma-glacial-soil-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/damma-glacial-soil-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial carbon and marker DNA across forefield soil stages
  outcome: supported
  summary: In 2016 the study team sampled the top 10 cm of soil at four sites in the
    Damma Glacier forefield in Switzerland. They pooled subsamples within one square
    metre at each site on each of three parallel transects, giving three composites
    per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120
    years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared
    the sites across space. Mean microbial biomass carbon was 8.9, 19.5, 60.5 and
    151.9 µg per g soil across the four stages in age order. The team measured this
    carbon pool by fumigation–extraction. The first two means shared a statistical
    group. The two older stages each differed from that group and from each other.
    The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the 4-year
    stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest stage
    to a different statistical group from all three younger stages. The mean fungal
    ITS count across the four stages was 5.0 million, 31 million, 31 million and 46
    million copies per g dry soil, respectively. The three older stages shared a statistical
    group and differed from the youngest.
  target_ids:
  - habitatmech:GOLD.72c624d166
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: damma-glacial-soil-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A Swiss forefield survey measured microbial carbon and DNA across four stages
  description: In 2016 the study team sampled the top 10 cm of soil at four sites
    in the Damma Glacier forefield in Switzerland. They pooled subsamples within one
    square metre at each site on each of three parallel transects, giving three composites
    per stage. The four sites had been ice-free for approximately 4, 12, 45 and 120
    years. Vegetation cover was 0%, 10%, 35% and 95%, respectively. The team compared
    the sites across space. Mean microbial biomass carbon was 8.9, 19.5, 60.5 and
    151.9 µg per g soil across the four stages in age order. The team measured this
    carbon pool by fumigation–extraction. The first two means shared a statistical
    group. The two older stages each differed from that group and from each other.
    The mean 16S rRNA gene count was 3.9 million copies per g dry soil at the 4-year
    stage and 1.5 billion at the 120-year stage. Table 1 assigns the oldest stage
    to a different statistical group from all three younger stages. The mean fungal
    ITS count across the four stages was 5.0 million, 31 million, 31 million and 46
    million copies per g dry soil, respectively. The three older stages shared a statistical
    group and differed from the youngest.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Damma Glacier field measurements of microbial biomass carbon
    and two DNA markers.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the four stages, denominators and statistical groups against Table 1.
  - Verify that the two existing experimental graphs and source assertions are preserved.
  target_ids:
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
limitations:
- All three transects sampled the same forefield. Time since deglaciation, vegetation
  cover and soil chemistry varied together. The study design cannot isolate their
  individual effects.
- The carbon pool and DNA copy numbers do not measure cell counts, growth rates or
  carbon turnover.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T080207Z-damma-glacial-soil-litter-carbon
  relationship: follows_up
```
