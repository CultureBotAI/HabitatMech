# Opposite irrigation associations for a microbial DNA annotation on maize leaf surfaces in California and Texas

- Review: 20261216T125616Z-maize-leaf-surface-water-contrast
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:53:34.545596Z
- Finished UTC: 2026-12-16T12:56:16.431676Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Within each maize field, irrigation treatment was associated with the abundance of DNA reads annotated to microbial amino acid transport on the leaf surface. The direction differed between Albany and Halfway.

## Scope And Provenance

Methe et al. sampled microorganisms washed from the exterior of six fully expanded leaves per maize plot at growth stage V8. In Albany, California, one section received normal subsurface irrigation and another had watering suspended for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received half the normal irrigation rate.

Selection: The GOLD owner identifies the phylloplane as a microbial environment. The authors washed the exterior of maize leaves and recovered epiphytic microbial DNA, matching this compartment directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.82f62476b8 | data/habitats/host_associated/leaf_surface.yaml | generated | leaf surface environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.82f62476b8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.82f62476b8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.82f62476b8 | The native validation passed. |

## Scientific And Domain Assessments

### Water supply and functional annotations in maize leaf-surface microbial DNA

evidence: supported. Targets: habitatmech:GOLD.82f62476b8.

Methe et al. sampled microorganisms washed from the exterior of six fully expanded leaves per maize plot at growth stage V8. In Albany, California, one section received normal subsurface irrigation and another had watering suspended for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received half the normal irrigation rate. At Albany, normalized microbial DNA read counts assigned to the amino acid transport process were higher in leaf washes from the reduced-water plots than in those from normally irrigated plots. At Halfway, the same annotation had higher read counts on leaves from fully watered plots than from the half-irrigated plots. The authors compared treatments within sites and did not test a pooled response across sites. DNA annotations estimate the representation of a functional category in the recovered microbial community. The paper did not measure amino acid flux, gene expression, or a benefit to the host. The California irrigation treatments occupied separate field sections, and site, year and irrigation regime were intertwined across the trials.

## Findings

### F1: Two maize field trials report opposite local irrigation associations for the same leaf-wash annotation

minor / open / confirmed; issue key: maize-leaf-surface-water-contrast.

Methe et al. sampled microorganisms washed from the exterior of six fully expanded leaves per maize plot at growth stage V8. In Albany, California, one section received normal subsurface irrigation and another had watering suspended for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received half the normal irrigation rate. At Albany, normalized microbial DNA read counts assigned to the amino acid transport process were higher in leaf washes from the reduced-water plots than in those from normally irrigated plots. At Halfway, the same annotation had higher read counts on leaves from fully watered plots than from the half-irrigated plots. The authors compared treatments within sites and did not test a pooled response across sites. DNA annotations estimate the representation of a functional category in the recovered microbial community. The paper did not measure amino acid flux, gene expression, or a benefit to the host. The California irrigation treatments occupied separate field sections, and site, year and irrigation regime were intertwined across the trials.

## Recommended Actions And Acceptance Checks

### ACT1

Add the within-site irrigation contrasts for the specified leaf-surface microbial DNA annotation.

- Confirm that the sampled material came from leaf surface washes at V8, and retain the local irrigation designs.
- Verify the two reported directions independently. Keep DNA read abundance distinct from measured microbial activity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/leaf_surface.yaml; Native identity and source attestation | supports | The GOLD owner identifies the phylloplane as a microbial environment. The authors washed the exterior of maize leaves and recovered epiphytic microbial DNA, matching this compartment directly. |
| E2 | https://doi.org/10.1371/journal.pone.0237493; Experimental design and field sampling, leaf sampling and DNA extraction, and Table 1. | supports | Methe et al. sampled microorganisms washed from the exterior of six fully expanded leaves per maize plot at growth stage V8. In Albany, California, one section received normal subsurface irrigation and another had watering suspended for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received half the normal irrigation rate. |
| E3 | https://doi.org/10.1371/journal.pone.0237493; Results, Figures 1 and 3, and Discussion, within-site directions for amino acid transport process read counts. | supports | At Albany, normalized microbial DNA read counts assigned to the amino acid transport process were higher in leaf washes from the reduced-water plots than in those from normally irrigated plots. At Halfway, the same annotation had higher read counts on leaves from fully watered plots than from the half-irrigated plots. The authors compared treatments within sites and did not test a pooled response across sites. |

## Limits And Additional Notes

- DNA annotations estimate the representation of a functional category in the recovered microbial community. The paper did not measure amino acid flux, gene expression, or a benefit to the host. The California irrigation treatments occupied separate field sections, and site, year and irrigation regime were intertwined across the trials.
- The Dumas–Etter site used a third irrigation regime. Its samples are outside the two directional comparisons recorded here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T125616Z-maize-leaf-surface-water-contrast
kind: record
repository: CultureBotAI/HabitatMech
title: Opposite irrigation associations for a microbial DNA annotation on maize leaf
  surfaces in California and Texas
started_at: '2026-12-16T12:53:34.545596Z'
finished_at: '2026-12-16T12:56:16.431676Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original field design, leaf-wash sampling, read-count
    analysis and explicit opposite directions in the Discussion against the native
    phylloplane definition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Within each maize field, irrigation treatment was associated with the abundance
  of DNA reads annotated to microbial amino acid transport on the leaf surface. The
  direction differed between Albany and Halfway.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/leaf_surface.yaml
    sha256: a1195ec5d847b9ea0c74c5b9f12df22402ab3303962175157b163fdf5e0df24d
    role: target
