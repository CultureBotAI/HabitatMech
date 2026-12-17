# Cropped British allotment topsoil and its regional comparison

- Review: 20261217T061206Z-british-allotment-cropped-topsoil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:10:20.431296Z
- Finished UTC: 2026-12-17T06:12:06.635418Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 4G shows median laboratory water-holding capacity of approximately 87% for loamy and clayey coastal-flat soils with naturally high groundwater and 63–64% for lime-rich loamy and clayey soils with impeded drainage. Table 3 gives an overall soil-type effect, F(9, 184.82) = 5.39, P &lt; 0.0001. No pairwise test for these two plotted medians was reported. The study reports median topsoil organic carbon of 58.15 mg C/g in the allotment survey and 23.5 mg C/g for rural arable and horticultural land. The latter comes from NatMap lookups at 88 selected locations surrounding nine cities. The paired regional test gave t = 7.80, df = 8, P &lt; 0.0001. Edinburgh was outside this comparison.

## Scope And Provenance

In the 2017 and 2018 growing seasons, the researchers sampled 200 cropped allotment plots across ten British cities. Each city contributed four sites, one randomly selected per quadrant, and each site contributed five plots. Each plot supplied soil beneath two crops, one annual and one perennial when both were present. The measurements describe cropped ground within mixed allotments.

Selection: The native ENVO definition covers soil in gardens used to grow vegetables. Its PREGO attestation counts one taxon. The independently selected field study concerns soil sampled directly beneath crops in allotment food gardens. Crop identities were not specified for individual cores.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fac6040fc837f7396ce040bb72ca78d8dfcadfac.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005779 | The native validation passed. |
| overlay | passed | True | ENVO:00005779 | The native validation passed. |
| strict | passed | True | ENVO:00005779 | The native validation passed. |

## Scientific And Domain Assessments

### Water-holding capacity across mapped soils and organic carbon in cropped allotment topsoil

evidence: supported. Targets: ENVO:00005779.

The rural comparator was drawn from a soil map. Plots received no assigned management intervention. Adding surveyed management practices to the models did not improve their fit. These data cannot establish a compost effect, a temporal change in carbon, or the effect of garden management on water retention. The two published medians give a ratio of 2.47, or about 147% higher using the rural value as denominator. The abstract describes a 250% increase. The graph retains the two measured or mapped concentrations and their provenance.

## Findings

### F1: The vegetable garden soil record lacks the British crop-bed soil water-retention and carbon comparisons

minor / open / confirmed; issue key: british-allotment-cropped-topsoil.

The prior graphs cover an Austrian combined amendment in washed raised-bed soil and a Saint Paul compost experiment. The British field survey adds crop-bed water retention by mapped soil type and an independent regional carbon comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the British allotment field observations with the mapped soil classes, dry-soil water-retention denominator and regional carbon comparator.

- Retain both previous experiments and their provenance.
- Represent the directly sampled crop beds and the map-based rural comparison with their different sampling units.
- Keep the omnibus and regional tests distinct and use the published carbon concentrations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/prego_habitats.tsv; ENVO:00005779 | supports | The native ENVO definition covers soil in gardens used to grow vegetables. Its PREGO attestation counts one taxon. The independently selected field study concerns soil sampled directly beneath crops in allotment food gardens. Crop identities were not specified for individual cores. |
| E2 | reviews/structured/20261216T002627Z-st-paul-vegetable-garden-soil-chemistry/review.yaml; Earlier vegetable garden soil review | supports | The prior graphs cover an Austrian combined amendment in washed raised-bed soil and a Saint Paul compost experiment. The British field survey adds crop-bed water retention by mapped soil type and an independent regional carbon comparison. |
| E3 | https://doi.org/10.1016/j.scitotenv.2021.146199; Methods 2.1–2.7 | supports | In the 2017 and 2018 growing seasons, the researchers sampled 200 cropped allotment plots across ten British cities. Each city contributed four sites, one randomly selected per quadrant, and each site contributed five plots. Each plot supplied soil beneath two crops, one annual and one perennial when both were present. The measurements describe cropped ground within mixed allotments. Organic carbon was measured on dried, carbonate-depleted soil from 0–10 and 10–20 cm cores using an elemental analyzer. Triplicate auger samples to 20 cm supplied the laboratory maximum water-holding-capacity assay, reported as retained water mass per unit dry soil mass. Crop positions and depth increments were subsamples within plots. NatMap classified the sites in the nine English and Welsh study cities into ten soil types. Edinburgh lacked map coverage. The types describe pre-existing soils across sites, without experimental assignment. |
| E4 | https://doi.org/10.1016/j.scitotenv.2021.146199; Results 3.2, Table 3 and Figure 4G | supports | Figure 4G shows median laboratory water-holding capacity of approximately 87% for loamy and clayey coastal-flat soils with naturally high groundwater and 63–64% for lime-rich loamy and clayey soils with impeded drainage. Table 3 gives an overall soil-type effect, F(9, 184.82) = 5.39, P &lt; 0.0001. No pairwise test for these two plotted medians was reported. |
| E5 | https://doi.org/10.1016/j.scitotenv.2021.146199; Results 3.3 and Figure 5 | supports | The study reports median topsoil organic carbon of 58.15 mg C/g in the allotment survey and 23.5 mg C/g for rural arable and horticultural land. The latter comes from NatMap lookups at 88 selected locations surrounding nine cities. The paired regional test gave t = 7.80, df = 8, P &lt; 0.0001. Edinburgh was outside this comparison. The two published medians give a ratio of 2.47, or about 147% higher using the rural value as denominator. The abstract describes a 250% increase. The graph retains the two measured or mapped concentrations and their provenance. |

