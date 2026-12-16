# Summer inundation and shallow porewater chemistry in Dutch rich-fen peat soil

- Review: 20261216T133413Z-kiersche-wiede-fen-peat-inundation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:28:50.250769Z
- Finished UTC: 2026-12-16T13:34:13.460560Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Summer inundation at Kiersche Wiede was followed by higher calcium and alkalinity in shallow rich-fen peat porewater in both monitored summers.

## Scope And Provenance

The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil. At Kiersche Wiede the researchers raised surface water levels by 15 cm for 14 days in July–August in 2013 and again in 2014. Five recurring Scor plots within this single treatment area contributed porewater measurements two days before and two days after each intervention. Five corresponding rich-fen plots at Veldweg were monitored without a water-level intervention. The experiment also included different vegetation zones and winter treatments.

Selection: The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b88fe830ef09c0630f631f8882a96e2af714498a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7aa9e7da9a | data/habitats/terrestrial/fen_peat_soil.yaml | generated | fen peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |

## Scientific And Domain Assessments

### Field changes in calcium concentration and alkalinity within the upper peat

evidence: supported. Targets: habitatmech:GOLD.7aa9e7da9a.

In the Kiersche Wiede Scor peat, mean dissolved calcium in the upper 10 cm rose from about 360 to 460 µmol/L in summer 2013 and from about 400 to 550 µmol/L in summer 2014 (Figure 2A, before and after, respectively). The authors measured calcium by ICP on acidified porewater samples. These rounded values are read from the plotted means. In the same Scor peat, mean titrated porewater alkalinity rose from about 0.6 to 1.2 mmol/L in summer 2013 and from about 0.3 to 1.0 mmol/L in summer 2014 (Figure 2B). Table 4 reports a summer mean alkalinity-to-chloride ratio of 0.8 before and 1.8 after inundation. The figure and ratio describe different quantities. The five plots within each vegetation zone are subsamples of a single manipulated fen area and a single reference fen. The same plots were revisited each year. Each figure shows the concentration in porewater before and after; the middle box for treated plots is the chemistry of the overlying inundation water. Calcium and alkalinity increase in the two rich-fen vegetation zones, with no corresponding change reported at the reference fen. The article does not report a test for either individual Scor-year contrast. Surface-water infiltration and internal production of alkalinity were interpreted; their relative contributions were not measured.

## Findings

### F1: Fen peat soil lacks a field measurement of shallow porewater chemistry following summer inundation

minor / open / confirmed; issue key: kiersche-wiede-fen-peat-inundation.

Summer inundation at Kiersche Wiede was followed by higher calcium and alkalinity in shallow rich-fen peat porewater in both monitored summers. The maintained Ontario carbon-incubation graph and the Québec comparative peat-subsidence graph remain independent. Their original scientific reviews and source qualifiers stand. The previous multi-soil experimental-gap finding is resolved and the Québec study’s native completeness finding is open on the pinned source.

## Recommended Actions And Acceptance Checks

### ACT1

Add observed changes in shallow fen peat porewater calcium and alkalinity after summer inundation at Kiersche Wiede.

