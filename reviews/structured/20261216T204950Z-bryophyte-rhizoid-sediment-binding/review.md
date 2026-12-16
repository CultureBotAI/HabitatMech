# Retention of sediment grains by liverwort and moss rhizoids

- Review: 20261216T204950Z-bryophyte-rhizoid-sediment-binding
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T20:47:19.476502Z
- Finished UTC: 2026-12-16T20:49:50.767061Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Images of modern bryophytes show how rhizoids hold mineral grains. In a New Zealand liverwort, fine grains were retained within a network below the thallus. In Icelandic moss specimens, grains adhered to individual rhizoids.

## Scope And Provenance

Rhizoids still in contact with sediment in modern liverwort and moss specimens from New Zealand and Iceland.

Selection: The Plant Ontology structure has separate moss and liverwort source attestations. The images identify the rhizoid itself and its contacts with grains in both groups.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PO:0030078 | data/habitats/host_associated/rhizoid__d73561e8.yaml | generated | rhizoid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | PO:0030078 | The native validation passed. |
| overlay | passed | True | PO:0030078 | The native validation passed. |
| strict | passed | True | PO:0030078 | The native validation passed. |

## Scientific And Domain Assessments

### Physical retention of soil grains by rhizoids at the plant–sediment interface

evidence: supported. Targets: PO:0030078.

Mitchell and colleagues collected intact plant–substrate cores and clumps from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished rhizoids from stems, leaves and other structures in the sediment. In New Zealand Lunularia cruciata, Figure 2c shows fine mineral grains held within a network of rhizoids immediately beneath the thallus and grains adhering to individual rhizoids. Figure 3 shows the grain-bearing network in three dimensions. Across the thallus and rhizoids together, the authors observed retained grains of 1.6–7.8 mm³ in the upper 20 mm of soil (Figure 4). Images of Icelandic moss in Figure 7d–e show sediment attached to individual rhizoids near the aerial axis. The authors distinguished these from the particles caught between leaves. Figure 8a–b also shows Polytrichum rhizoids passing through a grain along a crack.

## Findings

### F1: Imaging shows two ways that bryophyte rhizoids retain grains at the soil surface

minor / open / confirmed; issue key: bryophyte-rhizoid-sediment-binding.

Mitchell and colleagues collected intact plant–substrate cores and clumps from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished rhizoids from stems, leaves and other structures in the sediment. In New Zealand Lunularia cruciata, Figure 2c shows fine mineral grains held within a network of rhizoids immediately beneath the thallus and grains adhering to individual rhizoids. Figure 3 shows the grain-bearing network in three dimensions. Across the thallus and rhizoids together, the authors observed retained grains of 1.6–7.8 mm³ in the upper 20 mm of soil (Figure 4). Images of Icelandic moss in Figure 7d–e show sediment attached to individual rhizoids near the aerial axis. The authors distinguished these from the particles caught between leaves. Figure 8a–b also shows Polytrichum rhizoids passing through a grain along a crack.

## Recommended Actions And Acceptance Checks

### ACT1

Add the grains caught in the liverwort rhizoid network and those attached to individual moss rhizoids.

- Use images that identify rhizoids separately from stems and leaves.
- Preserve the collection region and plant group for each observation.
- Limit retention to the imaged grain contacts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizoid__d73561e8.yaml; Native identity and source attestation | supports | The Plant Ontology structure has separate moss and liverwort source attestations. The images identify the rhizoid itself and its contacts with grains in both groups. |
| E2 | https://doi.org/10.1111/gbi.12546; Methods and Figures 2–3 and 7–8, plant material in sediment cores or clumps. | supports | Images of modern bryophytes show how rhizoids hold mineral grains. In a New Zealand liverwort, fine grains were retained within a network below the thallus. In Icelandic moss specimens, grains adhered to individual rhizoids. |
| E3 | https://doi.org/10.1111/gbi.12546; Sections 2.1–2.3, field collections and imaging. | supports | Mitchell and colleagues collected intact plant–substrate cores and clumps from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished rhizoids from stems, leaves and other structures in the sediment. |
| E4 | https://doi.org/10.1111/gbi.12546; Section 3.1.1, Figures 2c and 3, Lunularia rhizoids and grains. | supports | In New Zealand Lunularia cruciata, Figure 2c shows fine mineral grains held within a network of rhizoids immediately beneath the thallus and grains adhering to individual rhizoids. Figure 3 shows the grain-bearing network in three dimensions. Across the thallus and rhizoids together, the authors observed retained grains of 1.6–7.8 mm³ in the upper 20 mm of soil (Figure 4). |
| E5 | https://doi.org/10.1111/gbi.12546; Section 3.1.4, Figures 7d–e and 8a–b, Icelandic moss rhizoids. | supports | Images of Icelandic moss in Figure 7d–e show sediment attached to individual rhizoids near the aerial axis. The authors distinguished these from the particles caught between leaves. Figure 8a–b also shows Polytrichum rhizoids passing through a grain along a crack. |