## Limits And Additional Notes

- The rural comparator was drawn from a soil map. Plots received no assigned management intervention. Adding surveyed management practices to the models did not improve their fit. These data cannot establish a compost effect, a temporal change in carbon, or the effect of garden management on water retention.
- The two published medians give a ratio of 2.47, or about 147% higher using the rural value as denominator. The abstract describes a 250% increase. The graph retains the two measured or mapped concentrations and their provenance.
- The authors did not identify the individual crop at each core, and the allotments contained both annual and perennial crops. The depth comparison was observational.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T061206Z-british-allotment-cropped-topsoil
kind: record
repository: CultureBotAI/HabitatMech
title: Cropped British allotment topsoil and its regional comparison
started_at: '2026-12-17T06:10:20.431296Z'
finished_at: '2026-12-17T06:12:06.635418Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second reader verified field crop-bed selection, the two sampling
    designs, the Figure 4G graphical medians, the omnibus soil-type test, the rural
    map data and df=8 paired test, and the difference between the median ratio and
    the abstract wording.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 4G shows median laboratory water-holding capacity of approximately
  87% for loamy and clayey coastal-flat soils with naturally high groundwater and
  63–64% for lime-rich loamy and clayey soils with impeded drainage. Table 3 gives
  an overall soil-type effect, F(9, 184.82) = 5.39, P < 0.0001. No pairwise test for
  these two plotted medians was reported. The study reports median topsoil organic
  carbon of 58.15 mg C/g in the allotment survey and 23.5 mg C/g for rural arable
  and horticultural land. The latter comes from NatMap lookups at 88 selected locations
  surrounding nine cities. The paired regional test gave t = 7.80, df = 8, P < 0.0001.
  Edinburgh was outside this comparison.
source:
  git_revision: fac6040fc837f7396ce040bb72ca78d8dfcadfac
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: a0a97c95b8dad20f971063c8e93d0107b64790b17356a692ea640cbceff904b3
    role: target
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261216T002627Z-st-paul-vegetable-garden-soil-chemistry/review.yaml
    sha256: 00e213c99b428429bacddce2ac2373ba30e2686ebd5f35b1700f149e426fc6b4
    role: context
targets:
- target_id: ENVO:00005779
  label: vegetable garden soil
  path: data/habitats/terrestrial/vegetable_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
