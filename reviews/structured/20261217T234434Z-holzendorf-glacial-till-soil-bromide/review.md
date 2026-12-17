# Review the Holzendorf glacial till soil tracer experiment

- Review: 20261217T234434Z-holzendorf-glacial-till-soil-bromide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:36:24.124896Z
- Finished UTC: 2026-12-17T23:44:34.204739Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bromide appeared in deep Regosol porewater downslope from the tracer application, then fell below its historical background. In the Luvisol, bromide was recovered in soil below the trench while most downslope water samples remained near background.

## Scope And Provenance

Occurrence of bromide in porewater and soil after field application below the plough layer.

Selection: At Holzendorf, northern Brandenburg, the investigators placed bromide beneath the plough layer of an arable Regosol and Luvisol formed on glacial till. The two profiles occupy separate slopes in the same field. Table 1 puts the Regosol Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm. The till-derived field soils are the habitat under study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0d0e5ac265c3f64d91ad2f0f6bb12adcf111445d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2629126433 | data/habitats/terrestrial/glacial_till.yaml | generated | glacial till soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |

## Scientific And Domain Assessments

### Bromide transport through two arable glacial till soil profiles at Holzendorf

evidence: supported. Targets: habitatmech:GOLD.2629126433.

At Holzendorf, northern Brandenburg, the investigators placed bromide beneath the plough layer of an arable Regosol and Luvisol formed on glacial till. The two profiles occupy separate slopes in the same field. Table 1 puts the Regosol Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm. The till-derived field soils are the habitat under study. On 8–9 October 2019 one 10-m trench per soil received tracer at 25–30 cm depth. The plots received natural precipitation. Investigators sampled porewater at 40 and 160 cm about every two weeks when water was available. East and west positions in the Regosol and individual sampling dates are observations within the single treated plot. The historical porewater background was about 0.1 ppm in 2010–2013. Ion chromatography had a 0.05 ppm detection limit. At 160 cm in the Regosol the authors first recorded elevated bromide on 31 March 2021, about 3 m downslope from the trench. Results give 58–70 ppm at the western position and 68–73 ppm at the eastern one. Porewater was unavailable at the eastern position after 14 April. At the western position bromide remained elevated on 27 April and had fallen below background by 12 May. Shallow soil water was often unavailable. Figure 8 identifies a sand lens near the eastern detection. Luvisol water stayed mostly below the 0.1 ppm historical background. The investigators reported a small rise above background at 160 cm in spring 2021. Figure 5 marks Luvisol observations around 0.07–0.12 ppm in 2020 and roughly 0.07–0.20 ppm at the subsequent visits. The soil profiles sampled on 29 March 2021 showed elevated extractable bromide below about 60 cm beneath the trench. At the left-hand section in the 90–100 cm increment, Figure 6 shows about 2.9 mg Br⁻/kg dry soil versus approximately 0.4 in the separate background profile. Figure 6 compares 10-cm dry-soil increments at three cross-trench sections. At each location and depth two cores were composited. Each soil had one background profile over 20 m away with two or three samples per horizon. The source reports poor reliability below 1 mg Br⁻/kg soil for the electrode measurements. These concentrations characterize the sampled water or extractable bromide per kg dry soil. The observed tracer at depth and downslope establishes redistribution after application, while the exact pathway and transport speed were inferred from the spatial separation and elapsed time. The two treatments provide one field example per soil and no replicated test of soil type.

## Findings

### F1: Traced till-derived soils show different field distributions of bromide

minor / open / confirmed; issue key: holzendorf-glacial-till-soil-bromide.

Bromide appeared in deep Regosol porewater downslope from the tracer application, then fell below its historical background. In the Luvisol, bromide was recovered in soil below the trench while most downslope water samples remained near background.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured Regosol porewater series and the separate Luvisol porewater and soil profile measurements.