## Limits And Additional Notes

- These are anatomical observations on collected modern bryophytes. The study did not measure the force of adhesion, field erosion rates or the rate at which a rhizoid fractures a grain.
- Similar retention by hornwort rhizoids and a response of any GOLD source organism were not tested.
- Particle retention in moss leaves is an independent mechanism outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T204950Z-bryophyte-rhizoid-sediment-binding
kind: record
repository: CultureBotAI/HabitatMech
title: Retention of sediment grains by liverwort and moss rhizoids
started_at: '2026-12-16T20:47:19.476502Z'
finished_at: '2026-12-16T20:49:50.767061Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the collection methods and compare the labeled rhizoids,
    aerial axes, and leaves in Figures 2–3 and 7–8 to the interpretations in Results
    sections 3.1.1 and 3.1.4.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Images of modern bryophytes show how rhizoids hold mineral grains. In a New
  Zealand liverwort, fine grains were retained within a network below the thallus.
  In Icelandic moss specimens, grains adhered to individual rhizoids.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizoid__d73561e8.yaml
    sha256: f680e3a9fe954e44c94b90ca14fb9d6d20758ea919519e7225c8fb932645994f
    role: target
  - path: reviews/structured/20261211T123814Z-rhizoid-pair-rebased/review.yaml
    sha256: 2b06e9ffc3f171bc855b6ec59b3d0240b77ba038ef99ca44010279c4ecabc6dc
    role: context
targets:
- target_id: PO:0030078
  label: rhizoid
  path: data/habitats/host_associated/rhizoid__d73561e8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