targets:
- target_id: habitatmech:GOLD.82f62476b8
  label: leaf surface environment
  path: data/habitats/host_associated/leaf_surface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaf_surface.yaml
    role: Authoritative study graph
scope:
  description: Methe et al. sampled microorganisms washed from the exterior of six
    fully expanded leaves per maize plot at growth stage V8. In Albany, California,
    one section received normal subsurface irrigation and another had watering suspended
    for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received
    half the normal irrigation rate.
  selection: The GOLD owner identifies the phylloplane as a microbial environment.
    The authors washed the exterior of maize leaves and recovered epiphytic microbial
    DNA, matching this compartment directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.82f62476b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/leaf_surface.yaml
  locator: Native identity and source attestation
  summary: The GOLD owner identifies the phylloplane as a microbial environment. The
    authors washed the exterior of maize leaves and recovered epiphytic microbial
    DNA, matching this compartment directly.
  snapshot_sha256: a1195ec5d847b9ea0c74c5b9f12df22402ab3303962175157b163fdf5e0df24d
  accessed_at: '2026-12-16T12:56:16.431676Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0237493
  locator: Experimental design and field sampling, leaf sampling and DNA extraction,
    and Table 1.
  summary: Methe et al. sampled microorganisms washed from the exterior of six fully
    expanded leaves per maize plot at growth stage V8. In Albany, California, one
    section received normal subsurface irrigation and another had watering suspended
    for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received
    half the normal irrigation rate.
  snapshot_sha256: 56844ab2c62b92846b0e2a59607ec38fe8d5689e4a94338f30f129a37833c212
  accessed_at: '2026-12-16T12:56:16.431676Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0237493
  locator: Results, Figures 1 and 3, and Discussion, within-site directions for amino
    acid transport process read counts.
  summary: At Albany, normalized microbial DNA read counts assigned to the amino acid
    transport process were higher in leaf washes from the reduced-water plots than
    in those from normally irrigated plots. At Halfway, the same annotation had higher
    read counts on leaves from fully watered plots than from the half-irrigated plots.
    The authors compared treatments within sites and did not test a pooled response
    across sites.
  snapshot_sha256: 56844ab2c62b92846b0e2a59607ec38fe8d5689e4a94338f30f129a37833c212
  accessed_at: '2026-12-16T12:56:16.431676Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/leaf_surface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82f62476b8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/maize-leaf-surface-water-contrast/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82f62476b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/maize-leaf-surface-water-contrast/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/maize-leaf-surface-water-contrast/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82f62476b8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water supply and functional annotations in maize leaf-surface microbial DNA
  outcome: supported
  summary: Methe et al. sampled microorganisms washed from the exterior of six fully
    expanded leaves per maize plot at growth stage V8. In Albany, California, one
    section received normal subsurface irrigation and another had watering suspended
    for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received
    half the normal irrigation rate. At Albany, normalized microbial DNA read counts
    assigned to the amino acid transport process were higher in leaf washes from the
    reduced-water plots than in those from normally irrigated plots. At Halfway, the
    same annotation had higher read counts on leaves from fully watered plots than
    from the half-irrigated plots. The authors compared treatments within sites and
    did not test a pooled response across sites. DNA annotations estimate the representation
    of a functional category in the recovered microbial community. The paper did not
    measure amino acid flux, gene expression, or a benefit to the host. The California
    irrigation treatments occupied separate field sections, and site, year and irrigation
    regime were intertwined across the trials.
  target_ids:
  - habitatmech:GOLD.82f62476b8
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: maize-leaf-surface-water-contrast
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two maize field trials report opposite local irrigation associations for
    the same leaf-wash annotation
  description: Methe et al. sampled microorganisms washed from the exterior of six
    fully expanded leaves per maize plot at growth stage V8. In Albany, California,
    one section received normal subsurface irrigation and another had watering suspended
    for two weeks beginning at V5. At Halfway, Texas, the reduced-water plots received
    half the normal irrigation rate. At Albany, normalized microbial DNA read counts
    assigned to the amino acid transport process were higher in leaf washes from the
    reduced-water plots than in those from normally irrigated plots. At Halfway, the
    same annotation had higher read counts on leaves from fully watered plots than
    from the half-irrigated plots. The authors compared treatments within sites and
    did not test a pooled response across sites. DNA annotations estimate the representation
    of a functional category in the recovered microbial community. The paper did not
    measure amino acid flux, gene expression, or a benefit to the host. The California
    irrigation treatments occupied separate field sections, and site, year and irrigation
    regime were intertwined across the trials.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.82f62476b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaf_surface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the within-site irrigation contrasts for the specified leaf-surface
    microbial DNA annotation.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm that the sampled material came from leaf surface washes at V8, and retain
    the local irrigation designs.
  - Verify the two reported directions independently. Keep DNA read abundance distinct
    from measured microbial activity.
  target_ids:
  - habitatmech:GOLD.82f62476b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaf_surface.yaml
    role: Authoritative study graph
limitations:
- DNA annotations estimate the representation of a functional category in the recovered
  microbial community. The paper did not measure amino acid flux, gene expression,
  or a benefit to the host. The California irrigation treatments occupied separate
  field sections, and site, year and irrigation regime were intertwined across the
  trials.
- The Dumas–Etter site used a third irrigation regime. Its samples are outside the
  two directional comparisons recorded here.
related_reviews: []
```
