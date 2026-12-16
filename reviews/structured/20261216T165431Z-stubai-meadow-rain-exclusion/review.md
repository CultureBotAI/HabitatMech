# Rain exclusion and soil water and nitrate in a managed mountain meadow

- Review: 20261216T165431Z-stubai-meadow-rain-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:53:02.003470Z
- Finished UTC: 2026-12-16T16:54:31.887977Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rain exclusion at a Stubai Valley mountain meadow reduced shallow soil water content and lowered the pre-mowing extractable nitrate pool relative to nearby controls.

## Scope And Provenance

Independent field comparison of rain-excluded and nearby control meadow plots in the Stubai Valley.

Selection: BacDive assigns 52 strains to its broad Meadow source category, which is a close match to the ENVO meadow ecosystem. A source decision preserves the distinct meadow-soil owner ENVO:00005761. The Stubai mountain meadow is an independent field example of the ecosystem, where the authors measured shallow soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000108 | data/habitats/terrestrial/meadow_ecosystem.yaml | generated | meadow ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000108 | The native validation passed. |
| overlay | passed | True | ENVO:00000108 | The native validation passed. |
| strict | passed | True | ENVO:00000108 | The native validation passed. |

## Scientific And Domain Assessments

### Soil water and extractable nitrate in a directly monitored meadow field treatment

evidence: supported. Targets: ENVO:00000108.

Three rain shelters excluded precipitation for eight weeks at a mown mountain meadow near Neustift in the Austrian Stubai Valley, June 16 to August 11, 2010. The authors compared sheltered plots with nearby controls and reported 363 mm of excluded rainfall. The same plots had experienced a similar drought treatment the previous year. During rain exclusion, volumetric soil water content at 5 cm depth in sheltered plots fell from 48.4% to 14.1%. The controls ranged from 38.8% to 53.3% during the same period. The sheltered plots started slightly drier. The published range for controls covers the entire period. Before mowing, mean water-extractable soil nitrate was 55.4% lower in the sheltered treatment than in controls (Table 1a, P &lt; 0.05). Each soil sample combined material from two collars to 10 cm depth. Nitrate was quantified by ion chromatography of a water extract. The post-mowing drought contrast was nonsignificant (Table 1b).

## Findings

### F1: Meadow hydrology and extractable nitrate under field rain exclusion are absent

minor / open / confirmed; issue key: stubai-meadow-rain-exclusion.

The reviewed fertilizer assay graph captures a different intervention and does not describe the measured soil response to precipitation exclusion.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Stubai meadow soil-water and pre-mowing extractable nitrate responses to the 2010 field rain-exclusion experiment.

- Preserve the entire earlier Hongyuan graph, its event and all BacDive and ontology fields.
- Use the 5-cm field soil water measurement and keep the control range distinct from the ordered sheltered measurements.
- Bind the pre-mowing extractable nitrate difference to the 0–10 cm samples, three field replicates, and the field experiment.
- Pass strict validation and one-owner canary reproduction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/meadow_ecosystem.yaml; BacDive Meadow source, 52 STRAIN assertions; native broad ecosystem and existing Hongyuan graph. | supports | BacDive assigns 52 strains to its broad Meadow source category, which is a close match to the ENVO meadow ecosystem. A source decision preserves the distinct meadow-soil owner ENVO:00005761. The Stubai mountain meadow is an independent field example of the ecosystem, where the authors measured shallow soil. |
| E2 | reviews/structured/20261211T203856Z-meadow-ecosystem-p20-soil-assays/review.yaml; Hongyuan fertilizer and soil enzyme assay review. | supports | The existing study measured soil enzyme assays after Hongyuan meadow fertilization. Its graph, all previous curation events, source membership and the separate meadow-soil owner retain their existing interpretation. |
| E3 | https://doi.org/10.1111/nph.12569; Published pp. 917–920, Fig. 1c and Table 1a,b. | supports | Three rain shelters excluded precipitation for eight weeks at a mown mountain meadow near Neustift in the Austrian Stubai Valley, June 16 to August 11, 2010. The authors compared sheltered plots with nearby controls and reported 363 mm of excluded rainfall. The same plots had experienced a similar drought treatment the previous year. During rain exclusion, volumetric soil water content at 5 cm depth in sheltered plots fell from 48.4% to 14.1%. The controls ranged from 38.8% to 53.3% during the same period. The sheltered plots started slightly drier. The published range for controls covers the entire period. Before mowing, mean water-extractable soil nitrate was 55.4% lower in the sheltered treatment than in controls (Table 1a, P &lt; 0.05). Each soil sample combined material from two collars to 10 cm depth. Nitrate was quantified by ion chromatography of a water extract. The post-mowing drought contrast was nonsignificant (Table 1b). |