scope:
  description: Rhizoids still in contact with sediment in modern liverwort and moss
    specimens from New Zealand and Iceland.
  selection: The Plant Ontology structure has separate moss and liverwort source attestations.
    The images identify the rhizoid itself and its contacts with grains in both groups.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - PO:0030078
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizoid__d73561e8.yaml
  locator: Native identity and source attestation
  summary: The Plant Ontology structure has separate moss and liverwort source attestations.
    The images identify the rhizoid itself and its contacts with grains in both groups.
  snapshot_sha256: f680e3a9fe954e44c94b90ca14fb9d6d20758ea919519e7225c8fb932645994f
  accessed_at: '2026-12-16T20:49:50.767061Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gbi.12546
  locator: Methods and Figures 2–3 and 7–8, plant material in sediment cores or clumps.
  summary: Images of modern bryophytes show how rhizoids hold mineral grains. In a
    New Zealand liverwort, fine grains were retained within a network below the thallus.
    In Icelandic moss specimens, grains adhered to individual rhizoids.
  snapshot_sha256: 8eac8b1626f5abfb47cfef43a69de4ddad06d24cd9161957597284d93c72eb33
  accessed_at: '2026-12-16T20:49:50.767061Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gbi.12546
  locator: Sections 2.1–2.3, field collections and imaging.
  summary: Mitchell and colleagues collected intact plant–substrate cores and clumps
    from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished
    rhizoids from stems, leaves and other structures in the sediment.
  snapshot_sha256: 8eac8b1626f5abfb47cfef43a69de4ddad06d24cd9161957597284d93c72eb33
  accessed_at: '2026-12-16T20:49:50.767061Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gbi.12546
  locator: Section 3.1.1, Figures 2c and 3, Lunularia rhizoids and grains.
  summary: In New Zealand Lunularia cruciata, Figure 2c shows fine mineral grains
    held within a network of rhizoids immediately beneath the thallus and grains adhering
    to individual rhizoids. Figure 3 shows the grain-bearing network in three dimensions.
    Across the thallus and rhizoids together, the authors observed retained grains
    of 1.6–7.8 mm³ in the upper 20 mm of soil (Figure 4).
  snapshot_sha256: 8eac8b1626f5abfb47cfef43a69de4ddad06d24cd9161957597284d93c72eb33
  accessed_at: '2026-12-16T20:49:50.767061Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gbi.12546
  locator: Section 3.1.4, Figures 7d–e and 8a–b, Icelandic moss rhizoids.
  summary: Images of Icelandic moss in Figure 7d–e show sediment attached to individual
    rhizoids near the aerial axis. The authors distinguished these from the particles
    caught between leaves. Figure 8a–b also shows Polytrichum rhizoids passing through
    a grain along a crack.
  snapshot_sha256: 8eac8b1626f5abfb47cfef43a69de4ddad06d24cd9161957597284d93c72eb33
  accessed_at: '2026-12-16T20:49:50.767061Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizoid__d73561e8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bryophyte-rhizoid-sediment-binding/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bryophyte-rhizoid-sediment-binding/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bryophyte-rhizoid-sediment-binding/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - PO:0030078
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical retention of soil grains by rhizoids at the plant–sediment interface
  outcome: supported
  summary: Mitchell and colleagues collected intact plant–substrate cores and clumps
    from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished
    rhizoids from stems, leaves and other structures in the sediment. In New Zealand
    Lunularia cruciata, Figure 2c shows fine mineral grains held within a network
    of rhizoids immediately beneath the thallus and grains adhering to individual
    rhizoids. Figure 3 shows the grain-bearing network in three dimensions. Across
    the thallus and rhizoids together, the authors observed retained grains of 1.6–7.8
    mm³ in the upper 20 mm of soil (Figure 4). Images of Icelandic moss in Figure
    7d–e show sediment attached to individual rhizoids near the aerial axis. The authors
    distinguished these from the particles caught between leaves. Figure 8a–b also
    shows Polytrichum rhizoids passing through a grain along a crack.
  target_ids:
  - PO:0030078
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bryophyte-rhizoid-sediment-binding
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Imaging shows two ways that bryophyte rhizoids retain grains at the soil
    surface
  description: Mitchell and colleagues collected intact plant–substrate cores and
    clumps from Iceland and New Zealand. Their microscopy and X-ray tomography distinguished
    rhizoids from stems, leaves and other structures in the sediment. In New Zealand
    Lunularia cruciata, Figure 2c shows fine mineral grains held within a network
    of rhizoids immediately beneath the thallus and grains adhering to individual
    rhizoids. Figure 3 shows the grain-bearing network in three dimensions. Across
    the thallus and rhizoids together, the authors observed retained grains of 1.6–7.8
    mm³ in the upper 20 mm of soil (Figure 4). Images of Icelandic moss in Figure
    7d–e show sediment attached to individual rhizoids near the aerial axis. The authors
    distinguished these from the particles caught between leaves. Figure 8a–b also
    shows Polytrichum rhizoids passing through a grain along a crack.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - PO:0030078
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the grains caught in the liverwort rhizoid network and those attached
    to individual moss rhizoids.
  finding_ids:
  - F1
  acceptance_checks:
  - Use images that identify rhizoids separately from stems and leaves.
  - Preserve the collection region and plant group for each observation.
  - Limit retention to the imaged grain contacts.
  target_ids:
  - PO:0030078
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoid__d73561e8.yaml
    role: Authoritative study graph
limitations:
- These are anatomical observations on collected modern bryophytes. The study did
  not measure the force of adhesion, field erosion rates or the rate at which a rhizoid
  fractures a grain.
- Similar retention by hornwort rhizoids and a response of any GOLD source organism
  were not tested.
- Particle retention in moss leaves is an independent mechanism outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123814Z-rhizoid-pair-rebased
  relationship: The earlier review distinguishes the plant structure from the surrounding
    microbial habitat and grounds a separate growth study.
```
