# Link field nitrogen management and soil ammonia-oxidizer marker observations to the agricultural soil synthesis

- Review: 20261219T192014Z-giessen-cropland-nitrogen-and-community-markers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T19:18:54.024596Z
- Finished UTC: 2026-12-19T19:20:14.194802Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In soil from a Giessen maize field, the ammonium treatment increased the pooled bacterial ammonia-oxidizer marker signal relative to the unamended soil. An independent experiment on the topsoil linked inorganic carbon assimilation to bacterial marker-bearing DNA during ammonia oxidation. The two rice-field trials document the timing and placement of managed urea inputs. In the separate Piracicaba trial, the authors calculated fertilizer-derived nitrate using isotope measurements on distillate. Their Methods do not establish nitrate specificity for that isotope assay.

## Scope And Provenance

Three previously review-only edges in the 11-edge agricultural nitrogen synthesis: field management context, the response of ammonia-oxidizer markers to ammonium addition, and evidence for the first oxidation step in a soil community.

Selection: Audit covered all eleven links. These three had only secondary citations. Two original studies identify the relevant field or field-derived soil compartment. A third study requires an explicit transport-assay caveat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 74488b20edc52ecf00a8f414545c23813d11910a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Study-level evidence for the managed input and microbial-community links

evidence: supported. Targets: ENVO:00002259.

In soil from a Giessen maize field, the ammonium treatment increased the pooled bacterial ammonia-oxidizer marker signal relative to the unamended soil. An independent experiment on the topsoil linked inorganic carbon assimilation to bacterial marker-bearing DNA during ammonia oxidation. The two rice-field trials document the timing and placement of managed urea inputs. In the separate Piracicaba trial, the authors calculated fertilizer-derived nitrate using isotope measurements on distillate. Their Methods do not establish nitrate specificity for that isotope assay. The day-56 deep-soil bacterial amoA marker abundances were approximately 46,000 versus 26,000 copies/g dry soil. Each molecular sample pooled the three assay replicates.

## Findings

### F1: Three agricultural soil links cite only reviews despite available primaries

minor / open / confirmed; issue key: giessen-cropland-nitrogen-and-community-markers.

Three previously review-only edges in the 11-edge agricultural nitrogen synthesis: field management context, the response of ammonia-oxidizer markers to ammonium addition, and evidence for the first oxidation step in a soil community.

## Recommended Actions And Acceptance Checks

### ACT1

Add a primary management-design example and two qualified soil-community observations, qualify the Piracicaba isotope attribution, and retain review support for complete nitrification and all reported primary measurements.

- Preserve all 11 edge IDs, all 10 node IDs, three sibling graphs and all 19 previous evidence entries. Qualify the attribution statement in the Piracicaba item.
- Preserve the two depth classes, nitrate versus marker assay units and technical replication.
- Retain partial classifications for isotope-pool recovery and estimated drainage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1590/S0103-90162006000500011; Methods, pp. 486–487, Eq. 6; Table 4 | supports | Methods, pp. 486–487: the isotope measurement used a distillate of soil-solution nitrogen. The paper does not report a nitrate-specific separation or reduction before isotope analysis. The source-derived amounts are the authors’ attribution. The measured nitrate concentrations and calculated drainage loads do not independently establish the isotope composition of nitrate, gross nitrification, or groundwater delivery. |
| E2 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss, first four edges | supports | Three previously review-only edges in the 11-edge agricultural nitrogen synthesis: field management context, the response of ammonia-oxidizer markers to ammonium addition, and evidence for the first oxidation step in a soil community. |
| E3 | reviews/structured/20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers/review.yaml; Merklingsen tracer review | supports | The preceding study measured ammonium-derived label in the nitrite and nitrate pools of repacked arable soil, and retained both classifications as partial. |
| E4 | PMID:19236445; Jia and Conrad (2009), Figures 1–3 and 5, soil and sample methods, pp. 1659–1667 | supports | Jia and Conrad, Figures 1C–D and 2, Giessen cropland soil collected at 40–50 cm. At day 56, the uninhibited ammonium-sulfate and no-added-N groups had approximately 46,000 and 26,000 bacterial amoA copies/g dry soil, respectively. Bacterial marker fingerprints also changed under ammonium addition. Archaeal marker copies could increase even when net nitrate accumulation was suppressed. Three incubation replicates were pooled for each molecular sample. The marker error bars describe three technical determinations of that pool. The study did not count growing cells. Jia and Conrad, Figures 3 and 5. In a separate 0–20 cm Giessen soil comparison, bacterial amoA-bearing DNA shifted into the heavy fraction with labelled carbon dioxide during uninhibited ammonia oxidation. It remained in the light fraction in the unlabelled and inhibited comparisons. Archaeal amoA-bearing DNA peaked in light fractions. Nitrate accumulated in the uninhibited ammonium-amended surface soil. The isotope traces carbon assimilation in a marker-bearing community, not nitrogen oxidation by an individual cell. The experiments did not identify the organisms responsible for nitrite oxidation or test complete nitrification by one organism. |
| E5 | PMID:27861491; Liu et al. (2016), Experiment 2 and Figure 4, Jiangyan and Guangde field plots | supports | Liu et al., Experiment 2, Methods and Figure 4. In the 2014 flooded rice fields at Jiangyan and Guangde, four randomized blocks per site included an unfertilized comparison and two urea regimens. Both fertilized arms received 225 kg N/ha over the season. One received 40%, 30% and 30% in successive applications. The other received the entire dose once at 10 cm. This documents a management input. Timing, placement and the initial amount varied together. |