## Limits And Additional Notes

- The three shelter plots are the field treatment units. Sensor readings were repeated over time, and the paper gives no probe count per arm or dispersion for the plotted soil-water traces. Table 1 pools repeated observations across three sampling times before mowing (n = 9 per arm); these are not nine independent treatment plots. No nitrate-production or leaching rate was measured.
- The entire meadow site was mown on August 8–9. On August 11 all plots received 20 mm of collected rainwater and the shelters were then removed. The sampled nitrate contrast is restricted to the pre-mowing comparison.
- The existing study measured soil enzyme assays after Hongyuan meadow fertilization. Its graph, all previous curation events, source membership and the separate meadow-soil owner retain their existing interpretation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T165431Z-stubai-meadow-rain-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Rain exclusion and soil water and nitrate in a managed mountain meadow
started_at: '2026-12-16T16:53:02.003470Z'
finished_at: '2026-12-16T16:54:31.887977Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I verified the native meadow and its previous study, inspected
    the original Methods, Figure 1c and Table 1, and compared the hydrological readback
    with a separate reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rain exclusion at a Stubai Valley mountain meadow reduced shallow soil water
  content and lowered the pre-mowing extractable nitrate pool relative to nearby controls.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/meadow_ecosystem.yaml
    sha256: 7ca45b926b2606993587f488705e42a4140aba120ea50d0a9758cb3e787f58e1
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T203856Z-meadow-ecosystem-p20-soil-assays/review.yaml
    sha256: e7ae59532fa9a14be2f5d69b1ccc30d3887b79f002c58ffd3981f4702179f172
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:00000108
  label: meadow ecosystem
  path: data/habitats/terrestrial/meadow_ecosystem.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
