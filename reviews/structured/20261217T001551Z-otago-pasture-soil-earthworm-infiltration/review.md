# Earthworm activity, water infiltration and water storage in two Otago pasture soils

- Review: 20261217T001551Z-otago-pasture-soil-earthworm-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:14:07.105680Z
- Finished UTC: 2026-12-17T00:15:51.977285Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Hindon and Nenthorn, pasture areas with established earthworm activity had higher water infiltration rates and more available water in the upper 12 inches. Macroporosity in the top four inches was lower in the same comparisons.

## Scope And Provenance

Sown pasture at Hindon and Nenthorn in Otago, New Zealand. The comparisons use the two pasture columns in Table 5 and the depth specified for each measurement.

Selection: The original study measured water infiltration and water storage in pasture soils. These field outcomes extend the native wetting assay and dairy grazing work.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 28b5fc295030670817aca3c124cfc2fed9c701a5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005773 | The native validation passed. |
| overlay | passed | True | ENVO:00005773 | The native validation passed. |
| strict | passed | True | ENVO:00005773 | The native validation passed. |

## Scientific And Domain Assessments

### Earthworm activity and measured hydrologic differences in pasture soils

evidence: supported. Targets: ENVO:00005773.

Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill and Cossens compared pasture areas with and without established worm activity at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas with worms. At Hindon the basic infiltration rate was 1.04 in/h with worms and 0.55 in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h. Five-hour intake was also higher in the areas with worms at both sites. Available water in the top 12 inches of pasture soil was 3.31 versus 2.60 inches at Hindon and 3.18 versus 2.48 inches at Nenthorn, comparing areas with worms to those without. Macroporosity in the top four inches was lower in areas with worms, at 21.5% versus 44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed a change in pore size but did not measure individual pore diameters.

## Findings

### F1: Two pasture sites had faster infiltration and more available water in areas with long-established earthworms

minor / open / confirmed; issue key: otago-pasture-soil-earthworm-infiltration.

Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill and Cossens compared pasture areas with and without established worm activity at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas with worms. At Hindon the basic infiltration rate was 1.04 in/h with worms and 0.55 in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h. Five-hour intake was also higher in the areas with worms at both sites. Available water in the top 12 inches of pasture soil was 3.31 versus 2.60 inches at Hindon and 3.18 versus 2.48 inches at Nenthorn, comparing areas with worms to those without. Macroporosity in the top four inches was lower in areas with worms, at 21.5% versus 44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed a change in pore size but did not measure individual pore diameters.

## Recommended Actions And Acceptance Checks

### ACT1

Add the site-specific infiltration, soil-water storage and macroporosity measurements for the two pasture comparisons.

- Retain the original site-specific units and depths.
- Distinguish mineral-soil porosity from field infiltration through turf.
- Identify the documented introduction at Hindon and the field-zone comparisons at both sites.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture_soil.yaml; Native identity and source attestation | supports | The original study measured water infiltration and water storage in pasture soils. These field outcomes extend the native wetting assay and dairy grazing work. |
| E2 | https://doi.org/10.33584/jnzg.1966.28.1217; Introduction and physical changes section, Hindon field history and selection for Table 5. | supports | Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill and Cossens compared pasture areas with and without established worm activity at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas with worms. |
| E3 | https://doi.org/10.33584/jnzg.1966.28.1217; Table 5, Sites 1 and 2, basic infiltration rate and five-hour intake. | supports | At Hindon the basic infiltration rate was 1.04 in/h with worms and 0.55 in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h. Five-hour intake was also higher in the areas with worms at both sites. |
| E4 | https://doi.org/10.33584/jnzg.1966.28.1217; Table 5, available moisture in the upper 12 inches, Sites 1 and 2. | supports | Available water in the top 12 inches of pasture soil was 3.31 versus 2.60 inches at Hindon and 3.18 versus 2.48 inches at Nenthorn, comparing areas with worms to those without. |
| E5 | https://doi.org/10.33584/jnzg.1966.28.1217; Table 5, top four inches, and discussion of the infiltration measurements. | supports | Macroporosity in the top four inches was lower in areas with worms, at 21.5% versus 44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed a change in pore size but did not measure individual pore diameters. |

## Limits And Additional Notes

- The comparisons involve established field zones. Differences can also reflect local site history.
- Infiltration included surface turf. The soil physical analyses generally excluded the organic mat.
- The paper gives no plot-level uncertainty for the Table 5 comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T001551Z-otago-pasture-soil-earthworm-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Earthworm activity, water infiltration and water storage in two Otago pasture
  soils
started_at: '2026-12-17T00:14:07.105680Z'
finished_at: '2026-12-17T00:15:51.977285Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the scanned Table 5, both sites, the with-worms and
    without-worms columns, the inch-based units and the difference between infiltration
    and mineral-soil measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Hindon and Nenthorn, pasture areas with established earthworm activity
  had higher water infiltration rates and more available water in the upper 12 inches.
  Macroporosity in the top four inches was lower in the same comparisons.
source:
  git_revision: 28b5fc295030670817aca3c124cfc2fed9c701a5
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: 577a42bc5c5ca702a70492105e12fcc9836d94cff4c30f9c2f33f787a7c4ae2f
    role: target
  - path: reviews/structured/20261215T222746Z-brydone-dairy-pasture-soil-macroporosity/review.yaml
    sha256: 95cf5c2beb47a7cf848ddba93471521b61b849dfea48d8ff75f379fc507c36c9
    role: context