scope:
  description: In the 2017 and 2018 growing seasons, the researchers sampled 200 cropped
    allotment plots across ten British cities. Each city contributed four sites, one
    randomly selected per quadrant, and each site contributed five plots. Each plot
    supplied soil beneath two crops, one annual and one perennial when both were present.
    The measurements describe cropped ground within mixed allotments.
  selection: The native ENVO definition covers soil in gardens used to grow vegetables.
    Its PREGO attestation counts one taxon. The independently selected field study
    concerns soil sampled directly beneath crops in allotment food gardens. Crop identities
    were not specified for individual cores.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005779
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: ENVO:00005779
  summary: The native ENVO definition covers soil in gardens used to grow vegetables.
    Its PREGO attestation counts one taxon. The independently selected field study
    concerns soil sampled directly beneath crops in allotment food gardens. Crop identities
    were not specified for individual cores.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
  accessed_at: '2026-12-17T06:12:06.635418Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T002627Z-st-paul-vegetable-garden-soil-chemistry/review.yaml
  locator: Earlier vegetable garden soil review
  summary: The prior graphs cover an Austrian combined amendment in washed raised-bed
    soil and a Saint Paul compost experiment. The British field survey adds crop-bed
    water retention by mapped soil type and an independent regional carbon comparison.
  snapshot_sha256: 00e213c99b428429bacddce2ac2373ba30e2686ebd5f35b1700f149e426fc6b4
  accessed_at: '2026-12-17T06:12:06.635418Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2021.146199
  locator: Methods 2.1–2.7
  summary: In the 2017 and 2018 growing seasons, the researchers sampled 200 cropped
    allotment plots across ten British cities. Each city contributed four sites, one
    randomly selected per quadrant, and each site contributed five plots. Each plot
    supplied soil beneath two crops, one annual and one perennial when both were present.
    The measurements describe cropped ground within mixed allotments. Organic carbon
    was measured on dried, carbonate-depleted soil from 0–10 and 10–20 cm cores using
    an elemental analyzer. Triplicate auger samples to 20 cm supplied the laboratory
    maximum water-holding-capacity assay, reported as retained water mass per unit
    dry soil mass. Crop positions and depth increments were subsamples within plots.
    NatMap classified the sites in the nine English and Welsh study cities into ten
    soil types. Edinburgh lacked map coverage. The types describe pre-existing soils
    across sites, without experimental assignment.
  snapshot_sha256: 5fc4f5b1097c022345065b6e233d526ec7db53bf830c997febea3a1a6093502b
  accessed_at: '2026-12-17T06:12:06.635418Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2021.146199
  locator: Results 3.2, Table 3 and Figure 4G
  summary: Figure 4G shows median laboratory water-holding capacity of approximately
    87% for loamy and clayey coastal-flat soils with naturally high groundwater and
    63–64% for lime-rich loamy and clayey soils with impeded drainage. Table 3 gives
    an overall soil-type effect, F(9, 184.82) = 5.39, P < 0.0001. No pairwise test
    for these two plotted medians was reported.
  snapshot_sha256: 5fc4f5b1097c022345065b6e233d526ec7db53bf830c997febea3a1a6093502b
  accessed_at: '2026-12-17T06:12:06.635418Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2021.146199
  locator: Results 3.3 and Figure 5
  summary: The study reports median topsoil organic carbon of 58.15 mg C/g in the
    allotment survey and 23.5 mg C/g for rural arable and horticultural land. The
    latter comes from NatMap lookups at 88 selected locations surrounding nine cities.
    The paired regional test gave t = 7.80, df = 8, P < 0.0001. Edinburgh was outside
    this comparison. The two published medians give a ratio of 2.47, or about 147%
    higher using the rural value as denominator. The abstract describes a 250% increase.
    The graph retains the two measured or mapped concentrations and their provenance.
  snapshot_sha256: 5fc4f5b1097c022345065b6e233d526ec7db53bf830c997febea3a1a6093502b
  accessed_at: '2026-12-17T06:12:06.635418Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vegetable_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/british-allotment-cropped-topsoil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/british-allotment-cropped-topsoil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/british-allotment-cropped-topsoil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water-holding capacity across mapped soils and organic carbon in cropped
    allotment topsoil
  outcome: supported
  summary: The rural comparator was drawn from a soil map. Plots received no assigned
    management intervention. Adding surveyed management practices to the models did
    not improve their fit. These data cannot establish a compost effect, a temporal
    change in carbon, or the effect of garden management on water retention. The two
    published medians give a ratio of 2.47, or about 147% higher using the rural value
    as denominator. The abstract describes a 250% increase. The graph retains the
    two measured or mapped concentrations and their provenance.
  target_ids:
  - ENVO:00005779
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: british-allotment-cropped-topsoil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The vegetable garden soil record lacks the British crop-bed soil water-retention
    and carbon comparisons
  description: The prior graphs cover an Austrian combined amendment in washed raised-bed
    soil and a Saint Paul compost experiment. The British field survey adds crop-bed
    water retention by mapped soil type and an independent regional carbon comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005779
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the British allotment field observations with the mapped soil classes,
    dry-soil water-retention denominator and regional carbon comparator.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both previous experiments and their provenance.
  - Represent the directly sampled crop beds and the map-based rural comparison with
    their different sampling units.
  - Keep the omnibus and regional tests distinct and use the published carbon concentrations.
  target_ids:
  - ENVO:00005779
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
limitations:
- The rural comparator was drawn from a soil map. Plots received no assigned management
  intervention. Adding surveyed management practices to the models did not improve
  their fit. These data cannot establish a compost effect, a temporal change in carbon,
  or the effect of garden management on water retention.
- The two published medians give a ratio of 2.47, or about 147% higher using the rural
  value as denominator. The abstract describes a 250% increase. The graph retains
  the two measured or mapped concentrations and their provenance.
- The authors did not identify the individual crop at each core, and the allotments
  contained both annual and perennial crops. The depth comparison was observational.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002627Z-st-paul-vegetable-garden-soil-chemistry
  relationship: follows_up
```
