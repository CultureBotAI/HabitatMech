# Distance from the glacier and depth to ice-cemented soil in University Valley, Antarctica

- Review: 20261218T030420Z-quartermain-dry-valley-soil-ice-depth-survey
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:02:33.785452Z
- Finished UTC: 2026-12-18T03:04:20.029311Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ice-cemented ground lay deeper farther from the glacier in University Valley. The three valley-floor transects covered 68 sites.

## Scope And Provenance

Marinova and colleagues surveyed four high-elevation dry valleys in the Quartermain Mountains of Antarctica in December 2009 and December 2010.

Selection: University Valley is a named Antarctic dry valley. Soil depth observations describe this valley floor.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000128 | data/habitats/terrestrial/dry_valley.yaml | generated | dry valley |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000128 | The native validation passed. |
| overlay | passed | True | ENVO:00000128 | The native validation passed. |
| strict | passed | True | ENVO:00000128 | The native validation passed. |

## Scientific And Domain Assessments

### Distance from the glacier and depth to ice-cemented soil in University Valley, Antarctica

evidence: supported. Targets: ENVO:00000128.

Marinova and colleagues surveyed four high-elevation dry valleys in the Quartermain Mountains of Antarctica in December 2009 and December 2010. The survey reported 475 depth measurements at 147 field sites, including 68 sites across three transects in University Valley. The authors fitted site means and excluded sites where probing stopped before reaching ice-cemented ground. Ice-cemented ground in University Valley lay at depths of 0–98 cm. The central transect recorded ice at the surface at the glacier margin. At 1,492.9 m from that margin two depths, 93 and 97 cm, gave a site mean of 95 cm. Among 62 University Valley sites where investigators reached ice-cemented ground, a linear fit to the published site means gives 31.54 cm greater depth per kilometre farther from the glacier. The authors report the rounded slope of 32 cm per kilometre.

## Findings

### F1: Distance from the glacier and depth to ice-cemented soil in University Valley, Antarctica

minor / open / confirmed; issue key: quartermain-dry-valley-soil-ice-depth-survey.

Marinova and colleagues surveyed four high-elevation dry valleys in the Quartermain Mountains of Antarctica in December 2009 and December 2010. The survey reported 475 depth measurements at 147 field sites, including 68 sites across three transects in University Valley. The authors fitted site means and excluded sites where probing stopped before reaching ice-cemented ground. Ice-cemented ground in University Valley lay at depths of 0–98 cm. The central transect recorded ice at the surface at the glacier margin. At 1,492.9 m from that margin two depths, 93 and 97 cm, gave a site mean of 95 cm. Among 62 University Valley sites where investigators reached ice-cemented ground, a linear fit to the published site means gives 31.54 cm greater depth per kilometre farther from the glacier. The authors report the rounded slope of 32 cm per kilometre.

## Recommended Actions And Acceptance Checks

### ACT1

Record the field setting, soil-ice depths and observed spatial gradient.

- Recalculate the reported distance gradient and two central-transect site means.
- Verify exact regeneration and preservation of the prior incubation graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/dry_valley.yaml; Native identity and source attestation | supports | University Valley is a named Antarctic dry valley. Soil depth observations describe this valley floor. |
| E2 | https://doi.org/10.1017/S095410201200123X; Methods and Figure 2 | supports | Marinova and colleagues surveyed four high-elevation dry valleys in the Quartermain Mountains of Antarctica in December 2009 and December 2010. The survey reported 475 depth measurements at 147 field sites, including 68 sites across three transects in University Valley. The authors fitted site means and excluded sites where probing stopped before reaching ice-cemented ground. |
| E3 | https://doi.org/10.1017/S095410201200123X; Figure 2 and University Valley results | supports | The investigators surveyed three valley-floor transects referenced to the glacier margin. |
| E4 | https://doi.org/10.1017/S095410201200123X; University Valley supplemental table, central transect and article abstract | supports | Ice-cemented ground in University Valley lay at depths of 0–98 cm. The central transect recorded ice at the surface at the glacier margin. At 1,492.9 m from that margin two depths, 93 and 97 cm, gave a site mean of 95 cm. |
| E5 | https://doi.org/10.1017/S095410201200123X; University Valley supplemental table, comparison with Figure 2 | supports | Among 62 University Valley sites where investigators reached ice-cemented ground, a linear fit to the published site means gives 31.54 cm greater depth per kilometre farther from the glacier. The authors report the rounded slope of 32 cm per kilometre. |

## Limits And Additional Notes

- The comparisons are spatial observations within University Valley. They do not measure temporal retreat, thaw rate or a causal effect of climate change.
- The 147 sites span four valleys. The other three valleys showed different spatial patterns, and measurements where ice was not reached give only a lower bound on depth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T030420Z-quartermain-dry-valley-soil-ice-depth-survey
kind: record
repository: CultureBotAI/HabitatMech
title: Distance from the glacier and depth to ice-cemented soil in University Valley,
  Antarctica
started_at: '2026-12-18T03:02:33.785452Z'
finished_at: '2026-12-18T03:04:20.029311Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article and supplement, reproduced the fitted
    slope from measured site means, and checked the treatment of depth lower bounds.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ice-cemented ground lay deeper farther from the glacier in University Valley.
  The three valley-floor transects covered 68 sites.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/dry_valley.yaml
    sha256: 0596b00f150348ef3c8e1bc66afef5aaa98bf377089efc140c93a304595077c3
    role: target
  - path: reviews/structured/20261213T022921Z-dry-valley-permafrost-temperature-proposal/review.yaml
    sha256: ddf84dc3d5c9756790cfd33bb5c0f925af9a30dac70c179f5aa2b02fe99bd997
    role: context
