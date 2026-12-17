# Review microbial lipids and bacterial diversity in paired Hainich pasture horizons

- Review: 20261217T224640Z-hainich-pasture-a-horizon-microbial-lipids-and-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:42:04.729611Z
- Finished UTC: 2026-12-17T22:46:40.419254Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ah topsoil in three fertilized mown cattle pastures contained more microbial lipid markers and organic carbon per gram of soil than the underlying Btg at each site. Each paired Ah sample also had a higher estimated bacterial Shannon index at 3% sequence dissimilarity.

## Scope And Provenance

Ah topsoil of three mown cattle pasture sites, with the underlying Btg compared within site.

Selection: Will and colleagues sampled the Ah mineral topsoil and the underlying Btg horizon at each of three fertilized, mown cattle pasture sites in the Hainich region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD pasture soil A horizon. The Btg composites are the within-site comparators.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ac6d53b8534315f65d1b14172b1732d05cbfbcd2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ed11bccaa8 | data/habitats/terrestrial/pasture_soil_a_horizon.yaml | generated | pasture soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ed11bccaa8 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial lipids, organic carbon and bacterial diversity in Hainich pasture Ah horizons

evidence: supported. Targets: habitatmech:GOLD.ed11bccaa8.

Will and colleagues sampled the Ah mineral topsoil and the underlying Btg horizon at each of three fertilized, mown cattle pasture sites in the Hainich region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD pasture soil A horizon. The Btg composites are the within-site comparators. In April and May 2008 the investigators collected five cores across a 20 m × 20 m area at each site. They identified horizons in each core and pooled like horizons within a site into one composite, giving three Ah and three Btg samples in the selected pastures. The original survey also included three unfertilized cattle pastures and three fertilized meadows. Certain other sites had transitional horizons in place of Ah or Btg. The source identifies Ah and Btg in plots 4–6. Table S1 lists soil type, use and coordinates, without specifying a common depth cutoff. Table 1 gives Ah/Btg phospholipid fatty acid concentrations of 131.00/9.43, 95.19/12.87 and 24.13/5.64 nmol per g dry soil in plots 4, 5 and 6, respectively. The authors used summed lipid markers to estimate microbial biomass. These values measure indicator lipid concentrations. Organic carbon concentrations in Ah/Btg at the same three pastures were 66.95/6.13, 53.41/10.26 and 14.24/4.23 g per kg soil, respectively (Table 1). The significance marker on organic carbon concerns the horizon comparison across all nine sites. The table provides no separate significance test or uncertainty for an individual pasture pair. The Shannon index of the sampled bacterial assemblage at 3% sequence dissimilarity was 6.30/5.57 in plot 4, 7.07/6.15 in plot 5 and 6.15/5.64 in plot 6 (Ah/Btg, Table 2). The index is dimensionless. For these plot pairs the original Table S2 gives 39,328/38,856, 53,422/40,189 and 41,239/41,027 reads, respectively. The site-level differences are descriptive and the index depends on the sampled community and sequencing coverage. These were matched horizons in three existing pasture profiles under the same management class. The observations cannot attribute the differences to grazing, fertilization, organic carbon or water content independently. The five cores contribute to a composite at each site. The original all-site tests have a broader sampling frame than the three pasture pairs.

## Findings

### F1: Hainich pasture Ah horizons held more microbial lipids and had higher bacterial Shannon indices than their underlying Btg samples

minor / open / confirmed; issue key: hainich-pasture-a-horizon-microbial-lipids-and-diversity.

Ah topsoil in three fertilized mown cattle pastures contained more microbial lipid markers and organic carbon per gram of soil than the underlying Btg at each site. Each paired Ah sample also had a higher estimated bacterial Shannon index at 3% sequence dissimilarity.

## Recommended Actions And Acceptance Checks

### ACT1

Add the plot-specific horizon comparisons in the fertilized mown cattle pastures, with the separate edaphic and community endpoints.