## Limits And Additional Notes

- Methods, pp. 486–487: the isotope measurement used a distillate of soil-solution nitrogen. The paper does not report a nitrate-specific separation or reduction before isotope analysis. The source-derived amounts are the authors’ attribution. The measured nitrate concentrations and calculated drainage loads do not independently establish the isotope composition of nitrate, gross nitrification, or groundwater delivery.
- Molecular assays used pooled soil from three incubation replicates. Technical variation cannot estimate between-incubation variability or field replication.
- The 40–50 cm marker assay and 0–20 cm carbon isotope experiment used different soil layers. The isotope follows carbon assimilation rather than nitrogen through two oxidation steps.
- The crop field management study documents assignments. Its two fertilization regimes varied the application time, initial dose and placement together.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T192014Z-giessen-cropland-nitrogen-and-community-markers
kind: record
repository: CultureBotAI/HabitatMech
title: Link field nitrogen management and soil ammonia-oxidizer marker observations
  to the agricultural soil synthesis
started_at: '2026-12-19T19:18:54.024596Z'
finished_at: '2026-12-19T19:20:14.194802Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I reread both originals, the individual soil measurements and
    Figure 1. A second reader separately assessed the Jia and Conrad comparisons and
    assay units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In soil from a Giessen maize field, the ammonium treatment increased the
  pooled bacterial ammonia-oxidizer marker signal relative to the unamended soil.
  An independent experiment on the topsoil linked inorganic carbon assimilation to
  bacterial marker-bearing DNA during ammonia oxidation. The two rice-field trials
  document the timing and placement of managed urea inputs. In the separate Piracicaba
  trial, the authors calculated fertilizer-derived nitrate using isotope measurements
  on distillate. Their Methods do not establish nitrate specificity for that isotope
  assay.
