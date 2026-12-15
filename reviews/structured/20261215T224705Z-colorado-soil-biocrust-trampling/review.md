# Field trampling, surface cover and pigment in Colorado Plateau soil biocrusts

- Review: 20261215T224705Z-colorado-soil-biocrust-trampling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:45:31.214581Z
- Finished UTC: 2026-12-15T22:47:05.281638Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original soil biocrust graph covers carbon-dioxide uptake during simulated wet-up of intact crust and two culture comparisons. The broader biocrust record carries a separate Castle Valley summer-watering study. The 2012 trampling comparison adds field evidence to the exact soil biocrust owner.

## Scope And Provenance

Three Utah shrubland sites with soil biocrusts.

Selection: Arches National Park and two Island in the Sky sites (ISKY-1 and ISKY-2) in Canyonlands National Park, Utah. The blackbrush shrubland plots had biological soil crust.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### Measured crust cover and surface chlorophyll a following annual trampling

evidence: supported. Targets: ENVO:01000910.

At Arches, ISKY-1 and ISKY-2, respectively, combined moss and lichen cover was 17%, 4% and 7% on undisturbed plots and 0%, 0% and 0.1% on trampled plots. Each within-site comparison had P &lt; 0.05. Investigators scored cover visually in ten frames per plot. Chlorophyll a per unit soil surface was 52% lower at ISKY-1 and 42% lower at ISKY-2 on trampled plots (each P &lt; 0.05). At Arches the mean was 20% lower (one-tailed P &lt; 0.10). Figure 1b reports µg/cm² and one standard error. Ten random surface scoops from the upper 0–0.5 cm were combined for each plot.

## Findings

### F1: The soil biocrust record lacks the Colorado Plateau field trampling comparison

minor / open / confirmed; issue key: colorado-soil-biocrust-trampling.

The original soil biocrust graph covers carbon-dioxide uptake during simulated wet-up of intact crust and two culture comparisons. The broader biocrust record carries a separate Castle Valley summer-watering study. The 2012 trampling comparison adds field evidence to the exact soil biocrust owner.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three-site field comparison of combined moss and lichen cover and surface-soil chlorophyll a after annual plot trampling.

- Verify five independent plots per arm per site and distinguish plot, frame and composite sample.
- Verify all three sitewise cover comparisons and pigment differences, including the weaker statistical result at Arches.
- Validate the complete corpus projection, original graph and history, forced canary, target, overlay and new append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Canonical definition, two frozen GOLD source paths and existing wet-up and culture graph | supports | The original soil biocrust graph covers carbon-dioxide uptake during simulated wet-up of intact crust and two culture comparisons. The broader biocrust record carries a separate Castle Valley summer-watering study. The 2012 trampling comparison adds field evidence to the exact soil biocrust owner. |
| E2 | reviews/structured/20261212T091704Z-soil-biocrust-applied-assessment/review.yaml; F1, contextual synonym Biological | supports | The earlier review concerned the contextual GOLD leaf label. The soil biocrust record retains the related synonym and both source attestations. |
| E3 | https://doi.org/10.1038/ismej.2011.153; Table 1 and Field sites, sampling and pigment methods, pp. 887–888 | supports | Arches National Park and two Island in the Sky sites (ISKY-1 and ISKY-2) in Canyonlands National Park, Utah. The blackbrush shrubland plots had biological soil crust. At each site, a randomized complete-block trial compared five annually trampled plots with five undisturbed plots, each about 10 m². Trampling began in 1995. The April 2004 pigment samples followed the 2003 disturbance by approximately 11 months. |
| E4 | https://doi.org/10.1038/ismej.2011.153; Figure 1b, p. 890, sitewise chlorophyll a per unit surface area | supports | Chlorophyll a per unit soil surface was 52% lower at ISKY-1 and 42% lower at ISKY-2 on trampled plots (each P &lt; 0.05). At Arches the mean was 20% lower (one-tailed P &lt; 0.10). Figure 1b reports µg/cm² and one standard error. Ten random surface scoops from the upper 0–0.5 cm were combined for each plot. |
| E5 | https://doi.org/10.1038/ismej.2011.153; Results, p. 891, sitewise surface cover and pigment comparisons | supports | At Arches, ISKY-1 and ISKY-2, respectively, combined moss and lichen cover was 17%, 4% and 7% on undisturbed plots and 0%, 0% and 0.1% on trampled plots. Each within-site comparison had P &lt; 0.05. Investigators scored cover visually in ten frames per plot. |

## Limits And Additional Notes