- Retain both earlier studies and the native pasture A horizon identity.
- Keep original plot pairs, five-core composites, seasonal timing and dry-soil mass units.
- Assign Shannon diversity to the sampled bacterial community and keep the comparison observational.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.ed11bccaa8; GOLD Pasture &gt; A horizon/Topsoil and two previous studies. | supports | Will and colleagues sampled the Ah mineral topsoil and the underlying Btg horizon at each of three fertilized, mown cattle pasture sites in the Hainich region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD pasture soil A horizon. The Btg composites are the within-site comparators. |
| E2 | DOI:10.1128/AEM.01063-10; Materials and Methods, site and soil sampling, pp. 6752–6753. | supports | In April and May 2008 the investigators collected five cores across a 20 m × 20 m area at each site. They identified horizons in each core and pooled like horizons within a site into one composite, giving three Ah and three Btg samples in the selected pastures. The original survey also included three unfertilized cattle pastures and three fertilized meadows. Certain other sites had transitional horizons in place of Ah or Btg. The source identifies Ah and Btg in plots 4–6. Table S1 lists soil type, use and coordinates, without specifying a common depth cutoff. |
| E3 | DOI:10.1128/AEM.01063-10; Original Table 1 for plots 4, 5 and 6. | supports | Table 1 gives Ah/Btg phospholipid fatty acid concentrations of 131.00/9.43, 95.19/12.87 and 24.13/5.64 nmol per g dry soil in plots 4, 5 and 6, respectively. The authors used summed lipid markers to estimate microbial biomass. These values measure indicator lipid concentrations. Organic carbon concentrations in Ah/Btg at the same three pastures were 66.95/6.13, 53.41/10.26 and 14.24/4.23 g per kg soil, respectively (Table 1). The significance marker on organic carbon concerns the horizon comparison across all nine sites. The table provides no separate significance test or uncertainty for an individual pasture pair. |
| E4 | DOI:10.1128/AEM.01063-10; Original Table 2, Shannon index at 3% dissimilarity. | supports | The Shannon index of the sampled bacterial assemblage at 3% sequence dissimilarity was 6.30/5.57 in plot 4, 7.07/6.15 in plot 5 and 6.15/5.64 in plot 6 (Ah/Btg, Table 2). The index is dimensionless. For these plot pairs the original Table S2 gives 39,328/38,856, 53,422/40,189 and 41,239/41,027 reads, respectively. The site-level differences are descriptive and the index depends on the sampled community and sequencing coverage. These were matched horizons in three existing pasture profiles under the same management class. The observations cannot attribute the differences to grazing, fertilization, organic carbon or water content independently. The five cores contribute to a composite at each site. The original all-site tests have a broader sampling frame than the three pasture pairs. |

## Limits And Additional Notes

- These were matched horizons in three existing pasture profiles under the same management class. The observations cannot attribute the differences to grazing, fertilization, organic carbon or water content independently. The five cores contribute to a composite at each site. The original all-site tests have a broader sampling frame than the three pasture pairs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T224640Z-hainich-pasture-a-horizon-microbial-lipids-and-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Review microbial lipids and bacterial diversity in paired Hainich pasture horizons
started_at: '2026-12-17T22:42:04.729611Z'
finished_at: '2026-12-17T22:46:40.419254Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared original Tables 1 and 2 with the source methods and
    independently extracted their pasture-only rows. Another reader checked the field
    sampling, horizon identities, lipid concentrations and Shannon indices. I verified
    both previous graphs and the frozen pasture A horizon source.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ah topsoil in three fertilized mown cattle pastures contained more microbial
  lipid markers and organic carbon per gram of soil than the underlying Btg at each
  site. Each paired Ah sample also had a higher estimated bacterial Shannon index
  at 3% sequence dissimilarity.
