# Floodplain sediment deposition before and after Pocomoke River levee breaches

- Review: 20261216T204518Z-pocomoke-floodplain-sediment-reconnection
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T20:42:59.535776Z
- Finished UTC: 2026-12-16T20:45:18.110760Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Sediment accumulated faster on both reconnected Pocomoke River floodplains during the later, wetter period. Deposition also increased at both comparison sites. Within restored floodplains, the spatial pattern varied among levee breaches.

## Scope And Provenance

Sediment deposited on four Maryland floodplains between April 2014 and November 2016.

Selection: Both source paths identify sediment on floodplains. This study directly measured new deposits on the floodplain surface and supplies a field counterpart to the existing drying and rewetting experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4fcc4e7851 | data/habitats/terrestrial/sediment__7111b532.yaml | generated | floodplain sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4fcc4e7851 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4fcc4e7851 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4fcc4e7851 | The native validation passed. |

## Scientific And Domain Assessments

### Field accumulation of river sediment on floodplains across a levee reconnection

evidence: supported. Targets: habitatmech:GOLD.4fcc4e7851.

Noe and colleagues measured sediment deposited above feldspar marker horizons at four Pocomoke River floodplains. The archived plot inventory lists 75 markers, including six integration plots per site. Partial levee breaches reconnected a headwater floodplain and a mainstem floodplain. The study also monitored a channelized mainstem site and a naturally connected mainstem site. The before period ran from April to December 2014 and the after period from December 2014 to November 2016. Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored headwater and from 1.8 to 5.3 mm at the restored mainstem. It also increased from 1.3 to 5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site. All four sites experienced the wetter later period. After reconnection, the authors found greater deposition near some levee breaches. On the restored mainstem floodplain, accumulation remained moderate or low near the three most downstream breaches. Figure 6 maps the marker measurements within each floodplain.

## Findings

### F1: Field marker horizons distinguish floodplain deposition from an isolated restoration effect

minor / open / confirmed; issue key: pocomoke-floodplain-sediment-reconnection.

Noe and colleagues measured sediment deposited above feldspar marker horizons at four Pocomoke River floodplains. The archived plot inventory lists 75 markers, including six integration plots per site. Partial levee breaches reconnected a headwater floodplain and a mainstem floodplain. The study also monitored a channelized mainstem site and a naturally connected mainstem site. The before period ran from April to December 2014 and the after period from December 2014 to November 2016. Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored headwater and from 1.8 to 5.3 mm at the restored mainstem. It also increased from 1.3 to 5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site. All four sites experienced the wetter later period. After reconnection, the authors found greater deposition near some levee breaches. On the restored mainstem floodplain, accumulation remained moderate or low near the three most downstream breaches. Figure 6 maps the marker measurements within each floodplain.

## Recommended Actions And Acceptance Checks

### ACT1

Add the four before-and-after deposition rates and the spatial variation near breaches.

- Keep both comparison floodplains and the different rainfall periods visible.
- Distinguish millimetres of vertical accumulation from sediment mass per unit area.
- Keep the measurements at each location separate from predictions about other reaches.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__7111b532.yaml; Native identity and source attestation | supports | Both source paths identify sediment on floodplains. This study directly measured new deposits on the floodplain surface and supplies a field counterpart to the existing drying and rewetting experiment. |
| E2 | https://doi.org/10.1016/j.ecoleng.2019.08.002; Sections 2.7.1 and 3.5.1, Table 5 and Figure 6. | supports | Sediment accumulated faster on both reconnected Pocomoke River floodplains during the later, wetter period. Deposition also increased at both comparison sites. Within restored floodplains, the spatial pattern varied among levee breaches. |
| E3 | https://doi.org/10.5066/P9G2LP0Z; GPS data of plots, Sheet1, Site, Feldspar pad and Integration Plot columns. | supports | Noe and colleagues measured sediment deposited above feldspar marker horizons at four Pocomoke River floodplains. The archived plot inventory lists 75 markers, including six integration plots per site. |
| E4 | https://doi.org/10.1016/j.ecoleng.2019.08.002; Sections 2.1 and 2.7.1, study design and rate intervals. | supports | Partial levee breaches reconnected a headwater floodplain and a mainstem floodplain. The study also monitored a channelized mainstem site and a naturally connected mainstem site. The before period ran from April to December 2014 and the after period from December 2014 to November 2016. |
| E5 | https://doi.org/10.1016/j.ecoleng.2019.08.002; Section 3.5.1 and Table 5, vertical deposition in mm per year. | supports | Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored headwater and from 1.8 to 5.3 mm at the restored mainstem. It also increased from 1.3 to 5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site. All four sites experienced the wetter later period. |
| E6 | https://doi.org/10.1016/j.ecoleng.2019.08.002; Section 3.5.1 and Figure 6, restored headwater and mainstem marker locations. | supports | After reconnection, the authors found greater deposition near some levee breaches. On the restored mainstem floodplain, accumulation remained moderate or low near the three most downstream breaches. Figure 6 maps the marker measurements within each floodplain. |

