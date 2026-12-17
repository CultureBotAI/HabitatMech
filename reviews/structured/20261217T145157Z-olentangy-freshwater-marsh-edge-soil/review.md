# Review field flood-pulse responses in Olentangy freshwater marsh-edge soil

- Review: 20261217T145157Z-olentangy-freshwater-marsh-edge-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:49:04.273492Z
- Finished UTC: 2026-12-17T14:51:57.314260Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Water levels rose briefly above the soil surface at the usually dry marsh edges. One week after the pulses subsided, mean nitrous oxide emissions remained higher than one week before the pulses. The separate seasonal comparison detected no difference between a pulsed year and a steady-flow year.

## Scope And Provenance

Assess water level and nitrous oxide exchange in the usually dry, intermittently flooded edge plots.

Selection: The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Wetland-upland transition &gt; Freshwater marsh denotes soil at the freshwater marsh boundary. The frozen node 8260 has no counted organisms, studies or BioSamples. The two Olentangy transects link the normally dry bank plots to the flooded marsh interiors. The earlier Old Woman Creek studies concern a different site, field water and extractable organic carbon, and a laboratory oxygen comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 473145e83ff11fadf399b4c5293fbd605377a228.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Flood-pulse timing and nitrous oxide exchange in Olentangy freshwater marsh-edge soil

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

Hernandez and Mitsch sampled hydric alluvial soil along the landward slopes of two 1 ha freshwater marshes created beside the Olentangy River in Columbus, Ohio. Each basin had three edge plots at 0.18 m above its mean water level, at the upper end of transects extending to permanently flooded areas. The edge was usually dry and intermittently flooded. Figure 1 maps the plots on the slopes of the basins. Water pumped from the river supplied both basins with scheduled winter and spring pulses in 2003 and 2004, followed by steady pumping in 2005. Both basins received the same schedule. The investigators grouped repeat visits at the same edge plots by the week before, during and one week after pulses. Three naturally occurring floods also reached the basins during the 2.5-year study. The original Fig. 5a edge panel shows mean water levels of approximately −0.36 m before, +0.08 m during and −0.25 m after the flood pulses, relative to the soil surface. The study recorded standing water at flooded plots and groundwater using one edge well per basin when the surface was exposed. Bars are means with standard errors. Results on p. 868 give edge N₂O–N emissions of 4.1 ± 1.8 µg N m⁻² h⁻¹ one week before a pulse and 7.25 ± 3.3 one week after (means ± SE). The before–after comparison gave P = 0.02, and Fig. 5b shows distinct letters. Chamber estimates represent net exchange over the field soil. The during-pulse mean is 11.3 ± 3.1 µg N m⁻² h⁻¹ in the main Results and about 8.7 in the original Fig. 5b. Both exhibits place it above the before-pulse mean (P = 0.01 in Results). The abstract prints 11.3 ± 3.2 and rounds the after-pulse mean to 7.3. The before and after values agree across the figure and text. The separate seasonal comparison in Fig. 6a found no significant difference in edge-soil N₂O emissions between the pulsed year (2004) and the steady-flow year (2005). The authors excluded 2003 and the two January periods from that analysis. The seasonal comparisons average observations over longer intervals than Fig. 5. These repeated chamber observations came from six plots in two adjacent basins receiving the same hydrologic regime. Weather and year varied with the pumping schedule. The measurements quantify net exchange at the soil surface. They do not identify how much N₂O arose from nitrification, denitrification or transport.

## Findings

### F1: Olentangy freshwater marsh-edge soil lacks the measured flood-pulse comparison

minor / open / confirmed; issue key: olentangy-freshwater-marsh-edge-soil.

Water levels rose briefly above the soil surface at the usually dry marsh edges. One week after the pulses subsided, mean nitrous oxide emissions remained higher than one week before the pulses. The separate seasonal comparison detected no difference between a pulsed year and a steady-flow year.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field edge water-level change and before–after N₂O flux observations.