- Keep the existing three study graphs and the reviewed soil definition.
- Check the two depths, dates, sampling units and matrix-specific concentration units with the original.
- Distinguish observed tracer recovery from the reconstructed transport pathway and calculated travel speed.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.2629126433; Habitat definition, exact GOLD path and three earlier studies. | supports | At Holzendorf, northern Brandenburg, the investigators placed bromide beneath the plough layer of an arable Regosol and Luvisol formed on glacial till. The two profiles occupy separate slopes in the same field. Table 1 puts the Regosol Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm. The till-derived field soils are the habitat under study. |
| E2 | DOI:10.3390/w15061248; Methods §§2.1–2.3 and Table 1. | supports | On 8–9 October 2019 one 10-m trench per soil received tracer at 25–30 cm depth. The plots received natural precipitation. Investigators sampled porewater at 40 and 160 cm about every two weeks when water was available. East and west positions in the Regosol and individual sampling dates are observations within the single treated plot. The historical porewater background was about 0.1 ppm in 2010–2013. Ion chromatography had a 0.05 ppm detection limit. |
| E3 | DOI:10.3390/w15061248; Results §3.3, Figures 3 and 5, eastern and western Regosol water positions and Luvisol. | supports | At 160 cm in the Regosol the authors first recorded elevated bromide on 31 March 2021, about 3 m downslope from the trench. Results give 58–70 ppm at the western position and 68–73 ppm at the eastern one. Porewater was unavailable at the eastern position after 14 April. At the western position bromide remained elevated on 27 April and had fallen below background by 12 May. Shallow soil water was often unavailable. Figure 8 identifies a sand lens near the eastern detection. |
| E4 | DOI:10.3390/w15061248; Methods §2.3, Results §§3.2–3.5 and Figure 6. | supports | Luvisol water stayed mostly below the 0.1 ppm historical background. The investigators reported a small rise above background at 160 cm in spring 2021. Figure 5 marks Luvisol observations around 0.07–0.12 ppm in 2020 and roughly 0.07–0.20 ppm at the subsequent visits. The soil profiles sampled on 29 March 2021 showed elevated extractable bromide below about 60 cm beneath the trench. At the left-hand section in the 90–100 cm increment, Figure 6 shows about 2.9 mg Br⁻/kg dry soil versus approximately 0.4 in the separate background profile. Figure 6 compares 10-cm dry-soil increments at three cross-trench sections. At each location and depth two cores were composited. Each soil had one background profile over 20 m away with two or three samples per horizon. The source reports poor reliability below 1 mg Br⁻/kg soil for the electrode measurements. These concentrations characterize the sampled water or extractable bromide per kg dry soil. The observed tracer at depth and downslope establishes redistribution after application, while the exact pathway and transport speed were inferred from the spatial separation and elapsed time. The two treatments provide one field example per soil and no replicated test of soil type. |

## Limits And Additional Notes

- These concentrations characterize the sampled water or extractable bromide per kg dry soil. The observed tracer at depth and downslope establishes redistribution after application, while the exact pathway and transport speed were inferred from the spatial separation and elapsed time. The two treatments provide one field example per soil and no replicated test of soil type.
- On 8–9 October 2019 one 10-m trench per soil received tracer at 25–30 cm depth. The plots received natural precipitation. Investigators sampled porewater at 40 and 160 cm about every two weeks when water was available. East and west positions in the Regosol and individual sampling dates are observations within the single treated plot. The historical porewater background was about 0.1 ppm in 2010–2013. Ion chromatography had a 0.05 ppm detection limit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T234434Z-holzendorf-glacial-till-soil-bromide
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Holzendorf glacial till soil tracer experiment
started_at: '2026-12-17T23:36:24.124896Z'
finished_at: '2026-12-17T23:44:34.204739Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the soil owner and previous three studies against
    the frozen inputs, read Table 1 and the monitoring methods, and compared the two
    porewater records and sampled soil profiles with an independent read of the original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bromide appeared in deep Regosol porewater downslope from the tracer application,
  then fell below its historical background. In the Luvisol, bromide was recovered
  in soil below the trench while most downslope water samples remained near background.
source:
  git_revision: 0d0e5ac265c3f64d91ad2f0f6bb12adcf111445d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/glacial_till.yaml
    sha256: 107ded5e835a21c1300007eaa03e87077c958abe1c81fb6e59a1c213df458f00
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/glacial_till.yaml
    sha256: 86700a533a0a727c002b3a03337fd377de044c56c1cb4cca35e27ee23d6746ed
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T035744Z-syv-creek-glacial-till-preferential-flow/review.yaml
    sha256: 5212ae5c009e7cababbdf6f3d62a28740ad6ed42dbce8a30f41fff11d7588c11
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.2629126433
  label: glacial till soil
  path: data/habitats/terrestrial/glacial_till.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
