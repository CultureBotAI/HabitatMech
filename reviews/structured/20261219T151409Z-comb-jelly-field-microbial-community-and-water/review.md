# Field variation in bacterial communities of comb-jelly gut mucus and epithelia

- Review: 20261219T151409Z-comb-jelly-field-microbial-community-and-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:12:23.252347Z
- Finished UTC: 2026-12-19T15:14:09.840332Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seasonal pools of gut mucus from the comb jelly Mnemiopsis leidyi in Mobile Bay had different bacterial profiles. An independent four-site study found that the bacterial communities associated with outer and gastric epithelia differed from those in surrounding seawater. The two tissues also differed at three of the four sites.

## Scope And Provenance

Wild Mnemiopsis leidyi. The Mobile Bay sample was mucus from the interior of the stomodeum. The four-site samples were outer epithelial tissue with mucus, gastric epithelial tissue with mucus, and ambient seawater.

Selection: The frozen GOLD classification contains three Ctenophora nodes, no directly counted specimens, and a separate count of eight BioSamples. The later released records include two four-season studies of Mnemiopsis leidyi gut material from Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier found on four corresponding GOLD analysis projects. A second set of four GOLD sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together they document the material but do not double the number of independent animal pools. The four-site epithelial study is separate.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9ed724175 | data/habitats/host_associated/ctenophora.yaml | generated | ctenophore-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e9ed724175 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e9ed724175 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e9ed724175 | The native validation passed. |

## Scientific And Domain Assessments

### Field variation in bacterial communities of comb-jelly gut mucus and epithelia

evidence: supported. Targets: habitatmech:GOLD.e9ed724175.

Mariita, Chapter 3, Methods and Table 3.5. Material from the central and aboral stomodeum of wild Mnemiopsis leidyi consisted of mucus-laden contents. Seven animals were sampled on each of four dates at Dauphin Island Marina. The four seasonal IMG identifiers in Table 3.5 match four analysis projects linked to GOLD BioSamples. Chapter 3, Methods and Table 3.5. The October 2013 and February, May and August 2014 samples provided one pooled metagenome per date. Seven animals contributed to each date. Four seasonal gut labels also occur in a second archive entry. Neither the individual animals nor the archive entries provide replicated libraries within a date. Chapter 3, Table S3.1. Bray–Curtis and Jaccard dissimilarities were 0.91 and 0.95 between the summer and winter pools, 0.96 and 0.98 between summer and fall, and 1.00 and 1.00 between summer and spring. Values are rounded and describe four pooled field samples. They do not estimate a replicated seasonal effect. Jaspers et al., Methods and Figure 1. The independent field survey collected 10 wild comb jellies in Massachusetts, 17 in Florida, eight at Helgoland and 10 at Marseille. It sampled the outer mucus and epidermis and the gastric cavity epithelium with mucus from each animal. Figure 1 represents 45 outer profiles, 41 gastric profiles and 31 water profiles in 117 analyzed samples. The missing gastric profiles include three at Helgoland and one in Florida. Figure 2 and Supplementary Table S1. All eight site-specific comparisons of gastric tissue or outer tissue against local ambient water yielded adjusted Q values at or below 0.003. For Helgoland, gastric versus water gave F = 30.591 and outer tissue versus water F = 17.931. The field team collected five water samples there, compared with nine in Massachusetts, 11 in Florida and six at Marseille. Figure 2 and Supplementary Table S1. The gastric versus outer tissue comparisons gave F = 9.041, 3.594 and 7.274 at Massachusetts, Florida and Marseille, with adjusted Q = 0.004, 0.030 and 0.002. The same unadjusted P values appear in those rows. The Results instead summarize the three tissue contrasts with a single P = 0.001. These are community composition comparisons. Figure 1 and Supplementary Table S1. Five gastric and eight outer profiles were retained at Helgoland. Their community composition contrast gave F = 1.607 and P = Q = 0.059. The site supplied five ambient water profiles, whose two tissue comparisons were separately significant. Figure 3 and the lower rows of Supplementary Table S1. All six geographic comparisons of host-associated community composition gave adjusted Q = 0.001. Each sampling locality represents one host population, so population background and local environmental conditions cannot be separated. Table 1 contains host-genetic statistics with different denominators.

## Findings

