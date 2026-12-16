# Prescribed fire frequency and mineral soil carbon stocks in a Minnesota oak savanna

- Review: 20261216T031147Z-cedar-creek-oak-savanna-fire
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:08:11.614146Z
- Finished UTC: 2026-12-16T03:11:47.366464Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 51 years of contrasting fire frequencies, the more frequently burned savanna plots had lower mineral-soil carbon stocks than the intermediately burned plots. The reported difference was 42.3 Mg C/ha for 0–20 cm and 98.5 Mg C/ha for 0–100 cm.

## Scope And Provenance

Cedar Creek Ecosystem Science Reserve, Minnesota. Mineral soil collected under tree and grass patches in oak savanna plots with intermediate and frequent prescribed burning.

Selection: The native owner denotes soil in an oak savanna. The treatment comparison uses plots the researchers explicitly classified as savanna. The broader experiment contained separate closed-canopy forest plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.65d0d2b2f2 | data/habitats/terrestrial/oak_savanna.yaml | generated | oak savanna soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |

## Scientific And Domain Assessments

### Long-term field fire frequency and soil carbon storage in oak savanna

evidence: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

Table 1 identifies the burn frequencies and sampled vegetation. Figure 3 compares cumulative soil carbon stocks across the same intermediate and frequent burn regimes within the savanna. The 0–100 cm stock includes the top 20 cm.

## Findings

### F1: The Cedar Creek experiment provides a field comparison for carbon stocks under two oak savanna fire regimes

minor / open / confirmed; issue key: cedar-creek-oak-savanna-fire.

Table 1 identifies the burn frequencies and sampled vegetation. Figure 3 compares cumulative soil carbon stocks across the same intermediate and frequent burn regimes within the savanna. The 0–100 cm stock includes the top 20 cm.

## Recommended Actions And Acceptance Checks

### ACT1

Add the within-savanna prescribed fire comparison for mineral soil carbon at two cumulative depths.

- Use absolute stock differences reported in the Results for intermediate versus frequent burning and preserve each depth interval.
- Distinguish the two intermediate plots from the three frequently burned plots. Avoid assigning the forest comparisons or a specific loss pathway to oak savanna soil.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oak_savanna.yaml; Native identity and source attestation | supports | The native owner denotes soil in an oak savanna. The treatment comparison uses plots the researchers explicitly classified as savanna. The broader experiment contained separate closed-canopy forest plots. |
| E2 | https://doi.org/10.1111/1365-2745.13351; Field sampling and processing, Table 1, and the within-savanna comparison in Results and Figure 3. | supports | The researchers compared mineral soil under trees and grasses among intermediate and frequently burned savanna plots. They reported absolute carbon stock differences for the 0–20 cm and 0–100 cm profiles. |
| E3 | https://doi.org/10.5061/dryad.02v6wwq07; Pellegrini et al. Dryad dataset record, abstract and related publication. | supports | The authors’ data record identifies the 51-year Cedar Creek field manipulation and corroborates the two published absolute stock differences. |

## Limits And Additional Notes

- Stocks were compared across plots after decades of treatment. The between-plot differences are not measured fluxes or changes from pre-treatment stock measurements at those plots.
- Vegetation structure differed across fire treatments. Deep cores represented fewer patches than the upper layers. The depth intervals overlap, so their carbon stock differences cannot be added.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T031147Z-cedar-creek-oak-savanna-fire
kind: record
repository: CultureBotAI/HabitatMech
title: Prescribed fire frequency and mineral soil carbon stocks in a Minnesota oak
  savanna
started_at: '2026-12-16T03:08:11.614146Z'
finished_at: '2026-12-16T03:11:47.366464Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 51 years of contrasting fire frequencies, the more frequently burned
  savanna plots had lower mineral-soil carbon stocks than the intermediately burned
  plots. The reported difference was 42.3 Mg C/ha for 0–20 cm and 98.5 Mg C/ha for
  0–100 cm.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oak_savanna.yaml
    sha256: fa41497c0d7e514615c3f31e1c2e0408b1eae67a9982f64e9f234d6c65857032
    role: target
  - path: reviews/structured/20261211T010426Z-oak-savanna-soil-applied-assay-graphs/review.yaml
    sha256: 0e880d49b2243488f7a40fdd5ca1b69897ca80dce33d1d56530d18f66fe713ac
    role: context
