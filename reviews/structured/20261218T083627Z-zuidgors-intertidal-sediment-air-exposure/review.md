# Intertidal exposure, water content and erosion of natural Zuidgors mud

- Review: 20261218T083627Z-zuidgors-intertidal-sediment-air-exposure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:34:52.897650Z
- Finished UTC: 2026-12-18T08:36:27.961576Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Water content and shear strength changed during tidal exposure at Zuidgors. Reconstituted sediment exposed to air for 22 hours showed higher static yield stress than continuously submerged material. Figure 9C shows less cumulative erosion in the air-exposed bed, although the Results text gives the opposite direction.

## Scope And Provenance

Assess field tidal exposure and chamber erosion measurements for the natural Zuidgors sediment.

Selection: PREGO attests intertidal sediment through five taxon assertions. Van Rees and colleagues studied the Zuidgors tidal flat in the Western Scheldt, Netherlands. Their samples are independent of PREGO and of the 2013 Paulina mudflat material in the existing graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002179 | data/habitats/terrestrial/intertidal_sediment.yaml | generated | intertidal sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002179 | The native validation passed. |
| overlay | passed | True | ENVO:00002179 | The native validation passed. |
| strict | passed | True | ENVO:00002179 | The native validation passed. |

## Scientific And Domain Assessments

### Intertidal exposure, water content and erosion of natural Zuidgors mud

evidence: supported. Targets: ENVO:00002179.

Three positions on one tidal flat were sampled on 27 June 2022 during drought and 11 May 2023 after a storm, during a falling tide in each campaign. Readings within each station and time describe local variation. Each date represents different weather conditions. In 2023, the upper 5 mm at the highest station, X1, contained roughly 82% water at the first visit and 65% at the last, about 0.8 and 8.4 hours after high water. The middle station X2 stayed near 30%. At X3 the plotted means were approximately 43%, 52% and 38% across three visits. Figure 4 gives means and standard deviations from duplicate samples. Figure 5A places the first and last mean X1 shear strengths at about 2.5 and 6.5 kPa in 2022. The separate X2 series in 2023 rose from about 3.3 kPa at 1.3 hours to 6.6 kPa at 8 hours after high water. The figure gives standard deviations and states two readings per point in 2022 and eight in 2023. Methods report four 2022 readings per position and time. Natural sediment from X1 was homogenized for a series of deposited beds. The laboratory sediment had a median grain diameter of 17–29 µm, 69–85% mud and an initial water content of 60%. Five separate samples underwent erosion tests under different exposure histories. The two beds compared at equal elapsed time had either one hour of consolidation followed by 22 hours of air exposure or 23 hours of consolidation under water. The authors used duplicate material for the rheological comparison. Each cumulative erosion curve represents one preparation. At the last common stress step, after about 1,900 seconds of chamber testing, the dashed curve in Figure 9C reaches approximately 0.014 kg/m² for the bed exposed to air and the solid curve approximately 0.128 kg/m² for the continuously submerged bed. The Results text describes greater erosion after drying, reversing the plotted ordering. In Figure 9A, beds consolidated for one hour and then dried for zero or 22 hours reached about 0.48 and 0.014 kg/m², respectively. Filled markers show the 22-hour air exposure and open markers continuous submergence. The diamonds give approximately 290 versus 75 Pa at 45% versus 51% water in the two arms. The filled circle also lies above and to the left of its open counterpart. The legend and caption reverse the two shapes when identifying the erosion-tested samples. The caption gives three readings per point and standard deviations. One intact X1 core remained submerged from field collection until testing. The investigators observed no erosion response to stepped bed shear stress in this chamber test. The intact bed had its own field history and differs from newly homogenized, redeposited material.

## Findings

### F1: Intertidal sediment lacks the field and chamber measurements of drying and erosion at Zuidgors

minor / open / confirmed; issue key: zuidgors-intertidal-sediment-air-exposure.

