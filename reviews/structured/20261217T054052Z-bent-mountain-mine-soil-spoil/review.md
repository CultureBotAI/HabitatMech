# Source rock and soil chemistry and texture ten years after reclamation at Bent Mountain

- Review: 20261217T054052Z-bent-mountain-mine-soil-spoil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:35:57.114336Z
- Finished UTC: 2026-12-17T05:40:52.135931Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ten years after plot construction at Bent Mountain, soil made with gray sandstone had higher pH and less Mehlich III-extractable phosphorus than soil made with brown sandstone. Shale plots had a larger clay-sized fraction than brown sandstone plots.

## Scope And Provenance

Chemical and textural responses in reconstructed surface-mine soils in the 2007 test plots at Bent Mountain, Pike County, Kentucky.

Selection: The sampled soil formed in reclaimed mine overburden placed directly within an open surface coal mine. The experimental plots supply an independent field example of the native soil and disturbed regolith definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f102fc89af546709874b8f6bebbb146fc3c5a79f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |

## Scientific And Domain Assessments

### Soil chemistry and particle size after reconstruction with contrasting spoil materials

evidence: supported. Targets: habitatmech:GOLD.6dcf5c1705.

In February 2007 researchers built twelve 0.2-ha test plots at Bent Mountain surface coal mine in Pike County, Kentucky. Three plots each were constructed from brown sandstone, gray sandstone, shale or mixed mine spoil using the same low-compaction placement procedure. The plots received the same mixed tree planting and no fertilizer. In summer 2017, soil from brown sandstone plots had a mean pH of 4.93 ± 0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH was measured in a 1:1 soil-water paste. Table 1 reports means ± SE across the sampled depths. The two means have different Tukey groups at P &lt; 0.05. Soil in the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable phosphorus, compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE). The two groups differ in Table 1 at P &lt; 0.05. The endpoint is the concentration recovered by this extraction in the sampled soil. Clay-sized particles represented 16.9 ± 0.60% of the measured soil particle-size distribution in shale plots and 5.37 ± 0.44% in brown sandstone plots (means ± SE, different Tukey groups at P &lt; 0.05). Texture was determined by the micropipette method. This 2017 contrast describes particle size at sampling.

## Findings

### F1: Field reconstruction with different spoil materials produced contrasting mine soils

minor / open / confirmed; issue key: bent-mountain-mine-soil-spoil.

In February 2007 researchers built twelve 0.2-ha test plots at Bent Mountain surface coal mine in Pike County, Kentucky. Three plots each were constructed from brown sandstone, gray sandstone, shale or mixed mine spoil using the same low-compaction placement procedure. The plots received the same mixed tree planting and no fertilizer. In summer 2017, soil from brown sandstone plots had a mean pH of 4.93 ± 0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH was measured in a 1:1 soil-water paste. Table 1 reports means ± SE across the sampled depths. The two means have different Tukey groups at P &lt; 0.05. Soil in the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable phosphorus, compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE). The two groups differ in Table 1 at P &lt; 0.05. The endpoint is the concentration recovered by this extraction in the sampled soil. Clay-sized particles represented 16.9 ± 0.60% of the measured soil particle-size distribution in shale plots and 5.37 ± 0.44% in brown sandstone plots (means ± SE, different Tukey groups at P &lt; 0.05). Texture was determined by the micropipette method. This 2017 contrast describes particle size at sampling.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched 2017 spoil-treatment comparisons for reconstructed soil pH, extractable phosphorus and clay fraction at Bent Mountain.

- Verify the in-mine placement and preserve both prior graphs and all GOLD material declarations.
- Check Table 1 means, SE and grouping letters, the two sampled depth ranges, and the independent field plots.
- Regenerate the single owner, verify graph and record schemas, and inspect native histories and strict reference results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; Native identity and source attestation | supports | The sampled soil formed in reclaimed mine overburden placed directly within an open surface coal mine. The experimental plots supply an independent field example of the native soil and disturbed regolith definition. |
| E2 | https://doi.org/10.3390/f9120780; Methods §2, February 2007 construction and summer 2017 sampling | supports | In February 2007 researchers built twelve 0.2-ha test plots at Bent Mountain surface coal mine in Pike County, Kentucky. Three plots each were constructed from brown sandstone, gray sandstone, shale or mixed mine spoil using the same low-compaction placement procedure. The plots received the same mixed tree planting and no fertilizer. |
| E3 | https://doi.org/10.3390/f9120780; Table 1, p. 6, pH means and grouping letters; Methods §2 | supports | In summer 2017, soil from brown sandstone plots had a mean pH of 4.93 ± 0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH was measured in a 1:1 soil-water paste. Table 1 reports means ± SE across the sampled depths. The two means have different Tukey groups at P &lt; 0.05. |
| E4 | https://doi.org/10.3390/f9120780; Table 1, p. 6, Mehlich III-extractable P; laboratory and statistical methods in §2 | supports | Soil in the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable phosphorus, compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE). The two groups differ in Table 1 at P &lt; 0.05. The endpoint is the concentration recovered by this extraction in the sampled soil. |
| E5 | https://doi.org/10.3390/f9120780; Table 1, p. 6, clay fraction after ten years; micropipette measurements in §2 | supports | Clay-sized particles represented 16.9 ± 0.60% of the measured soil particle-size distribution in shale plots and 5.37 ± 0.44% in brown sandstone plots (means ± SE, different Tukey groups at P &lt; 0.05). Texture was determined by the micropipette method. This 2017 contrast describes particle size at sampling. |

