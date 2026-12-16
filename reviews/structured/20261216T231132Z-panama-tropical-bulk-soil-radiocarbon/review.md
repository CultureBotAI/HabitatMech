# Radiocarbon in tropical forest bulk soil and carbon dioxide released under warming

- Review: 20261216T231132Z-panama-tropical-bulk-soil-radiocarbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:10:33.402172Z
- Finished UTC: 2026-12-16T23:11:32.854194Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Warming increased the radiocarbon content of soil carbon dioxide during the wet season. Bulk soil to 20 cm had a radiocarbon signature consistent with a possible source of older carbon. Under common incubation conditions, gas released by soils from the two treatments had similar radiocarbon values.

## Scope And Provenance

Paired plots at the SWELTR forest soil warming experiment in Panama, bulk mineral soil collected there, and the field and laboratory carbon dioxide measurements in 2019.

Selection: The GOLD record identifies bulk soil from a tropical forest. McFarlane and colleagues measured radiocarbon in depth-resolved cores, then compared these materials with gas emitted from the plots and with gas from incubated subsamples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dbd467eaece2eb0492febfcd8c850cb176eda7ab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2ed60169c | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml | generated | tropical forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |

## Scientific And Domain Assessments

### Carbon isotope differences among bulk mineral soil, field emissions and incubated core material

evidence: supported. Targets: habitatmech:GOLD.e2ed60169c.

In October 2019, the researchers collected soil cores from five paired warmed and control plots in a lowland Panamanian forest. Each core was divided into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation measurements. The experiment warmed soil by about 4 °C. The researchers compared the radiocarbon content of carbon dioxide emitted from warmed and control plots during the dry and wet seasons of 2019. Wet-season soil carbon dioxide from warmed plots had a mean Δ¹⁴C value 12 ± 5‰ above controls. The study detected a warming effect in the wet season and no significant contrast in the dry season. The upper 20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide emitted in the field. The authors interpreted this contrast as evidence that upper mineral soil could supply some of the older carbon. When core material from warmed and control plots was incubated at the same temperature and field moisture, the Δ¹⁴C values of carbon dioxide released from the two groups were similar. The incubation omitted fresh plant inputs.

## Findings

### F1: Radiocarbon measurements distinguish the wet-season field response from the comparison in incubated bulk soil

minor / open / confirmed; issue key: panama-tropical-bulk-soil-radiocarbon.

In October 2019, the researchers collected soil cores from five paired warmed and control plots in a lowland Panamanian forest. Each core was divided into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation measurements. The experiment warmed soil by about 4 °C. The researchers compared the radiocarbon content of carbon dioxide emitted from warmed and control plots during the dry and wet seasons of 2019. Wet-season soil carbon dioxide from warmed plots had a mean Δ¹⁴C value 12 ± 5‰ above controls. The study detected a warming effect in the wet season and no significant contrast in the dry season. The upper 20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide emitted in the field. The authors interpreted this contrast as evidence that upper mineral soil could supply some of the older carbon. When core material from warmed and control plots was incubated at the same temperature and field moisture, the Δ¹⁴C values of carbon dioxide released from the two groups were similar. The incubation omitted fresh plant inputs.

## Recommended Actions And Acceptance Checks

### ACT1

Add the depth-resolved bulk-soil study and keep its field response, laboratory comparison and inferred carbon source distinct.