- Retain both existing Old Woman Creek graphs and their history.
- Keep the normally dry upper edge, six plots and two adjacent basins explicit.
- Keep the matching before and after values, during-pulse discrepancy and separate seasonal null in their respective contexts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.04d1069c2d; GOLD node 8260, native definition, parents and previous soil studies. | supports | The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Wetland-upland transition &gt; Freshwater marsh denotes soil at the freshwater marsh boundary. The frozen node 8260 has no counted organisms, studies or BioSamples. The two Olentangy transects link the normally dry bank plots to the flooded marsh interiors. The earlier Old Woman Creek studies concern a different site, field water and extractable organic carbon, and a laboratory oxygen comparison. |
| E2 | https://doi.org/10.1672/0277-5212%282006%2926%5B862%3Aiohpff%5D2.0.co%3B2; pp. 863–865, Fig. 1, Site Description and Gas Fluxes Measurements. | supports | Hernandez and Mitsch sampled hydric alluvial soil along the landward slopes of two 1 ha freshwater marshes created beside the Olentangy River in Columbus, Ohio. Each basin had three edge plots at 0.18 m above its mean water level, at the upper end of transects extending to permanently flooded areas. The edge was usually dry and intermittently flooded. Figure 1 maps the plots on the slopes of the basins. Water pumped from the river supplied both basins with scheduled winter and spring pulses in 2003 and 2004, followed by steady pumping in 2005. Both basins received the same schedule. The investigators grouped repeat visits at the same edge plots by the week before, during and one week after pulses. Three naturally occurring floods also reached the basins during the 2.5-year study. |
| E3 | https://doi.org/10.1672/0277-5212%282006%2926%5B862%3Aiohpff%5D2.0.co%3B2; pp. 867–870, Figs. 4–6, Short-Term Effects and pulsing vs steady flow. | supports | The original Fig. 5a edge panel shows mean water levels of approximately −0.36 m before, +0.08 m during and −0.25 m after the flood pulses, relative to the soil surface. The study recorded standing water at flooded plots and groundwater using one edge well per basin when the surface was exposed. Bars are means with standard errors. Results on p. 868 give edge N₂O–N emissions of 4.1 ± 1.8 µg N m⁻² h⁻¹ one week before a pulse and 7.25 ± 3.3 one week after (means ± SE). The before–after comparison gave P = 0.02, and Fig. 5b shows distinct letters. Chamber estimates represent net exchange over the field soil. The during-pulse mean is 11.3 ± 3.1 µg N m⁻² h⁻¹ in the main Results and about 8.7 in the original Fig. 5b. Both exhibits place it above the before-pulse mean (P = 0.01 in Results). The abstract prints 11.3 ± 3.2 and rounds the after-pulse mean to 7.3. The before and after values agree across the figure and text. The separate seasonal comparison in Fig. 6a found no significant difference in edge-soil N₂O emissions between the pulsed year (2004) and the steady-flow year (2005). The authors excluded 2003 and the two January periods from that analysis. The seasonal comparisons average observations over longer intervals than Fig. 5. |
| E4 | 20261216T094212Z-old-woman-creek-transition-carbon; Earlier Old Woman Creek habitat and field transect review. | supports | Ward’s Old Woman Creek oxygen experiment and Patel’s natural marsh–forest transect remain separate earlier studies on this owner. |

## Limits And Additional Notes

- These repeated chamber observations came from six plots in two adjacent basins receiving the same hydrologic regime. Weather and year varied with the pumping schedule. The measurements quantify net exchange at the soil surface. They do not identify how much N₂O arose from nitrification, denitrification or transport.
- The during-pulse mean is 11.3 ± 3.1 µg N m⁻² h⁻¹ in the main Results and about 8.7 in the original Fig. 5b. Both exhibits place it above the before-pulse mean (P = 0.01 in Results). The abstract prints 11.3 ± 3.2 and rounds the after-pulse mean to 7.3. The before and after values agree across the figure and text.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T145157Z-olentangy-freshwater-marsh-edge-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Review field flood-pulse responses in Olentangy freshwater marsh-edge soil
started_at: '2026-12-17T14:49:04.273492Z'
finished_at: '2026-12-17T14:51:57.314260Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original journal paper and the investigator’s dissertation.
    I compared the mapped plots, Fig. 5a,b and the actual units with the main Results
    and Fig. 6a. A second reader independently checked the conflicting during-pulse
    bar, agreed with the before–after comparison and confirmed the null seasonal outcome.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Water levels rose briefly above the soil surface at the usually dry marsh
  edges. One week after the pulses subsided, mean nitrous oxide emissions remained
  higher than one week before the pulses. The separate seasonal comparison detected
  no difference between a pulsed year and a steady-flow year.