## Limits And Additional Notes

- One mine supplied all twelve constructed treatment plots. The study describes three physical plot replicates per material and does not specify random assignment of spoil materials to plot locations. The earlier experiment at the same mine established in 2005 had a different number and size of plots.
- In 2017 five subsamples per depth and plot were composited into one sample for each of the 0–10 and 10–50 cm intervals. The authors pooled depths in Table 1 after finding no significant depth or depth-by-material term. Depths and composited subsamples do not supply independent field treatment replicates.
- The pH and extractable phosphorus were measured independently. Higher extractable phosphorus does not directly establish a pH-mediated reaction rate, plant uptake, porewater concentration or phosphorus export. The texture comparison is a fraction of the analyzed particle-size distribution. It supplies neither an inventory of whole-spoil clasts nor a direct estimate of a weathering rate.
- No time slope was reconstructed from the 2008 results because those samples used 0–10 and 40–50 cm, with a different compositing scheme. The 2018 canopy photography and short surface-temperature series address other compartments or a different set of observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T054052Z-bent-mountain-mine-soil-spoil
kind: record
repository: CultureBotAI/HabitatMech
title: Source rock and soil chemistry and texture ten years after reclamation at Bent
  Mountain
started_at: '2026-12-17T05:35:57.114336Z'
finished_at: '2026-12-17T05:40:52.135931Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the published PDF and Table 1, the constructed plots,
    sampled depths, chemical extraction basis and treatment units. A second curator
    checked the sampling and both sandstone pH and extractable phosphorus contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ten years after plot construction at Bent Mountain, soil made with gray sandstone
  had higher pH and less Mehlich III-extractable phosphorus than soil made with brown
  sandstone. Shale plots had a larger clay-sized fraction than brown sandstone plots.
source:
  git_revision: f102fc89af546709874b8f6bebbb146fc3c5a79f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: 05dffadb0e4b7a5ffb82ac6d9a627ec5516c3447729c084b361677230a60ba2b
    role: target
  - path: reviews/structured/20261216T025029Z-cuyahoga-surface-mine-ripping/review.yaml
    sha256: 31c58112b192034e3e36153d28eaa65b5c3de0da03e50318a2e7ff08cbd3f9fe
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  label: surface mine soil
  path: data/habitats/terrestrial/surface_mine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