### F1: The ctenophore environment lacks a graph for its sampled gut and epithelial communities

minor / open / confirmed; issue key: comb-jelly-field-microbial-community-and-water.

Seasonal pools of gut mucus from the comb jelly Mnemiopsis leidyi in Mobile Bay had different bacterial profiles. An independent four-site study found that the bacterial communities associated with outer and gastric epithelia differed from those in surrounding seawater. The two tissues also differed at three of the four sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured bacterial community comparisons in seasonal stomodeal mucus and independently sampled gastric and outer epithelia.

- Bind the four seasonal libraries using their original IMG identifiers.
- Distinguish field pools from individually sampled tissues and ambient water.
- Use the corrected site-specific Q values and preserve the North Sea null.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.e9ed724175; Native ctenophore-associated environment. | supports | The frozen GOLD classification contains three Ctenophora nodes, no directly counted specimens, and a separate count of eight BioSamples. The later released records include two four-season studies of Mnemiopsis leidyi gut material from Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier found on four corresponding GOLD analysis projects. A second set of four GOLD sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together they document the material but do not double the number of independent animal pools. The four-site epithelial study is separate. |
| E2 | habitatmech:GOLD.e9ed724175; GOLD raw path, 8 deposited records and the four IMG links. | supports | The frozen GOLD classification contains three Ctenophora nodes, no directly counted specimens, and a separate count of eight BioSamples. The later released records include two four-season studies of Mnemiopsis leidyi gut material from Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier found on four corresponding GOLD analysis projects. A second set of four GOLD sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together they document the material but do not double the number of independent animal pools. The four-site epithelial study is separate. |
| E3 | https://hdl.handle.net/10415/5427; Chapter 3 Methods, Table 3.5 and Table S3.1. | supports | Mariita, Chapter 3, Methods and Table 3.5. Material from the central and aboral stomodeum of wild Mnemiopsis leidyi consisted of mucus-laden contents. Seven animals were sampled on each of four dates at Dauphin Island Marina. The four seasonal IMG identifiers in Table 3.5 match four analysis projects linked to GOLD BioSamples. Chapter 3, Table S3.1. Bray–Curtis and Jaccard dissimilarities were 0.91 and 0.95 between the summer and winter pools, 0.96 and 0.98 between summer and fall, and 1.00 and 1.00 between summer and spring. Values are rounded and describe four pooled field samples. They do not estimate a replicated seasonal effect. |
| E4 | https://doi.org/10.3389/fmars.2019.00635; Field collection and Results, Figs. 1–3. | supports | Jaspers et al., Methods and Figure 1. The independent field survey collected 10 wild comb jellies in Massachusetts, 17 in Florida, eight at Helgoland and 10 at Marseille. It sampled the outer mucus and epidermis and the gastric cavity epithelium with mucus from each animal. Figure 1 represents 45 outer profiles, 41 gastric profiles and 31 water profiles in 117 analyzed samples. The missing gastric profiles include three at Helgoland and one in Florida. Figure 3 and the lower rows of Supplementary Table S1. All six geographic comparisons of host-associated community composition gave adjusted Q = 0.001. Each sampling locality represents one host population, so population background and local environmental conditions cannot be separated. Table 1 contains host-genetic statistics with different denominators. |
| E5 | https://doi.org/10.3389/fmars.2019.00635; Printed supplement, Table S1, individual comparisons. | supports | Figure 2 and Supplementary Table S1. All eight site-specific comparisons of gastric tissue or outer tissue against local ambient water yielded adjusted Q values at or below 0.003. For Helgoland, gastric versus water gave F = 30.591 and outer tissue versus water F = 17.931. The field team collected five water samples there, compared with nine in Massachusetts, 11 in Florida and six at Marseille. Figure 2 and Supplementary Table S1. The gastric versus outer tissue comparisons gave F = 9.041, 3.594 and 7.274 at Massachusetts, Florida and Marseille, with adjusted Q = 0.004, 0.030 and 0.002. The same unadjusted P values appear in those rows. The Results instead summarize the three tissue contrasts with a single P = 0.001. These are community composition comparisons. Figure 1 and Supplementary Table S1. Five gastric and eight outer profiles were retained at Helgoland. Their community composition contrast gave F = 1.607 and P = Q = 0.059. The site supplied five ambient water profiles, whose two tissue comparisons were separately significant. |

