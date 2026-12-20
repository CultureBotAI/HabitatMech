# Sulfate reduction in sediments of five coastal salt pans near Darling

- Review: 20261220T111447Z-darling-coastal-saline-pan-sediment-and-sulfate-reduction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T11:12:42.046300Z
- Finished UTC: 2026-12-20T11:14:47.999883Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Radiolabelled sulfate was recovered in the reduced sulfide fraction of intact sediment cores. At Zwartwater A, both the rate at 4 cm and the rate integrated to 12 cm were higher in winter than in autumn. Triplicate laboratory salt treatments gave a response that varied by pan and season.

## Scope And Provenance

Sediments from five endorheic salt pans near Darling, South Africa, were assayed for conversion of sulfate to reduced sulfur. Depth profiles and seasonal field comparisons come from intact cores. A separate laboratory salt addition used sediment from the most active horizon.

Selection: Sediment came from five endorheic coastal pans near Darling, Western Cape, in four seasons between July 2004 and April 2005. For each site at sampling, two sediment cores were incubated under field conditions and one was stopped immediately after tracer addition. Depth intervals were subsamples within cores. At Zwartwater A the authors describe reduced sediment beneath a salt crust.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 83c4f6aef9085a418d9aa0b5386492e7b16eb275.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000279 | data/habitats/terrestrial/saline_pan.yaml | generated | saline pan |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000279 | The native validation passed. |
| overlay | passed | True | ENVO:00000279 | The native validation passed. |
| strict | passed | True | ENVO:00000279 | The native validation passed. |

## Scientific And Domain Assessments

### How fast was sulfate reduced in the sampled sediment, and did the rate respond to a separate laboratory salt treatment?

evidence: supported. Targets: ENVO:00000279.

Radiolabelled sulfate was recovered in the reduced sulfide fraction of intact sediment cores. At Zwartwater A, both the rate at 4 cm and the rate integrated to 12 cm were higher in winter than in autumn. Triplicate laboratory salt treatments gave a response that varied by pan and season.

## Findings

### F1: The saline-pan record lacks the direct Darling sediment sulfate-reduction comparison.

minor / open / confirmed; issue key: darling-coastal-saline-pan-sediment-and-sulfate-reduction.

The original isotope assay resolves sulfate turnover in pan sediment at specific depths. A separate salinity experiment compares living sediment aliquots with unamended controls.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Darling salt-pan sediment tracer study, with separate intact-core and slurry endpoints.

- Bind the four 4-cm sulfate-reduction rates to Table 1, including units and the duplicate core design.
- Read the four depth-integrated Zwartwater A rates from the original Figure 3 and distinguish their area denominator.
- Check separate controls and Figure 4 replication, and verify the reported autumn exception against the Results.
- Verify all four pre-existing graphs, their earlier history, and the remaining record fields.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saline_pan.yaml; Habitat definition, source assertions and four previously curated studies | supports | Sediments from five endorheic salt pans near Darling, South Africa, were assayed for conversion of sulfate to reduced sulfur. Depth profiles and seasonal field comparisons come from intact cores. A separate laboratory salt addition used sediment from the most active horizon. |
| E2 | https://doi.org/10.1016/j.gca.2007.08.023; Porter et al. 2007, Methods §§2.1–2.4, pp. 5103–5105, Fig. 1 and Fig. 3 caption. | supports | Sediment came from five endorheic coastal pans near Darling, Western Cape, in four seasons between July 2004 and April 2005. For each site at sampling, two sediment cores were incubated under field conditions and one was stopped immediately after tracer addition. Depth intervals were subsamples within cores. At Zwartwater A the authors describe reduced sediment beneath a salt crust. |
| E3 | https://doi.org/10.1016/j.gca.2007.08.023; Porter et al. 2007, Table 1 p. 5106, Zwartwater A, 4 cm. Methods §2.4, Fig. 3 p. 5111, top row. | supports | At Zwartwater A, 4-cm mean sulfate reduction in autumn, winter, spring and summer was 413, 3,685, 1,121 and 1,449 nmol cm⁻³ d⁻¹, respectively. The authors estimated rates from ³⁵S recovered in total reduced sulfide after adding labelled sulfate. Figure 3 shows the means and ranges of duplicate cores and the immediately stopped control. The seasonal differences are descriptive. |
| E4 | https://doi.org/10.1016/j.gca.2007.08.023; Porter et al. 2007, Fig. 3 p. 5111, Zwartwater A rates printed under the four depth profiles. Results §3.2. | supports | Integrating sulfate-reduction rates to 12 cm at Zwartwater A gave 25, 241, 124 and 89 mmol m⁻² d⁻¹ in autumn, winter, spring and summer, respectively. These estimates summarize the same cores as the depth profile. They are rates per unit of pan area. Other pans had different seasonal profiles. |
| E5 | https://doi.org/10.1016/j.gca.2007.08.023; Porter et al. 2007, Methods §§2.5–2.6 p. 5105 and Fig. 4 p. 5112. | supports | In a separate laboratory comparison the authors selected the sediment horizon with the highest whole-core sulfate-reduction rate in each pan. They compared six salt amendments with a living unamended control. Each condition used three aliquots of mixed sediment. The aliquots measure within-sample variability. |
| E6 | https://doi.org/10.1016/j.gca.2007.08.023; Porter et al. 2007, Results §3.3 p. 5112 and Fig. 4. The first column gives the autumn comparisons. Methods §2.6. | supports | The authors report significant salt-treatment effects on sulfate reduction for the site-by-season assays (P = 0.0001–0.03), except in the autumn sediments from the three hypersaline pans, including Zwartwater A (P &gt; 0.05). Figure 4 gives means and SDs from three aliquots per condition. Some rates declined at the highest amendments. These comparisons apply to mixed sediment under the assay conditions. |