scope:
  description: Independent field comparison of rain-excluded and nearby control meadow
    plots in the Stubai Valley.
  selection: BacDive assigns 52 strains to its broad Meadow source category, which
    is a close match to the ENVO meadow ecosystem. A source decision preserves the
    distinct meadow-soil owner ENVO:00005761. The Stubai mountain meadow is an independent
    field example of the ecosystem, where the authors measured shallow soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000108
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/meadow_ecosystem.yaml
  locator: BacDive Meadow source, 52 STRAIN assertions; native broad ecosystem and
    existing Hongyuan graph.
  summary: BacDive assigns 52 strains to its broad Meadow source category, which is
    a close match to the ENVO meadow ecosystem. A source decision preserves the distinct
    meadow-soil owner ENVO:00005761. The Stubai mountain meadow is an independent
    field example of the ecosystem, where the authors measured shallow soil.
  snapshot_sha256: 7ca45b926b2606993587f488705e42a4140aba120ea50d0a9758cb3e787f58e1
  accessed_at: '2026-12-16T16:54:31.887977Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T203856Z-meadow-ecosystem-p20-soil-assays/review.yaml
  locator: Hongyuan fertilizer and soil enzyme assay review.
  summary: The existing study measured soil enzyme assays after Hongyuan meadow fertilization.
    Its graph, all previous curation events, source membership and the separate meadow-soil
    owner retain their existing interpretation.
  snapshot_sha256: e7ae59532fa9a14be2f5d69b1ccc30d3887b79f002c58ffd3981f4702179f172
  accessed_at: '2026-12-16T16:54:31.887977Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12569
  locator: Published pp. 917–920, Fig. 1c and Table 1a,b.
  summary: Three rain shelters excluded precipitation for eight weeks at a mown mountain
    meadow near Neustift in the Austrian Stubai Valley, June 16 to August 11, 2010.
    The authors compared sheltered plots with nearby controls and reported 363 mm
    of excluded rainfall. The same plots had experienced a similar drought treatment
    the previous year. During rain exclusion, volumetric soil water content at 5 cm
    depth in sheltered plots fell from 48.4% to 14.1%. The controls ranged from 38.8%
    to 53.3% during the same period. The sheltered plots started slightly drier. The
    published range for controls covers the entire period. Before mowing, mean water-extractable
    soil nitrate was 55.4% lower in the sheltered treatment than in controls (Table
    1a, P < 0.05). Each soil sample combined material from two collars to 10 cm depth.
    Nitrate was quantified by ion chromatography of a water extract. The post-mowing
    drought contrast was nonsignificant (Table 1b).
  snapshot_sha256: 2eca342b9ef7db9010f5d255da09931df156b76263f91c8da2b3f9376999f098
  accessed_at: '2026-12-16T16:54:31.887977Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stubai-meadow-rain-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stubai-meadow-rain-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stubai-meadow-rain-exclusion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water and extractable nitrate in a directly monitored meadow field treatment
  outcome: supported
  summary: Three rain shelters excluded precipitation for eight weeks at a mown mountain
    meadow near Neustift in the Austrian Stubai Valley, June 16 to August 11, 2010.
    The authors compared sheltered plots with nearby controls and reported 363 mm
    of excluded rainfall. The same plots had experienced a similar drought treatment
    the previous year. During rain exclusion, volumetric soil water content at 5 cm
    depth in sheltered plots fell from 48.4% to 14.1%. The controls ranged from 38.8%
    to 53.3% during the same period. The sheltered plots started slightly drier. The
    published range for controls covers the entire period. Before mowing, mean water-extractable
    soil nitrate was 55.4% lower in the sheltered treatment than in controls (Table
    1a, P < 0.05). Each soil sample combined material from two collars to 10 cm depth.
    Nitrate was quantified by ion chromatography of a water extract. The post-mowing
    drought contrast was nonsignificant (Table 1b).
  target_ids:
  - ENVO:00000108
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: stubai-meadow-rain-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Meadow hydrology and extractable nitrate under field rain exclusion are absent
  description: The reviewed fertilizer assay graph captures a different intervention
    and does not describe the measured soil response to precipitation exclusion.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00000108
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Stubai meadow soil-water and pre-mowing extractable nitrate
    responses to the 2010 field rain-exclusion experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the entire earlier Hongyuan graph, its event and all BacDive and ontology
    fields.
  - Use the 5-cm field soil water measurement and keep the control range distinct
    from the ordered sheltered measurements.
  - Bind the pre-mowing extractable nitrate difference to the 0–10 cm samples, three
    field replicates, and the field experiment.
  - Pass strict validation and one-owner canary reproduction.
  target_ids:
  - ENVO:00000108
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
limitations:
- The three shelter plots are the field treatment units. Sensor readings were repeated
  over time, and the paper gives no probe count per arm or dispersion for the plotted
  soil-water traces. Table 1 pools repeated observations across three sampling times
  before mowing (n = 9 per arm); these are not nine independent treatment plots. No
  nitrate-production or leaching rate was measured.
- The entire meadow site was mown on August 8–9. On August 11 all plots received 20
  mm of collected rainwater and the shelters were then removed. The sampled nitrate
  contrast is restricted to the pre-mowing comparison.
- The existing study measured soil enzyme assays after Hongyuan meadow fertilization.
  Its graph, all previous curation events, source membership and the separate meadow-soil
  owner retain their existing interpretation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T203856Z-meadow-ecosystem-p20-soil-assays
  relationship: The existing study measured soil enzyme assays after Hongyuan meadow
    fertilization. Its graph, all previous curation events, source membership and
    the separate meadow-soil owner retain their existing interpretation.
```
