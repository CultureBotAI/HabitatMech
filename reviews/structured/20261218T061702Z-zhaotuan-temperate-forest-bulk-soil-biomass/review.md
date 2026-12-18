# Review the operational soil biomass carbon concentration in the Zhaotuan canopy-gap study

- Review: 20261218T061702Z-zhaotuan-temperate-forest-bulk-soil-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:15:07.054748Z
- Finished UTC: 2026-12-18T06:17:02.809622Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In August 2017 the three large-gap stations, in order of increasing distance, were approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil, versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil biomass C across gap sizes (P &lt; 0.05). In October the same station order gave approximately 930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy. Each set is read from the plotted points against its own month’s control.

## Scope And Provenance

Fei and Guan established 4, 8 and 12 m radius canopy gaps in May 2016 at Zhaotuan Forest Farm in warm-temperate Xuzhou. They felled trees and removed surrounding plant debris in a 46-year-old planted Platycladus orientalis stand. Three gaps represented each radius and three plots represented the closed canopy. Plots and gaps were separated by at least 100 m. The large-gap comparison uses stations 12, 24 and 36 m north of each gap centre, spanning the boundary and two positions outside it. At each station five 0–20 cm soil samples were mixed after the surface litter was removed. Fine roots and soil within 2 mm of them were separated before the remaining bulk soil was assayed. Stations from a single gap share its field treatment.

Selection: The source path Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest &gt; Bulk soil includes the measured bulk soil from this warm-temperate planted forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a65cf37be40b0322d3034a6d4f0dc3f60ae25c7b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.452b64e218 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml | generated | temperate forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |

## Scientific And Domain Assessments

### Bulk-soil microbial biomass C in large-gap stations and matching monthly controls

graph: concern. Targets: habitatmech:GOLD.452b64e218.

Microbial biomass C concentration was estimated from the difference in extractable organic C between fumigated and unfumigated bulk soil, divided by the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per kg soil. This conversion estimates a carbon pool in the sampled community. In August 2017 the three large-gap stations, in order of increasing distance, were approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil, versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil biomass C across gap sizes (P &lt; 0.05). In October the same station order gave approximately 930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy. Each set is read from the plotted points against its own month’s control. The December 12 proposal and December 13 applied review modeled the operational biomass-carbon pool as CHEMICAL and resolved the prior STATE classification. Figure 7a instead expresses a concentration, with biomass carbon in the numerator and kg of sampled soil in the denominator. The new node explicitly represents that estimated property.

## Findings

### F1: The graph classifies a biomass concentration as a chemical and leaves the values and seasonal contrast unspecified

minor / open / confirmed; issue key: zhaotuan-temperate-forest-bulk-soil-biomass.

Microbial biomass C concentration was estimated from the difference in extractable organic C between fumigated and unfumigated bulk soil, divided by the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per kg soil. This conversion estimates a carbon pool in the sampled community. The authors report one-way ANOVA and least-significant-difference comparisons. They provide no October bulk-soil biomass C test or station-specific P value for these selected points. The October significance statement on p. 9 concerns root-adhering soil in Figure 7b. The treatment combines canopy felling with debris removal. The December 12 proposal and December 13 applied review modeled the operational biomass-carbon pool as CHEMICAL and resolved the prior STATE classification. Figure 7a instead expresses a concentration, with biomass carbon in the numerator and kg of sampled soil in the denominator. The new node explicitly represents that estimated property.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the bulk-soil biomass C concentration as a measured environmental parameter and record the August and October station values against their own closed-canopy controls.

- Verify the three independent large gaps and the stations nested within each gap.
- Read Figure 7a in mg biomass C per kg soil and compare each sampling month with its own control.
- Preserve the August edge direction, prior studies and certified source rows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.5424/fs/2025341-20913; Methods, pp. 3–5, experimental design and laboratory analyses | supports | Fei and Guan established 4, 8 and 12 m radius canopy gaps in May 2016 at Zhaotuan Forest Farm in warm-temperate Xuzhou. They felled trees and removed surrounding plant debris in a 46-year-old planted Platycladus orientalis stand. Three gaps represented each radius and three plots represented the closed canopy. Plots and gaps were separated by at least 100 m. The large-gap comparison uses stations 12, 24 and 36 m north of each gap centre, spanning the boundary and two positions outside it. At each station five 0–20 cm soil samples were mixed after the surface litter was removed. Fine roots and soil within 2 mm of them were separated before the remaining bulk soil was assayed. Stations from a single gap share its field treatment. Microbial biomass C concentration was estimated from the difference in extractable organic C between fumigated and unfumigated bulk soil, divided by the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per kg soil. This conversion estimates a carbon pool in the sampled community. |
| E2 | DOI:10.5424/fs/2025341-20913; Figure 7a, page 10, large-gap column in August and October | supports | In August 2017 the three large-gap stations, in order of increasing distance, were approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil, versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil biomass C across gap sizes (P &lt; 0.05). In October the same station order gave approximately 930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy. Each set is read from the plotted points against its own month’s control. |
| E3 | DOI:10.5424/fs/2025341-20913; Results, page 9, bulk and rhizosphere biomass C | supports | The authors report one-way ANOVA and least-significant-difference comparisons. They provide no October bulk-soil biomass C test or station-specific P value for these selected points. The October significance statement on p. 9 concerns root-adhering soil in Figure 7b. The treatment combines canopy felling with debris removal. |