- Verify the five paired plots and four sampled depth intervals.
- Report radiocarbon enrichment in per mille, not as a direct estimate of the age of an individual soil carbon pool.
- Keep the field gas separate from the carbon dioxide collected during incubation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml; Native identity and source attestation | supports | The GOLD record identifies bulk soil from a tropical forest. McFarlane and colleagues measured radiocarbon in depth-resolved cores, then compared these materials with gas emitted from the plots and with gas from incubated subsamples. |
| E2 | https://doi.org/10.1038/s41467-024-51422-6; Methods, SWELTR plots and collection of bulk soil by depth. | supports | In October 2019, the researchers collected soil cores from five paired warmed and control plots in a lowland Panamanian forest. Each core was divided into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation measurements. |
| E3 | https://doi.org/10.1038/s41467-024-51422-6; Methods, chamber sampling and Figure 2a. | supports | The experiment warmed soil by about 4 °C. The researchers compared the radiocarbon content of carbon dioxide emitted from warmed and control plots during the dry and wet seasons of 2019. |
| E4 | https://doi.org/10.1038/s41467-024-51422-6; Results and Figure 2a, wet and dry season contrasts. | supports | Wet-season soil carbon dioxide from warmed plots had a mean Δ¹⁴C value 12 ± 5‰ above controls. The study detected a warming effect in the wet season and no significant contrast in the dry season. |
| E5 | https://doi.org/10.1038/s41467-024-51422-6; Discussion and supplementary Figure 3, bulk soil and field carbon dioxide. | supports | The upper 20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide emitted in the field. The authors interpreted this contrast as evidence that upper mineral soil could supply some of the older carbon. |
| E6 | https://doi.org/10.1038/s41467-024-51422-6; Methods and supplementary Figure 3, incubation of field-moist soil cores after removal of large root fragments. | supports | When core material from warmed and control plots was incubated at the same temperature and field moisture, the Δ¹⁴C values of carbon dioxide released from the two groups were similar. The incubation omitted fresh plant inputs. |

## Limits And Additional Notes

- The isotopic contrast permits multiple explanations, including depletion of younger carbon and a contribution from stimulated decomposition of older organic matter.
- No transport rate or exact age of a distinct source pool was measured.
- The wet-season field effect does not generalize to the laboratory incubations or both seasons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T231132Z-panama-tropical-bulk-soil-radiocarbon
kind: record
repository: CultureBotAI/HabitatMech
title: Radiocarbon in tropical forest bulk soil and carbon dioxide released under
  warming
started_at: '2026-12-16T23:10:33.402172Z'
finished_at: '2026-12-16T23:11:32.854194Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary study's field design, depth increments,
    Figure 2 and the discussion of supplementary Figure 3. Kept the possible source
    inferred from isotopes separate from the direct measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Warming increased the radiocarbon content of soil carbon dioxide during the
  wet season. Bulk soil to 20 cm had a radiocarbon signature consistent with a possible
  source of older carbon. Under common incubation conditions, gas released by soils
  from the two treatments had similar radiocarbon values.
source:
  git_revision: dbd467eaece2eb0492febfcd8c850cb176eda7ab
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
    sha256: fb56ca06ea908652de43369d08647c013e38ed24a27a5bc4954c44e8c32486e0
    role: target
  - path: reviews/structured/20261216T125026Z-panama-tropical-bulk-soil-throughfall/review.yaml
    sha256: 8e60226c0098375b848f1400201a104af903b72fb678103e4bc270e07b8c876e
    role: context
targets:
- target_id: habitatmech:GOLD.e2ed60169c
  label: tropical forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