source:
  git_revision: 473145e83ff11fadf399b4c5293fbd605377a228
  state: git_commit
  inputs:
  - path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 4438a3516c2595b753b8b477831d53051e705a3414ffe29932fa2dec9dcf3914
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: aeb5d081a6d5912ea0d5643975da39329e41d2765d9476a37750f7e2610a9fea
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T094212Z-old-woman-creek-transition-carbon/review.yaml
    sha256: a64f59de4c9480158af25f456a762ab5ca62a1c42b7eb124432f30e3e8c04e17
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess water level and nitrous oxide exchange in the usually dry, intermittently
    flooded edge plots.
  selection: The GOLD path Environmental > Terrestrial > Soil > Wetland-upland transition
    > Freshwater marsh denotes soil at the freshwater marsh boundary. The frozen node
    8260 has no counted organisms, studies or BioSamples. The two Olentangy transects
    link the normally dry bank plots to the flooded marsh interiors. The earlier Old
    Woman Creek studies concern a different site, field water and extractable organic
    carbon, and a laboratory oxygen comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.04d1069c2d
  locator: GOLD node 8260, native definition, parents and previous soil studies.
  summary: The GOLD path Environmental > Terrestrial > Soil > Wetland-upland transition
    > Freshwater marsh denotes soil at the freshwater marsh boundary. The frozen node
    8260 has no counted organisms, studies or BioSamples. The two Olentangy transects
    link the normally dry bank plots to the flooded marsh interiors. The earlier Old
    Woman Creek studies concern a different site, field water and extractable organic
    carbon, and a laboratory oxygen comparison.
  snapshot_sha256: aeb5d081a6d5912ea0d5643975da39329e41d2765d9476a37750f7e2610a9fea
  accessed_at: '2026-12-17T14:51:57.314260Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1672/0277-5212%282006%2926%5B862%3Aiohpff%5D2.0.co%3B2
  locator: pp. 863–865, Fig. 1, Site Description and Gas Fluxes Measurements.
  summary: Hernandez and Mitsch sampled hydric alluvial soil along the landward slopes
    of two 1 ha freshwater marshes created beside the Olentangy River in Columbus,
    Ohio. Each basin had three edge plots at 0.18 m above its mean water level, at
    the upper end of transects extending to permanently flooded areas. The edge was
    usually dry and intermittently flooded. Figure 1 maps the plots on the slopes
    of the basins. Water pumped from the river supplied both basins with scheduled
    winter and spring pulses in 2003 and 2004, followed by steady pumping in 2005.
    Both basins received the same schedule. The investigators grouped repeat visits
    at the same edge plots by the week before, during and one week after pulses. Three
    naturally occurring floods also reached the basins during the 2.5-year study.
  snapshot_sha256: 0e0aa42adeeafc42568185f3be689671e3cebe910a2adbf2a7229a428ea794c1
  accessed_at: '2026-12-17T14:51:57.314260Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1672/0277-5212%282006%2926%5B862%3Aiohpff%5D2.0.co%3B2
  locator: pp. 867–870, Figs. 4–6, Short-Term Effects and pulsing vs steady flow.
  summary: The original Fig. 5a edge panel shows mean water levels of approximately
    −0.36 m before, +0.08 m during and −0.25 m after the flood pulses, relative to
    the soil surface. The study recorded standing water at flooded plots and groundwater
    using one edge well per basin when the surface was exposed. Bars are means with
    standard errors. Results on p. 868 give edge N₂O–N emissions of 4.1 ± 1.8 µg N
    m⁻² h⁻¹ one week before a pulse and 7.25 ± 3.3 one week after (means ± SE). The
    before–after comparison gave P = 0.02, and Fig. 5b shows distinct letters. Chamber
    estimates represent net exchange over the field soil. The during-pulse mean is
    11.3 ± 3.1 µg N m⁻² h⁻¹ in the main Results and about 8.7 in the original Fig.
    5b. Both exhibits place it above the before-pulse mean (P = 0.01 in Results).
    The abstract prints 11.3 ± 3.2 and rounds the after-pulse mean to 7.3. The before
    and after values agree across the figure and text. The separate seasonal comparison
    in Fig. 6a found no significant difference in edge-soil N₂O emissions between
    the pulsed year (2004) and the steady-flow year (2005). The authors excluded 2003
    and the two January periods from that analysis. The seasonal comparisons average
    observations over longer intervals than Fig. 5.
  snapshot_sha256: b5a45456b21b4a947424465c75efe2639f6ac0746e664c98cfd3831899c01e02
  accessed_at: '2026-12-17T14:51:57.314260Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T094212Z-old-woman-creek-transition-carbon
  locator: Earlier Old Woman Creek habitat and field transect review.
  summary: Ward’s Old Woman Creek oxygen experiment and Patel’s natural marsh–forest
    transect remain separate earlier studies on this owner.
  snapshot_sha256: a64f59de4c9480158af25f456a762ab5ca62a1c42b7eb124432f30e3e8c04e17
  accessed_at: '2026-12-17T14:51:57.314260Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/olentangy-freshwater-marsh-edge-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/olentangy-freshwater-marsh-edge-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/olentangy-freshwater-marsh-edge-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Flood-pulse timing and nitrous oxide exchange in Olentangy freshwater marsh-edge
    soil
  outcome: supported
  summary: Hernandez and Mitsch sampled hydric alluvial soil along the landward slopes
    of two 1 ha freshwater marshes created beside the Olentangy River in Columbus,
    Ohio. Each basin had three edge plots at 0.18 m above its mean water level, at
    the upper end of transects extending to permanently flooded areas. The edge was
    usually dry and intermittently flooded. Figure 1 maps the plots on the slopes
    of the basins. Water pumped from the river supplied both basins with scheduled
    winter and spring pulses in 2003 and 2004, followed by steady pumping in 2005.
    Both basins received the same schedule. The investigators grouped repeat visits
    at the same edge plots by the week before, during and one week after pulses. Three
    naturally occurring floods also reached the basins during the 2.5-year study.
    The original Fig. 5a edge panel shows mean water levels of approximately −0.36
    m before, +0.08 m during and −0.25 m after the flood pulses, relative to the soil
    surface. The study recorded standing water at flooded plots and groundwater using
    one edge well per basin when the surface was exposed. Bars are means with standard
    errors. Results on p. 868 give edge N₂O–N emissions of 4.1 ± 1.8 µg N m⁻² h⁻¹
    one week before a pulse and 7.25 ± 3.3 one week after (means ± SE). The before–after
    comparison gave P = 0.02, and Fig. 5b shows distinct letters. Chamber estimates
    represent net exchange over the field soil. The during-pulse mean is 11.3 ± 3.1
    µg N m⁻² h⁻¹ in the main Results and about 8.7 in the original Fig. 5b. Both exhibits
    place it above the before-pulse mean (P = 0.01 in Results). The abstract prints
    11.3 ± 3.2 and rounds the after-pulse mean to 7.3. The before and after values
    agree across the figure and text. The separate seasonal comparison in Fig. 6a
    found no significant difference in edge-soil N₂O emissions between the pulsed
    year (2004) and the steady-flow year (2005). The authors excluded 2003 and the
    two January periods from that analysis. The seasonal comparisons average observations
    over longer intervals than Fig. 5. These repeated chamber observations came from
    six plots in two adjacent basins receiving the same hydrologic regime. Weather
    and year varied with the pumping schedule. The measurements quantify net exchange
    at the soil surface. They do not identify how much N₂O arose from nitrification,
    denitrification or transport.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: olentangy-freshwater-marsh-edge-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Olentangy freshwater marsh-edge soil lacks the measured flood-pulse comparison
  description: Water levels rose briefly above the soil surface at the usually dry
    marsh edges. One week after the pulses subsided, mean nitrous oxide emissions
    remained higher than one week before the pulses. The separate seasonal comparison
    detected no difference between a pulsed year and a steady-flow year.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field edge water-level change and before–after N₂O flux observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both existing Old Woman Creek graphs and their history.
  - Keep the normally dry upper edge, six plots and two adjacent basins explicit.
  - Keep the matching before and after values, during-pulse discrepancy and separate
    seasonal null in their respective contexts.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- These repeated chamber observations came from six plots in two adjacent basins receiving
  the same hydrologic regime. Weather and year varied with the pumping schedule. The
  measurements quantify net exchange at the soil surface. They do not identify how
  much N₂O arose from nitrification, denitrification or transport.
- The during-pulse mean is 11.3 ± 3.1 µg N m⁻² h⁻¹ in the main Results and about 8.7
  in the original Fig. 5b. Both exhibits place it above the before-pulse mean (P =
  0.01 in Results). The abstract prints 11.3 ± 3.2 and rounds the after-pulse mean
  to 7.3. The before and after values agree across the figure and text.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T094212Z-old-woman-creek-transition-carbon
  relationship: Ward’s Old Woman Creek oxygen experiment and Patel’s natural marsh–forest
    transect remain separate earlier studies on this owner.
```