scope:
  description: Occurrence of bromide in porewater and soil after field application
    below the plough layer.
  selection: At Holzendorf, northern Brandenburg, the investigators placed bromide
    beneath the plough layer of an arable Regosol and Luvisol formed on glacial till.
    The two profiles occupy separate slopes in the same field. Table 1 puts the Regosol
    Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm.
    The till-derived field soils are the habitat under study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2629126433
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.2629126433
  locator: Habitat definition, exact GOLD path and three earlier studies.
  summary: At Holzendorf, northern Brandenburg, the investigators placed bromide beneath
    the plough layer of an arable Regosol and Luvisol formed on glacial till. The
    two profiles occupy separate slopes in the same field. Table 1 puts the Regosol
    Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm.
    The till-derived field soils are the habitat under study.
  snapshot_sha256: 86700a533a0a727c002b3a03337fd377de044c56c1cb4cca35e27ee23d6746ed
  accessed_at: '2026-12-17T23:44:34.204739Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/w15061248
  locator: Methods §§2.1–2.3 and Table 1.
  summary: On 8–9 October 2019 one 10-m trench per soil received tracer at 25–30 cm
    depth. The plots received natural precipitation. Investigators sampled porewater
    at 40 and 160 cm about every two weeks when water was available. East and west
    positions in the Regosol and individual sampling dates are observations within
    the single treated plot. The historical porewater background was about 0.1 ppm
    in 2010–2013. Ion chromatography had a 0.05 ppm detection limit.
  snapshot_sha256: 2e2290d213269de290cc3245255667119c0aa24ddb207c8a247618090f47f561
  accessed_at: '2026-12-17T23:44:34.204739Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/w15061248
  locator: Results §3.3, Figures 3 and 5, eastern and western Regosol water positions
    and Luvisol.
  summary: At 160 cm in the Regosol the authors first recorded elevated bromide on
    31 March 2021, about 3 m downslope from the trench. Results give 58–70 ppm at
    the western position and 68–73 ppm at the eastern one. Porewater was unavailable
    at the eastern position after 14 April. At the western position bromide remained
    elevated on 27 April and had fallen below background by 12 May. Shallow soil water
    was often unavailable. Figure 8 identifies a sand lens near the eastern detection.
  snapshot_sha256: 496aad45cb9dc477ae566eed226f2db74eea2bdf534fdaafd392afdcdc17cccd
  accessed_at: '2026-12-17T23:44:34.204739Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3390/w15061248
  locator: Methods §2.3, Results §§3.2–3.5 and Figure 6.
  summary: Luvisol water stayed mostly below the 0.1 ppm historical background. The
    investigators reported a small rise above background at 160 cm in spring 2021.
    Figure 5 marks Luvisol observations around 0.07–0.12 ppm in 2020 and roughly 0.07–0.20
    ppm at the subsequent visits. The soil profiles sampled on 29 March 2021 showed
    elevated extractable bromide below about 60 cm beneath the trench. At the left-hand
    section in the 90–100 cm increment, Figure 6 shows about 2.9 mg Br⁻/kg dry soil
    versus approximately 0.4 in the separate background profile. Figure 6 compares
    10-cm dry-soil increments at three cross-trench sections. At each location and
    depth two cores were composited. Each soil had one background profile over 20
    m away with two or three samples per horizon. The source reports poor reliability
    below 1 mg Br⁻/kg soil for the electrode measurements. These concentrations characterize
    the sampled water or extractable bromide per kg dry soil. The observed tracer
    at depth and downslope establishes redistribution after application, while the
    exact pathway and transport speed were inferred from the spatial separation and
    elapsed time. The two treatments provide one field example per soil and no replicated
    test of soil type.
  snapshot_sha256: e79fad0e01dc921210ddb8b02c92ad64b64a1644b05398746885a84b0adfda06
  accessed_at: '2026-12-17T23:44:34.204739Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacial_till.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holzendorf-glacial-till-soil-bromide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holzendorf-glacial-till-soil-bromide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holzendorf-glacial-till-soil-bromide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bromide transport through two arable glacial till soil profiles at Holzendorf
  outcome: supported
  summary: At Holzendorf, northern Brandenburg, the investigators placed bromide beneath
    the plough layer of an arable Regosol and Luvisol formed on glacial till. The
    two profiles occupy separate slopes in the same field. Table 1 puts the Regosol
    Bgk2 horizon at 85–190 cm, and the Luvisol Btg and CBkg at 31–70 and 70–105 cm.
    The till-derived field soils are the habitat under study. On 8–9 October 2019
    one 10-m trench per soil received tracer at 25–30 cm depth. The plots received
    natural precipitation. Investigators sampled porewater at 40 and 160 cm about
    every two weeks when water was available. East and west positions in the Regosol
    and individual sampling dates are observations within the single treated plot.
    The historical porewater background was about 0.1 ppm in 2010–2013. Ion chromatography
    had a 0.05 ppm detection limit. At 160 cm in the Regosol the authors first recorded
    elevated bromide on 31 March 2021, about 3 m downslope from the trench. Results
    give 58–70 ppm at the western position and 68–73 ppm at the eastern one. Porewater
    was unavailable at the eastern position after 14 April. At the western position
    bromide remained elevated on 27 April and had fallen below background by 12 May.
    Shallow soil water was often unavailable. Figure 8 identifies a sand lens near
    the eastern detection. Luvisol water stayed mostly below the 0.1 ppm historical
    background. The investigators reported a small rise above background at 160 cm
    in spring 2021. Figure 5 marks Luvisol observations around 0.07–0.12 ppm in 2020
    and roughly 0.07–0.20 ppm at the subsequent visits. The soil profiles sampled
    on 29 March 2021 showed elevated extractable bromide below about 60 cm beneath
    the trench. At the left-hand section in the 90–100 cm increment, Figure 6 shows
    about 2.9 mg Br⁻/kg dry soil versus approximately 0.4 in the separate background
    profile. Figure 6 compares 10-cm dry-soil increments at three cross-trench sections.
    At each location and depth two cores were composited. Each soil had one background
    profile over 20 m away with two or three samples per horizon. The source reports
    poor reliability below 1 mg Br⁻/kg soil for the electrode measurements. These
    concentrations characterize the sampled water or extractable bromide per kg dry
    soil. The observed tracer at depth and downslope establishes redistribution after
    application, while the exact pathway and transport speed were inferred from the
    spatial separation and elapsed time. The two treatments provide one field example
    per soil and no replicated test of soil type.
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: holzendorf-glacial-till-soil-bromide
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Traced till-derived soils show different field distributions of bromide
  description: Bromide appeared in deep Regosol porewater downslope from the tracer
    application, then fell below its historical background. In the Luvisol, bromide
    was recovered in soil below the trench while most downslope water samples remained
    near background.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured Regosol porewater series and the separate Luvisol
    porewater and soil profile measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the existing three study graphs and the reviewed soil definition.
  - Check the two depths, dates, sampling units and matrix-specific concentration
    units with the original.
  - Distinguish observed tracer recovery from the reconstructed transport pathway
    and calculated travel speed.
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
limitations:
- These concentrations characterize the sampled water or extractable bromide per kg
  dry soil. The observed tracer at depth and downslope establishes redistribution
  after application, while the exact pathway and transport speed were inferred from
  the spatial separation and elapsed time. The two treatments provide one field example
  per soil and no replicated test of soil type.
- On 8–9 October 2019 one 10-m trench per soil received tracer at 25–30 cm depth.
  The plots received natural precipitation. Investigators sampled porewater at 40
  and 160 cm about every two weeks when water was available. East and west positions
  in the Regosol and individual sampling dates are observations within the single
  treated plot. The historical porewater background was about 0.1 ppm in 2010–2013.
  Ion chromatography had a 0.05 ppm detection limit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T035744Z-syv-creek-glacial-till-preferential-flow
  relationship: follows_up
```