## Limits And Additional Notes

- The isotope product was the operational total reduced sulfide fraction. The measurements give a community reaction rate per sediment volume or surface area. They do not identify the organisms responsible, their growth or the fraction of carbon oxidized.
- Seasonal field contrasts compare the same named pan over time. Depth, porewater chemistry and temperature varied naturally. The two incubated cores per site and season give a range. Figure 3 prints depth-integrated rates without uncertainty.
- The immediately stopped whole-core control measured assay background. Figure 4 instead compares salt-treated aliquots to living unamended sediment. Mixing, added liquid and salt altered the slurry environment. The post-peak data were omitted from the reported ascending regressions.
- Results and Discussion use different frames for the slurry comparison (among the salt-treated aliquots or against the unamended control). The reported ANOVA significance is specific to pan and season. The paper supplies no treatment-by-treatment significance annotation in Figure 4.
- The original study identifies pan sediment rather than halite crystals or an isolated organism. The Darling specimens are distinct from the upstream database assertions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T111447Z-darling-coastal-saline-pan-sediment-and-sulfate-reduction
kind: record
repository: CultureBotAI/HabitatMech
title: Sulfate reduction in sediments of five coastal salt pans near Darling
started_at: '2026-12-20T11:12:42.046300Z'
finished_at: '2026-12-20T11:14:47.999883Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original article's Methods, Table 1 and Results
    against the publisher's figures for the intact cores and salt amendments. Compared
    the published measurements with the four previous saline-pan studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Radiolabelled sulfate was recovered in the reduced sulfide fraction of intact
  sediment cores. At Zwartwater A, both the rate at 4 cm and the rate integrated to
  12 cm were higher in winter than in autumn. Triplicate laboratory salt treatments
  gave a response that varied by pan and season.
source:
  git_revision: 83c4f6aef9085a418d9aa0b5386492e7b16eb275
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/saline_pan.yaml
    sha256: 5c8064ad26ce2663b2e059da8832e9cd69757030bf06a68e1a190ed019f78d08
    role: target
  - path: reviews/structured/20261219T234012Z-bonneville-salt-pan-sediment-and-labeled-methane/review.yaml
    sha256: 41879bbfd373f43e4334fdf337cec1ed92a8786a090906439d8f63c41ed4f921
    role: context
targets:
- target_id: ENVO:00000279
  label: saline pan
  path: data/habitats/terrestrial/saline_pan.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