- Preserve the Ontario and Québec graphs, complete prior history, source records and habitat identity.
- Check Figure 2A–B and Table 4 separately, including the five recurring plots and both summer comparisons in one manipulated area.
- Confirm three field-supported edges and a native forced canary with exact output.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen_peat_soil.yaml; Owned fen peat material, earlier studies | supports | The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil. The maintained Ontario carbon-incubation graph and the Québec comparative peat-subsidence graph remain independent. Their original scientific reviews and source qualifiers stand. The previous multi-soil experimental-gap finding is resolved and the Québec study’s native completeness finding is open on the pinned source. |
| E2 | GOLD ecosystem:5804; Native fen peat path and authoritative curation | supports | The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil. |
| E3 | reviews/structured/20261215T230320Z-quebec-fen-peat-lawn-subsidence/review.yaml; Québec field subsidence assessment | supports | The maintained Ontario carbon-incubation graph and the Québec comparative peat-subsidence graph remain independent. Their original scientific reviews and source qualifiers stand. The previous multi-soil experimental-gap finding is resolved and the Québec study’s native completeness finding is open on the pinned source. |
| E4 | https://doi.org/10.1371/journal.pone.0144006; Methods (Field site and experimental setup, Sampling and analyses); Figure 2 | supports | At Kiersche Wiede the researchers raised surface water levels by 15 cm for 14 days in July–August in 2013 and again in 2014. Five recurring Scor plots within this single treatment area contributed porewater measurements two days before and two days after each intervention. Five corresponding rich-fen plots at Veldweg were monitored without a water-level intervention. The experiment also included different vegetation zones and winter treatments. The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil. |
| E5 | https://doi.org/10.1371/journal.pone.0144006; Figure 2A–B, pp. 9–10, upper Scor panels; Results; Table 4, p. 12 | supports | In the Kiersche Wiede Scor peat, mean dissolved calcium in the upper 10 cm rose from about 360 to 460 µmol/L in summer 2013 and from about 400 to 550 µmol/L in summer 2014 (Figure 2A, before and after, respectively). The authors measured calcium by ICP on acidified porewater samples. These rounded values are read from the plotted means. In the same Scor peat, mean titrated porewater alkalinity rose from about 0.6 to 1.2 mmol/L in summer 2013 and from about 0.3 to 1.0 mmol/L in summer 2014 (Figure 2B). Table 4 reports a summer mean alkalinity-to-chloride ratio of 0.8 before and 1.8 after inundation. The figure and ratio describe different quantities. The five plots within each vegetation zone are subsamples of a single manipulated fen area and a single reference fen. The same plots were revisited each year. Each figure shows the concentration in porewater before and after; the middle box for treated plots is the chemistry of the overlying inundation water. Calcium and alkalinity increase in the two rich-fen vegetation zones, with no corresponding change reported at the reference fen. The article does not report a test for either individual Scor-year contrast. Surface-water infiltration and internal production of alkalinity were interpreted; their relative contributions were not measured. |

## Limits And Additional Notes

- The five plots within each vegetation zone are subsamples of a single manipulated fen area and a single reference fen. The same plots were revisited each year. Each figure shows the concentration in porewater before and after; the middle box for treated plots is the chemistry of the overlying inundation water. Calcium and alkalinity increase in the two rich-fen vegetation zones, with no corresponding change reported at the reference fen. The article does not report a test for either individual Scor-year contrast. Surface-water infiltration and internal production of alkalinity were interpreted; their relative contributions were not measured.
- The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus and are called Scor in the paper. The experiment supplies an independent example of fen peat soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T133413Z-kiersche-wiede-fen-peat-inundation
kind: record
repository: CultureBotAI/HabitatMech
title: Summer inundation and shallow porewater chemistry in Dutch rich-fen peat soil
started_at: '2026-12-16T13:28:50.250769Z'
finished_at: '2026-12-16T13:34:13.460560Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native material, earlier graphs and finding heads,
    the original Methods and Figure 2, and the seasonal averages in Table 4. A second
    reader independently checked the sampled compartments, field design and the two
    Scor series.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Summer inundation at Kiersche Wiede was followed by higher calcium and alkalinity
  in shallow rich-fen peat porewater in both monitored summers.
source:
  git_revision: b88fe830ef09c0630f631f8882a96e2af714498a
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/fen_peat_soil.yaml
    sha256: 25e50ad41e0f7b349c2234ff81ac2aa4c8de2bd92b88f6cfb50631f4afc6eb88
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261215T230320Z-quebec-fen-peat-lawn-subsidence/review.yaml
    sha256: 9c11388d8dbeba2ae9ed367b9ea610bd10b73e1ea78268b8c702b64ebee58194
    role: context