targets:
- target_id: ENVO:00000128
  label: dry valley
  path: data/habitats/terrestrial/dry_valley.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Authoritative study graph
scope:
  description: Marinova and colleagues surveyed four high-elevation dry valleys in
    the Quartermain Mountains of Antarctica in December 2009 and December 2010.
  selection: University Valley is a named Antarctic dry valley. Soil depth observations
    describe this valley floor.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000128
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/dry_valley.yaml
  locator: Native identity and source attestation
  summary: University Valley is a named Antarctic dry valley. Soil depth observations
    describe this valley floor.
  snapshot_sha256: 0596b00f150348ef3c8e1bc66afef5aaa98bf377089efc140c93a304595077c3
  accessed_at: '2026-12-18T03:04:20.029311Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/S095410201200123X
  locator: Methods and Figure 2
  summary: Marinova and colleagues surveyed four high-elevation dry valleys in the
    Quartermain Mountains of Antarctica in December 2009 and December 2010. The survey
    reported 475 depth measurements at 147 field sites, including 68 sites across
    three transects in University Valley. The authors fitted site means and excluded
    sites where probing stopped before reaching ice-cemented ground.
  snapshot_sha256: 8cb351b7458a16e36aed3d30c573e5aca43d936e0d8b615324f47b92207987e4
  accessed_at: '2026-12-18T03:04:20.029311Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/S095410201200123X
  locator: Figure 2 and University Valley results
  summary: The investigators surveyed three valley-floor transects referenced to the
    glacier margin.
  snapshot_sha256: 8cb351b7458a16e36aed3d30c573e5aca43d936e0d8b615324f47b92207987e4
  accessed_at: '2026-12-18T03:04:20.029311Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1017/S095410201200123X
  locator: University Valley supplemental table, central transect and article abstract
  summary: Ice-cemented ground in University Valley lay at depths of 0–98 cm. The
    central transect recorded ice at the surface at the glacier margin. At 1,492.9
    m from that margin two depths, 93 and 97 cm, gave a site mean of 95 cm.
  snapshot_sha256: 773e68eb9fc63c4c1e7c771a057d2507ad0f2a237f4b1cb8f3b544bc32537517
  accessed_at: '2026-12-18T03:04:20.029311Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1017/S095410201200123X
  locator: University Valley supplemental table, comparison with Figure 2
  summary: Among 62 University Valley sites where investigators reached ice-cemented
    ground, a linear fit to the published site means gives 31.54 cm greater depth
    per kilometre farther from the glacier. The authors report the rounded slope of
    32 cm per kilometre.
  snapshot_sha256: 773e68eb9fc63c4c1e7c771a057d2507ad0f2a237f4b1cb8f3b544bc32537517
  accessed_at: '2026-12-18T03:04:20.029311Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/dry_valley.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartermain-dry-valley-soil-ice-depth-survey/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartermain-dry-valley-soil-ice-depth-survey/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartermain-dry-valley-soil-ice-depth-survey/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Distance from the glacier and depth to ice-cemented soil in University Valley,
    Antarctica
  outcome: supported
  summary: Marinova and colleagues surveyed four high-elevation dry valleys in the
    Quartermain Mountains of Antarctica in December 2009 and December 2010. The survey
    reported 475 depth measurements at 147 field sites, including 68 sites across
    three transects in University Valley. The authors fitted site means and excluded
    sites where probing stopped before reaching ice-cemented ground. Ice-cemented
    ground in University Valley lay at depths of 0–98 cm. The central transect recorded
    ice at the surface at the glacier margin. At 1,492.9 m from that margin two depths,
    93 and 97 cm, gave a site mean of 95 cm. Among 62 University Valley sites where
    investigators reached ice-cemented ground, a linear fit to the published site
    means gives 31.54 cm greater depth per kilometre farther from the glacier. The
    authors report the rounded slope of 32 cm per kilometre.
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: quartermain-dry-valley-soil-ice-depth-survey
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Distance from the glacier and depth to ice-cemented soil in University Valley,
    Antarctica
  description: Marinova and colleagues surveyed four high-elevation dry valleys in
    the Quartermain Mountains of Antarctica in December 2009 and December 2010. The
    survey reported 475 depth measurements at 147 field sites, including 68 sites
    across three transects in University Valley. The authors fitted site means and
    excluded sites where probing stopped before reaching ice-cemented ground. Ice-cemented
    ground in University Valley lay at depths of 0–98 cm. The central transect recorded
    ice at the surface at the glacier margin. At 1,492.9 m from that margin two depths,
    93 and 97 cm, gave a site mean of 95 cm. Among 62 University Valley sites where
    investigators reached ice-cemented ground, a linear fit to the published site
    means gives 31.54 cm greater depth per kilometre farther from the glacier. The
    authors report the rounded slope of 32 cm per kilometre.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000128
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the field setting, soil-ice depths and observed spatial gradient.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate the reported distance gradient and two central-transect site means.
  - Verify exact regeneration and preservation of the prior incubation graph.
  target_ids:
  - ENVO:00000128
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Authoritative study graph
limitations:
- The comparisons are spatial observations within University Valley. They do not measure
  temporal retreat, thaw rate or a causal effect of climate change.
- The 147 sites span four valleys. The other three valleys showed different spatial
  patterns, and measurements where ice was not reached give only a lower bound on
  depth.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T022921Z-dry-valley-permafrost-temperature-proposal
  relationship: The existing review describes a laboratory incubation of University
    Valley material. This independent study measured the depth to ground ice in the
    field.
```