## Limits And Additional Notes

- The frozen GOLD classification contains three Ctenophora nodes, no directly counted specimens, and a separate count of eight BioSamples. The later released records include two four-season studies of Mnemiopsis leidyi gut material from Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier found on four corresponding GOLD analysis projects. A second set of four GOLD sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together they document the material but do not double the number of independent animal pools. The four-site epithelial study is separate.
- Sites and dates were observed in the field. The Mobile Bay samples comprised one pool per date. Host selection, environmental drivers, bacterial growth and host fitness were not measured. Repeated database entries do not establish independent specimens.
- The decision and term-request notes currently cite PMID 26245646, an unrelated oncology review, and DOI 10.3389/fmicb.2015.00766, an unrelated sequencing study. The frozen Ctenophora path and the two directly read studies support the habitat definition independently. The current change adds the field graph. A separate citation correction is pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T151409Z-comb-jelly-field-microbial-community-and-water
kind: record
repository: CultureBotAI/HabitatMech
title: Field variation in bacterial communities of comb-jelly gut mucus and epithelia
started_at: '2026-12-19T15:12:23.252347Z'
finished_at: '2026-12-19T15:14:09.840332Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I reconciled four original IMG IDs against the deposited projects,
    read the source tables and compared the retained tissue counts independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Seasonal pools of gut mucus from the comb jelly Mnemiopsis leidyi in Mobile
  Bay had different bacterial profiles. An independent four-site study found that
  the bacterial communities associated with outer and gastric epithelia differed from
  those in surrounding seawater. The two tissues also differed at three of the four
  sites.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/ctenophora.yaml
    sha256: fc869b808a38ac90f92326537d3976fb5baf8d427849bc9f3b9d5215561bfed6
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: reviews/structured/20261016T073703Z-ctenophora-record/review.yaml
    sha256: c2ca34b4fa25b4a781572bce22139ad4f4ab6d1697c05064241a5d89e5fee623
    role: context
targets:
- target_id: habitatmech:GOLD.e9ed724175
  label: ctenophore-associated environment
  path: data/habitats/host_associated/ctenophora.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ctenophora.yaml
    role: Authoritative study graph
