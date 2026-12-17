# Soil salinity and plant cover in salt-addition experiments at the Porter–Blohm marsh–upland boundary

- Review: 20261217T003238Z-porter-blohm-marsh-upland-soil-salinity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:31:26.481656Z
- Finished UTC: 2026-12-17T00:32:38.268657Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a degraded marsh–upland transition at Porter–Blohm, adding salt to soil raised estimated porewater salinity and reduced upland plant cover. A second set of plots at the active boundary also lost upland cover. The measured shift in boundary position had P = 0.06.

## Scope And Provenance

Soils beside and across the marsh–upland boundary at Porter–Blohm in Elkhorn Slough, California, and the adjacent fully tidal reference ecotone.

Selection: The tidal reference was sampled within a present-day marsh–upland ecotone. The treatment series included an invaded former transition with surviving marsh vegetation and a separate experiment centered on the active boundary.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e7080e54ba10d7d6511717c99f47004a3f4068d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |

## Scientific And Domain Assessments

### Soil salt additions and vegetation responses at the edge of a tidally restricted marsh

evidence: supported. Targets: habitatmech:GOLD.0bf8cdd127.

Fresquez sampled the top 10 cm in 30 plots across six blocks in an invaded former ecotone at Porter–Blohm. Native marsh vegetation still covered at least 30% of each block. The comparison site was the midpoint of an adjacent fully tidal marsh–upland ecotone. Before treatment, reconstructed soil porewater salinity averaged 2.89 ppt in the restricted marsh plots and 29.25 ppt at the fully tidal ecotone. This comparison involves two different sites. Soil salt additions raised calculated porewater salinity in the degraded plots. The six-group comparison, including untreated plots and the tidal reference, yielded P = 0.0012. Three intermediate treatments overlapped the reference in pairwise comparisons. After three monthly applications, upland plant cover averaged 69% in controls and 3.2–23.7% across the four salt treatments. Marsh plant cover showed no treatment effect at this assessment (P = 0.45). A second experiment compared seven untreated and seven salt-treated plots centered on the contemporary marsh–upland boundary. Treated plots had lower upland cover (P = 0.017). The tests for marsh cover (P = 0.69) and landward boundary movement (P = 0.06) did not meet the 0.05 threshold.

## Findings

### F1: A controlled soil salinity experiment and a boundary-centered follow-up link salt addition to reduced upland cover

minor / open / confirmed; issue key: porter-blohm-marsh-upland-soil-salinity.

Fresquez sampled the top 10 cm in 30 plots across six blocks in an invaded former ecotone at Porter–Blohm. Native marsh vegetation still covered at least 30% of each block. The comparison site was the midpoint of an adjacent fully tidal marsh–upland ecotone. Before treatment, reconstructed soil porewater salinity averaged 2.89 ppt in the restricted marsh plots and 29.25 ppt at the fully tidal ecotone. This comparison involves two different sites. Soil salt additions raised calculated porewater salinity in the degraded plots. The six-group comparison, including untreated plots and the tidal reference, yielded P = 0.0012. Three intermediate treatments overlapped the reference in pairwise comparisons. After three monthly applications, upland plant cover averaged 69% in controls and 3.2–23.7% across the four salt treatments. Marsh plant cover showed no treatment effect at this assessment (P = 0.45). A second experiment compared seven untreated and seven salt-treated plots centered on the contemporary marsh–upland boundary. Treated plots had lower upland cover (P = 0.017). The tests for marsh cover (P = 0.69) and landward boundary movement (P = 0.06) did not meet the 0.05 threshold.

## Recommended Actions And Acceptance Checks

### ACT1

Record the soil measurements, treatment comparisons and separately assessed boundary response.

- Identify which soil cores came from the degraded former ecotone and which came from the fully tidal reference.
- Keep the 2009 dose experiment distinct from the 2010–2011 boundary plots.
- Preserve the comparison group, null results and reported significance for each endpoint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh.yaml; Native identity and source attestation | supports | The tidal reference was sampled within a present-day marsh–upland ecotone. The treatment series included an invaded former transition with surviving marsh vegetation and a separate experiment centered on the active boundary. |
| E2 | https://escholarship.org/uc/item/14h0v9jn; Chapter 3, pp. 90–92 and Figure 1. Study layout, soil cores and tidal reference. | supports | Fresquez sampled the top 10 cm in 30 plots across six blocks in an invaded former ecotone at Porter–Blohm. Native marsh vegetation still covered at least 30% of each block. The comparison site was the midpoint of an adjacent fully tidal marsh–upland ecotone. |
| E3 | https://escholarship.org/uc/item/14h0v9jn; Chapter 3, Results, p. 98 and Figure 3A. Pretreatment comparison. | supports | Before treatment, reconstructed soil porewater salinity averaged 2.89 ppt in the restricted marsh plots and 29.25 ppt at the fully tidal ecotone. This comparison involves two different sites. |
| E4 | https://escholarship.org/uc/item/14h0v9jn; Chapter 3, Results, p. 98 and Figure 3B. Field treatment and post hoc groups. | supports | Soil salt additions raised calculated porewater salinity in the degraded plots. The six-group comparison, including untreated plots and the tidal reference, yielded P = 0.0012. Three intermediate treatments overlapped the reference in pairwise comparisons. |
| E5 | https://escholarship.org/uc/item/14h0v9jn; Chapter 3, Results, pp. 98–99 and Figure 4. First season, May 2009. | supports | After three monthly applications, upland plant cover averaged 69% in controls and 3.2–23.7% across the four salt treatments. Marsh plant cover showed no treatment effect at this assessment (P = 0.45). |
| E6 | https://escholarship.org/uc/item/14h0v9jn; Chapter 3, pp. 96–97 and 102–103, Figure 10. Separate 2010–2011 boundary experiment. | supports | A second experiment compared seven untreated and seven salt-treated plots centered on the contemporary marsh–upland boundary. Treated plots had lower upland cover (P = 0.017). The tests for marsh cover (P = 0.69) and landward boundary movement (P = 0.06) did not meet the 0.05 threshold. |