targets:
- target_id: habitatmech:GOLD.7aa9e7da9a
  label: fen peat soil
  path: data/habitats/terrestrial/fen_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues
    sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden,
    the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis
    vernicosus and are called Scor in the paper. The experiment supplies an independent
    example of fen peat soil. At Kiersche Wiede the researchers raised surface water
    levels by 15 cm for 14 days in July–August in 2013 and again in 2014. Five recurring
    Scor plots within this single treatment area contributed porewater measurements
    two days before and two days after each intervention. Five corresponding rich-fen
    plots at Veldweg were monitored without a water-level intervention. The experiment
    also included different vegetation zones and winter treatments.
  selection: The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues
    sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden,
    the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis
    vernicosus and are called Scor in the paper. The experiment supplies an independent
    example of fen peat soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7aa9e7da9a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen_peat_soil.yaml
  locator: Owned fen peat material, earlier studies
  summary: The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues
    sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden,
    the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis
    vernicosus and are called Scor in the paper. The experiment supplies an independent
    example of fen peat soil. The maintained Ontario carbon-incubation graph and the
    Québec comparative peat-subsidence graph remain independent. Their original scientific
    reviews and source qualifiers stand. The previous multi-soil experimental-gap
    finding is resolved and the Québec study’s native completeness finding is open
    on the pinned source.
  snapshot_sha256: 25e50ad41e0f7b349c2234ff81ac2aa4c8de2bd92b88f6cfb50631f4afc6eb88
  accessed_at: '2026-12-16T13:34:13.460560Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD ecosystem:5804
  locator: Native fen peat path and authoritative curation
  summary: The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues
    sampled porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden,
    the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis
    vernicosus and are called Scor in the paper. The experiment supplies an independent
    example of fen peat soil.
  snapshot_sha256: fa9669fbe7146a71d6145466852ab2d2c4768f806a0a084f414e441ca5cf4268
  accessed_at: '2026-12-16T13:34:13.460560Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261215T230320Z-quebec-fen-peat-lawn-subsidence/review.yaml
  locator: Québec field subsidence assessment
  summary: The maintained Ontario carbon-incubation graph and the Québec comparative
    peat-subsidence graph remain independent. Their original scientific reviews and
    source qualifiers stand. The previous multi-soil experimental-gap finding is resolved
    and the Québec study’s native completeness finding is open on the pinned source.
  snapshot_sha256: 9c11388d8dbeba2ae9ed367b9ea610bd10b73e1ea78268b8c702b64ebee58194
  accessed_at: '2026-12-16T13:34:13.460560Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0144006
  locator: Methods (Field site and experimental setup, Sampling and analyses); Figure
    2
  summary: At Kiersche Wiede the researchers raised surface water levels by 15 cm
    for 14 days in July–August in 2013 and again in 2014. Five recurring Scor plots
    within this single treatment area contributed porewater measurements two days
    before and two days after each intervention. Five corresponding rich-fen plots
    at Veldweg were monitored without a water-level intervention. The experiment also
    included different vegetation zones and winter treatments. The GOLD habitat is
    peat soil in a minerotrophic fen. Mettrop and colleagues sampled porewater from
    the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden, the Netherlands.
    The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis vernicosus
    and are called Scor in the paper. The experiment supplies an independent example
    of fen peat soil.
  snapshot_sha256: b0b18f9da7a8d53d3dc196880e2938ff64a99a1eb84318ac4e5e78bacef36a0f
  accessed_at: '2026-12-16T13:34:13.460560Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0144006
  locator: Figure 2A–B, pp. 9–10, upper Scor panels; Results; Table 4, p. 12
  summary: In the Kiersche Wiede Scor peat, mean dissolved calcium in the upper 10
    cm rose from about 360 to 460 µmol/L in summer 2013 and from about 400 to 550
    µmol/L in summer 2014 (Figure 2A, before and after, respectively). The authors
    measured calcium by ICP on acidified porewater samples. These rounded values are
    read from the plotted means. In the same Scor peat, mean titrated porewater alkalinity
    rose from about 0.6 to 1.2 mmol/L in summer 2013 and from about 0.3 to 1.0 mmol/L
    in summer 2014 (Figure 2B). Table 4 reports a summer mean alkalinity-to-chloride
    ratio of 0.8 before and 1.8 after inundation. The figure and ratio describe different
    quantities. The five plots within each vegetation zone are subsamples of a single
    manipulated fen area and a single reference fen. The same plots were revisited
    each year. Each figure shows the concentration in porewater before and after;
    the middle box for treated plots is the chemistry of the overlying inundation
    water. Calcium and alkalinity increase in the two rich-fen vegetation zones, with
    no corresponding change reported at the reference fen. The article does not report
    a test for either individual Scor-year contrast. Surface-water infiltration and
    internal production of alkalinity were interpreted; their relative contributions
    were not measured.
  snapshot_sha256: b0b18f9da7a8d53d3dc196880e2938ff64a99a1eb84318ac4e5e78bacef36a0f
  accessed_at: '2026-12-16T13:34:13.460560Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/fen_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kiersche-wiede-fen-peat-inundation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kiersche-wiede-fen-peat-inundation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kiersche-wiede-fen-peat-inundation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field changes in calcium concentration and alkalinity within the upper peat
  outcome: supported
  summary: In the Kiersche Wiede Scor peat, mean dissolved calcium in the upper 10
    cm rose from about 360 to 460 µmol/L in summer 2013 and from about 400 to 550
    µmol/L in summer 2014 (Figure 2A, before and after, respectively). The authors
    measured calcium by ICP on acidified porewater samples. These rounded values are
    read from the plotted means. In the same Scor peat, mean titrated porewater alkalinity
    rose from about 0.6 to 1.2 mmol/L in summer 2013 and from about 0.3 to 1.0 mmol/L
    in summer 2014 (Figure 2B). Table 4 reports a summer mean alkalinity-to-chloride
    ratio of 0.8 before and 1.8 after inundation. The figure and ratio describe different
    quantities. The five plots within each vegetation zone are subsamples of a single
    manipulated fen area and a single reference fen. The same plots were revisited
    each year. Each figure shows the concentration in porewater before and after;
    the middle box for treated plots is the chemistry of the overlying inundation
    water. Calcium and alkalinity increase in the two rich-fen vegetation zones, with
    no corresponding change reported at the reference fen. The article does not report
    a test for either individual Scor-year contrast. Surface-water infiltration and
    internal production of alkalinity were interpreted; their relative contributions
    were not measured.
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kiersche-wiede-fen-peat-inundation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Fen peat soil lacks a field measurement of shallow porewater chemistry following
    summer inundation
  description: Summer inundation at Kiersche Wiede was followed by higher calcium
    and alkalinity in shallow rich-fen peat porewater in both monitored summers. The
    maintained Ontario carbon-incubation graph and the Québec comparative peat-subsidence
    graph remain independent. Their original scientific reviews and source qualifiers
    stand. The previous multi-soil experimental-gap finding is resolved and the Québec
    study’s native completeness finding is open on the pinned source.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add observed changes in shallow fen peat porewater calcium and alkalinity
    after summer inundation at Kiersche Wiede.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Ontario and Québec graphs, complete prior history, source records
    and habitat identity.
  - Check Figure 2A–B and Table 4 separately, including the five recurring plots and
    both summer comparisons in one manipulated area.
  - Confirm three field-supported edges and a native forced canary with exact output.
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
limitations:
- The five plots within each vegetation zone are subsamples of a single manipulated
  fen area and a single reference fen. The same plots were revisited each year. Each
  figure shows the concentration in porewater before and after; the middle box for
  treated plots is the chemistry of the overlying inundation water. Calcium and alkalinity
  increase in the two rich-fen vegetation zones, with no corresponding change reported
  at the reference fen. The article does not report a test for either individual Scor-year
  contrast. Surface-water infiltration and internal production of alkalinity were
  interpreted; their relative contributions were not measured.
- The GOLD habitat is peat soil in a minerotrophic fen. Mettrop and colleagues sampled
  porewater from the upper 10 cm of peat soil in non-floating fens in Weerribben-Wieden,
  the Netherlands. The selected rich-fen plots at Kiersche Wiede supported Hamatocaulis
  vernicosus and are called Scor in the paper. The experiment supplies an independent
  example of fen peat soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T230320Z-quebec-fen-peat-lawn-subsidence
  relationship: The maintained Ontario carbon-incubation graph and the Québec comparative
    peat-subsidence graph remain independent. Their original scientific reviews and
    source qualifiers stand. The previous multi-soil experimental-gap finding is resolved
    and the Québec study’s native completeness finding is open on the pinned source.
```