scope:
  description: Wild Mnemiopsis leidyi. The Mobile Bay sample was mucus from the interior
    of the stomodeum. The four-site samples were outer epithelial tissue with mucus,
    gastric epithelial tissue with mucus, and ambient seawater.
  selection: The frozen GOLD classification contains three Ctenophora nodes, no directly
    counted specimens, and a separate count of eight BioSamples. The later released
    records include two four-season studies of Mnemiopsis leidyi gut material from
    Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier
    found on four corresponding GOLD analysis projects. A second set of four GOLD
    sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together
    they document the material but do not double the number of independent animal
    pools. The four-site epithelial study is separate.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9ed724175
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.e9ed724175
  locator: Native ctenophore-associated environment.
  summary: The frozen GOLD classification contains three Ctenophora nodes, no directly
    counted specimens, and a separate count of eight BioSamples. The later released
    records include two four-season studies of Mnemiopsis leidyi gut material from
    Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier
    found on four corresponding GOLD analysis projects. A second set of four GOLD
    sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together
    they document the material but do not double the number of independent animal
    pools. The four-site epithelial study is separate.
  snapshot_sha256: fc869b808a38ac90f92326537d3976fb5baf8d427849bc9f3b9d5215561bfed6
  accessed_at: '2026-12-19T15:14:09.840332Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: habitatmech:GOLD.e9ed724175
  locator: GOLD raw path, 8 deposited records and the four IMG links.
  summary: The frozen GOLD classification contains three Ctenophora nodes, no directly
    counted specimens, and a separate count of eight BioSamples. The later released
    records include two four-season studies of Mnemiopsis leidyi gut material from
    Mobile Bay. Table 3.5 in Mariita links each seasonal pool to an IMG identifier
    found on four corresponding GOLD analysis projects. A second set of four GOLD
    sample names and NCBI accessions in PRJNA326132 repeats the seasonal labels. Together
    they document the material but do not double the number of independent animal
    pools. The four-site epithelial study is separate.
  snapshot_sha256: 823e213340d1b34caddbc610cb2faffa0bf43f9c1060e2a3e9e610771a1601c2
  accessed_at: '2026-12-19T15:14:09.840332Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/10415/5427
  locator: Chapter 3 Methods, Table 3.5 and Table S3.1.
  summary: Mariita, Chapter 3, Methods and Table 3.5. Material from the central and
    aboral stomodeum of wild Mnemiopsis leidyi consisted of mucus-laden contents.
    Seven animals were sampled on each of four dates at Dauphin Island Marina. The
    four seasonal IMG identifiers in Table 3.5 match four analysis projects linked
    to GOLD BioSamples. Chapter 3, Table S3.1. Bray–Curtis and Jaccard dissimilarities
    were 0.91 and 0.95 between the summer and winter pools, 0.96 and 0.98 between
    summer and fall, and 1.00 and 1.00 between summer and spring. Values are rounded
    and describe four pooled field samples. They do not estimate a replicated seasonal
    effect.
  snapshot_sha256: 678e80da795a87c16e0fdba77e9a4e16fe917d5b5aa8f97da5493227d7a11490
  accessed_at: '2026-12-19T15:14:09.840332Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2019.00635
  locator: Field collection and Results, Figs. 1–3.
  summary: Jaspers et al., Methods and Figure 1. The independent field survey collected
    10 wild comb jellies in Massachusetts, 17 in Florida, eight at Helgoland and 10
    at Marseille. It sampled the outer mucus and epidermis and the gastric cavity
    epithelium with mucus from each animal. Figure 1 represents 45 outer profiles,
    41 gastric profiles and 31 water profiles in 117 analyzed samples. The missing
    gastric profiles include three at Helgoland and one in Florida. Figure 3 and the
    lower rows of Supplementary Table S1. All six geographic comparisons of host-associated
    community composition gave adjusted Q = 0.001. Each sampling locality represents
    one host population, so population background and local environmental conditions
    cannot be separated. Table 1 contains host-genetic statistics with different denominators.
  snapshot_sha256: 58bda849a4b99a4b53b297ab0256603635b89e585367d06de73a7066d3013ef7
  accessed_at: '2026-12-19T15:14:09.840332Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2019.00635
  locator: Printed supplement, Table S1, individual comparisons.
  summary: Figure 2 and Supplementary Table S1. All eight site-specific comparisons
    of gastric tissue or outer tissue against local ambient water yielded adjusted
    Q values at or below 0.003. For Helgoland, gastric versus water gave F = 30.591
    and outer tissue versus water F = 17.931. The field team collected five water
    samples there, compared with nine in Massachusetts, 11 in Florida and six at Marseille.
    Figure 2 and Supplementary Table S1. The gastric versus outer tissue comparisons
    gave F = 9.041, 3.594 and 7.274 at Massachusetts, Florida and Marseille, with
    adjusted Q = 0.004, 0.030 and 0.002. The same unadjusted P values appear in those
    rows. The Results instead summarize the three tissue contrasts with a single P
    = 0.001. These are community composition comparisons. Figure 1 and Supplementary
    Table S1. Five gastric and eight outer profiles were retained at Helgoland. Their
    community composition contrast gave F = 1.607 and P = Q = 0.059. The site supplied
    five ambient water profiles, whose two tissue comparisons were separately significant.
  snapshot_sha256: b215a182a88a3823ed2d073748f2fb4497b09adc2f09fa97c5c172398c9315eb
  accessed_at: '2026-12-19T15:14:09.840332Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/ctenophora.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9ed724175
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/comb-jelly-field-microbial-community-and-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9ed724175
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/comb-jelly-field-microbial-community-and-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/comb-jelly-field-microbial-community-and-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9ed724175
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field variation in bacterial communities of comb-jelly gut mucus and epithelia
  outcome: supported
  summary: Mariita, Chapter 3, Methods and Table 3.5. Material from the central and
    aboral stomodeum of wild Mnemiopsis leidyi consisted of mucus-laden contents.
    Seven animals were sampled on each of four dates at Dauphin Island Marina. The
    four seasonal IMG identifiers in Table 3.5 match four analysis projects linked
    to GOLD BioSamples. Chapter 3, Methods and Table 3.5. The October 2013 and February,
    May and August 2014 samples provided one pooled metagenome per date. Seven animals
    contributed to each date. Four seasonal gut labels also occur in a second archive
    entry. Neither the individual animals nor the archive entries provide replicated
    libraries within a date. Chapter 3, Table S3.1. Bray–Curtis and Jaccard dissimilarities
    were 0.91 and 0.95 between the summer and winter pools, 0.96 and 0.98 between
    summer and fall, and 1.00 and 1.00 between summer and spring. Values are rounded
    and describe four pooled field samples. They do not estimate a replicated seasonal
    effect. Jaspers et al., Methods and Figure 1. The independent field survey collected
    10 wild comb jellies in Massachusetts, 17 in Florida, eight at Helgoland and 10
    at Marseille. It sampled the outer mucus and epidermis and the gastric cavity
    epithelium with mucus from each animal. Figure 1 represents 45 outer profiles,
    41 gastric profiles and 31 water profiles in 117 analyzed samples. The missing
    gastric profiles include three at Helgoland and one in Florida. Figure 2 and Supplementary
    Table S1. All eight site-specific comparisons of gastric tissue or outer tissue
    against local ambient water yielded adjusted Q values at or below 0.003. For Helgoland,
    gastric versus water gave F = 30.591 and outer tissue versus water F = 17.931.
    The field team collected five water samples there, compared with nine in Massachusetts,
    11 in Florida and six at Marseille. Figure 2 and Supplementary Table S1. The gastric
    versus outer tissue comparisons gave F = 9.041, 3.594 and 7.274 at Massachusetts,
    Florida and Marseille, with adjusted Q = 0.004, 0.030 and 0.002. The same unadjusted
    P values appear in those rows. The Results instead summarize the three tissue
    contrasts with a single P = 0.001. These are community composition comparisons.
    Figure 1 and Supplementary Table S1. Five gastric and eight outer profiles were
    retained at Helgoland. Their community composition contrast gave F = 1.607 and
    P = Q = 0.059. The site supplied five ambient water profiles, whose two tissue
    comparisons were separately significant. Figure 3 and the lower rows of Supplementary
    Table S1. All six geographic comparisons of host-associated community composition
    gave adjusted Q = 0.001. Each sampling locality represents one host population,
    so population background and local environmental conditions cannot be separated.
    Table 1 contains host-genetic statistics with different denominators.
  target_ids:
  - habitatmech:GOLD.e9ed724175
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: comb-jelly-field-microbial-community-and-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The ctenophore environment lacks a graph for its sampled gut and epithelial
    communities
  description: Seasonal pools of gut mucus from the comb jelly Mnemiopsis leidyi in
    Mobile Bay had different bacterial profiles. An independent four-site study found
    that the bacterial communities associated with outer and gastric epithelia differed
    from those in surrounding seawater. The two tissues also differed at three of
    the four sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e9ed724175
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ctenophora.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured bacterial community comparisons in seasonal stomodeal
    mucus and independently sampled gastric and outer epithelia.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind the four seasonal libraries using their original IMG identifiers.
  - Distinguish field pools from individually sampled tissues and ambient water.
  - Use the corrected site-specific Q values and preserve the North Sea null.
  target_ids:
  - habitatmech:GOLD.e9ed724175
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ctenophora.yaml
    role: Authoritative study graph
limitations:
- The frozen GOLD classification contains three Ctenophora nodes, no directly counted
  specimens, and a separate count of eight BioSamples. The later released records
  include two four-season studies of Mnemiopsis leidyi gut material from Mobile Bay.
  Table 3.5 in Mariita links each seasonal pool to an IMG identifier found on four
  corresponding GOLD analysis projects. A second set of four GOLD sample names and
  NCBI accessions in PRJNA326132 repeats the seasonal labels. Together they document
  the material but do not double the number of independent animal pools. The four-site
  epithelial study is separate.
- Sites and dates were observed in the field. The Mobile Bay samples comprised one
  pool per date. Host selection, environmental drivers, bacterial growth and host
  fitness were not measured. Repeated database entries do not establish independent
  specimens.
- The decision and term-request notes currently cite PMID 26245646, an unrelated oncology
  review, and DOI 10.3389/fmicb.2015.00766, an unrelated sequencing study. The frozen
  Ctenophora path and the two directly read studies support the habitat definition
  independently. The current change adds the field graph. A separate citation correction
  is pending.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T073703Z-ctenophora-record
  relationship: follow_up
```
