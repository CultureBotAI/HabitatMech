# Microbial spacing and bacterial richness on North Sea sand grains

- Review: 20261219T035206Z-helgoland-sand-grain-community-and-surface-relief
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:51:10.976405Z
- Finished UTC: 2026-12-19T03:52:06.758372Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial cells were closer together in protected parts of sand grains than on exposed surfaces. Individual grains also carried thousands of bacterial sequence clusters in a separate sequencing survey.

## Scope And Provenance

Surface sediment and selected individual sand grains from Helgoland Roads in the southern North Sea on 14 June 2016.

Selection: The sand record covers the sand material across sources. Its terrestrial GOLD path and its BacDive and PREGO counts do not specify these subtidal samples. Probandt and colleagues examined individual grains, which identifies the material independently of its setting.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c74eb3ec5dd55c168781e6516f312520df3def65.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000017 | data/habitats/terrestrial/sand.yaml | generated | sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000017 | The native validation passed. |
| overlay | passed | True | ENVO:01000017 | The native validation passed. |
| strict | passed | True | ENVO:01000017 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial spacing and bacterial richness on North Sea sand grains

evidence: supported. Targets: ENVO:01000017.

The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface material supplied samples for cell counts and imaging. This site-specific observation is independent of the records in the three source inventories. The authors distinguished mainly smooth, exposed surfaces from topographically sheltered areas on the grains. Imaging showed patchy microbial coverage. Mean cell spacing on exposed and protected areas was 4.5 ± 5.9 and 0.5 ± 0.7 µm, respectively. The algorithm excluded touching cells. The measured contrast describes surface-associated spacing under naturally occurring relief. Seventeen of the 22 individual grain samples produced sequence data. After normalization to 44,901 reads per sample the observed number of bacterial clusters at 97% sequence similarity ranged from 3,426 to 6,031 per grain. Direct counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells per cm³. This endpoint concerns the bulk sample. The paper estimated cells per grain through additional geometric calculations.

## Findings

### F1: The sand record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: helgoland-sand-grain-community-and-surface-relief.

The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface material supplied samples for cell counts and imaging. This site-specific observation is independent of the records in the three source inventories. The authors distinguished mainly smooth, exposed surfaces from topographically sheltered areas on the grains. Imaging showed patchy microbial coverage. Mean cell spacing on exposed and protected areas was 4.5 ± 5.9 and 0.5 ± 0.7 µm, respectively. The algorithm excluded touching cells. The measured contrast describes surface-associated spacing under naturally occurring relief. Seventeen of the 22 individual grain samples produced sequence data. After normalization to 44,901 reads per sample the observed number of bacterial clusters at 97% sequence similarity ranged from 3,426 to 6,031 per grain. Direct counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells per cm³. This endpoint concerns the bulk sample. The paper estimated cells per grain through additional geometric calculations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Probandt et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sand.yaml; Native identity and source attestation | supports | The sand record covers the sand material across sources. Its terrestrial GOLD path and its BacDive and PREGO counts do not specify these subtidal samples. Probandt and colleagues examined individual grains, which identifies the material independently of its setting. |
| E2 | https://doi.org/10.1038/ismej.2017.197; Sampling, p. 624. | supports | The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface material supplied samples for cell counts and imaging. This site-specific observation is independent of the records in the three source inventories. |
| E3 | https://doi.org/10.1038/ismej.2017.197; Visualization of microbial populations on sand grains, p. 626, Fig. 1. | supports | The authors distinguished mainly smooth, exposed surfaces from topographically sheltered areas on the grains. Imaging showed patchy microbial coverage. |
| E4 | https://doi.org/10.1038/ismej.2017.197; Results, p. 626, spatial measurements and Supplementary Fig. S4 cited there. | supports | Mean cell spacing on exposed and protected areas was 4.5 ± 5.9 and 0.5 ± 0.7 µm, respectively. The algorithm excluded touching cells. The measured contrast describes surface-associated spacing under naturally occurring relief. |
| E5 | https://doi.org/10.1038/ismej.2017.197; Results, pp. 626–627, individual grain richness and read normalization. | supports | Seventeen of the 22 individual grain samples produced sequence data. After normalization to 44,901 reads per sample the observed number of bacterial clusters at 97% sequence similarity ranged from 3,426 to 6,031 per grain. |
| E6 | https://doi.org/10.1038/ismej.2017.197; Microbial colonization density on sand grains, p. 626. | supports | Direct counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells per cm³. This endpoint concerns the bulk sample. The paper estimated cells per grain through additional geometric calculations. |

## Limits And Additional Notes

- The comparisons come from one collection at a single subtidal station. Surface relief was observed in place. The study did not manipulate it or directly measure shear or abrasion.
- The imaging algorithm could not distinguish touching cells. Spacing therefore describes separable cells and overestimates true distances. The sequencing assay counted 97% similarity clusters and does not determine species identity or cell numbers.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035206Z-helgoland-sand-grain-community-and-surface-relief
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial spacing and bacterial richness on North Sea sand grains
started_at: '2026-12-19T03:51:10.976405Z'
finished_at: '2026-12-19T03:52:06.758372Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Microscopy, separate
    normalized sequence counts and bulk cell counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial cells were closer together in protected parts of sand grains than
  on exposed surfaces. Individual grains also carried thousands of bacterial sequence
  clusters in a separate sequencing survey.
source:
  git_revision: c74eb3ec5dd55c168781e6516f312520df3def65
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sand.yaml
    sha256: 04adb485549ef22471a5750feef1d063e87889d64fbeb998c85d44226ce6c023
    role: target
  - path: reviews/structured/20261218T143929Z-quartz-sand-particle-size-and-ostrich-foot-friction/review.yaml
    sha256: 813be488ac1215d1c88f775c6f674a6471e0de3d73c5c2188ca1566df6e1734c
    role: context