source:
  git_revision: ac6d53b8534315f65d1b14172b1732d05cbfbcd2
  state: git_commit
  inputs:
  - path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    sha256: 26bfb9e9efb261396f9448e64be73ea1e648ec43c0a79b5cd611be0a1a7e3ba5
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
    sha256: 88ca7edd099a9c850795bd8f3aa2590a409f43f34eada0e1d7e7bbd007a74c51
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T150437Z-southland-pasture-a-horizon-pores/review.yaml
    sha256: 61a69e0bddd5dc822d680aff3b7f96ee58e075116baea95a87d3b3c15fa42560
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.ed11bccaa8
  label: pasture soil A horizon
  path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Ah topsoil of three mown cattle pasture sites, with the underlying
    Btg compared within site.
  selection: Will and colleagues sampled the Ah mineral topsoil and the underlying
    Btg horizon at each of three fertilized, mown cattle pasture sites in the Hainich
    region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD
    pasture soil A horizon. The Btg composites are the within-site comparators.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ed11bccaa8
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.ed11bccaa8
  locator: GOLD Pasture > A horizon/Topsoil and two previous studies.
  summary: Will and colleagues sampled the Ah mineral topsoil and the underlying Btg
    horizon at each of three fertilized, mown cattle pasture sites in the Hainich
    region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD
    pasture soil A horizon. The Btg composites are the within-site comparators.
  snapshot_sha256: 88ca7edd099a9c850795bd8f3aa2590a409f43f34eada0e1d7e7bbd007a74c51
  accessed_at: '2026-12-17T22:46:40.419254Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1128/AEM.01063-10
  locator: Materials and Methods, site and soil sampling, pp. 6752–6753.
  summary: In April and May 2008 the investigators collected five cores across a 20
    m × 20 m area at each site. They identified horizons in each core and pooled like
    horizons within a site into one composite, giving three Ah and three Btg samples
    in the selected pastures. The original survey also included three unfertilized
    cattle pastures and three fertilized meadows. Certain other sites had transitional
    horizons in place of Ah or Btg. The source identifies Ah and Btg in plots 4–6.
    Table S1 lists soil type, use and coordinates, without specifying a common depth
    cutoff.
  snapshot_sha256: 1b9de391658e55d20b44ac1047daba355304d8e96b50050b5dbf768c1210dc22
  accessed_at: '2026-12-17T22:46:40.419254Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1128/AEM.01063-10
  locator: Original Table 1 for plots 4, 5 and 6.
  summary: Table 1 gives Ah/Btg phospholipid fatty acid concentrations of 131.00/9.43,
    95.19/12.87 and 24.13/5.64 nmol per g dry soil in plots 4, 5 and 6, respectively.
    The authors used summed lipid markers to estimate microbial biomass. These values
    measure indicator lipid concentrations. Organic carbon concentrations in Ah/Btg
    at the same three pastures were 66.95/6.13, 53.41/10.26 and 14.24/4.23 g per kg
    soil, respectively (Table 1). The significance marker on organic carbon concerns
    the horizon comparison across all nine sites. The table provides no separate significance
    test or uncertainty for an individual pasture pair.
  snapshot_sha256: 2f94184e23322716cc1f604a66c7f9dd88f4671a9d42d9fb4b8a734b52378ab9
  accessed_at: '2026-12-17T22:46:40.419254Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1128/AEM.01063-10
  locator: Original Table 2, Shannon index at 3% dissimilarity.
  summary: The Shannon index of the sampled bacterial assemblage at 3% sequence dissimilarity
    was 6.30/5.57 in plot 4, 7.07/6.15 in plot 5 and 6.15/5.64 in plot 6 (Ah/Btg,
    Table 2). The index is dimensionless. For these plot pairs the original Table
    S2 gives 39,328/38,856, 53,422/40,189 and 41,239/41,027 reads, respectively. The
    site-level differences are descriptive and the index depends on the sampled community
    and sequencing coverage. These were matched horizons in three existing pasture
    profiles under the same management class. The observations cannot attribute the
    differences to grazing, fertilization, organic carbon or water content independently.
    The five cores contribute to a composite at each site. The original all-site tests
    have a broader sampling frame than the three pasture pairs.
  snapshot_sha256: 07717dc0ccca4686d4b4e943f0e506ae7ba69696672a82e9941c5cf8c74d8a3e
  accessed_at: '2026-12-17T22:46:40.419254Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hainich-pasture-a-horizon-microbial-lipids-and-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hainich-pasture-a-horizon-microbial-lipids-and-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hainich-pasture-a-horizon-microbial-lipids-and-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial lipids, organic carbon and bacterial diversity in Hainich pasture
    Ah horizons
  outcome: supported
  summary: Will and colleagues sampled the Ah mineral topsoil and the underlying Btg
    horizon at each of three fertilized, mown cattle pasture sites in the Hainich
    region of Thuringia, Germany (plots 4–6). The pasture Ah samples match the GOLD
    pasture soil A horizon. The Btg composites are the within-site comparators. In
    April and May 2008 the investigators collected five cores across a 20 m × 20 m
    area at each site. They identified horizons in each core and pooled like horizons
    within a site into one composite, giving three Ah and three Btg samples in the
    selected pastures. The original survey also included three unfertilized cattle
    pastures and three fertilized meadows. Certain other sites had transitional horizons
    in place of Ah or Btg. The source identifies Ah and Btg in plots 4–6. Table S1
    lists soil type, use and coordinates, without specifying a common depth cutoff.
    Table 1 gives Ah/Btg phospholipid fatty acid concentrations of 131.00/9.43, 95.19/12.87
    and 24.13/5.64 nmol per g dry soil in plots 4, 5 and 6, respectively. The authors
    used summed lipid markers to estimate microbial biomass. These values measure
    indicator lipid concentrations. Organic carbon concentrations in Ah/Btg at the
    same three pastures were 66.95/6.13, 53.41/10.26 and 14.24/4.23 g per kg soil,
    respectively (Table 1). The significance marker on organic carbon concerns the
    horizon comparison across all nine sites. The table provides no separate significance
    test or uncertainty for an individual pasture pair. The Shannon index of the sampled
    bacterial assemblage at 3% sequence dissimilarity was 6.30/5.57 in plot 4, 7.07/6.15
    in plot 5 and 6.15/5.64 in plot 6 (Ah/Btg, Table 2). The index is dimensionless.
    For these plot pairs the original Table S2 gives 39,328/38,856, 53,422/40,189
    and 41,239/41,027 reads, respectively. The site-level differences are descriptive
    and the index depends on the sampled community and sequencing coverage. These
    were matched horizons in three existing pasture profiles under the same management
    class. The observations cannot attribute the differences to grazing, fertilization,
    organic carbon or water content independently. The five cores contribute to a
    composite at each site. The original all-site tests have a broader sampling frame
    than the three pasture pairs.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hainich-pasture-a-horizon-microbial-lipids-and-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Hainich pasture Ah horizons held more microbial lipids and had higher bacterial
    Shannon indices than their underlying Btg samples
  description: Ah topsoil in three fertilized mown cattle pastures contained more
    microbial lipid markers and organic carbon per gram of soil than the underlying
    Btg at each site. Each paired Ah sample also had a higher estimated bacterial
    Shannon index at 3% sequence dissimilarity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the plot-specific horizon comparisons in the fertilized mown cattle
    pastures, with the separate edaphic and community endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both earlier studies and the native pasture A horizon identity.
  - Keep original plot pairs, five-core composites, seasonal timing and dry-soil mass
    units.
  - Assign Shannon diversity to the sampled bacterial community and keep the comparison
    observational.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- These were matched horizons in three existing pasture profiles under the same management
  class. The observations cannot attribute the differences to grazing, fertilization,
  organic carbon or water content independently. The five cores contribute to a composite
  at each site. The original all-site tests have a broader sampling frame than the
  three pasture pairs.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T150437Z-southland-pasture-a-horizon-pores
  relationship: follows_up
```