## Limits And Additional Notes

- The authors report one-way ANOVA and least-significant-difference comparisons. They provide no October bulk-soil biomass C test or station-specific P value for these selected points. The October significance statement on p. 9 concerns root-adhering soil in Figure 7b. The treatment combines canopy felling with debris removal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T061702Z-zhaotuan-temperate-forest-bulk-soil-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Review the operational soil biomass carbon concentration in the Zhaotuan canopy-gap
  study
started_at: '2026-12-18T06:15:07.054748Z'
finished_at: '2026-12-18T06:17:02.809622Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published original and plotted axes, checked the northward
    location of every selected station, and independently cross-read the two within-month
    sets of plotted estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In August 2017 the three large-gap stations, in order of increasing distance,
  were approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil,
  versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil
  biomass C across gap sizes (P < 0.05). In October the same station order gave approximately
  930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy. Each set is read
  from the plotted points against its own month’s control.
source:
  git_revision: a65cf37be40b0322d3034a6d4f0dc3f60ae25c7b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    sha256: 60c6f7b203caa15d8b765162f3a6e2c9c84ff4c5a13b04cdeca75a885b3f9786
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
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: 58816550cb61d2ebbafebc38c0cab032ee1bac962781720b7e875fa31b2f0cdc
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
  - path: reviews/structured/20261212T210239Z-forest-biomass-carbon-node-types/review.yaml
    sha256: 4e45f4046ce8e9f27bfd5cd21ebdf686b0ba7f4e655f2f87d07200b015aa40db
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
  - path: reviews/structured/20261217T150224Z-vienna-beech-forest-bulk-soil-girdling/review.yaml
    sha256: b4b6d784610a9b29f3e40718f9aecb0ffa664b3171b0ca3c305f1c2d88c24650
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.452b64e218
  label: temperate forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
