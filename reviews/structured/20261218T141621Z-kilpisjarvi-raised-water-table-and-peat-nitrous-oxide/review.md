# Raised water tables during thaw of intact palsa peat from Finnish Lapland

- Review: 20261218T141621Z-kilpisjarvi-raised-water-table-and-peat-nitrous-oxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:15:29.640398Z
- Finished UTC: 2026-12-18T14:16:21.929661Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Voigt et al. progressively thawed intact peat cores from one palsa in Finnish Lapland. Surface nitrous oxide flux increased when thaw entered formerly frozen peat in the cores at their natural water table. Cores with a raised water table showed no comparable surface pulse, although nitrous oxide accumulated within the wet peat.

## Scope And Provenance

The wet and natural-water-table arms of the same intact palsa core experiment in Finnish Lapland.

Selection: The native record is soil from a palsa. All experimental cores came from bare and vegetated surfaces on the same palsa.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base eb41346098da37f342a3f810889a9f9480f92299.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a369c928f0 | data/habitats/terrestrial/palsa_soil.yaml | generated | palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |

## Scientific And Domain Assessments

### Water-table dependence of surface flux and the within-peat nitrous oxide maximum

graph: concern. Targets: habitatmech:GOLD.a369c928f0.

Water tables were raised to 5–10 cm below the surface in four bare and four vegetated cores. Cores retained their surface vegetation or natural bare cover throughout 33 weeks of progressive thaw. Surface chambers sampled two to three times a week showed no distinct emission peak when thaw reached formerly frozen peat under raised water tables. Each wet treatment contained four cores. This observation concerns the timing of surface flux. Within wet bare peat, the authors report up to 836 ppm N₂O near 40 cm in the lower active layer. They place this internal maximum against an atmospheric concentration of 0.3 ppm. The vertical profiles combine measured depths with interpolation.

## Findings

### F1: The native thaw comparison omits the raised-water-table response

minor / open / confirmed; issue key: kilpisjarvi-raised-water-table-and-peat-nitrous-oxide.

The existing three edges describe the natural water-table treatments. The primary article reports a separate surface flux trajectory and internal accumulation with raised water tables.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the palsa thaw graph with the waterlogged treatment, the measured surface flux response and the internal concentration maximum.

- Keep the original natural-water-table edges and the other palsa studies intact.
- Report the absence of a distinct surface thaw pulse and the 836 ppm internal maximum at their respective measurement locations.
- Verify the core counts and distinguish concentrations from surface flux.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1073/pnas.1702902114; Original Methods and Figure 1 | supports | Water tables were raised to 5–10 cm below the surface in four bare and four vegetated cores. Cores retained their surface vegetation or natural bare cover throughout 33 weeks of progressive thaw. |
| E2 | https://doi.org/10.1073/pnas.1702902114; Results and Figures 1–2 | supports | Surface chambers sampled two to three times a week showed no distinct emission peak when thaw reached formerly frozen peat under raised water tables. Each wet treatment contained four cores. This observation concerns the timing of surface flux. |
| E3 | https://doi.org/10.1073/pnas.1702902114; Soil Processes Regulating N₂O Emissions; Figure 3A and caption | supports | Within wet bare peat, the authors report up to 836 ppm N₂O near 40 cm in the lower active layer. They place this internal maximum against an atmospheric concentration of 0.3 ppm. The vertical profiles combine measured depths with interpolation. |

## Limits And Additional Notes

- All sixteen cores came from one palsa. Thaw depth advanced with time.
- The reported 836 ppm is a maximum within the peat. It is not an average for the four cores or an atmospheric flux.
- The experiment did not directly quantify reduction of nitrous oxide to dinitrogen during its movement toward the surface.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T141621Z-kilpisjarvi-raised-water-table-and-peat-nitrous-oxide
kind: record
repository: CultureBotAI/HabitatMech
title: Raised water tables during thaw of intact palsa peat from Finnish Lapland
started_at: '2026-12-18T14:15:29.640398Z'
finished_at: '2026-12-18T14:16:21.929661Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the treatment assignments, captions and results for
    the original surface and soil-profile measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Voigt et al. progressively thawed intact peat cores from one palsa in Finnish
  Lapland. Surface nitrous oxide flux increased when thaw entered formerly frozen
  peat in the cores at their natural water table. Cores with a raised water table
  showed no comparable surface pulse, although nitrous oxide accumulated within the
  wet peat.