Three positions on one tidal flat were sampled on 27 June 2022 during drought and 11 May 2023 after a storm, during a falling tide in each campaign. Readings within each station and time describe local variation. Each date represents different weather conditions. In 2023, the upper 5 mm at the highest station, X1, contained roughly 82% water at the first visit and 65% at the last, about 0.8 and 8.4 hours after high water. The middle station X2 stayed near 30%. At X3 the plotted means were approximately 43%, 52% and 38% across three visits. Figure 4 gives means and standard deviations from duplicate samples. Figure 5A places the first and last mean X1 shear strengths at about 2.5 and 6.5 kPa in 2022. The separate X2 series in 2023 rose from about 3.3 kPa at 1.3 hours to 6.6 kPa at 8 hours after high water. The figure gives standard deviations and states two readings per point in 2022 and eight in 2023. Methods report four 2022 readings per position and time. Natural sediment from X1 was homogenized for a series of deposited beds. The laboratory sediment had a median grain diameter of 17–29 µm, 69–85% mud and an initial water content of 60%. Five separate samples underwent erosion tests under different exposure histories. The two beds compared at equal elapsed time had either one hour of consolidation followed by 22 hours of air exposure or 23 hours of consolidation under water. The authors used duplicate material for the rheological comparison. Each cumulative erosion curve represents one preparation. At the last common stress step, after about 1,900 seconds of chamber testing, the dashed curve in Figure 9C reaches approximately 0.014 kg/m² for the bed exposed to air and the solid curve approximately 0.128 kg/m² for the continuously submerged bed. The Results text describes greater erosion after drying, reversing the plotted ordering. In Figure 9A, beds consolidated for one hour and then dried for zero or 22 hours reached about 0.48 and 0.014 kg/m², respectively. Filled markers show the 22-hour air exposure and open markers continuous submergence. The diamonds give approximately 290 versus 75 Pa at 45% versus 51% water in the two arms. The filled circle also lies above and to the left of its open counterpart. The legend and caption reverse the two shapes when identifying the erosion-tested samples. The caption gives three readings per point and standard deviations. One intact X1 core remained submerged from field collection until testing. The investigators observed no erosion response to stepped bed shear stress in this chamber test. The intact bed had its own field history and differs from newly homogenized, redeposited material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured Zuidgors sediment field and chamber comparisons, preserving figure and text discrepancies.

- Check field-depth labels, stations, units, within-station replication and date differences.
- Verify the equal-duration erosion curves, water-content markers and separate intact control.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/intertidal_sediment.yaml; Native identity and source attestation | supports | PREGO attests intertidal sediment through five taxon assertions. Van Rees and colleagues studied the Zuidgors tidal flat in the Western Scheldt, Netherlands. Their samples are independent of PREGO and of the 2013 Paulina mudflat material in the existing graph. |
| E2 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.1 and 3.1, Figures 1, 4 and 5 | supports | Three positions on one tidal flat were sampled on 27 June 2022 during drought and 11 May 2023 after a storm, during a falling tide in each campaign. Readings within each station and time describe local variation. Each date represents different weather conditions. |
| E3 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.1 and 3.1.1, Figure 4J–L | supports | In 2023, the upper 5 mm at the highest station, X1, contained roughly 82% water at the first visit and 65% at the last, about 0.8 and 8.4 hours after high water. The middle station X2 stayed near 30%. At X3 the plotted means were approximately 43%, 52% and 38% across three visits. Figure 4 gives means and standard deviations from duplicate samples. |
| E4 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.1 and 3.1.2, Figure 5A–D | supports | Figure 5A places the first and last mean X1 shear strengths at about 2.5 and 6.5 kPa in 2022. The separate X2 series in 2023 rose from about 3.3 kPa at 1.3 hours to 6.6 kPa at 8 hours after high water. The figure gives standard deviations and states two readings per point in 2022 and eight in 2023. Methods report four 2022 readings per position and time. |
| E5 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.2.3 and 3.2.3, Figures 8–9 | supports | Natural sediment from X1 was homogenized for a series of deposited beds. The laboratory sediment had a median grain diameter of 17–29 µm, 69–85% mud and an initial water content of 60%. Five separate samples underwent erosion tests under different exposure histories. |
| E6 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.2.3 and 3.2.3, Figure 9C–D | supports | The two beds compared at equal elapsed time had either one hour of consolidation followed by 22 hours of air exposure or 23 hours of consolidation under water. The authors used duplicate material for the rheological comparison. Each cumulative erosion curve represents one preparation. |
| E7 | https://doi.org/10.3389/fmars.2024.1393262; Section 3.2.3, Figure 9A and 9C | supports | At the last common stress step, after about 1,900 seconds of chamber testing, the dashed curve in Figure 9C reaches approximately 0.014 kg/m² for the bed exposed to air and the solid curve approximately 0.128 kg/m² for the continuously submerged bed. The Results text describes greater erosion after drying, reversing the plotted ordering. In Figure 9A, beds consolidated for one hour and then dried for zero or 22 hours reached about 0.48 and 0.014 kg/m², respectively. |
| E8 | https://doi.org/10.3389/fmars.2024.1393262; Figure 9D and section 3.2.3 | supports | Filled markers show the 22-hour air exposure and open markers continuous submergence. The diamonds give approximately 290 versus 75 Pa at 45% versus 51% water in the two arms. The filled circle also lies above and to the left of its open counterpart. The legend and caption reverse the two shapes when identifying the erosion-tested samples. The caption gives three readings per point and standard deviations. |
| E9 | https://doi.org/10.3389/fmars.2024.1393262; Sections 2.1 and 3.2.3, Figure 8 | supports | One intact X1 core remained submerged from field collection until testing. The investigators observed no erosion response to stepped bed shear stress in this chamber test. The intact bed had its own field history and differs from newly homogenized, redeposited material. |