targets:
- target_id: ENVO:00005773
  label: pasture soil
  path: data/habitats/terrestrial/pasture_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
scope:
  description: Sown pasture at Hindon and Nenthorn in Otago, New Zealand. The comparisons
    use the two pasture columns in Table 5 and the depth specified for each measurement.
  selection: The original study measured water infiltration and water storage in pasture
    soils. These field outcomes extend the native wetting assay and dairy grazing
    work.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005773
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture_soil.yaml
  locator: Native identity and source attestation
  summary: The original study measured water infiltration and water storage in pasture
    soils. These field outcomes extend the native wetting assay and dairy grazing
    work.
  snapshot_sha256: 577a42bc5c5ca702a70492105e12fcc9836d94cff4c30f9c2f33f787a7c4ae2f
  accessed_at: '2026-12-17T00:15:51.977285Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1966.28.1217
  locator: Introduction and physical changes section, Hindon field history and selection
    for Table 5.
  summary: Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill
    and Cossens compared pasture areas with and without established worm activity
    at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas
    with worms.
  snapshot_sha256: efe7a7553aadfc7ee9d850dc6655f16ebf6bc5c96fe432e4b0c7c27dbb5b86ca
  accessed_at: '2026-12-17T00:15:51.977285Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1966.28.1217
  locator: Table 5, Sites 1 and 2, basic infiltration rate and five-hour intake.
  summary: At Hindon the basic infiltration rate was 1.04 in/h with worms and 0.55
    in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h. Five-hour
    intake was also higher in the areas with worms at both sites.
  snapshot_sha256: efe7a7553aadfc7ee9d850dc6655f16ebf6bc5c96fe432e4b0c7c27dbb5b86ca
  accessed_at: '2026-12-17T00:15:51.977285Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1966.28.1217
  locator: Table 5, available moisture in the upper 12 inches, Sites 1 and 2.
  summary: Available water in the top 12 inches of pasture soil was 3.31 versus 2.60
    inches at Hindon and 3.18 versus 2.48 inches at Nenthorn, comparing areas with
    worms to those without.
  snapshot_sha256: efe7a7553aadfc7ee9d850dc6655f16ebf6bc5c96fe432e4b0c7c27dbb5b86ca
  accessed_at: '2026-12-17T00:15:51.977285Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.33584/jnzg.1966.28.1217
  locator: Table 5, top four inches, and discussion of the infiltration measurements.
  summary: Macroporosity in the top four inches was lower in areas with worms, at
    21.5% versus 44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed
    a change in pore size but did not measure individual pore diameters.
  snapshot_sha256: efe7a7553aadfc7ee9d850dc6655f16ebf6bc5c96fe432e4b0c7c27dbb5b86ca
  accessed_at: '2026-12-17T00:15:51.977285Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/otago-pasture-soil-earthworm-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/otago-pasture-soil-earthworm-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/otago-pasture-soil-earthworm-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Earthworm activity and measured hydrologic differences in pasture soils
  outcome: supported
  summary: Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill
    and Cossens compared pasture areas with and without established worm activity
    at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas
    with worms. At Hindon the basic infiltration rate was 1.04 in/h with worms and
    0.55 in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h.
    Five-hour intake was also higher in the areas with worms at both sites. Available
    water in the top 12 inches of pasture soil was 3.31 versus 2.60 inches at Hindon
    and 3.18 versus 2.48 inches at Nenthorn, comparing areas with worms to those without.
    Macroporosity in the top four inches was lower in areas with worms, at 21.5% versus
    44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed a change
    in pore size but did not measure individual pore diameters.
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: otago-pasture-soil-earthworm-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two pasture sites had faster infiltration and more available water in areas
    with long-established earthworms
  description: Earthworms were introduced to a sown pasture at Hindon in 1949. Stockdill
    and Cossens compared pasture areas with and without established worm activity
    at Hindon and Nenthorn. Both sites had at least ten years of activity in the areas
    with worms. At Hindon the basic infiltration rate was 1.04 in/h with worms and
    0.55 in/h without. At Nenthorn the corresponding rates were 1.00 and 0.51 in/h.
    Five-hour intake was also higher in the areas with worms at both sites. Available
    water in the top 12 inches of pasture soil was 3.31 versus 2.60 inches at Hindon
    and 3.18 versus 2.48 inches at Nenthorn, comparing areas with worms to those without.
    Macroporosity in the top four inches was lower in areas with worms, at 21.5% versus
    44.9% at Hindon and 25.5% versus 45.3% at Nenthorn. The authors proposed a change
    in pore size but did not measure individual pore diameters.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the site-specific infiltration, soil-water storage and macroporosity
    measurements for the two pasture comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the original site-specific units and depths.
  - Distinguish mineral-soil porosity from field infiltration through turf.
  - Identify the documented introduction at Hindon and the field-zone comparisons
    at both sites.
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
limitations:
- The comparisons involve established field zones. Differences can also reflect local
  site history.
- Infiltration included surface turf. The soil physical analyses generally excluded
  the organic mat.
- The paper gives no plot-level uncertainty for the Table 5 comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T222746Z-brydone-dairy-pasture-soil-macroporosity
  relationship: The Brydone study compared cattle grazing regimes and macroporosity.
    The Otago results independently compare areas with different histories of earthworm
    activity, including infiltration and water storage.
```