source:
  git_revision: eb41346098da37f342a3f810889a9f9480f92299
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa_soil.yaml
    sha256: 4852753e5e47af88f834883b56e5f9e26d65a0fd4320b4cc952067f2efad9905
    role: target
  - path: reviews/structured/20261215T233654Z-kilpisjarvi-palsa-soil-thaw/review.yaml
    sha256: 9a3eb2fafc9a3b4860b507f5aca59ebeb961f56863a68a71cd4dd54050aed3f9
    role: context
  - path: reviews/structured/20261218T025320Z-stordalen-litter-and-palsa-peat-derived-carbon/review.yaml
    sha256: 76f3cd93666f902a27a407bb13b1eaf807191f80c0b37868e1c3d073504624e0
    role: context
targets:
- target_id: habitatmech:GOLD.a369c928f0
  label: palsa soil
  path: data/habitats/terrestrial/palsa_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
scope:
  description: The wet and natural-water-table arms of the same intact palsa core
    experiment in Finnish Lapland.
  selection: The native record is soil from a palsa. All experimental cores came from
    bare and vegetated surfaces on the same palsa.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a369c928f0
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1702902114
  locator: Original Methods and Figure 1
  summary: Water tables were raised to 5–10 cm below the surface in four bare and
    four vegetated cores. Cores retained their surface vegetation or natural bare
    cover throughout 33 weeks of progressive thaw.
  snapshot_sha256: 82b1dc8f0d732052eb9af71b83b1ff45b13fe2ab2564672d74ba91605bbaad3c
  accessed_at: '2026-12-18T14:16:21.929661Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1702902114
  locator: Results and Figures 1–2
  summary: Surface chambers sampled two to three times a week showed no distinct emission
    peak when thaw reached formerly frozen peat under raised water tables. Each wet
    treatment contained four cores. This observation concerns the timing of surface
    flux.
  snapshot_sha256: 82b1dc8f0d732052eb9af71b83b1ff45b13fe2ab2564672d74ba91605bbaad3c
  accessed_at: '2026-12-18T14:16:21.929661Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1702902114
  locator: Soil Processes Regulating N₂O Emissions; Figure 3A and caption
  summary: Within wet bare peat, the authors report up to 836 ppm N₂O near 40 cm in
    the lower active layer. They place this internal maximum against an atmospheric
    concentration of 0.3 ppm. The vertical profiles combine measured depths with interpolation.
  snapshot_sha256: 82b1dc8f0d732052eb9af71b83b1ff45b13fe2ab2564672d74ba91605bbaad3c
  accessed_at: '2026-12-18T14:16:21.929661Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/kilpisjarvi-raised-water-table-and-peat-nitrous-oxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/kilpisjarvi-raised-water-table-and-peat-nitrous-oxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/kilpisjarvi-raised-water-table-and-peat-nitrous-oxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Water-table dependence of surface flux and the within-peat nitrous oxide
    maximum
  outcome: concern
  summary: Water tables were raised to 5–10 cm below the surface in four bare and
    four vegetated cores. Cores retained their surface vegetation or natural bare
    cover throughout 33 weeks of progressive thaw. Surface chambers sampled two to
    three times a week showed no distinct emission peak when thaw reached formerly
    frozen peat under raised water tables. Each wet treatment contained four cores.
    This observation concerns the timing of surface flux. Within wet bare peat, the
    authors report up to 836 ppm N₂O near 40 cm in the lower active layer. They place
    this internal maximum against an atmospheric concentration of 0.3 ppm. The vertical
    profiles combine measured depths with interpolation.
  target_ids:
  - habitatmech:GOLD.a369c928f0
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: kilpisjarvi-raised-water-table-and-peat-nitrous-oxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The native thaw comparison omits the raised-water-table response
  description: The existing three edges describe the natural water-table treatments.
    The primary article reports a separate surface flux trajectory and internal accumulation
    with raised water tables.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.a369c928f0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the palsa thaw graph with the waterlogged treatment, the measured
    surface flux response and the internal concentration maximum.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the original natural-water-table edges and the other palsa studies intact.
  - Report the absence of a distinct surface thaw pulse and the 836 ppm internal maximum
    at their respective measurement locations.
  - Verify the core counts and distinguish concentrations from surface flux.
  target_ids:
  - habitatmech:GOLD.a369c928f0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
limitations:
- All sixteen cores came from one palsa. Thaw depth advanced with time.
- The reported 836 ppm is a maximum within the peat. It is not an average for the
  four cores or an atmospheric flux.
- The experiment did not directly quantify reduction of nitrous oxide to dinitrogen
  during its movement toward the surface.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T233654Z-kilpisjarvi-palsa-soil-thaw
  relationship: follows_up
```
