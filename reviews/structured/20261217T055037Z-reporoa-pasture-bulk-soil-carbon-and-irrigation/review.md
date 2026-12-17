# Irrigation history and topsoil carbon and nitrogen stocks in Reporoa grazed pastures

- Review: 20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:49:06.705462Z
- Finished UTC: 2026-12-17T05:50:37.990995Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across 14 pairs of grazed Reporoa pastures, soil under irrigation had a lower mean carbon stock to 0.2 m. A difference in nitrogen stock to 0.1 m reached statistical significance only in the 13-pair sensitivity analysis.

## Scope And Provenance

Bulk samples of grazed Pumice Soils from paired irrigated and non-irrigated areas in the Reporoa Basin, New Zealand, in 2017.

Selection: Millar analysed the sieved fine-earth fraction of whole pasture-soil samples after removing visible roots. The study provides a field example of pasture bulk soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 20104f7eeb69fcb1d04df8eaaab3b8270370617a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3f7014837a | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml | generated | pasture bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |

## Scientific And Domain Assessments

### Pasture irrigation history and shallow soil carbon and nitrogen stocks in Reporoa

evidence: supported. Targets: habitatmech:GOLD.3f7014837a.

Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin in 2017. Each pair included a pasture area irrigated for more than three years and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis was homogenised, sieved to less than 2 mm and separated from visible roots. On an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79 t C/ha under irrigation and 82.65 t C/ha without irrigation across all 14 pairs (P = 0.036). Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively. Across all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically inconclusive. After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha and non-irrigated soil 4.97 t N/ha at equivalent soil mass (P = 0.04).

## Findings

### F1: Reporoa paired pasture soils differed in shallow carbon stock and showed a site-sensitive nitrogen contrast

minor / open / confirmed; issue key: reporoa-pasture-bulk-soil-carbon-and-irrigation.

Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin in 2017. Each pair included a pasture area irrigated for more than three years and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis was homogenised, sieved to less than 2 mm and separated from visible roots. On an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79 t C/ha under irrigation and 82.65 t C/ha without irrigation across all 14 pairs (P = 0.036). Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively. Across all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically inconclusive. After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha and non-irrigated soil 4.97 t N/ha at equivalent soil mass (P = 0.04).

## Recommended Actions And Acceptance Checks

### ACT1

Add the two depth-specific stock comparisons with their paired sample sizes and the nitrogen sensitivity analysis.

- Verify the 14-pair carbon result at 0.2 m and both estimates after the specified site exclusion.
- Check the full-sample nitrogen result and retain the stated 0.1 m limit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml; Native identity and source attestation | supports | Millar analysed the sieved fine-earth fraction of whole pasture-soil samples after removing visible roots. The study provides a field example of pasture bulk soil. |
| E2 | https://hdl.handle.net/10289/12232; Sections 3.7.1 and 4.3, sample preparation and paired-site selection | supports | Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin in 2017. Each pair included a pasture area irrigated for more than three years and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis was homogenised, sieved to less than 2 mm and separated from visible roots. |
| E3 | https://hdl.handle.net/10289/12232; Table 4-3 and section 4.4.2, 0.2 m cumulative carbon stock | supports | On an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79 t C/ha under irrigation and 82.65 t C/ha without irrigation across all 14 pairs (P = 0.036). Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively. |
| E4 | https://hdl.handle.net/10289/12232; Table 4-4 and section 4.4.2, 0.1 m cumulative nitrogen stock | supports | Across all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically inconclusive. After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha and non-irrigated soil 4.97 t N/ha at equivalent soil mass (P = 0.04). |

## Limits And Additional Notes

- The study compared existing irrigation histories. Stock differences measured at one sampling campaign cannot establish temporal losses or isolate a microbial pathway.
- The nitrogen result at 0.1 m depends on excluding one potentially mismatched pair. The carbon result applies to the sampled shallow layer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation
kind: record
repository: CultureBotAI/HabitatMech
title: Irrigation history and topsoil carbon and nitrogen stocks in Reporoa grazed
  pastures
started_at: '2026-12-17T05:49:06.705462Z'
finished_at: '2026-12-17T05:50:37.990995Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked site selection, root removal, sieving and equivalent
    soil mass estimates in the original thesis. Read both inclusion sets in Tables
    4-3 and 4-4 and the paired tests reported in section 4.4.2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across 14 pairs of grazed Reporoa pastures, soil under irrigation had a lower
  mean carbon stock to 0.2 m. A difference in nitrogen stock to 0.1 m reached statistical
  significance only in the 13-pair sensitivity analysis.
source:
  git_revision: 20104f7eeb69fcb1d04df8eaaab3b8270370617a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
    sha256: a08ef67e8afa78af043127a39ca974bd129396ffe093ac5c5a32bc7c81aa8603
    role: target
  - path: reviews/structured/20261216T084943Z-winchmore-pasture-bulk-soil-olsen-p/review.yaml
    sha256: 62a1f301448c17c0eff60ec4fb9b7c1a65e035f82a70191a87a88c123e931418
    role: context