scope:
  description: Paired plots at the SWELTR forest soil warming experiment in Panama,
    bulk mineral soil collected there, and the field and laboratory carbon dioxide
    measurements in 2019.
  selection: The GOLD record identifies bulk soil from a tropical forest. McFarlane
    and colleagues measured radiocarbon in depth-resolved cores, then compared these
    materials with gas emitted from the plots and with gas from incubated subsamples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2ed60169c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  locator: Native identity and source attestation
  summary: The GOLD record identifies bulk soil from a tropical forest. McFarlane
    and colleagues measured radiocarbon in depth-resolved cores, then compared these
    materials with gas emitted from the plots and with gas from incubated subsamples.
  snapshot_sha256: fb56ca06ea908652de43369d08647c013e38ed24a27a5bc4954c44e8c32486e0
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-51422-6
  locator: Methods, SWELTR plots and collection of bulk soil by depth.
  summary: In October 2019, the researchers collected soil cores from five paired
    warmed and control plots in a lowland Panamanian forest. Each core was divided
    into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation
    measurements.
  snapshot_sha256: 28fda8c069faf9b39312f41e95718cf8682db3a1c27be59e9008ba9d66b53f31
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-51422-6
  locator: Methods, chamber sampling and Figure 2a.
  summary: The experiment warmed soil by about 4 °C. The researchers compared the
    radiocarbon content of carbon dioxide emitted from warmed and control plots during
    the dry and wet seasons of 2019.
  snapshot_sha256: 28fda8c069faf9b39312f41e95718cf8682db3a1c27be59e9008ba9d66b53f31
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-51422-6
  locator: Results and Figure 2a, wet and dry season contrasts.
  summary: Wet-season soil carbon dioxide from warmed plots had a mean Δ¹⁴C value
    12 ± 5‰ above controls. The study detected a warming effect in the wet season
    and no significant contrast in the dry season.
  snapshot_sha256: 28fda8c069faf9b39312f41e95718cf8682db3a1c27be59e9008ba9d66b53f31
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-51422-6
  locator: Discussion and supplementary Figure 3, bulk soil and field carbon dioxide.
  summary: The upper 20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide
    emitted in the field. The authors interpreted this contrast as evidence that upper
    mineral soil could supply some of the older carbon.
  snapshot_sha256: 28fda8c069faf9b39312f41e95718cf8682db3a1c27be59e9008ba9d66b53f31
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-51422-6
  locator: Methods and supplementary Figure 3, incubation of field-moist soil cores
    after removal of large root fragments.
  summary: When core material from warmed and control plots was incubated at the same
    temperature and field moisture, the Δ¹⁴C values of carbon dioxide released from
    the two groups were similar. The incubation omitted fresh plant inputs.
  snapshot_sha256: 28fda8c069faf9b39312f41e95718cf8682db3a1c27be59e9008ba9d66b53f31
  accessed_at: '2026-12-16T23:11:32.854194Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/panama-tropical-bulk-soil-radiocarbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/panama-tropical-bulk-soil-radiocarbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/panama-tropical-bulk-soil-radiocarbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon isotope differences among bulk mineral soil, field emissions and incubated
    core material
  outcome: supported
  summary: In October 2019, the researchers collected soil cores from five paired
    warmed and control plots in a lowland Panamanian forest. Each core was divided
    into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation
    measurements. The experiment warmed soil by about 4 °C. The researchers compared
    the radiocarbon content of carbon dioxide emitted from warmed and control plots
    during the dry and wet seasons of 2019. Wet-season soil carbon dioxide from warmed
    plots had a mean Δ¹⁴C value 12 ± 5‰ above controls. The study detected a warming
    effect in the wet season and no significant contrast in the dry season. The upper
    20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide emitted in the
    field. The authors interpreted this contrast as evidence that upper mineral soil
    could supply some of the older carbon. When core material from warmed and control
    plots was incubated at the same temperature and field moisture, the Δ¹⁴C values
    of carbon dioxide released from the two groups were similar. The incubation omitted
    fresh plant inputs.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: panama-tropical-bulk-soil-radiocarbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Radiocarbon measurements distinguish the wet-season field response from the
    comparison in incubated bulk soil
  description: In October 2019, the researchers collected soil cores from five paired
    warmed and control plots in a lowland Panamanian forest. Each core was divided
    into four intervals spanning 0–100 cm for bulk-soil radiocarbon and incubation
    measurements. The experiment warmed soil by about 4 °C. The researchers compared
    the radiocarbon content of carbon dioxide emitted from warmed and control plots
    during the dry and wet seasons of 2019. Wet-season soil carbon dioxide from warmed
    plots had a mean Δ¹⁴C value 12 ± 5‰ above controls. The study detected a warming
    effect in the wet season and no significant contrast in the dry season. The upper
    20 cm of bulk soil had a higher Δ¹⁴C value than carbon dioxide emitted in the
    field. The authors interpreted this contrast as evidence that upper mineral soil
    could supply some of the older carbon. When core material from warmed and control
    plots was incubated at the same temperature and field moisture, the Δ¹⁴C values
    of carbon dioxide released from the two groups were similar. The incubation omitted
    fresh plant inputs.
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
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the depth-resolved bulk-soil study and keep its field response,
    laboratory comparison and inferred carbon source distinct.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the five paired plots and four sampled depth intervals.
  - Report radiocarbon enrichment in per mille, not as a direct estimate of the age
    of an individual soil carbon pool.
  - Keep the field gas separate from the carbon dioxide collected during incubation.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
limitations:
- The isotopic contrast permits multiple explanations, including depletion of younger
  carbon and a contribution from stimulated decomposition of older organic matter.
- No transport rate or exact age of a distinct source pool was measured.
- The wet-season field effect does not generalize to the laboratory incubations or
  both seasons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T125026Z-panama-tropical-bulk-soil-throughfall
  relationship: The prior review added a throughfall-exclusion community study. The
    existing warming graph covers carbon dioxide flux partitioning. These measurements
    address the source of the carbon using radiocarbon.
```