targets:
- target_id: habitatmech:GOLD.65d0d2b2f2
  label: oak savanna soil
  path: data/habitats/terrestrial/oak_savanna.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
scope:
  description: Cedar Creek Ecosystem Science Reserve, Minnesota. Mineral soil collected
    under tree and grass patches in oak savanna plots with intermediate and frequent
    prescribed burning.
  selection: The native owner denotes soil in an oak savanna. The treatment comparison
    uses plots the researchers explicitly classified as savanna. The broader experiment
    contained separate closed-canopy forest plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.65d0d2b2f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oak_savanna.yaml
  locator: Native identity and source attestation
  summary: The native owner denotes soil in an oak savanna. The treatment comparison
    uses plots the researchers explicitly classified as savanna. The broader experiment
    contained separate closed-canopy forest plots.
  snapshot_sha256: fa41497c0d7e514615c3f31e1c2e0408b1eae67a9982f64e9f234d6c65857032
  accessed_at: '2026-12-16T03:11:47.366464Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2745.13351
  locator: Field sampling and processing, Table 1, and the within-savanna comparison
    in Results and Figure 3.
  summary: The researchers compared mineral soil under trees and grasses among intermediate
    and frequently burned savanna plots. They reported absolute carbon stock differences
    for the 0–20 cm and 0–100 cm profiles.
  snapshot_sha256: e0c278c832cd581f36aaa0152e8277c3f75fec132b6d4cce0649dc2c2afb20df
  accessed_at: '2026-12-16T03:11:47.366464Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.02v6wwq07
  locator: Pellegrini et al. Dryad dataset record, abstract and related publication.
  summary: The authors’ data record identifies the 51-year Cedar Creek field manipulation
    and corroborates the two published absolute stock differences.
  snapshot_sha256: 5c836543af75e51f70e52a67bf2c5ce9f2761029c849dd404fee36fb22d23a6f
  accessed_at: '2026-12-16T03:11:47.366464Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oak_savanna.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cedar-creek-oak-savanna-fire/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cedar-creek-oak-savanna-fire/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cedar-creek-oak-savanna-fire/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Long-term field fire frequency and soil carbon storage in oak savanna
  outcome: supported
  summary: Table 1 identifies the burn frequencies and sampled vegetation. Figure
    3 compares cumulative soil carbon stocks across the same intermediate and frequent
    burn regimes within the savanna. The 0–100 cm stock includes the top 20 cm.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: cedar-creek-oak-savanna-fire
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Cedar Creek experiment provides a field comparison for carbon stocks
    under two oak savanna fire regimes
  description: Table 1 identifies the burn frequencies and sampled vegetation. Figure
    3 compares cumulative soil carbon stocks across the same intermediate and frequent
    burn regimes within the savanna. The 0–100 cm stock includes the top 20 cm.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the within-savanna prescribed fire comparison for mineral soil
    carbon at two cumulative depths.
  finding_ids:
  - F1
  acceptance_checks:
  - Use absolute stock differences reported in the Results for intermediate versus
    frequent burning and preserve each depth interval.
  - Distinguish the two intermediate plots from the three frequently burned plots.
    Avoid assigning the forest comparisons or a specific loss pathway to oak savanna
    soil.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
limitations:
- Stocks were compared across plots after decades of treatment. The between-plot differences
  are not measured fluxes or changes from pre-treatment stock measurements at those
  plots.
- Vegetation structure differed across fire treatments. Deep cores represented fewer
  patches than the upper layers. The depth intervals overlap, so their carbon stock
  differences cannot be added.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T010426Z-oak-savanna-soil-applied-assay-graphs
  relationship: The prior review documents the source identity and its existing qualifications.
```