scope:
  description: Fei and Guan established 4, 8 and 12 m radius canopy gaps in May 2016
    at Zhaotuan Forest Farm in warm-temperate Xuzhou. They felled trees and removed
    surrounding plant debris in a 46-year-old planted Platycladus orientalis stand.
    Three gaps represented each radius and three plots represented the closed canopy.
    Plots and gaps were separated by at least 100 m. The large-gap comparison uses
    stations 12, 24 and 36 m north of each gap centre, spanning the boundary and two
    positions outside it. At each station five 0–20 cm soil samples were mixed after
    the surface litter was removed. Fine roots and soil within 2 mm of them were separated
    before the remaining bulk soil was assayed. Stations from a single gap share its
    field treatment.
  selection: The source path Environmental > Terrestrial > Soil > Temperate forest
    > Bulk soil includes the measured bulk soil from this warm-temperate planted forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.452b64e218
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.5424/fs/2025341-20913
  locator: Methods, pp. 3–5, experimental design and laboratory analyses
  summary: Fei and Guan established 4, 8 and 12 m radius canopy gaps in May 2016 at
    Zhaotuan Forest Farm in warm-temperate Xuzhou. They felled trees and removed surrounding
    plant debris in a 46-year-old planted Platycladus orientalis stand. Three gaps
    represented each radius and three plots represented the closed canopy. Plots and
    gaps were separated by at least 100 m. The large-gap comparison uses stations
    12, 24 and 36 m north of each gap centre, spanning the boundary and two positions
    outside it. At each station five 0–20 cm soil samples were mixed after the surface
    litter was removed. Fine roots and soil within 2 mm of them were separated before
    the remaining bulk soil was assayed. Stations from a single gap share its field
    treatment. Microbial biomass C concentration was estimated from the difference
    in extractable organic C between fumigated and unfumigated bulk soil, divided
    by the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per
    kg soil. This conversion estimates a carbon pool in the sampled community.
  snapshot_sha256: ff4c831ca69129752ba32e8628ceb10f5894ebcb0408544db1529d008afbcc74
  accessed_at: '2026-12-18T06:17:02.809622Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5424/fs/2025341-20913
  locator: Figure 7a, page 10, large-gap column in August and October
  summary: In August 2017 the three large-gap stations, in order of increasing distance,
    were approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil,
    versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil
    biomass C across gap sizes (P < 0.05). In October the same station order gave
    approximately 930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy.
    Each set is read from the plotted points against its own month’s control.
  snapshot_sha256: 0bb2919316a9e385bba4ad2efd3d9047939cdc0ddcc2955e89726aba72637cdc
  accessed_at: '2026-12-18T06:17:02.809622Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5424/fs/2025341-20913
  locator: Results, page 9, bulk and rhizosphere biomass C
  summary: The authors report one-way ANOVA and least-significant-difference comparisons.
    They provide no October bulk-soil biomass C test or station-specific P value for
    these selected points. The October significance statement on p. 9 concerns root-adhering
    soil in Figure 7b. The treatment combines canopy felling with debris removal.
  snapshot_sha256: ff4c831ca69129752ba32e8628ceb10f5894ebcb0408544db1529d008afbcc74
  accessed_at: '2026-12-18T06:17:02.809622Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zhaotuan-temperate-forest-bulk-soil-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zhaotuan-temperate-forest-bulk-soil-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zhaotuan-temperate-forest-bulk-soil-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Bulk-soil microbial biomass C in large-gap stations and matching monthly
    controls
  outcome: concern
  summary: Microbial biomass C concentration was estimated from the difference in
    extractable organic C between fumigated and unfumigated bulk soil, divided by
    the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per
    kg soil. This conversion estimates a carbon pool in the sampled community. In
    August 2017 the three large-gap stations, in order of increasing distance, were
    approximately 1,670, 1,610 and 1,580 mg microbial biomass C per kg bulk soil,
    versus 1,930 mg/kg under closed canopy. The Results report lower August bulk-soil
    biomass C across gap sizes (P < 0.05). In October the same station order gave
    approximately 930, 960 and 1,140 mg/kg, versus 800 mg/kg under closed canopy.
    Each set is read from the plotted points against its own month’s control. The
    December 12 proposal and December 13 applied review modeled the operational biomass-carbon
    pool as CHEMICAL and resolved the prior STATE classification. Figure 7a instead
    expresses a concentration, with biomass carbon in the numerator and kg of sampled
    soil in the denominator. The new node explicitly represents that estimated property.
  target_ids:
  - habitatmech:GOLD.452b64e218
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: zhaotuan-temperate-forest-bulk-soil-biomass
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph classifies a biomass concentration as a chemical and leaves the
    values and seasonal contrast unspecified
  description: Microbial biomass C concentration was estimated from the difference
    in extractable organic C between fumigated and unfumigated bulk soil, divided
    by the reported recovery coefficient of 0.45. Figure 7a reports mg biomass C per
    kg soil. This conversion estimates a carbon pool in the sampled community. The
    authors report one-way ANOVA and least-significant-difference comparisons. They
    provide no October bulk-soil biomass C test or station-specific P value for these
    selected points. The October significance statement on p. 9 concerns root-adhering
    soil in Figure 7b. The treatment combines canopy felling with debris removal.
    The December 12 proposal and December 13 applied review modeled the operational
    biomass-carbon pool as CHEMICAL and resolved the prior STATE classification. Figure
    7a instead expresses a concentration, with biomass carbon in the numerator and
    kg of sampled soil in the denominator. The new node explicitly represents that
    estimated property.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the bulk-soil biomass C concentration as a measured environmental
    parameter and record the August and October station values against their own closed-canopy
    controls.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three independent large gaps and the stations nested within each gap.
  - Read Figure 7a in mg biomass C per kg soil and compare each sampling month with
    its own control.
  - Preserve the August edge direction, prior studies and certified source rows.
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
limitations:
- The authors report one-way ANOVA and least-significant-difference comparisons. They
  provide no October bulk-soil biomass C test or station-specific P value for these
  selected points. The October significance statement on p. 9 concerns root-adhering
  soil in Figure 7b. The treatment combines canopy felling with debris removal.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T150224Z-vienna-beech-forest-bulk-soil-girdling
  relationship: Preserves the previous native studies and clarifies the Fei and Guan
    biomass measurement.
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: The December 12 proposal and December 13 applied review modeled the
    operational biomass-carbon pool as CHEMICAL and resolved the prior STATE classification.
    Figure 7a instead expresses a concentration, with biomass carbon in the numerator
    and kg of sampled soil in the denominator. The new node explicitly represents
    that estimated property.
```