## Limits And Additional Notes

- The dissertation reports porewater salinity calculated from rehydrated soil and original moisture content.
- Tidal restriction and all other site differences were confounded in the baseline comparison.
- Changes in upland cover did not establish the underlying plant physiological mechanism or a significant shift of the boundary in the second experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T003238Z-porter-blohm-marsh-upland-soil-salinity
kind: record
repository: CultureBotAI/HabitatMech
title: Soil salinity and plant cover in salt-addition experiments at the Porter–Blohm
  marsh–upland boundary
started_at: '2026-12-17T00:31:26.481656Z'
finished_at: '2026-12-17T00:32:38.268657Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Chapter 3 of the original dissertation. Checked the position
    of each field experiment, soil sampling depth, baseline means, treatment comparisons
    and Figure 10 tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a degraded marsh–upland transition at Porter–Blohm, adding salt to soil
  raised estimated porewater salinity and reduced upland plant cover. A second set
  of plots at the active boundary also lost upland cover. The measured shift in boundary
  position had P = 0.06.
source:
  git_revision: 5e7080e54ba10d7d6511717c99f47004a3f4068d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: f18fa365170d23673acb02d4e3f16fb78f84cffb2860766722b522f5d6ac4c8e
    role: target
  - path: reviews/structured/20261216T051524Z-chesapeake-marsh-forest-soil/review.yaml
    sha256: 3d106110757a66aedfaf774272a194cbe9a0a013865a4c128c363a4a0167946f
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  label: wetland-upland transition salt marsh soil
  path: data/habitats/terrestrial/salt_marsh.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