## Limits And Additional Notes

- All four sites received more sediment in the later period. Wetter conditions and large floods prevent attributing the entire increase at the treated sites to restoration.
- The USGS coordinate workbook verifies the sampling network. The deposition rates come from the article's Table 5.
- The spatial pattern varies among breaches. The sediment study measured no response of the GOLD source organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T204518Z-pocomoke-floodplain-sediment-reconnection
kind: record
repository: CultureBotAI/HabitatMech
title: Floodplain sediment deposition before and after Pocomoke River levee breaches
started_at: '2026-12-16T20:42:59.535776Z'
finished_at: '2026-12-16T20:45:18.110760Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the four vertical accretion contrasts in Table 5 and
    Figure 6 against the sampling design. Independently counted the marker and integration
    plots in the agency's coordinate workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Sediment accumulated faster on both reconnected Pocomoke River floodplains
  during the later, wetter period. Deposition also increased at both comparison sites.
  Within restored floodplains, the spatial pattern varied among levee breaches.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sediment__7111b532.yaml
    sha256: c9b7681605999f413b7dbab53f79c5ed9b202a49cd04827946a7dc9a28b51568
    role: target
  - path: reviews/structured/20261211T182458Z-floodplain-sediment-water-regime-response/review.yaml
    sha256: 843a9d97646b852991bbdc4a7de1bf76652dae3a5c261858220ec92147e2429e
    role: context
targets:
- target_id: habitatmech:GOLD.4fcc4e7851
  label: floodplain sediment
  path: data/habitats/terrestrial/sediment__7111b532.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__7111b532.yaml
    role: Authoritative study graph