targets:
- target_id: habitatmech:GOLD.3f7014837a
  label: pasture bulk soil
  path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
scope:
  description: Bulk samples of grazed Pumice Soils from paired irrigated and non-irrigated
    areas in the Reporoa Basin, New Zealand, in 2017.
  selection: Millar analysed the sieved fine-earth fraction of whole pasture-soil
    samples after removing visible roots. The study provides a field example of pasture
    bulk soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3f7014837a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  locator: Native identity and source attestation
  summary: Millar analysed the sieved fine-earth fraction of whole pasture-soil samples
    after removing visible roots. The study provides a field example of pasture bulk
    soil.
  snapshot_sha256: a08ef67e8afa78af043127a39ca974bd129396ffe093ac5c5a32bc7c81aa8603
  accessed_at: '2026-12-17T05:50:37.990995Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://hdl.handle.net/10289/12232
  locator: Sections 3.7.1 and 4.3, sample preparation and paired-site selection
  summary: Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin
    in 2017. Each pair included a pasture area irrigated for more than three years
    and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis
    was homogenised, sieved to less than 2 mm and separated from visible roots.
  snapshot_sha256: 067de1d45b84f238efabfe7ba0c521ba1e2e9c1b42e6274bd46daa9a83fdb2b9
  accessed_at: '2026-12-17T05:50:37.990995Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/10289/12232
  locator: Table 4-3 and section 4.4.2, 0.2 m cumulative carbon stock
  summary: On an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79
    t C/ha under irrigation and 82.65 t C/ha without irrigation across all 14 pairs
    (P = 0.036). Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively.
  snapshot_sha256: 067de1d45b84f238efabfe7ba0c521ba1e2e9c1b42e6274bd46daa9a83fdb2b9
  accessed_at: '2026-12-17T05:50:37.990995Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/10289/12232
  locator: Table 4-4 and section 4.4.2, 0.1 m cumulative nitrogen stock
  summary: Across all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically
    inconclusive. After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha
    and non-irrigated soil 4.97 t N/ha at equivalent soil mass (P = 0.04).
  snapshot_sha256: 067de1d45b84f238efabfe7ba0c521ba1e2e9c1b42e6274bd46daa9a83fdb2b9
  accessed_at: '2026-12-17T05:50:37.990995Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reporoa-pasture-bulk-soil-carbon-and-irrigation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reporoa-pasture-bulk-soil-carbon-and-irrigation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reporoa-pasture-bulk-soil-carbon-and-irrigation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Pasture irrigation history and shallow soil carbon and nitrogen stocks in
    Reporoa
  outcome: supported
  summary: Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin
    in 2017. Each pair included a pasture area irrigated for more than three years
    and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis
    was homogenised, sieved to less than 2 mm and separated from visible roots. On
    an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79 t C/ha under
    irrigation and 82.65 t C/ha without irrigation across all 14 pairs (P = 0.036).
    Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively. Across
    all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically inconclusive.
    After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha and non-irrigated
    soil 4.97 t N/ha at equivalent soil mass (P = 0.04).
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: reporoa-pasture-bulk-soil-carbon-and-irrigation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Reporoa paired pasture soils differed in shallow carbon stock and showed
    a site-sensitive nitrogen contrast
  description: Millar sampled grazed Pumice Soils in 14 pairs across the Reporoa Basin
    in 2017. Each pair included a pasture area irrigated for more than three years
    and a never-irrigated area within 100 m. Soil for carbon and nitrogen analysis
    was homogenised, sieved to less than 2 mm and separated from visible roots. On
    an equivalent soil mass basis, mean carbon stock to 0.2 m was 77.79 t C/ha under
    irrigation and 82.65 t C/ha without irrigation across all 14 pairs (P = 0.036).
    Excluding pair F11-35 gave means of 79.41 and 85.34 t C/ha, respectively. Across
    all 14 pairs, the difference in nitrogen stock to 0.1 m was statistically inconclusive.
    After exclusion of pair F11-35, irrigated soil averaged 4.73 t N/ha and non-irrigated
    soil 4.97 t N/ha at equivalent soil mass (P = 0.04).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two depth-specific stock comparisons with their paired sample
    sizes and the nitrogen sensitivity analysis.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the 14-pair carbon result at 0.2 m and both estimates after the specified
    site exclusion.
  - Check the full-sample nitrogen result and retain the stated 0.1 m limit.
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
limitations:
- The study compared existing irrigation histories. Stock differences measured at
  one sampling campaign cannot establish temporal losses or isolate a microbial pathway.
- The nitrogen result at 0.1 m depends on excluding one potentially mismatched pair.
  The carbon result applies to the sampled shallow layer.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T084943Z-winchmore-pasture-bulk-soil-olsen-p
  relationship: The Winchmore review documents a separate pasture phosphorus trial.
    Reporoa provides independent measurements of carbon and nitrogen stocks under
    contrasting irrigation histories.
```