targets:
- target_id: ENVO:01000017
  label: sand
  path: data/habitats/terrestrial/sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
scope:
  description: Surface sediment and selected individual sand grains from Helgoland
    Roads in the southern North Sea on 14 June 2016.
  selection: The sand record covers the sand material across sources. Its terrestrial
    GOLD path and its BacDive and PREGO counts do not specify these subtidal samples.
    Probandt and colleagues examined individual grains, which identifies the material
    independently of its setting.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000017
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sand.yaml
  locator: Native identity and source attestation
  summary: The sand record covers the sand material across sources. Its terrestrial
    GOLD path and its BacDive and PREGO counts do not specify these subtidal samples.
    Probandt and colleagues examined individual grains, which identifies the material
    independently of its setting.
  snapshot_sha256: 04adb485549ef22471a5750feef1d063e87889d64fbeb998c85d44226ce6c023
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2017.197
  locator: Sampling, p. 624.
  summary: The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface
    material supplied samples for cell counts and imaging. This site-specific observation
    is independent of the records in the three source inventories.
  snapshot_sha256: 544fb760ba7f2ecb632248df78081089be12433156648b5f32becd00a67f1862
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2017.197
  locator: Visualization of microbial populations on sand grains, p. 626, Fig. 1.
  summary: The authors distinguished mainly smooth, exposed surfaces from topographically
    sheltered areas on the grains. Imaging showed patchy microbial coverage.
  snapshot_sha256: 544fb760ba7f2ecb632248df78081089be12433156648b5f32becd00a67f1862
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2017.197
  locator: Results, p. 626, spatial measurements and Supplementary Fig. S4 cited there.
  summary: Mean cell spacing on exposed and protected areas was 4.5 ± 5.9 and 0.5
    ± 0.7 µm, respectively. The algorithm excluded touching cells. The measured contrast
    describes surface-associated spacing under naturally occurring relief.
  snapshot_sha256: 544fb760ba7f2ecb632248df78081089be12433156648b5f32becd00a67f1862
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2017.197
  locator: Results, pp. 626–627, individual grain richness and read normalization.
  summary: Seventeen of the 22 individual grain samples produced sequence data. After
    normalization to 44,901 reads per sample the observed number of bacterial clusters
    at 97% sequence similarity ranged from 3,426 to 6,031 per grain.
  snapshot_sha256: 544fb760ba7f2ecb632248df78081089be12433156648b5f32becd00a67f1862
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2017.197
  locator: Microbial colonization density on sand grains, p. 626.
  summary: Direct counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells
    per cm³. This endpoint concerns the bulk sample. The paper estimated cells per
    grain through additional geometric calculations.
  snapshot_sha256: 544fb760ba7f2ecb632248df78081089be12433156648b5f32becd00a67f1862
  accessed_at: '2026-12-19T03:52:06.758372Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/helgoland-sand-grain-community-and-surface-relief/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/helgoland-sand-grain-community-and-surface-relief/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-test-cardiac-source-split-653f4c1/.temp/helgoland-sand-grain-community-and-surface-relief/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial spacing and bacterial richness on North Sea sand grains
  outcome: supported
  summary: The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface
    material supplied samples for cell counts and imaging. This site-specific observation
    is independent of the records in the three source inventories. The authors distinguished
    mainly smooth, exposed surfaces from topographically sheltered areas on the grains.
    Imaging showed patchy microbial coverage. Mean cell spacing on exposed and protected
    areas was 4.5 ± 5.9 and 0.5 ± 0.7 µm, respectively. The algorithm excluded touching
    cells. The measured contrast describes surface-associated spacing under naturally
    occurring relief. Seventeen of the 22 individual grain samples produced sequence
    data. After normalization to 44,901 reads per sample the observed number of bacterial
    clusters at 97% sequence similarity ranged from 3,426 to 6,031 per grain. Direct
    counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells per cm³. This
    endpoint concerns the bulk sample. The paper estimated cells per grain through
    additional geometric calculations.
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: helgoland-sand-grain-community-and-surface-relief
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sand record lacks a microbial measurement from this field comparison
  description: The divers collected subtidal sand at 8 m water depth. The 0–2 cm surface
    material supplied samples for cell counts and imaging. This site-specific observation
    is independent of the records in the three source inventories. The authors distinguished
    mainly smooth, exposed surfaces from topographically sheltered areas on the grains.
    Imaging showed patchy microbial coverage. Mean cell spacing on exposed and protected
    areas was 4.5 ± 5.9 and 0.5 ± 0.7 µm, respectively. The algorithm excluded touching
    cells. The measured contrast describes surface-associated spacing under naturally
    occurring relief. Seventeen of the 22 individual grain samples produced sequence
    data. After normalization to 44,901 reads per sample the observed number of bacterial
    clusters at 97% sequence similarity ranged from 3,426 to 6,031 per grain. Direct
    counts from the surface sediment averaged (1.1 ± 0.3) × 10⁹ cells per cm³. This
    endpoint concerns the bulk sample. The paper estimated cells per grain through
    additional geometric calculations.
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
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Probandt et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
limitations:
- The comparisons come from one collection at a single subtidal station. Surface relief
  was observed in place. The study did not manipulate it or directly measure shear
  or abrasion.
- The imaging algorithm could not distinguish touching cells. Spacing therefore describes
  separable cells and overestimates true distances. The sequencing assay counted 97%
  similarity clusters and does not determine species identity or cell numbers.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T143929Z-quartz-sand-particle-size-and-ostrich-foot-friction
  relationship: The previous study measures sand friction. The present source examines
    the microorganisms on natural grains.
```
