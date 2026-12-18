# Review A-horizon carbon concentration, calculated stocks and exchangeable aluminium after liming Allegheny hardwood stands

- Review: 20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T10:01:22.081085Z
- Finished UTC: 2026-12-18T10:09:11.612709Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Limed plots had more dry A-horizon soil and a larger calculated carbon stock per unit of ground area. Carbon concentration had no significant treatment difference. Exchangeable aluminium concentration was lower in the limed plots.

## Scope And Provenance

Resolve the mass- and area-based responses in genetic A horizons sampled 31 years after field liming.

Selection: Four northern hardwood stands on the Allegheny Plateau each contributed four limed and four unlimed plots. Limestone was applied in autumn 1985 and all stands were thinned that winter. In 2016 six 100 cm² frames per plot supplied one composite per genetic horizon. Sampling of the A horizon stopped at the first E or B horizon. All 32 plots had A-horizon material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ef114759f14912e631888af38271efca335df611.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Genetic A-horizon mass, carbon and aluminium in long-term limed and unlimed hardwood plots

graph: concern. Targets: habitatmech:GOLD.673a4b9b7b.

Table 1 gives mean dry A-horizon soil mass of 96.3 ± 18.6 g per 100 cm² in unlimed plots and 182.1 ± 35.5 in limed plots (least-squares means ± SE, P = 0.016). Each of four forest stands supplied four plots per treatment. The genetic-horizon comparison was made in 2016, 31 years after treatment. A-horizon carbon concentrations were 11.9 ± 1.6% in unlimed plots and 10.5 ± 1.6% in limed plots in 2016 (Table 1, least-squares means ± SE, P = 0.242). These concentrations describe carbon per unit of soil mass. Table 2 gives calculated total carbon stocks of 759.8 ± 110.2 g C/m² in unlimed plots and 1,741.8 ± 246.1 g C/m² in limed plots (least-squares means ± SE, P &lt; 0.001). The investigators multiplied measured concentrations by the corresponding sampled horizon mass per area. The 2016 comparison covers the full genetic A horizon, which was thicker on limed plots. Exchangeable aluminium concentration was 1.42 ± 0.34 cmol of charge/kg in unlimed A horizons and 0.03 ± 0.01 in limed A horizons (Table 1, least-squares means ± SE, P &lt; 0.001). The corresponding area-based estimates were 0.86 ± 0.27 and 0.05 ± 0.02 g Al/m² (Table 2, P &lt; 0.001).

## Findings

### F1: A-horizon mass and carbon stock respond to liming while concentration has no detected treatment response

minor / open / confirmed; issue key: allegheny-hardwood-a-horizon-liming-carbon-and-aluminium.

Limed plots had more dry A-horizon soil and a larger calculated carbon stock per unit of ground area. Carbon concentration had no significant treatment difference. Exchangeable aluminium concentration was lower in the limed plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured soil mass, carbon concentration and exchangeable aluminium contrasts and the calculated per-area carbon stock to the existing field study.

- Verify dry soil mass per 100 cm², percent carbon and grams carbon per square metre with their separate tests.
- Preserve the plot as the sampling replicate and identify the only genetic-horizon visit.
- Preserve all four original liming edges and the three other studies on this record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1139/cjfr-2021-0246; Long et al. pp. 540–542, field design and genetic-horizon sampling | supports | Four northern hardwood stands on the Allegheny Plateau each contributed four limed and four unlimed plots. Limestone was applied in autumn 1985 and all stands were thinned that winter. In 2016 six 100 cm² frames per plot supplied one composite per genetic horizon. Sampling of the A horizon stopped at the first E or B horizon. All 32 plots had A-horizon material. |
| E2 | https://doi.org/10.1139/cjfr-2021-0246; Published Table 1, A columns, whole-horizon mass, carbon and exchangeable aluminium | supports | Table 1 gives mean dry A-horizon soil mass of 96.3 ± 18.6 g per 100 cm² in unlimed plots and 182.1 ± 35.5 in limed plots (least-squares means ± SE, P = 0.016). Each of four forest stands supplied four plots per treatment. The genetic-horizon comparison was made in 2016, 31 years after treatment. A-horizon carbon concentrations were 11.9 ± 1.6% in unlimed plots and 10.5 ± 1.6% in limed plots in 2016 (Table 1, least-squares means ± SE, P = 0.242). These concentrations describe carbon per unit of soil mass. Exchangeable aluminium concentration was 1.42 ± 0.34 cmol of charge/kg in unlimed A horizons and 0.03 ± 0.01 in limed A horizons (Table 1, least-squares means ± SE, P &lt; 0.001). The corresponding area-based estimates were 0.86 ± 0.27 and 0.05 ± 0.02 g Al/m² (Table 2, P &lt; 0.001). |
| E3 | https://doi.org/10.1139/cjfr-2021-0246; Published Table 2, A columns, calculated elemental stocks in 32 samples | supports | Table 2 gives calculated total carbon stocks of 759.8 ± 110.2 g C/m² in unlimed plots and 1,741.8 ± 246.1 g C/m² in limed plots (least-squares means ± SE, P &lt; 0.001). The investigators multiplied measured concentrations by the corresponding sampled horizon mass per area. The 2016 comparison covers the full genetic A horizon, which was thicker on limed plots. |

