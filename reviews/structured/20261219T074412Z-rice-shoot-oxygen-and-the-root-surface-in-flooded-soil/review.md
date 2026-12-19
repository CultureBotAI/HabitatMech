# Root-surface oxygen during an atmospheric oxygen change above flooded rice

- Review: 20261219T074412Z-rice-shoot-oxygen-and-the-root-surface-in-flooded-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T07:42:48.602423Z
- Finished UTC: 2026-12-19T07:44:12.881786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Lowering oxygen around an emerged rice shoot reduced oxygen at the imaged root surface in flooded soil. The adjacent oxygenated zone also narrowed.

## Scope And Provenance

The external surface of one illustrated rice root and its adjoining flooded soil.

Selection: The experiment directly measured the root surface. The existing rice records describe field iron plaque and a greenhouse community time series. The GOLD organism count has no demonstrated link to the experimental plant.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001181 | data/habitats/host_associated/rhizoplane.yaml | generated | rhizoplane |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001181 | The native validation passed. |
| overlay | passed | True | ENVO:01001181 | The native validation passed. |
| strict | passed | True | ENVO:01001181 | The native validation passed. |

## Scientific And Domain Assessments

### Shoot atmosphere and root-surface oxygen

evidence: supported. Targets: ENVO:01001181.

Lowering oxygen around an emerged rice shoot reduced oxygen at the imaged root surface in flooded soil. The adjacent oxygenated zone also narrowed. Figure 3e follows the zero-distance transect indicated in Figure 3c. Individual pixels were spaced 120 micrometres in each image dimension.

## Findings

### F1: The rhizoplane can support a controlled shoot-oxygen comparison

minor / open / confirmed; issue key: rice-shoot-oxygen-and-the-root-surface-in-flooded-soil.

Lowering oxygen around an emerged rice shoot reduced oxygen at the imaged root surface in flooded soil. The adjacent oxygenated zone also narrowed. Figure 3e follows the zero-distance transect indicated in Figure 3c. Individual pixels were spaced 120 micrometres in each image dimension.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Figure 3e shoot-atmosphere contrast, root-surface concentration and adjoining-soil width.

- Keep the surface concentrations and adjoining-soil widths distinct.
- Check the air-saturation units and the single-profile scope against the Figure 3 caption.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizoplane.yaml; Native identity and source attestation | supports | The experiment directly measured the root surface. The existing rice records describe field iron plaque and a greenhouse community time series. The GOLD organism count has no demonstrated link to the experimental plant. |
| E2 | https://doi.org/10.1007/s11104-015-2382-z; Materials and Methods pp. 281–283 and Figure 3c,e p. 285. | supports | The investigators used planar oxygen imaging to profile a visible root of an emerged rice plant in flooded loamy sand. Each point in the transverse profile represents an image pixel. |
| E3 | https://doi.org/10.1007/s11104-015-2382-z; Experimental procedure and Figure 3a–e. | supports | The investigators lowered oxygen in the air around the shoot from 100% to 21% of air saturation and imaged the same root profile at the window. Both levels are expressed relative to air saturation. |
| E4 | https://doi.org/10.1007/s11104-015-2382-z; Results pp. 284–286 and Figure 3e. | supports | Oxygen at the surface of the illustrated root fell from 26.2% to 5.14% of air saturation. The numerical contrast describes one profile and does not estimate a mean across plants. |
| E5 | https://doi.org/10.1007/s11104-015-2382-z; Results p. 286 and Figure 3e. | supports | The oxygenated zone in the soil immediately adjoining that root narrowed from 1.3 to 0.6 mm. This is the width of the adjacent soil zone, measured separately from surface oxygen concentration. |

## Limits And Additional Notes

- The numerical contrasts are from one illustrated profile. Individual pixels do not estimate between-plant variability. This study did not measure a microbial response at the root surface.
- The broader organism-determined environment also cites Larsen et al. for this experiment. The two habitat records represent the same experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T074412Z-rice-shoot-oxygen-and-the-root-surface-in-flooded-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Root-surface oxygen during an atmospheric oxygen change above flooded rice
started_at: '2026-12-19T07:42:48.602423Z'
finished_at: '2026-12-19T07:44:12.881786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original PDF methods, results and Figure 3 caption.
    Checked the sampling position, the air-saturation reference and the difference
    between root-surface concentration and adjoining-soil width.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Lowering oxygen around an emerged rice shoot reduced oxygen at the imaged
  root surface in flooded soil. The adjacent oxygenated zone also narrowed.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: working_tree
  inputs:
  - path: curation/causal_graphs/rhizoplane.yaml
    sha256: 491ddfd616071d2c86f399f4c69055d4d9f9c38322d84dc187c9a2a4b3f13e03
    role: context
  - path: data/habitats/host_associated/rhizoplane.yaml
    sha256: e8a3eca832c9317939482777d64c5a9ebb0caa39c069c01f243977661db648d6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T070724Z-sacramento-valley-rice-root-surface-community-time-series/review.yaml
    sha256: de171d6bc028a6a0dcce3b0e68d4740643fc512ece4abbcf1cf20eb67e1933ab
    role: context