scope:
  description: Sediments from five endorheic salt pans near Darling, South Africa,
    were assayed for conversion of sulfate to reduced sulfur. Depth profiles and seasonal
    field comparisons come from intact cores. A separate laboratory salt addition
    used sediment from the most active horizon.
  selection: Sediment came from five endorheic coastal pans near Darling, Western
    Cape, in four seasons between July 2004 and April 2005. For each site at sampling,
    two sediment cores were incubated under field conditions and one was stopped immediately
    after tracer addition. Depth intervals were subsamples within cores. At Zwartwater
    A the authors describe reduced sediment beneath a salt crust.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000279
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saline_pan.yaml
  locator: Habitat definition, source assertions and four previously curated studies
  summary: Sediments from five endorheic salt pans near Darling, South Africa, were
    assayed for conversion of sulfate to reduced sulfur. Depth profiles and seasonal
    field comparisons come from intact cores. A separate laboratory salt addition
    used sediment from the most active horizon.
  snapshot_sha256: 5c8064ad26ce2663b2e059da8832e9cd69757030bf06a68e1a190ed019f78d08
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2007.08.023
  locator: Porter et al. 2007, Methods §§2.1–2.4, pp. 5103–5105, Fig. 1 and Fig. 3
    caption.
  summary: Sediment came from five endorheic coastal pans near Darling, Western Cape,
    in four seasons between July 2004 and April 2005. For each site at sampling, two
    sediment cores were incubated under field conditions and one was stopped immediately
    after tracer addition. Depth intervals were subsamples within cores. At Zwartwater
    A the authors describe reduced sediment beneath a salt crust.
  snapshot_sha256: 3d1b9e418ff1d0902a06c9e36a47a86fd8c0e4de20e5614acda3bad5aaa65292
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2007.08.023
  locator: Porter et al. 2007, Table 1 p. 5106, Zwartwater A, 4 cm. Methods §2.4,
    Fig. 3 p. 5111, top row.
  summary: At Zwartwater A, 4-cm mean sulfate reduction in autumn, winter, spring
    and summer was 413, 3,685, 1,121 and 1,449 nmol cm⁻³ d⁻¹, respectively. The authors
    estimated rates from ³⁵S recovered in total reduced sulfide after adding labelled
    sulfate. Figure 3 shows the means and ranges of duplicate cores and the immediately
    stopped control. The seasonal differences are descriptive.
  snapshot_sha256: 612780b7aa01daeb6ecf97a9287e7bf245597acfa9ba312c68a89cdfdb0fe250
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2007.08.023
  locator: Porter et al. 2007, Fig. 3 p. 5111, Zwartwater A rates printed under the
    four depth profiles. Results §3.2.
  summary: Integrating sulfate-reduction rates to 12 cm at Zwartwater A gave 25, 241,
    124 and 89 mmol m⁻² d⁻¹ in autumn, winter, spring and summer, respectively. These
    estimates summarize the same cores as the depth profile. They are rates per unit
    of pan area. Other pans had different seasonal profiles.
  snapshot_sha256: 612780b7aa01daeb6ecf97a9287e7bf245597acfa9ba312c68a89cdfdb0fe250
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2007.08.023
  locator: Porter et al. 2007, Methods §§2.5–2.6 p. 5105 and Fig. 4 p. 5112.
  summary: In a separate laboratory comparison the authors selected the sediment horizon
    with the highest whole-core sulfate-reduction rate in each pan. They compared
    six salt amendments with a living unamended control. Each condition used three
    aliquots of mixed sediment. The aliquots measure within-sample variability.
  snapshot_sha256: 4673945196b0a493c1f1dc4b63544360ba58dab5f0865d173ce794f80a9faab1
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2007.08.023
  locator: Porter et al. 2007, Results §3.3 p. 5112 and Fig. 4. The first column gives
    the autumn comparisons. Methods §2.6.
  summary: The authors report significant salt-treatment effects on sulfate reduction
    for the site-by-season assays (P = 0.0001–0.03), except in the autumn sediments
    from the three hypersaline pans, including Zwartwater A (P > 0.05). Figure 4 gives
    means and SDs from three aliquots per condition. Some rates declined at the highest
    amendments. These comparisons apply to mixed sediment under the assay conditions.
  snapshot_sha256: 4673945196b0a493c1f1dc4b63544360ba58dab5f0865d173ce794f80a9faab1
  accessed_at: '2026-12-20T11:14:47.999883Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saline_pan.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/darling-coastal-saline-pan-sediment-and-sulfate-reduction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/darling-coastal-saline-pan-sediment-and-sulfate-reduction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/darling-coastal-saline-pan-sediment-and-sulfate-reduction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How fast was sulfate reduced in the sampled sediment, and did the rate respond
    to a separate laboratory salt treatment?
  outcome: supported
  summary: Radiolabelled sulfate was recovered in the reduced sulfide fraction of
    intact sediment cores. At Zwartwater A, both the rate at 4 cm and the rate integrated
    to 12 cm were higher in winter than in autumn. Triplicate laboratory salt treatments
    gave a response that varied by pan and season.
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: darling-coastal-saline-pan-sediment-and-sulfate-reduction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The saline-pan record lacks the direct Darling sediment sulfate-reduction
    comparison.
  description: The original isotope assay resolves sulfate turnover in pan sediment
    at specific depths. A separate salinity experiment compares living sediment aliquots
    with unamended controls.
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
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Darling salt-pan sediment tracer study, with separate intact-core
    and slurry endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind the four 4-cm sulfate-reduction rates to Table 1, including units and the
    duplicate core design.
  - Read the four depth-integrated Zwartwater A rates from the original Figure 3 and
    distinguish their area denominator.
  - Check separate controls and Figure 4 replication, and verify the reported autumn
    exception against the Results.
  - Verify all four pre-existing graphs, their earlier history, and the remaining
    record fields.
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
limitations:
- The isotope product was the operational total reduced sulfide fraction. The measurements
  give a community reaction rate per sediment volume or surface area. They do not
  identify the organisms responsible, their growth or the fraction of carbon oxidized.
- Seasonal field contrasts compare the same named pan over time. Depth, porewater
  chemistry and temperature varied naturally. The two incubated cores per site and
  season give a range. Figure 3 prints depth-integrated rates without uncertainty.
- The immediately stopped whole-core control measured assay background. Figure 4 instead
  compares salt-treated aliquots to living unamended sediment. Mixing, added liquid
  and salt altered the slurry environment. The post-peak data were omitted from the
  reported ascending regressions.
- Results and Discussion use different frames for the slurry comparison (among the
  salt-treated aliquots or against the unamended control). The reported ANOVA significance
  is specific to pan and season. The paper supplies no treatment-by-treatment significance
  annotation in Figure 4.
- The original study identifies pan sediment rather than halite crystals or an isolated
  organism. The Darling specimens are distinct from the upstream database assertions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T234012Z-bonneville-salt-pan-sediment-and-labeled-methane
  relationship: follows_up
```