## Limits And Additional Notes

- The 1985 treatment comparison had a shared thinning history and supplies one quantitative genetic A-horizon visit in 2016.
- The repeated fixed-depth profile series has a different sampling design. The per-area elemental stocks were calculated.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium
kind: record
repository: CultureBotAI/HabitatMech
title: Review A-horizon carbon concentration, calculated stocks and exchangeable aluminium
  after liming Allegheny hardwood stands
started_at: '2026-12-18T10:01:22.081085Z'
finished_at: '2026-12-18T10:09:11.612709Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the sampling frame, horizon
    boundary, original Table 1 and Table 2 cells, least-squares standard errors and
    treatment tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Limed plots had more dry A-horizon soil and a larger calculated carbon stock
  per unit of ground area. Carbon concentration had no significant treatment difference.
  Exchangeable aluminium concentration was lower in the limed plots.
source:
  git_revision: ef114759f14912e631888af38271efca335df611
  state: git_commit
  inputs:
  - path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    sha256: ce301461b598c7f0034d8ad51cc8ff7570cdbbb2c71cc77a19bb31721cdcae26
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: b3cef6aa5a1ca38e0f01dc8a9cc371e7711b40fd4d9dd9295558efad3936b85f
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T051813Z-steigerwald-ah-residual-headspace-chloromethane/review.yaml
    sha256: 741a59df7054c69ba396ba7b60c37b3ae543a15e87a31f4d4b0c7ffc306f18f0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Resolve the mass- and area-based responses in genetic A horizons sampled
    31 years after field liming.
  selection: Four northern hardwood stands on the Allegheny Plateau each contributed
    four limed and four unlimed plots. Limestone was applied in autumn 1985 and all
    stands were thinned that winter. In 2016 six 100 cm² frames per plot supplied
    one composite per genetic horizon. Sampling of the A horizon stopped at the first
    E or B horizon. All 32 plots had A-horizon material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1139/cjfr-2021-0246
  locator: Long et al. pp. 540–542, field design and genetic-horizon sampling
  summary: Four northern hardwood stands on the Allegheny Plateau each contributed
    four limed and four unlimed plots. Limestone was applied in autumn 1985 and all
    stands were thinned that winter. In 2016 six 100 cm² frames per plot supplied
    one composite per genetic horizon. Sampling of the A horizon stopped at the first
    E or B horizon. All 32 plots had A-horizon material.
  snapshot_sha256: e7182ce99550fe05e8d7793c3773cd833074647516fa89dc51ebfe46a2c6a821
  accessed_at: '2026-12-18T10:09:11.612709Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1139/cjfr-2021-0246
  locator: Published Table 1, A columns, whole-horizon mass, carbon and exchangeable
    aluminium
  summary: Table 1 gives mean dry A-horizon soil mass of 96.3 ± 18.6 g per 100 cm²
    in unlimed plots and 182.1 ± 35.5 in limed plots (least-squares means ± SE, P
    = 0.016). Each of four forest stands supplied four plots per treatment. The genetic-horizon
    comparison was made in 2016, 31 years after treatment. A-horizon carbon concentrations
    were 11.9 ± 1.6% in unlimed plots and 10.5 ± 1.6% in limed plots in 2016 (Table
    1, least-squares means ± SE, P = 0.242). These concentrations describe carbon
    per unit of soil mass. Exchangeable aluminium concentration was 1.42 ± 0.34 cmol
    of charge/kg in unlimed A horizons and 0.03 ± 0.01 in limed A horizons (Table
    1, least-squares means ± SE, P < 0.001). The corresponding area-based estimates
    were 0.86 ± 0.27 and 0.05 ± 0.02 g Al/m² (Table 2, P < 0.001).
  snapshot_sha256: e4ecfe4f814f3c1022face721a30f3edec606b4f7046edc0ed14a7633cd42158
  accessed_at: '2026-12-18T10:09:11.612709Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1139/cjfr-2021-0246
  locator: Published Table 2, A columns, calculated elemental stocks in 32 samples
  summary: Table 2 gives calculated total carbon stocks of 759.8 ± 110.2 g C/m² in
    unlimed plots and 1,741.8 ± 246.1 g C/m² in limed plots (least-squares means ±
    SE, P < 0.001). The investigators multiplied measured concentrations by the corresponding
    sampled horizon mass per area. The 2016 comparison covers the full genetic A horizon,
    which was thicker on limed plots.
  snapshot_sha256: 1965707602100692b88bcaa27465f75a913ff01fb8e69636a18ad59077f8fc57
  accessed_at: '2026-12-18T10:09:11.612709Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Genetic A-horizon mass, carbon and aluminium in long-term limed and unlimed
    hardwood plots
  outcome: concern
  summary: Table 1 gives mean dry A-horizon soil mass of 96.3 ± 18.6 g per 100 cm²
    in unlimed plots and 182.1 ± 35.5 in limed plots (least-squares means ± SE, P
    = 0.016). Each of four forest stands supplied four plots per treatment. The genetic-horizon
    comparison was made in 2016, 31 years after treatment. A-horizon carbon concentrations
    were 11.9 ± 1.6% in unlimed plots and 10.5 ± 1.6% in limed plots in 2016 (Table
    1, least-squares means ± SE, P = 0.242). These concentrations describe carbon
    per unit of soil mass. Table 2 gives calculated total carbon stocks of 759.8 ±
    110.2 g C/m² in unlimed plots and 1,741.8 ± 246.1 g C/m² in limed plots (least-squares
    means ± SE, P < 0.001). The investigators multiplied measured concentrations by
    the corresponding sampled horizon mass per area. The 2016 comparison covers the
    full genetic A horizon, which was thicker on limed plots. Exchangeable aluminium
    concentration was 1.42 ± 0.34 cmol of charge/kg in unlimed A horizons and 0.03
    ± 0.01 in limed A horizons (Table 1, least-squares means ± SE, P < 0.001). The
    corresponding area-based estimates were 0.86 ± 0.27 and 0.05 ± 0.02 g Al/m² (Table
    2, P < 0.001).
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: allegheny-hardwood-a-horizon-liming-carbon-and-aluminium
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A-horizon mass and carbon stock respond to liming while concentration has
    no detected treatment response
  description: Limed plots had more dry A-horizon soil and a larger calculated carbon
    stock per unit of ground area. Carbon concentration had no significant treatment
    difference. Exchangeable aluminium concentration was lower in the limed plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured soil mass, carbon concentration and exchangeable aluminium
    contrasts and the calculated per-area carbon stock to the existing field study.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify dry soil mass per 100 cm², percent carbon and grams carbon per square metre
    with their separate tests.
  - Preserve the plot as the sampling replicate and identify the only genetic-horizon
    visit.
  - Preserve all four original liming edges and the three other studies on this record.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The 1985 treatment comparison had a shared thinning history and supplies one quantitative
  genetic A-horizon visit in 2016.
- The repeated fixed-depth profile series has a different sampling design. The per-area
  elemental stocks were calculated.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T051813Z-steigerwald-ah-residual-headspace-chloromethane
  relationship: Preserves the preceding Steigerwald Ah headspace correction while
    extending the independently sampled Allegheny hardwood A-horizon field study.
```