## Limits And Additional Notes

- Three positions within one flat and two tide windows provide local field comparisons. Position, drainage, precipitation and preceding weather varied with the field measurements.
- The laboratory erosion curves have no between-bed variance estimate. Duplicate preparations and repeated water-content and rheological readings describe local variation. In the separate 48-hour test, the longest air exposure and thinnest bed occurred together.
- The equal-duration result in Figure 9C and the Results sentence give opposite directions for cumulative erosion. Figure 9 also reverses the circle and diamond definitions for erosion testing between legend and caption. The values reported here follow the treatment lines and fill colors.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T083627Z-zuidgors-intertidal-sediment-air-exposure
kind: record
repository: CultureBotAI/HabitatMech
title: Intertidal exposure, water content and erosion of natural Zuidgors mud
started_at: '2026-12-18T08:34:52.897650Z'
finished_at: '2026-12-18T08:36:27.961576Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the field and laboratory contrasts, units
    and series labels against the original figures.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Water content and shear strength changed during tidal exposure at Zuidgors.
  Reconstituted sediment exposed to air for 22 hours showed higher static yield stress
  than continuously submerged material. Figure 9C shows less cumulative erosion in
  the air-exposed bed, although the Results text gives the opposite direction.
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
  - path: data/habitats/terrestrial/intertidal_sediment.yaml
    sha256: 6a20532b5b89a3b4d85ca3b2e819d0d0663d731bfe82316a7c1c17fbcf6fcd59
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal/review.yaml
    sha256: 917b9b732b77575b61c9643b36b4e667bb2b33af049cf1ded4e6e3c2950b4781
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002179
  label: intertidal sediment
  path: data/habitats/terrestrial/intertidal_sediment.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Authoritative study graph