scope:
  description: Soils beside and across the marsh–upland boundary at Porter–Blohm in
    Elkhorn Slough, California, and the adjacent fully tidal reference ecotone.
  selection: The tidal reference was sampled within a present-day marsh–upland ecotone.
    The treatment series included an invaded former transition with surviving marsh
    vegetation and a separate experiment centered on the active boundary.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh.yaml
  locator: Native identity and source attestation
  summary: The tidal reference was sampled within a present-day marsh–upland ecotone.
    The treatment series included an invaded former transition with surviving marsh
    vegetation and a separate experiment centered on the active boundary.
  snapshot_sha256: f18fa365170d23673acb02d4e3f16fb78f84cffb2860766722b522f5d6ac4c8e
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://escholarship.org/uc/item/14h0v9jn
  locator: Chapter 3, pp. 90–92 and Figure 1. Study layout, soil cores and tidal reference.
  summary: Fresquez sampled the top 10 cm in 30 plots across six blocks in an invaded
    former ecotone at Porter–Blohm. Native marsh vegetation still covered at least
    30% of each block. The comparison site was the midpoint of an adjacent fully tidal
    marsh–upland ecotone.
  snapshot_sha256: f9faea607b9d425c6e00fc07c7eb8ad935cc43023c264bab49ac113bd1b6f444
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://escholarship.org/uc/item/14h0v9jn
  locator: Chapter 3, Results, p. 98 and Figure 3A. Pretreatment comparison.
  summary: Before treatment, reconstructed soil porewater salinity averaged 2.89 ppt
    in the restricted marsh plots and 29.25 ppt at the fully tidal ecotone. This comparison
    involves two different sites.
  snapshot_sha256: f9faea607b9d425c6e00fc07c7eb8ad935cc43023c264bab49ac113bd1b6f444
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://escholarship.org/uc/item/14h0v9jn
  locator: Chapter 3, Results, p. 98 and Figure 3B. Field treatment and post hoc groups.
  summary: Soil salt additions raised calculated porewater salinity in the degraded
    plots. The six-group comparison, including untreated plots and the tidal reference,
    yielded P = 0.0012. Three intermediate treatments overlapped the reference in
    pairwise comparisons.
  snapshot_sha256: f9faea607b9d425c6e00fc07c7eb8ad935cc43023c264bab49ac113bd1b6f444
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://escholarship.org/uc/item/14h0v9jn
  locator: Chapter 3, Results, pp. 98–99 and Figure 4. First season, May 2009.
  summary: After three monthly applications, upland plant cover averaged 69% in controls
    and 3.2–23.7% across the four salt treatments. Marsh plant cover showed no treatment
    effect at this assessment (P = 0.45).
  snapshot_sha256: f9faea607b9d425c6e00fc07c7eb8ad935cc43023c264bab49ac113bd1b6f444
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://escholarship.org/uc/item/14h0v9jn
  locator: Chapter 3, pp. 96–97 and 102–103, Figure 10. Separate 2010–2011 boundary
    experiment.
  summary: A second experiment compared seven untreated and seven salt-treated plots
    centered on the contemporary marsh–upland boundary. Treated plots had lower upland
    cover (P = 0.017). The tests for marsh cover (P = 0.69) and landward boundary
    movement (P = 0.06) did not meet the 0.05 threshold.
  snapshot_sha256: f9faea607b9d425c6e00fc07c7eb8ad935cc43023c264bab49ac113bd1b6f444
  accessed_at: '2026-12-17T00:32:38.268657Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/porter-blohm-marsh-upland-soil-salinity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/porter-blohm-marsh-upland-soil-salinity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/porter-blohm-marsh-upland-soil-salinity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil salt additions and vegetation responses at the edge of a tidally restricted
    marsh
  outcome: supported
  summary: Fresquez sampled the top 10 cm in 30 plots across six blocks in an invaded
    former ecotone at Porter–Blohm. Native marsh vegetation still covered at least
    30% of each block. The comparison site was the midpoint of an adjacent fully tidal
    marsh–upland ecotone. Before treatment, reconstructed soil porewater salinity
    averaged 2.89 ppt in the restricted marsh plots and 29.25 ppt at the fully tidal
    ecotone. This comparison involves two different sites. Soil salt additions raised
    calculated porewater salinity in the degraded plots. The six-group comparison,
    including untreated plots and the tidal reference, yielded P = 0.0012. Three intermediate
    treatments overlapped the reference in pairwise comparisons. After three monthly
    applications, upland plant cover averaged 69% in controls and 3.2–23.7% across
    the four salt treatments. Marsh plant cover showed no treatment effect at this
    assessment (P = 0.45). A second experiment compared seven untreated and seven
    salt-treated plots centered on the contemporary marsh–upland boundary. Treated
    plots had lower upland cover (P = 0.017). The tests for marsh cover (P = 0.69)
    and landward boundary movement (P = 0.06) did not meet the 0.05 threshold.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: porter-blohm-marsh-upland-soil-salinity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled soil salinity experiment and a boundary-centered follow-up link
    salt addition to reduced upland cover
  description: Fresquez sampled the top 10 cm in 30 plots across six blocks in an
    invaded former ecotone at Porter–Blohm. Native marsh vegetation still covered
    at least 30% of each block. The comparison site was the midpoint of an adjacent
    fully tidal marsh–upland ecotone. Before treatment, reconstructed soil porewater
    salinity averaged 2.89 ppt in the restricted marsh plots and 29.25 ppt at the
    fully tidal ecotone. This comparison involves two different sites. Soil salt additions
    raised calculated porewater salinity in the degraded plots. The six-group comparison,
    including untreated plots and the tidal reference, yielded P = 0.0012. Three intermediate
    treatments overlapped the reference in pairwise comparisons. After three monthly
    applications, upland plant cover averaged 69% in controls and 3.2–23.7% across
    the four salt treatments. Marsh plant cover showed no treatment effect at this
    assessment (P = 0.45). A second experiment compared seven untreated and seven
    salt-treated plots centered on the contemporary marsh–upland boundary. Treated
    plots had lower upland cover (P = 0.017). The tests for marsh cover (P = 0.69)
    and landward boundary movement (P = 0.06) did not meet the 0.05 threshold.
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
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the soil measurements, treatment comparisons and separately
    assessed boundary response.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify which soil cores came from the degraded former ecotone and which came
    from the fully tidal reference.
  - Keep the 2009 dose experiment distinct from the 2010–2011 boundary plots.
  - Preserve the comparison group, null results and reported significance for each
    endpoint.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
limitations:
- The dissertation reports porewater salinity calculated from rehydrated soil and
  original moisture content.
- Tidal restriction and all other site differences were confounded in the baseline
  comparison.
- Changes in upland cover did not establish the underlying plant physiological mechanism
  or a significant shift of the boundary in the second experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T051524Z-chesapeake-marsh-forest-soil
  relationship: The Chesapeake review concerns carbon stocks across forest and salt-marsh
    boundaries. Fresquez provides complementary experimental evidence on soil salinity
    and upland plant cover at a California boundary.
```