source:
  git_revision: 74488b20edc52ecf00a8f414545c23813d11910a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: d4fb6f5026aef1e456667a2fbd699b26ba0ed1eb0b1c148990cc48396ff2b66d
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers/review.yaml
    sha256: ec0de4c4315539a51785fabf80c5f3079e0933bf26633803e86966dcbebf5777
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: 'Three previously review-only edges in the 11-edge agricultural nitrogen
    synthesis: field management context, the response of ammonia-oxidizer markers
    to ammonium addition, and evidence for the first oxidation step in a soil community.'
  selection: Audit covered all eleven links. These three had only secondary citations.
    Two original studies identify the relevant field or field-derived soil compartment.
    A third study requires an explicit transport-assay caveat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1590/S0103-90162006000500011
  locator: Methods, pp. 486–487, Eq. 6; Table 4
  summary: 'Methods, pp. 486–487: the isotope measurement used a distillate of soil-solution
    nitrogen. The paper does not report a nitrate-specific separation or reduction
    before isotope analysis. The source-derived amounts are the authors’ attribution.
    The measured nitrate concentrations and calculated drainage loads do not independently
    establish the isotope composition of nitrate, gross nitrification, or groundwater
    delivery.'
  snapshot_sha256: d8d0fe9fcbe5cc312a1bd73eefcc28e1742ab4f988c33943a050712ebba889a7
  accessed_at: '2026-12-19T19:20:14.194802Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss, first four edges
  summary: 'Three previously review-only edges in the 11-edge agricultural nitrogen
    synthesis: field management context, the response of ammonia-oxidizer markers
    to ammonium addition, and evidence for the first oxidation step in a soil community.'
  snapshot_sha256: 04638d383e1466de46be6b925d4a80da484d97c62f82daedcb3b1ea6f1e009a3
  accessed_at: '2026-12-19T19:20:14.194802Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers/review.yaml
  locator: Merklingsen tracer review
  summary: The preceding study measured ammonium-derived label in the nitrite and
    nitrate pools of repacked arable soil, and retained both classifications as partial.
  snapshot_sha256: ec0de4c4315539a51785fabf80c5f3079e0933bf26633803e86966dcbebf5777
  accessed_at: '2026-12-19T19:20:14.194802Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:19236445
  locator: Jia and Conrad (2009), Figures 1–3 and 5, soil and sample methods, pp.
    1659–1667
  summary: Jia and Conrad, Figures 1C–D and 2, Giessen cropland soil collected at
    40–50 cm. At day 56, the uninhibited ammonium-sulfate and no-added-N groups had
    approximately 46,000 and 26,000 bacterial amoA copies/g dry soil, respectively.
    Bacterial marker fingerprints also changed under ammonium addition. Archaeal marker
    copies could increase even when net nitrate accumulation was suppressed. Three
    incubation replicates were pooled for each molecular sample. The marker error
    bars describe three technical determinations of that pool. The study did not count
    growing cells. Jia and Conrad, Figures 3 and 5. In a separate 0–20 cm Giessen
    soil comparison, bacterial amoA-bearing DNA shifted into the heavy fraction with
    labelled carbon dioxide during uninhibited ammonia oxidation. It remained in the
    light fraction in the unlabelled and inhibited comparisons. Archaeal amoA-bearing
    DNA peaked in light fractions. Nitrate accumulated in the uninhibited ammonium-amended
    surface soil. The isotope traces carbon assimilation in a marker-bearing community,
    not nitrogen oxidation by an individual cell. The experiments did not identify
    the organisms responsible for nitrite oxidation or test complete nitrification
    by one organism.
  snapshot_sha256: 79628c0ce084873adba0c7125c89b20c3c96b52d9680930df782e98688135a58
  accessed_at: '2026-12-19T19:20:14.194802Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:27861491
  locator: Liu et al. (2016), Experiment 2 and Figure 4, Jiangyan and Guangde field
    plots
  summary: Liu et al., Experiment 2, Methods and Figure 4. In the 2014 flooded rice
    fields at Jiangyan and Guangde, four randomized blocks per site included an unfertilized
    comparison and two urea regimens. Both fertilized arms received 225 kg N/ha over
    the season. One received 40%, 30% and 30% in successive applications. The other
    received the entire dose once at 10 cm. This documents a management input. Timing,
    placement and the initial amount varied together.
  snapshot_sha256: 5a0f4c5c1db4a5b374314beb02bdf31ed94da5f5d519057d2359a3c28baeb2c4
  accessed_at: '2026-12-19T19:20:14.194802Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/giessen-cropland-nitrogen-and-community-markers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/giessen-cropland-nitrogen-and-community-markers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/giessen-cropland-nitrogen-and-community-markers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Study-level evidence for the managed input and microbial-community links
  outcome: supported
  summary: In soil from a Giessen maize field, the ammonium treatment increased the
    pooled bacterial ammonia-oxidizer marker signal relative to the unamended soil.
    An independent experiment on the topsoil linked inorganic carbon assimilation
    to bacterial marker-bearing DNA during ammonia oxidation. The two rice-field trials
    document the timing and placement of managed urea inputs. In the separate Piracicaba
    trial, the authors calculated fertilizer-derived nitrate using isotope measurements
    on distillate. Their Methods do not establish nitrate specificity for that isotope
    assay. The day-56 deep-soil bacterial amoA marker abundances were approximately
    46,000 versus 26,000 copies/g dry soil. Each molecular sample pooled the three
    assay replicates.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: giessen-cropland-nitrogen-and-community-markers
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Three agricultural soil links cite only reviews despite available primaries
  description: 'Three previously review-only edges in the 11-edge agricultural nitrogen
    synthesis: field management context, the response of ammonia-oxidizer markers
    to ammonium addition, and evidence for the first oxidation step in a soil community.'
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add a primary management-design example and two qualified soil-community
    observations, qualify the Piracicaba isotope attribution, and retain review support
    for complete nitrification and all reported primary measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all 11 edge IDs, all 10 node IDs, three sibling graphs and all 19 previous
    evidence entries. Qualify the attribution statement in the Piracicaba item.
  - Preserve the two depth classes, nitrate versus marker assay units and technical
    replication.
  - Retain partial classifications for isotope-pool recovery and estimated drainage.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- 'Methods, pp. 486–487: the isotope measurement used a distillate of soil-solution
  nitrogen. The paper does not report a nitrate-specific separation or reduction before
  isotope analysis. The source-derived amounts are the authors’ attribution. The measured
  nitrate concentrations and calculated drainage loads do not independently establish
  the isotope composition of nitrate, gross nitrification, or groundwater delivery.'
- Molecular assays used pooled soil from three incubation replicates. Technical variation
  cannot estimate between-incubation variability or field replication.
- The 40–50 cm marker assay and 0–20 cm carbon isotope experiment used different soil
  layers. The isotope follows carbon assimilation rather than nitrogen through two
  oxidation steps.
- The crop field management study documents assignments. Its two fertilization regimes
  varied the application time, initial dose and placement together.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers
  relationship: follows_up
```