scope:
  description: Assess field tidal exposure and chamber erosion measurements for the
    natural Zuidgors sediment.
  selection: PREGO attests intertidal sediment through five taxon assertions. Van
    Rees and colleagues studied the Zuidgors tidal flat in the Western Scheldt, Netherlands.
    Their samples are independent of PREGO and of the 2013 Paulina mudflat material
    in the existing graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002179
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/intertidal_sediment.yaml
  locator: Native identity and source attestation
  summary: PREGO attests intertidal sediment through five taxon assertions. Van Rees
    and colleagues studied the Zuidgors tidal flat in the Western Scheldt, Netherlands.
    Their samples are independent of PREGO and of the 2013 Paulina mudflat material
    in the existing graph.
  snapshot_sha256: 6a20532b5b89a3b4d85ca3b2e819d0d0663d731bfe82316a7c1c17fbcf6fcd59
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.1 and 3.1, Figures 1, 4 and 5
  summary: Three positions on one tidal flat were sampled on 27 June 2022 during drought
    and 11 May 2023 after a storm, during a falling tide in each campaign. Readings
    within each station and time describe local variation. Each date represents different
    weather conditions.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.1 and 3.1.1, Figure 4J–L
  summary: In 2023, the upper 5 mm at the highest station, X1, contained roughly 82%
    water at the first visit and 65% at the last, about 0.8 and 8.4 hours after high
    water. The middle station X2 stayed near 30%. At X3 the plotted means were approximately
    43%, 52% and 38% across three visits. Figure 4 gives means and standard deviations
    from duplicate samples.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.1 and 3.1.2, Figure 5A–D
  summary: Figure 5A places the first and last mean X1 shear strengths at about 2.5
    and 6.5 kPa in 2022. The separate X2 series in 2023 rose from about 3.3 kPa at
    1.3 hours to 6.6 kPa at 8 hours after high water. The figure gives standard deviations
    and states two readings per point in 2022 and eight in 2023. Methods report four
    2022 readings per position and time.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.2.3 and 3.2.3, Figures 8–9
  summary: Natural sediment from X1 was homogenized for a series of deposited beds.
    The laboratory sediment had a median grain diameter of 17–29 µm, 69–85% mud and
    an initial water content of 60%. Five separate samples underwent erosion tests
    under different exposure histories.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.2.3 and 3.2.3, Figure 9C–D
  summary: The two beds compared at equal elapsed time had either one hour of consolidation
    followed by 22 hours of air exposure or 23 hours of consolidation under water.
    The authors used duplicate material for the rheological comparison. Each cumulative
    erosion curve represents one preparation.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Section 3.2.3, Figure 9A and 9C
  summary: At the last common stress step, after about 1,900 seconds of chamber testing,
    the dashed curve in Figure 9C reaches approximately 0.014 kg/m² for the bed exposed
    to air and the solid curve approximately 0.128 kg/m² for the continuously submerged
    bed. The Results text describes greater erosion after drying, reversing the plotted
    ordering. In Figure 9A, beds consolidated for one hour and then dried for zero
    or 22 hours reached about 0.48 and 0.014 kg/m², respectively.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Figure 9D and section 3.2.3
  summary: Filled markers show the 22-hour air exposure and open markers continuous
    submergence. The diamonds give approximately 290 versus 75 Pa at 45% versus 51%
    water in the two arms. The filled circle also lies above and to the left of its
    open counterpart. The legend and caption reverse the two shapes when identifying
    the erosion-tested samples. The caption gives three readings per point and standard
    deviations.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2024.1393262
  locator: Sections 2.1 and 3.2.3, Figure 8
  summary: One intact X1 core remained submerged from field collection until testing.
    The investigators observed no erosion response to stepped bed shear stress in
    this chamber test. The intact bed had its own field history and differs from newly
    homogenized, redeposited material.
  snapshot_sha256: 3c33a2ac422f0d1541b29a1208d25530e2af09068ce742fd930a1c1d481825f4
  accessed_at: '2026-12-18T08:36:27.961576Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/intertidal_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zuidgors-intertidal-sediment-air-exposure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zuidgors-intertidal-sediment-air-exposure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zuidgors-intertidal-sediment-air-exposure/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Intertidal exposure, water content and erosion of natural Zuidgors mud
  outcome: supported
  summary: Three positions on one tidal flat were sampled on 27 June 2022 during drought
    and 11 May 2023 after a storm, during a falling tide in each campaign. Readings
    within each station and time describe local variation. Each date represents different
    weather conditions. In 2023, the upper 5 mm at the highest station, X1, contained
    roughly 82% water at the first visit and 65% at the last, about 0.8 and 8.4 hours
    after high water. The middle station X2 stayed near 30%. At X3 the plotted means
    were approximately 43%, 52% and 38% across three visits. Figure 4 gives means
    and standard deviations from duplicate samples. Figure 5A places the first and
    last mean X1 shear strengths at about 2.5 and 6.5 kPa in 2022. The separate X2
    series in 2023 rose from about 3.3 kPa at 1.3 hours to 6.6 kPa at 8 hours after
    high water. The figure gives standard deviations and states two readings per point
    in 2022 and eight in 2023. Methods report four 2022 readings per position and
    time. Natural sediment from X1 was homogenized for a series of deposited beds.
    The laboratory sediment had a median grain diameter of 17–29 µm, 69–85% mud and
    an initial water content of 60%. Five separate samples underwent erosion tests
    under different exposure histories. The two beds compared at equal elapsed time
    had either one hour of consolidation followed by 22 hours of air exposure or 23
    hours of consolidation under water. The authors used duplicate material for the
    rheological comparison. Each cumulative erosion curve represents one preparation.
    At the last common stress step, after about 1,900 seconds of chamber testing,
    the dashed curve in Figure 9C reaches approximately 0.014 kg/m² for the bed exposed
    to air and the solid curve approximately 0.128 kg/m² for the continuously submerged
    bed. The Results text describes greater erosion after drying, reversing the plotted
    ordering. In Figure 9A, beds consolidated for one hour and then dried for zero
    or 22 hours reached about 0.48 and 0.014 kg/m², respectively. Filled markers show
    the 22-hour air exposure and open markers continuous submergence. The diamonds
    give approximately 290 versus 75 Pa at 45% versus 51% water in the two arms. The
    filled circle also lies above and to the left of its open counterpart. The legend
    and caption reverse the two shapes when identifying the erosion-tested samples.
    The caption gives three readings per point and standard deviations. One intact
    X1 core remained submerged from field collection until testing. The investigators
    observed no erosion response to stepped bed shear stress in this chamber test.
    The intact bed had its own field history and differs from newly homogenized, redeposited
    material.
  target_ids:
  - ENVO:00002179
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
findings:
- finding_id: F1
  issue_key: zuidgors-intertidal-sediment-air-exposure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Intertidal sediment lacks the field and chamber measurements of drying and
    erosion at Zuidgors
  description: Three positions on one tidal flat were sampled on 27 June 2022 during
    drought and 11 May 2023 after a storm, during a falling tide in each campaign.
    Readings within each station and time describe local variation. Each date represents
    different weather conditions. In 2023, the upper 5 mm at the highest station,
    X1, contained roughly 82% water at the first visit and 65% at the last, about
    0.8 and 8.4 hours after high water. The middle station X2 stayed near 30%. At
    X3 the plotted means were approximately 43%, 52% and 38% across three visits.
    Figure 4 gives means and standard deviations from duplicate samples. Figure 5A
    places the first and last mean X1 shear strengths at about 2.5 and 6.5 kPa in
    2022. The separate X2 series in 2023 rose from about 3.3 kPa at 1.3 hours to 6.6
    kPa at 8 hours after high water. The figure gives standard deviations and states
    two readings per point in 2022 and eight in 2023. Methods report four 2022 readings
    per position and time. Natural sediment from X1 was homogenized for a series of
    deposited beds. The laboratory sediment had a median grain diameter of 17–29 µm,
    69–85% mud and an initial water content of 60%. Five separate samples underwent
    erosion tests under different exposure histories. The two beds compared at equal
    elapsed time had either one hour of consolidation followed by 22 hours of air
    exposure or 23 hours of consolidation under water. The authors used duplicate
    material for the rheological comparison. Each cumulative erosion curve represents
    one preparation. At the last common stress step, after about 1,900 seconds of
    chamber testing, the dashed curve in Figure 9C reaches approximately 0.014 kg/m²
    for the bed exposed to air and the solid curve approximately 0.128 kg/m² for the
    continuously submerged bed. The Results text describes greater erosion after drying,
    reversing the plotted ordering. In Figure 9A, beds consolidated for one hour and
    then dried for zero or 22 hours reached about 0.48 and 0.014 kg/m², respectively.
    Filled markers show the 22-hour air exposure and open markers continuous submergence.
    The diamonds give approximately 290 versus 75 Pa at 45% versus 51% water in the
    two arms. The filled circle also lies above and to the left of its open counterpart.
    The legend and caption reverse the two shapes when identifying the erosion-tested
    samples. The caption gives three readings per point and standard deviations. One
    intact X1 core remained submerged from field collection until testing. The investigators
    observed no erosion response to stepped bed shear stress in this chamber test.
    The intact bed had its own field history and differs from newly homogenized, redeposited
    material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  target_ids:
  - ENVO:00002179
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured Zuidgors sediment field and chamber comparisons, preserving
    figure and text discrepancies.
  finding_ids:
  - F1
  acceptance_checks:
  - Check field-depth labels, stations, units, within-station replication and date
    differences.
  - Verify the equal-duration erosion curves, water-content markers and separate intact
    control.
  target_ids:
  - ENVO:00002179
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Authoritative study graph
limitations:
- Three positions within one flat and two tide windows provide local field comparisons.
  Position, drainage, precipitation and preceding weather varied with the field measurements.
- The laboratory erosion curves have no between-bed variance estimate. Duplicate preparations
  and repeated water-content and rheological readings describe local variation. In
  the separate 48-hour test, the longest air exposure and thinnest bed occurred together.
- The equal-duration result in Figure 9C and the Results sentence give opposite directions
  for cumulative erosion. Figure 9 also reverses the circle and diamond definitions
  for erosion testing between legend and caption. The values reported here follow
  the treatment lines and fill colors.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal
  relationship: follows_up
```