- The five plots per treatment at each site supply the field replication. The within-plot frames and scoops are subsamples. Chlorophyll a is an extracted pigment; the results do not quantify organism-specific cell counts, carbon fixation or erosion.
- The field treatment and its endpoints are examples for this habitat. The sampled plots have no established identity with either frozen GOLD organism assertion.
- The existing contextual synonym finding was resolved on the current curation branch. Its disposition is independent of this field evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T224705Z-colorado-soil-biocrust-trampling
kind: record
repository: CultureBotAI/HabitatMech
title: Field trampling, surface cover and pigment in Colorado Plateau soil biocrusts
started_at: '2026-12-15T22:45:31.214581Z'
finished_at: '2026-12-15T22:47:05.281638Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the original Methods, Figure 1 and Results with the
    proposed graph. An independent reader verified the sampling units, sitewise percentages
    and significance thresholds.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The original soil biocrust graph covers carbon-dioxide uptake during simulated
  wet-up of intact crust and two culture comparisons. The broader biocrust record
  carries a separate Castle Valley summer-watering study. The 2012 trampling comparison
  adds field evidence to the exact soil biocrust owner.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_biocrust.yaml
    sha256: 9e8d5eb2a4f02683b0c002a756a4696c110c7cdb1ba07f3c1f3ca889d29bf0da
    role: context
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: ce59c35231f4c77aae6a58455bdfa7a13742a8fbbf52d8ac915918514f1ea024
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T091704Z-soil-biocrust-applied-assessment/review.yaml
    sha256: bbeb092e9bd4a9ae171a47b0fa37a61c890473f4848ffde469a086bcf66683d7
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Three Utah shrubland sites with soil biocrusts.
  selection: Arches National Park and two Island in the Sky sites (ISKY-1 and ISKY-2)
    in Canyonlands National Park, Utah. The blackbrush shrubland plots had biological
    soil crust.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Canonical definition, two frozen GOLD source paths and existing wet-up
    and culture graph
  summary: The original soil biocrust graph covers carbon-dioxide uptake during simulated
    wet-up of intact crust and two culture comparisons. The broader biocrust record
    carries a separate Castle Valley summer-watering study. The 2012 trampling comparison
    adds field evidence to the exact soil biocrust owner.
  snapshot_sha256: ce59c35231f4c77aae6a58455bdfa7a13742a8fbbf52d8ac915918514f1ea024
  accessed_at: '2026-12-15T22:47:05.281638Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T091704Z-soil-biocrust-applied-assessment/review.yaml
  locator: F1, contextual synonym Biological
  summary: The earlier review concerned the contextual GOLD leaf label. The soil biocrust
    record retains the related synonym and both source attestations.
  snapshot_sha256: bbeb092e9bd4a9ae171a47b0fa37a61c890473f4848ffde469a086bcf66683d7
  accessed_at: '2026-12-15T22:47:05.281638Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.153
  locator: Table 1 and Field sites, sampling and pigment methods, pp. 887–888
  summary: Arches National Park and two Island in the Sky sites (ISKY-1 and ISKY-2)
    in Canyonlands National Park, Utah. The blackbrush shrubland plots had biological
    soil crust. At each site, a randomized complete-block trial compared five annually
    trampled plots with five undisturbed plots, each about 10 m². Trampling began
    in 1995. The April 2004 pigment samples followed the 2003 disturbance by approximately
    11 months.
  snapshot_sha256: 5687452944052263f05c2ed6b90204bf0bb87b45fcfb715b12e11540ebf5d7c6
  accessed_at: '2026-12-15T22:47:05.281638Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.153
  locator: Figure 1b, p. 890, sitewise chlorophyll a per unit surface area
  summary: Chlorophyll a per unit soil surface was 52% lower at ISKY-1 and 42% lower
    at ISKY-2 on trampled plots (each P < 0.05). At Arches the mean was 20% lower
    (one-tailed P < 0.10). Figure 1b reports µg/cm² and one standard error. Ten random
    surface scoops from the upper 0–0.5 cm were combined for each plot.
  snapshot_sha256: 04bb18c5c8a70c802e9d3009bcd887174e7c3dcf6aef2d0f00926688e56fce8e
  accessed_at: '2026-12-15T22:47:05.281638Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.153
  locator: Results, p. 891, sitewise surface cover and pigment comparisons
  summary: At Arches, ISKY-1 and ISKY-2, respectively, combined moss and lichen cover
    was 17%, 4% and 7% on undisturbed plots and 0%, 0% and 0.1% on trampled plots.
    Each within-site comparison had P < 0.05. Investigators scored cover visually
    in ten frames per plot.
  snapshot_sha256: 5687452944052263f05c2ed6b90204bf0bb87b45fcfb715b12e11540ebf5d7c6
  accessed_at: '2026-12-15T22:47:05.281638Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/colorado-soil-biocrust-trampling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/colorado-soil-biocrust-trampling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/colorado-soil-biocrust-trampling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured crust cover and surface chlorophyll a following annual trampling
  outcome: supported
  summary: At Arches, ISKY-1 and ISKY-2, respectively, combined moss and lichen cover
    was 17%, 4% and 7% on undisturbed plots and 0%, 0% and 0.1% on trampled plots.
    Each within-site comparison had P < 0.05. Investigators scored cover visually
    in ten frames per plot. Chlorophyll a per unit soil surface was 52% lower at ISKY-1
    and 42% lower at ISKY-2 on trampled plots (each P < 0.05). At Arches the mean
    was 20% lower (one-tailed P < 0.10). Figure 1b reports µg/cm² and one standard
    error. Ten random surface scoops from the upper 0–0.5 cm were combined for each
    plot.
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: colorado-soil-biocrust-trampling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil biocrust record lacks the Colorado Plateau field trampling comparison
  description: The original soil biocrust graph covers carbon-dioxide uptake during
    simulated wet-up of intact crust and two culture comparisons. The broader biocrust
    record carries a separate Castle Valley summer-watering study. The 2012 trampling
    comparison adds field evidence to the exact soil biocrust owner.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three-site field comparison of combined moss and lichen cover
    and surface-soil chlorophyll a after annual plot trampling.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify five independent plots per arm per site and distinguish plot, frame and
    composite sample.
  - Verify all three sitewise cover comparisons and pigment differences, including
    the weaker statistical result at Arches.
  - Validate the complete corpus projection, original graph and history, forced canary,
    target, overlay and new append-only history.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- The five plots per treatment at each site supply the field replication. The within-plot
  frames and scoops are subsamples. Chlorophyll a is an extracted pigment; the results
  do not quantify organism-specific cell counts, carbon fixation or erosion.
- The field treatment and its endpoints are examples for this habitat. The sampled
  plots have no established identity with either frozen GOLD organism assertion.
- The existing contextual synonym finding was resolved on the current curation branch.
  Its disposition is independent of this field evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T091704Z-soil-biocrust-applied-assessment
  relationship: The earlier review addresses the contextual label Biological, an independent
    synonym issue.
```