scope:
  description: Chemical and textural responses in reconstructed surface-mine soils
    in the 2007 test plots at Bent Mountain, Pike County, Kentucky.
  selection: The sampled soil formed in reclaimed mine overburden placed directly
    within an open surface coal mine. The experimental plots supply an independent
    field example of the native soil and disturbed regolith definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: Native identity and source attestation
  summary: The sampled soil formed in reclaimed mine overburden placed directly within
    an open surface coal mine. The experimental plots supply an independent field
    example of the native soil and disturbed regolith definition.
  snapshot_sha256: 05dffadb0e4b7a5ffb82ac6d9a627ec5516c3447729c084b361677230a60ba2b
  accessed_at: '2026-12-17T05:40:52.135931Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/f9120780
  locator: Methods §2, February 2007 construction and summer 2017 sampling
  summary: In February 2007 researchers built twelve 0.2-ha test plots at Bent Mountain
    surface coal mine in Pike County, Kentucky. Three plots each were constructed
    from brown sandstone, gray sandstone, shale or mixed mine spoil using the same
    low-compaction placement procedure. The plots received the same mixed tree planting
    and no fertilizer.
  snapshot_sha256: 539408b95f59a53449f0b127bb8295cbcde2aa302c3e74772a9684944dccb701
  accessed_at: '2026-12-17T05:40:52.135931Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f9120780
  locator: Table 1, p. 6, pH means and grouping letters; Methods §2
  summary: In summer 2017, soil from brown sandstone plots had a mean pH of 4.93 ±
    0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH was measured
    in a 1:1 soil-water paste. Table 1 reports means ± SE across the sampled depths.
    The two means have different Tukey groups at P < 0.05.
  snapshot_sha256: 539408b95f59a53449f0b127bb8295cbcde2aa302c3e74772a9684944dccb701
  accessed_at: '2026-12-17T05:40:52.135931Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/f9120780
  locator: Table 1, p. 6, Mehlich III-extractable P; laboratory and statistical methods
    in §2
  summary: Soil in the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable
    phosphorus, compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE).
    The two groups differ in Table 1 at P < 0.05. The endpoint is the concentration
    recovered by this extraction in the sampled soil.
  snapshot_sha256: 539408b95f59a53449f0b127bb8295cbcde2aa302c3e74772a9684944dccb701
  accessed_at: '2026-12-17T05:40:52.135931Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/f9120780
  locator: Table 1, p. 6, clay fraction after ten years; micropipette measurements
    in §2
  summary: Clay-sized particles represented 16.9 ± 0.60% of the measured soil particle-size
    distribution in shale plots and 5.37 ± 0.44% in brown sandstone plots (means ±
    SE, different Tukey groups at P < 0.05). Texture was determined by the micropipette
    method. This 2017 contrast describes particle size at sampling.
  snapshot_sha256: 539408b95f59a53449f0b127bb8295cbcde2aa302c3e74772a9684944dccb701
  accessed_at: '2026-12-17T05:40:52.135931Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bent-mountain-mine-soil-spoil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bent-mountain-mine-soil-spoil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bent-mountain-mine-soil-spoil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil chemistry and particle size after reconstruction with contrasting spoil
    materials
  outcome: supported
  summary: In February 2007 researchers built twelve 0.2-ha test plots at Bent Mountain
    surface coal mine in Pike County, Kentucky. Three plots each were constructed
    from brown sandstone, gray sandstone, shale or mixed mine spoil using the same
    low-compaction placement procedure. The plots received the same mixed tree planting
    and no fertilizer. In summer 2017, soil from brown sandstone plots had a mean
    pH of 4.93 ± 0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH
    was measured in a 1:1 soil-water paste. Table 1 reports means ± SE across the
    sampled depths. The two means have different Tukey groups at P < 0.05. Soil in
    the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable phosphorus,
    compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE). The two
    groups differ in Table 1 at P < 0.05. The endpoint is the concentration recovered
    by this extraction in the sampled soil. Clay-sized particles represented 16.9
    ± 0.60% of the measured soil particle-size distribution in shale plots and 5.37
    ± 0.44% in brown sandstone plots (means ± SE, different Tukey groups at P < 0.05).
    Texture was determined by the micropipette method. This 2017 contrast describes
    particle size at sampling.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bent-mountain-mine-soil-spoil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field reconstruction with different spoil materials produced contrasting
    mine soils
  description: In February 2007 researchers built twelve 0.2-ha test plots at Bent
    Mountain surface coal mine in Pike County, Kentucky. Three plots each were constructed
    from brown sandstone, gray sandstone, shale or mixed mine spoil using the same
    low-compaction placement procedure. The plots received the same mixed tree planting
    and no fertilizer. In summer 2017, soil from brown sandstone plots had a mean
    pH of 4.93 ± 0.19, compared with 8.33 ± 0.09 for gray sandstone plots. Soil pH
    was measured in a 1:1 soil-water paste. Table 1 reports means ± SE across the
    sampled depths. The two means have different Tukey groups at P < 0.05. Soil in
    the brown sandstone plots had 6.42 ± 0.60 mg/kg of Mehlich III-extractable phosphorus,
    compared with 0.90 ± 0.10 mg/kg in gray sandstone plots (means ± SE). The two
    groups differ in Table 1 at P < 0.05. The endpoint is the concentration recovered
    by this extraction in the sampled soil. Clay-sized particles represented 16.9
    ± 0.60% of the measured soil particle-size distribution in shale plots and 5.37
    ± 0.44% in brown sandstone plots (means ± SE, different Tukey groups at P < 0.05).
    Texture was determined by the micropipette method. This 2017 contrast describes
    particle size at sampling.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched 2017 spoil-treatment comparisons for reconstructed
    soil pH, extractable phosphorus and clay fraction at Bent Mountain.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the in-mine placement and preserve both prior graphs and all GOLD material
    declarations.
  - Check Table 1 means, SE and grouping letters, the two sampled depth ranges, and
    the independent field plots.
  - Regenerate the single owner, verify graph and record schemas, and inspect native
    histories and strict reference results.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
limitations:
- One mine supplied all twelve constructed treatment plots. The study describes three
  physical plot replicates per material and does not specify random assignment of
  spoil materials to plot locations. The earlier experiment at the same mine established
  in 2005 had a different number and size of plots.
- In 2017 five subsamples per depth and plot were composited into one sample for each
  of the 0–10 and 10–50 cm intervals. The authors pooled depths in Table 1 after finding
  no significant depth or depth-by-material term. Depths and composited subsamples
  do not supply independent field treatment replicates.
- The pH and extractable phosphorus were measured independently. Higher extractable
  phosphorus does not directly establish a pH-mediated reaction rate, plant uptake,
  porewater concentration or phosphorus export. The texture comparison is a fraction
  of the analyzed particle-size distribution. It supplies neither an inventory of
  whole-spoil clasts nor a direct estimate of a weathering rate.
- No time slope was reconstructed from the 2008 results because those samples used
  0–10 and 40–50 cm, with a different compositing scheme. The 2018 canopy photography
  and short surface-temperature series address other compartments or a different set
  of observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T025029Z-cuyahoga-surface-mine-ripping
  relationship: Earlier graphs concern a biochar treatment and shallow soil density
    after ripping at Snowville Quarry. The Bent Mountain study evaluates the effects
    of the material used to construct the soil on its pH, extractable P and size fractions.
```