targets:
- target_id: ENVO:01001181
  label: rhizoplane
  path: data/habitats/host_associated/rhizoplane.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
scope:
  description: The external surface of one illustrated rice root and its adjoining
    flooded soil.
  selection: The experiment directly measured the root surface. The existing rice
    records describe field iron plaque and a greenhouse community time series. The
    GOLD organism count has no demonstrated link to the experimental plant.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001181
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizoplane.yaml
  locator: Native identity and source attestation
  summary: The experiment directly measured the root surface. The existing rice records
    describe field iron plaque and a greenhouse community time series. The GOLD organism
    count has no demonstrated link to the experimental plant.
  snapshot_sha256: e8a3eca832c9317939482777d64c5a9ebb0caa39c069c01f243977661db648d6
  accessed_at: '2026-12-19T07:44:12.881786Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-015-2382-z
  locator: Materials and Methods pp. 281–283 and Figure 3c,e p. 285.
  summary: The investigators used planar oxygen imaging to profile a visible root
    of an emerged rice plant in flooded loamy sand. Each point in the transverse profile
    represents an image pixel.
  snapshot_sha256: bc850f64e29f8ad1ecc95a8ad53f3715cade5ff0c34c70b893c925ab6bbde6b7
  accessed_at: '2026-12-19T07:44:12.881786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-015-2382-z
  locator: Experimental procedure and Figure 3a–e.
  summary: The investigators lowered oxygen in the air around the shoot from 100%
    to 21% of air saturation and imaged the same root profile at the window. Both
    levels are expressed relative to air saturation.
  snapshot_sha256: bc850f64e29f8ad1ecc95a8ad53f3715cade5ff0c34c70b893c925ab6bbde6b7
  accessed_at: '2026-12-19T07:44:12.881786Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-015-2382-z
  locator: Results pp. 284–286 and Figure 3e.
  summary: Oxygen at the surface of the illustrated root fell from 26.2% to 5.14%
    of air saturation. The numerical contrast describes one profile and does not estimate
    a mean across plants.
  snapshot_sha256: bc850f64e29f8ad1ecc95a8ad53f3715cade5ff0c34c70b893c925ab6bbde6b7
  accessed_at: '2026-12-19T07:44:12.881786Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-015-2382-z
  locator: Results p. 286 and Figure 3e.
  summary: The oxygenated zone in the soil immediately adjoining that root narrowed
    from 1.3 to 0.6 mm. This is the width of the adjacent soil zone, measured separately
    from surface oxygen concentration.
  snapshot_sha256: bc850f64e29f8ad1ecc95a8ad53f3715cade5ff0c34c70b893c925ab6bbde6b7
  accessed_at: '2026-12-19T07:44:12.881786Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizoplane.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/rice-shoot-oxygen-and-the-root-surface-in-flooded-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/rice-shoot-oxygen-and-the-root-surface-in-flooded-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/rice-shoot-oxygen-and-the-root-surface-in-flooded-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Shoot atmosphere and root-surface oxygen
  outcome: supported
  summary: Lowering oxygen around an emerged rice shoot reduced oxygen at the imaged
    root surface in flooded soil. The adjacent oxygenated zone also narrowed. Figure
    3e follows the zero-distance transect indicated in Figure 3c. Individual pixels
    were spaced 120 micrometres in each image dimension.
  target_ids:
  - ENVO:01001181
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: rice-shoot-oxygen-and-the-root-surface-in-flooded-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rhizoplane can support a controlled shoot-oxygen comparison
  description: Lowering oxygen around an emerged rice shoot reduced oxygen at the
    imaged root surface in flooded soil. The adjacent oxygenated zone also narrowed.
    Figure 3e follows the zero-distance transect indicated in Figure 3c. Individual
    pixels were spaced 120 micrometres in each image dimension.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Figure 3e shoot-atmosphere contrast, root-surface concentration
    and adjoining-soil width.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the surface concentrations and adjoining-soil widths distinct.
  - Check the air-saturation units and the single-profile scope against the Figure
    3 caption.
  target_ids:
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
limitations:
- The numerical contrasts are from one illustrated profile. Individual pixels do not
  estimate between-plant variability. This study did not measure a microbial response
  at the root surface.
- The broader organism-determined environment also cites Larsen et al. for this experiment.
  The two habitat records represent the same experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T070724Z-sacramento-valley-rice-root-surface-community-time-series
  relationship: The prior review addresses rice root-surface community composition.
```