scope:
  description: Sediment deposited on four Maryland floodplains between April 2014
    and November 2016.
  selection: Both source paths identify sediment on floodplains. This study directly
    measured new deposits on the floodplain surface and supplies a field counterpart
    to the existing drying and rewetting experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4fcc4e7851
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__7111b532.yaml
  locator: Native identity and source attestation
  summary: Both source paths identify sediment on floodplains. This study directly
    measured new deposits on the floodplain surface and supplies a field counterpart
    to the existing drying and rewetting experiment.
  snapshot_sha256: c9b7681605999f413b7dbab53f79c5ed9b202a49cd04827946a7dc9a28b51568
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2019.08.002
  locator: Sections 2.7.1 and 3.5.1, Table 5 and Figure 6.
  summary: Sediment accumulated faster on both reconnected Pocomoke River floodplains
    during the later, wetter period. Deposition also increased at both comparison
    sites. Within restored floodplains, the spatial pattern varied among levee breaches.
  snapshot_sha256: 83e470d073a347f696993644c8f037b6705b809e4b45841c0209a7de9b7ac3aa
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5066/P9G2LP0Z
  locator: GPS data of plots, Sheet1, Site, Feldspar pad and Integration Plot columns.
  summary: Noe and colleagues measured sediment deposited above feldspar marker horizons
    at four Pocomoke River floodplains. The archived plot inventory lists 75 markers,
    including six integration plots per site.
  snapshot_sha256: cfb591b2c58eda31621fb6b5083c05dafb66fa12345a13647bd544581a5e69c8
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2019.08.002
  locator: Sections 2.1 and 2.7.1, study design and rate intervals.
  summary: Partial levee breaches reconnected a headwater floodplain and a mainstem
    floodplain. The study also monitored a channelized mainstem site and a naturally
    connected mainstem site. The before period ran from April to December 2014 and
    the after period from December 2014 to November 2016.
  snapshot_sha256: 83e470d073a347f696993644c8f037b6705b809e4b45841c0209a7de9b7ac3aa
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2019.08.002
  locator: Section 3.5.1 and Table 5, vertical deposition in mm per year.
  summary: Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored
    headwater and from 1.8 to 5.3 mm at the restored mainstem. It also increased from
    1.3 to 5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site.
    All four sites experienced the wetter later period.
  snapshot_sha256: 83e470d073a347f696993644c8f037b6705b809e4b45841c0209a7de9b7ac3aa
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2019.08.002
  locator: Section 3.5.1 and Figure 6, restored headwater and mainstem marker locations.
  summary: After reconnection, the authors found greater deposition near some levee
    breaches. On the restored mainstem floodplain, accumulation remained moderate
    or low near the three most downstream breaches. Figure 6 maps the marker measurements
    within each floodplain.
  snapshot_sha256: 83e470d073a347f696993644c8f037b6705b809e4b45841c0209a7de9b7ac3aa
  accessed_at: '2026-12-16T20:45:18.110760Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sediment__7111b532.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4fcc4e7851
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/pocomoke-floodplain-sediment-reconnection/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4fcc4e7851
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/pocomoke-floodplain-sediment-reconnection/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/pocomoke-floodplain-sediment-reconnection/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4fcc4e7851
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field accumulation of river sediment on floodplains across a levee reconnection
  outcome: supported
  summary: Noe and colleagues measured sediment deposited above feldspar marker horizons
    at four Pocomoke River floodplains. The archived plot inventory lists 75 markers,
    including six integration plots per site. Partial levee breaches reconnected a
    headwater floodplain and a mainstem floodplain. The study also monitored a channelized
    mainstem site and a naturally connected mainstem site. The before period ran from
    April to December 2014 and the after period from December 2014 to November 2016.
    Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored headwater
    and from 1.8 to 5.3 mm at the restored mainstem. It also increased from 1.3 to
    5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site. All
    four sites experienced the wetter later period. After reconnection, the authors
    found greater deposition near some levee breaches. On the restored mainstem floodplain,
    accumulation remained moderate or low near the three most downstream breaches.
    Figure 6 maps the marker measurements within each floodplain.
  target_ids:
  - habitatmech:GOLD.4fcc4e7851
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: pocomoke-floodplain-sediment-reconnection
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field marker horizons distinguish floodplain deposition from an isolated
    restoration effect
  description: Noe and colleagues measured sediment deposited above feldspar marker
    horizons at four Pocomoke River floodplains. The archived plot inventory lists
    75 markers, including six integration plots per site. Partial levee breaches reconnected
    a headwater floodplain and a mainstem floodplain. The study also monitored a channelized
    mainstem site and a naturally connected mainstem site. The before period ran from
    April to December 2014 and the after period from December 2014 to November 2016.
    Mean annual vertical deposition increased from 1.0 to 3.5 mm at the restored headwater
    and from 1.8 to 5.3 mm at the restored mainstem. It also increased from 1.3 to
    5.0 mm at the channelized site and from 1.0 to 12.2 mm at the natural site. All
    four sites experienced the wetter later period. After reconnection, the authors
    found greater deposition near some levee breaches. On the restored mainstem floodplain,
    accumulation remained moderate or low near the three most downstream breaches.
    Figure 6 maps the marker measurements within each floodplain.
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
  - habitatmech:GOLD.4fcc4e7851
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__7111b532.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four before-and-after deposition rates and the spatial variation
    near breaches.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep both comparison floodplains and the different rainfall periods visible.
  - Distinguish millimetres of vertical accumulation from sediment mass per unit area.
  - Keep the measurements at each location separate from predictions about other reaches.
  target_ids:
  - habitatmech:GOLD.4fcc4e7851
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__7111b532.yaml
    role: Authoritative study graph
limitations:
- All four sites received more sediment in the later period. Wetter conditions and
  large floods prevent attributing the entire increase at the treated sites to restoration.
- The USGS coordinate workbook verifies the sampling network. The deposition rates
  come from the article's Table 5.
- The spatial pattern varies among breaches. The sediment study measured no response
  of the GOLD source organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T182458Z-floodplain-sediment-water-regime-response
  relationship: The previous review assessed a laboratory drying and rewetting comparison
    on storm-deposited sediment.
```
